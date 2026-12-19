"""Use a published fixture in a temporary sandbox to test only local packing and validation."""
from pathlib import Path
from unittest.mock import patch
import json, os,shutil,tempfile
import hourly as h
key='yt-20310102-1600'
src=h.BASE.parent/'yt-special-20261219'
with tempfile.TemporaryDirectory(dir=h.BASE) as td:
    root=Path(td)
    (root/'yt-special-20261219').symlink_to(src)
    (root/'vox').symlink_to(h.BASE.parent/'vox')
    base=root/'hourly'
    base.mkdir()
    with patch.multiple(h,BASE=base,STATE=base/'state',OUT=root/'out'),patch.object(h.api,'wire',side_effect=AssertionError):
        h.init(key)
        d=root/key
        assert 'Tantara' not in (d/'subs.js').read_text()
        assert all('tmp/news.mp4' in (d/k).read_text() for k in ('encode.sh','qc.sh','produce.sh'))
        assert (d/'models'/'vi_VN-vais1000-medium.onnx').is_file()
        post=h.get(src/'post.json')
        post.update(slot=key,style='vox_lowpoly',event='Tantara – local only',person='Song Hye Kyo',trend_date=h.now().date().isoformat(),source_date='2026-12-13')
        h.api.atomic(d/'post.json',post)
        shutil.copy2(src/'loi.srt',d/'loi.srt')
        shutil.copy2(src/'times.json',d/'times.json')
        shutil.copy2(src/'tmp/tantara-60s.mp4',d/'tmp/news.mp4')
        result=h.pack(key)
        print('local file verified, bytes',result['bytes'])
        post=h.get(d/'post.json')
        assert post['reviewed']==False
        post['reviewed']=True
        h.api.atomic(d/'post.json',post)
        row,_,_=h.build(key)
        try:h.unique(row)
        except h.Stop as e:print('existing public file blocked',str(e))
        else:raise AssertionError('historic duplicate')
        h.api.wire.assert_not_called()
