# Kết nối API cho Phim 60S

[Mẫu cấu hình công khai](../config/api.example.json) liệt kê địa chỉ, quyền, tên trường và thao tác cần thiết. [Cấu hình kênh](../config/channels.json) giữ ID đích. [Bộ kiểm tra](../scripts/check_api.py) đối chiếu hai tệp với mã thực thi. Không điền khóa vào các tệp này. Hệ thống lấy quyền từ OAuth cục bộ và kết nối Upload-Post của môi trường vận hành.

| Dịch vụ | Dùng vào việc gì | Nơi cấp quyền |
|---|---|---|
| YouTube Data API v3 | Xác minh kênh, đọc bài cũ, lên lịch và kiểm tra kết quả | Chủ kênh cấp Google OAuth trên máy vận hành |
| Upload-Post | Kiểm tra hạn mức, hàng đợi và lên lịch Facebook Reels | Kết nối Upload-Post trong Codex, đúng hồ sơ và Trang |
| GitHub REST API | Bộ Windows đọc kết quả kiểm thử của đúng phiên bản | Đọc công khai workflow `studio-check.yml` trên `main` |
| Ollama | Bộ Windows soạn bài bằng `qwen3:8b` | Chỉ trên máy, tại `http://127.0.0.1:11560/api/chat` |
| RSS, Piper và đồ họa | Tìm tin, đọc tiếng Việt, dựng và kiểm tra video | Nguồn công khai, bộ dựng và mô hình cài cục bộ |

## Kiểm tra an toàn

Tại thư mục gốc của bản sao, chạy `python3 -B scripts/check_api.py`. Bộ kiểm tra này hoạt động ngoại tuyến và dùng sáu phản hồi mô phỏng Upload-Post. Thành công ở đây chỉ xác nhận cấu hình và mã. Không cần khóa GitHub Actions, khóa AI trả phí hay token Meta.

Trên bản **đã khôi phục** và do chủ kênh kiểm soát, sau khi liên kết, dùng một trong các chế độ sau.

| Lệnh | Tác động |
|---|---|
| `python3 -B scripts/check_api.py --local` | Kiểm tra thư mục và quyền tệp OAuth. Không đọc nội dung tệp hoặc gọi mạng. |
| `python3 -B scripts/check_api.py --youtube` | Trao đổi OAuth và đọc thông tin kênh thật. Thư viện có thể lưu lại mã làm mới nếu Google cấp mã mới. Không bật lịch hoặc gửi video. |
| `python3 -B work/daily/direct/publish.py ready` | Xem cấu hình và trạng thái cho phép đăng ở máy này. Không xác nhận phiên Upload-Post hay số lượt còn lại. |

## YouTube Shorts

1. Chủ kênh dùng dự án Google Cloud hiện có đã bật **YouTube Data API v3**. Cần hai quyền [youtube.readonly và youtube.upload](https://developers.google.com/youtube/v3/guides/authentication). Dùng tài khoản quản lý đúng **Phim 60S @60giayss** với ID `UCjCCIszO8Ugosy3927DLXWw`. Khóa API thông thường không cấp quyền tải video.
2. Với ứng dụng Web, khai báo JavaScript origin `http://localhost:8766`. Chạy `python3 -B work/daily/direct/google_window.py` trên máy riêng và mở địa chỉ đó. Nhập Client ID và Client secret của ứng dụng Web trong cửa sổ cục bộ khi được yêu cầu. Đăng nhập và xác nhận hai quyền tại Google. Nếu dùng ứng dụng Desktop, chạy `python3 -B work/daily/direct/connect.py` và mở `http://127.0.0.1:8765/` với loại tệp tương ứng. Không đưa cổng này lên Internet. Dừng máy chủ cục bộ sau khi thiết lập.
3. [Mã OAuth](../work/daily/direct/platform_api.py) xác minh ID và tên kênh trước khi lưu. Thư mục `work/.phim60s-access/` dành riêng cho người vận hành, quyền 0700. Tệp `youtube.json` có quyền 0600. Không chép khóa cá nhân cho nhân viên. Việc liên kết lại gỡ trạng thái cho phép đăng trên máy đó. Chỉ bật sau khi hoàn thành [đối chiếu bàn giao](BAN-GIAO.md).
4. [Bộ YouTube](../work/hourly/hourly.py) đọc `channels`, `playlistItems` và `videos` qua API v3. Khi có quyền đăng, [vault.py](../work/hourly/vault.py) chọn bản theo khóa và mã bài đã duyệt. Hệ thống dùng [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert) với `uploadType=resumable`, giữ `privacyStatus=private`, đặt `publishAt` theo UTC, khai báo AI và tắt thông báo. Giữ URL phiên tải và phản hồi kỹ thuật ở máy riêng.
5. Chỉ kiểm tra lại bằng ID và giờ đăng. `scheduled` nghĩa là đã hẹn. Chỉ báo công khai khi kiểm tra thấy `public`. Với `uncertain`, lỗi 401/403, hết hạn mức hoặc `uploadLimitExceeded`, dừng gửi và kiểm tra Studio. Không mở phiên thứ hai cho cùng video. OAuth ở chế độ Testing có thể cần cấp lại sau 7 ngày.

## Facebook Reels

Trên Codex có kết nối Upload-Post, chủ kênh xác nhận hồ sơ `phimtrong60s` và Trang **Phim 60S** `1435839252956318`. Chỉ dùng `platforms=['facebook']` và `REELS`. Không dùng API Meta trực tiếp. Chạy Node độc lập không cung cấp kết nối này.

* Đọc [facebook.js](../work/daily/direct/facebook.js) và kiểm tra SHA-256 theo [hướng dẫn Facebook](../work/daily/README.md) trong **cùng bản khôi phục**. Đường dẫn xuất tệp thay đổi sẽ làm giá trị kiểm tra thay đổi. Không bỏ qua bước đối chiếu.
* Trong `functions.exec`, sau khi kiểm tra và nạp hàm `fb` theo hướng dẫn, dùng `const {remaining} = await fb(tools, 'check')`. Chế độ này chỉ đọc hồ sơ, Trang và hạn mức. `recent` đọc lịch sử từ dịch vụ và có thể cập nhật sổ cục bộ. Không in phản hồi đầy đủ.
* Khi vận hành, chỉ một lần `fb-stage` cho khóa mới đã duyệt. Chỉ chuyển cho bộ hẹn giờ khi trạng thái đúng là `pending_check`, còn lượt miễn phí sau khi trừ các bài đã giữ chỗ, tắt nâng gói tự động, lịch và hàng đợi đều trống tại giờ đích. Kiểm tra lịch sử và các lượt đang xử lý. Thiếu kết nối hoặc chưa rõ kết quả thì giữ tệp và dừng.
* [Bộ gửi](../work/daily/direct/facebook.js) dùng `upload_video` và gắn nhãn AI. Đối chiếu mã yêu cầu, mã công việc và lịch sử. Không đổi sang kênh khác khi có lỗi.

## Thu hồi và chuyển quyền

Chủ tài khoản cấp quyền tối thiểu cho người mới bằng tài khoản của họ. Sau khi xác nhận bàn giao, chủ tài khoản rà soát quyền cũ ở GitHub, Google, Codex và Upload-Post. Trước khi thu hồi, kiểm tra kết nối nào đang phục vụ lịch chính. Nếu từng đưa khóa vào Git, thu hồi và thay khóa ngay cả khi tệp đã xóa khỏi nhánh mới.
