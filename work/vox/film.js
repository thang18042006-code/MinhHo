const TIMING=await (await fetch('times.json')).json();
const PI=Math.PI, TAU=PI*2;
const warm='#f7f2e5', ink='#191a1a', ivory='#fffef4', yellow=YELLOW, red=RED;
await Promise.all(['600 44px Be','800 44px Be','900 44px Be','600 96px Lora','700 96px Lora','600 96px LoraI'].map(f=>document.fonts.load(f,'Đời sống sinh viên')));
const loadImg=async name=>{let a=new Image();a.src='assets/'+name+'.png';await a.decode();return a;};
const human=await loadImg('people'), stuff=await loadImg('props');
const output=canvas(W,H);output.id='film';document.getElementById('c').style.display='none';document.getElementById('root').appendChild(output);
const g=output.getContext('2d',{alpha:false});g.imageSmoothingQuality='high';
function frame(x,y,angle,s,fn){g.save();g.translate(x,y);g.rotate(angle*RAD);g.scale(s,s);fn();g.restore();}
function poly(ctx,p,c){ctx.beginPath();p.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fillStyle=c;ctx.fill()}
function rect(x,y,w,h,c,r=0){g.fillStyle=c;if(!r)g.fillRect(x,y,w,h);else{g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}}
function disc(x,y,r,c){g.beginPath();g.arc(x,y,r,0,TAU);g.fillStyle=c;g.fill()}
function stroke(p,col,w,amt=1){if(amt<=0)return;g.save();g.strokeStyle=col;g.lineCap='round';g.lineJoin='round';g.lineWidth=w;g.beginPath();g.moveTo(...p[0]);let a=clamp(amt)*(p.length-1);for(let i=1;i<=a;i++)g.lineTo(...p[i]);if(a%1>0){let x=p[Math.floor(a)],y=p[Math.ceil(a)];g.lineTo(lerp(x[0],y[0],a%1),lerp(x[1],y[1],a%1))}g.stroke();g.restore()}
function lift(n=1){g.shadowColor='rgba(22,17,9,.32)';g.shadowBlur=18*n;g.shadowOffsetX=5*n;g.shadowOffsetY=12*n}
function down(){g.shadowColor='transparent';g.shadowOffsetX=g.shadowOffsetY=g.shadowBlur=0}
function sheet2(w,h,color,a=1,seed=4){lift(a);poly(g,rectCut(w,h,seed,4),color);down()}
function font(px,f='Be',b=800){g.font=b+' '+px+'px '+f}
function words(s,x,y,px,f='Be',b=800,c=ink,maxw=940,al='center',ls=0){g.save();font(px,f,b);g.fillStyle=c;g.textAlign=al;g.textBaseline='middle';g.letterSpacing=ls+'px';g.fillText(s,x,y,maxw);g.restore()}
function width(s,px,f='Be',b=800){font(px,f,b);return g.measureText(s).width}
function stamp(s,x,y,px=46,angle=0,bg=yellow,col=ink,sc=1,ww=860){
 if(sc<.01)return; frame(x,y,angle,sc,()=>{let w=Math.min(ww,width(s,px,'Be',900)+56);sheet2(w,px*1.57,bg,.58,13);words(s,0,0,px,'Be',900,col,w-40)})
}
function dab(x0,y,w,h,amt=1,c=yellow){
 if(amt<=0)return;let ww=w*clamp(amt);g.save();g.translate(x0,y);
 poly(g,[[4,-h*.47],[ww*.72,-h*.55],[ww+4,-h*.49],[ww-5,h*.46],[ww*.29,h*.5],[-4,h*.44]],c);
 for(let i=0;i<12;i++){g.globalAlpha=.5;let off=(hash(i)-.5)*16;rect(off,(i%2?.46:-.53)*h+hash(i+3)*8-4,ww+off,1+hash(i+5)*3,c)}g.restore()
}
function scribble(x,y,rx,ry,k=1,ang=-7,col=red){frame(x,y,ang,1,()=>{let p=Array.from({length:82},(_,i)=>{let a=i/75*TAU-1.5;return[(rx+i*.05)*Math.cos(a), (ry+Math.sin(3*a)*4)*Math.sin(a)-i*.12]});stroke(p,col,8,k)})}
function mark(x,y,k=1,size=46,c=red){stroke([[x-size,y],[x-size*.23,y+size*.64],[x+size,y-size*.86]],c,size*.26,k)}
function cross(x,y,r,k=1){stroke([[x-r,y-r],[x+r,y+r]],red,r*.17,clamp(k*1.9));stroke([[x+r,y-r*1.1],[x-r,y+r*.9]],red,r*.17,clamp(k*2-1))}
function pin2(x,y,scale=1){frame(x,y,0,scale,()=>{lift(.58);disc(0,5,17,ink);down();disc(0,0,16,'#2b2825');disc(-3,-4,11,'#534f44');disc(-6,-7,4,ivory)})}
const pop=(t,d=0)=>poses([.48,.91,1.07,.98,1.01,1],t,d);
function arcLine(p,s=1){lift(.32);stroke(p,'#8e2417',9,s);down();stroke(p,red,7,s);stroke(p.map(([x,y])=>[x,y-1.5]),'#fd7146',1.2,s)}
function yarn(q,k=1){
 const curve=new THREE.CatmullRomCurve3(q.map(([x,y])=>new V3(x,y,0)),false,'catmullrom',.42);
 const path=curve.getPoints(110).map(v=>[v.x,v.y]);arcLine(path,k)
}
function rays(x,y,sc=1,rot=0,co=ink){if(sc<.01)return;frame(x,y,rot,sc,()=>{for(let k=-1;k<2;k++)frame(0,0,29*k,1,()=>stroke([[35,0],[k===0?104:82,0]],co,11))})}
const crops=[
[human,19,0,602,626],[human,630,48,615,570],[human,0,658,661,594],[human,645,625,609,629],
...Array.from({length:6},(_,i)=>[stuff,i%3*512,Math.floor(i/3)*512,512,512]) ];
const sprites=crops.map(([m,x,y,w,h],i)=>{
 let a=canvas(w,h,(c)=>{if(i===2||i===3){c.beginPath();(i===2?[[0,0],[661,0],[661,276],[632,394],[635,594],[0,594]]:[[35,0],[609,0],[609,629],[0,629],[0,406],[28,320]]).forEach(p=>c.lineTo(...p));c.closePath();c.clip()}
 c.drawImage(m,x,y,w,h,0,0,w,h)});
 return halftone(a,{pitch:4.7,angle:32,keep:.71,lift:.015,gamma:1.08,ink:'#0f1010',paper:'#fffdf3'});
});
function cut(i,x,y,w,ang=0,k=1,l=1){if(k<.01)return;let a=sprites[i],h=w*a.height/a.width;frame(x,y,ang,k,()=>{lift(l);g.drawImage(a,-w/2,-h/2,w,h);down()})}
const papers=[newsprint(880,1250,3,41),newsprint(780,900,3,11,'#e2dfd4'),gridPaper(1000)];
const noise=canvas(450,450,(c,w,h)=>{let r=rng(9),I=c.createImageData(w,h),p=I.data;for(let j=0;j<p.length;j+=4){p[j]=p[j+1]=p[j+2]=r()>.5?0:255;p[j+3]=r()*27}c.putImageData(I,0,0)});
const tex=g.createPattern(noise,'repeat');
function rough(seed,hh,amount=15){return Array.from({length:171},(_,i)=>[i*10-850,hh+Math.cos(i*.21+seed)*amount+hash(i+seed)*amount])}
const mats=['#e9e3d5','#d8e1de','#ffdc08','#e9e5d8','#202220','#dbded5','#f7e8c9','#292929','#e4e8dd','#e8dfcc','#dee5df','#ffda03'];
function background(i){
 const c=canvas(1260,2140),b=c.getContext('2d'),w=c.width,h=c.height;
 b.translate(90,110);b.fillStyle=mats[i];b.fillRect(-100,-120,w+80,h+80);
 b.save();b.translate(W/2,900);b.rotate((i%2?4:-4)*RAD);
 b.globalAlpha=(i===2||i===11)?.13:.23;
 b.strokeStyle= [4,7].includes(i)?'#b8bfbb':'#7a887f';
 for(let a=-1300;a<1300;a+=53){b.lineWidth=a%265===0?2.3:1.2;b.beginPath();b.moveTo(a,-1500);b.lineTo(a,1500);b.moveTo(-1400,a);b.lineTo(1400,a);b.stroke()}b.restore();
 function loose(x,y,r,w,k,alpha){b.save();b.translate(x,y);b.rotate(r*RAD);b.globalAlpha=alpha;b.shadowColor='#20140255';b.shadowBlur=20;b.shadowOffsetY=9;b.drawImage(papers[k],-w/2,-w*.68,w,w*1.36);b.restore()}
 loose(i%2?1122:-93,380+(i%3)*80,(i%2?-22:19),470,i%2,.52);
 loose(i%2?-110:1180,1150,-26+7*(i%3),535,(i+1)%2,.53);
 b.save();b.translate(556,1633);b.rotate((i%2?-4:5)*RAD);
 let pts=rough(i,0,13);b.shadowColor='#2a221b40';b.shadowBlur=15;
 poly(b,[...pts,[900,650],[-900,650]],[4,7].includes(i)?'#343332':i===0||i===6||i===9?'#f8cf0d':i===2||i===11?'#ede9d9':'#e9e1ce');b.restore();
 if(i!==2&&i!==11){b.globalAlpha=.44;loose(i%2?1030:19,1825,10,660,2,.65);b.globalAlpha=1}
 b.save();b.translate(0,835);b.rotate((i-5)*.012);let grd=b.createLinearGradient(0,-5,0,15);grd.addColorStop(0,'#32230c00');grd.addColorStop(.43,'#38200c12');grd.addColorStop(.54,'#ffffff39');grd.addColorStop(1,'#ffffff00');b.fillStyle=grd;b.fillRect(-180,-5,1500,30);b.restore();
 let l=b.createRadialGradient(450,770,200,480,910,1330);l.addColorStop(0,'#ffffff08');l.addColorStop(1,'#24120030');b.fillStyle=l;b.fillRect(-98,-130,1300,2180);
 b.fillStyle=b.createPattern(noise,'repeat');b.fillRect(-98,-120,1300,2180);
 return c
}
const grounds=mats.map((_,i)=>background(i));
function clock2(x,y,r,h,m,sec,ang=0,mode=0){
 frame(x,y,ang,r/250,()=>{
 lift(1.6);disc(0,0,260,ivory);down();disc(0,0,250,ink);disc(0,0,230,mode?yellow:warm);disc(0,0,218,ink);disc(0,0,215,mode?yellow:warm);
 for(let i=0;i<60;i++)frame(0,0,i*6,1,()=>rect(-2,-210,i%5?2.7:5,i%5?12:22,ink));
 for(let j=1;j<=12;j++){let a=j*PI/6;words(String(j),Math.sin(a)*158,-Math.cos(a)*158,42,'Be',800)}
 frame(0,0,(h+m/60)*30,1,()=>stroke([[0,14],[0,-94]],ink,19));
 frame(0,0,m*6,1,()=>stroke([[0,20],[0,-139]],ink,13));
 frame(0,0,sec*6,1,()=>stroke([[0,35],[0,-197]],red,6));disc(0,0,13,ink);disc(0,0,6,ivory)
 })
}
function ring(x,y,r,col,th){g.strokeStyle=col;g.lineWidth=th;g.beginPath();g.arc(x,y,r,0,TAU);g.stroke()}
function coin(x,y,r,ang=0){frame(x,y,ang,r/95,()=>{lift(.75);disc(0,6,96,ink);down();disc(0,0,94,yellow);ring(0,0,91,ink,5);ring(0,0,77,ink,3);for(let a=0;a<36;a++)frame(0,0,a*10,1,()=>rect(-1,-89,3,10,ink));words('₫',0,-7,110,'Be',900)})}
function die(x,y,sz,ax,ay,az){
 const rot=new THREE.Euler(ax,ay,az,'XYZ'),v=(x,y,z)=>new V3(x,y,z).applyEuler(rot);
 const proj=(pos)=>{let a=sz/2*7/(7-pos.z);return[pos.x*a,-pos.y*a]};
 let sides=[];for(let [num,u,w] of [[1,[1,0,0],[0,1,0]],[2,[0,0,-1],[0,1,0]],[3,[1,0,0],[0,0,-1]]]){
 let U=v(...u),V=v(...w);for(let j of [1,-1]){let N=U.clone().cross(V).multiplyScalar(j);if(N.z<1/7)continue;sides.push({n:j===1?num:7-num,N,U,V})}}
 frame(x,y,0,1,()=>{
 for(let {n,N,U,V} of sides){
 let p=(u,w)=>proj(N.clone().addScaledVector(U,u).addScaledVector(V,w));
 let pts=[p(-1,-1),p(1,-1),p(1,1),p(-1,1)];
 let li=165+85*(N.y*.52+N.z*.76-N.x*.35);let col='rgb('+li+','+(li-2)+','+(li-9)+')';
 poly(g,pts,col);stroke([...pts,pts[0]],ink,5);
 let dots=[];if(n%2)dots.push([0,0]);if(n>=2)dots.push([-.49,-.49],[.49,.49]);if(n>=4)dots.push([.49,-.49],[-.49,.49]);if(n===6)dots.push([.49,0],[-.49,0]);
 for(let [a,b] of dots)poly(g,Array.from({length:28},(_,m)=>p(a+.159*Math.cos(m*TAU/28),b+.159*Math.sin(m*TAU/28))),ink)
 }
 })
}
function throwDie(t,x,y,d,j){
 let u=clamp(t/1.9),fall=(1-Math.pow(clamp(u/.54),2))*425;
 for(let [a,b,height] of [[.54,.79,91],[.79,.92,23],[.92,1,7]]){let p=clamp((u-a)/(b-a));fall+=height*4*p*(1-p)}
 const px=x+(j?-1:1)*(-560*(1-u)**2.3),py=y-fall;
 g.save();g.translate(px,y+d*.71);g.scale(1,.27);g.globalAlpha=.32-fall/1800;disc(0,0,d*.7,ink);g.restore();
 let s=(1-u)**1.9;die(px,py,d,5.8*s+(j?.46:-.43),s*7+(j?-.6:.55),s*5+(j?.25:-.1))
}
const dark=[4,7];
function band(i,t){
 const c=dark.includes(i)?ivory:ink;
 let [part,tag]=i===0?['','ĐỜI SINH VIÊN']:i<=3?['01','CẠM BẪY TRÊN MẠNG']:i<=6?['02','SỨC KHỎE TINH THẦN']:i<=10?['03',i<9?'HỌC TẬP':'CHI TIÊU']:['','ĐỜI SINH VIÊN'];
 frame(540,207,0,1,()=>{
 let w=width(tag,32,'Be',800)+tag.length*3+12,ww=w+(part?84:0);
 stroke([[-435,0],[-ww/2-20,0]],c,2.5);stroke([[ww/2+20,0],[435,0]],c,2.5);
 if(part){rect(-ww/2,-27,63,54,[2,11].includes(i)?ink:yellow);words(part,-ww/2+31,0,32,'Be',900,i===2?yellow:ink)}
 words(tag,part?42:0,0,32,'Be',800,c,w,'center',2.5);
 })
}
const titles=[['Áp lực','sau giờ học'],['Việc nhẹ,','lương cao?'],['Cái bẫy','cá cược'],['Kiểm tra','trước khi tin'],['Đêm dài,','ngày mệt'],['Khi nào cần','tìm hỗ trợ?'],['Bắt đầu bằng','một câu hỏi'],['Càng dồn,','càng đuối'],['Một bài,','ba bước'],['Mua trước,','trả bao nhiêu?'],['Để riêng','tiền thiết yếu'],['Tối nay, bạn','cần gì nhất?']];
function heading(i,t){
 const [a,b]=titles[i],white=dark.includes(i),rev=i===2||i===11;
 const px=Math.min(130,Math.floor(853/Math.max(width(a,100,'Lora',600),width(b,100,'LoraI',600))*100));
 const x=540,cy=411;
 frame(x,cy+12*(1-smooth(0,.44,t)),i===0?-2:i%2?1:-1,1,()=>{
 const h=px*.58,q=width(b,px,'LoraI',600)+30;
 const k=smooth(.24,.86,onTwos(t));
 if(rev){rect(-q/2-10,h-px*.53,q+22,px*1.16,ink)}
 else dab(-q/2,h+px*.11,q,px*.99,white?1:k);
 words(a,0,-h,px,'Lora',600,white?ivory:ink,900,'center',-2);
 words(b,0,h,px,'LoraI',600,rev?ivory:ink,892,'center',-2)
 });
}
function subtitle(i,t,abs){
 let list=TIMING[i].captions;
 const item=list.find((o,j)=>abs>=o.s-.05&&abs<Math.min(list[j+1]?.s-.05||Infinity,o.e+.13));
 if(!item)return;
 let lines=item.text.split(' '),l=lines.length,sz=46;
 const len=s=>width(s,sz,'Be',600),wide=850;
 let breaks=[''];let pen=1e9;
 for(let n=1;n<=3;n++){
 let found=false;
 for(let a=1;a<=l;a++)for(let b=a;b<=l;b++){
 let rows=[lines.slice(0,a),lines.slice(a,b),lines.slice(b)].filter(p=>p.length).map(p=>p.join(' '));
 if(rows.length!==n)continue;
 let ww=rows.map(len);if(Math.max(...ww)>wide)continue;
 let score=Math.max(...ww)-Math.min(...ww)+rows.reduce((s,r)=>s+(r.endsWith(',')||r.endsWith('.')||r.endsWith('?')?-55:0),0);
 if(score<pen){pen=score;breaks=rows;found=true;}
 }if(found)break
 }
 if(breaks[0]==='')breaks=[item.text];
 let y=1480-(breaks.length-1)*34;
 breaks.forEach((s,j)=>{let w=Math.min(len(s),wide);rect((1080-w)/2-23,y+j*67-36,w+46,72,'#191a19');words(s,540,y+j*67,sz,'Be',600,ivory,wide)});
}
function phone(x,y,rot,k,fn){
 frame(x,y,rot,k,()=>{
 lift(1.5);rect(-233,-368,466,740,ivory,59);down();
 rect(-221,-357,442,717,ink,49);rect(-199,-332,398,656,'#f8f6ee',33);
 rect(-75,-320,150,26,ink,20);rect(-62,295,124,8,ink,8);
 fn();
 })
}
function note(x,y,t,a,w,s,amt=1,co=warm){
 if(amt<=0)return;
 frame(x,y,a,amt,()=>{sheet2(w,108,co,.81,s);words(t,0,1,43,'Be',800,ink,w-42);pin2(-w*.37,-49,.77)})
}
function linePaper(w,h,n=10){
 sheet2(w,h,ivory,1.12,28);for(let j=0;j<n;j++)stroke([[-w*.47,-h*.34+j*h*.081],[w*.47,-h*.34+j*h*.081]],'#9eaea9',1.7);
 stroke([[-w*.37,-h*.48],[-w*.37,h*.48]],'#d3816f',2.1);
 for(let i=-4;i<=4;i++){disc(i*w*.105,-h/2+23,9,ink);stroke([[i*w*.105,-h/2+23],[i*w*.105-4,-h/2-18]],'#68665b',8)}
}
function paperplane(x,y,k){
 if(k<=0)return;
 frame(x,y,-12,k,()=>{lift(.8);poly(g,[[-115,-55],[125,-69],[-60,90]],warm);down();poly(g,[[-115,-55],[125,-69],[-74,21]],ivory);poly(g,[[-74,21],[125,-69],[-60,90]],'#aca89a');poly(g,[[-36,22],[125,-69],[30,95]],ivory)})
}
function checkBubble(x,y,t,side){
 if(t<=0)return;frame(x,y,side?6:-5,pop(t),()=>{
 let co=side?yellow:ivory;
 lift(.8);rect(-130,-84,260,157,co,73);down();poly(g,[[side?40:-40,50],[side?102:-102,111],[side?90:-90,49]],co);
 if(side){g.beginPath();g.moveTo(0,40);g.bezierCurveTo(-5,27,-73,-3,-39,-35);g.bezierCurveTo(-15,-53,0,-26,0,-26);g.bezierCurveTo(21,-55,48,-42,47,-22);g.bezierCurveTo(50,0,14,27,0,40);g.fillStyle=ink;g.fill()}
 else for(let i=0;i<3;i++)disc(-52+i*52,-4-9*Math.sin(t*5-i),13,ink)
 })
}
function events(i,time,span){
 let t=onTwos(time),t2=TIMING[i].captions[1].s-TIMING[i].s,t3=(TIMING[i].captions[2]?.s||100)-TIMING[i].s;
 let v=time/span, swing=Math.sin(3*t),j=jitter(i,t,1.3);
 const pts=(o,dt)=>pop(t,o+dt);
 if(i===0){
  disc(530,971,360+10*swing,yellow);
  clock2(791,759,159,11,0,52+Math.floor(t*3),9);
  cut(4,128,1174,450,-12);
  yarn([[-60,842],[153,742],[624,768],[908,1095],[1090,1240]],smooth(.18,1.1,t));
  cut(0,522+j,977-11*v,704,-2+3*v);
  rays(275,926,pop(t,.46),-132);
  note(235,736,'Bài chưa nộp',-8,345,21,pop(t,t2),ivory);
  note(825,1169,'Tiền trọ',7,262,7,pop(t,t3),yellow);
  stamp('23:00',530,1290,61,-4,ink,ivory,pop(t,.12))
 }else if(i===1){
  const r=smooth(t3-.26,t3+.32,t);
  disc(531,949,343,yellow);yarn([[-160,1108],[164,1184],[582,712],[959,802],[1160,716]],smooth(0,1.25,t));
  phone(535+70*shake1(t),976+31*(1-smooth(0,.4,t)),5-11*r,1.01,()=>{
   disc(-133,-202,40,ink);disc(-133,-214,12,ivory);g.beginPath();g.arc(-133,-179,23,Math.PI,2*PI);g.fillStyle=ivory;g.fill();
   words('Người lạ',-72,-202,41,'Be',900,ink,224,'left');
   stroke([[-177,-132],[177,-132]],'#bbb9ac',3);
   for(let k=0;k<3;k++)disc(-124+k*50,-63+7*Math.sin(8*time-k*1.2),9,ink);
   for(let a=0;a<3;a++)rect(-143,33+a*46,[296,214,267][a],14,'#c6c5bb',8)
   rect(-161,191,322,67,ink,35);words('Trả lời',0,224,38,'Be',800,ivory)
  });
  rays(793,740,pop(t,.24),-35);
  stamp('“VIỆC NHẸ, LƯƠNG CAO”',480,916,44,-5,ivory,ink,pop(t,t2),790);
  stamp('CHUYỂN CỌC TRƯỚC',564,1061,47,-5,yellow,ink,pop(t,t3+.44),730);
  scribble(542,1065,348,90,smooth(t3+.87,t3+1.58,t),-5)
 }else if(i===2){
  let k=smooth(t3,t3+.8,t);
  frame(537,950,4,1,()=>{sheet2(818,572,ink,1.5);g.strokeStyle='#a09e94';g.lineWidth=3;g.strokeRect(-390,-268,780,536);for(let a=0;a<64;a++)rect(-370+a*11.66,-272,4,9,ivory)});
  for(let a=0;a<4;a++){let d=clamp((t-t3-a*.21)/.75);coin(212+a*161+135*d,1183-124*4*d*(1-d)+900*d*d,77,18+a*41+d*220)}
  throwDie(t,362,886,210,0);throwDie(t-.21,701,922,236,1);
  let off=clamp((t-t3+.12)*3);
  if(off<1)stamp('“THẮNG MỘT VÁN LÀ ĐỦ”',529,694-205*off,43,-4,ivory,ink,pop(t,t2-.07)*(1-off),816);
  if(k>0){stamp('CÀNG GỠ, CÀNG MẤT',534,1256,48,-4,ivory,ink,pop(t,t3+.2));stroke([[242,1323],[452,1304],[838,1281]],red,10,smooth(t3+.7,t3+1.4,t))}
 }else if(i===3){
  let f=smooth(t3-.1,t3+.44,t);
  frame(524-1260*f,994-120*f,-6,1,()=>{
   linePaper(721,512);
   words('Cá cược online',21,-95,58,'Be',800);words('Đặt cọc xin việc',21,68,58,'Be',800);
   cross(-274,-92,37,smooth(.37,.96,t));cross(-274,72,37,smooth(t2+.1,t2+.75,t));
   stroke([[-195,-87],[250,-120]],red,8,smooth(.47,1.14,t));stroke([[-203,89],[277,49]],red,8,smooth(t2+.22,t2+1,t))
  });
  if(f<.04){stamp('DỪNG LẠI',789,674,53,7,yellow,ink,pop(t,.15))}
  if(f>0)frame(528,970+870*(1-f),-3,.96,()=>{
   sheet2(793,546,ivory,1.3);rect(-391,-265,782,87,ink);
   for(let d=0;d<3;d++)disc(-345+41*d,-221,11,d===0?yellow:ivory);
   words('TRANG CHÍNH THỨC',98,-218,42,'Be',800,ivory,532);
   words('Liên hệ',-324,-96,71,'Lora',700,ink,524,'left');
   for(let k=0;k<3;k++)rect(-324,-15+k*37,513-k*49,12,'#b9b7af');
   dab(-324,164,424,83,smooth(t3+.4,t3+1.23,t));
   words('Số điện thoại',-315,161,52,'Be',900,ink,594,'left');
   const sx=smooth(t3+.43,t3+2.4,t);
   cut(9,-112+514*sx,122+38*Math.sin(sx*TAU),504,-12+30*sx,1,1.25)
  });
  if(f===1)stamp('GỌI ĐỂ XÁC MINH',540,1288,51,2,yellow,ink,pop(t,t3+2.06));
 }else if(i===4){
  const a=smooth(.04,.79,t),b=smooth(t3-.35,t3+.4,t);
  let m=(11*60+180*a+323*b),hh=Math.floor(m/60);
  g.save();g.globalAlpha=.98;disc(525,925,328+34*b,'#e5c42a');g.restore();
  clock2(617-239*b,923-132*b,257-110*b,hh,m%60,Math.floor(t*2),4-18*b,0);
  if(b<1){cut(7,154-431*b,984,530,-6);stamp('02:00',710,1203,68,-3,ivory,ink,pop(t,.78));}
  let loop=Math.min(1,Math.max(0,(t-t2+.36)/1.8))*(1-b);
  if(loop>0){let q=Array.from({length:126},(_,n)=>{let a=n/125*PI*7.6,r=239+n*.9;return [615+r*Math.cos(a),922+r*Math.sin(a)*.74+57*Math.sin(a*1.5)]});arcLine(q,loop)}
  if(b>0){cut(1,559+23*v,988+603*(1-b),822,1-3*b);stamp('SÁNG HÔM SAU',531,1257,46,-4,yellow,ink,pop(t,t3+.25))}
 }else if(i===5){
  let a=smooth(t3-.31,t3+.27,t);
  frame(521,959,-4,1,()=>{
   sheet2(750,539,ivory,1.2);
   const days=['T2','T3','T4','T5','T6','T7','CN'];for(let j=0;j<7;j++)words(days[j],-289+96*j,-174,37,'Be',800);
   for(let j=0;j<8;j++)stroke([[-338+j*96,-123],[-338+j*96,188]],'#afa995',2);
   for(let j=0;j<4;j++)stroke([[-338,-124+104*j],[334,-124+104*j]],'#afa995',2);
   for(let j=0;j<9;j++)cross(-289+j%7*96,-73+Math.floor(j/7)*104,28,smooth(j*.23,.23+j*.23,t));
   pin2(0,-241,1.24)
  });
  let h=smooth(.38,3.6,t);
  yarn([[-20,812],[180,670],[695,936],[833,1103],[736,1228],[392,1208],[215,954],[176,780]],h*(1-a));
  cut(8,784-237*h+997*a,1006-65*h,630,45*t,h*.92+.11);
  if(a>0){frame(540,958+580*(1-a),3,1,()=>{
    sheet2(705,397,yellow,1.36,98);
    words('PHÒNG THAM VẤN',0,-70,54,'Be',900,ink,634);words('Tâm lý sinh viên',0,44,67,'Lora',600,ink,625);
    stroke([[-251,118],[258,109]],red,8,smooth(t3+.55,t3+1.21,t));pin2(0,-174)
   })}
  else{stamp('MẤT NGỦ',274,691,46,-9,ink,ivory,pop(t,.75));stamp('THU MÌNH',744,1193,46,5,warm,ink,pop(t,1.43))}
 }else if(i===6){
  const k=smooth(.2,3,t);disc(540,991,333+40*k,yellow);
  yarn([[-52,685],[194,913],[288,885],[430,738],[743,730],[913,1024],[1160,911]],smooth(.1,1.7,t));
  cut(2,543,1001-21*k,787+34*k,-1.8+2*v);
  checkBubble(832,642,t-t2+.52,false);
  checkBubble(235,635,t-t3+.23,true);
  stamp('“Tớ nghe đây.”',544,1306,59,-3,ink,ivory,pop(t,t3+1.03));
 }else if(i===7){
  const a=smooth(.05,2.52,t),h=1053-122*a;
  clock2(741,789,187,10+2*a,Math.floor(t*33)%60,Math.floor(t*50)%60,-10,1);
  cut(4,401,h,651,-6+9*a);
  for(let j=0;j<3;j++){
   let q=clamp((t-.12-j*.52)/.68),x=[306,639,517][j]; if(q>0)frame(x,[968,1070,1193][j]-1020*(1-q*q),[5,-7,2][j],.86+q*.14,()=>{
    sheet2(405,112,[ivory,warm,yellow][j],.74,6);words(['Bài nhóm','Tiểu luận','Ôn thi'][j],12,0,51,'Be',800);disc(-161,0,11,ink)
   })
  }
  if(t>t2){stamp('HẠN NỘP',640,764,55,-12,ivory,ink,pop(t,t2));scribble(640,764,205,84,smooth(t2+.35,t2+.98,t),-12)}
 }else if(i===8){
  const angle=-3, xx=504,yy=971;
  frame(xx,yy,angle,1,()=>{
   linePaper(746,611);
   const steps=['Lập dàn ý','Viết nháp','Đọc lại'],when=['TỐI NAY','NGÀY MAI','NGÀY KIA'];
   let sx=[t2-.06,t2+.86,t3-.05];
   for(let k=0;k<3;k++){
    let p=-150+148*k,a=smooth(sx[k],sx[k]+.5,t);
    words(when[k],-221,p-37,29,'Be',800,ink,355,'left',1.6);
    dab(-222,p+30,235+(k===0?87:0),60,a);words(steps[k],-220,p+22,56,'Lora',600,ink,476,'left');
    g.strokeStyle=ink;g.lineWidth=5;g.strokeRect(161,p-25,70,70);
    mark(201,p+3,a,42)
   }
   let nx=keys([[0,492],[.96,289],[t2-.12,163],[t2+.44,245],[t2+.8,163],[t2+1.34,245],[t3-.03,165],[t3+.48,245]],t);
   let ny=keys([[0,-92],[.96,-194],[t2,-149],[t2+.22,-116],[t2+.46,-183],[t2+.82,4],[t2+1.04,38],[t2+1.36,-33],[t3,151],[t3+.21,190],[t3+.47,116]],t);
   cut(6,nx+228,ny-210,511,0,1,.95)
  });
 }else if(i===9){
  const h=smooth(.48,1.28,t);
  cut(5,550-389*h,941+194*h,713-266*h,-11+23*h);
  for(let k=0;k<3;k++){
   let q=smooth(t2+.41+k*.57,t2+.73+k*.57,t);
   coin(528+289*k-200-127*h,822+1240*q-132*Math.sin(q*PI),76,k*31+q*156)
  }
  if(h>0)frame(589+1120*(1-h),976-172*(1-h),3,1,()=>{
   let tear=Array.from({length:57},(_,n)=>[n*11-308,324-(n%2)*12]);
   lift(1.06);poly(g,[[-308,-328],[308,-328],...tear.reverse()],ivory);down();
   words('MUA TRƯỚC, TRẢ SAU',0,-241,42,'Be',900,ink,543);
   g.save();g.setLineDash([11,9]);stroke([[-259,-183],[259,-183]],ink,3);stroke([[-259,106],[259,106]],ink,3);g.restore();
   for(let j=0;j<3;j++){let a=smooth(t2+.06+j*.64,t2+.32+j*.64,t);if(a){g.save();g.globalAlpha=a;words('Món '+(j+1),-239,-125+j*85,41,'Be',600,ink,148,'left');words('100.000 đ',239,-125+j*85,48,'Be',800,ink,280,'right');g.restore()}}
   if(t>t3-.06){dab(-243,203,486,95,smooth(t3,t3+.47,t));words('300.000 đ',0,203,73,'Be',900);scribble(0,209,252,70,smooth(t3+.41,t3+1.05,t),-3)}
  })
 }else if(i===10){
  let b=smooth(t2-.44,t2+.35,t);
  const envs=['TIỀN TRỌ','ĂN UỐNG','ĐI LẠI'];
  for(let n=0;n<3;n++){
   let a=smooth(.1+.78*n,.51+.78*n,t);
   if(!a)continue;
   let x=475+(n%2?178:-59)+(n%2?-1:1)*1150*(1-a);
   frame(x,825+n*166-b*103,[ -8,6,-4][n],1,()=>{
    sheet2(543,241,'#f6ebc9',1.07);
    poly(g,[[-272,-118],[272,-118],[0,72]],'#d5c7a4');
    poly(g,[[-272,-118],[272,-118],[0,15]],'#fdf2d8');
    stroke([[-269,117],[-81,-3]],'#c1af89',3);stroke([[269,117],[81,-3]],'#c1af89',3);
    stamp(envs[n],0,0,44,0,n===0?yellow:ivory,ink,1);
    mark(213,-15,smooth(.52+n*.78,.9+n*.78,t),37)
   })
  }
  if(b>0){
   stamp('CÒN LẠI',282,1252,41,-4,ink,ivory,b);
   for(let j=0;j<4;j++){let v=pop(t,t2+j*.18);if(v>.01)frame(485+115*j,1235+(j%2)*10,3-j*2,v,()=>{sheet2(96,125,j%2?ivory:yellow,.73);words('Tuần',0,-25,26,'Be',800);words(''+(j+1),0,23,54,'Be',900)})}
  }
 }else if(i===11){
  let k=smooth(.19,4.44,t);
  disc(525,1006,365+20*k,ivory);
  cut(3,515+10*k,984,760,-2+3*v);
  clock2(834,746,126,10,55,Math.floor(t*8),6,1);
  yarn([[-52,1224],[205,1222],[551,1317],[768,1296],[1033,792],[1102,715]],smooth(.2,3.9,t));
  stamp('Kế hoạch',248,742,44,-9,ivory,ink,pop(t,t2-.12));
  stamp('Giấc ngủ',841,951,44,6,ink,ivory,pop(t,t2+1.05));
  stamp('Người lắng nghe',545,1263,51,-3,ink,ivory,pop(t,t3-.11));
  paperplane(142+895*smooth(4.35,6.57,t),1571-72*Math.sin(t*2),.58*smooth(4.26,4.76,t))
 }
}
function shake1(t){return (1-smooth(.17,.96,t))*Math.sin(t*36)*.46}
let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){
 let i=TIMING.findIndex(o=>o.e-1e-6>abs);if(i<0)i=11;
 const data=TIMING[i],time=abs-data.s,span=data.e-data.s,v=time/span;
 if(i>0&&time<.33&&prevIndex!==i){draw(data.s-.069);pc.drawImage(output,0,0);prevIndex=i;}
 const t=onTwos(time),s=Math.sin(PI*v),x=(i%2?1:-1)*(v-.5);
 g.resetTransform();g.globalAlpha=1;g.globalCompositeOperation='source-over';down();
 g.drawImage(grounds[i],-90+15*x,-110-15*v);
 frame(540+25*x,952+14*s,(i%2?1:-1)*(v-.5)*1.7,1.002+.037*(i%2?v:1-v),()=>{
   g.translate(-540,-952);events(i,time,span)
 });
 band(i,time);heading(i,time);
 g.save();g.globalAlpha=.42;g.translate(jitter(18,abs,108),jitter(21,abs,99));g.fillStyle=tex;g.fillRect(-140,-140,1480,2400);g.restore();
 subtitle(i,time,abs);
 if(i>0&&time<.33){
  let yy=lerp(-210,2240,smooth(-.06,.34,time)),r=i%2?6:-7;
  frame(540,yy,r,1,()=>{lift(1.1);poly(g,[...rough(5,0,16),[900,2300],[-900,2300]],i%3===1?yellow:ivory);down();
    poly(g,[...rough(11,65,10),[900,2300],[-900,2300]],mats[i-1]);g.clip();g.rotate(-r*RAD);g.drawImage(prev,-540,-yy+Math.min(100,Math.max(0,yy*.08)));})
 }
 if(i===11&&time>span-.42){g.save();g.globalAlpha=smooth(span-.42,span+.01,time);rect(0,0,W,H,ink);g.restore()}
}
window.go=draw;
