const atlas=await(await fetch('hk.json')).json();
const low=workshop();
const jetPrint=halftone(airlinerPhoto(),{pitch:10,angle:29,keep:.47,lift:.025,gamma:1.47,ink:'#111d20',paper:'#fffcec',spot:red});
const navy='#0b242a',goldleaf='#ffd126',rice='#fff3d7';
const grainMap=canvas(1280,2160,(a,w,h)=>{
 a.translate(100,120);a.fillStyle='#7cb1b1';a.fillRect(-100,-120,w,h);a.lineJoin='round';a.lineWidth=3;
 for(const ring of atlas){a.beginPath();ring.forEach(([x,y],j)=>{let X=733+(x-114.17)*666,Y=1105-(y-22.29)*719;j?a.lineTo(X,Y):a.moveTo(X,Y)});a.closePath();a.fillStyle='#e7d6ae';a.fill();a.strokeStyle='#517b71';a.stroke()}
 for(let j=-3;j<36;j++){a.strokeStyle='#32545851';a.lineWidth=j%5?1:2;a.beginPath();a.moveTo(j*72,-180);a.lineTo(j*72,h);a.moveTo(-150,j*72);a.lineTo(w,j*72);a.stroke()}
 for(let i of [230,785]){let gr=a.createLinearGradient(i-51,0,i+38,0);gr.addColorStop(0,'#0e181600');gr.addColorStop(.49,'#66462322');gr.addColorStop(.5,'#ffffee66');gr.addColorStop(1,'#ffffee00');a.fillStyle=gr;a.fillRect(i-51,-120,89,h)}
});
const hills=canvas(800,530,(a,w,h)=>{
 let r=rng(91);a.fillStyle='#ffdc87';a.fillRect(0,0,w,h);a.fillStyle='#ed5525';a.beginPath();a.arc(515,145,96,0,TAU);a.fill();
 for(let i=0;i<16;i++){a.fillStyle=i%2?'#ffe99a':'#fffac7';a.fillRect(r()*800,r()*200,r()*170,2+r()*4)}
 for(let i=0;i<4;i++){
 let pts=Array.from({length:21},(_,j)=>[j*40,104+56*i+Math.sin(j*.48+i*1.45)*47+r()*35]);poly(a,[...pts,[800,h],[0,h]],['#cc8155','#9b6450','#2a5a55','#0d3134'][i])}
 for(let j=0;j<8;j++){a.beginPath();a.moveTo(-60,240+46*j);a.bezierCurveTo(235,330+55*j,540,147+j*43,840,274+j*47);a.lineTo(840,h);a.lineTo(-60,h);a.fillStyle=j%2?'#d5c666':'#38766a';a.fill();a.strokeStyle='#122d2d';a.lineWidth=7;a.stroke()}
 for(let [x,y,sz] of [[277,265,.65],[200,281,.9],[570,238,.52],[121,291,.72]]){
 a.save();a.translate(x,y);a.scale(sz,sz);a.fillStyle=rice;a.fillRect(-35,-45,72,47);a.fillStyle=ink;a.fillRect(-18,-30,20,30);poly(a,[[-51,-41],[-20,-69],[25,-69],[46,-41]],navy);a.restore()}
 for(let i=0;i<11;i++){
 a.save();a.translate(637+i*19-78,h+13);a.rotate(-.52+i*.065+r()*.26);let length=245+r()*186;a.lineWidth=5;a.strokeStyle=ink;a.beginPath();a.moveTo(0,0);a.lineTo(0,-length);a.stroke();
 for(let j=0;j<14;j++){a.save();a.translate(0,-length+10+j*9);a.rotate(j%2?-.7:.7);a.fillStyle=j%3?'#ffc94a':rice;a.beginPath();a.ellipse(0,-12,6,21,0,0,TAU);a.fill();a.lineWidth=2;a.stroke();a.restore()}
 poly(a,[[0,-36],[73,-229],[38,-90]],navy);a.restore()
 }
 for(let j=0;j<h;j+=6)for(let i=0;i<w;i+=6){a.fillStyle='#160f022d';a.fillRect(i+(j%12?3:0),j,2,2)}
});
const desk2=canvas(1280,2160,(a,w,h)=>{
 a.fillStyle='#e9dfc9';a.fillRect(0,0,w,h);a.save();a.translate(635,1040);a.rotate(.22);a.globalAlpha=.56;a.drawImage(papers[2],-1190,-1190,2380,2380);a.restore();
 for(let i=0;i<2;i++){a.save();a.translate(i?1190:42,i?1160:880);a.rotate(i?.35:-.32);a.globalAlpha=.73;a.drawImage(papers[i],-324,-810,635,1570);a.restore()}
});
function badge(t,x,y,str,w=570,ang=-3,bg=yellow,fg=ink){
 let k=pop(t,.04);if(!k)return;
 frame(x,y,ang,k,()=>{sheet2(w,78,bg,.57,82);words(str,0,1,36,'Be',900,fg,w-38,'center',2)})
}
function two(t,v){
 g.drawImage(desk2,-100,-120);
 frame(540,890,1-v*2,1+.05*v,()=>{g.translate(-540,-890);
 frame(410,623-109*smooth(1.5,3,t),-7,.94+.055*v,()=>{
 sheet2(771,592,ivory,1,79);g.drawImage(hills,-365,-277,730,456);words('GIẤC MƠ ĐỔI ĐỜI',0,236,52,'LoraI',700,ink,677);
 frame(-40,-280,8,1,()=>{g.globalAlpha=.75;sheet2(242,52,'#cebb85',.16,7)})
 });
 stamp('Anh nông dân',381,300,64,-4,yellow,ink,pop(t,.37));
 let k=smooth(1.38,2.59,t);
 yarn([[203,632],[414,772],[897,675],[1002,767],[871,974],[625,1072]],k);pin2(203,632,pop(t,.57));
 const ak=pop(t,1.95);if(ak>0){
 frame(622,1116,9,ak,()=>{
 sheet2(774,337,ivory,1,3);rect(-385,-167,771,67,navy);words('HỒNG KÔNG     /     HKG',-349,-132,35,'Be',800,ivory,665,'left',3);
 rect(204,-100,2,260,'#7a8e86');words('VÉ MÁY BAY',-345,-37,47,'Be',900,ink,472,'left');words('HKG',-345,73,129,'Be',900,ink,474,'left');
 for(let i=0;i<34;i++)rect(237+i*3.5,-54,1+hash(i)*2.5,164,ink);words('08 A',294,134,24,'Be',800,ink,110,'center',3)
 })
 }
 let q=smooth(1.9,3.5,t);
 if(q>0){frame(-383+966*q+35*v,1166-294*q,-20+7*v,.86+.05*v,()=>{
 lift(1.4);g.drawImage(jetPrint,-430,-430,860,860);down()})}
 stamp('Nữ tiếp viên hàng không',553,1293,51,-4,yellow,ink,pop(t,2.75),852);
 })
}
function maps(t,v){
 frame(540,880,-3+4*v,1.03+.102*v,()=>{g.translate(-540,-880);
 g.drawImage(grainMap,-100,-120);
 words('QUẢNG ĐÔNG',342,497,39,'LoraI',600,'#625c49',485,'center',5);
 words('Ma Cao',294,1221,35,'LoraI',600,'#274044',201);disc(289,1178,8,navy);
 words('Thâm Quyến',809,886,28,'LoraI',600,'#685943',223);
 words('CỬA SÔNG CHÂU GIANG',397,983,20,'Be',800,'#234e57',330,'center',2);
 for(let [x,y,st] of [[733,1105,.48],[251,664,1.69]]){let a=pop(t,st);if(a>0)frame(x,y,0,a,()=>{disc(0,0,31,ivory);disc(0,0,25,red);disc(-6,-6,9,'#ffb772')})}
 stamp('Hồng Kông',738,1224,52,-4,yellow,ink,pop(t,.6));
 stamp('Đại lục',260,753,52,-5,ink,ivory,pop(t,1.92));
 const k=smooth(2.37,3.32,t);
 yarn([[251,664],[458,719],[614,862],[733,1105]],k);
 pin2(251,664,pop(t,2.3));pin2(733,1105,pop(t,3.16));
 scribble(732,1181,205,119,smooth(3.33,4.13,t),-12);
 })
 badge(t,510,245,'HAI LỰC LƯỢNG',479,2,navy,ivory);
 stamp('Một cuộc truy đuổi',548,350,64,-3,yellow,ink,pop(t,2.69),845);
}
const shade=canvas(1080,1920,(ctx,w,h)=>{
 let k=ctx.createLinearGradient(0,0,0,h);k.addColorStop(0,'#040d16ba');k.addColorStop(.32,'#030a1000');k.addColorStop(.61,'#030a1000');k.addColorStop(.95,'#03080fbb');k.addColorStop(1,'#03080fe6');ctx.fillStyle=k;ctx.fillRect(0,0,w,h)
});
function hdr(x,y,ang,t,bright=true){
 frame(x,y,ang,1,()=>{
  const q=smooth(.08,.57,t);
  frame(-8,-146,-1,1,()=>{
   lift(.77);words('SÚNG',0,0,203,'Be',900,rice,807,'center',-8);down()
  });
  frame(10,131,-2,1,()=>{dab(-409,-28,812,275,q,goldleaf);
   g.save();g.beginPath();g.rect(-459,-189,q*944,378);g.clip();words('RỖNG',-6,14,199,'Be',900,ink,756,'center',-8);g.restore()});
  if(bright){let p=pop(t,.6);if(p>0)frame(308,278,5,p,()=>{sheet2(154,58,red,.5,4);words('T18',0,0,37,'Be',900,ivory,124,'center',4)})}
 })
}
function kicker(a,b,t,y=307,st=.36){
 frame(526,y,-4,1,()=>{
 lift(.74);words(a,0,0,87,'LoraI',700,ivory,867);down();
 const k=pop(t,st);if(k>0){frame(8,128,-1,k,()=>{let w=Math.min(901,width(b,103,'Be',900)+73);sheet2(w,147,yellow,.54,81);words(b,0,0,103,'Be',900,ink,w-56,'center',-2)})}
 })
}
function round(t,x,y,k=1){
 let f=smooth(0,.51,t);
 if(!f)return;
 frame(x,y,0,k,()=>{g.strokeStyle=red;g.lineWidth=8;g.beginPath();g.arc(0,0,180,-PI/2,-PI/2+TAU*f);g.stroke();for(let i=0;i<4;i++)frame(0,0,i*90,1,()=>stroke([[146,0],[222,0]],red,9,f))})
}
function make(i,t,v){
 const c=TIMING[i].captions,ct=j=>c[j].s-TIMING[i].s;
 if(i===2){two(t,v);return}
 if(i===6){maps(t,v);return}
 if(i===0){if(t<2.93)low.road(t,t/2.93,true);else low.money(t-2.93,(t-2.93)/3.11,true)}
 if(i===1||i===10)low.boats(t,v,i===10);
 if(i===3)low.road(t,v,false);
 if(i===4)low.money(t,v,false);
 if(i===5)low.tower(t,v);
 if(i===7)low.coin(t,v);
 if(i===8||i===9)low.drum(t,v,i===9);
 g.drawImage(shade,0,0);
 if(i===0){
  if(t<2.93){
   frame(529,299,-5,1+.04*v,()=>{lift(.81);words('CƯỚP TRÓT LỌT',0,0,96,'Be',900,ivory,890,'center',-3);down();
    dab(-409,125,812,175,smooth(-.3,-.01,t));words('CẢ XE TIỀN',0,137,116,'Be',900,ink,741,'center',-4)})
   stamp('Rồi sao nữa?',535,1277,64,-5,red,ivory,pop(t,1.49));
  }else{
   frame(538,300,-4,1,()=>{lift(.8);words('Biến mất…',0,0,92,'LoraI',700,ivory,830);down()});
   stamp('hay liều tiếp?',556,451,84,3,yellow,ink,pop(t,3.66));scribble(541,966,433,271,smooth(4.51,5.3,t),-8)
  }
 }
 if(i===1){
  let k=smooth(2.19,2.69,t);
  frame(535,524-k*138,-2,.96-.26*k,()=>hdr(0,0,-3,t));
  if(t<2.42)badge(t-.84,540,890,'ĐẠO DIỄN   /   HÀN DIÊN',580,-3,ink,ivory);
  else{badge(t-2.41,539,1181,'HỒNG KÔNG',345,4,navy,ivory);stamp('Thập niên 90',525,1287,71,-3,yellow,ink,pop(t,2.78))}
 }
 if(i===3){
  badge(t,526,250,'PHI VỤ ĐẦU TIÊN',461,-4);
  if(t>ct(1)-.09){
   frame(530,502,-10,pop(t,ct(1)-.09),()=>{sheet2(778,187,ivory,.92,13);g.strokeStyle=red;g.lineWidth=7;g.strokeRect(-369,-75,738,150);words('TRÓT LỌT',0,0,114,'Be',900,red,711,'center',3)})
   mark(858,653,smooth(3.33,3.64,t),76,yellow)
  }
 }
 if(i===4){
  if(t<3.38){
   kicker('Đến lúc','DỪNG LẠI?',t,252,.65);
   stroke([[211,449],[585,428],[902,406]],red,14,smooth(2.42,2.75,t))
  }else{
   kicker('Hay thử','LẦN NỮA?',t-3.4,265,.29);rays(891,258,pop(t,4.2),-34,yellow);
   stamp('Phi vụ thứ hai?',533,1248,56,4,red,ivory,pop(t,5.64))
  }
 }
 if(i===5){
  badge(t-.05,533,254,'MỤC TIÊU THỨ HAI',504,-4,yellow,ink);
  if(t>2.15){
   round(t-2.65,552,855,1.47);
   stamp('Vị tài phiệt',548,402,75,-3,ivory,ink,pop(t,2.31));stamp('giàu nhất Hồng Kông',529,533,63,-5,yellow,ink,pop(t,3.2))
  }
 }
 if(i===7){
  if(t<2.27)kicker('Một chiếc','BẪY',t,320,.47);
  else{
   stamp('VẬN MAY',529,335,107,-5,yellow,ink,pop(t,2.27));
   stamp('BẢN LĨNH',546,1256,95,5,ivory,ink,pop(t,3.76));
   if(t>4.12){let k=pop(t,4.12);frame(533,864,-7,k,()=>{disc(0,0,115,red);words('≠',0,-4,178,'Arial',900,ivory,194)})}
  }
 }
 if(i===8){
  if(t<2.79)frame(543,369,-3,.76,()=>hdr(0,0,1,t,false));
  else{badge(t-2.76,543,212,'Ổ ĐẠN',244,4,ink,ivory);
  stamp('TRỐNG RỖNG',534,409,92,-4,yellow,ink,pop(t,3.12),867)}
 }
 if(i===9){
  if(t<2.28){stamp('Nếu họ biết…',535,352,67,-4,ivory,ink,pop(t,.27))}
  if(t>1.87){
   const k=smooth(1.87,2.65,t);g.save();g.globalAlpha=k;rect(0,0,W,H,'#061119');g.restore();
   frame(540,904,0,1+.036*Math.sin(t*10),()=>{g.save();g.globalAlpha=k;for(let q=0;q<6;q++){g.strokeStyle='#ed4931';g.globalAlpha=.08+.11*(q/6);g.lineWidth=4;g.beginPath();g.arc(0,0,160+((t*99+q*99)%590),0,TAU);g.stroke()}g.restore()});
   let u=pop(t,2.14);if(u>0)frame(539+jitter(5,t,3),815,-6,u,()=>{words('AI MỚI LÀ',0,-110,116,'Be',900,rice,812);dab(-447,68,894,197,smooth(2.27,2.66,t));if(t>2.59)words('NGƯỜI',0,66,162,'Be',900,ink,814);if(t>2.87)words('RUN TAY?',0,275,151,'Be',900,rice,884,'center',-4);scribble(0,281,469,119,smooth(3.25,3.94,t),-4)})
  }
 }
 if(i===10){
  frame(535,542,-4,1+v*.045,()=>hdr(0,0,0,t));
  badge(t-.64,545,930,'PHIM TỘI PHẠM    /    2026',623,-4,navy,ivory);
  if(t>2.94){stamp('Bạn sẽ dừng ở đâu?',528,1273,63,2,yellow,ink,pop(t,2.97),853)}
 }
}
let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){
 let i=TIMING.findIndex(o=>o.e-1e-6>abs);if(i<0)i=10;
 let data=TIMING[i],t=abs-data.s,span=data.e-data.s,v=t/span;
 let paperCut=[1,2,3,5,6,7,10].includes(i);
 if(paperCut&&t<.291&&prevIndex!==i){draw(data.s-.066);pc.drawImage(output,0,0);prevIndex=i}
 g.resetTransform();g.globalAlpha=1;g.globalCompositeOperation='source-over';down();
 make(i,t,v);
 g.save();g.globalAlpha=[2,6].includes(i)?.77:.32;g.translate(jitter(18,abs,108),jitter(21,abs,99));g.fillStyle=tex;g.fillRect(-140,-140,1480,2400);g.restore();
 subtitle(i,t,abs);
 if(paperCut&&t<.291){
  const yy=lerp(-210,2240,smooth(-.047,.296,t)),r=i%2?6:-7;
  frame(540,yy,r,1,()=>{lift(1.1);poly(g,[...rough(5,0,16),[900,2300],[-900,2300]],i%3===1?yellow:ivory);down();
    poly(g,[...rough(11,68,10),[900,2300],[-900,2300]],ink);g.clip();g.rotate(-r*RAD);g.drawImage(prev,-540,-yy+Math.min(116,Math.max(0,yy*.08)))})
 }
 if(i===10&&t>span-.39){g.save();g.globalAlpha=smooth(span-.39,span-.036,t);rect(0,0,W,H,ink);g.restore()}
}
window.go=draw;
