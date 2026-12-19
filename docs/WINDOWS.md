# Phim 60S trên Windows và GitHub Actions

Sau khi cài, máy Windows tự tìm tin, biên tập, dựng và hẹn công khai lên **Phim 60S @60giayss**. Bạn có thể tắt Codex. Máy phải bật, có mạng và đã đăng nhập Windows. Có thể khóa màn hình. Khi khởi động lại, tác vụ chạy tiếp sau khi đăng nhập. Không cần tự đăng nhập Windows bằng mật khẩu lưu trong tập lệnh.

## Bắt đầu trên máy của bạn

1. Dùng Windows 11 x64, WSL 2 và Ubuntu 24.04. Nên có ít nhất 24 GB RAM cho máy, dành được 12 GB cho WSL, 4 nhân CPU, ổ trống 30 GB trở lên. AI chạy tại máy nên tốc độ phụ thuộc phần cứng. Nếu thiếu WSL, mở PowerShell quản trị, chạy `wsl --install -d Ubuntu-24.04`, khởi động lại nếu Windows yêu cầu, mở Ubuntu tạo người dùng Linux thường và mật khẩu. Kiểm tra bằng `wsl -l -v`. Đặt máy không ngủ khi cắm sạc.
2. Tải **Phim60S-Windows** trong phần Artifacts của lượt đẩy mã gần nhất đã đạt ở [Actions](https://github.com/thang18042006-code/MinhHo/actions/workflows/studio-check.yml). GitHub yêu cầu đăng nhập để tải. Bản này lưu 30 ngày. Có thể tạo lại bằng Run workflow mà không đăng video. Giải nén **Phim60S-Windows.zip** ở ổ đĩa cục bộ, chẳng hạn `C:\Phim60S`. Mở **Phim60S.cmd**, chọn **1**. Bước này cài thư viện Ubuntu, mô hình Ollama Qwen3 8B khoảng 5,2 GB, giọng Việt và bộ dựng. Ubuntu có thể hỏi mật khẩu sudo của bạn. Chỉ nhập trong cửa sổ máy bạn. Không có đăng ký API trả phí.
3. Chọn **2**. Mở [ứng dụng OAuth web](https://console.cloud.google.com/auth/clients) của dự án Phim Trong 60s đã bật YouTube Data API v3, có nguồn JavaScript được phép là `http://localhost:8766`. Chỉ nhập Client ID và Client secret vào cửa sổ cục bộ tại chính địa chỉ này. Chọn tài khoản quản lý Phim 60S rồi cho phép youtube.readonly và youtube.upload. Khi đã xác nhận kênh, đóng cửa sổ kết nối. Không gửi khóa qua tin nhắn hay đẩy lên GitHub. Nếu Google không còn hiển thị khóa cũ, dùng khóa mới của ứng dụng do chủ tài khoản quản lý và giữ kết nối cũ cho đến khi chuyển xong.
4. Chọn **3** để kiểm tra đúng kênh và dựng thử mà không gửi lên YouTube. Bản thử kiểm tra mô hình AI cục bộ và dựng lời bình Tantara có sẵn để bạn kiểm tra thiết bị kể cả khi thiếu tin mới. Bản này được cách ly và không thể gửi lên kênh. Xem và nghe bản thử trước khi chuyển. **Giữ nguyên tác vụ Codex trong thời gian thử**.
5. Sau khi bản thử đạt, tạm dừng riêng tác vụ **Tin sao YouTube mỗi nửa giờ** trong Codex. Đợi lượt đang chạy kết thúc. Kiểm tra các bài đã hẹn trong YouTube Studio và [trạng thái GitHub Actions](https://github.com/thang18042006-code/MinhHo/actions/workflows/studio-check.yml). Chọn **4**, rồi **K** để cho phép đăng công khai. Chỉ bật trên một máy. Facebook vẫn theo lịch cũ. Không đăng TikTok, Instagram hay sử dụng Upload-Post cho YouTube.
6. **5** đọc trạng thái và nhật ký, **7** mở thư mục thành phẩm. **6** khóa các lượt tới và xóa tác vụ Windows. Tệp và bài đã gửi vẫn giữ nguyên. Lượt đã bắt đầu truyền có thể đã được YouTube nhận, hãy kiểm tra Studio trước khi chuyển lại. Khi cấp quyền lại qua bước 2, cần bật lại bước 4 sau khi kiểm tra.

## Đồng hồ và điểm kiểm tra

| Giờ Việt Nam | Phần việc |
|---|---|
| Phút 12 và 42 | GitHub Actions kiểm tra mã, bộ hẹn, chống gửi trùng, trình cài và khả năng đọc RSS cùng nội dung báo hiện tại. |
| Phút 20–29 và 50–59 | Windows kiểm tra kết quả GitHub qua API công khai mỗi hai phút trong cửa sổ. Ưu tiên kết quả đúng khung. Nếu GitHub chạy trễ, cần có kiểm thử thành công cho đúng phiên bản trên main. Windows chạy lại kiểm thử phần mềm và đọc trực tiếp các báo trước khi dựng. Nếu GitHub không truy cập được hoặc kiểm tra tại máy thất bại, máy bỏ lượt. Chạy thủ công trên GitHub không thể đăng. |
| Đầu giờ kế tiếp | Dự kiến công khai một video Vox và low-poly 3D. |
| Phút 30 của giờ kế tiếp | Dự kiến công khai một video vẽ bảng trắng khác. |

Bản thử và máy đăng sử dụng mã cố định từ gói đã tải. GitHub không được gửi lệnh thực thi tới máy. Để cập nhật từ bản be3da0a, chọn 6 ở gói cũ và đợi lượt đang làm kết thúc. Mở gói mới, chọn 1 để cập nhật rồi 3 để thử lại. Không cần kết nối Google lại nếu quyền còn hạn. Bộ cài giữ lịch sử, video, mẫu giọng và quyền đăng, tạo bản dự phòng mã cũ và yêu cầu bật lại bằng 4. Không chạy song song hai phiên bản.

## Giới hạn

- [GitHub Actions](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#actions) chỉ kiểm thử phần mềm trên máy GitHub. Máy Windows đảm nhiệm toàn bộ việc sản xuất, lưu trữ và đăng. Không đăng ký máy cá nhân làm runner của kho công khai. [Lịch GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) có thể chậm hoặc bỏ lượt. GitHub có thể tắt lịch kho công khai sau 60 ngày không có hoạt động. Bật lại trong Actions nếu cần.
- 48 khung mỗi ngày là mức tối đa. Bỏ lượt khi kiểm thử chưa đạt, RSS bị chặn, API GitHub bị giới hạn, máy chậm, thiếu hai báo khác nhau trong 48 giờ, tin đã dùng, kiểm duyệt thất bại, còn tối đa 11 phút trước giờ phát hoặc YouTube giới hạn. Không đăng bù. Trạng thái scheduled nghĩa là đã hẹn, published nghĩa là đã xác nhận công khai.
- AI chọn và đối chiếu tin, so từng đoạn dẫn với văn bản thật và kiểm tra lại nội dung bằng cùng mô hình. Đây là kiểm tra tự động có thể mắc lỗi. Đồ họa chỉ dùng các đồ vật dựng sẵn. Không có hoạt hình người nổi tiếng, ảnh phim hay giả giọng. Lời Việt, nhạc và phụ đề được dựng ở máy.
- [Google OAuth ở chế độ Testing](https://developers.google.com/identity/protocols/oauth2#expiration) thường cấp mã làm mới 7 ngày với quyền YouTube. Chủ dự án cần xem lại Audience và yêu cầu xác minh của Google để dùng lâu dài. Không tự chuyển chế độ, thêm thanh toán hay thay đổi hạn mức. [Hạn mức API](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits) và giới hạn tải lên của kênh là hai điều kiện riêng.
- Trạng thái trong `/opt/phim60s/live/work/hourly/state`, kết quả ở `/opt/phim60s/live/output`, nhật ký ở `/opt/phim60s/events.log`. Bản thử nằm riêng tại `/opt/phim60s/trial.*`. Tệp OAuth chỉ ở `/opt/phim60s/live/work/.phim60s-access`, giới hạn quyền tài khoản Linux, không chia sẻ thư mục này. Kiểm tra cả dung lượng trống trên ổ Windows và trong WSL. Máy dừng dựng khi WSL còn dưới 4 GiB. Chủ máy cần lưu trữ hoặc di chuyển thành phẩm định kỳ, không xóa nhật ký chống trùng.

## Tạo lại gói từ phiên bản đã kiểm tra

Ở bản sao Git sạch, chạy `python3 -B scripts/windows/bundle.py ../Phim60S-Windows.zip`. Gói không có khóa, dữ liệu đăng nhập, kết quả thật hay các mô hình lớn. Không chạy tập lệnh từ bản sao đã sửa hoặc nguồn không tin cậy.
