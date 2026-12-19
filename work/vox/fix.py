from pathlib import Path
s=Path('film.js').read_text()
def ch(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
ch("['Một đêm','của sinh viên']","['Áp lực','sau giờ học']")
ch("if(rev){rect(","if(rev){rect(")
ch("else dab(-q/2,h+px*.11,q,px*.99,k);","else dab(-q/2,h+px*.11,q,px*.99,white?1:k);")
ch("rev?ivory:white&&k<.75?ivory:ink","rev?ivory:ink")
ch("frame(524,994-931*f","frame(524-1260*f,994-120*f")
ch("if(!f){stamp('DỪNG LẠI'","if(f<.04){stamp('DỪNG LẠI'")
ch("let m=(11*60+180*a+323*b)","let m=(11*60+180*a+323*b)")
ch("a=smooth(0,1.56,t)","a=smooth(.04,.79,t)")
ch("pop(t,1.42)","pop(t,.78)")
ch("784-237*h+640*a","784-237*h+997*a")
ch("543,1024-21*k,788+39*k","543,1001-21*k,787+34*k")
ch("checkBubble(769,730","checkBubble(832,642")
ch("checkBubble(271,699","checkBubble(235,635")
ch("let nx=keys([[0,487]","let nx=keys([[0,492],[.96,289]")
ch("let ny=keys([[0,-232]","let ny=keys([[0,-92],[.96,-194]")
ch("822+715*q","822+1240*q")
ch("589,976-924*(1-h)","589+1120*(1-h),976-172*(1-h)")
ch("let x=475+(n%2?178:-59)","let x=475+(n%2?178:-59)")
ch("clock2(808,777,144","clock2(834,746,126")
ch("stamp('Giấc ngủ',813,941","stamp('Giấc ngủ',841,951")
ch("shrXXXX" if False else "if(i>0&&time<.33){","if(i>0&&time<.33){")
ch("function draw(abs){","""let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){""")
ch("const data=TIMING[i],time=abs-data.s,span=data.e-data.s,v=time/span;","""const data=TIMING[i],time=abs-data.s,span=data.e-data.s,v=time/span;
 if(i>0&&time<.33&&prevIndex!==i){draw(data.s-.069);pc.drawImage(output,0,0);prevIndex=i;}""")
ch("""  frame(540,yy,r,1,()=>{lift(1.6);poly(g,[...rough(5,0,24),[900,2205],[-900,2205]],i%3===1?yellow:ivory);down();poly(g,[...rough(11,95,18),[900,2150],[-900,2150]],mats[i-1])})""","""  frame(540,yy,r,1,()=>{lift(1.1);poly(g,[...rough(5,0,16),[900,2300],[-900,2300]],i%3===1?yellow:ivory);down();
    poly(g,[...rough(11,65,10),[900,2300],[-900,2300]],mats[i-1]);g.clip();g.rotate(-r*RAD);g.drawImage(prev,-540,-yy+Math.min(100,Math.max(0,yy*.08)));})""")
ch("let i=TIMING.findIndex(o=>o.e>abs)","let i=TIMING.findIndex(o=>o.e-1e-6>abs)")
ch("let y=1470-(breaks.length-1)*34;", "let y=1470-(breaks.length-1)*34;")
ch("if(framesxx)" if False else "if(breaks[0]==='')breaks=[item.text];","if(breaks[0]==='')breaks=[item.text];")
Path('film.js').write_text(s)
