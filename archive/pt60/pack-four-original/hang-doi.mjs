import {readFileSync,writeFileSync,existsSync,renameSync,realpathSync,statSync} from 'node:fs';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {basename,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
import {openAsBlob} from 'node:fs';
const home=dirname(fileURLToPath(import.meta.url));
const assert=(v,s)=>{if(!v)throw Error(s)};
const platforms=['tiktok','youtube','facebook','instagram'];
const clean=v=>String(v??'').trim().toLowerCase().replace(/^@/,'');
const keyNames=['tiktok','instagram','facebook_description','youtube_description','youtube_title','facebook_title'];
export function okSlots(q,l){
 return q?.timezone===l.timezone && (q.slots_mode??'fixed')==='fixed' &&
 JSON.stringify([...(q.days_of_week||[])].sort())===JSON.stringify(l.days_of_week) &&
 JSON.stringify((q.slots||[]).map(s=>s.hour*60+s.minute).sort((a,b)=>a-b))===JSON.stringify(l.slots.map(s=>s.hour*60+s.minute))
}
export function checkTarget(t,p,fb,tik,sec) {
 for(const k of ['tiktok','instagram','youtube','facebook_page_id'])assert(clean(t[k]),'Còn thiếu định danh trong kenh.json cho '+k);
 for(const k of platforms){
   const a=p?.social_accounts?.[k];
   assert(a&&!a.reauth_required,'Cần kết nối lại '+k);
   if(k==='facebook')continue;
   let values=typeof a==='string'?[a]:[a.handle,a.username,a.id];
   assert(values.some(v=>k==='youtube'&&String(t[k]).startsWith('UC')?v===t[k]:clean(v)===clean(t[k])),'Sai tài khoản '+k);
 }
 assert(fb?.pages?.some(a=>String(a.id)===String(t.facebook_page_id)&&a.name===t.brand),'ID hoặc tên Trang Facebook không khớp');
 assert(tik?.privacy_level_options?.includes('PUBLIC_TO_EVERYONE')&&Number(tik.max_video_post_duration_sec)>=sec,'Quyền đăng công khai hoặc thời lượng trên TikTok không phù hợp');
}
export function slotAfter(date,l) {
 const z=7*3600*1000;const d=new Date(date.getTime()+z);
 for(let day=0;day<8;day++)for(const {hour,minute} of l.slots) {
    let a=new Date(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate()+day,hour,minute));
    if(l.days_of_week.includes((a.getUTCDay()+6)%7)&&a.getTime()-z>date.getTime())return new Date(a.getTime()-z)
 }
}
export async function run(mode='check',entry='bai-001.json',api=null,base=home) {
 const load=n=>JSON.parse(readFileSync(join(base,n),'utf8'));
 assert(['check','connect','queue'].includes(mode),'Chỉ hỗ trợ check, connect hoặc queue.');
 assert(/^bai-[a-zA-Z0-9_-]+\.json$/.test(entry),'Tên bài không hợp lệ');
 const l=load('lich.json'), t=load('kenh.json'), post=load(entry);
 assert(okSlots(l,{timezone:'Asia/Ho_Chi_Minh',days_of_week:[0,1,2,3,4,5,6],slots:[{hour:11,minute:30},{hour:20,minute:0}]})&&l.profile_username,'Kiểm tra lại lịch đăng');
 assert(post.video===basename(post.video)&&/\.mp4$/i.test(post.video),'Tệp phải là MP4 trong cùng thư mục');
 const media=join(base,post.video);
 assert(dirname(realpathSync(media))===realpathSync(base)&&statSync(media).isFile(),'Kiểm tra đường dẫn video');
 const hash=createHash('sha256').update(readFileSync(media)).digest('hex');
 if(post.sha256)assert(post.sha256===hash,'Tệp đã thay đổi. Hãy kiểm tra bản dựng.');
 assert(keyNames.every(k=>post[k]?.trim())&&post.youtube_title.length<=100,'Thiếu nội dung hoặc tiêu đề quá dài');
 assert(Number.isFinite(post.seconds)&&post.seconds>0&&post.seconds<=60&&Number.isFinite(post.cover_ms)&&post.cover_ms>=0&&post.cover_ms<post.seconds*1000&&typeof post.ai==='boolean','Kiểm tra thời lượng, ảnh bìa và nhãn AI.');
 const receipt=join(base,'len-lich-'+hash+'.json');
 const id='pt60-'+hash.slice(0,32);
 if(mode==='check')return {mode:'Kiểm tra ngoại tuyến, chưa gửi bài',file:post.video,slots:l.slots,platforms,seen:existsSync(receipt)};
 if(mode==='queue'&&existsSync(receipt))throw Error('Đã gửi hoặc đang chờ đối chiếu. Kiểm tra biên nhận thay vì gửi lại.');
 const u=encodeURIComponent(l.profile_username);
 const data=await api('/uploadposts/users/'+u);
 const p=data.profile;
 assert(p&&p.username===l.profile_username,'Sai hồ sơ Upload-Post');
 const fb=await api('/uploadposts/facebook/pages?profile='+u);
 const tik=await api('/uploadposts/tiktok/settings?profile='+u);
 checkTarget(t,p,fb,tik,post.seconds);
 const prior=await api('/uploadposts/queue/settings?profile_username='+u);
 if(mode==='connect')return {mode:'Đã xác minh tài khoản. Chưa gửi bài.',scheduleMatches:okSlots(prior.queue_settings,l)};
 if(!prior.configured || !okSlots(prior.queue_settings,l)){
   assert(prior.configured===false,'Hồ sơ đã có lịch khác. Dùng hồ sơ riêng của Phim Trong 60s.');
   const saved=await api('/uploadposts/queue/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(l)});
   assert(okSlots(saved.queue_settings,l),'Máy chủ chưa xác nhận đúng lịch, chưa gửi video');
 }
 const form=new FormData();
 for(const n of platforms)form.append('platform[]',n);
 const fields={user:l.profile_username,title:post.youtube_title,add_to_queue:true,max_posts_per_slot:1,
   facebook_page_id:t.facebook_page_id,facebook_title:post.facebook_title,facebook_description:post.facebook_description,facebook_media_type:'REELS',
   media_type:'REELS',instagram_description:post.instagram,share_to_feed:true,thumb_offset:post.cover_ms,
   youtube_title:post.youtube_title,youtube_description:post.youtube_description,privacyStatus:'public',selfDeclaredMadeForKids:false,defaultLanguage:'vi',defaultAudioLanguage:'vi',
   tiktok_title:post.tiktok,post_mode:'DIRECT_POST',privacy_level:'PUBLIC_TO_EVERYONE',disable_inbox_fallback:true,cover_timestamp:post.cover_ms,
   is_ai_generated:post.ai,facebook_is_ai_generated:post.ai,external_id:id,request_id:id};
 for(const [k,v] of Object.entries(fields))form.append(k,String(v));
 form.append('video',await openAsBlob(media,{type:'video/mp4'}),post.video);
 const rec={request_id:id,sha256:hash,platforms,profile:l.profile_username,file:post.video,state:'pending_verification'};
 writeFileSync(receipt,JSON.stringify(rec,null,2),{flag:'wx',mode:0o600});
 const res=await api('/upload',{method:'POST',body:form});
 assert(res.success&&res.job_id&&res.scheduled_date,'Chưa có đủ biên nhận. Đối chiếu trong Upload-Post trước khi thử lại.');
 const zoned=new Date(Date.parse(res.scheduled_date)+7*3600000);
 const valid=l.slots.some(x=>x.hour===zoned.getUTCHours()&&x.minute===zoned.getUTCMinutes());
 const record={...rec,job_id:res.job_id,scheduled_date:res.scheduled_date,state:valid?'scheduled':'check_time'};
 writeFileSync(receipt+'.tmp',JSON.stringify(record,null,2),{mode:0o600});renameSync(receipt+'.tmp',receipt);
 return record
}
async function api(path,opts={}){
 const key=process.env.UPLOAD_POST_API_KEY;
 assert(key,'Cần kết nối Upload-Post bằng biến môi trường cục bộ UPLOAD_POST_API_KEY.');
 const r=await fetch('https://api.upload-post.com/api'+path,{...opts,redirect:'error',signal:AbortSignal.timeout(240000),headers:{...opts.headers,Authorization:'Apikey '+key}});
 assert(r.ok,'Upload-Post trả về HTTP '+r.status+'. Kiểm tra hồ sơ, hạn mức và lịch trước khi thử lại.');
 const d=await r.json();assert(d.success!==false,'Yêu cầu bị từ chối. Đối chiếu trong Upload-Post.');return d;
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
 try{console.log(JSON.stringify(await run(process.argv[2],process.argv[3],api),null,2))}
 catch(e){console.error(e.message);process.exitCode=1}
}
