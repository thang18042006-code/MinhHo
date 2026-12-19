from pathlib import Path
import os,json
base=Path('../vox')
tm=(base/'prepare.py').read_text().replace('Một đêm trong đời sinh viên','Ánh sáng từ Mặt Trăng').replace('Đời sinh viên','ARTEMIS').replace('sau 11 giờ đêm','II').replace('11 giờ đêm','II').replace('#ffdb09','#ffda24').replace('#d8341c','#ed3e29').replace('sinhvien.vox','laser.vox').replace("Path('film.js').read_text()","content")
p=(base/'film.js').read_text()
lx=(Path(os.environ['LP_DIR'])/'template.html').read_text()
content=p[:p.index('const loadImg=')]+p[p.index('const output='):p.index('const crops=')]+p[p.index('const papers='):p.index('const mats=')]+Path('subs.js').read_text()
content=content.replace('Đời sống sinh viên','NASA • Ánh sáng từ Mặt Trăng').replace("191a1a","0a1b20")
content+='\nfunction workshop(){ const RW=432,RH=768,rnd=rng(13);\n'+lx[lx.index('const SNX ='):lx.index('const T = {};')]+Path('low.js').read_text()+'\n}\n'+Path('film.js').read_text()
exec(tm)
shutil.copy('land.json',d)
