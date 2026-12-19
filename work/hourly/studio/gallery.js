// Local geometry only. Editorial data is fetched as JSON, never as executable code.
function display(kind){
 const w=world(backdrop([[0,'#071820'],[.49,kind==='clock'?'#9b423c':kind==='cup'?'#66338d':'#14757d'],[1,'#101a36']]));
 const o=group(w);
 for(let j=0;j<3;j++){
  cy(w,j===1?brass:slate,0,-1.7+.12*j,0,2.32-.17*j,.14,20);
  radial(w,j===1?glow:gold,0,0,-2.9,2.85+j*.22,2.89+j*.22);
 }
 if(kind==='cup'){
  cy(o,jet,0,-1.31,0,.79,.23);cy(o,brass,0,-1.13,0,.58,.18);
  cone(o,gold,0,-.88,0,.17,.53,.45);cy(o,butter,0,-.53,0,.17,.6);
  cone(o,turmeric,0,.49,0,1.09,.27,1.55,10);
  cy(o,butter,0,1.27,0,1.13,.16,10);cy(o,brass,0,1.36,0,1,.04,10);
  for(const x of [-1,1])mesh(o,new THREE.TorusGeometry(.54,.088,7,14),gold,x*.87,.63,0);
  cy(o,cream,0,.62,.86,.31,.13,8,'z')
 }else if(kind==='clock'){
  cy(o,coral,0,0,0,1.45,.57,24,'z');cy(o,cream,0,0,.3,1.3,.07,24,'z');
  for(let j=0;j<12;j++){const n=group(o);n.rotation.z=j*PI/6;b(n,jet,0,1.14,.35,.06,.21,.04)}
  cy(o,jet,0,0,.4,.102,.14,10,'z');beam(o,jet,[0,0,.38],[-.49,.35,.38],.09);
  const n=group(o);b(n,coral,0,.44,.4,.055,.92,.04);o.userData.hand=n;
 }else if(kind==='record'){
  cy(o,jet,0,0,0,1.51,.14,32,'z');
  for(let i=0;i<6;i++)radial(o,steel,0,0,.078,.71+i*.13,.74+i*.13);
  cy(o,coral,0,0,.09,.62,.1,20,'z');cy(o,cream,0,0,.16,.12,.1,10,'z');
  b(o,butter,0,.33,.15,.51,.106,.02);
 }else if(kind==='ball'){
  mesh(o,new THREE.IcosahedronGeometry(1.35,1),cream);
  const coords=new THREE.IcosahedronGeometry(1,0).attributes.position;
  for(let j=0;j<coords.count;j++){
    let p=new THREE.Vector3().fromBufferAttribute(coords,j).normalize();
    let z=cy(o,jet,0,0,0,.414,.12,5);
    z.position.copy(p.clone().multiplyScalar(1.28));z.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),p);
  }
 }else if(kind==='ticket'){
  polybox(o,butter,0,0,0,3.36,1.83,.13,.13);
  for(const x of [-1,1])for(let i=0;i<7;i++)b(o,jet,x*1.08,-.78+i*.26,.09,.027,.135,.04);
  for(let i=0;i<10;i++)b(o,steel,-.79+i*.17,-.42,.08,i%3?.044:.102,.38,.04);
  radial(o,coral,0,.33,.09,.23,.38);
 }else if(kind==='phone'){
  polybox(o,jet,0,0,0,1.77,3.06,.21,.16);polybox(o,teal,0,0,.12,1.57,2.81,.05,.12);
  for(let i=0;i<3;i++){
   let x=i%2?-.16:.16;polybox(o,i%2?cream:butter,x,.77-i*.72,.21,1.29,.52,.17,.1);
   for(let k=-1;k<=1;k++)cy(o,slate,x+k*.22,.77-i*.72,.31,.066,.04,8,'z')
  }
  b(o,jet,0,1.35,.16,.57,.08,.04)
 }else{
  for(let j=0;j<3;j++){
   const p=group(o,0,0,j*.23);p.rotation.z=.18*(1-j);
   b(p,j===2?cream:j?turmeric:teal,0,0,0,2.35,2.83,.1);
   b(p,jet,0,.99,.06,1.98,.38,.02);
   b(p,coral,-.53,.18,.06,.94,.86,.02);
   for(let i=0;i<8;i++)b(p,steel,i<4?.57:0,.59-i*.24,.06,i<4?.83:1.99,.084,.03);
  }
 }
 return(i,t,v)=>{
   o.rotation.y=(v-.5)*(i%2?1.45:-1.45);o.rotation.x=.13*Math.sin(t*1.6);
   o.rotation.z=kind==='record'?-t*1.63:kind==='ball'?t*.47:.13*Math.cos(t);
   if(o.userData.hand)o.userData.hand.rotation.z=-Math.floor(t*3)*PI/18;
   o.position.y=.14+.088*Math.cos(t*2);o.scale.setScalar(.92+.08*smooth(0,.42,t));
   paint(w,[(v-.5)*1.55,1.22-v*.81,10.13-v*1.16],[0,.14,0],45,2-4*v)
 }
}
const gallery={tv:television(),mic:spotlight()};
return (kind,i,t,v)=>(gallery[kind]??=display(kind))(i,t,v);
