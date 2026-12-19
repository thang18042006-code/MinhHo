renderer.shadowMap.enabled=false;renderer.setSize(RW,RH,false);
const cam=new THREE.PerspectiveCamera(43,9/16,.08,250);
const cube=new THREE.BoxGeometry(),plain=new THREE.PlaneGeometry(),lib={};
const mat=c=>typeof c==='object'?c:(lib[c]??=typeof c==='string'&&c.startsWith('!')?basic({color:c.slice(1)}):lam({color:c}));
function mesh(p,geo,c,x=0,y=0,z=0){const a=new THREE.Mesh(geo,mat(c));p.add(a);a.position.set(x,y,z);return a}
function group(p,x=0,y=0,z=0){const a=new THREE.Group();p.add(a);a.position.set(x,y,z);return a}
function b(p,c,x,y,z,w,h,d){let a=mesh(p,cube,c,x,y,z);a.scale.set(w,h,d);return a}
function pl(p,c,x,y,z,w,h){let a=mesh(p,plain,c,x,y,z);a.scale.set(w,h,1);return a}
function cy(p,c,x,y,z,r,h,n=16,axis='y'){let a=mesh(p,new THREE.CylinderGeometry(r,r,h,n),c,x,y,z);if(axis==='x')a.rotation.z=PI/2;if(axis==='z')a.rotation.x=PI/2;return a}
function beam(p,c,a1,a2,w){
 let A=new V3(...a1),B=new V3(...a2),m=A.clone().lerp(B,.5),a=b(p,c,m.x,m.y,m.z,w,A.distanceTo(B),w);a.quaternion.setFromUnitVectors(new V3(0,1,0),B.sub(A).normalize());return a
}
function radial(p,c,x,y,z,r,r2){let a=mesh(p,new THREE.RingGeometry(r,r2,40),c,x,y,z);return a}
function world(bg,key=0xffdea3,fill=0x83d8ed){
 let w=new THREE.Scene();w.background=bg.isTexture?bg:new THREE.Color(bg);
 let l=new THREE.DirectionalLight(key,2.33);l.position.set(-4,7,4);w.add(l);
 let s=new THREE.DirectionalLight(fill,1.65);s.position.set(5,2,-4);w.add(s);
 w.add(new THREE.HemisphereLight(0xe5f1fc,0x6e4a4b,1.27));return w
}
function paint(w,pos,look,fov=43,roll=0){
 cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(...pos);cam.lookAt(...look);cam.rotateZ(roll*RAD);
 renderer.render(w,cam);g.save();g.imageSmoothingEnabled=false;g.drawImage(renderer.domElement,0,0,W,H);g.restore()
}
function backdrop(cols,sun=false){
 return tex(RW,RH,(a,w,h)=>{
 let k=a.createLinearGradient(0,0,0,h);cols.forEach(([u,c])=>k.addColorStop(u,c));a.fillStyle=k;a.fillRect(0,0,w,h);
 if(sun){let X=w*.69,Y=h*.376;
 let grad=a.createRadialGradient(X,Y,42,X,Y,175);grad.addColorStop(0,'#ffd456aa');grad.addColorStop(1,'#ff773300');a.fillStyle=grad;a.fillRect(0,0,w,h);
 a.fillStyle='#ffed9e';a.beginPath();a.arc(X,Y,64,0,TAU);a.fill();
 for(let j=0;j<35;j++){let r=rnd()*110;a.globalAlpha=rnd()*.68;a.fillStyle=j%3?'#f37f54':'#feba65';a.fillRect(rnd()*w-r/2,h*.29+rnd()*165,r,j%5?1:4)}
 a.globalAlpha=1}
 })
}
const steel=0x263747,dark=0x101d2c,jet=0x071016,copper=0xbc562b,gold=0xffb72e,brass=0xad6925,alu=0xc5d2c8,coral=0xf45028,teal=0x22787b,glow='!#fff4b0',hot='!#ff5229',neon='!#71edeb';
const slate=0x282640, purple=0x483352,lilac=0x7472a3, butter=0xffdb71, cream=0xfff0d2;
function cone(p,c,x,y,z,r1,r2,h,n=16){return mesh(p,new THREE.CylinderGeometry(r1,r2,h,n),c,x,y,z)}
function label(p,s,x,y,z,w,h,col='#fff7d8',bg='#1f1631',weight=900){
 const wt=256;let txt=basic({map:tex(wt,100,(q,W,H)=>{px(q,0,0,bg,W,H);q.font=weight+' 84px Be';q.fillStyle=col;q.textBaseline='middle';q.textAlign='center';q.fillText(s,W*.5,H*.526,W*.91)})});
 return pl(p,txt,x,y,z,w,h);
}
function polybox(p,c,x,y,z,l,h,depth,d=.12){
 let shape=new THREE.Shape(),a=l*.5,b=h*.5;
 shape.moveTo(-a+d,b);shape.lineTo(a-d,b);shape.lineTo(a,b-d);shape.lineTo(a,-b+d);shape.lineTo(a-d,-b);shape.lineTo(-a+d,-b);shape.lineTo(-a,-b+d);shape.lineTo(-a,b-d);shape.closePath();
 return mesh(p,new THREE.ExtrudeGeometry(shape,{depth,bevelEnabled:true,bevelSegments:1,steps:1,bevelSize:.04,bevelThickness:.035}),c,x,y,z-depth/2);
}
function starField(p,count){
 let pts=[];for(let i=0;i<count;i++)pts.push((rnd()-.5)*22,(rnd()-.5)*32,-4-rnd()*6);
 let geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));
 const o=new THREE.Points(geo,new THREE.PointsMaterial({color:0xfff5cf,size:.034}));p.add(o);return o
}
function light(p,x,y,z,c,intensity,distance){
 let l=new THREE.PointLight(c,intensity,distance,1.45);p.add(l);l.position.set(x,y,z);return l
}
const sea=0x0a4650,sky=0x43beb8,plum=0x672939,scarlet=0xbc3830,turmeric=0xef961a,linen=0xefdbac;
function television(){
 const w=world(backdrop([[0,'#0b0f28'],[.5,'#226975'],[1,'#081333']]));
 const o=group(w);
 b(w,0x70312c,0,-1.5,1,23,.3,9);
 for(let j=-9;j<=9;j++)b(w,0x482328,j,-1.34,1,.02,.015,9);
 for(let j=-14;j<=14;j++){
   let y=Math.sin(j*.51)*.38+3;
   if(j%2===0)beam(w,jet,[(j-2)*.61,Math.sin((j-2)*.51)*.38+3,-2.1],[j*.61,y,-2.1],.035);
   cy(w,j%3===0?glow:'!#ff9536',j*.61,y-.09,-2.1,.08,.15,6);
 }
 for(const x of [-1,1]){
  b(o,jet,1.18*x,-1.22,.19,.2,.26,.8);
  beam(o,alu,[0,1.04,0],[.94*x,1.94,.05],.033);
  cy(o,brass,x*.94,1.94,.05,.059,.11,6)
 }
 cy(o,jet,0,1.09,0,.23,.21);
 polybox(o,copper,0,0,0,3.43,2.16,1.26,.16);
 polybox(o,turmeric,0,0,.64,3.25,2.005,.1,.135);
 polybox(o,slate,0,0,.72,3.14,1.885,.09,.117);
 polybox(o,jet,-.336,0,.8,2.364,1.8,.18,.22);
 polybox(o,sea,-.336,0,.923,2.164,1.653,.076,.153);
 let logo=group(o,-.345,.015,1.01);
 for(let j=0;j<2;j++){
  const tr=new THREE.Shape();tr.moveTo(-.255,-.39);tr.lineTo(.29,0);tr.lineTo(-.255,.39);tr.closePath();
  mesh(logo,new THREE.ShapeGeometry(tr),glow,(j-.5)*.49,0,0);
 }
 let scan=pl(o,'!#47a9a0',-.345,.55,1.004,2.06,.02);
 for(let j=0;j<8;j++)b(o,jet,1.193,-.81+j*.076,.79,.49,.044,.11);
 const dials=[];
 for(let j=0;j<2;j++){
  let h=group(o,1.18,.116+.523*j,.85);dials.push(h);
  cy(h,brass,0,0,0,.231,.19,12,'z');cy(h,jet,0,0,.101,.194,.08,12,'z');
  b(h,linen,0,0,.17,.06,.317,.06);
 }
 light(w,-.45,.25,2,0x61ffee,1.36,3.61);
 return (i,t,v)=>{
  let final=i===10, a=i===4?1-smooth(2.22,3,t):0;
  dials[0].rotation.z=.8+Math.floor(t*2.6)*-.44;
  dials[1].rotation.z=-.34+v;
  logo.scale.setScalar(.98+.089*Math.sin(7*t));scan.position.y=.731-1.462*((t*.73)%1);
  const r=(final?10.7-1.6*v:9.07+.85*v)-1.93*a, az=final?.3-.57*v:i===4?-.48+.51*v:.35-.45*v;
  paint(w,[r*Math.sin(az),1.38-v*.54,r*Math.cos(az)],[-.12-.24*a,.069,0],45,final?2-3*v:-4+5*v)
 }
}
function spotlight(){
 const w=world(backdrop([[0,'#11112b'],[.7,'#ae4639'],[1,'#31162d']]),0xffdfad,0x95efee);
 const o=group(w), beams=[], dust=[];
 for(let j=-16;j<=16;j++){
  cy(w,j%2===0?plum:0x8b2631,j*.49,1,-4,.42,19,7)
 }
 for(let i=0;i<3;i++){
  const r=3.06-i*.47;
  radial(w,i===1?turmeric:brass,0,.29,-3.24,r-.112,r);
  for(let j=0;j<32;j++){
   let u=TAU*j/32;cy(w,j%2?glow:'!#ffb534',Math.cos(u)*r,.29+r*Math.sin(u),-3.13,.065,.1,8,'z')
  }
 }
 for(let j=0;j<3;j++){
  cy(w,0x692135,0,-2.24+.21*j,0,2.98-.28*j,.229,32);
  cy(w,j===2?0xd07535:brass,0,-2.13+.21*j,0,2.983-.28*j,.035,32)
 }
 cy(o,jet,0,-1.64,0,.62,.1,14);cone(o,brass,0,-1.55,0,.38,.565,.1,14);cy(o,steel,0,-.95,0,.111,1.21,10);cy(o,brass,0,-.61,0,.154,.31,10);
 for(const x of [-1,1]){
  beam(o,gold,[0,-.52,0],[x*.72,-.29,0],.119);
  b(o,brass,x*.72,.16,0,.119,.93,.16);
  cy(o,turmeric,x*.7,.565,0,.166,.36,10,'x');
 }
 let head=group(o,0,.566,0);
 polybox(head,butter,0,0,0,1.11,1.63,.845,.243);
 polybox(head,jet,0,.02,.427,.998,1.38,.053,.205);
 for(let j=-4;j<=4;j++){
  let wd=(4-Math.abs(j))*.092+.765;
  b(head,j%2===0?butter:linen,0,.14*j+.048,.514,Math.min(wd,1.094),.079,.13);
 }
 b(head,brass,0,.024,.588,.13,1.424,.1);
 cy(head,coral,0,-.48,.657,.125,.062,10,'z');
 for(const x of [-1,1]){
  let p=group(w,3*x,5.4,-.5);
  let m=basic({color:x>0?0x93faff:0xffed9c,transparent:true,opacity:.21,depthWrite:false,side:THREE.FrontSide});
  cone(p,m,0,-4,0,.071,1.42,8,20);beams.push(p);
  light(w,x*1.7,1.33,1,x>0?0x50e6fd:0xff8722,2.6,6)
 }
 for(let j=0;j<76;j++){
   const v=cy(w,j%3?glow:gold,rnd()*8-4,rnd()*7-3,rnd()*2-2,.012+rnd()*.024,.055,4,'z');dust.push([v,v.position.y])
 }
 return(i,t,v)=>{
  let fadeIn=i===7?smooth(2.71,3.24,t):1;
  beams.forEach((p,j)=>{p.rotation.z=(j?1:-1)*(-.52+Math.sin(t*1.45+j*1.7)*.17);p.children[0].material.opacity=.22*fadeIn});
  dust.forEach(([u,y],j)=>{u.position.y=y+.249*t;u.rotation.x=j*.26+t*1.83});
  head.rotation.x=-.16+.13*Math.sin(t*1.83);
  let a=i===9?.53-v*.99:i===7?-.39+.54*v:-.49+.72*v;
  let r=i===9?7.87+v*2.03:i===7?11.9-4.3*v:9.6-2.18*v;
  paint(w,[r*Math.sin(a),i===9?-.42+1.77*v:1.02-v*1.82,r*Math.cos(a)],[0,.28,0],43,-2+v*4)
 }
}
function hamlet(){
 const w=world(backdrop([[0,'#303069'],[.315,'#d47976'],[.469,'#ffc778'],[.66,'#798480'],[1,'#202339']],true));
 for(let i=0;i<18;i++){
  let h=rnd()*3+1.8;
  cone(w,i%2?0x526072:0x48576a,rnd()*25-12,-.34,-9+rnd()*2,.18,3.6,h,6)
 }
 b(w,0x6a6453,0,-.5,0,25,.89,21);
 b(w,0xd49a63,0,-.01,1,1.16,.065,15);
 for(let side of [-1,1])for(let n=0;n<6;n++){
  let z=3.8-n*1.81,x=side*(1.9+rnd()*.56),h=.69+rnd()*.48;
  let o=group(w,x,0,z);
  o.rotation.y=side<0?.44:-.57;
  b(o,n%2?0xd1a66a:0xd4c7a1,0,h/2,0,1.582,h,1.22);
  let roof=cone(o,n%2?teal:0x853432,0,h+.219,0,.52,1.459,.51,4);roof.rotation.y=PI/4;roof.scale.z=.81;
  b(o,copper,.28,.36,.644,.4,.76,.04);
  for(let i=0;i<2;i++)b(o,glow,-.559+.268*i,.58,.643,.22,.32,.04);
  if(n%2===1){
   cy(w,copper,x*.52,1.38,z,.052,2.81,6);
   b(w,jet,x*.52,2.51,z,.76,.07,.084);
   let last=null;
   for(let j=0;j<=8;j++){
    let p=[x*.52,2.531-Math.sin(j*PI/8)*.31,z-3.62*j/8];
    if(last)beam(w,jet,last,p,.022);last=p
   }
  }
  cy(w,copper,x*1.7,.8,z,.16,1.66,6);
  for(let j=0;j<2;j++)cone(w,j?sea:teal,x*1.7,1.59+j*.66,z,.03,1.142-.27*j,1.944,7)
 }
 return(i,t,v)=>paint(w,[.17-.39*v,1.1+1.55*v,5.02+1.36*v],[.09,.98,-.91],51,-2.6+v*4)
}
function stall(){
 const w=world(backdrop([[0,'#133546'],[.59,'#3c978d'],[1,'#2b2432']]));
 for(let k=-9;k<=9;k++)b(w,k%2===0?0x813727:0x9e532d,0,-1.35,k*.604,19,.4,.593);
 for(let k=-8;k<=8;k++){
  let x=k*.423, c=k%2===0?linen:scarlet;
  b(w,c,x,2.32,-1.83,.421,.12,2.11).rotation.x=.29;
  b(w,c,x,1.756,-.807,.421,.48,.13);cy(w,c,x,1.525,-.81,.209,.131,8,'z')
 }
 for(let x of [-1,1])b(w,brass,2.173*x,.35,-1.64,.143,3.8,.142);
 let coins=[];
 for(let k=0;k<3;k++){
  let count=[4,8,3][k],x=.995*(k-1);
  cy(w,copper,x,-1.14,0,.534,.018,12);
  for(let n=0;n<count;n++){
   let y=n*.184-1.025,o=group(w,x,y,0);
   cy(o,turmeric,0,0,0,.489,.167,12);cy(o,butter,0,.068,0,.502,.033,12);
   cy(o,gold,0,.083,0,.423,.021,12);cy(o,brass,0,.096,0,.14,.024,4);
   coins.push([o,y,.25+.215*n+k*.093])
  }
 }
 return(i,t,v)=>{
  for(let [o,y,d] of coins){
   let u=clamp((t-d)/.335);o.position.y=y+4.75*(1-u*u)+Math.max(0,1-Math.abs((t-d-.39)*18))*.087;
   o.rotation.y=3.8*u;o.visible=t>d
  }
  paint(w,[-1.49+v*3,1.23+.98*v,8.37-v*1.52],[0,-.16,0],46,-2+v*3)
 }
}
const tv=television(),stage=spotlight(),lane=hamlet(),market=stall();
return {tv,stage,lane,market};
