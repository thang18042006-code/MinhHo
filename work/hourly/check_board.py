"""Local, isolated integration check. No YouTube requests or outputs to the channel."""
import hourly as h
from unittest.mock import patch
import tempfile,shutil
src=h.BASE.parent/'yt-special-20261219'
result=h.BASE/'checks/board'
with tempfile.TemporaryDirectory(dir=h.BASE) as tmp:
    key='yt-20310102-1630'
    root=h.Path(tmp);base=root/'hourly';base.mkdir()
    (root/'yt-special-20261219').symlink_to(src)
    (root/'vox').symlink_to(h.BASE.parent/'vox')
    with patch.multiple(h,BASE=base,STATE=base/'state',OUT=root/'out'),patch.object(h.api,'wire',side_effect=AssertionError):
        assert h.init(key)['style']=='whiteboard'
        d=root/key
        assert not (d/'film.js').exists()
        post=h.get(src/'post.json')
        post.update(slot=key,style='whiteboard',event='Test local',person='Test',trend_date=h.now().date().isoformat(),source_date='2026-12-13')
        h.api.atomic(d/'post.json',post)
        for x in ('loi.srt','times.json','boards/render.json','tmp/news.mp4'):shutil.copyfile(result/x,d/x)
        print(h.pack(key))
        post=h.get(d/'post.json');post['reviewed']=True
        h.api.atomic(d/'post.json',post)
        row,_,_=h.build(key)
        print(row['style'],row['publish_at'])
        post['style']='vox_lowpoly'
        h.api.atomic(d/'post.json',post)
        try:h.build(key)
        except h.Stop as e:print('Đã chặn sai phong cách',str(e))
        else:raise AssertionError('style')
        h.api.wire.assert_not_called()
