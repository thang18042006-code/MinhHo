const renderer=new THREE.WebGLRenderer({canvas:document.querySelector('#c'),antialias:false,preserveDrawingBuffer:true});
renderer.setSize(RW,RH,false);
const cam=new THREE.PerspectiveCamera(52,W/H,.025,185), scene=new THREE.Scene(), sky=0x0a2029;
scene.background=new THREE.Color(sky); scene.fog=new THREE.FogExp2(sky,.013);
const P=Math.PI,T=2*P,random=rng(7100),cos=Math.cos,sin=Math.sin, v=(x=0,y=0,z=0)=>new V3(x,y,z);
function add(a,b,x=0,y=0,z=0){b.position.set(x,y,z);a.add(b);return b}
const group=(a,...q)=>add(a,new THREE.Group(),...q),mat=(k,o={})=>lam({color:k,...o}),glow=k=>basic({color:k}),make=(a,g,m,...q)=>add(a,new THREE.Mesh(g,m),...q),cube=new THREE.BoxGeometry(),box=(a,m,x,y,z,w,h,d)=>{let r=make(a,cube,m,x,y,z);r.scale.set(w,h,d);return r};
const frost=mat(0xfffbe5),metal=mat(0x273e50),ink=mat(0x112331),yellow=mat(0xffc219),gold=mat(0xffda58),citrine=glow(0xffd326),light=glow(0xfffce8),dark=mat(0x122a32),gray=mat(0x61757e),white=mat(0xe5ede1);
function rod(a,m,start,end,r,n=8){let d=end.clone().sub(start),c=make(a,new THREE.CylinderGeometry(r,r,d.length(),n),m);c.position.copy(start).addScaledVector(d,.5);c.quaternion.setFromUnitVectors(v(0,1,0),d.normalize());return c}
scene.add(new THREE.HemisphereLight(0xcdefff,0x91a0a6,1.48));
add(scene,new THREE.DirectionalLight(0xffefd2,2.46),-5,9,6);
add(scene,new THREE.DirectionalLight(0xc5e9ff,1.65),2,3,-6);
const arena=group(scene), turf=[mat(0x12715a),mat(0x157d60)],chalk=mat(0xc6ebcd);
for(let i=0;i<27;i++)box(arena,turf[i%2],0,-.0625,-13+i*2.5,76,.125,2.501);
for(let [w,d] of [[40.3,16.5],[18.32,5.5]]){
 for(let k of [-1,1])box(arena,chalk,k*w/2,.009,d/2,.12,.009,d);
 box(arena,chalk,0,.009,d,w,.009,.12)
}
box(arena,chalk,0,.007,0,70,.008,.14);
make(arena,new THREE.CircleGeometry(.135,12),chalk,0,.015,11).rotation.x=-P/2;
make(arena,new THREE.RingGeometry(9.07,9.2,32,1,.65,P-1.3),chalk,0,.014,11).rotation.x=-P/2;
let accents=glow(0xf4b01d),seats=mat(0x245161),stands=group(arena);
function stand(x,z,rot){
 let s=group(stands,x,0,z);s.rotation.y=rot;
 box(s,metal,0,.59,0,87,1.18,.6);box(s,accents,0,1.09,.36,87,.085,.08);
 for(let i=-7;i<8;i++)box(s,i%2===0?light:accents,i*5.6,.54,.338,4.5,.32,.05);
 const count=210*20,inst=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),mat(0xffffff),count),o=new THREE.Object3D();
 const colors=[0xe5dbb6,0xffbc32,0x14364b,0x395767,0x8aa0a1,0x2d4a5a,0x122b36,0x254352];
 for(let i=0;i<20;i++){
   let y=1+i*.45+(i>=10?1.4:0),z=-1.2-i*.62;
   box(s,seats,0,y,z,87,.65,.68);
   for(let j=0;j<210;j++){
      o.position.set((j-105)*.41,y+.44+random()*.15,z+.30);
      o.scale.set(.27+random()*.09,.23+random()*.18,.23);o.updateMatrix();
      inst.setMatrixAt(i*210+j,o.matrix);inst.setColorAt(i*210+j,new THREE.Color(j%27<2?0x515d63:colors[Math.floor(random()*8)]))
   }
 }
 s.add(inst);
 box(s,ink,0,6.16,-6.55,86,1.24,1.34);box(s,accents,0,6.36,-5.83,86,.135,.08);
 box(s,ink,0,12,-10,88,.55,10);box(s,light,0,11.86,-4.90,88,.056,.08);
 for(let i=-7;i<=7;i++){
   let t=i*5.9;box(s,metal,t,9.7,-6,0.13,4.9,.14);
   box(s,metal,t,11.72,-7,.13,.2,8);
   box(s,light,t,11.53,-5,3.3,.16,.5)
 }
}
stand(0,-12,0);stand(36,24,-P/2);stand(-36,24,P/2);stand(0,52,P);
const lampPositions=[];
for(let x of [-14,14,-32,32]){
 let tower=group(stands,x,0,-14);tower.rotation.y=-x*.015;
 for(let k of [-1,1])box(tower,gray,k*.44,9,0,.11,18,.12);
 box(tower,metal,0,17.6,0,5.8,3.5,.52);
 for(let a=-3;a<=3;a++)for(let j=-2;j<2;j++)box(tower,light,a*.792,18+j*.795,.29,.68,.67,.12);
 lampPositions.push(v(x,17.7,-14))
}
// Goal and a flexible knotted net. The force pulls the rear mesh away from the field.
const goal=group(arena),mNet=new THREE.LineBasicMaterial({color:0xdbf1ed,transparent:true,opacity:.49});
for(let side of [-1,1]){
 let x=side*3.66;
 rod(goal,frost,v(x,0,0),v(x,2.44,0),.068);
 rod(goal,gray,v(x,0,-1.82),v(x,2.44,-1.17),.025);
 for(let y of [0,2.44])rod(goal,white,v(x,y,0),v(x,y,y?-1.17:-1.82),.035);
}
rod(goal,frost,v(-3.66,2.44,0),v(3.66,2.44,0),.07);
let knots=[];
function grid(U,V,fn){
 for(let i=0;i<=U;i++)for(let j=0;j<=V;j++){
  if(i<U)knots.push(fn(i/U,j/V),fn((i+1)/U,j/V));
  if(j<V)knots.push(fn(i/U,j/V),fn(i/U,(j+1)/V))
 }}
