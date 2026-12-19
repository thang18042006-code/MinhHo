const low=workshop(), mint='#5ff7df',night='#09182a',butter='#fff2c6';
const dim=canvas(W,H,(a,w,h)=>{let f=a.createLinearGradient(0,0,0,h);[[0,'#030a19bc'],[.33,'#030a1900'],[.61,'#030a1900'],[.96,'#020920bf']].forEach(e=>f.addColorStop(...e));a.fillStyle=f;a.fillRect(0,0,w,h)});
const stock=canvas(1210,2050,(a,w,h)=>{a.fillStyle='#f3eddb';a.fillRect(0,0,w,h);a.globalAlpha=.42;a.drawImage(papers[2],-72,-50,2340,2340);a.save();a.translate(11,1480);a.rotate(-.4);a.drawImage(papers[0],-460,-198,812,1042);a.restore();a.save();a.translate(1140,104);a.rotate(.25);a.drawImage(papers[1],-226,-160,715,859);a.restore()});
function heading2(a,b,t,y=291,sz=95,d=.33){
 frame(530,y,-3.5,1,()=>{lift(.7);words(a,0,0,sz,'Be',900,ivory,874,'center',-3);down();stamp(b,3,135,91,-.5,yellow,ink,t<0?1:pop(t,d),891)})
}
function note(s,x,y,size=28,c=ivory){
 let w=width(s,size,'Be',600)+40;rect(x-w/2,y-size*.96,w,1.9*size,'#061320df',4);words(s,x,y,size,'Be',600,c,900)
}

