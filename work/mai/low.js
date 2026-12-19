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
const w=world(backdrop([[0,'#11142f'],[.27,'#544987'],[.43,'#ea7064'],[.53,'#ffb859'],[1,'#251731']]),0xffdbb2,0x8793ff);
const plum=0x502136,oak=0xc6754f,rose=0xd62e54,peach=0xff8654,cream=0xffecc1,clay=0x96374a,pine=0x17867e,sea=0x40bea4,leaf=0x3e9142,silver=0xa1d9de;
function shape(p,c,x,y,z,xx,yy,zz,r=0){
 let a=mesh(p,new THREE.DodecahedronGeometry(1,0),c,x,y,z);a.scale.set(xx,yy,zz);a.rotation.z=r;return a
}
function lamp(p,c,x,y,z,sz){let a=mesh(p,new THREE.OctahedronGeometry(sz),c,x,y,z);a.scale.y=1.37;return a}
function shade(p,x,y,z,xx,zz,c=0x8e3f36){let a=cy(p,c,x,y,z,1,.012,20);a.scale.set(xx,1,zz);return a}
function cone(p,c,x,y,z,t,u,h,n=16){return mesh(p,new THREE.CylinderGeometry(t,u,h,n),c,x,y,z)}
function sign(p,s,c,bg,x,y,z,width,height){
 return pl(p,basic({map:tex(256,96,(a,W,H)=>{px(a,0,0,bg,W,H);a.font='900 64px Be';a.textAlign='center';a.textBaseline='middle';a.fillStyle=c;a.fillText(s,128,53,231)})}),x,y,z,width,height);
}
let city=group(w);
for(let j=0;j<2;j++)for(let k=-9;k<10;k++){
 const z=-13+j*6, h=2+rnd()*(j?2.25:4.2), l=group(city,k*1.86,0,z-.75*rnd());
 b(l,[0x23213d,0x243053,0x3a2443,0x264155][(k+10)%4],0,-3+h*.47,0,1.72,h,2);
 b(l,0x29233e,.29,-2.85+h*.97,0,.72,.44,1);
 for(let y=0;y<h-.6;y+=.55)for(let i=-1;i<2;i++)if(rnd()>.5)b(l,rnd()<.73?'!#ffd18a':'!#ff8569',i*.486,y-2.58,1.01,.24,.24,.022)
}
let tower=group(city,2.36,-3,-10);for(let j=0;j<4;j++){
 b(tower,0x224368,0,1.5+1.56*j,0,2.13-.4*j,3.04,1.7-j*.38)
 for(let k=-1;k<=1;k++)b(tower,k===0?neon:'!#61a4de',k*(.94-.18*j),1.32+j*1.56,.87-.19*j,.064,2.63,.08)
}
cy(tower,neon,0,7.66,0,.05,1.63,6);lamp(tower,hot,0,8.5,0,.084);
for(let y of [-.44,.35]) b(w,plum,0,y,-3.87,33,.09,.09);
for(let x=-15;x<=15;x+=.77)b(w,0x361939,x,-.45,-3.86,.07,1.62,.07);
for(let j=0;j<25;j++)b(w,j%2?0x512c41:0x612e3d,0,-1.25,j*.52-6.3,60,.12,.51);
let wires=group(w);
for(let i=-12;i<12;i++){
 let x=.59*i,f=s=>2.03+.048*s*s;
 beam(wires,plum,[x,f(x),-3.45],[x+.59,f(x+.59),-3.45],.025);
 cy(wires,plum,x,f(x)-.085,-3.45,.017,.17,5);
 cy(wires,brass,x,f(x)-.195,-3.45,.057,.069,7);
 shape(wires,i%3?'!#ffcf66':'!#fff1c2',x,f(x)-.308,-3.45,.091,.121,.091)
}
let table=group(w),dinner=group(table),noodle=group(table),coins=group(table);
cy(table,plum,0,-.59,0,.23,1.3,10);cy(table,0x7c3a30,0,-.13,0,2.39,.23,32);
cy(table,brass,0,-.066,0,2.403,.053,32);cy(table,oak,0,-.02,0,2.38,.055,32);
b(table,0x99404e,0,.011,0,.86,.014,4.6);
for(let x of [-.334,-.298,.298,.334])b(table,0xf3aa6b,x,.021,0,.015,.008,4.59);
for(let side of [-1,1]){
 let ch=group(table,side*2.36,-.5,.01);ch.rotation.y=side*1.28;
 b(ch,0x77293c,0,0,0,1.76,.17,1.36);b(ch,0xaa3544,0,.64,.63,1.75,1.34,.16);b(ch,0xef9c50,0,1.22,.63,1.79,.052,.18)
 for(let i of [-1,1])for(let j of [-1,1])b(ch,plum,i*.7,-.36,j*.45,.12,.8,.12);
}
function cup(p,x,z,c){
 let o=group(p,x,.028,z);shade(o,.044,.008,-.071,.29,.26);
 cy(o,cream,0,.052,0,.235,.041,12);cy(o,silver,0,.095,0,.175,.06,12);
 cone(o,c,0,.375,0,.19,.135,.52,12);cy(o,cream,0,.65,0,.2,.036,12);
 cy(o,'!#fc714b',0,.67,0,.155,.018,12);beam(o,ivoryx,[.02,.64,0],[.132,1.07,-.09],.029);
 cy(o,0xfc8420,-.113,.692,.03,.115,.04,10,'z');cy(o,glow,-.113,.692,.058,.085,.016,10,'z')
}
let ivoryx=0xfff5df;
function pasta(p,x,z,c){
 let s=group(p,x,.025,z);
 shade(s,.07,.017,-.03,.695,.663);
 cy(s,c,0,.062,0,.695,.052,24);cone(s,cream,0,.116,0,.688,.49,.073,24);
 cy(s,0xffb878,0,.158,0,.531,.029,24);cy(s,ivoryx,0,.176,0,.503,.022,24);
 for(let j=0;j<5;j++){
  let r=.315-j*.035,a=mesh(s,new THREE.TorusGeometry(r,.069,5,13),j%2?gold:peach,.043*Math.cos(j),.21+j*.045,.04*Math.sin(j));a.rotation.x=1.59+j*.044;
 }
 shape(s,0xb82619,0,.352,0,.287,.114,.31)
 for(let j=0;j<8;j++){let a=j*.785;shape(s,j%2?0xf24326:leaf,.3*Math.cos(a),.351,.308*Math.sin(a),.078,.07,.111,a)}
 shape(s,0x4eac45,-.051,.48,0,.123,.064,.075,.54);shape(s,0x4eaf64,.065,.48,0,.109,.069,.078,-.56)
}
let flame=[];
function candle(p,x,z,h){
 let a=group(p,x,.035,z);shade(a,.051,.008,-.025,.185,.164);cy(a,brass,0,.026,0,.165,.052,12);cy(a,0xffd695,0,h/2+.05,0,.116,h,10);cy(a,plum,0,h+.09,0,.01,.081,6)
 flame.push(lamp(a,glow,0,h+.19,0,.074));
}
function bouquet(p,z){
 let x=group(p,0,.031,z);
 shade(x,.072,.012,-.077,.383,.341);cone(x,pine,0,.194,0,.323,.217,.342,9);cone(x,sea,0,.48,0,.143,.323,.23,9);
 cy(x,pine,0,.628,0,.146,.21,9);cy(x,gold,0,.715,0,.16,.058,9);
 for(let k=-2;k<=2;k++){
  let f=group(x,k*.187,1.49-.11*Math.abs(k)+.077*Math.sin(k*4),.139*Math.cos(k*4));
  beam(x,leaf,[0,.66,0],f.position.toArray(),.041);f.rotation.z=-k*.189;
  shape(f,leaf,k<0?-.073:.073,-.231,0,.17,.059,.072,k<0?-.52:.61);
  shape(f,k%2?rose:0xef402b,0,0,0,.167,.19,.16);
  for(let i=0;i<4;i++){let a=i*TAU/4+.785;shape(f,k%2?0xff6244:0xfd9480,.111*Math.sin(a),.03,.105*Math.cos(a),.109,.181,.094,.22*Math.sin(a))}
  shape(f,0xffb842,0,.16,0,.089,.061,.085);
 }
}
pasta(dinner,-.94,.18,sea);pasta(dinner,.94,.18,rose);
cup(dinner,-1.15,-.92,0xff633c);cup(dinner,1.14,-.91,0xff804b);
bouquet(dinner,-1.244);candle(dinner,-.22,-.16,.46);candle(dinner,.13,.08,.26);
for(let s of [-1,1]){
 let n=group(dinner,s*.928,.029,1.05);b(n,s===1?pine:0x8c324e,0,0,0,1.09,.023,.223);
 b(n,silver,-.01,.04,0,.803,.03,.054);for(let j=-1;j<2;j++)b(n,silver,.43,.04,j*.052,.22,.038,.021)
 b(n,silver,.293,.04,0,.074,.031,.125);
}
let noodles=group(noodle,0,.06,0);
shade(noodle,.2,.039,-.056,1.14,.99,0x7e3540);
cy(noodles,dark,0,.057,0,.58,.085,16);
cone(noodles,pine,0,.391,0,1.071,.537,.636,16);
cone(noodles,cream,0,.508,0,.956,.87,.102,16);
cy(noodles,ivoryx,0,.71,0,1.082,.066,16);cy(noodles,0xad441b,0,.75,0,1.017,.038,16);
for(let k=0;k<18;k++){
 let a=mesh(noodles,new THREE.TorusGeometry(.15+k*.012,.03,4,10,TAU*.83),k%2?gold:cream,.475*Math.cos(k*1.7),.772+.012*(k%4),.47*Math.sin(k*1.7));a.rotation.x=1.43;a.rotation.z=k*1.225;
}
for(let i=0;i<15;i++)b(noodles,leaf,Math.sin(i*3)*.57,.852+.04*Math.cos(i),Math.cos(i)*.62,.089,.071,.095).rotation.y=i;
shape(noodles,ivoryx,-.314,.852,.188,.407,.077,.34);shape(noodles,gold,-.324,.94,.188,.173,.082,.155)
for(let i=0;i<3;i++)shape(noodles,0xb04325,.513,.878,(i-1)*.227,.29,.087,.212,-.33);
for(let x of [.26,.456])beam(noodles,plum,[-.61,.832,-.44],[x+1.06,1.037,-.059+x],.06);
let vapor=[];for(let a=0;a<6;a++){
 let n=mesh(noodles,new THREE.OctahedronGeometry(1),basic({color:0xfaf5d1,transparent:true,opacity:.15,depthWrite:false}),0,0,0);vapor.push(n)
}
cup(noodle,-1.033,-1.05,pine);
let cash=[]; // four equal bundles
for(let k=0;k<4;k++){
 let side=k===0?-1:1;
 let o=group(coins,side*.75,.07+Math.max(0,k-1)*.44,0);
 cash.push(o);
 for(let j=0;j<4;j++){
  cy(o,brass,0,.11*j,0,.532,.106,12);cy(o,j%2?gold:0xff9c20,0,.11*j+.032,0,.538,.053,12)
 }
 cy(o,gold,0,.399,0,.48,.048,12);cy(o,0xffcf53,0,.43,0,.37,.03,12);
 b(o,brass,0,.453,0,.078,.019,.471);
 for(let x of [-.1,.1])b(o,brass,x,.453,x*.91,.18,.022,.061)
}
for(let x of [-.75,.75])shade(coins,x,.04,0,.6,.57)
let room=group(w);
for(let k of [-1,1]){
 const home=group(room,k*1.29,-1.1,-.83);
 b(home,k<0?clay:0x2a4867,0,1.8,0,2.2,3.6,1.13);
 for(let j=0;j<3;j++){
  b(home,k<0?0xebb175:sea,0,1.1*j+.9,.57,2.31,.079,.49)
  for(let l of [-1,0,1]){
   b(home,0x182438,.621*l,1.1*j+.51,.572,.548,.72,.046);
   b(home,j===1||l===1?glow:0x3b748a,.621*l,1.1*j+.51,.596,.456,.622,.045);
   b(home,dark,.621*l,1.1*j+.51,.624,.023,.616,.015)
  }
 }
}
sign(room,'CÀ PHÊ','#ffe783','#5f162b',-1.31,.49,-.008,1.53,.438);
sign(room,'HOTEL','#85ffe3','#153447',1.316,.49,-.008,1.71,.438);
for(let side of [-1,1]){
 for(let ii=0;ii<7;ii++){let a=b(room,ii%2?(side<0?rose:pine):cream,1.29*side+.27*(ii-3),.163,.028,.269,.062,.582);a.rotation.x=.35}
 cy(room,brass,2.13*side,-.28,.625,.054,1.89,7);
 shape(room,glow,2.13*side,.713,.625,.136,.214,.136)
 for(let y=0;y<3;y++)b(room,brass,side*1.29,.9+y*.51,.1,2.24,.041,.045);
}
let traffic=group(room);b(traffic,sea,0,-.98,.99,1.11,.29,.59);b(traffic,steel,0,-.78,.99,.72,.251,.56);
for(let x of [-1,1]){
 b(traffic,glow,.54*x,-.96,.99,.061,.107,.58);cy(traffic,dark,.333*x,-1.09,1.28,.143,.094,9,'z');cy(traffic,alu,.333*x,-1.09,1.337,.078,.036,9,'z')
}
function play(i,t,v){
 const street=i===1;room.visible=street;wires.visible=!street;table.visible=!street;traffic.position.x=-4+8.7*v;
 dinner.visible=![6,8].includes(i);noodle.visible=i===8;coins.visible=i===6;
 for(let j=0;j<flame.length;j++){flame[j].scale.y=1.42+Math.cos(t*14+j)*.17;flame[j].rotation.z=.106*Math.sin(t*7.41+j)}
 for(let j=0;j<vapor.length;j++){
  let q=(t*.625+j*.167)%1;let a=vapor[j];a.position.set(.28*Math.sin(j*2.8)+Math.cos(t*2+j)*.121,.88+q*1.23,.06*Math.sin(j));a.material.opacity=.26*(1-q);a.scale.set(.066+.086*q,.135+.088*q,.071);
 }
 cash.forEach((o,k)=>{let q=smooth(.33+.49*k,.72+.49*k,t);o.position.y=.09+Math.max(0,k-1)*.44+3.5*(1-q);o.rotation.y=1.03*(1-q)+.14*k;o.visible=q>0});
 if(i===0)paint(w,[-1.75+2.4*v,2.63-.42*v,5.36-.43*v],[0,.21,0],51,-2.7+4*v);
 if(i===1)paint(w,[1.16-2.39*v,1.78+.56*v,7.38-.54*v],[0,.39,0],58,-1+2*v);
 if(i===4)paint(w,[.72-.98*v,5.12+.48*v,1.43-v],[0,.02,0],54,9-15*v);
 if(i===6)paint(w,[-.96+1.97*v,2.48-.41*v,5.17-.2*v],[0,.52,0],51,-2+4*v);
 if(i===8)paint(w,[1.96-1.49*v,3.79-.76*v,3.49],[0,.91,-.19],44,3-7*v);
 if(i===9)paint(w,[2.47-1.98*v,1.3+1.74*v,4.8-.28*v],[0,.49,0],52,4-6*v);
 if(i===10)paint(w,[.88-2.03*v,2.12-.24*v,5.61+.45*v],[0,.57,0],50,2-4*v);
}
return {play}
