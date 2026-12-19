from pathlib import Path
p=Path('film.js')
s=p.read_text().replace('frame(-8,-99','frame(-8,-131').replace('frame(10,100','frame(10,120').replace('dab(-409,-5,812,182','dab(-409,-34,812,256').replace('frame(308,228','frame(308,254').replace('smooth(-.11,.28,t)','smooth(-.3,-.01,t)').replace('smooth(2.46,2.96,t)','smooth(2.27,2.66,t)').replace('if(t>2.54)','if(t>2.59)').replace('yarn([[203','yarn([[203').replace('535,524-k*157','535,524-k*138').replace('t>2.94','t>2.94').replace('t,2.27));','t,2.27));').replace('stamp(\'Lần 02\'','stamp(\'Phi vụ thứ hai?\'').replace('round(t-2.65,531,949','round(t-2.65,552,855').replace('t<2.28','t<2.28')
s=s.replace("badge(t-.05,533","badge(t-.05,533")
p.write_text(s)
p=Path('low.js');s=p.read_text().replace('let h=.28+rnd()*.33;b(a,sides','let h=.28+rnd()*.26;b(a,sides').replace('const caseG=group(w,0,.12,.15), lid=', 'const caseG=group(w,0,.12,.15), bundles=group(caseG),lid=').replace('let a=group(caseG,i*1.64','let a=group(bundles,i*1.64').replace('lid.rotation.x=-k*1.81;','lid.rotation.x=-k*1.81;bundles.scale.y=.57+.43*smooth(.18,.86,k);')
p.write_text(s)
