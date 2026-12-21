# Tiếp quản Phim 60S

**Mốc bàn giao 21/12/2026, giờ Việt Nam.** Ba tác vụ Cloud đang bật khi đối chiếu. Việc tải mã nguồn không tắt lịch cũ. Trước khi chuyển máy, giao một người phụ trách kiểm tra lịch thực tế, bài đã hẹn và quyền trên từng nền tảng.

## Bắt đầu trên máy mới

1. Lấy mã nguồn tại [MinhHo](https://github.com/thang18042006-code/MinhHo). Chọn một bản đã kiểm tra, ghi lại mã commit bằng `git rev-parse HEAD`.
2. Dùng Linux hoặc WSL với Python 3.12, Node.js 22 hoặc 24 và Bash. Chạy các lệnh dưới đây từ thư mục gốc. Hai lệnh kiểm tra đầu tiên chạy ngoại tuyến. Lệnh khôi phục tạo một thư mục riêng, không ghi đè máy đang chạy.
3. Xem [cách kết nối và kiểm tra API](API.md) trước khi cấp quyền. Người dựng và kiểm tra ngoại tuyến không cần quyền xuất bản.

```bash
set -e
python3 -B scripts/scan.py
python3 -B scripts/verify.py
dest=$(mktemp -d /tmp/phim60s-test-XXXXXXXX)
python3 -B scripts/restore.py "$dest"
cd "$dest"
python3 -B scripts/check_api.py
```

Thư mục này dành cho thử nghiệm. Dùng đường dẫn riêng, bền vững khi triển khai. [Hướng dẫn cài bộ dựng](KHOI-PHUC.md) có danh sách phụ thuộc. Lệnh `bash scripts/install.sh` tải các gói và mô hình. Trên Windows, xem [bộ cài WSL](WINDOWS.md). Không bật đăng trên bản thử.

## Một lịch cho mỗi công việc

| Lịch Cloud | Phạm vi | Điểm vào |
|---|---|---|
| [Kho buổi sáng](../config/automations/morning.json) lúc 05h00 | Lập 48 khung, kiểm tra hai nguồn, dựng trước. Chỉ lưu kho. | [production.py](../work/hourly/production.py) và [KHO.md](../work/hourly/KHO.md) |
| [Tin sao](../config/automations/youtube.json) phút 28 và 58 | Phút 28 chuẩn bị Vox + low-poly cho giờ tròn kế tiếp. Phút 58 chuẩn bị bảng trắng cho giờ rưỡi kế tiếp. | [checkin.py](../work/hourly/checkin.py), [vault.py](../work/hourly/vault.py), [hourly.py](../work/hourly/hourly.py) |
| [Bình phim](../config/automations/facebook.json) lúc 05h, 08h, 12h, 15h, 18h, 20h | Lần lượt hẹn 07h30, 11h30, 14h, 17h, 20h, 22h. Chỉ Facebook Reels. | [Quy trình Facebook](../work/daily/README.md) và [bộ gửi](../work/daily/direct/facebook.js) |

Các tệp JSON lưu lịch và yêu cầu biên tập để tra cứu. `auto_enable_on_restore` bằng `false`. Mốc phút 20 và 50 chỉ dành cho bộ Windows. GitHub Actions kiểm tra mã, RSS và đóng gói. Không đặt quyền kênh trong quy trình GitHub.

**Quy tắc cho video mới.** Một câu hỏi cụ thể trong 3 giây đầu. Bốn chương ngắn lần lượt nêu sự kiện và nguồn (3–15 giây), hai cách nhìn (15–35), chi tiết đổi góc nhìn (35–50) và câu hỏi cần lý do (50–60). Mỗi chương dùng nhãn riêng, hình minh họa và tín hiệu âm thanh tự soạn. Đây là yêu cầu biên tập trong ba lịch Cloud. Chưa có kiểm duyệt tự động bảo đảm mọi màu sắc và âm thanh khớp mẫu tham khảo. Giữ năm gốc và nhãn TƯ LIỆU. Video mới về tin tức cần hai bài độc lập còn trong hạn 48 giờ lúc phát.

## Dữ liệu cần giữ khi đổi máy

| Vị trí ở máy vận hành | Cần giữ |
|---|---|
| `work/hourly/checkins/`, `work/hourly/state/`, `work/hourly/history.jsonl` | Khung đã nhận, lần gửi, kết quả và trường hợp chưa rõ |
| `work/daily/direct-state/`, `work/daily/history.jsonl` | Lịch Facebook, phim đã làm, mã xác nhận và các video làm riêng |
| `work/reserve/ready/`, `used/`, `briefs/`, `day/` bên trong `work/reserve/` | Kho thành phẩm, dấu đã dùng, kịch bản và kế hoạch |
| Thư mục dự án và đầu ra riêng | MP4, SRT, mô tả, nguồn, kết quả kiểm tra |

Chuyển dữ liệu vận hành qua kho riêng do chủ kênh quản lý. Giữ nguyên bản gốc. Bản Git chỉ có lịch sử mẫu ban đầu. Không dùng nó thay sổ đang chạy. Không đưa thông tin đăng nhập, bản nháp hay kho video lên Git. Kho riêng chụp tại thời điểm bàn giao có 26 bản mỗi kiểu, có thể đã thay đổi khi nhận. Danh mục đi kèm chỉ dùng để đối chiếu.

1. Khi chủ kênh quyết định chuyển, dừng khởi chạy lượt mới trên máy cũ cho đúng nền tảng, đợi lượt đang chạy kết thúc và sao lưu trạng thái mới nhất. Giữ nguyên bài đã hẹn trên nền tảng.
2. Kiểm tra sổ trên máy mới, xác nhận kênh và Trang. So với YouTube Studio, lịch, lịch sử và hàng đợi Upload-Post. Với YouTube đã được chủ kênh bật quyền, dùng `python3 -B work/hourly/vault.py sync` để đánh dấu mục đã dùng và `python3 -B work/hourly/vault.py inventory` để đếm lại. Kiểm tra phần sổ máy cũ vượt quá phạm vi API trả về.
3. Chỉ cho máy mới chạy từ khung kế tiếp đã xác nhận còn trống. Mỗi khung lấy duy nhất một khóa theo giờ đăng. Không chạy thử `checkin.py` trên máy thật. Không đăng bù. Đã gửi, có lỗi hoặc mất phản hồi thì giữ chỗ và tra trạng thái, không gửi lại.
4. Nếu cần quay lui, dừng máy mới trước, đối chiếu những lượt vừa phát sinh và chuyển lại sổ mới nhất. Không mở đồng thời hai bộ đăng.

### Mốc để đối chiếu

* [Video Ronaldo](https://www.youtube.com/shorts/hAMj-LyTwQc) đã phát hành riêng. [Mã dựng, nhạc và nguồn](../work/cr7-moc-1000/README.md) chỉ dùng để học và kiểm thử.
* [Tin Beau Greaves](https://www.youtube.com/shorts/ejYODy-QoZ0) khung 07h00 ngày 21/12 đã công khai. Khung 07h30 cùng ngày dừng trước khi gửi. Không tiếp tục bản nháp hoặc đăng bù.
* Đối chiếu cả Súng Rỗng và bản Đình Bắc đã xử lý riêng. Không chạy các trình gửi một lần trong tài liệu lưu trữ.
