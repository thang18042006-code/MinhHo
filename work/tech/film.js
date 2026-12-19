const geoLand=await(await fetch('land.json')).json();
const low=workshop(), mint='#5ff7df',night='#09182a',butter='#fff2c6';
const dim=canvas(W,H,(a,w,h)=>{let f=a.createLinearGradient(0,0,0,h);[[0,'#030a19bc'],[.33,'#030a1900'],[.61,'#030a1900'],[.96,'#020920bf']].forEach(e=>f.addColorStop(...e));a.fillStyle=f;a.fillRect(0,0,w,h)});
const stock=canvas(1210,2050,(a,w,h)=>{a.fillStyle='#f3eddb';a.fillRect(0,0,w,h);a.globalAlpha=.42;a.drawImage(papers[2],-72,-50,2340,2340);a.save();a.translate(11,1480);a.rotate(-.4);a.drawImage(papers[0],-460,-198,812,1042);a.restore();a.save();a.translate(1140,104);a.rotate(.25);a.drawImage(papers[1],-226,-160,715,859);a.restore()});
function heading2(a,b,t,y=291,sz=95,d=.33){
 frame(530,y,-3.5,1,()=>{lift(.7);words(a,0,0,sz,'Be',900,ivory,874,'center',-3);down();stamp(b,3,135,91,-.5,yellow,ink,t<0?1:pop(t,d),891)})
}
function note(s,x,y,size=28,c=ivory){
 let w=width(s,size,'Be',600)+40;rect(x-w/2,y-size*.96,w,1.9*size,'#061320df',4);words(s,x,y,size,'Be',600,c,900)
}
function movieIcon(x,y,w,k){
 if(k<=0)return;frame(x,y,0,k,()=>{rect(-w/2,-w*.36,w,w*.72,night,5);rect(-w*.4,-w*.237,w*.8,w*.474,'#2e666d');for(let i=0;i<5;i++)for(let j of [-1,1])rect(w*(i*.184-.417),j*.288*w-2,7,4,butter);poly(g,[[-7,-11],[13,0],[-7,11]],yellow)})
}
function comp(t,v,i){
 g.drawImage(stock,-62,-60);
 if(i===2){
  let q=smooth(.44,4.5,t);frame(526,833,-3+3*v,1,()=>{
  sheet2(847,876,ivory,.75,11);rect(-408,-416,816,830,'#eee5d1');
  for(let n=0;n<100;n++)movieIcon(-356+n%10*79,-340+Math.floor(n/10)*75,67,Math.max(.03,smooth(n,n+1.51,q*102)));
  });stamp('HƠN 450 GB',529,254,86,-3,yellow,night,1);if(t<2.44)stamp('Dữ liệu gửi về',562,391,49,-3,night,ivory,pop(t,.32));
  else stamp('≈ 100 phim HD',553,391,55,-4,night,ivory,pop(t,2.43));
  note('So sánh dung lượng theo NASA · 24/04/2026',540,1334,30)
 }
 if(i===4){
  let start=234,stop=864,tt=(t+.14)%2.2,kk=clamp(tt/1.74);
  stamp('Tia laser nhanh hơn?',531,340,70,-4,night,ivory,1,900);
  for(let j=0;j<2;j++)frame(0,694+j*379,0,1,()=>{
   let col=j?'#16758b':'#d8422a';
   words(j?'Sóng vô tuyến':'Tia laser',545,-118,53,'Be',900,night);
   disc(147,0,64,'#9b9995');disc(125,-12,19,'#6e7176');disc(155,22,13,'#777b80');disc(927,0,73,'#0d5983');
   poly(g,[[865,-22],[897,-62],[929,-45],[944,-15],[909,11],[889,0]],'#64c9a2');poly(g,[[963,2],[990,22],[970,42],[938,66],[932,26]],'#75c99c');
   stroke([[start,0],[stop,0]],'#828880',3);
   if(j){const wave=Array.from({length:111},(_,l)=>[start+l/110*(stop-start),Math.sin(l/110*TAU*9)*26]);stroke(wave,col,8,kk)}
   else stroke([[start,0],[stop,0]],col,9,kk);
   disc(lerp(start,stop,kk),0,18,col);
  });
  stamp('CÙNG TỐC ĐỘ',540,1282,71,2,yellow,night,pop(t,2.97));if(t>3.3)words('Trong chân không',532,1371,33,'LoraI',600,night,500)
 }
 if(i===7){
  frame(540,861,-4,.98+v*.035,()=>{
   sheet2(892,892,ivory,.85,42);disc(0,0,389,night);disc(0,0,338,'#18354b');
   let angle=clamp((t-.52)/2.85);let a=1.02*smooth(0,1,angle);
   for(let j=0;j<=52;j++)frame(0,0,-124+248*j/52,1,()=>rect(-4,-367,8,j%4===0?53:28,j<=52*a?yellow:'#78878f'));
   frame(0,0,-124+248*a,1,()=>{poly(g,[[-13,0],[1,-305],[15,0]],red)});
   disc(0,0,204,night);
   words('TỐI ĐA',0,-104,37,'Be',800,ivory);words(Math.round(260*clamp(a))+'',0,-2,139,'Be',900,yellow,389);words('Mb/s',0,114,63,'Be',800,mint);
   words('ORION   /   O2O',0,270,39,'Be',800,ivory,444,'center',2);
  });stamp('TỐC ĐỘ TẢI XUỐNG',538,309,73,-3,yellow,ink,1);
  note('Nguồn NASA · Artemis II',541,1351,29)
 }
}
function make(i,t,v){
 if([2,4,7].includes(i)){comp(t,v,i);return}
 let pos;
 if([0,1,3,10].includes(i))pos=low.orbit(t,v,i);
 if(i===5||i===6)low.drive(t+(i===6?TIMING[6].s-TIMING[5].s:0),(v+(i===6?1:0))*.5);
 if(i===8||i===9)low.ground(t,v,i===9);
 g.drawImage(dim,0,0);
 if(i===0){
  heading2('100 BỘ PHIM','TỪ MẶT TRĂNG?',-1,273,117);
  stamp('Gửi bằng cách nào?',549,1263,59,-4,ivory,night,pop(t,2.1),802)
 }
 if(i===1){
   heading2('ARTEMIS II','THÁNG 4/2026',t);
   if(t<3.1)stamp('Tàu Orion',527,1263,61,-4,night,ivory,pop(t,1.62));
   else{stamp('HƠN 450 GB',544,1236,83,4,yellow,night,pop(t,3.14));note('Tổng dữ liệu truyền về Trái Đất',547,1355)}
 }
 if(i===3){
  heading2('ORION','LIÊN LẠC QUANG',t,262,98,.39);
  let [x,y]=pos;
  scribble(x,y,112,109,smooth(.34,.96,t),-4,red);if(t<2.25)stamp('Bộ phát',585,1250,54,-4,ivory,ink,pop(t,.65));
  else stamp('Laser hồng ngoại',537,1276,65,3,mint,ink,pop(t,2.26));
  note('Màu tia sáng chỉ để minh họa',540,1378,27)
 }
 if(i===5||i===6){
  if(i===5)heading2('CÙNG TỐC ĐỘ','KHÁC SỐ LÀN',t,261,88,1.6);
  else heading2('CÙNG 1 GIÂY','NHIỀU DỮ LIỆU HƠN',t,258,92,.37);
  const k=i===5?pop(t,.79):1;
  stamp(i===5?'1 làn':'Vô tuyến',239,1214,44,-4,'#ff7650',night,k);
  stamp(i===5?'3 làn':'Laser',734,1214,44,4,mint,night,k);
  note('Hình minh họa băng thông',540,1331,30)
 }
 if(i===8){
  heading2('CHÙM TIA HẸP','PHẢI NHẮM TRÚNG',t,270,94,1.68);
  stamp('Trạm thu mặt đất',527,1271,60,-4,yellow,night,pop(t,2.4))
 }
 if(i===9){
  stamp('Mây có thể chắn tia',544,287,67,-4,ivory,ink,1);
  if(t>1.1)cross(604,608,68,smooth(1.1,1.54,t));
  if(t>2.4){
   let a=pop(t,2.44);stamp('Vẫn cần sóng vô tuyến',548,1262,62,2,yellow,ink,a,899);
   for(let j=0;j<4;j++){
    let q=(t*.69+.25*j)%1;g.save();g.globalAlpha=(1-q)*smooth(2.4,3.06,t);g.strokeStyle=mint;g.lineWidth=10;g.beginPath();g.arc(519,942,q*457+72,PI*1.278,PI*1.753);g.stroke();g.restore()
   }
  }
 }
 if(i===10){
  frame(540,332,-4,1,()=>{lift(.58);words('ĐI NHỜ',0,-50,117,'Be',900,ivory);down();stamp('MỘT TIA SÁNG',0,116,95,0,yellow,ink,pop(t,.46))});
  if(t>2.4)stamp('PHIM TRONG 60s',543,1251,59,-4,yellow,night,pop(t,2.48));
  note('Nguồn NASA · Artemis II  /  Đồ họa minh họa',540,1370,29);
  if(t>4.74)note('Giọng đọc tổng hợp  •  Phim Trong 60s',540,1495,33)
 }
}
let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){
 let i=TIMING.findIndex(o=>o.e-1e-6>abs);if(i<0)i=10;
 let data=TIMING[i],t=abs-data.s,span=data.e-data.s,v=t/span;
 let paperCut=[1,2,3,4,5,7,8,10].includes(i);
 if(paperCut&&t<.291&&prevIndex!==i){draw(data.s-.066);pc.drawImage(output,0,0);prevIndex=i}
 g.resetTransform();g.globalAlpha=1;g.globalCompositeOperation='source-over';down();
 make(i,t,v);
 g.save();g.globalAlpha=[2,4,7].includes(i)?.44:.11;g.translate(0,0);g.fillStyle=tex;g.fillRect(-140,-140,1480,2400);g.restore();
 subtitle(i,t,abs);
 if(paperCut&&t<.291){
  const yy=lerp(-210,2240,smooth(-.047,.296,t)),r=i%2?6:-7;
  frame(540,yy,r,1,()=>{lift(1.1);poly(g,[...rough(5,0,16),[900,2300],[-900,2300]],i%3===1?yellow:ivory);down();
    poly(g,[...rough(11,68,10),[900,2300],[-900,2300]],ink);g.clip();g.rotate(-r*RAD);g.drawImage(prev,-540,-yy+Math.min(116,Math.max(0,yy*.08)))})
 }
 if(i===10&&t>span-.39){g.save();g.globalAlpha=smooth(span-.39,span-.036,t);rect(0,0,W,H,ink);g.restore()}
}
window.go=draw;
