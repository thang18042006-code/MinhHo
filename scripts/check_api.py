"""Offline by default. --youtube touches Google only for OAuth and channel verification."""
import argparse
import json
import re
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'work/daily/direct'))
import platform_api as api
import publish

def require(test, description):
    if not test:
        raise SystemExit('Kiểm tra lại ' + description)

def read(name):
    return (ROOT / name).read_text(encoding='utf-8')

def offline():
    cfg = json.loads(read('config/api.example.json'))
    targets = json.loads(read('config/channels.json'))
    yt, fb, win = cfg['youtube'], cfg['facebook'], cfg['windows']
    channel, page = targets['youtube'], targets['facebook']
    require(yt['token_url'] == api.TOKEN and yt['data_url'] == api.YT, 'điểm kết nối Google')
    require(api.ACCESS == ROOT / 'work/.phim60s-access' and
            ROOT / yt['local_store'] == api.ACCESS / 'youtube.json', 'đường dẫn OAuth')
    require(set(yt['local_fields']) == {'client_type', 'id', 'client_id', 'client_secret', 'refresh_token'}
            and set(yt).isdisjoint(yt['local_fields']), 'mẫu cấu hình không chứa giá trị đăng nhập')
    require(set(yt['scopes']) == set(api.SCOPE.split()) ==
            {'https://www.googleapis.com/auth/youtube.' + part for part in ('upload', 'readonly')},
            'hai quyền YouTube')
    require(api.CHANNEL_ID == channel['channel_id'] and api.HANDLE == channel['handle'],
            'kênh YouTube')
    require(yt['web_origin'] == 'http://localhost:8766' and
            yt['desktop_redirect_uri'] == 'http://127.0.0.1:8765/', 'địa chỉ kết nối cục bộ')
    hourly = read('work/hourly/hourly.py')
    require(yt['upload_url'] in hourly and "'containsSyntheticMedia':True" in hourly
            and "'privacyStatus':'private'" in hourly, 'chế độ hẹn giờ YouTube')
    require(api.PAGE == page['page_id'] and publish.PROFILE == page['profile']
            and publish.ROUTES['facebook'] == page['provider'] == fb['provider'] == 'upload-post'
            and page['platforms'] == fb['platforms'] == ['facebook']
            and fb['auto_upgrade_enabled'] is False and fb['minimum_free_posts'] == 1,
            'đích đến và hạn mức Facebook')
    script = read('work/daily/direct/facebook.js')
    methods = set(re.findall(r"call\('([a-z_]+)'", script))
    require(methods == set(fb['read'] + fb['write']) and fb['write'] == ['upload_video']
            and "platforms:['facebook']" in script and "facebookMediaType:'REELS'" in script
            and "facebookIsAiGenerated:true" in script, 'tác vụ Upload-Post')
    editor = read('work/hourly/studio/editor.py')
    require(win['local_chat'] in editor and win['local_model'] in editor, 'Ollama cục bộ')
    for name in ['morning', 'youtube', 'facebook']:
        rule = json.loads(read('config/automations/' + name + '.json'))
        require(rule['auto_enable_on_restore'] is False and 'Creator Roundup' in rule['prompt'],
                'lịch ' + name)
    subprocess.run(['node', str(ROOT / 'scripts/test_upload_post.cjs')], cwd=ROOT, check=True)
    print('OK • đối chiếu cấu hình API ngoại tuyến, chưa xác thực tài khoản thật')

def local():
    folder = api.ACCESS
    path = folder / 'youtube.json'
    for f, kind in ((folder, stat.S_ISDIR), (path, stat.S_ISREG)):
        require(f.exists() and not f.is_symlink() and kind(f.lstat().st_mode)
                and not (f.lstat().st_mode & 0o077), 'kết nối riêng và quyền truy cập tệp OAuth')
    print('OK • tệp OAuth nằm trong thư mục riêng')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--local', action='store_true', help='kiểm tra quyền tệp, không đọc khóa')
    modes.add_argument('--youtube', action='store_true', help='làm mới OAuth và đọc ID kênh qua Google')
    args = parser.parse_args()
    offline()
    if args.local or args.youtube:
        local()
    if args.youtube:
        try:
            valid = api.youtube()['id'] == api.CHANNEL_ID
        except Exception:
            raise SystemExit('Không xác thực được. Kiểm tra mạng, OAuth, hạn mức và kênh đã chọn.') from None
        require(valid, 'chủ sở hữu kênh')
        print('OK • Google xác nhận kênh Phim 60S. Chưa thử tải video.')

if __name__ == '__main__':
    main()
