const showObject=workshop(), story=await (await fetch('story.json')).json();
const isPaper=()=>false;
function make(i,t,v){
 const shot=story.scenes[i];
 showObject(shot.icon,i,t,v);
 const f=g.createLinearGradient(0,0,0,H);
 f.addColorStop(0,'#000b1af4');f.addColorStop(.36,'#000b1900');f.addColorStop(.55,'#00091500');f.addColorStop(.94,'#03091ae9');
 g.fillStyle=f;g.fillRect(0,0,W,H);
 const a=i===0?1:pop(t,.13);
 frame(520,285,-3+v,1,()=>{
   words(story.person.toLocaleUpperCase('vi'),0,0,73,'Be',900,ivory,844);
   stamp(shot.heading,0,132,77,0,yellow,ink,a,853);
 });
 const tag=i===0?'PHIM 60S':i===10?'BẠN CHỌN SAO?':i<3?'SỰ KIỆN':i<7?'GÓC NHÌN':i<9?'CHI TIẾT':'BẠN NGHĨ SAO?';
 stamp(tag,514,1313,37,2,ink,ivory,1,740);
 rect(109,1633,808,7,'#ffffff45');rect(109,1633,808*(TIMING[i].s+t)/60,7,yellow);
}
