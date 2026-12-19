import os,sys,json,shutil
from pathlib import Path
kit=Path(os.environ['KIT']); skill=Path(os.environ['SKILL_DIR'])
sys.path.insert(0,str(kit))
import anim
tmp=(skill/'template.html').read_text().split('   SCENE:')[0].rsplit('/*',1)[0]
tail=(skill/'template.html').read_text().split('const renderAt = (t) => draw(')[1]
tmp=tmp.replace('lang="en"','lang="vi"').replace('</style>',"""
@font-face{font-family:Be;src:url(assets/BeSemiBold.ttf);font-weight:600;}
@font-face{font-family:Be;src:url(assets/BeExtraBold.ttf);font-weight:800;}
@font-face{font-family:Be;src:url(assets/BeBlack.ttf);font-weight:900;}
@font-face{font-family:Lora;src:url(assets/Lora.ttf);font-weight:400 700;}
@font-face{font-family:LoraI;src:url(assets/LoraI.ttf);font-weight:400 700;}
</style>""")
tmp=tmp+'\n/* SCENE: Một đêm trong đời sinh viên */\n'+Path('film.js').read_text()+'\nconst renderAt = (t) => draw('+tail
Path('my-scene.html').write_text(tmp)
t=json.loads(Path('times.json').read_text())
spec={'title':['Đời sinh viên','sau 11 giờ đêm'],'highlight':'11 giờ đêm','template':'my-scene.html','accent':'#ffdb09','line':'#d8341c','world':{},'hold':t[-1]['e']-4.4}
Path('sinhvien.vox.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2))
d=Path('film')
anim.prepare(Path('my-scene.html'),spec,t[-1]['e'],d,True)
shutil.copytree('assets',d/'assets')
shutil.copy('times.json',d)
