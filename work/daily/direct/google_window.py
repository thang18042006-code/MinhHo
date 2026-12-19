"""Google Identity Services code model, popup flow with server-side exchange.
Only the OAuth Client ID is shared with the page loading Google's library."""
import secrets,json,re,time,os
from http.server import BaseHTTPRequestHandler
from connect import Server, store, message, MUTEX
import platform_api as api

HOST='localhost:8766'
ORIGIN='http://'+HOST
pending={}
key=secrets.token_urlsafe(40)
start='''
<h2>Phim Trong 60s · YouTube</h2>
<p>Liên kết ứng dụng Web của chính bạn với kênh Phim 60S, @60giayss.</p>
<label for="cid">Client ID</label><input type="password" id="cid" autocomplete="off">
<label for="sec">Client secret</label><input type="password" id="sec" autocomplete="new-password">
<button id="save">Chuẩn bị kết nối</button>
<p>Chỉ nhập thông tin từ Google Cloud. Không gửi qua chat.</p>
<script nonce="{nonce}">
el('save').onclick=async()=>{
  let client_id=el('cid').value.trim(),client_secret=el('sec').value.trim()
  el('cid').value='';el('sec').value=''
  if(await send('/start',{client_id,client_secret}))location.replace('/google')
}
</script>'''
button='''
<h2>Phim Trong 60s · YouTube</h2>
<p>Chọn tài khoản quản lý kênh Phim 60S @60giayss. Cho phép xem kênh và quản lý video để lên lịch video mỗi 30 phút. Thao tác này không đăng video thử.</p>
<button id="oauth" disabled>Kết nối với Google</button>
<p id="state">Đang chuẩn bị cửa sổ Google…</p>
<script nonce="{nonce}" src="https://accounts.google.com/gsi/client"></script>
<script nonce="{nonce}">
const client=google.accounts.oauth2.initCodeClient({
    client_id:'{cid}', scope:'{scope}', ux_mode:'popup', select_account:true,include_granted_scopes:false,
    callback:async r=>{
      if(!r.code){el('note').textContent='Chưa được cấp đủ quyền';return}
      el('oauth').disabled=true
      el('state').textContent='Đang đối chiếu thông tin kênh'
      if(await send('/finish',{code:r.code})){
        el('state').textContent='Đã xác minh Phim 60S · @60giayss'
        el('oauth').remove()
        el('note').innerHTML='<a href="http://127.0.0.1:8765/">Trở lại màn hình kết nối hai kênh</a>'
      }else{el('state').textContent='Chưa kết nối';el('oauth').disabled=false}
    },
    error_callback:()=>{el('state').textContent='Cửa sổ chưa hoàn tất xác nhận.'}
})
el('oauth').onclick=()=>client.requestCode()
el('oauth').disabled=false
el('state').textContent='Cửa sổ Google sẽ mở khi bạn bấm kết nối.'
</script>'''
page='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Kết nối YouTube · Phim Trong 60s</title>
<style>body{font:16px/1.55 system-ui;color:#18392d;background:#f1f5f1}main{background:white;max-width:480px;padding:32px;margin:7vh auto;border-radius:20px}button,input{display:block;width:100%;font:inherit;box-sizing:border-box;padding:9px 13px;border-radius:8px}button{background:#17563f;border:none;color:white;font-weight:600;cursor:pointer}button:disabled{opacity:.55}input{border:1px solid #b5c4be;margin:5px 0 14px}h2{margin:2px 0}#note{font-weight:bold;color:#922c16}a{color:#154735}</style>
<main><script nonce="{nonce}">
const el=id=>document.getElementById(id)
async function send(path,data){
  try{
   const reply=await fetch(path,{method:"POST",headers:{"Content-Type":"application/json","X-Requested-With":"XmlHttpRequest","X-Setup":"{key}"},body:JSON.stringify(data)})
   if(reply.ok)return true
   el('note').textContent=(await reply.json()).error || 'Lỗi kết nối'
  }catch{el('note').textContent='Không có phản hồi.'}
  return false
}
</script>{body}<p id="note" aria-live="polite"></p></main></html>'''

def accept(data):
    cid=data.get('client_id','')
    sec=data.get('client_secret','')
    api.require(re.fullmatch(r'[0-9]+-[\w-]+\.apps\.googleusercontent\.com',cid) and 10<len(sec)<512 and sec!=cid, 'Kiểm tra lại thông tin ứng dụng Web.')
    pending.clear()
    pending.update(client_id=cid,client_secret=sec,until=time.monotonic()+1800)

def renew():
    saved=api.secret('youtube')
    api.require(saved.get('id')==api.CHANNEL_ID and saved.get('client_type','web')=='web','Cần cấu hình lại ứng dụng Web.')
    accept({k:saved[k] for k in ('client_id','client_secret')})

def finish(code):
    api.require(pending.get('until',0)>time.monotonic() and code, 'Cần liên kết lại từ đầu.')
    app={k:pending[k] for k in ('client_id','client_secret')}
    tokens=api.google_tokens({**app,'code':code,'grant_type':'authorization_code','redirect_uri':ORIGIN})
    ctx=api.yt_identity(tokens['access_token'])
    api.require(tokens.get('refresh_token'),'Google chưa cấp quyền ngoại tuyến.')
    store('youtube',{**app,'id':ctx['id'],'refresh_token':tokens['refresh_token'],'client_type':'web'})
    pending.clear()

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def response(self,body='',code=200,nonce=''):
        data=body.encode()
        self.send_response(code)
        self.send_header('Content-Type',('text/html' if nonce else 'application/json')+'; charset=UTF-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','strict-origin-when-cross-origin')
        self.send_header('Cross-Origin-Opener-Policy','same-origin-allow-popups')
        self.send_header('Content-Security-Policy',f"default-src 'none'; style-src 'unsafe-inline' https://accounts.google.com; script-src 'nonce-{nonce}' https://accounts.google.com/gsi/client; connect-src 'self' https://accounts.google.com; frame-src https://accounts.google.com; img-src 'self' https://accounts.google.com; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.headers.get('Host')!=HOST or self.path not in ['/','/google']:
            return self.response('{}',404)
        with MUTEX:
            if self.path=='/' and (api.ACCESS/'youtube.json').is_file():
                try:
                    renew()
                except Exception:
                    pending.clear()
            cid=pending.get('client_id','') if pending.get('until',0)>time.monotonic() else ''
        nonce=secrets.token_urlsafe(24)
        markup=page.replace('{body}',button if cid else start)
        self.response(markup.replace('{scope}',api.SCOPE).replace('{cid}',cid).replace('{key}',key).replace('{nonce}',nonce),nonce=nonce)
    def do_POST(self):
        if (self.headers.get('Host')!=HOST or self.headers.get('Origin')!=ORIGIN
            or self.headers.get('X-Setup')!=key or self.headers.get('X-Requested-With','').lower()!='xmlhttprequest'
            or self.headers.get_content_type()!='application/json' or self.path not in ['/start','/finish']):
            return self.response('{}',403)
        try:
            n=int(self.headers.get('Content-Length','0'))
            api.require(1<=n<=10000,'Thiếu dữ liệu.')
            payload=json.loads(self.rfile.read(n))
            with MUTEX:
                if self.path=='/start':accept(payload)
                else:finish(payload.get('code'))
            self.response('{}')
        except Exception as exc:
            self.response(json.dumps({'error':message(exc)}),400)
if __name__=='__main__':
    os.umask(0o077)
    Server(('127.0.0.1',8766),Handler).serve_forever()
