"""Discover leads only. Always verify articles, dates and original reporting separately."""
import concurrent.futures,html,subprocess,xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import json,re,sys
from pathlib import Path
feeds=['https://tuoitre.vn/rss/giai-tri.rss','https://thanhnien.vn/rss/giai-tri.rss','https://vnexpress.net/rss/giai-tri.rss','https://dantri.com.vn/rss/giai-tri.rss','https://tienphong.vn/rss/giai-tri-36.rss','https://tuoitre.vn/rss/the-thao.rss','https://znews.vn/rss/giai-tri.rss','https://vnexpress.net/rss/the-thao.rss']
now=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh'))
def get(url):
 raw=subprocess.run(['curl','-fLsS','--max-time','12','--max-filesize','2500000','--proto','=https',url],capture_output=True)
 if raw.returncode:return []
 try:items=ET.fromstring(raw.stdout).findall('.//item')
 except (ET.ParseError,ValueError):return []
 out=[]
 for item in items:
  try:
   d=parsedate_to_datetime(item.findtext('pubDate')).astimezone(now.tzinfo)
   link=item.findtext('link').strip()
   title=re.sub(r'\s+',' ',html.unescape(item.findtext('title'))).strip()
   if not link.startswith('https://') or not now-timedelta(hours=48)<=d<=now:continue
   out.append(dict(time=d.isoformat(),title=title[:250],url=link,feed=url))
  except (ValueError,TypeError,AttributeError,OverflowError):pass
 return out
with concurrent.futures.ThreadPoolExecutor(5) as ex:
 rows=list({a['url']:a for feed in ex.map(get,feeds) for a in feed}.values())
rows.sort(key=lambda r:r['time'],reverse=True)
Path('ref').mkdir(exist_ok=True)
Path('ref/news.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print(len(rows),'tin tối đa 48 giờ từ',len({r['feed'] for r in rows}),'nguồn. Đọc bài trước khi dùng.')
for i,row in enumerate(rows[:45]):print(i,row['time'][:16],row['title'])
