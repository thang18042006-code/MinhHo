# Ronaldo và mốc 1.000 bàn

[Mẫu đã công khai trên Phim 60S](https://www.youtube.com/shorts/hAMj-LyTwQc) · [Kịch bản, nguồn và ghi công](nguon-va-loi.txt)

Đây là dự án độc lập đã phát hành. Số liệu chốt ngày 21/12/2026. Giữ nguyên hai cách đếm bàn thắng trong tư liệu. Không đưa lại dự án vào hàng chờ. Bản này minh họa cách dựng sân, bóng, cúp và đường bóng bằng Three.js, ghép phụ đề theo giọng Piper và phối nhạc 144 BPM. Không kèm bản ghi của bên thứ ba hoặc mã đăng một lần.

## Thử trong thư mục khôi phục sạch

Cài theo [hướng dẫn bàn giao](../../docs/BAN-GIAO.md) rồi chạy từ thư mục gốc đã khôi phục trên Linux hoặc WSL. Lệnh đầu kiểm tra thư mục đích. Mỗi lần dựng lại bắt đầu trong một bản thử mới để tránh dùng khung hình cũ.

```bash
set -e
source work/daily/env.sh
cd work/cr7-moc-1000
bash prepare.sh
"$KIT/.venv/bin/python" -B voice.py
"$KIT/.venv/bin/python" -B music.py
bash build.sh
```

Xem `review/contact.jpg`, kiểm tra `voice.srt` và nghe `mix.wav`. Để xuất riêng một bản thử sau khi đã kiểm tra, dùng các lệnh sau trong cùng thư mục.

```bash
bash render.sh
bash mux.sh
../../.agents/skills/whiteboard-video/.venv/bin/python -B qc.py
```

`qc.py` cần Pillow và NumPy, kiểm tra 1.440 hình, 20 đoạn phụ đề, tiếng và thời lượng. Quy tắc 20 đoạn này chỉ dùng cho mẫu Ronaldo. Tệp MP4 ở thư mục thử. Các lệnh trên không hẹn giờ và không tải lên kênh.
