# Tin người nổi tiếng cho Phim 60S

Chỉ YouTube Shorts qua Data API v3. Chạy từ /workspace, giờ Asia/Ho_Chi_Minh. Mỗi 30 phút chạy một lượt. Phút 28 chuẩn bị Vox + low-poly lúc đầu giờ sau (HH00). Phút 58 chuẩn bị vẽ tay bảng trắng lúc nửa giờ sau (HH30). Mỗi lượt có 32 phút từ lúc khởi động đến lúc công khai. Ví dụ 23h58 ngày 19/12 là yt-20261220-0030. Ví dụ 23h28 ngày 19/12 làm bài 00h00 ngày 20/12, mã yt-20261220-0000. Kiểm tra thời điểm được giao, không lấy khung khác nếu tác vụ chậm. Lịch phim Facebook chạy riêng bằng daily, không gửi sang kênh này.

## Luồng Cloud hiện tại

Theo [quy trình kho](KHO.md) và [cấu hình lịch](../../config/automations/youtube.json) để nhận khung đúng một lần. Sau khi kiểm tra các lượt trước và kho, tìm tin trong thư mục nghiên cứu riêng. Không chạy `start` cho khung dùng kho. Dùng `production.py reviewed` cho bản đủ điều kiện, rồi đối chiếu mã bài từ `vault.py plan`. Khi được phép gửi, bắt buộc truyền cả khóa giờ đăng và mã bài đã duyệt. Không dùng hai quy trình cho cùng một lượt.

---

## Tham khảo quy trình cũ

Các bước từ đây mô tả luồng dựng trực tiếp trước khi có kho. Không chạy cho lịch tự động hiện tại.

### Kiểm tra và tìm tin

Chỉ gọi checkin.py một lần, ngay khi bắt đầu. Nếu đã gọi theo chỉ dẫn tác vụ rồi thì dùng chính mã slot đã nhận. Khi lỗi hoặc trùng, dừng, không đổi khung. Dùng slot của checkin ngay cả khi trường next_slot của lệnh ready đã chuyển giờ trong lúc làm việc. Bản ghi bắt đầu ở checkins, kết quả sau khi gửi ở state. Nếu không thể gửi, ghi lý do vào checkins/<mã slot>.txt.

    source /workspace/work/daily/env.sh
    base=/workspace/work/hourly
    pub="$base/hourly.py"
    set -o pipefail
    key=$(python3 -B "$base/checkin.py" | python3 -c 'import sys,json; print(json.load(sys.stdin)["slot"])') || exit 1
    echo "$key"
    python3 "$pub" recent
    python3 "$pub" ready

