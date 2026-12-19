# Phim Trong 60s – tiếp tục kết nối

Dùng dự án Google Cloud **Phim Trong 60s**, đã bật YouTube Data API v3 ngày 19/12/2026. Dùng đúng dự án này cho màn hình OAuth, quyền và ứng dụng Web Phim Trong 60s Web. Giữ nguyên dự án Tin 60s. Không tạo dự án thay thế để mở rộng hạn mức. Không bật thanh toán hay dùng thử.

- [Cấu hình OAuth](https://console.cloud.google.com/auth/overview)
- [Người dùng thử](https://console.cloud.google.com/auth/audience)
- [Hai phạm vi YouTube](https://console.cloud.google.com/auth/scopes) gồm youtube.readonly và youtube.upload
- [Ứng dụng OAuth Web](https://console.cloud.google.com/auth/clients)
- Facebook Reels dùng Upload-Post, hồ sơ phimtrong60s, chỉ Trang Phim 60S (1435839252956318). Không dùng API Meta trực tiếp. Không cần đăng ký nhà phát triển hoặc xác minh điện thoại để dùng kết nối hiện tại. Khi hết lượt miễn phí, YouTube vẫn đăng theo lịch.
- Trong Desktop này, dùng http://127.0.0.1:8765/ để liên kết. Nếu máy đã khởi động lại, chạy python3 /workspace/work/daily/direct/connect.py khi cần. Không gửi tệp hay mã qua chat. Không đưa tệp chứa bí mật vào thư mục phát hành.
- Xem tình trạng bằng python3 /workspace/work/daily/direct/publish.py ready và đối chiếu hai kết nối bằng lệnh check sau khi bật. Giữ nguyên bài đã hẹn. Không đăng video thử.

Chỉ quản lý YouTube @60giayss và Facebook Page Phim 60S 1435839252956318. Facebook có 6 khung mỗi ngày. YouTube có 48 khung xen kẽ hai kiểu dựng mỗi 30 phút.

## YouTube đã xác minh ngày 19/12/2026

YouTube đã xác minh kênh Phim 60S (@60giayss). Mã kênh UCjCCIszO8Ugosy3927DLXWw khớp cả tên cũ khi đối chiếu ngày 19/12 và hai video dL2AmeUxWIY cùng -lBClPfoUHs. Tác vụ chỉ dùng mã đã xác minh. Dự án OAuth hiện ở chế độ thử nghiệm, mã làm mới thường hết hiệu lực sau 7 ngày. Không dùng ứng dụng Desktop để chuyển hướng nếu trình duyệt không hỗ trợ. Cửa sổ Google Identity Services đã hoạt động với ứng dụng Web.

Khi hết hạn, chạy python3 /workspace/work/daily/direct/google_window.py nếu chưa có dịch vụ tại cổng 8766. Trong Desktop mở http://localhost:8766/ và chọn Kết nối với Google. Hệ thống dùng lại ứng dụng đã xác minh mà không yêu cầu nhập lại khóa. Quay lại bảng điều khiển ở cổng 8765, tải lại trang và bật đăng theo lịch sau khi hai kênh đã liên kết. Kiểm tra lại bằng publish.py check. Không tự đăng bù.
