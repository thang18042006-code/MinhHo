function socials() {
 const black='#09191e',cream='#fff6dc',chrome='#ffda27',verm='#f23e29';
 function showMark(x,y,d) {
  frame(x,y,-6,d/1000,()=>{
    disc(0,0,496,black);
    const arc=(start,end,co,thick)=>{g.beginPath();g.arc(0,0,432,start*RAD,end*RAD);g.lineWidth=thick;g.strokeStyle=co;g.stroke()};
    arc(-93,200,chrome,27);arc(-159,-102,verm,27);
    for(let i=0;i<60;i++)frame(0,0,i*6,1,()=>{
     if(i%5===0)rect(-9,-396,18,42,cream);else rect(-4,-394,8,18,'#96a4a1')
    })
    g.save();g.transform(1,0,-.065,1,0,0);
    words('PHIM TRONG',-2,-177,85,'Be',900,cream,571,'center',1);
    words('6',-180,59,382,'Be',900,chrome,238);
    g.fillStyle=chrome;g.beginPath();g.roundRect(-53,-97,208,292,103);g.fill();
    g.fillStyle=black;g.beginPath();g.roundRect(7,-31,89,157,45);g.fill();
    poly(g,[[33,9],[33,84],[87,47]],cream);
    words('s',234,106,244,'Be',900,chrome,139);
    g.restore();
    rect(-95,243,190,19,verm);rect(-95,243,26,19,cream)
  })
 }
 function filmBorder(x,y,n,t){
   frame(x,y,t,1,()=>{
    rect(-3000,-182,6000,364,'#061115');
    for(let j=-39;j<39;j++)for(let a of [-1,1])rect(j*85,a*152-13,47,26,'#617273',5);
    for(let i=-9;i<9;i++){
     let xo=i*420-150;g.save();g.beginPath();g.rect(xo,-119,404,238);g.clip();
     let im=[city,pursuit,change][(i+9+n)%3];g.drawImage(im,xo,-359+22*Math.sin(i*7),404,718);rect(xo,-119,404,238,'#0514195b');g.restore()
    }
   })
 }
 function storeShot(fun){fun();let c=canvas(W,H);c.getContext('2d').drawImage(output,0,0);return c}
 const city=storeShot(()=>low.boats(1.3,.23,false)),pursuit=storeShot(()=>low.road(3.3,.71,false)),change=storeShot(()=>low.coin(1.51,.3));
 const emit=()=>output.toDataURL('image/png').split(',')[1];
 const all={};
 function init(x,y,co=black){output.width=x;output.height=y;g.imageSmoothingQuality='high';rect(0,0,x,y,co)}
 init(1080,1080);showMark(540,540,1072);all['avatar']=emit();
 function makeBanner(fb){
   const w=fb?1640:2560,h=fb?720:1440;
   init(w,h);
   frame(w/2,h/2,0,fb?.737:1,()=>{
    let rad=g.createRadialGradient(0,0,36,0,0,1100);rad.addColorStop(0,'#16424a');rad.addColorStop(1,'#0a191d');rect(-1520,-920,3040,1840,rad);
    for(let i=-45;i<45;i++){rect(i*60,-1200,1,2400,'#63959326');rect(-1800,i*60,3600,1,'#63959326')}
    const clipY=fb?425:523;
    filmBorder(119,-clipY,0,-5);filmBorder(-83,clipY,1,-5);
    frame(0,0,-5,1,()=>{
     rect(-1720,-clipY+188,3440,5,verm);
     rect(-1720,clipY-192,3440,6,chrome);
    });
    for(let side of [-1,1]){
     frame(side*1119,0,side*12,1,()=>{
      for(let i=0;i<3;i++){g.strokeStyle='#43727b67';g.lineWidth=i?3:20;g.beginPath();g.arc(0,0,153+28*i,0,TAU);g.stroke()}
      for(let i=0;i<6;i++)frame(0,0,i*60,1,()=>{disc(0,-97,41,'#09181d');disc(0,-97,31,'#09171b')});
      disc(0,0,19,'#51828b')
     })
    }
    frame(0,fb?-23:0,-3,fb?.916:1,()=>{
     showMark(-536,0,365);
     words('PHIM TRONG',-294,-34,125,'Be',900,cream,746,'left',-3);
     dab(480,-37,241,150,1,chrome);
     words('60s',598,-32,125,'Be',900,black,218,'center',-7);
     rect(-290,78,65,8,verm);words('60 giây khám phá một thế giới điện ảnh.',-195,83,43,'LoraI',600,cream,922,'left');
    });
    g.save();g.globalAlpha=.42;g.fillStyle=tex;g.fillRect(-1600,-960,3200,1920);g.restore();
   });return emit()
 }
 all['youtube']=makeBanner(false);all['facebook']=makeBanner(true);
 init(W,H);g.drawImage(city,0,0);g.drawImage(shade,0,0);
 frame(540,840,-4,1.06,()=>hdr(0,0,0,3.2));
 frame(541,1225,-4,1,()=>{sheet2(760,116,cream,.68,163);words('KHI NÀO NÊN DỪNG LẠI?',0,0,54,'Be',900,black,714)});
 showMark(540,357,244);
 all['sung-rong-cover']=emit();
 return all;
}
window.pt60=socials;
