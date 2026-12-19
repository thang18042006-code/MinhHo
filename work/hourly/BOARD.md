# Video vẽ tay theo lời kể cho khung phút 30

Mỗi lượt chỉ thực hiện một video trên kênh Phim 60S đúng khung được giao. Đây là nhánh dựng tự động của kênh. Dùng bộ dựng của Cuongyd196/whiteboard-video đã cài ở /workspace/.agents/skills/whiteboard-video, commit f5591c8d1c3b955cef00eddc65052251dc290d42. Kênh yêu cầu tự động đăng, tự kiểm tra từng bước, dùng tỉ lệ dọc 9:16 và giọng Piper ngoại tuyến đã có, dùng công cụ dòng lệnh trong repo. Không gọi dịch vụ tính phí. Không chờ phê duyệt từng khâu. Không bật trình duyệt chia sẻ, thay vào đó dùng ảnh và các mốc phim để kiểm tra nội bộ. Không chạy kịch bản đăng của dự án khác.

## Âm thanh và nội dung

Dùng tin mới đã xác minh theo README.md. Trong thư mục /workspace/work/$key đã tạo bằng hourly.py start, thực hiện từng lệnh theo đúng thứ tự. Mỗi phiên Bash thiết lập lại biến.

    source /workspace/work/daily/env.sh
    base=/workspace/work/hourly
    pub=$base/hourly.py
    WB=/workspace/.agents/skills/whiteboard-video
    py=$WB/.venv/bin/python
    cd "/workspace/work/$key"

Viết script.json gồm 11 mảng, mỗi mảng 1–3 câu tiếng Việt ngắn (tổng khoảng 175–200 tiếng). Chỉnh cách đọc tên trong speak.py. Làm nhạc gốc và hiệu ứng trong mix.py, thay tiết tấu, giai điệu và mốc theo số câu từng cảnh. Chạy lần lượt và kiểm tra giọng, nhạc, khoảng lặng và lời.

    "$KIT/.venv/bin/python" speak.py
    "$KIT/.venv/bin/python" mix.py
    cat loi.srt

## Vẽ theo lời đọc

Tạo boards.json là một danh sách các bảng theo đúng trình tự kể. Mỗi bảng có heading (tiêu đề ngắn bằng tiếng Việt) và parts (các cụm nét vẽ theo lời). Mỗi cụm gồm cue (số nguyên tăng dần từ số thứ tự câu trong loi.srt, cụm đầu tiên là 1), label (mô tả tiếng Việt), art (chuỗi các thẻ nét vẽ SVG nguyên bản). Mở bảng mới khi chuyển ý, thường 5–8 bảng/60 giây, mỗi bảng 2–4 cụm có nội dung khác nhau. Chọn mốc theo ý, không cần đưa mọi câu thành một cụm. Có thể dùng mã riêng để sinh hình và JSON. Chỉ dùng ví dụ bên dưới để hiểu cấu trúc, chuẩn bị nhiều bảng mới cho cả video.

    [{"heading":"Ai trả tiền vé?","parts":[{"cue":1,"label":"Vé diễn","art":"<g transform='translate(340 385) rotate(-8)'><rect x='-168' y='-80' width='336' height='160' rx='20' fill='#db8749'/><path d='M76 -80V80' stroke-dasharray='8 11'/></g>"},{"cue":3,"label":"Đồng xu","art":"<ellipse cx='352' cy='725' rx='120' ry='47' fill='#f2b275'/><path d='M232 725v36q120 104 240 0v-36'/>"}]}]

Khung vẽ 720×1280. Tất cả nét kể cả độ dày phải nằm trong x từ 10 đến 710, y từ 220 đến 907. Chừa thêm lề chống giao diện Shorts. Các cụm trong cùng một bảng cần tách nhau ít nhất 4 pixel theo hình chữ nhật bao. Các thành phần trong cùng một cụm có thể chồng nhau. Dùng nét phác đậm và màu nhấn đỏ cam xanh dương, giấy kem. Không gắn chữ trong art. Có thể dùng g, path, rect, line, polyline, polygon, circle, ellipse và transform, stroke, fill. Chỉ minh họa bằng đồ vật, địa điểm và biểu đồ, không vẽ người nổi tiếng, tạo hình nhân vật hay dùng ảnh phim. Phần chữ tiêu đề, phụ đề và âm thanh sẽ được ghép ngoài vùng vẽ.

    "$py" "$base/board.py" prepare
    montage boards/scene-*.png -tile 4x -geometry 222x395+2+2 tmp/art.jpg

Kiểm tra ảnh tmp/art.jpg và từng bảng bằng view_image. Đối chiếu với mốc câu, vị trí vật thể và tệp annotation. Kích thước và thời gian được tính theo điểm ảnh và times.json, luôn giữ phần cuối mỗi bảng ít nhất 0,5 giây. Nếu cần, sửa boards.json rồi chuẩn bị lại.

    "$py" "$base/board.py" render
    bash qc.sh

Các tệp cảnh, nhật ký render và xác nhận ở boards/. Xem tmp/filmstrip.jpg bằng view_image, kiểm tra mở đầu, khi tay vẽ, khi tô màu và cuối mỗi cảnh. Nghe bản phối, soát nội dung, hình, phụ đề và thời lượng. Đầu ra duy nhất để đóng gói là tmp/news.mp4. Chỉ sau khi kiểm tra thành công mới trở lại phần Duyệt và lên lịch của README.md. Giữ MP4, phụ đề và nguồn. Có thể xóa tệp MP4 cảnh trung gian đã ghép thành công của lượt này, giữ render.json, kiểm tra và bản đã duyệt.
