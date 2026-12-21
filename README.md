# Phim 60S

**Người tiếp quản bắt đầu tại [Bàn giao Phim 60S](docs/BAN-GIAO.md).** Xem [hướng dẫn API](docs/API.md), [mẫu cấu hình](config/api.example.json) và [dự án Ronaldo đã phát hành](work/cr7-moc-1000/README.md). Lệnh `python3 -B scripts/verify.py` kiểm tra ngoại tuyến. Bản sao không tự bật lịch hoặc cấp quyền đăng.

Bản sao cấu hình sản xuất, kiểm tra và hẹn đăng video của kênh **Phim 60S** trên Codex. Đối chiếu ba lịch Cloud ngày 21/12/2026 theo giờ Việt Nam. Mỗi video có bản dựng dọc 1080 × 1920 dài 60 giây, lời Việt, nhạc gốc, phụ đề gắn vào hình và tệp SRT.

| Kênh | Nội dung | Khởi động theo giờ Việt Nam | Giờ công khai dự kiến | Cổng đăng |
|---|---|---|---|---|
| YouTube @60giayss | Tin người nổi tiếng dạng Vox + low-poly | Cloud phút 28, Windows phút 20 | Đầu giờ kế tiếp | YouTube Data API v3 |
| YouTube @60giayss | Tin khác dạng vẽ bảng trắng | Cloud phút 58, Windows phút 50 | Phút 30 giờ kế tiếp | YouTube Data API v3 |
| Facebook Phim 60S | Bình phim | 05h, 08h, 12h, 15h, 18h, 20h | 07h30, 11h30, 14h, 17h, 20h, 22h | Upload-Post |

YouTube có 48 khung mỗi ngày, Facebook có 6 khung. Số bài đã phát hành phụ thuộc nguồn tin, quyền truy cập và hạn mức. TikTok do chủ kênh tự đăng. Instagram đã loại khỏi quy trình.

## Kho dự phòng

Lúc 05h00 giờ Việt Nam, bộ dựng lọc tin trong ngày. Khi không có bản tin mới đạt yêu cầu, bộ đăng có thể lấy một video tư liệu đã duyệt cùng phong cách. Mục tiêu là 720 bản mỗi kiểu. [Sổ tay vận hành](work/hourly/KHO.md) mô tả cách kiểm tra nguồn, đóng gói, chống trùng và truy vấn trạng thái. Mã nguồn công khai không chứa các video dự phòng hay quyền truy cập Google. Gói DuPhong.zip chuyển riêng cho chủ kênh. Chỉ bật một nơi đăng YouTube cùng lúc.

## Chạy YouTube trên Windows với GitHub Actions

Xem [hướng dẫn cài trên Windows](docs/WINDOWS.md) và [các lần kiểm thử](https://github.com/thang18042006-code/MinhHo/actions/workflows/studio-check.yml). GitHub kiểm thử mã và bộ đọc báo hai lần mỗi giờ. Windows dùng kết quả đúng khung để tự biên tập, dựng và hẹn đăng qua API YouTube. Bản cài mới mặc định khóa đăng. Không đưa mã OAuth lên GitHub. Sau khi chuyển, cần giữ máy Windows hoạt động và đăng nhập, có thể đóng Codex.

## Khôi phục nhanh

Dùng Linux, Python 3.12, Node.js 22 hoặc 24, npm, FFmpeg có libass, ImageMagick, Cairo, libsndfile, thư viện chạy Chromium, curl và unzip. Chạy tại thư mục gốc của bản sao. Thư mục mới phải trống. Có thể thay đường dẫn bằng đường dẫn tuyệt đối khác, không có dấu cách.

```bash
python3 -B scripts/verify.py
python3 -B scripts/restore.py /tmp/phim60s-khoiphuc
cd /tmp/phim60s-khoiphuc
bash scripts/install.sh
```

Bước khôi phục kiểm tra SHA-256 từng tệp, tạo thư mục làm việc mới, đổi đường dẫn và cập nhật mã kiểm tra của bộ gửi Facebook. Bước cài đặt tải các thư viện, trình duyệt và giọng Piper Việt. Bản sao chưa có mã truy cập, quyền đăng hay bộ hẹn tự chạy. [Hướng dẫn khôi phục và kết nối](docs/KHOI-PHUC.md) giải thích cách chạy thử, cấp quyền và sử dụng ba tác vụ của Codex.

## Thành phần

| Vị trí | Công dụng |
|---|---|
| [config/channels.json](config/channels.json) | Đối chiếu mã kênh, trang, lịch, chính sách gửi và định dạng |
| [config/automations](config/automations) | Câu lệnh, lịch iCalendar và múi giờ của ba tác vụ đang dùng tại thời điểm sao lưu |
| [work/hourly](work/hourly) | Tìm tin, chia khung 30 phút, kiểm tra trùng lặp và hẹn đăng YouTube |
| [work/hourly/BOARD.md](work/hourly/BOARD.md) | Bộ dựng bảng trắng dọc tự động theo lời kể |
| [work/daily](work/daily) | Chọn chủ đề bình phim, sản xuất và chạy Facebook riêng |
| [work/daily/direct](work/daily/direct) | Kết nối Google cục bộ, API, bộ gửi Facebook và kiểm thử |
| [animation-skills/codex/skills](animation-skills/codex/skills) | 15 kỹ năng hoạt hình đã tích hợp cho Codex |
| [.agents/skills/whiteboard-video](.agents/skills/whiteboard-video) | Kỹ năng vẽ tay, bộ dựng, hình bàn tay và trang xem trước |
| [brand](brand) | Ảnh đại diện, bìa kênh và bìa Súng Rỗng |
| [docs/QUA-TRINH.md](docs/QUA-TRINH.md) | Các giai đoạn triển khai, mẫu video và quy tắc biên tập |
| [archive](archive) | Lịch, công cụ và phương án cũ để tra cứu, không dùng cho lịch hiện tại |
| [docs/NGUON.md](docs/NGUON.md) | Nguồn gốc, phiên bản và giấy phép thành phần |

Không đưa bí mật, thông tin xác minh, phiên đăng nhập, dữ liệu khôi phục tài khoản, nhật ký thô, lịch sử trò chuyện, thư viện đã cài hoặc MP4 đã xuất vào Git. Dữ liệu chống trùng được rút gọn trong [config/history.seed.jsonl](config/history.seed.jsonl). Đây là dữ liệu mẫu ban đầu, cần đối chiếu lại với kênh trước khi đưa một bản khôi phục vào vận hành.

## Bản dành cho GitHub

Đầu ra được lưu trong thư mục output của bản khôi phục. Các ví dụ lưu trữ dùng tên kênh công khai hiện tại. Bản này đã bỏ ID dự án Google Cloud, tên tài khoản cá nhân cũ và đường dẫn của phiên Codex ban đầu.
