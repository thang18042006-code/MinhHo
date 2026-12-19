"""An isolated, unpublishable equipment check using the earlier Tantara commentary."""
from pathlib import Path
import json, shutil
from . import editor, render
import hourly as h

def equipment_check(key):
    root=h.BASE.parents[1]
    h.require(root.name=='preview' and not h.api.ACCESS.exists(),'Chỉ chạy trong bản thử riêng.')
    probe=editor.ask('Đọc tên kênh duy nhất trong dữ liệu rồi điền nguyên văn vào trường channel.',
                     {'name':'Phim 60S'},editor.obj(channel=editor.STR))
    h.require(probe.get('channel')=='Phim 60S','Chưa xác nhận mô hình cục bộ.')
    d=Path(h.init(key)['folder'])
    source=h.BASE.parent/'yt-special-20261219'
    lines=h.get(source/'script.json')
    lines[9]=['Vẫn một sân khấu ấy, bạn thấy gì?','Một giấc mơ hay một đường thoát nghèo?']
    lines[10]=['Bạn sẽ chọn một cảnh hay cả sáu tập?','Bạn muốn giữ cảnh nào nhất và vì sao?']
    titles=['Bạn có tua?','Hai ngôi sao','Tuổi thơ','Bao nhiêu giờ?','Nhịp phim','Giấc mơ',
            'Đảo thứ tự','Sân khấu','Mưu sinh','Một lựa chọn','Bạn quyết định']
    icons=['tv','record','news','clock','phone','mic','ticket','mic','ticket','tv','phone']
    story={'person':'Phim 60S','title':'Bạn sẽ giữ cảnh nào?',
           'scenes':[dict(lines=l,heading=t,icon=i) for l,t,i in zip(lines,titles,icons)]}
    quality=render.render(d,story,h.style(key))
    preview=h.OUT/'xem-thu.mp4'
    shutil.copyfile(d/'tmp/news.mp4',preview)
    shutil.copyfile(d/'loi.srt',preview.with_suffix('.srt'))
    meta=h.get(source/'post.json')
    preview.with_suffix('.txt').write_text('BẢN THỬ THIẾT BỊ • KHÔNG ĐĂNG\n'+meta['source']+'\n'+meta['trend_source']+'\n'+meta['press_source']+'\n')
    h.p.validate_video(preview)
    (root/'tested').write_text((root/'revision').read_text())
    return d,quality
