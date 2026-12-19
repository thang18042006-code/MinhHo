from html.parser import HTMLParser
from pathlib import Path
import re,sys
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.active=True;self.rows=[]
 def handle_starttag(self,tag,attrs):
  if tag in ['script','style','svg']:self.active=False
 def handle_endtag(self,tag):
  if tag in ['script','style','svg']:self.active=True
 def handle_data(self,data):
  if self.active and data.strip():self.rows.append(data.strip())
for f in sys.argv[1:]:
 text=Path(f).read_text(errors='ignore');p=Parser();p.feed(text)
 print(f,' / '.join(p.rows)[:3200]);print('dates',sorted(set(re.findall(r'2026-\d\d-\d\d',text)))[-12:])
