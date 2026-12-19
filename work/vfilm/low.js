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
function blocks(tone){
 const pal=[['#263449','#101c2b','#feb365','#467281'],['#18363f','#11252e','#89eae0','#377787'],['#242f3c','#343d4e','#ff9e47','#64737f'],['#172633','#16384c','#feead0','#327493']];
 let C=pal[tone];return basic({map:tex(64,192,(a,w,h)=>{
  px(a,0,0,C[0],w,h);for(let x=0;x<8;x++){px(a,x*8,0,C[1],6,h);for(let y=0;y<24;y++){let r=rnd();px(a,x*8+1,y*8+1,r>.81?C[2]:r>.48?C[3]:C[0],5,4)}}
  for(let i=0;i<4;i++)px(a,0,i*48,C[1],w,1)
 })})
}
const facades=Array.from({length:8},(_,i)=>blocks(i%4));
function coast(){
 const sky=backdrop([[0,'#102c43'],[.19,'#75404b'],[.31,'#ec6543'],[.46,'#ffbe5c'],[.6,'#ffb965'],[1,'#267d7c']],true);
 let w=world(sky);w.fog=new THREE.FogExp2(0xe57a55,.009);
 for(let k=0;k<14;k++){let a=mesh(w,new THREE.DodecahedronGeometry(1,0),0x273047,(k-6)*12,0,-53-rnd()*12);a.scale.set(19,13+rnd()*14,17);a.rotation.z=(rnd()-.5)*.6}
 for(let r=0;r<3;r++)for(let j=-12;j<=12;j++){
 let x=3.6*j+rnd(),h=(r===2?3.4:9)+rnd()*(r===2?4:12),z=-30+r*8+rnd()*2;
 if(Math.abs(x)<7&&r<2)h*=.65;
 b(w,facades[Math.floor(rnd()*8)],x,h/2,z,2+rnd()*1.4,h,2.8);
 b(w,steel,x,h+.25,z,1.65,.52,1.65);if(j%2)b(w,jet,x,h+.94,z,.075,1.9,.075)
 }
 let tower=group(w,-3,0,-13);
 for(let j=0;j<3;j++){
 let x=j*1.23,h=24-j*3.8;
 b(tower,facades[1],x,h/2,0,1.21,h,3.4);b(tower,alu,x-.6,h*.5,1.73,.075,h,.08);
 b(tower,steel,x,h+.14,0,1.23,.3,3.4);if(j<2)b(tower,alu,x,h+1.7,0,.078,3.6,.08);
 }
 for(let j=0;j<5;j++){const y=4+j*4,r=j>=4?.63:j===3?1.87:3.04;beam(tower,glow,[-.61,y,1.8],[r,y+4,1.8],.071);if(j<4)beam(tower,glow,[r,y,1.8],[-.61,y+4,1.8],.071)}
 for(let x of [-10,7.8,15]){let h=14+rnd()*6;b(w,facades[7],x,h*.5,-11,3.2,h,3);b(w,steel,x,h+.25,-11,2.3,.55,2.1);
 for(let j of [-1.52,1.52])b(w,hot,x+j,h*.5,-9.42,.08,h,.09)}
 b(w,0x151f30,0,.4,-10,140,.8,2);b(w,glow,0,.83,-9,140,.1,.1);
 let sea=basic({map:tex(512,512,(a,W,H)=>{
 px(a,0,0,'#114554',512,512);for(let j=0;j<4400;j++){let x=rnd()*W,y=rnd()*H;px(a,x,y,['#12394a','#0a2d3c','#236273','#30747a','#8eb1a1'][Math.floor(rnd()*4.15)],3+rnd()*23,rnd()*1.9)}
 for(let e=0;e<23;e++){let x=rnd()*W,col=['#ffb441','#f79a4f','#65d9bc','#f05e3a'][e%4];for(let j=0;j<96;j++){let y=rnd()**2*365;px(a,x+(rnd()-.5)*(y*.15+10),y,col,1+rnd()*10,rnd()*2)}}
 })});sea.map.repeat.set(3,1);
 pl(w,sea,0,0,16,123,51).rotation.x=-PI/2;
 let boat=group(w,0,0,14);
 b(boat,jet,0,.32,0,6,.61,1.45);b(boat,coral,0,.64,0,6.1,.14,1.5);b(boat,0x285f59,0,1,0,5.55,.65,1.39);
 for(let j=0;j<2;j++){b(boat,alu,0,1.37+j*.87,0,5.95,.1,1.67);for(let k=-5;k<=5;k++)b(boat,glow,k*.48,1.08+j*.78,0,.37,.34,1.42)}
 b(boat,ivory,0,1.86,0,5.48,.67,1.32);b(boat,dark,-.7,2.49,0,.59,.5,.5);b(boat,hot,-.7,2.76,0,.6,.1,.5);b(boat,steel,.5,2.99,0,.061,1.76,.061);
 for(let j=0;j<16;j++)b(boat,'!#71a79c',-3-rnd()*2,.09,.75-rnd()*1.5,.1+rnd()*1.7,.03,.09);
 return(t,v,end)=>{sea.map.offset.x=t*.003;boat.position.x=(-6+v*12)*(end?-1:1);boat.position.y=.05+.055*Math.cos(4*t);boat.rotation.z=.016*Math.sin(t*3);paint(w,[end?5-v*6:-5+v*6,end?3.3:4.8-v,32-4*v],[0,end?8.3:8.2,-7],end?48-3*v:48-2*v)}
}
function street(){
 let w=world(backdrop([[0,'#10212f'],[.38,'#1c566b'],[1,'#f89a41']]),0x83e9f6,0xfe672a);
 w.fog=new THREE.FogExp2(0x144555,.028);
 let rd=tex(256,512,(a,W,H)=>{
  px(a,0,0,'#142835',W,H);
  for(let i=0;i<3500;i++)px(a,rnd()*W,rnd()*H,rnd()>.5?'#0f1b27':'#213444',rnd()*1.4,5+rnd()*16);
  for(let k of [27,55,194,216])for(let j=0;j<400;j++)px(a,k+(rnd()-.5)*21,rnd()*H,(k==27||k==194)?'#994a3d':'#166575',rnd()*2,1+rnd()*16);
  for(let i of [30,33,222,225])px(a,i,0,'#f5b23e',1.65,H);
  for(let i of [85,170])for(let j=0;j<8;j++)px(a,i,j*64,'#b3cab7',2.3,28);
 });rd.repeat.y=6;
 pl(w,basic({map:rd}),0,-.02,-25,16,174).rotation.x=-PI/2;
 let lane=group(w),slabs=[];
 for(let s of [-1,1]){
 b(lane,0x344353,s*8,.14,-23,3.7,.28,140);
 for(let j=-11;j<=4;j++){
 let x=9.7*s,z=j*5.4,h=16+rnd()*24;
 b(lane,facades[Math.floor(rnd()*7)],x,h*.5,z,5.3,h,5.23);
 b(lane,dark,x,2,z,5.38,4,5.35);b(lane,j%2?hot:neon,6.94*s,3.72,z,.21,.12,4.9);
 for(let n=0;n<4;n++)b(lane,j%3?0x517b80:0xc85439,6.99*s,1.94,z+n-1.57,.21,2.45,.78);
 let br=[0x1a3144,0x712627,0x12656a,0xd29b29][(j+12)%4],li=[neon,glow,hot,hot][(j+12)%4];
 let a=group(lane,5.82*s,5.4+2*rnd(),z+2);a.rotation.y=-s*.36;
 b(a,br,0,0,0,1.64,5,.18);for(let k of [-1,1]){b(a,li,.731*k,0,.1,.06,4.85,.05);b(a,li,0,2.39*k,.1,1.47,.06,.05)}
 let str=['茶餐廳','大酒店','鐘錶行','海鮮樓','便利店','金銀行','百貨店','戲院'][((j+11)*3+s+1)%8];
 let type=tex(80,256,(c)=>{px(c,0,0,'#132132',80,256);c.font='bold 64px "Noto Sans CJK HK"';c.textAlign='center';c.textBaseline='middle';c.fillStyle=li.slice(1);[...str].forEach((char,i)=>c.fillText(char,40,128+(i-(str.length-1)/2)*78))});pl(a,basic({map:type}),0,0,.16,1.35,4.64);
 if(j%2){b(lane,jet,6.29*s,3.88,z,.12,7.76,.15);beam(lane,jet,[6.3*s,7.76,z],[3.2*s,8.1,z],.11);b(lane,glow,3.43*s,8.1,z,.89,.14,.35)}
 }
 }
 let van=group(w),wheels=[];
 b(van,jet,0,.04,0,2.35,.036,5.9);b(van,dark,0,.59,0,2.24,.54,5.43);
 b(van,0x749c9d,0,1.7,-.95,2.48,2.36,3.75);b(van,alu,0,2.94,-.95,2.56,.11,3.83);
 b(van,0xcdd2b3,0,1.5,1.73,2.44,1.86,1.92);
 b(van,dark,0,2.04,2.52,2.26,.77,.4).rotation.x=-.19;
 b(van,0x0e3d50,0,2.04,2.62,2.14,.67,.28).rotation.x=-.19;
 for(let i=-1;i<=1;i++)b(van,steel,i*1.07,2.02,2.78,.075,.88,.08).rotation.x=-.19;
 b(van,0xbcc6bd,0,2.52,1.75,2.56,.2,1.95);
 b(van,0xe7e2ce,0,1.22,2.63,2.42,.63,.68);
 b(van,dark,0,.74,2.89,2.52,.3,.39);b(van,jet,0,1.15,2.984,1.33,.48,.1);
 for(let j=0;j<4;j++)b(van,alu,0,1+j*.106,3.051,1.31,.034,.05);
 for(let s of [-1,1]){
 b(van,dark,s*1.23,2.02,1.87,.035,.7,1.14);b(van,0x195668,s*1.254,2.02,1.87,.03,.57,.98);
 b(van,dark,s*1.37,1.85,2.53,.24,.087,.11);b(van,steel,s*1.49,2,2.55,.2,.39,.14);
 b(van,glow,s*.945,1.22,3.007,.44,.32,.09);b(van,hot,s*.946,.966,3.007,.43,.087,.09);
 b(van,0xfcb037,s*1.257,1.42,-.074,.045,.24,5.39);b(van,0x203c4a,s*1.259,1.63,-.074,.06,.2,5.39);
 b(van,dark,s*1.29,2.18,-1.05,.045,.78,2.87);
 sign(van,'SECURITY','#ffda75','#132337',1.323*s,2.18,-1.05,2.81,.679,PI*.5*s);
 for(let z of [-1.73,1.79]){
 let wh=group(van,s*1.153,.529,z);wheels.push(wh);
 cy(wh,jet,0,0,0,.532,.37,14,'x');cy(wh,steel,s*.2,0,0,.34,.086,14,'x');cy(wh,alu,s*.25,0,0,.193,.065,10,'x');
 for(let j=0;j<6;j++)cy(wh,jet,s*.27,.245*Math.cos(TAU*j/6),.245*Math.sin(TAU*j/6),.047,.05,6,'x')
 }
 }
 sign(van,'HK 1990','#132337','#ffc857',0,.706,3.102,.74,.229);
 b(van,jet,0,2.68,1.73,1.47,.13,.48);let beacon=b(van,hot,0,2.812,1.73,1.31,.15,.44);
 const glows=[];
 for(let s of [-1,1]){
 let lt=pl(w,basic({map:tex(96,96,(a,W,H)=>{let gg=a.createRadialGradient(48,48,0,48,48,47);gg.addColorStop(0,'#ffdf66cc');gg.addColorStop(1,'#ffcd5500');px(a,0,0,gg,96,96)}),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}),s*.94,1.2,3.15,1.65,1.65);glows.push(lt);
 let rf=pl(w,lt.material,s*.94,.03,5,1.04,5.8);rf.rotation.x=-PI/2}
 return(t,v,open)=>{
 const move=t*(open?10:13.8);rd.offset.y=move/29;lane.position.z=move%21.6;
 van.position.y=.025*Math.sin(t*20);van.rotation.z=Math.sin(t*3)*.014;wheels.forEach(w=>w.rotation.x=move/.533);beacon.material=mat(Math.sin(t*13)>.1?glow:hot);
 let a=open?[3.4-5.8*v,2.9-1.96*v,12.61-1.5*v]:[-3.05+7.7*smooth(0,.93,v),1.16+v*3.48,10.94+1.37*v];
 glows.forEach(l=>l.lookAt(...a));paint(w,a,[0,open?1.65:1.58,.29],open?50-v*5:45+v*4,open?-4+7*v:3-7*v)
 }
}
function cash(){
 let w=world(backdrop([[0,'#060e1a'],[.48,'#164c50'],[1,'#072029']]));
 b(w,0x12484a,0,-.18,0,36,.34,36);
 for(let i=-10;i<=10;i++){b(w,0x245354,0,0,i*1.3,36,.01,.015);b(w,0x245354,i*1.3,0,0,.015,.01,36)}
 const caseG=group(w,0,.12,.15), bundles=group(caseG),lid=group(caseG,0,.99,-1.58);
 b(caseG,0x062128,.14,-.078,.11,5.73,.09,3.72);b(caseG,jet,0,.43,0,5.3,.8,3.26);b(caseG,steel,0,.61,0,5.35,.74,3.3);b(caseG,alu,0,.94,0,5.39,.1,3.36);
 b(caseG,jet,0,1,0,5.22,.07,3.17);b(lid,steel,0,.28,1.62,5.39,.54,3.28);b(lid,alu,0,.04,1.62,5.43,.08,3.31);b(lid,jet,0,0,1.62,5.18,.049,3.08);
 for(let i=0;i<10;i++)b(lid,dark,i*.49-2.205,-.04,1.62,.4,.074,2.88);
 for(let s of [-1,1]){
 b(caseG,alu,2.55*s,.48,1.645,.25,.9,.12);b(caseG,brass,s*1.62,.8,1.72,.47,.54,.11);
 b(caseG,gold,s*1.62,.9,1.83,.355,.29,.14);
 b(caseG,alu,.72*s,.48,1.89,.19,.21,.65);b(lid,alu,2.55*s,.28,3.26,.24,.55,.15);
 }
 b(caseG,jet,0,.48,2.19,1.62,.27,.26);
 let bill=basic({map:tex(160,80,(a,W,H)=>{
 px(a,0,0,'#d8dfad',W,H);px(a,5,5,'#5e9777',150,70);px(a,7,7,'#d8dfad',146,66);px(a,9,10,'#7e9f7a',142,60);
 for(let i=0;i<24;i++)px(a,12,13+i*2.2,'#a8c298',136,1);
 a.fillStyle='#226459';a.beginPath();a.arc(96,40,25,0,TAU);a.fill();a.fillStyle='#fef9be';a.font='900 36px Be';a.fillText('$',84,53);a.font='900 17px Be';a.fillText('HK',15,28);a.fillText('HK',121,65)
 })});
 let sides=basic({map:tex(80,24,(a,W,H)=>{px(a,0,0,'#a3b18b',W,H);for(let i=0;i<12;i++)px(a,0,i*2,'#556f64',W,1)})});
 for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){
 let a=group(bundles,i*1.64,1,j*.94);a.rotation.y=(rnd()-.5)*.07;
 let h=.28+rnd()*.26;b(a,sides,0,h*.5,0,1.56,h,.865);
 pl(a,bill,0,h+.006,0,1.56,.868).rotation.x=-PI/2;b(a,i===j?coral:gold,-.17,h/2,0,.208,h+.048,.895);
 }
 const papers3=Array.from({length:33},(_,i)=>{let m=pl(w,bill,0,0,0,1.47,.74);m.material.side=THREE.DoubleSide;return m});
 return(t,v,alt)=>{
 let k=alt?1:smooth(.04,1.2,t);
 lid.rotation.x=-k*1.81;bundles.scale.y=.695+.305*smooth(.03,.56,k);
 for(let j=0;j<papers3.length;j++){
 let a=papers3[j],m=(t*.243+hash(j+1))%1;
 a.visible=alt||t>2.8;a.position.set((hash(j*6)-.5)*10+Math.cos(t*2+j)*.7,9-m*9,hash(j*3)*6-3.3);a.rotation.set(t*3+j*4,t*1.2-j,t*.9+j*.6)
 }
 const theta=alt?-.46+v*.93:.61-v*1.1;
 paint(w,[Math.sin(theta)*12.1,alt?8-v*3.8:4.5+v*3,Math.cos(theta)*12.1],[0,1.58,.05],alt?49-8*v:51-6*v,alt?4:-4+v*7);
 }
}
function highrise(){
 let w=world(backdrop([[0,'#101d33'],[.39,'#2f626f'],[.65,'#ea603d'],[1,'#f8b961']]));
 w.fog=new THREE.FogExp2(0x385370,.012);
 for(let j=-10;j<=10;j++){let h=10+rnd()*35;b(w,facades[j+10&7],j*5,h/2,-21+rnd()*6,4.7,h,3)}
 for(let s of [-1,1])for(let j=0;j<4;j++){let h=7+rnd()*22;b(w,facades[j],s*(10+rnd()*3),h/2,-10+j*7,6,h,5)}
 for(let k=0;k<4;k++){
 let y=4.5+k*9;
 b(w,facades[5],0,y,0,8.5,9,7);
 for(let i=-4;i<=4;i++)b(w,i%4?dark:brass,i,y,3.56,.14,9,.21);
 for(let s of [-1,1])b(w,gold,4.24*s,y,0,.1,9,7.15);
 b(w,steel,0,y+4.5,0,8.95,.59,7.6);
 }
 b(w,jet,0,37,0,7,2.12,6.26);b(w,glow,0,37,0,7.08,1.3,6.36);
 for(let j=-3;j<=3;j++)b(w,jet,j,37,3.2,.093,1.68,.05);
 b(w,brass,0,38.3,0,7.58,.47,6.88);
 for(let j=0;j<4;j++)b(w,steel,0,38.83+j*.52,0,5-j*.87,.54,4-j*.74);
 cy(w,alu,0,43,0,.09,7,8);cy(w,hot,0,46.5,0,.14,.3,8);
 return(t,v)=>{const k=smooth(0,.74,v);let pos=[11-14*v,3+29*k,26-3*v];paint(w,pos,[0,19+18*k,0],52-8*v,6-v*8)}
}
function metal(){
 let w=world(backdrop([[0,'#0a171e'],[.28,'#194f54'],[.6,'#0a333f'],[1,'#061019']]),0xffc35b,0xff714a),a=group(w);
 cy(a,brass,0,0,0,2.02,.32,32,'z');
 for(let i=0;i<48;i++){let phi=TAU*i/48;b(a,gold,2.026*Math.sin(phi),2.026*Math.cos(phi),0,.063,.056,.313).rotation.z=-phi}
 for(let s of [-1,1]){
 cy(a,gold,0,0,s*.158,1.98,.06,32,'z');
 let m=group(a,0,0,.196*s);if(s<0)m.rotation.y=PI;
 radial(m,brass,0,0,.011,1.75,1.81);radial(m,0xffdf74,0,0,.012,1.63,1.68);
 for(let j=0;j<28;j++)cy(m,brass,1.478*Math.sin(TAU*j/28),1.478*Math.cos(TAU*j/28),0,.054,.093,6,'z');
 let goldText=lam({transparent:true,map:tex(256,256,(ctx,W,H)=>{ctx.font='900 208px Be';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#6e3913';ctx.fillText('$',128,141);ctx.fillStyle='#ffec89';ctx.fillText('$',123,135)})});pl(m,goldText,0,0,.033,2.92,2.92)
 }
 let motes=[];for(let j=0;j<100;j++){let q=b(w,j%2?gold:0x67b9ae,11*rnd()-5.5,0,-rnd()*4,.043,.1,.02);motes.push(q)}
 return(t,v)=>{a.rotation.set(-.25+v*.4,.24+t*3.9,-.22+v*.48);a.position.y=.4*Math.sin(t*2.1);motes.forEach((q,j)=>{q.position.y=(j*12.34-t*1.79+40)%15-7.5;q.rotation.z=t+j});paint(w,[0,1.42,12-v*1.7],[0,.1,0],44,0)}
}
function chamber(){
 let w=world(backdrop([[0,'#170f18'],[.26,'#c33022'],[.55,'#fd5e2f'],[.84,'#7b1d22'],[1,'#221626']]),0xe1f1ed,0x89cdd8);
 let root=group(w),a=group(root);
 cy(a,0x182333,0,0,-1.2,2.48,2.35,24,'z');
 cy(a,0x678593,0,0,-.13,2.55,.25,24,'z');
 cy(a,0x445564,0,0,.02,2.48,.1,24,'z');
 radial(a,alu,0,0,.082,2.36,2.428);
 for(let j=0;j<6;j++){
 let phi=TAU*j/6,x=Math.sin(phi)*1.51,y=Math.cos(phi)*1.51;
 cy(a,0x193043,x,y,.09,.751,.09,18,'z');cy(a,'!#040a10',x,y,.154,.674,.05,18,'z');
 radial(a,0x91a3a2,x,y,.189,.671,.711);radial(a,0x13212a,x,y,.196,.47,.527);
 const X=Math.sin(phi+PI/6),Y=Math.cos(phi+PI/6);
 b(a,0x0d1b28,X*2.449,Y*2.449,-1.28,.71,.19,1.81).rotation.z=-phi-PI/6;
 b(a,0x9db5bf,X*2.54,Y*2.54,-1.17,.068,.046,1.74).rotation.z=-phi-PI/6;
 }
 cy(a,alu,0,0,.148,.66,.19,6,'z');cy(a,dark,0,0,.27,.395,.17,12,'z');
 cy(a,0x809499,0,0,.356,.229,.06,10,'z');b(a,jet,0,0,.4,.39,.09,.025).rotation.z=-.82;
 return(t,v,n)=>{
 const zoom=n?smooth(0,.63,v):0;
 let turns=0;for(let j=0;j<5;j++)turns+=smooth(.5+j*.93,.91+j*.93,t);
 a.rotation.z=n?TAU*5/6:turns*TAU/6;
 root.rotation.y=n?-.08*(1-zoom):-1.26+1.18*smooth(0,.69,v);
 root.rotation.x=n?.036: .28-.244*v;
 if(n){let ft=new V3(0,1.51,.16).applyEuler(a.rotation).applyEuler(root.rotation);root.position.set(-ft.x*zoom,-ft.y*zoom,0)}
 else root.position.set(-Math.sin(root.rotation.y)*(-.95),0,0);
 paint(w,[0,0,n?13.84-12.52*zoom:17.3-v*3.46],[0,0,0],43,n?0:-4*(1-v))
 }
}
const boats=coast(),road=street(),money=cash(),tower=highrise(),coin=metal(),drum=chamber();
return {boats,road,money,tower,coin,drum};
