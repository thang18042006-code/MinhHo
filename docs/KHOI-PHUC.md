# Khôi phục và kiểm tra

## 1. Tạo bản làm việc độc lập

Từ thư mục gốc của bản sao, chạy những lệnh trong README. Dùng một đường dẫn mới, chẳng hạn /tmp/phim60s-khoiphuc để thử. Khi chạy lâu dài, chọn một thư mục bền vững trên ổ đĩa. Trình khôi phục từ chối ghi đè lên thư mục có dữ liệu. Nó không chỉnh tài khoản hay sửa lịch đã có.

- scripts/verify.py kiểm tra tệp, ba lịch, kênh, SHA-256 bộ gửi Facebook, đúng 48 khung trong ngày có đổi tháng và các bài kiểm thử mô phỏng. Kiểm thử dùng tệp MP4 thật của bài 11h30 ngày 19/12 sẽ tự bỏ qua nếu máy mới thiếu tệp này.
- scripts/restore.py dựng lại đường dẫn, các liên kết nội bộ, thư mục trạng thái trống và hạt giống chống đăng trùng.
- scripts/install.sh tạo hai môi trường Python riêng cho Piper và Whiteboard Video, cài Playwright, Three.js, HyperFrames và đăng ký 15 kỹ năng tại .agents/skills trong thư mục mới. Whiteboard Video đã nằm trong cùng thư mục. Máy Linux cần thư viện hệ thống để chạy Chromium, Cairo, libass, libsndfile và OpenCV. Dùng CPU và SwiftShader. Không cần CUDA.
- Tệp ONNX được tải từ địa chỉ trong config/dependencies.json và đối chiếu SHA-256. Mô hình tiếng Anh Kokoro và Parakeet tùy chọn của hai kỹ năng khác không thuộc luồng tiếng Việt. Xem animation-skills/kit/setup.sh nếu cần.
- Khi mở một phiên Codex mới, chọn chính thư mục đã khôi phục làm không gian làm việc. Các công cụ dùng đường dẫn của bản đã khôi phục. Đừng lấy lệnh từ một bản ở thư mục khác.

## 2. Chạy thử cục bộ

Chạy từ gốc của bản **đã khôi phục**, sau khi cài xong. Bài thử dùng âm thanh dự án Tantara để chạy thử hai bộ dựng, không gửi đi và không dùng làm bài mới.

```bash
source work/daily/env.sh
root="$PWD"
cd work/yt-special-20261219
"$KIT/.venv/bin/python" speak.py
"$KIT/.venv/bin/python" mix.py
bash test.sh 1.1 13.8 30.7 48.2 54.2
cd "$root/work/hourly/checks/board"
py="$root/.agents/skills/whiteboard-video/.venv/bin/python"
"$py" ../../board.py prepare
"$py" ../../board.py render
bash qc.sh
cd ../..
python3 -B check_board.py
```

Kiểm tra các ảnh tại work/yt-special-20261219/stills và bảng khung hình work/hourly/checks/board/tmp/filmstrip.jpg. Bản thử vẽ tay được lưu trong cùng thư mục tmp với tên news.mp4. Số khung dự kiến là 1.440, cả tiếng và hình dài 60 giây. Bảng trắng dùng bộ dựng của Cuongyd196 với hình vector nguyên bản, vùng vẽ tự tính theo phụ đề và giọng đọc Piper tại máy.

## 3. Khôi phục quyền nếu thay máy

Bản sao cố ý để chế độ gửi tắt. Nếu chỉ cần xem mã, dựng thử hoặc bảo quản dự án thì dừng ở bước trên. Nếu hệ thống đang hoạt động ổn định, không chạy đồng thời một bản thứ hai.

**YouTube** dùng Google Cloud và YouTube Data API v3. Kết nối lại bằng tài khoản quản lý Phim 60S, mã UCjCCIszO8Ugosy3927DLXWw và tên @60giayss. Xem work/daily/direct/owner-setup.md. Tạo hoặc dùng lại OAuth Web theo cấu hình đã được chủ kênh cấp. Kiểm tra origin http://localhost:8766, phạm vi youtube.upload và youtube.readonly. Chỉ điền thông tin vào giao diện cục bộ. Không để lộ hai cổng OAuth ra Internet. Chạy hai tiến trình ở hai terminal, từ gốc bản khôi phục.