Đọc state/*.json và history.jsonl trong hourly, cùng daily/history.jsonl, các tin đã dựng ở /workspace/work/yt-* và video của kênh. Nếu đã có mã, chỉ dùng status. Tệp state là trạng thái hiện tại, mỗi dòng history là một lần cập nhật. Nếu chỉ còn thư mục dở dang, kiểm tra tiến độ và tiếp tục, không ghi đè tệp đã duyệt. Không chuyển sang mã mới trong một lượt. Không tự thay đổi quyền hoặc mở tệp bí mật.

    python3 "$pub" start "$key"
    cd "/workspace/work/$key"
    python3 "$base/news.py"

Đọc ref/news.json để phát hiện tin. Lưu liên kết, ngày và chi tiết xác nhận từ bài đầy đủ hoặc thông cáo có ngày. RSS chỉ là gợi ý. Nếu ít nguồn, tìm thêm bản tin trong nước, quốc tế, trang chính thức. Chọn tin mới có sức hút ở Việt Nam, ưu tiên 24 giờ qua. Khi khó tìm tin cùng ngày hãy chọn diễn biến đã xác minh trong 48 giờ qua. Đối chiếu hai nguồn rõ ràng, độc lập về nội dung, ưu tiên nguồn gốc trực tiếp, không lấy bản sao làm xác nhận thứ hai. Không lấy thông tin riêng tư, suy đoán hoặc phán xét đời tư. Không mô phỏng giọng hay chân dung người nổi tiếng. Thay đổi đề tài, sự kiện và cách giải thích. Nếu không đủ tin đáng tin cậy, ghi lý do vào thư mục và báo, không tự bịa hoặc đăng bù.

## Sản xuất

Giữ nguồn gốc, tệp dự án và sản phẩm cũ. Xem style trong post.json. Với whiteboard, dùng BOARD.md và bỏ qua hướng dẫn dựng Vox bên dưới. Mỗi kiểu dùng chung speak.py, mix.py và bước duyệt cuối. Không đổi phong cách nếu gặp lỗi. Tự kiểm tra từng bước cho quy trình tự động này.

### Chỉ áp dụng cho vox_lowpoly (phút 00)

Hãy đọc hai skill vox và low-poly. Thư mục mới chứa công cụ và cảnh tham khảo, không được đăng lại clip hay chữ mẫu. Mỗi phiên Bash chạy source /workspace/work/daily/env.sh và cd thư mục của mã đã chốt. Tạo script.json gồm 11 nhóm, mỗi nhóm 1–3 câu tiếng Việt, tổng khoảng 175–200 tiếng. Thay cách đọc tên ở speak.py. Dùng Python trong KIT để tạo âm thanh.

    "$KIT/.venv/bin/python" speak.py

Kiểm tra times.json, loi.srt, các mốc và cách phát âm. Nhắm khoảng 46–52 giây lời. Sáng tác nhạc và căn hiệu ứng mới ở mix.py theo số câu từng cảnh. Viết lại film.js, low.js với cảnh nguyên bản và minh họa trực quan cho tin đã chọn. Phụ đề tự ngắt dòng trong subs.js. Xem lại bố cục, không dùng hình ảnh của người thật.

    "$KIT/.venv/bin/python" mix.py
    bash test.sh
    montage stills/*.jpg -tile 6x -geometry 190x338+1+1 tmp/proof.jpg

Đọc bằng view_image rồi sửa, xem lại và dựng. Dùng bộ nhớ đệm mới khi thay cảnh, không dùng lại khung hình cũ. 

    bash produce.sh
    bash qc.sh

Kiểm tra hình tmp/filmstrip.jpg, nghe audio/mix.wav, xác minh âm lượng, nguồn, phụ đề, 1440 khung, 1080×1920, AAC 48 kHz stereo, H.264, đúng 60 giây. Xem tập mẫu Tantara trong /workspace/work/yt-special-20261219 nếu cần, không chạy one_shot.py. Nếu thiếu dung lượng chỉ dọn khung trung gian do chính lượt này tạo sau khi xác minh bản xuất, giữ thành phẩm.

## Duyệt và lên lịch

Điền post.json. event ghi rõ sự kiện, person là tên người, hook là câu hỏi. source và trend_source là hai URL https khác nhau. source_date và trend_date theo YYYY-MM-DD, trend_source là bài mới. youtube_title dưới 100 ký tự có #Shorts, youtube_description dưới 5000 byte gồm cả hai URL, ngày, nguồn, ghi rõ dùng AI, giọng đọc tổng hợp, credit Piper VAIS-1000 CC BY 4.0 nếu sử dụng, không dùng dấu ngoặc nhọn. Đặt made_for_kids=false cho nhóm người lớn.

    python3 "$pub" pack "$key"

Lệnh pack kiểm tra, chép MP4, SRT và TXT ra OUT, ghi sha256 vào post.json và đặt reviewed=false. Sau kiểm duyệt mới đổi reviewed=true, không chỉnh sửa tệp đã đóng gói. Không gửi nếu sai kênh, đã có bài, tin cũ, thiếu kiểm chứng, không đủ thời gian hoặc có phí.

    python3 "$pub" plan "$key"
    python3 "$pub" submit "$key"
    python3 "$pub" status "$key"

Chỉ submit sau plan thành công và duy nhất một lần. Chỉ gửi trong lượt chuẩn bị khi còn hơn 11 phút. API dùng private + publishAt theo UTC, có khai báo nội dung tổng hợp, tắt thông báo người đăng ký. Đọc id, channel, api_time, processing, privacy và status. Phải có scheduled và đúng giờ mới báo đã hẹn. Phải processed và public mới báo công khai. Nếu còn chờ, kiểm tra bằng status, lượt kế tiếp recent xác nhận lại. Nếu lỗi, kể cả quota, invalid_grant, uploadLimitExceeded, trạng thái chưa rõ, giữ tệp và báo lý do, không tự bù, không thử gửi lần hai, không tự đổi công cụ, quyền hay gói. Đường dẫn tải cho người dùng chỉ ở /codex/browser/projectless/0009-https-github-com-artemnovitckii-claude-animation/output/ với tên mã và phần mở rộng. Giữ nguồn và sản phẩm, dọn các JPEG tại frames và tệp tạm do phiên này tạo sau xác minh để tiết kiệm dung lượng.
