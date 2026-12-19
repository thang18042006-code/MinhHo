const low=workshop(), mint='#5ff7df',night='#09182a',butter='#fff2c6';
const dim=canvas(W,H,(a,w,h)=>{let f=a.createLinearGradient(0,0,0,h);[[0,'#030a19bc'],[.33,'#030a1900'],[.61,'#030a1900'],[.96,'#020920bf']].forEach(e=>f.addColorStop(...e));a.fillStyle=f;a.fillRect(0,0,w,h)});
const stock=canvas(1210,2050,(a,w,h)=>{a.fillStyle='#f3eddb';a.fillRect(0,0,w,h);a.globalAlpha=.42;a.drawImage(papers[2],-72,-50,2340,2340);a.save();a.translate(11,1480);a.rotate(-.4);a.drawImage(papers[0],-460,-198,812,1042);a.restore();a.save();a.translate(1140,104);a.rotate(.25);a.drawImage(papers[1],-226,-160,715,859);a.restore()});
function heading2(a,b,t,y=291,sz=95,d=.33){
 frame(530,y,-3.5,1,()=>{lift(.7);words(a,0,0,sz,'Be',900,ivory,874,'center',-3);down();stamp(b,3,135,91,-.5,yellow,ink,t<0?1:pop(t,d),891)})
}
function note(s,x,y,size=28,c=ivory){
 let w=width(s,size,'Be',600)+40;rect(x-w/2,y-size*.96,w,1.9*size,'#061320df',4);words(s,x,y,size,'Be',600,c,900)
}
const isPaper=i=>[2,6,7,8].includes(i);
function make(i,t,v){
 if(isPaper(i)){story(i,t,v);return}
 if(i===1)low.space(t,v);
 else if(i===9)low.old(t,v);
 else low.hall(i,t,v);
 g.drawImage(dim,0,0);
 if(i===0){
  heading2('MUA VÉ XEM PHIM','HAY MUA KÝ ỨC?',-1,252,79);
  stamp('AVENGERS: DOOMSDAY',521,1275,53,-3,night,ivory,1,840)
 }
 if(i===1){
  heading2('AVENGERS','NGÀY TẬN THẾ',t,273,102,.31);
  stamp('3 VŨ TRỤ',522,1255,74,3,ivory,night,pop(t,2.19));
  note('Nguồn phim  •  Disney',523,1376,34)
 }
 if(i===3){
  stamp('GIẢ SỬ…',526,275,69,-4,yellow,ink,1);
  stamp('Cùng phim, cùng giá vé',530,1274,58,2,ivory,night,pop(t,1.94))
 }
 if(i===4){
  heading2('GHẾ G7','XEM TỪ NHỎ',t,262,96,.34);
  if(t>1.51&&t<4.18)for(let z=0;z<3;z++){let q=(t-1.51-.46*z)/2.2;if(q>=0)frame(257+z*93+q*131,812-q*331,-16+q*29,1,()=>{disc(0,0,18,yellow);rect(13,-94,8,94,yellow);stroke([[20,-90],[48,-74],[57,-53]],yellow,9)})}
  if(t>4.1)stamp('Những lần đi xem với bố',515,1274,55,-2,yellow,ink,pop(t,4.12));
 }
 if(i===5){
  heading2('GHẾ G8','LẦN ĐẦU XEM',t,266,95,.29);
  if(t>3.52&&t<6.36){
    for(let h=0;h<2;h++)for(let n=0;n<3;n++){
      let b=(t*.63+n*.33)%1;
      g.save();g.globalAlpha=.86*(1-b);g.lineWidth=14;g.strokeStyle=yellow;g.lineCap='round';
      let phi=h?0:PI;g.beginPath();g.arc(h?698:324,923,52+141*b,phi-.48,phi+.48);g.stroke();g.restore()
    }
  }
  if(t>3.49&&t<6.43)stamp('Cả rạp reo lên',519,1258,63,-3,ivory,night,pop(t,3.51));
  if(t>=6.43)stamp('“AI ĐẤY?”',515,1219,94,4,yellow,ink,pop(t,6.38));
 }
 if(i===9){
  heading2('KÝ ỨC VỚI BỐ','CÓ ĐÁNG GIÁ?',t,253,85,.47);
  stamp('Một lần đi xem phim',523,1280,55,2,ivory,night,pop(t,1.13));
 }
 if(i===10){
  heading2('CHẤM PHIM','CỘNG HOÀI NIỆM?',t,260,96,.53);
  const second=t>3.16;
  stamp(second?'B   Chỉ chấm phim':'A   Cộng cả ký ức',527,1246,66,-3,second?mint:yellow,night,pop(t,second?3.16:.512));
  note('PHIM TRONG 60s',524,1367,36)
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
function coupon(x,y,r,s,c,title,sub,stub){
 frame(x,y,r,s,()=>{
  sheet2(791,354,c,1.1,55);
  rect(-369,-151,740,302,night,8);rect(-363,-146,728,292,c,4);
  for(let j=0;j<14;j++){rect(197,-141+j*21,5,12,night);rect(312,-134+j*19,34,4+j%3*2,night)}
  words(title,-85,-43,81,'Be',900,night,507);
  words(sub,-78,62,40,'Be',600,night,500);
  frame(256,0,90,1,()=>words(stub,0,0,42,'Be',800,night,255))
 })
}
function perforations(w,h){
 rect(-w/2,-h/2,w,h,night);
 for(let j=0;j<16;j++)for(let k of [-1,1])rect((j-7.5)*w/16-12,k*(h/2-22)-7,24,14,ivory,3);
}
function sketch(x,y,w,k,clr=red){
 if(k<0)return;
 let p=[];for(let j=0;j<4;j++)p.push([-w*.5+8*j,-46+j*27],[w*.5-7*j,-56+j*27]);
 frame(x,y,-1,1,()=>stroke(p,clr,28,k))
}
function story(i,t,v){
 g.drawImage(stock,-56-v*23,-53+v*18);
 if(i===2){
  stamp('PHÒNG VÉ VIỆT NAM',522,254,62,-3,night,ivory,1);
  frame(516,459,-4,1,()=>{dab(-265,0,530,105,smooth(.32,.74,t));words('16/12/2026',0,0,82,'Lora',700,night)});
  for(let j=0;j<3;j++){
   let dt=.24+j*.266, q=smooth(dt,dt+.24,t);
   coupon(496-j*13+q*20,980-j*88+(1-q)*1250,[6,-7,-2][j],1,j===0?'#b3aca3':j===1?'#f5c418':ivory,j===2?'VÉ ĐẶT TRƯỚC':'VÉ XEM PHIM','Avengers: Doomsday',j%2?'G8':'G7')
  }
  if(t>2.55){
   let q=pop(t,2.56);
   frame(521,1043,-4,q,()=>{sheet2(780,211,yellow,.83,15);words('HƠN 33 TỈ ĐỒNG',0,1,82,'Be',900,night,730)});
   scribble(433,1058,68,76,smooth(3.7,4.23,t),-6)
  }
  note('Box Office Vietnam  •  Theo Tuổi Trẻ',521,1336,36);
 }
 if(i===6){
  frame(531,790,-2+v*3,1,()=>{
   sheet2(851,950,ivory,.87,2);pin2(0,-443,.87);
   words('THANH NIÊN',0,-333,74,'Lora',700,ink,728,'center',-1);
   words('Bình phim   /   18.12.2026',0,-235,38,'Be',600,night);
   rect(-368,-187,736,6,night);
   frame(0,12,3,1,()=>{
    perforations(760,282);
    let count=[2,3,5,8,10][Math.min(4,Math.max(0,Math.floor((t-.66)*2.3)))];let w=727/count;
    for(let n=0;n<count;n++){
     let a=(n-(count-1)*.5)*w;
     rect(a-w*.5+3,-97,w-6,194,n===0?yellow:'#d8d7ce',2);
     const radius=Math.min(34,w*.282);
     disc(a,-radius*1.01,radius,n<2?night:'#8f8b81');rect(a-radius*1.38,radius*.23,2.76*radius,2.55*radius,n<2?night:'#8f8b81',radius*.9)
    }
   });
   words('Quá nhiều nhân vật',0,262,54,'Be',900,ink,759);
   if(t>2.53){dab(-334,359,682,90,smooth(2.56,3.04,t));words('Một số vai mờ nhạt',0,362,52,'Be',800,night);}
  });stamp('GÓC NHÌN PHÊ BÌNH',514,239,57,-4,night,ivory,1);
  note('Tóm lược nhận xét của tác giả An Mai',524,1346,35)
 }
 if(i===7){
  stamp('THỬ KỂ LẠI',520,282,81,-4,yellow,ink,1);
  frame(522,839,-6+v*5,1,()=>{
   sheet2(801,837,ivory,1,34);
   pin2(-321,-349,1);pin2(321,-349,1);
   words('Cảnh bạn thích nhất',0,-231,59,'LoraI',600,night,717);
   for(let k=0;k<5;k++)rect(-339,-70+99*k,678,3,'#bab7ac');
   words('Tên nhân vật',0,79,78,'Be',900,night,693);
   sketch(0,78,576,smooth(1.83,2.32,t));
   stamp('KHÔNG NÊU TÊN',0,297,61,-5,night,ivory,pop(t,2.16))
  });
 }
 if(i===8){
  frame(521,828,-3+v*4,1,()=>{
   sheet2(842,984,ivory,.91,23);
   frame(2,-133,0,1,()=>{
    const path=[[-319,-216],[-155,-167],[22,0],[274,45],[288,229]];
    const p2=[[-319,-216],[-155,-167],[-65,-20],[-177,127],[-232,229]];
    yarn(path,smooth(.2,1.035,t));yarn(p2,smooth(.2,1.03,t));
    pin2(-319,-216,.91);
    stamp('Họ chọn gì?',4,-209,59,-4,yellow,night,1);
    const r=pop(t,.81);
    if(r>0){pin2(-232,229,r);pin2(288,229,r);stamp('A',-242,127,65,-4,night,ivory,r);stamp('B',275,127,65,3,night,ivory,r)}
    scribble(-243,127,82,79,smooth(1.76,2.26,t),-3);
    if(t>2.23)cross(271,127,57,smooth(2.21,2.57,t));
   });
   if(t>1.68)stamp('Đánh đổi điều gì?',-3,236,65,-3,night,ivory,pop(t,1.68));
   if(t>3.33){dab(-333,385,666,91,smooth(3.38,3.9,t));words('Vẫn thấy cuốn hút?',0,387,58,'LoraI',700,night,709)}
  });stamp('CÂU CHUYỆN',527,247,78,-4,night,ivory,1,815);
  note('Sơ đồ minh họa',527,1377,33)
 }
}
