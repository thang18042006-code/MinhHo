from pathlib import Path
import json,sys,html
mode=sys.argv[1] if len(sys.argv)>1 else 'pending'
assert mode in ('pending','both','fb')
yt=mode!='fb'
p=Path('pack')
def dump(f,d): (p/f).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
s=Path('pack-four-original/hang-doi.mjs').read_text()
s=s.replace("['tiktok','youtube','facebook','instagram']","['youtube','facebook']" if yt else "['facebook']").replace("'tiktok','instagram',",'').replace('t,p,fb,tik,sec','t,p,fb').replace('checkTarget(t,p,fb,tik,post.seconds)','checkTarget(t,p,fb)').replace('a.name===t.brand','a.name===t.facebook_page_name')
s='\n'.join(x for x in s.splitlines() if not any(y in x.lower() for y in ['tiktok','instagram','tik?.privacy','const tik=']))+'\n'
if not yt:
 s=s.replace("['youtube','facebook_page_id']","['facebook_page_id']").replace("title:post.youtube_title,add_to_queue","title:post.facebook_title,add_to_queue")
 s='\n'.join(x for x in s.splitlines() if not x.strip().startswith('youtube_title:post.'))+'\n'
s=s.replace("if(mode==='queue'&&existsSync(receipt))", "if(mode==='queue'&&post.already_submitted)throw Error('Bài này đã được gửi từ Codex. Hãy xem lịch trên Upload-Post.');\n if(mode==='queue'&&existsSync(receipt))")
s=s.replace("mode:'Kiểm tra ngoại tuyến, chưa gửi bài'","mode:post.already_submitted?'Đã đưa vào lịch qua Codex. Xem trạng thái trực tiếp trong Upload-Post.':'Kiểm tra ngoại tuyến'").replace("seen:existsSync(receipt)","seen:!!post.already_submitted||existsSync(receipt)")
(p/'hang-doi.mjs').write_text(s)
d={'brand':'Phim Trong 60s','facebook_page_name':'Phim 60S' if mode!='pending' else '','facebook_page_id':'1435839252956318' if mode!='pending' else ''}
if yt:d['youtube']='@60giayss' if mode=='both' else ''
dump('kenh.json',d)
post=json.load(open('pack-four-original/bai-001.json'))
tt=post.pop('tiktok');post.pop('instagram')
if sys.argv[2:]:post["already_submitted"]=True
dump('bai-001.json',post)
(p/'TikTok.txt').write_text(tt+'\n')
b=Path('board-four-original.py').read_text()
b=b[:b.index('def box(a):')]+"""def box(a):
 k=a['id'];show=a['name']
 who={'youtube':'Phim 60S · @60giayss','facebook':'Phim 60S'}[k] if mode!='pending' else 'Chờ xác nhận kênh'
 return f'''<article id="{k}"><div class="head"><h3>{show}</h3><span>{a['kind']}</span></div>
 <p><b>{who}</b></p>{copy('Giới thiệu',a['bio'])}<a class="link" href="{k}.jpg" download>Tải bìa {show} ↓</a>
 <details><summary>Bài đầu tiên · Súng Rỗng</summary>{copy('Tiêu đề',post[k+'_title'])}{copy('Nội dung',post[k+'_description'])}</details></article>'''
""" + b[b.index("page='''"):]
b=b[:b.index('<div class="banner">')]+"""
<div class="banner"><b>Hồ sơ phimtrong60s</b> · Kiểm tra lịch và trạng thái từng bài trong <a href="https://app.upload-post.com/" target="_blank" rel="noopener noreferrer">Upload-Post</a>. Không thêm video đã có trong hàng đợi.</div>
<h2 id="tiktok"><b>01</b> TikTok · Bạn tự đăng</h2>
<div class="box movie"><img src="sung-rong-cover.png" alt="Ảnh bìa Súng Rỗng"><div><div class="label">Tập 01 · T18</div><h3>Súng Rỗng</h3>
<p>60 giây · 1080 × 1920 · Có sẵn phụ đề tiếng Việt và thuyết minh tổng hợp.</p>
<a class="action" href="sung-rong-60s.mp4" download>Tải video MP4</a> &nbsp;<a class="link" href="sung-rong-cover.png" download>Tải ảnh bìa</a><a class="link" href="sung-rong-60s.srt" download>Tải phụ đề SRT</a>
'''+copy('Nội dung TikTok',tt)+'''<p class="muted">Nếu chỉ được chọn ảnh bìa từ video, dùng mốc 00:57,25. Khai báo giọng đọc tổng hợp khi đăng.</p></div></div>
<h2><b>02</b> Lịch đăng tự động</h2>
<section class="box"><div class="head"><span class="clock">11h30 &nbsp;·&nbsp; 20h00</span><span>Thứ Hai đến Chủ nhật · Giờ Việt Nam (UTC+7)</span></div>
<p>Mỗi khung giờ sử dụng một video mới trong hàng đợi. Khi hết video, khung giờ đó sẽ để trống.</p><a class="link" href="avatar.png" download>Tải ảnh đại diện chung</a></section>
<div class="grid">''' + ''.join(box(a) for a in brand if a['id'] in allowed)+'''</div>
""" + b[b.index('</main>'):]
b=b.replace('Thiết lập kênh','Lịch đăng và video')
allowed=['youtube','facebook'] if yt else ['facebook']
if post.get('already_submitted'):
 b=b.replace('<b>Hồ sơ phimtrong60s</b> ·', '<b>Súng Rỗng đã được xếp lịch lúc 20h00 ngày 18/12/2026 (giờ Việt Nam) trên YouTube Phim 60S và Facebook Phim 60S.</b> ')
