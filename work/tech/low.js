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
function sign(p,s,c,bg,x,y,z,w,h,ry=0){
 let a=pl(p,basic({map:tex(256,80,(ctx,W,H)=>{px(ctx,0,0,bg,W,H);ctx.font='900 55px Be';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=c;ctx.fillText(s,128,42,237)})}),x,y,z,w,h);a.rotation.y=ry;return a
}
function space(){
 return tex(RW,RH,(a,w,h)=>{
 let grad=a.createLinearGradient(0,0,0,h);grad.addColorStop(0,'#030815');grad.addColorStop(.42,'#0b1b38');grad.addColorStop(.75,'#153659');grad.addColorStop(1,'#040a1a');px(a,0,0,grad,w,h);
 for(let j=0;j<750;j++){let x=~~(rnd()*w),y=~~(rnd()*h);let v=rnd();px(a,x,y,v>.88?'#ffe4ac':v>.38?'#889fc0':'#405677',1,1);if(v>.986){px(a,x-2,y,'#ffe9cc',5,1);px(a,x,y-2,'#fff6e2',1,5)}}
 })
}
let moonTex=tex(768,384,(a,w,h)=>{
 px(a,0,0,'#c8c8c8',w,h);
 for(let j=0;j<410;j++){a.fillStyle=['#a7aebe','#878c9a','#d6dadb','#bebdb6','#abb2b7'][j%5];a.globalAlpha=.47;a.beginPath();a.arc(rnd()*w,rnd()*h,rnd()**2*32+3,0,TAU);a.fill()}
 for(let j=0;j<900;j++){
  let x=rnd()*w,y=rnd()*h,r=1+rnd()**4*14;
  a.globalAlpha=.73;for(let [dx,c] of [[0,'#e3e0d2'],[-.18,'#858898'],[.12,'#b9bac4']]){a.fillStyle=c;a.beginPath();a.arc(x+dx*r,y,r*(dx==0?1:.85),0,TAU);a.fill()}}
});
let earthTex=tex(1024,512,(a,w,h)=>{
 px(a,0,0,'#07699e',w,h);
 for(let i=0;i<1500;i++)px(a,rnd()*w,rnd()*h,i%2?'#0971a4':'#06649c',rnd()*32,1+rnd()*6);
 for(let path of geoLand){
 a.beginPath();for(let i=0;i<path.length;i+=2)a.lineTo((.5+path[i]/36000)*w,(.5-path[i+1]/18000)*h);
 a.closePath();a.strokeStyle='#4fd5d0';a.lineWidth=3;a.stroke();a.fillStyle='#53b59b';a.fill();a.save();a.clip();
 const o=path.length>620?200:8;for(let n=0;n<o;n++){px(a,rnd()*w,rnd()*h,n%3?'#29867b':'#dab872',4+rnd()*53,rnd()*18)}a.restore()
 }
 for(let i=0;i<260;i++){let x=rnd()*w,y=rnd()*h;
 for(let j=0;j<11;j++){a.globalAlpha=.55;a.fillStyle='#e5faff';a.beginPath();a.ellipse(x+j*3,y+Math.sin(j*.34)*4+rnd()*5,4+rnd()*11,1+rnd()*3,0,0,TAU);a.fill()}}
});
function planet(w,r,x,y,z,earth=false){let a=mesh(w,new THREE.SphereGeometry(r,40,26),lam({map:earth?earthTex:moonTex}),x,y,z);
if(earth)mesh(a,new THREE.SphereGeometry(r*1.017,40,26),basic({color:0x42dcef,side:THREE.BackSide}));return a}
function orion(w) {
 const o=group(w),white=0xf3f5ea,rim=0x82999f;
 const drum=(c,y,rt,rb,h,n=16)=>mesh(o,new THREE.CylinderGeometry(rt,rb,h,n),c,0,y,0);
 drum(white,-.38,.968,.968,1.38);drum(steel,-1.11,.98,1.02,.15);
 drum(alu,.34,1.19,1,.23);drum(jet,.488,1.19,1.2,.11);drum(white,1,.554,1.175,.94);
 drum(0x738389,1.55,.55,.556,.17);drum(steel,1.687,.355,.41,.12);drum(alu,1.79,.25,.33,.12);
 drum(brass,-1.26,.5,.36,.24);drum(steel,-1.56,.215,.414,.51);
 for(let j=0;j<12;j++){
 let a=group(o);a.rotation.y=j*PI/6;
 b(a,j%3?rim:gold,0,-.38,.969,.074,1.3,.064);b(a,steel,0,-.87,.98,.38,.225,.056);
 if(j%3!==0)b(a,0x124572,0,1.17,.772,.29,.26,.066).rotation.x=-.57;
 if(j%3===0){b(a,0xd79016,0,-.04,.96,.36,.46,.24);b(a,jet,0,.05,1.08,.25,.12,.034)}
 }
 let sensor=group(o,.025,-.17,1.08);
 b(sensor,steel,0,0,0,.67,.64,.45);b(sensor,gold,0,0,.226,.57,.57,.061);
 for(let [c,z,r] of [[dark,.275,.258],[alu,.33,.221],[jet,.402,.178],[neon,.45,.113]])cy(sensor,c,0,0,z,r,.12,12,'z');
 for(let i=0;i<4;i++){
 let solar=group(o,0,-.57,0);solar.rotation.y=(i+.5)*PI/2;
 b(solar,rim,1.34,0,0,.96,.105,.12);
 for(let j=0;j<3;j++){
 let x=2.27+j*.99;
 b(solar,brass,x,0,0,.982,.087,1.087);b(solar,0x143984,x,0,0,.91,.099,.998);
 for(let k=-2;k<=2;k++)b(solar,0x3c72bd,x+k*.177,0,0,.016,.105,.965);
 b(solar,0x67bdda,x,0,0,.945,.106,.023)
 }
 }
 o.hole=sensor;return o
}
function orbit(){
 let w=world(space(),0xfff6df,0x55bdf7),m=planet(w,8,-4,4,-14),e=planet(w,10,4,-11,-12,true),o=orion(w);
 let shaft=group(o.hole,0,0,.51),pulses=[];
 for(let i=0;i<4;i++)b(shaft,basic({color:i?'#00ffeb':'#ffffff',transparent:true,opacity:i?.12:1,depthWrite:false}),0,0,8,.018+i*.034,.018+i*.034,16);
 for(let j=0;j<7;j++)pulses.push(b(shaft,'!#ffed93',0,0,0,.06,.06,.42));
 return(t,v,i)=>{
  const lens=i===3,exit=i===10,start=i===0;
  e.position.set(exit?1:4,exit?-2:-11,exit?-13:-12);e.rotation.set(.25,-3.2+.35*v,.03);m.position.set(exit?-4:-6,exit?-11:6,exit?-4:-14);
  m.rotation.y=v*.22;
  o.rotation.order='YXZ';o.rotation.set(lens?.59:.67-.21*v,lens?-.86+.31*v:(exit?.63:1)-v*.76,(start?-.13:.18)+.13*v);
  o.position.set(lens?.42:0,exit?.1:-.25,0);
  shaft.visible=lens&&t>1.85||exit&&t>2.57||start;
  pulses.forEach((p,j)=>p.position.z=(j*2.17+t*6.5)%15.2);
  paint(w,[.6-v,1.75,lens?12-5*v:exit?19-2*v:16-2*v],lens?[-.28,-1.02,.4]:[0,0,0],45,lens?3:-7+9*v);
  let h=o.hole.localToWorld(new V3(0,0,.52)).project(cam);return[(1+h.x)*540,(1-h.y)*960]
 }
}
function road(){
 let w=world(backdrop([[0,'#061324'],[.56,'#106588'],[1,'#7fdcd5']]),0xfff4ca,0x90ffff);w.fog=new THREE.FogExp2(0x187291,.031);
 let lanes=[-4.15,.32,2.66,5],cars=[];
 for(let [x,wide,col] of [[-4.15,2.7,0xed5424],[2.66,7.1,0x39e7ce]]){
  b(w,0x122134,x,-.21,0,wide,.42,100);
  for(let s of [-1,1]){
   b(w,col,x+wide*s*.5,.03,0,.095,.24,95);b(w,alu,x+wide*s*.48,-.35,0,.11,.14,95)}
  for(let j=-8;j<=8;j++)b(w,steel,x,-2,j*5,.74,3.6,1.4)
 }
 const strips=group(w);
 for(let i=-20;i<=20;i++)for(let x of [1.49,3.83])b(strips,glow,x,.018,i*2,.065,.02,.97);
 for(let j=-8;j<=8;j++)for(let x of [-6.1,6.78]){
  b(w,steel,x,1.14,j*5,.12,2.73,.13);b(w,glow,x,2.56,j*5,.32,.29,.42)
 }
 for(let k=0;k<4;k++)for(let j=0;j<7;j++){
  let a=group(w,lanes[k],0,j*6);cars.push([a,j,k]);let paint=k===0?coral:0x13bfa6;
  b(a,jet,0,.14,0,1.47,.21,2.7);b(a,paint,0,.42,0,1.53,.53,2.68);
  b(a,0x0c2f48,0,.82,-.18,1.29,.52,1.58);b(a,paint,0,1.096,-.19,1.31,.145,1.14);
  for(let s of [-1,1]){
   b(a,glow,.483*s,.48,1.36,.382,.19,.07);b(a,hot,.51*s,.5,-1.36,.33,.14,.07);
   for(let z of [-.87,.87])cy(a,jet,.72*s,.255,z,.263,.2,8,'x')
  }
 }
 return(t,v)=>{
 for(let [a,j,k] of cars){a.position.z=(6*j+t*5+(k%2)*.58)%42-23}
 paint(w,[1.7-v*3,14+4*v,10-v*4],[.3,.33,0],67-v*3,-3+5*v)}
}
function station(){
 let w=world(backdrop([[0,'#050f29'],[.39,'#144873'],[.64,'#fa9255'],[1,'#151833']]),0xffdda2,0x49c6ff);
 let hills=group(w);for(let i=-6;i<7;i++){let a=mesh(hills,new THREE.DodecahedronGeometry(1,0),i%2?0x254f62:0x234059,i*3,-2.5,-4-rnd()*10);a.scale.set(6,4+rnd()*3,5)}
 b(w,0x23434e,0,-.43,0,70,.81,50);
 cy(w,dark,0,.18,0,2.87,.36,16);cy(w,alu,0,.994,0,2.6,1.34,16);cy(w,teal,0,1.25,0,2.635,.32,16);
 for(let i=0;i<16;i++){let h=group(w);h.rotation.y=i*TAU/16;b(h,steel,0,1,2.58,.15,1.43,.16)}
 cy(w,jet,0,1.68,0,2.69,.225,16);cy(w,alu,0,1.87,0,2.63,.16,16);
 let dome=group(w,0,1.92,0),telescope=group(dome,0,.73,0);
 for(let i=0;i<2;i++){
 let half=mesh(dome,new THREE.SphereGeometry(2.56,14,8,i*PI+.21,PI-.42,0,PI/2),lam({color:0xf0f1e7,side:THREE.DoubleSide}));half.rotation.y=PI*.5
 }
 telescope.rotation.x=.72;cy(telescope,steel,0,1.3,0,.49,2.26,14);cy(telescope,gold,0,2.41,0,.51,.096,14);cy(telescope,jet,0,2.48,0,.463,.055,14);cy(telescope,neon,0,2.54,0,.325,.069,14);
 const light=group(telescope,0,2.54,0),beams=[];
 for(let j=0;j<4;j++)beams.push(b(light,j?basic({color:'#42ffee',transparent:true,opacity:.16,depthWrite:false}):'!#cffff7',0,7,0,.039+j*.067,14,.039+j*.067));
 let banks=group(w,0,6,1);
 for(let j=0;j<18;j++){
  let c=mesh(banks,new THREE.DodecahedronGeometry(1,0),[0x8696a7,0x9fbdc5,0x698599][j%3],(rnd()-.5)*8,rnd()*.97,rnd()*2);c.scale.set(1+rnd()*2,.63+rnd()*.65,1.7)
 }
 let starmoon=planet(w,1.48,-4.3,10,-15);
 return(t,v,cloud)=>{
  let shift=cloud?smooth(.08,1.34,t):0;
  dome.rotation.y=cloud?.38:-.68+1.06*smooth(0,.69,v);
  banks.position.x=cloud?11-12*shift:25;banks.visible=cloud;
  for(let j of beams){j.scale.y=14*(1-.77*shift);j.position.y=j.scale.y*.5}
  light.visible=!cloud||t<1.31;starmoon.rotation.y=v*.16;
  paint(w,[-4+v*2,4.1,17-v*1.6],[0,2.88,0],46,-2+v*3)
 }
}
return {orbit:orbit(),drive:road(),ground:station()};