```bash
python3 work/daily/direct/connect.py
```

```bash
python3 work/daily/direct/google_window.py
```

Truy cập http://localhost:8766/ trên cùng máy để đăng nhập, chọn đúng kênh, sau đó kiểm tra http://127.0.0.1:8765/ và bật quyền khi đã sẵn sàng. Kiểm tra kết nối bằng lệnh chỉ đọc.

```bash
python3 work/daily/direct/publish.py ready
python3 work/daily/direct/publish.py check
python3 work/hourly/hourly.py ready
```

Mã làm mới của dự án Google ở chế độ thử nghiệm có thể hết hạn sau bảy ngày. Trình kết nối lưu thông tin nhạy cảm riêng trong work/.phim60s-access, thư mục bị loại khỏi Git. Không sao chép tệp này giữa các kho.

**Facebook** dùng kết nối Upload-Post trong Codex, hồ sơ phimtrong60s và Trang Phim 60S 1435839252956318. Trong Codex kiểm tra list_users, get_facebook_pages, hạn mức miễn phí và lịch. Không cần xác minh điện thoại hay bật Meta API trực tiếp cho luồng này. Bộ gửi work/daily/direct/facebook.js chạy với công cụ của Codex, không phải ứng dụng Node độc lập.

## 4. Khôi phục lịch đúng một lần

1. Đọc ba tệp youtube.json, morning.json và facebook.json trong config/automations **trong thư mục khôi phục**. Kiểm tra tên, prompt, schedule, timing_mode và múi giờ. Lệnh khôi phục đã cập nhật đường dẫn của ba tác vụ và mã kiểm tra bộ gửi Facebook. Nếu thay đổi mã nguồn sau khi khôi phục, đọc lại trước khi tin cậy mã kiểm tra mới.
2. Kiểm tra danh sách tác vụ có sẵn của chủ kênh trong Codex. Giữ tác vụ đang chạy nếu không di chuyển. Khi chuyển máy, tạm dừng bản cũ vào thời điểm thích hợp, đối chiếu hàng đợi, bài đã phát hành và các lượt chưa xác nhận.
3. Dùng Codex Automations để cập nhật từng tác vụ hiện có, hoặc bổ sung đúng tác vụ còn thiếu sau khi đối chiếu cả ba lịch. Đặt mốc khởi động sắp tới đúng ngày và phút, múi giờ Asia/Ho_Chi_Minh. Không chạy lại mốc lịch sử. Kiểm tra môi trường thực thi, kết nối, giờ kế tiếp và chỉ bật một bản cho từng công việc. GitHub tự lưu tệp, còn lịch chạy do Codex quản lý.
4. Kiểm tra bài bằng mã video hoặc mã tác vụ. YouTube chỉ được coi đã công khai khi uploadStatus là processed và privacyStatus là public. Lệnh recent của từng quy trình dùng để theo dõi lịch cũ. Khi trạng thái chưa rõ, không gửi lại. Không chuyển lịch bài tồn sang khung khác.

## 5. Vận hành

- YouTube trên Cloud chạy trước 32 phút. Bộ Windows riêng chạy trước 40 phút. Phải còn hơn 11 phút khi gửi. Trên Cloud, 23h28 chuẩn bị bài 00h00 ngày sau, 23h58 chuẩn bị bài 00h30 ngày sau. Khung lỡ sẽ không làm đảo kiểu của các khung còn lại.
- Facebook chạy độc lập. Dùng fb-stage để ghi nhận lượt, chỉ gửi khi trạng thái pending_check và đủ lượt miễn phí. Đây là luồng của work/daily, không dùng submit của quy trình cũ.
- Nhật ký khôi phục là bản rút gọn, không chứa mã yêu cầu đang hoạt động. Đồng bộ lại thông tin từ chính các nền tảng trước khi đăng tiếp. Không tự đăng lại theo lịch cũ trong archive.
- Cần theo dõi dung lượng ổ đĩa. Giữ đầu ra đã duyệt và dữ liệu chống trùng. Chỉ dọn bộ nhớ tạm do chính lượt đó tạo sau khi kiểm tra thành phẩm.
