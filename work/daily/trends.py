"""Fetch dated Vietnam movie chart and local descriptions from official public pages."""
import datetime,subprocess,concurrent.futures,re,html,json
from pathlib import Path
from html.parser import HTMLParser
from zoneinfo import ZoneInfo
out=Path('ref')
out.mkdir(exist_ok=True)
now=datetime.datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).date()
sun=now-datetime.timedelta(days=now.weekday()+1)
def fetch(url):
 r=subprocess.run(['curl','--max-time','25','-fsSL',url],capture_output=True)
 return r.stdout.decode('utf8','replace') if r.returncode==0 else ''
class Tags(HTMLParser):
 def __init__(self): super().__init__();self.meta={}
 def handle_starttag(self,tag,attrs):
  if tag!='meta':return
  d=dict(attrs);self.meta[d.get('property',d.get('name',''))]=d.get('content','')
chart={}
for suffix in ['', '?week='+str(sun),'?week='+str(sun-datetime.timedelta(days=7))]:
 url='https://www.netflix.com/tudum/top10/vietnam'+suffix
 page=fetch(url)
 for dt,rank,ident in re.findall(r'"weekEndDate":"(\d{4}-\d{2}-\d{2})","category":"MOVIES","weeklyRank":(\d+),[^{}]{0,700}?"videoId":(\d+)',page):
  if 0<=(now-datetime.date.fromisoformat(dt)).days<15:
   chart.setdefault(dt,{})[int(rank)]=ident
 if chart and len(chart[max(chart)])==10:break
if not chart:raise SystemExit('Không lấy được xếp hạng mới. Hãy đối chiếu nguồn phim có ngày khác.')
dt=max(chart);src='https://www.netflix.com/tudum/top10/vietnam?week='+dt
def one(row):
 rank,ident=row
 m=Tags();full='https://www.netflix.com/vn/title/'+ident;page=fetch(full);m.feed(page)
 return dict(week_end=dt,source=src,rank=rank,url=full,title=m.meta.get('og:title',m.meta.get('twitter:title','')),summary=m.meta.get('og:description',m.meta.get('description','')))
with concurrent.futures.ThreadPoolExecutor(4) as ex:films=list(ex.map(one,sorted(chart[dt].items())))
(out/'vn.json').write_text(json.dumps(films,ensure_ascii=False,indent=2))
print(src)
for item in films:print(item['rank'],item['title'],item['url'])