exec(b)
test=Path('test-four-original.mjs').read_text().replace('brand:\'Phim Trong 60s\',tiktok:user,','brand:\'Phim Trong 60s\',facebook_page_name:\'Phim 60S\',').replace('name:target.brand','name:target.facebook_page_name').replace("['facebook','instagram','tiktok','youtube']",str(sorted(allowed))).replace('acct.instagram=','acct.youtube=').replace('acct.youtube=user;','acct.youtube={username:target.youtube};').replace('submit(),/instagram/','submit(),/youtube/').replace("assert.equal(form.get('privacy_level'),'PUBLIC_TO_EVERYONE');","assert.equal(form.get('privacy_level'),null);")
test=test.replace("fs.writeFileSync(base+'/kenh.json',JSON.stringify(target));","""fs.writeFileSync(base+'/kenh.json',JSON.stringify(target));
const demo=JSON.parse(fs.readFileSync(base+'/bai-001.json'));delete demo.already_submitted;fs.unlinkSync(base+'/bai-001.json');fs.writeFileSync(base+'/bai-001.json',JSON.stringify(demo));""")
test=test.replace('if(url===\'/upload\'){',"""if(url==='/upload'){
  assert.equal([...opts.body.keys()].some(k=>/instagram|tiktok/.test(k)),false);""")
test='\n'.join(x for x in test.splitlines() if not x.startswith('tt=false;') and (yt or not x.startswith(('acct.youtube=','  assert.equal(form.get(\'privacyStatus\')'))))
Path('test.mjs').write_text(test.replace('non-public TikTok, ','').replace('4 targets','authorized targets'))
(p/'TRA-CUU.txt').write_text("""PHIM TRONG 60S
Mở bat-dau.html sau khi giải nén. Xem lịch thật và kết quả đăng trên Upload-Post. Hãy tải lại gói mới nếu còn lưu bản cũ dùng bốn nền tảng.

Đăng thủ công
TikTok dành cho bạn tự đăng. Video sung-rong-60s.mp4 đã có phụ đề. TikTok.txt chứa nội dung có thể sao chép. Ảnh bìa là sung-rong-cover.png. Hãy khai báo giọng đọc tổng hợp khi đăng.

Đăng qua Upload-Post
Hồ sơ phimtrong60s có hai giờ cố định 11h30 và 20h00, tất cả các ngày theo giờ Việt Nam. Chỉ những video mới được chọn và đưa vào hàng đợi mới được đăng ở khung giờ trống tiếp theo. Mỗi video chỉ thêm một lần. Đích đăng của công cụ là """+('YouTube Shorts và Facebook Reels' if yt else 'Facebook Reels')+""". Không đăng tự động lên TikTok. Kiểm tra tài khoản và giới hạn gói dịch vụ trong Upload-Post. Nếu bài đã có trong lịch hoặc lịch sử, không gửi lại.

Cách kỹ thuật tùy chọn
Chỉ cần dùng nếu đăng từ máy cá nhân qua API thay cho Codex và giao diện Upload-Post. Cần Node.js 24 trở lên. Thông tin kênh lưu tại kenh.json. Trước khi chạy kiểm tra kênh, điền định danh còn thiếu nếu có. Biến UPLOAD_POST_API_KEY phải được cấp qua trình quản lý bí mật cục bộ. Không gửi khóa qua chat.
• node hang-doi.mjs check kiểm tra video tại máy, không gọi mạng.
• node hang-doi.mjs connect chỉ đọc quyền và cấu hình hiện có.
• Với video mới, tạo bai-002.json theo mẫu bai-001.json, bỏ cờ already_submitted cho bài mới, cập nhật tên tệp, nội dung, mã SHA-256, thời lượng, nhãn AI và mốc bìa theo đúng video. Đặt MP4 cạnh tệp JSON. Lệnh node hang-doi.mjs queue bai-002.json gửi bài thật, công khai theo lịch. Kiểm tra biên nhận và trạng thái trong dịch vụ.
• Giữ các biên nhận len-lich-*.json để ngăn gửi lại cùng tệp. Khi mất kết nối, đối chiếu trạng thái ở dịch vụ trước khi thử lại. Mã băm giúp nhận biết tệp trùng trong cùng thư mục, không phát hiện được lượt gửi độc lập khác.
""")
