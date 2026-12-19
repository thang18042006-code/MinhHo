import {run,slotAfter} from './pack/hang-doi.mjs';
import assert from 'node:assert/strict';
import fs from 'node:fs';
const setup=JSON.parse(fs.readFileSync('pack/lich.json'));
const user='phimtrong60s',target={brand:'Phim Trong 60s',facebook_page_name:'Phim 60S',youtube:'UCfakeLOCALTEST',instagram:user,facebook_page_id:'000TEST'};
const acct={instagram:user,facebook:{display_name:target.facebook_page_name},tiktok:{handle:'@'+user},youtube:{username:target.youtube}};
const base=fs.mkdtempSync('./simulate-');
for(let f of ['lich.json','sung-rong-60s.mp4','bai-001.json'])fs.linkSync('./pack/'+f,base+'/'+f);
fs.writeFileSync(base+'/kenh.json',JSON.stringify(target));
const demo=JSON.parse(fs.readFileSync(base+'/bai-001.json'));delete demo.already_submitted;fs.unlinkSync(base+'/bai-001.json');fs.writeFileSync(base+'/bai-001.json',JSON.stringify(demo));
let jobs=0,queue=null,write=0,simTimeout=false,tt=true;
async function mock(url,opts={}){
 if(url.startsWith('/uploadposts/users/'))return {profile:{username:user,social_accounts:acct}};
 if(url.startsWith('/uploadposts/facebook/'))return {pages:[{name:target.facebook_page_name,id:target.facebook_page_id}]};
 if(url.startsWith('/uploadposts/tiktok/'))return {privacy_level_options:tt?['PUBLIC_TO_EVERYONE']:['SELF_ONLY'],max_video_post_duration_sec:60};
 if(url.startsWith('/uploadposts/queue/settings?'))return {configured:!!queue,queue_settings:queue};
 if(url==='/uploadposts/queue/settings'){write++;queue=JSON.parse(opts.body);assert.deepEqual(queue,setup);return {success:true,queue_settings:queue}}
 if(url==='/upload'){
  assert.equal([...opts.body.keys()].some(k=>/instagram|tiktok/.test(k)),false);
  const form=opts.body;
  assert.equal(form.get('add_to_queue'),'true');assert.equal(form.get('max_posts_per_slot'),'1');
  assert.deepEqual(form.getAll('platform[]').sort(),['facebook', 'youtube']);
  assert.equal(form.get('video').size,48356052);assert.equal(form.get('facebook_page_id'),target.facebook_page_id);
  assert.equal(form.get('privacyStatus'),'public');assert.equal(form.get('privacy_level'),null);
  assert.equal(form.get('is_ai_generated'),'true');assert.equal(form.get('facebook_is_ai_generated'),'true');
  jobs++; if(simTimeout)throw Error('timeout');
  return {success:true,job_id:'local-only',scheduled_date:'2026-12-19T04:30:00Z'}
 }
 throw Error(url)
}
const submit=()=>run('queue','bai-001.json',mock,base);
const s=(t)=>slotAfter(new Date(t+'+07:00'),setup).toISOString();
assert.equal(s('2026-12-19T10:30:00'),'2026-12-19T04:30:00.000Z');
assert.equal(s('2026-12-19T11:30:01'),'2026-12-19T13:00:00.000Z');
assert.equal(s('2026-12-19T20:01:00'),'2026-12-20T04:30:00.000Z');
await assert.rejects(run('queue','bai-missing.json',mock,base),/ENOENT/);assert.equal(jobs,0);
acct.youtube='other';await assert.rejects(submit(),/youtube/);acct.youtube={username:target.youtube};
queue={...setup,timezone:'Etc/UTC'};await assert.rejects(submit(),/lịch khác/);queue=null;assert.equal(write,0);assert.equal(jobs,0);
await run('connect','bai-001.json',mock,base);assert.equal(jobs,0);assert.equal(write,0);
let job=await submit();assert.equal(job.state,'scheduled');assert.equal(jobs,1);assert.equal(write,1);
await assert.rejects(submit(),/chờ đối chiếu/);assert.equal(jobs,1);
fs.renameSync(base+'/len-lich-'+job.sha256+'.json',base+'/dummy.json');
simTimeout=true;await assert.rejects(submit(),/timeout/);await assert.rejects(submit(),/chờ đối chiếu/);assert.equal(jobs,2);
console.log('OFFLINE PASS. No HTTP calls. Checked 2 daily slots, midnight, missing file, wrong account, conflicting schedule, authorized targets, duplicate prevention, network ambiguity.');