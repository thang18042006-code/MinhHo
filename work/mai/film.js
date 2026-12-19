const low=workshop(), mint='#5ff7df',night='#09182a',butter='#fff2c6';
const dim=canvas(W,H,(a,w,h)=>{let f=a.createLinearGradient(0,0,0,h);[[0,'#030a19bc'],[.33,'#030a1900'],[.61,'#030a1900'],[.96,'#020920bf']].forEach(e=>f.addColorStop(...e));a.fillStyle=f;a.fillRect(0,0,w,h)});
const stock=canvas(1210,2050,(a,w,h)=>{a.fillStyle='#f3eddb';a.fillRect(0,0,w,h);a.globalAlpha=.42;a.drawImage(papers[2],-72,-50,2340,2340);a.save();a.translate(11,1480);a.rotate(-.4);a.drawImage(papers[0],-460,-198,812,1042);a.restore();a.save();a.translate(1140,104);a.rotate(.25);a.drawImage(papers[1],-226,-160,715,859);a.restore()});
function heading2(a,b,t,y=291,sz=95,d=.33){
 frame(530,y,-3.5,1,()=>{lift(.7);words(a,0,0,sz,'Be',900,ivory,874,'center',-3);down();stamp(b,3,135,91,-.5,yellow,ink,t<0?1:pop(t,d),891)})
}
function note(s,x,y,size=28,c=ivory){
 let w=width(s,size,'Be',600)+40;rect(x-w/2,y-size*.96,w,1.9*size,'#061320df',4);words(s,x,y,size,'Be',600,c,900)
}
const aqua='#137672', tomato='#d23344', blueGrey='#29405c',pink='#ffc5b0';
const isPaper=i=>[2,3,5,7].includes(i);
function paperStory(i,t,v){
 g.drawImage(stock,-58,-50);
 if(i===2){
  stamp('VÍ DỤ GIẢ ĐỊNH',536,260,68,-3,night,ivory,1,820);
  frame(526,424,-2,1,()=>{dab(-341,1,688,115,smooth(.22,.69,t));words('Lương tháng',0,0,82,'Lora',700,ink,800)});
  for(let j=0;j<2;j++){
   let y=718+393*j,k=j?3.58:2.02,col=j?aqua:tomato;
   frame(524,y,j?3:-3,1,()=>{
    sheet2(799,311,ivory,.85,14);rect(-373,-130,751,262,j?'#d2ece3':'#ffded2');
    words(j?'Người yêu':'Bạn',-316,-49,43,'Be',800,ink,320,'left');
    for(let u=0;u<3;u++){let x=-317+u*65;rect(x,13,58,66,'#fff8e7');if(u<=2*j)rect(x,79-66*smooth(k+.1*u,k+.21+.1*u,t),58,66*smooth(k+.1*u,k+.21+.1*u,t),col)}
    if(t<k)words('?',171,0,117,'Lora',700,col);
    else {let a=pop(t,k);frame(161,1,0,a,()=>{words(j?'24':'8',0,-28,123,'Be',900,col);words('triệu đồng',0,69,41,'Be',800,col)})}
   })
  }
  if(t>4.42)stamp('GẤP 3 LẦN',544,1340,54,-5,yellow,night,pop(t,4.42))
 }
 if(i===3){
  frame(528,798,4-6*v,1,()=>{
   sheet2(788,1039,ivory,.99,12);
   words('HÓA ĐƠN',0,-389,81,'Be',900,night);words('Bữa tối cho hai người',0,-272,52,'LoraI',600,night);
   for(let j=-324;j<=319;j+=31)rect(j,-185,16,5,night);
   dab(-322,-62,642,132,smooth(.29,.8,t));words('800.000 đ',0,-54,95,'Be',900,night);
   if(t>1.77){
    yarn([[0,23],[0,99],[-199,133],[-199,200]],smooth(1.78,2.09,t));
    yarn([[0,23],[0,99],[199,133],[199,200]],smooth(1.78,2.09,t));
    for(let j=0;j<2;j++){let x=j?187:-187;stamp('400.000 đ',x,243,54,j?-3:3,j?aqua:tomato,ivory,pop(t,2.02+j*.095),343);words(j?'Người yêu':'Bạn',x,376,44,'Be',800,night)}
   }else words('Ai sẽ trả?',0,221,81,'LoraI',600,night)
  });
  stamp('CHIA ĐÔI',520,245,69,-3,night,ivory,pop(t,1.89))
 }
 if(i===5||i===7){
  let same=i===7;
  stamp(same?'CHIA THEO LƯƠNG':'CÙNG TRẢ 400.000 Đ',526,272,67,-3,night,ivory,1,881);
  words('Tỉ lệ lương tháng đã chi',518,447,54,'Lora',700,night,873);
  for(let j=0;j<2;j++){
   let x=522,y=708+j*389,col=j?aqua:tomato,target=same?.5:j?1/3:1;
   let start=same?.24+j*.27:1.26+j*2.29, q=smooth(start,start+.58,t);
   frame(x,y,j?1:-1,1,()=>{
    sheet2(836,315,ivory,.77,29);
    words(j?'Người yêu':'Bạn',-350,-69,51,'Be',900,col,433,'left');
    words(j?'24 triệu':'8 triệu',-350,-1,36,'Be',600,night,340,'left');
    rect(-349,59,689,56,'#dddcd3',5);
    if(q>0)rect(-349,59,689*target*q,56,col,4);
    if(q>.19)frame(189,-38,0,pop(t,start+.125),()=>{
     dab(-153,4,298,104,.95);words(same?'2,5%':j?'≈ 1,67%':'5%',0,0,80,'Be',900,night,305);
    })
   })
  }
  if(!same)stamp('Cùng số tiền, khác gánh nặng',526,1344,43,-1,yellow,night,pop(t,4.75));
  else stamp('Ai kiếm nhiều, trả nhiều?',535,1348,46,-1,yellow,night,pop(t,2.64))
 }
}
function make(i,t,v){
 if(isPaper(i)){paperStory(i,t,v);return}
 low.play(i,t,v);g.drawImage(dim,0,0);
 if(i===0){
  heading2('LƯƠNG GẤP 3','VẪN CHIA ĐÔI?',-1,258,105);
  stamp('Hẹn hò 50/50',519,1267,64,-4,ivory,night,pop(t,1.61));
 }
 if(i===1){
  frame(539,300,-4,1,()=>{lift(.65);words('Chuyện tình trong',0,-63,63,'LoraI',700,ivory,800);down();stamp('MAI',0,98,144,0,yellow,night,pop(t,.19))});
  if(t<4.36){stamp('Hai hoàn cảnh',526,1244,63,2,ivory,night,pop(t,.38));}
  else stamp('Yêu nhau, ai trả tiền?',525,1244,60,-3,yellow,night,pop(t,4.37));
  note('Cảm hứng từ phim Mai  •  Netflix Việt Nam',525,1367,32);
 }
 if(i===4){
  heading2('MỖI NGƯỜI','MỘT NỬA',t,253,91,.25);
  if(t<4.36)stamp('Cùng chọn quán',523,1265,59,-3,ivory,night,pop(t,1.95));
  else stamp('Không mắc nợ nhau',531,1267,58,-4,yellow,night,pop(t,4.39))
 }
 if(i===6){
  heading2('CHIA THEO','THU NHẬP?',t,243,88,.43);
  stamp('200.000 đ',288,1196,54,-3,tomato,ivory,pop(t,1.63),398);
  stamp('600.000 đ',758,1196,54,3,aqua,ivory,pop(t,2.87),387);
  note('Mỗi chồng xu tượng trưng cho 200.000 đ',527,1337,32)
 }
 if(i===8){
  heading2('NẾU BẠN CHỈ','MUỐN ĂN MÌ?',t,266,89,1.15);
  stamp('40.000 đ',525,1240,83,-4,ivory,night,pop(t,2.35))
 }
 if(i===9){
  if(t<2.48){heading2('NGƯỜI ẤY','RỦ ĐI ĂN SANG',t,271,91,.33)}
  else {heading2('AI ĐƯỢC','CHỌN QUÁN?',t,251,121,2.59);stamp('Ai nên trả thêm?',525,1263,61,-3,ivory,night,pop(t,4.2))}
 }
 if(i===10){
  stamp('BẠN CHỌN GÌ?',533,283,91,-3,yellow,night,1,899);
  g.save();g.globalAlpha=.32;rect(0,443,1080,756,night);g.restore();
  ['A   Chia đôi','B   Chia theo lương','C   Người chọn trả thêm'].forEach((s,j)=>{
   let z=pop(t,.32+j*.827);if(!z)return;
   frame(516,607+194*j,[-2,1,-1][j],z,()=>{sheet2(835,134,ivory,.8,27+j);words(s[0],-341,2,57,'Be',900,tomato);words(s.slice(4),-254,2,55,'Be',900,night,631,'left');dab(-289,1,6,83,1,red)});
  });
  stamp('PHIM TRONG 60s',520,1270,54,-3,yellow,ink,pop(t,3.87))
 }
}
let prevIndex=-1;
const prev=canvas(W,H),pc=prev.getContext('2d');
function draw(abs){
 let i=TIMING.findIndex(o=>o.e-1e-6>abs);if(i<0)i=10;
 let data=TIMING[i],t=abs-data.s,span=data.e-data.s,v=t/span;
 let paperCut=[1,2,3,4,5,6,7,8,10].includes(i);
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
