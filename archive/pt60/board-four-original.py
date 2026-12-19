from pathlib import Path
import json,html
p=Path('pack');brand=json.load(open('brand.json'));post=json.load(open('pack/bai-001.json'))
def txt(s):return html.escape(s)
def copy(label,x):
 return f'<div class="pair"><b>{label}</b><button onclick="copyText(this)">Sao chép</button></div><div class="copy">{txt(x)}</div>'
def box(a):
 k=a['id'];show=a['name'];caption=post.get(k,post.get(k+'_description'))
 cover=f'<a class="link" href="{k}.jpg" download>Tải bìa {show} ↓</a>' if k in ['facebook','youtube'] else ''
 title=copy('Tiêu đề',post[k+'_title']) if k+'_title' in post else ''
 return f'''<article id="{k}"><div class="head"><h3>{show}</h3><span>{a['kind']}</span></div>
 <a href="{a['url']}" class="action" rel="noopener noreferrer" target="_blank">{a['button']}</a>
 <p>{a['note']}</p>{copy('Giới thiệu',a['bio'])}{cover}
 <details><summary>Bài đầu tiên · Súng Rỗng</summary>{title}{copy('Nội dung',caption)}</details></article>'''
page='''<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Phim Trong 60s • Thiết lập kênh</title>
<style>
:root{--ink:#0a1c21;--paper:#f5f0df;--lemon:#ffda27;--red:#b8301a}*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.52 Arial,sans-serif}header{background:var(--ink);color:var(--paper);border-bottom:7px solid var(--lemon)}.wrap{max-width:1090px;margin:auto;padding:32px clamp(16px,4vw,48px)}.row,.head,.pair{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.head,.pair{justify-content:space-between}.row{gap:25px}header img{width:116px;border-radius:100%}h1{font-size:clamp(34px,6vw,64px);line-height:1.09;letter-spacing:-.06em;margin:0 0 8px}h1 span{color:var(--lemon)}h2{font-size:clamp(24px,4vw,32px);line-height:1.2;letter-spacing:-.04em;margin:36px 0 15px}h2 b{font-size:.63em;color:var(--red);letter-spacing:.02em;margin-right:10px}h3{font-size:27px;letter-spacing:-.05em;margin:0}p{margin:10px 0}header p{margin:0;font-size:17px}.banner{background:#fffaf1;border-left:5px solid var(--red);padding:14px 19px;margin:0}.grid{margin-top:21px;display:grid;grid-template-columns:1fr 1fr;gap:19px;align-items:start}article,.box{background:#fffcf3;border:1px solid #c3bca7;padding:22px;border-radius:5px}article .head span{font-size:13px;text-transform:uppercase;font-weight:bold;letter-spacing:.07em}.head+ .action{margin:12px 0 3px}.pair{font-size:14px;margin:16px 0 4px}button,.action{cursor:pointer;font-weight:bold;border:0;text-decoration:none;padding:9px 14px;font-size:15px;border-radius:4px;display:inline-block;color:var(--ink);background:var(--lemon)}.action:hover,button:hover{filter:brightness(.91)}button{padding:6px 9px;background:#dbe7e3;font-size:13px}.copy{font-size:15px;white-space:pre-wrap;overflow-wrap:anywhere;border-left:3px solid #d8c9a0;padding-left:11px}details{border-top:1px solid #ddd4bc;padding-top:13px;margin-top:20px}summary{cursor:pointer;font-weight:bold;color:#155361}.link{display:inline-block;color:#134b53;font-weight:bold;font-size:14px;margin:13px 15px 0 0}.movie{display:grid;grid-template-columns:151px auto;gap:24px;align-items:center}.movie img{display:block;width:100%;border-radius:5px}.label{font-size:13px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:var(--red);margin-bottom:8px}.clock{font-size:26px;font-weight:800;letter-spacing:-.04em}.muted{font-size:14px;color:#485354}li{padding-bottom:10px}ol{padding-left:21px}.stack{flex:1}header .action{margin-left:auto}.last{padding-bottom:42px}code{overflow-wrap:anywhere}a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #e75126;outline-offset:2px}@media(max-width:760px){.grid{grid-template-columns:1fr}header img{width:76px}.row{gap:14px}header .action{margin:0}.movie{grid-template-columns:100px 1fr;gap:15px}.movie h3{font-size:23px}.box,article{padding:16px}.stack{min-width:177px}.movie img{align-self:start}header p{font-size:15px}.head{gap:7px}}
</style>
<header><div class="wrap row"><img src="avatar.png" alt="Logo Phim Trong 60s"><div class="stack"><h1>Phim Trong <span>60s</span></h1><p>60 giây khám phá một thế giới điện ảnh.</p></div><a class="action" id="zip" href="../phim-trong-60s.zip" download>Tải trọn bộ ↓</a></div></header>
<main class="wrap last">
<div class="banner"><b>Bản chuẩn bị trước khi kết nối</b><br>Trang này chứa các tệp và đường dẫn thiết lập. Hãy kiểm tra trạng thái đăng thực tế trong Upload-Post. Chỉ nhập thông tin đăng nhập trên trang chính thức của từng dịch vụ.</div>
<h2><b>01</b> Tạo bốn kênh</h2>
<div class="box"><div class="head"><div><b>Tên hiển thị</b> &nbsp; Phim Trong 60s</div><a class="action" href="avatar.png" download>Tải ảnh đại diện chung ↓</a></div><p>Tên người dùng đề xuất <strong>@phimtrong60s</strong>. Nếu tên đã có người dùng, thử <strong>@phimtrong60s.vn</strong> ở nơi cho phép dấu chấm. Kiểm tra lại tên thực tế sau khi tạo.</p></div>
<div class="grid">''' + ''.join(map(box,brand))+'''</div>
<h2><b>02</b> Kết nối tài khoản và đặt lịch</h2>
<section class="box"><div class="head"><span class="clock">11h30 &nbsp;·&nbsp; 20h00</span><span>Thứ Hai đến Chủ nhật · Giờ Việt Nam (UTC+7)</span></div>
<ol><li>Mở Upload-Post, tạo một hồ sơ riêng tên <b>phimtrong60s</b>. Kết nối đúng bốn kênh vừa tạo. Với Facebook, chọn Trang Phim Trong 60s.</li>
<li>Trong phần hàng đợi (Queue), chọn <b>Asia/Ho_Chi_Minh</b>, đặt hai giờ cố định như trên cho cả bảy ngày và giới hạn một video mỗi khung giờ. Kiểm tra hạn mức của gói trước khi bật.</li>
<li>Chọn video mới và cả bốn kênh, đặt chế độ công khai, kiểm tra nội dung từng nền tảng. Chọn <b>Thêm vào hàng đợi</b> một lần. Nếu đã đưa video vào lịch qua Codex thì bỏ qua bước này.</li>
<li>Kiểm tra lịch trong mục bài đã lên lịch. Dịch vụ sẽ dùng khung trống tiếp theo. Nếu hết video, bỏ trống khung giờ. Không cần lặp lại bài cũ.</li></ol>
<a class="action" href="https://app.upload-post.com/" target="_blank" rel="noopener noreferrer">Mở Upload-Post</a></section>
<h2><b>03</b> Video mở màn</h2>
<div class="box movie"><img src="sung-rong-cover.png" alt="Bìa Súng Rỗng"><div><div class="label">Tập 01 · T18</div><h3>Súng Rỗng</h3><p>60 giây · 1080 × 1920 · Thuyết minh tiếng Việt, phụ đề đã gắn vào hình.</p><p>Mở mục <b>Bài đầu tiên</b> dưới tên từng nền tảng để sao chép nội dung. Video dùng giọng tổng hợp và đồ họa 3D. Khai báo sử dụng AI khi đăng. Chọn mốc 00:57,25 nếu nền tảng chỉ cho lấy ảnh bìa từ video.</p><a class="link" href="sung-rong-60s.mp4" download>Tải MP4 ↓</a><a class="link" href="sung-rong-cover.png" download>Tải bìa ↓</a><a class="link" href="sung-rong-60s.srt" download>Phụ đề SRT ↓</a></div></div>
<p class="muted">Khi cần hỗ trợ kết nối, chỉ chia sẻ đường dẫn công khai của các kênh hoặc tên hồ sơ. Giữ kín mật khẩu, mã OTP và khóa API.</p>
</main>
<script>
if(location.protocol==='file:')document.getElementById('zip').remove();
async function copyText(btn){let e=btn.parentElement.nextElementSibling;try{await navigator.clipboard.writeText(e.textContent);btn.textContent='Đã chép'}catch{const r=document.createRange();r.selectNodeContents(e);let s=getSelection();s.removeAllRanges();s.addRange(r);btn.textContent='Chọn Sao chép'}setTimeout(()=>btn.textContent='Sao chép',2400)}
</script></html>'''
(p/'bat-dau.html').write_text(page)