grid(48,16,(u,w)=>[7.32*u-3.66,2.44*w,-1.82+w*.65]);
for(let s of [-1,1])grid(10,16,(u,w)=>[s*3.66,2.44*w,(-1.82+w*.65)*u]);
grid(48,8,(u,w)=>[7.32*u-3.66,2.44,-1.17*w]);
const raw=new Float32Array(knots.flat()),netG=new THREE.BufferGeometry(),arr=new THREE.BufferAttribute(raw.slice(),3);
netG.setAttribute('position',arr);goal.add(new THREE.LineSegments(netG,mNet));
function ripple(x,y,age){
 let a=arr.array;
 if(age<0||age>1.32)a.set(raw);
 else for(let i=0;i<raw.length;i+=3){
 let d=Math.hypot(raw[i]-x,raw[i+1]-y),u=age-.052*d;
 a[i+2]=raw[i+2]-(u>0?Math.max(0,Math.min(1,(-raw[i+2]-.5)*1.4))*1.06*Math.exp(-d*1.18-u*4.6)*sin(24*u):0)
 }
 arr.needsUpdate=true
}
// Fold 12 pentagons and 20 hexagons from an icosahedron, inset each stitched seam.
function panelBall(){
 let g=new THREE.BufferGeometry(),pos=[],cols=[],A=new THREE.IcosahedronGeometry(1,0).attributes.position,points=[],faces=[],near=[];
 function index(i){
 let q=v().fromBufferAttribute(A,i).normalize(),j=points.findIndex(k=>k.distanceTo(q)<.001);
 if(j===-1){j=points.push(q)-1;near.push(new Set())}return j}
 for(let i=0;i<A.count;i+=3){let a=index(i),b=index(i+1),c=index(i+2);faces.push([a,b,c]);near[a].add(b).add(c);near[b].add(c).add(a);near[c].add(a).add(b)}
 function point(i,j){return points[i].clone().multiplyScalar(2).add(points[j]).normalize()}
 function tri(a,b,c,color){let col=new THREE.Color(color);pos.push(...a.toArray(),...b.toArray(),...c.toArray());for(let i=0;i<3;i++)cols.push(col.r,col.g,col.b)}
 function panel(out,col){
  let centre=out.reduce((a,b)=>a.add(b),v()).normalize(),mid=out.map(p=>p.clone().lerp(centre,.028).normalize()),inside=out.map(p=>p.clone().lerp(centre,.53).normalize());
  for(let i=0;i<out.length;i++){
   const j=(i+1)%out.length,aa=out[i].clone().multiplyScalar(.993),bb=out[j].clone().multiplyScalar(.993);
   tri(aa,bb,mid[j],0x374245);tri(aa,mid[j],mid[i],0x374245);
   tri(mid[i],mid[j],inside[i],col);tri(mid[j],inside[j],inside[i],col);tri(inside[i],inside[j],centre,col)
  }
 }
 for(let [a,b,c] of faces)panel([point(a,b),point(b,a),point(b,c),point(c,b),point(c,a),point(a,c)],0xfff5db)
 near.forEach((ne,i)=>{
 let ns=[...ne].map(j=>point(i,j)),x=ns[0].clone().sub(points[i]).normalize(),y=v().crossVectors(points[i],x).normalize();x.crossVectors(y,points[i]);
 let az=p=>Math.atan2(p.dot(y),p.dot(x));ns.sort((a,b)=>az(a)-az(b));panel(ns,i===8||i===11?0xffbd00:0x111a25)
 })
 g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cols,3));g.computeVertexNormals();
 return new THREE.Mesh(g,lam({vertexColors:true,side:THREE.DoubleSide}))
}
const ball=add(scene,panelBall()),ballB=add(scene,ball.clone());
const shadow=make(scene,new THREE.CircleGeometry(1,24),basic({color:0x000802,transparent:true,opacity:.48}));shadow.rotation.x=-P/2;
let trophy=group(scene);
const cup=(r1,r2,h,y,m,n=12)=>make(trophy,new THREE.CylinderGeometry(r1,r2,h,n),m,0,y,0);
cup(.75,.87,.29,.15,ink);cup(.69,.75,.065,.33,gold);cup(.53,.67,.14,.432,yellow);
cup(.12,.52,.38,.69,yellow);cup(.155,.14,.21,.92,gold);cup(.64,.16,.35,1.17,yellow);
cup(.79,.64,.72,1.7,gold);cup(.83,.79,.08,2.1,yellow);cup(.735,.736,.01,2.143,mat(0xbf7812));
for(let k of [-1,1]){
 let path=new THREE.CatmullRomCurve3([v(k*.73,1.97,0),v(k*1.15,2.05,0),v(k*1.1,1.63,0),v(k*.58,1.28,0)]);
 make(trophy,new THREE.TubeGeometry(path,10,.065,5,false),yellow);
}
let badge=make(trophy,new THREE.CylinderGeometry(.24,.24,.045,12),yellow,0,1.7,.72);badge.rotation.x=P/2-.17;
let flashes=[];
for(let i=0;i<34;i++){
 let h=random()*6+1;flashes.push([v((random()-.5)*48,h,-12-h*1.12),random()*8])
}
const cuts=[0,2,4,6,7,8,10,12,14,16,18,19.75,22,24,26,28,30,33,34.5,36].map(x=>x*5/3);
const shots={3:[-1,1.1,1.84],4:[1,.8,.65],6:[1,1.96,1.35],7:[-1,1.94,.55],9:[-1,2.11,1.74],11:[1,1.45,1.1],13:[-1,1.98,1.68],14:[1,1.59,.53]};
const project=q=>{let p=q.clone().project(cam);return [(p.x*.5+.5)*W,(.5-p.y*.5)*H,p.z]};
function view(eye,aim,tilt=0,lens=52){cam.fov=lens;cam.updateProjectionMatrix();cam.position.copy(eye);cam.lookAt(aim);cam.rotateZ(tilt);cam.updateMatrixWorld()}
function frame(t,i,a,d,u){
 let motion=sin(t*T*2.4),cols=i<=1?0xffcb0b:i<=5?0x44ef9a:[6,9,11].includes(i)?0xf64134:i<12?0xf8ebd4:0xffc324;
 let trail=[],impact=-10,kind=shots[i],ballPos=v(0,1,6);
 accents.color.setHex(cols);ball.visible=true;ballB.visible=false;trophy.visible=false;goal.visible=true;ball.scale.setScalar(.226);ball.rotation.set(t,.75*t,0);ripple(0,0,-1);
 if(kind){
 let [r,mark,y]=kind,head=i===4||i===13;
 const land=cuts[i]+mark,delta=t-land,flight=i===3||i===4?.65:1.15;
 let p=clamp(1+delta/flight),x=r*(i===7?1.72:2.36);
 function path(h){
 return v(r*lerp(-1.65,x*r,h)+r*(i%2?.57:-.35)*sin(P*h),lerp(head?2.3:.19,y,h)+(head?.32:.85)*h*(1-h)*4,lerp(8.7,-1.32,h))
 }
 ballPos=path(p);impact=delta;
 if(delta>0){
 let m=Math.min(1,delta/.16);ballPos.z+=-.7*sin(m*P)+Math.max(0,delta-.14)*1.38;
 ballPos.y=Math.max(.2,y-4.9*delta*delta)+Math.max(0,.21*sin((delta-Math.sqrt((y-.2)/4.9))*17))*Number(y-4.9*delta*delta<.2);
 ballPos.x-=r*delta*.44;ripple(x,y,delta)
 }
 ball.rotation.set(-p*11+delta*1.85,r*p*7+delta*3,.14);
 let angle=r*[0,0,0,.5,.33,0,-.29,.33,0,-.22,0,.06,0,.34,-.2][i];
 let z=lerp(11.55,7.48,smooth(-flight,.58,delta)),rise=[3,9,14].includes(i)?.74:2.45;
 let eye=v(Math.sin(angle)*z+r*(u-.5)*.8,rise+.27*u,z);
 let aim=v(lerp(-1.65*r,r*1.28,smooth(-flight,.05,delta)),lerp(head?2.3:.25,1.17,p),lerp(8.7,-.28,smooth(0,.76,p)));
 if(i===11||i===9)eye.y+=1.8*(1-u);
 let fol=clamp(.8-.6*p);aim.lerp(ballPos,fol);
 let jolt=Math.exp(-Math.abs(delta)*15);view(eye,aim,-.045*r*(1-u)+jolt*.027*sin(90*delta),51-jolt*4);
 if(p>0&&delta<.17)for(let z=0;z<18;z++)trail.push(project(path(Math.max(0,p-.35+z*.35/17))));
 }else if(i===8){
 ball.visible=false;trophy.visible=true;goal.visible=false;trophy.position.set(0,.02,9);trophy.rotation.y=.48*sin(a*1.65);let w=lerp(-.53,.4,u),dist=lerp(7.15,6.91,u);
 view(v(dist*sin(w),1.18+u*.93,9+dist*cos(w)),v(0,1.01,9),-.04*cos(P*u));
 ballPos.set(0,0,9);
 }else if(i===2||i===12){
 goal.visible=false;let arc=-.79+u*1.56,rad=13.4-2.25*u;
 view(v(rad*sin(arc),9.9-3.4*u,12+rad*cos(arc)),v(0,0,11),.08*cos(P*u));
 ballPos.set(0,.91,11);ball.scale.setScalar(.94);ball.rotation.set(-.8,.15+2.8*u,.22)
 }else{
 let two=i===5||i===15;
 let size=two?.476:.76,alt=two?1.23:1.38;
 let arc=-.36+.65*u;let dist=(i===0?5.25:i===16?6.65:5.64)+.24*cos(u*P);
 if(i===0)dist-=.73*Math.exp(-a*6);
 if(i===18)dist-=smooth(.8,1,u)*3.1;
 let focus=v(0,alt,11);view(v(dist*sin(arc),1.45+.75*sin(P*u),11+dist*cos(arc)),focus,.048*sin(a*1.7));
 let ww=cam.position.clone().sub(focus).normalize(),xx=v(0,1,0).cross(ww).normalize();
 ballPos.copy(focus).addScaledVector(xx,two?-.629:0);ballPos.y+=.065*sin(3.2*t);
 ball.scale.setScalar(size);ball.rotation.set(.47*t,-1.85*t+(i===1?6*u:0),.5);
 if(two){ballB.visible=true;ballB.position.copy(focus).addScaledVector(xx,.629);ballB.rotation.set(t,1.7*t,.2);ballB.scale.setScalar(.476);ballB.position.y-=.07*sin(t*3.2)}
 }
 ball.position.copy(ballPos);shadow.position.set(ballPos.x,.027,ballPos.z);let size=i===8?.94:ball.scale.x;
 shadow.scale.set(size*1.25,size*(1+ballPos.y*.13),1);shadow.material.opacity=i===8?.5:.46/(1+ballPos.y*.69);
 renderer.render(scene,cam);
 return {trail,impact,x:project(ballPos)}
}