const isPaper=i=>[3,5,6].includes(i);
function make(i,t,v){
 if(isPaper(i)){story(i,t,v);return}
 if([0,4,10].includes(i))low.tv(i,t,v);
 if([1,7,9].includes(i))low.stage(i,t,v);
 if(i===2)low.lane(i,t,v);
 if(i===8)low.market(i,t,v);
 g.drawImage(dim,0,0);
 if(i===0){
  heading2('6 TẬP TUỔI THƠ','BẠN CÓ TUA?',-1,253,91);
  stamp('TANTARA',524,1319,62,3,ivory,night,1)
 }
 if(i===1){
  heading2('TANTARA','SỐ 1 VIỆT NAM',t,230,96,.42);
  note('Phim bộ Netflix  •  Tuần kết thúc 13/12/2026',518,501,35);
  frame(510,1259,-3,1,()=>{
    stamp('Song Hye Kyo',-112,-71,58,-2,ivory,night,pop(t,.78));
    stamp('Gong Yoo',119,46,62,3,yellow,night,pop(t,1.64))
  })
 }
 if(i===2){
  heading2('QUAY VỀ','LÀNG HAJU',t,255,94,.46);
  stamp('Ký ức tuổi thơ',513,1283,64,3,ivory,night,pop(t,1.86))
 }
 if(i===4){
  heading2('MUỐN XEM','HỌ THÀNH SAO?',t,247,92,.34);
  let x=146,w=741,y=1283,p=.133+.08*v+.694*smooth(2.44,3.32,t);
  rect(x,y,w,16,'#fdf6de87',8);rect(x,y,w*p,16,yellow,8);disc(x+w*p,y+7,19,yellow);
  if(t>2.41)stamp('TUA NHANH',512,1177,54,-4,yellow,ink,pop(t,2.52))
 }
 if(i===7){
  g.save();g.globalAlpha=.43*(1-smooth(2.63,3.34,t));rect(0,0,W,H,night);g.restore();
  heading2('TẬP 2','XEM BIỂU DIỄN',t,250,87,.29);
  if(t>2.61){
   stamp('Ước mơ',524,1260,77,3,ivory,night,pop(t,2.78));
   for(let k=0;k<6;k++)frame(526,887,60*k+t*3,.8,()=>{let q=smooth(2.68,3.21,t);if(q>0)stroke([[312,0],[312+119*q,0]],yellow,12,q)})
  }
 }
 if(i===8){
  heading2('TẬP 3','BUÔN BÁN',t,247,92,.33);
  if(t<3.07)stamp('Mưu sinh',519,1270,71,-3,ivory,night,pop(t,.71));
  else {
   stamp('GIẢ SỬ ĐẢO THỨ TỰ',520,1217,56,-2,night,ivory,pop(t,3.07));
   stamp('3 TRƯỚC, 2 SAU',523,1332,60,-2,yellow,ink,pop(t,3.73))
  }
 }
 if(i===9){
  heading2('CÙNG MỘT','SÂN KHẤU',t,250,90,.29);
  if(t>1.1)stamp('Nổi tiếng?',392,1183,68,-4,ivory,night,pop(t,1.38));
  if(t>2.77)stamp('Thoát nghèo?',588,1310,67,2,yellow,night,pop(t,2.86));
  if(t>4.48)scribble(510,1249,371,172,smooth(4.54,5.12,t),7)
 }
 if(i===10){
  heading2('BẠN SẼ','GIỮ LẠI GÌ?',t,244,97,.38);
  stamp('A    Cả 6 tập',465,1166,62,-3,yellow,ink,pop(t,1.31));
  stamp('B    Một cảnh',554,1287,62,2,ivory,night,pop(t,2.92));
  if(t>5.34)note('PHIM TRONG 60s',521,1380,35,yellow)
 }
}
let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){
 let i=TIMING.findIndex(o=>o.e-1e-6>abs);if(i<0)i=10;
 let data=TIMING[i],t=abs-data.s,span=data.e-data.s,v=t/span;
 let paperCut=[1,2,3,4,5,6,7,8,9,10].includes(i);
 if(paperCut&&t<.291&&prevIndex!==i){draw(data.s-.066);pc.drawImage(output,0,0);prevIndex=i}
 g.resetTransform();g.globalAlpha=1;g.globalCompositeOperation='source-over';down();
 make(i,t,v);
 g.save();g.globalAlpha=isPaper(i)?.44:.11;g.translate(0,0);g.fillStyle=tex;g.fillRect(-140,-140,1480,2400);g.restore();
 subtitle(i,t,abs);
 if(paperCut&&t<.291){
  const yy=lerp(-210,2240,smooth(-.047,.296,t)),r=i%2?6:-7;
  frame(540,yy,r,1,()=>{lift(1.1);poly(g,[...rough(5,0,16),[900,2300],[-900,2300]],i%3===1?yellow:ivory);down();
    poly(g,[...rough(11,68,10),[900,2300],[-900,2300]],ink);g.clip();g.rotate(-r*RAD);g.drawImage(prev,-540,-yy+Math.min(116,Math.max(0,yy*.08)))})
 }
 if(i===10&&t>span-.39){g.save();g.globalAlpha=smooth(span-.39,span-.036,t);rect(0,0,W,H,ink);g.restore()}
}
window.go=draw;
function reel(x,y,a,r){
 frame(x,y,a,1,()=>{
  lift();disc(0,0,r,night);down();
  disc(0,0,r*.91,'#949b9a');disc(0,0,r*.87,ivory);disc(0,0,r*.22,yellow);disc(0,0,r*.091,night);
  for(let j=0;j<6;j++)frame(0,0,60*j,1,()=>disc(0,r*.56,r*.216,night))
 })
}
function panel(x,y,s,angle,text,sub,icon,col){
 frame(x,y,angle,s,()=>{
  sheet2(365,474,ivory,1.3,261);rect(-164,-218,328,324,col,3);
  if(icon===0){
   for(let j=0;j<2;j++)frame(j*115-58,-69,0,1,()=>{
    let h=j===0?88:54;rect(-58,-20,116,h+39,ivory);
    poly(g,[[-76,-17],[0,-108],[76,-17]],night);rect(-18,17,36,h*.73,'#8c938d')
   })
  }else if(icon===1){
   reel(0,-57,angle,122)
  }else if(icon===2){
   rect(-11,-72,22,147,night);rect(-61,61,122,17,night);
   rect(-60,-177,120,174,night,52);
   for(let j=0;j<5;j++)rect(-48,-141+24*j,96,10,ivory,4);
   rect(-8,-165,16,147,night)
  }else{
   for(let j=0;j<4;j++){disc(-66+j*38,-31-j*14,76,ivory);disc(-66+j*38,-31-j*14,68,night);disc(-66+j*38,-31-j*14,48,yellow);rect(-78+j*38,-43-j*14,24,24,night)}
  }
  words(text,0,157,48,'Lora',700,night,317);
  if(sub)stamp(sub,0,-234,50,-3,night,ivory,1,317)
 })
}
function story(i,t,v){
 g.drawImage(stock,-56-v*23,-53+v*18);
 if(i===3){
  frame(516,810,-3+v*4,1,()=>{
   sheet2(812,1038,ivory,1.1,45);pin2(0,-476,.95);
   words('Tantara',0,-384,92,'Lora',700,ink);
   rect(-333,-311,666,5,ink);
   let mins=[54,45,50,50,50,55],sum=0;
   for(let j=0;j<6;j++){
    let q=pop(t,.234+.24*j);if(q<.01)continue;
    sum+=mins[j];
    let y=-243+87*j;
    frame(0,y,0,q,()=>{
     words('Tập '+(j+1),-245,0,47,'Be',800,ink);
     rect(-121,-14,mins[j]*4,28,night,3);
     words(mins[j]+' phút',221,0,46,'Be',600,ink)
    })
   }
   rect(-333,256,666,4,night);dab(-336,367,675,145,smooth(1.69,2.15,t));
   words(t<2.28?(sum+' phút'):'5 giờ 04 phút',0,373,t<2.28?91:83,'Be',900,night,635);
   if(t>2.37)scribble(0,371,360,108,smooth(2.38,2.86,t))
  });
  stamp('6 TẬP ĐẦU',533,224,70,-4,night,ivory,1);
  note('Thời lượng hiển thị trên Netflix',521,1361,35)
 }
 if(i===5){
  stamp('NẾU RÚT GỌN…',516,254,75,-3,night,ivory,1);
  frame(526,489,-3,1,()=>{dab(-372,0,744,111,smooth(.3,.82,t));words('Chỉ một hồi tưởng?',0,0,70,'Lora',700,ink,747)});
  let q=smooth(3.65,4.56,t);
  panel(305+q*174,896+q*52,pop(t,.32),-7+q*3,'Nhà nghèo','',0,'#aabfbd');
  panel(724-q*195,903-q*29,pop(t,1.3),7-q*8,'Đổi đời','',2,yellow);
  if(t>3.57){
   reel(310+(1-q)*924,1028,92+119*q+v*133,139);
   stamp('Đủ hiểu họ chưa?',518,1261,62,-3,night,ivory,pop(t,4.28))
  }
 }
 if(i===6){
  stamp('THỬ ĐỔI THỨ TỰ',523,263,66,-4,night,ivory,1);
  let q=smooth(1.95,3.06,t);
  let d=Math.sin(PI*q);
  frame(526,488,-3,1,()=>{dab(-325,0,650,108,smooth(.33,.73,t));words('Giả định khi dựng',0,0,61,'LoraI',700,night,655)});
  panel(304+426*q,904+d*212,.93-.1*d,-5+8*q,'Sân khấu','TẬP 2',2,yellow);
  panel(730-426*q,904-d*166,.93+.1*d,4-10*q,'Mưu sinh','TẬP 3',3,'#2a6a71');
  yarn([[274,1227],[465,1274],[693,1237]],smooth(.23,1.12,t));pin2(274,1227);pin2(693,1237);
  if(t>2.96)stamp('Đổi chỗ hai tập',513,1317,55,-2,yellow,night,pop(t,3))
 }
}
