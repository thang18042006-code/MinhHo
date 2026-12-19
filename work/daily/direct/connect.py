"""Loopback-only connection assistant. It has no upload endpoint."""
import base64, hashlib, html, json, os, re, secrets, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit, urlencode
from pathlib import Path
import platform_api as api
from platform_api import require, Stop
from publish import activate, connections, message

HOST='127.0.0.1:8765'
ORIGIN='http://'+HOST
REDIRECT=ORIGIN+'/'
CSRF=secrets.token_urlsafe(32)
PENDING={}
ILLUSTRATION=Path(__file__).with_name('connect.html')
MUTEX=threading.Lock()

def start_google(payload):
    cid=payload.get('client_id','').strip()
    sec=payload.get('client_secret','').strip()
    require(re.fullmatch(r'[A-Za-z0-9_-]+\.apps\.googleusercontent\.com',cid) and 0<len(sec)<600,
            'Dùng JSON của ứng dụng Desktop app.')
    verifier=secrets.token_urlsafe(60)
    state=secrets.token_urlsafe(40)
    challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip('=')
    PENDING.clear()
    PENDING[state]=(time.monotonic(),{'client_id':cid,'client_secret':sec},verifier)
    return {'redirect':'https://accounts.google.com/o/oauth2/v2/auth?'+urlencode({
        'client_id':cid,'redirect_uri':REDIRECT,'scope':api.SCOPE,'response_type':'code',
        'access_type':'offline','prompt':'select_account consent','state':state,
        'code_challenge':challenge,'code_challenge_method':'S256'})}

def store(name,data):
    # A re-link always requires a fresh opt-in.
    (api.ACCESS/'enabled.json').unlink(missing_ok=True)
    api.save(name,data)

def finish_google(params):
    saved=PENDING.pop(params.get('state',[''])[0],None)
    require(saved and time.monotonic()-saved[0]<1200,'Phiên Google đã hết hạn. Chọn lại tệp JSON.')
    _,client,verifier=saved
    require(params.get('code'),'Google chưa cấp quyền. Hãy kiểm tra tài khoản thử nghiệm và quyền của ứng dụng.')
    result=api.google_tokens({**client,'code':params['code'][0],'grant_type':'authorization_code',
                              'code_verifier':verifier,'redirect_uri':REDIRECT})
    require(result.get('refresh_token'),'Thiếu quyền ngoại tuyến. Cần cấp lại quyền YouTube.')
    ctx=api.yt_identity(result['access_token'])
    store('youtube',{**client,'id':ctx['id'],'refresh_token':result['refresh_token'],'client_type':'desktop'})
    return 'Đã xác minh Phim 60S · @60giayss.'

def action(path,data):
    if path=='/google':
        return start_google(data)
    if path=='/enable':
        activate()
        return {'notice':'Đã bật cho lượt mới. Facebook chỉ dùng Upload-Post khi còn lượt miễn phí.'}
    if path=='/pause':
        (api.ACCESS/'enabled.json').unlink(missing_ok=True)
        return {'notice':'Đã ngừng gửi bài mới. Những bài hẹn trước vẫn giữ nguyên.'}
    raise Stop('Đường dẫn không hợp lệ.')

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def send(self,content,code=200,kind='application/json',nonce='',redirect=False):
        body=(content if isinstance(content,str) else json.dumps(content,ensure_ascii=False)).encode()
        self.send_response(code)
        self.send_header('Content-Type',kind+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'nonce-"+nonce+"'; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        if redirect:
            self.send_header('Location','/')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        target=urlsplit(self.path)
        if self.headers.get('Host')!=HOST or target.path!='/':
            return self.send({},404)
        if target.query:
            with MUTEX:
                try:
                    self.server.notice=finish_google(parse_qs(target.query))
                except Exception as e:
                    self.server.notice=message(e)
            return self.send('',303,redirect=True)
        nonce=secrets.token_urlsafe(24)
        markup=ILLUSTRATION.read_text().replace('__NONCE__',nonce).replace('__CSRF__',CSRF)
        markup=markup.replace('__CONFIG__',json.dumps(connections())).replace('__MESSAGE__',html.escape(self.server.notice))
        self.server.notice=''
        self.send(markup,kind='text/html',nonce=nonce)

    def do_POST(self):
        if (self.headers.get('Host')!=HOST or self.headers.get('Origin')!=ORIGIN
                or self.headers.get('X-Setup')!=CSRF or self.headers.get_content_type()!='application/json'):
            return self.send({},403)
        try:
            size=int(self.headers.get('Content-Length','0'))
            require(0<size<24000,'Dữ liệu không hợp lệ.')
            data=json.loads(self.rfile.read(size))
            with MUTEX:
                response=action(self.path,data)
                response['config']=connections()
            self.send(response)
        except Exception as exc:
            self.send({'error':message(exc)},400)

class Server(ThreadingHTTPServer):
    notice=''
    def handle_error(self,*args):
        pass

if __name__=='__main__':
    os.umask(0o077)
    server=Server(('127.0.0.1',8765),Handler)
    print('Local setup only. '+ORIGIN,flush=True)
    server.serve_forever()
