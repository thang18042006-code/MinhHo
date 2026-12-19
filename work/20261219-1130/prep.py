from pathlib import Path
import os,json
base=Path('../vox')
tm=(base/'prepare.py').read_text().replace('Một đêm trong đời sinh viên','Hai chiếc ghế').replace('Đời sinh viên','Hai chiếc ghế').replace('sau 11 giờ đêm','một màn ảnh').replace('11 giờ đêm','một màn ảnh').replace('#ffdb09','#ffda24').replace('#d8341c','#ed3e29').replace('sinhvien.vox','ghe.vox').replace("Path('film.js').read_text()","content")
p=(base/'film.js').read_text()
lx=(Path(os.environ['LP_DIR'])/'template.html').read_text()
content=p[:p.index('const loadImg=')]+p[p.index('const output='):p.index('const crops=')]+p[p.index('const papers='):p.index('const mats=')]+Path('subs.js').read_text()
content=content.replace('Đời sống sinh viên','Điện ảnh • Một tấm vé').replace("191a1a","0a1b20")
content+='\nfunction workshop(){ const RW=360,RH=640,rnd=rng(13);\n'+lx[lx.index('const SNX ='):lx.index('const T = {};')]+Path('low.js').read_text()+'\n}\n'+Path('film.js').read_text()
exec(tm)

