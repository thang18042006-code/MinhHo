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
function popcorn(p,x,y,z){
 let t=group(p,x,y,z);t.rotation.y=-.23;
 const mat=basic({map:tex(64,64,(a,w,h)=>{
   a.fillStyle='#ef493e';a.fillRect(0,0,w,h);a.fillStyle='#fff4cc';
   for(let j=0;j<8;j++)a.fillRect(j*8,0,4,64);
   a.fillStyle='#9a2732';a.fillRect(0,4,w,2);a.fillRect(0,59,w,2)
 })});
 cone(t,mat,0,.42,0,.397,.295,.84,16);cy(t,cream,0,.832,0,.412,.058,16);cy(t,cream,0,.033,0,.302,.047,16);
 cy(t,0xa82723,0,.44,.343,.231,.068,12,'z');cy(t,0xffb347,0,.44,.383,.196,.016,12,'z');
 let st=new THREE.Shape();for(let j=0;j<10;j++){let v=j*PI*.2,r=j%2?.071:.154;st[j?'lineTo':'moveTo'](Math.sin(v)*r,Math.cos(v)*r)}st.closePath();mesh(t,new THREE.ShapeGeometry(st),glow,0,.442,.4);
 const kernel=new THREE.DodecahedronGeometry(.104,0);
 for(let i=0;i<48;i++){let a=i*2.399, r=.33*Math.sqrt(i/48);
 let k=mesh(t,kernel,[0xffd267,cream,0xffe3a4,0xffb854][i%4],Math.cos(a)*r,1.02-r*.49+rnd()*.07,Math.sin(a)*r);k.rotation.set(rnd()*2,rnd(),rnd()*6.28);k.scale.y=.84+rnd()*.6}
 return t
}
function cup(p,x,y,z){
 let o=group(p,x,y,z);
 cone(o,0x058994,0,.431,0,.319,.235,.86,16);cy(o,cream,0,.88,0,.349,.076,16);cy(o,cream,0,.941,0,.291,.065,16);
 cy(o,0x72f3d1,0,.197,0,.267,.088,16);cy(o,0x72f3d1,0,.675,0,.316,.081,16);
 beam(o,rose,[.03,.92,0],[.138,1.37,.051],.054);beam(o,rose,[.138,1.37,.051],[.329,1.44,.164],.055);
 cy(o,cream,0,.442,.27,.173,.053,14,'z');cy(o,0xf37b32,0,.442,.298,.119,.023,12,'z');return o
}
const rose=0xff564d;
function auditorium(){
 let w=world(0x090f28,0xffb187,0x9cd1ff);
 w.fog=new THREE.FogExp2(0x0a1024,.061);
 for(let r=0;r<5;r++){
  const bank=group(w,0,r*.5,-r*1.87);b(bank,slate,0,-.34,.06,22,.56,2.05)
  for(let j=-3;j<3;j++){
   const x=(j+.5)*1.97,m=group(bank,x,.09,0),front=r===0&&(j===-1||j===0);
   const c=front?(j===0?0x0e9fa4:0xee3342):r===0?0xb32f50:0x771f47,cc=front?(j===0?0x065465:0x8a1b36):0x4d1730;
   b(m,0x201c31,0,.311,.067,1.44,.57,1.23);
   const back=group(m,0,1.33,-.507);back.rotation.x=-.118;
   polybox(back,cc,0,0,-.031,1.65,1.95,.251);
   polybox(back,c,0,0,.126,1.48,1.82,.155);
   if(front){
    for(let side of [-1,1])b(back,cc,.551*side,-.124,.235,.018,1.287,.019);
    polybox(back,cc,0,.563,.256,1.182,.48,.09,.065);
    let id=j===-1?'G7':'G8';label(back,id,0,.568,.35,.729,.337,'#fff7bf',j===-1?'#842038':'#094962');
   }
   b(m,cc,0,.612,.377,1.63,.226,1.42);polybox(m,c,0,.719,.391,1.515,.192,1.32,.063);
   b(m,slate,.955,.53,.225,.28,.953,1.416);b(m,cc,.948,1.021,.211,.314,.129,1.493);
   if(r===0)cy(m,jet,.948,1.092,.637,.159,.033,12);
   if(front&&j===-1)popcorn(m,-.125,.866,.391).scale.setScalar(.825);
   if(front&&j===0)cup(m,.194,.862,.32).scale.setScalar(.813);
  }
 }
 b(w,0x141b36,0,2.2,-9.1,27,13,.24);b(w,jet,0,5.58,-8.79,2.21,.92,.22);
 b(w,'!#fff4ca',0,5.61,-8.61,.567,.38,.18);b(w,neon,0,4.56,-8.64,21,.063,.052);
 let beamMat=basic({color:0xade8ff,transparent:true,opacity:.107,depthWrite:false,side:THREE.DoubleSide});
 let beam1=cone(w,beamMat,0,5,-.99,3.8,.17,15.5,16);beam1.rotation.x=PI/2+.094;
 let spots=light(w,0,3.52,1.77,0xffcd89,4.8,7);
 let specks=starField(w,110);specks.position.set(0,2.55,4.49);
 for(let j of [-1,1]){
  for(let u=0;u<4;u++){
   b(w,0x691933,j*(3.43+u*.5),5.13,-8.1,.477,7.36,.421);
   b(w,hot,j*(3.43+u*.5),5.138,-7.85,.026,7.36,.08)
  }
 }
 return(i,t,v)=>{
  let u=smooth(0,1,v);spots.intensity=4.55+.81*Math.sin(t*4.4)+.17*Math.sin(t*23);specks.position.y=2.13+t*.098;specks.rotation.z=t*.028;
  if(i===0)paint(w,[-1.82+2.1*u,2.84+.42*u,7.58-.86*u],[0,1.34,.11],55,-4+5*u);
  if(i===3)paint(w,[.21+1.25*v,5.41-3.25*u,7.58-.62*v],[0,1.33,0],53,4-5*v);
  if(i===4)paint(w,[-2.06+1.44*v,2.97-.13*u,4.74-.63*v],[-.966,1.493,.02],49,-3+4*v);
  if(i===5)paint(w,[.07+1.52*u,2.58+.35*v,4.19+.69*v],[.976,1.456,.07],50,1-4*v);
  if(i===10)paint(w,[.68-1.66*v,2.79-.66*v,6.7+1.46*v],[0,1.14,.03],54,-2+3*v)
 }
}
function constellation(){
 const w=world(backdrop([[0,'#060a1c'],[.39,'#1e1740'],[.64,'#0f2744'],[1,'#070f21']]));
 const stars=starField(w,490),system=group(w), globes=[];
 const colors=[0xf09a32,0x32c3c4,0xb054d5], rings=['!#ffdf91','!#88fff7','!#e8aeff'];
 for(let i=0;i<3;i++){
  let o=group(system),sub=group(o);
  mesh(sub,new THREE.IcosahedronGeometry(.92,2),colors[i]);
  for(let k=0;k<22;k++){
   let x=group(sub);x.rotation.z=rnd()*4.3;x.rotation.y=rnd()*6;
   let tile=mesh(x,new THREE.IcosahedronGeometry(rnd()*.18+.07),[0xffdf83,0x258094,0x743a98][i],0,.862,0);tile.scale.set(1.1,.6,1.45)
  }
  let halo=group(o);halo.rotation.set(1.21,i*.24-.22,-.54+i*.37,'ZYX');
  mesh(halo,new THREE.RingGeometry(1.05,1.138,34),basic({color:rings[i].slice(1),side:THREE.DoubleSide}));
  mesh(halo,new THREE.RingGeometry(1.217,1.233,34),basic({color:rings[i].slice(1),side:THREE.DoubleSide}));
  mesh(halo,new THREE.IcosahedronGeometry(.098),glow,1.24,0,0);globes.push({o,sub,halo});
 }
 return(t,v)=>{
  const k=smooth(0,.97,v);
  globes.forEach(({o,sub,halo},i)=>{
   let a=.54*PI-i*TAU/3+.42*(v-.5);let r=2.029-.671*k;
   o.position.set(Math.cos(a)*r,Math.sin(a)*r-.154,Math.sin(a*.53)*.36);
   sub.rotation.set(.12*i,.63*t+.54*i,.14*t);
   halo.rotation.z=i+1.26*t;
   o.scale.setScalar(.91+.088*Math.cos(t+i));
  });
  stars.rotation.z=.068*t;paint(w,[.46-v,.36,10.8-.9*k],[0,.12,0],53,2-4*v)
 }
}
function booth(){
 let w=world(backdrop([[0,'#150d27'],[.42,'#502848'],[1,'#db7350']]));
 const floor=group(w);
 for(let j=0;j<16;j++)b(floor,j%2?0x723b36:0x8e5138,0,-1.56,-7+j*.89,22,.18,.877);
 for(let j=0;j<12;j++){
  let s=group(w,(j-6)*1.1,-.55,-3.18);
  b(s,j%2?0x5e1437:0x741c39,0,1.98,-1,1.13,10,1.376);
  cy(s,0x992d43,-.41,2,-.33,.23,9,7);
 }
 let o=group(w,-.12,0,0);o.rotation.y=-.59;
 for(let x of [-.83,.83])for(let z of [-.51,.48])b(o,jet,x,-1.26,z,.25,.42,.23);
 polybox(o,slate,0,-.21,0,2.33,1.69,1.16,.18);
 polybox(o,0x176775,0,-.232,.633,2.086,1.481,.14,.113);
 polybox(o,0x219292,0,-.23,.719,1.88,1.26,.01,.08);
 for(let i=0;i<7;i++)b(o,steel,-.75+i*.156,-.246,.786,.072,.623,.05);
 cy(o,gold,.661,-.42,.791,.153,.067,14,'z');cy(o,jet,.661,-.424,.857,.092,.105,14,'z');
 for(let j=0;j<3;j++)cy(o,j?glow:hot,.44+.158*j,.08,.797,.051,.051,8,'z');
 const wheels=[];
 for(let x of [-.827,.827]){
  beam(o,steel,[x*.45,.32,0],[x,1.27,0],.135);
  const f=group(o,x,1.24,.268);wheels.push(f);
  cy(f,jet,0,0,0,.747,.31,28,'z');cy(f,0xffab41,0,0,.172,.745,.071,32,'z');cy(f,0xffe2aa,0,0,.221,.665,.037,32,'z');
  for(let k=0;k<6;k++){let a=k*TAU/6;cy(f,dark,.415*Math.cos(a),.415*Math.sin(a),.249,.153,.039,12,'z')}
  cy(f,gold,0,0,.27,.132,.084,14,'z');cy(f,dark,0,0,.33,.055,.076,8,'z')
 }
 cy(o,brass,1.23,-.061,0,.4,.29,16,'x');cy(o,slate,1.539,-.061,0,.321,.474,12,'x');
 cy(o,gold,1.81,-.061,0,.358,.086,16,'x');cy(o,glow,1.856,-.061,0,.285,.076,16,'x');
 let lens=cone(o,basic({color:0xffde7e,transparent:true,opacity:.28,depthWrite:false,side:THREE.DoubleSide}),4.89,-.061,0,1.44,.27,6.02,16);lens.rotation.z=-PI/2;
 light(w,2,.04,1.42,0xffc354,6,5);let specks=starField(w,490);specks.position.z=7;
 return(t,v)=>{wheels.forEach(a=>a.rotation.z=-1.01*t);specks.position.y=.165*t;lens.material.opacity=.226+.024*Math.sin(9*t);paint(w,[-1.56+v*1.49,1.66-.44*v,7.46-.17*v],[.12,.14,0],51,-3.5+v*5)}
}
const hall=auditorium(),space=constellation(),old=booth();
return{hall,space,old};
