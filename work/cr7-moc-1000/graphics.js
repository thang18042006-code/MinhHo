const screen=document.querySelector('#film'),c=screen.getContext('2d',{alpha:false}),gl=document.querySelector('#c');
const GOLD='#ffda24',BLACK='#071518',CREAM='#fff9e8',REDLINE='#f94832',center=513;
const dat=[
['2026','CRISTIANO','RONALDO','9 hay 10 bàn nữa?','MỤC TIÊU   /   1.000 BÀN'],
['2026','ĐÍCH ĐẾN','1.000','Hai cách đếm','BÀN THẮNG SỰ NGHIỆP'],
['2002','SPORTING CP','LISBON','Ngày đầu ghi bàn','07.10.2002   /   MOREIRENSE'],
['2002','BÀN ĐẦU TIÊN','01','Chân phải','SPORTING CP   /   PHÚT 34'],
['2002','NGAY TRẬN ẤY','02','Đánh đầu','SPORTING CP   /   PHÚT 90+5'],
['2002','SPORTING CP','3–0','Cú đúp đầu tiên','GẶP MOREIRENSE   /   07.10.2002'],
['2008','MANCHESTER UNITED','100','Cột mốc đầu tiên','CÚP FA   /   GẶP TOTTENHAM'],
['2015','REAL MADRID','500','Nửa đường','GẶP MALMÖ   /   30.09.2015'],
['2017','REAL MADRID','600','Đêm chung kết','CHAMPIONS LEAGUE   /   JUVENTUS'],
['2021','MANCHESTER UNITED','800','Ngày trở về','GẶP ARSENAL   /   02.12.2021'],
['2002','BÀN ĐẦU TIÊN','34′','Bạn có nhớ?','SPORTING CP   /   07.10.2002'],
['2024','BỒ ĐÀO NHA','900','Cũng phút 34!','GẶP CROATIA   /   05.09.2024'],
['2026','AL NASSR','4–2','Lại một cú đúp','GẶP AL FAYHA   /   16.12.2026'],
['2026','AL NASSR   /   PHÚT 66','990','Đánh đầu','NGUỒN   /   SAUDI PRO LEAGUE'],
['2026','AL NASSR   /   PHÚT 82','991','Chân trái','NGUỒN   /   SAUDI PRO LEAGUE'],
['2026','HAI CÁCH THỐNG KÊ','−1','Chênh một bàn','ZNEWS   /   20.12.2026'],
['2026','GẶP AL FAISALY','23.10','Đã chạm bóng?','TÌNH HUỐNG MINH HỌA   /   ZNEWS'],
['2026','CRISTIANO RONALDO','“','Từng bước một','SAUDI PRO LEAGUE   /   05.12.2026'],
['2026','MỤC TIÊU TIẾP THEO','1.000','Bạn chọn cách nào?','ĐÁNH ĐẦU   /   SÚT XA   /   VÔ LÊ']
];
dat[6][3]='Tròn một trăm';dat[9][3]='Trở lại MU';
function block(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function line(x1,y1,x2,y2,w,col){c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.lineWidth=w;c.strokeStyle=col;c.stroke()}
function circ(x,y,r,col,w=0){c.beginPath();c.arc(x,y,r,0,T);if(w){c.strokeStyle=col;c.lineWidth=w;c.stroke()}else{c.fillStyle=col;c.fill()}}
function text(str,x,y,sz,face='900 Be',color=CREAM,maxW=985,align='center',skew=0,stroke=0){
 const nm=face.split(' ');c.font=(nm.length>1?nm[0]+' ':'')+sz+'px '+nm.at(-1);
 c.save();c.translate(x,y);c.transform(1,0,skew,1,0,0);c.textBaseline='alphabetic';c.textAlign=align;
 let w=c.measureText(str).width,fac=Math.min(1,maxW/w);c.scale(fac,1);
 if(stroke){c.strokeStyle=color;c.lineWidth=stroke;c.strokeText(str,0,0)}
 else{c.fillStyle=color;c.fillText(str,0,0)}
 c.restore();return w*fac
}
function poly(points,col){c.beginPath();for(let [x,y] of points)c.lineTo(x,y);c.closePath();c.fillStyle=col;c.fill()}
function paper(w,h,col,s){
 let pt=[];for(let x=-w/2;x<w/2;x+=12)pt.push([x,-h/2+hash(x+s)*3]);
 for(let y=-h/2;y<h/2;y+=6)pt.push([w/2-hash(y-s)*6,y]);
 for(let x=w/2;x>-w/2;x-=12)pt.push([x,h/2-hash(x-s)*3]);
 for(let y=h/2;y>-h/2;y-=6)pt.push([-w/2+hash(y+s)*6,y]);
 poly(pt,col)
}
function card(str,x,y,fs,t,id){
 const s=poses(POP,Math.max(0,t),0);if(t<0)return;
 c.save();c.translate(x+jitter(id,t,.9),y+jitter(id+5,t,.78));c.rotate(-.046+sin(id*3)*.018);
 c.scale(.96+.04*s,s);c.font='700 '+fs+'px LoraI';let w=Math.min(837,c.measureText(str).width)+81,h=fs*1.54;
 c.save();c.translate(9,13);paper(w,h,'rgba(2,10,12,.64)',id);c.restore();
 paper(w,h,CREAM,id);let v=smooth(.05,.38,onTwos(t));
 if(v>0){c.save();c.translate(-w/2+19,9);c.rotate(.018);poly([[0,-fs*.19],[(w-34)*v,-fs*.24],[(w-33)*v-7,fs*.35],[-4,fs*.36]],GOLD);c.restore()}
 text(str,0,fs*.32,fs,'700 LoraI',BLACK,w-57);
 c.restore()
}
const tex=document.createElement('canvas');tex.width=540;tex.height=960;
let ct=tex.getContext('2d'),q=ct.createImageData(540,960);for(let i=0;i<q.data.length;i+=4){q.data[i]=q.data[i+1]=q.data[i+2]=random()>.5?255:0;q.data[i+3]=random()*21}ct.putImageData(q,0,0);
const dots=document.createElement('canvas');dots.width=dots.height=15;let dd=dots.getContext('2d');dd.fillStyle='#e4dcb3';dd.beginPath();dd.arc(6,6,2.3,0,T);dd.fill();
const hp=c.createPattern(dots,'repeat');
function shade(){
 let g=c.createLinearGradient(0,0,0,H);for(let [p,a] of [[0,.99],[.11,.94],[.21,.72],[.31,.26],[.4,.045],[.55,.028],[.645,.51],[.73,.946],[.9,.99],[1,1]])g.addColorStop(p,'rgba(4,17,21,'+a+')');
 block(0,0,W,H,g);c.save();c.globalAlpha=.21;poly([[0,145],[304,0],[532,0],[0,630]],hp);poly([[W,1120],[850,1410],[W,1380]],hp);c.restore();
 let gg=c.createRadialGradient(540,840,245,550,940,1030);gg.addColorStop(0,'#04121700');gg.addColorStop(1,'#010b11ab');block(0,0,W,H,gg)
}
function typeNum(str,i,a,u,cy=603){
 let letters=/[A-Z]/.test(str),sz=letters?(i===0?219:209):i===16?250:i===10?352:367;
 c.save();c.translate(center-10,cy);c.rotate(-.046);
 let p=1-Math.pow(1-clamp(a/.24),3);c.translate(0,-69*(1-p));
 c.scale(1.003+.049*u,1+.009*Math.exp(-a*5));
 const width=i===0?844:i===2?849:[3,4,5,10,12].includes(i)?705:835;
 text(str,10,14,sz,'Arch',BLACK,width,'center',-.107);
 text(str,0,0,sz,'Arch',[0,2,5,10,12].includes(i)?CREAM:GOLD,width,'center',-.107);
 c.restore()
}
function under(str,y,t,fs=34){
 c.save();c.translate(center,y);c.rotate(-.012);c.font='900 '+fs+'px Be';
 let w=clamp(c.measureText(str).width+64,245,885);
 poly([[-w*.5+14,-fs*.89],[w*.5,-fs*.89],[w*.5-14,fs*.89],[-w*.5,fs*.89]],GOLD);
 text(str,0,fs*.34,fs,'900 Be',BLACK,w-57);c.restore()
}
function boxScore(x,team,n,gap,t,clr){
 let s=poses(POP,t,0);c.save();c.translate(x,486);c.rotate(x<500?-.034:.037);c.scale(.96+.04*s,s);paper(426,335,clr,x);text(team,0,-96,38,'900 Be',BLACK,372);text(n,0,39,158,'Arch',BLACK,378,'center',-.06);line(-183,67,183,67,4,BLACK);
 text('CÒN '+gap+' BÀN',0,133,49,'900 Be',BLACK,368);c.restore()
}
function clock(x,yr,no,i,t){
 let s=poses(POP,t,0);c.save();c.translate(x,900);c.scale(.98+.02*s,s);
 let color=i===0?CREAM:GOLD;circ(0,0,193,BLACK);circ(0,0,177,color,6);
 for(let j=0;j<60;j++){let a=j*T/60;line(167*sin(a),-167*cos(a),(j%5?161:145)*sin(a),-(j%5?161:145)*cos(a),j%5?2:6,color)}
 let n=t<10?Math.floor(34*smooth(.06,.56,t)):34;text(yr,0,-91,36,'800 Be',color);text(n+'′',5,44,123,'Arch',color,260,'center',-.07);text('BÀN '+no,0,105,33,'900 Be',color);
 c.strokeStyle=REDLINE;c.beginPath();c.arc(0,0,185,-P/2,-P/2+T*n/60);c.lineWidth=11;c.stroke();c.restore()
}
function trace(x,y,r,t,col){
 c.save();c.translate(x,y);c.rotate(-.23);c.lineWidth=10;c.strokeStyle=col;c.beginPath();
 for(let i=0;i<=124*clamp(t*3);i++){let a=T*i/110;let n=r*(1+.022*sin(5*a));c.lineTo(n*cos(a),n*.685*sin(a)-7*a/6)}
 c.stroke();c.restore()
}
function lower(t,i,a,u){
 let cp=tim.find(z=>t>=z.s&&t<z.e);
 if(cp){
 let words=cp.t.split(' '),fs=52;c.font='800 '+fs+'px Be';let bx=842;
 let rows=[cp.t],w=c.measureText(cp.t).width;
 if(w>bx){
  let best=1e6;for(let j=1;j<words.length;j++){
  let l=words.slice(0,j).join(' '),r=words.slice(j).join(' '),a=c.measureText(l).width,b=c.measureText(r).width;
  let loss=Math.abs(a-b)+Math.max(0,Math.max(a,b)-bx)*8-(/[,?!]$/.test(l)?170:0)+(/(thứ|có|năm|vào|còn|một|cú|quốc|màu|lưới|nâng|chạm|là|phút|cách|gặp|Real|chân|Al|ở|anh)$/i.test(l)?221:0);
  if(loss<best){best=loss;rows=[l,r]}}
 }
 let y=1502-((rows.length-1)*35)+12*(1-smooth(0,.105,t-cp.s));for(let row of rows){text(row,center,y,fs,'800 Be',CREAM,bx);y+=71}
 }
 let s=i<2||i>14?t/60:clamp((i-2+u)/13);let x=95,w=829;
 for(let n=0;n<=50;n++){let ht=n%5?12:24;block(x+n*w/50,1650-ht/2,4,ht,n/50<=t/60?GOLD:'#344349')}
 block(x+w*t/60-3,1630,8,40,CREAM);
}
function go(t){
 t=clamp(t,0,59.999);
 const i=cuts.findLastIndex(k=>k<=t),a=t-cuts[i],d=cuts[i+1]-cuts[i],u=a/d;
 const [yr,sub,num,label,src]=dat[i];
 const {x,trail,impact}=frame(t,i,a,d,u);c.imageSmoothingEnabled=false;c.drawImage(gl,0,0,W,H);c.imageSmoothingEnabled=true;
 c.save();c.globalCompositeOperation='screen';
 function halo(pt,r,col,alpha){if(pt[2]>1||pt[0]<-260||pt[0]>1300)return;let g=c.createRadialGradient(pt[0],pt[1],0,pt[0],pt[1],r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');c.globalAlpha=alpha;block(pt[0]-r,pt[1]-r,2*r,2*r,g)}
 for(let p of lampPositions)halo(project(p),210,'#97dcff',.56);
 for(let [pos,m] of flashes){let h=Math.pow(Math.max(0,cos(12*t+112*m)),49);if(h>.06)halo(project(pos),34,'#f6fcff',h*.94)}
 c.restore();
 if(trail.length){
 c.save();for(let k=1;k<trail.length;k++){c.globalAlpha=k/18*clamp(1-impact*8);line(...trail[k-1].slice(0,2),...trail[k].slice(0,2),k*.72,GOLD)}c.restore()}
 if(impact>=0&&impact<.64||i===8||i===18||i===5){
  let n=Number(!!shots[i]),time=n?impact:a;
  for(let k=0;k<(n?38:78);k++){
   let h=hash(k*16),j=hash(k+64),j2=hash(k+310),s=(n?time:(time+3*h)%3),xp=n?x[0]+(j-.5)*1220*s:(j*W+80*sin(s*4+h*5)),yp=n?x[1]-j2*670*s+690*s*s:178+480*s+190*h;
   c.save();c.translate(xp,yp);c.rotate(s*(12*j-5));c.globalAlpha=n?1-s/.64:.84;block(-7,-3,14,7+4*sin(s*11),k%3?GOLD:CREAM);c.restore()
  }
 }
 shade();c.save();c.translate(81,161);c.transform(1,0,-.15,1,0,0);for(let p=0;p<3;p++)block(p*17,-32,10,32,GOLD);c.restore();
 text('PHIM 60S',144,159,37,'900 Be',CREAM,205,'left');line(351,146,730,146,2,'#a6b1ae76');
 text(yr,947,168,56,'Arch',GOLD,177,'right',-.102);
 if(i!==15){
  under(sub,254,a,38);
  if(i===17){text('“Từng bước',center,458,130,'700 LoraI',CREAM,895);text('một.”',center,621,178,'700 LoraI',GOLD,845)}
  else typeNum(num,i,a,u,i===0||i===2?521:609)
 }else{
  under(sub,246,a,36);boxScore(286,'SAUDI PRO LEAGUE','991','9',a+.17,GOLD);boxScore(749,'OPTA','990','10',Math.max(0,a-.22),CREAM)
 }
 if(i===1&&a>.6)trace(520,461,435,a-.65,REDLINE);
 if(i===16){
 let p=smooth(.05,1.4,a),z=smooth(1.5,3.18,a);
 c.save();c.setLineDash([22,14]);line(44,1111,44+p*414,1111-p*127,9,GOLD);line(535,938,535+z*387,938-z*201,10,CREAM);c.restore();
 trace(515,959,198,a-1.04,REDLINE);if(a>1.5){circ(715,848,66,GOLD);text('?',715,881,94,'Arch',BLACK)}
 }
 if((i===10&&a>1.4)||(i===11&&a>1.76)){let tm=i===10?a-1.4:a-1.76;clock(287,'2002','01',0,i===11?11:tm);if(i===11)clock(738,'2024','900',1,Math.max(0,tm-.126))}
 if(i===12||i===2){
  let q=smooth(.02,1,a);c.save();c.setLineDash([15,13]);c.strokeStyle=GOLD;c.lineWidth=7;c.beginPath();c.ellipse(537,960,385,186,-.18,0,q*T);c.stroke();c.restore()
 }
 if(i===0||i===2)card(label,center,1214,77,a+.25,i);
 else if(i===17)card('Mục tiêu 1.000 bàn',center,1214,65,a+.12,i);
 else card(label,center,1214,74,a+.16,i);
 text(src,center,1360,36,'900 Be',GOLD,870);
 lower(t,i,a,u);
 c.save();c.globalAlpha=.63;c.translate((Math.floor(t*12)%2)*-11,-hash(stepOf(t))*11);c.drawImage(tex,0,0,W+16,H+16);c.restore();
 if(i>0&&a<.125){let p=a/.125;c.save();c.translate(0,1030-p*1510);c.rotate(-.11);paper(2660,415,i%2?GOLD:CREAM,155);c.restore()}
 if(d-a<.12&&i<dat.length-1){c.save();c.translate(0,1030+(d-a)*12080);c.rotate(-.11);paper(2660,415,i%2?CREAM:GOLD,150);c.restore()}
}
window.go=window.renderAt=go;window.addEventListener('message',e=>{if(e.data?.type==='hf-seek')go(+e.data.time||0)});go(0);window.__built=true;
</script></html>
