from pathlib import Path
import json,os
p=Path(os.environ['OUT'])/'tantara-60s.mp4'
title='Tantara | Bật phim vì Song Hye Kyo, bạn có tua qua 6 tập tuổi thơ? #Shorts'
rank='https://www.netflix.com/tudum/top10/vietnam/tv?week=2026-12-13'
film='https://www.netflix.com/vn/title/81987920'
article='https://tuoitre.vn/song-hye-kyo-tro-lai-voi-tantara-giac-mo-ruc-ro-giua-mot-thoi-tam-toi-100261217101037656.htm'
desc=f"""Bạn mở Tantara vì Song Hye Kyo và Gong Yoo. Rồi bộ phim dành gần sáu tập để kể về tuổi thơ ở Haju. Nếu chỉ giữ lại một cảnh, bạn chọn cảnh nào? Vì sao?

Sáu tập đầu dài tổng cộng 5 giờ 04 phút theo số phút Netflix hiển thị (54 + 45 + 50 + 50 + 50 + 55). Phim đứng đầu bảng phim bộ Netflix Việt Nam trong tuần kết thúc ngày 13/12/2026.

Trong phim, bọn trẻ đi xem biểu diễn ở tập 2 và buôn bán kiếm sống ở tập 3. Đảo thứ tự hai chuyện này là giả định của Phim Trong 60s để thử xem cách dựng thay đổi cảm nhận ra sao.

Nguồn
Netflix Việt Nam · Tóm tắt và thời lượng từng tập
{film}
Netflix Tudum · Top 10 phim bộ tại Việt Nam
{rank}
Tuổi Trẻ · 17/12/2026 · Thời lượng dành cho tuyến nhân vật nhỏ tuổi
{article}

Video có sử dụng AI. Đồ họa 3D minh họa và nhạc gốc. Giọng đọc tiếng Việt tổng hợp bằng Piper vi_VN-vais1000-medium, xử lý và phối âm lại cho video. Dữ liệu VAIS-1000 (CC BY 4.0)
https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus
https://creativecommons.org/licenses/by/4.0/

#Tantara #SongHyeKyo #GongYoo #PhimTrong60s"""
data=dict(slot='20261219-special-tantara-yt',type='special',film='Tantara',original='Tantara (2026)',category='dien_anh',hook='Sáu tập tuổi thơ, bạn có tua không?',source=film,trend_source=rank,trend_date='2026-12-13',press_source=article,youtube_title=title,youtube_description=desc,file=p.name,made_for_kids=False)
Path('post.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
transcript='\n\n'.join(' '.join(l) for l in json.loads(Path('script.json').read_text()))
text='PHIM TRONG 60s   /   TANTARA   /   19.12.2026\n\nYOUTUBE SHORTS\n'+title+'\n\n'+desc+'\n\nLỜI BÌNH\n\n'+transcript+'\n'
Path('noi-dung.txt').write_text(text)
print('title',len(title),'desc',len(desc.encode()))
