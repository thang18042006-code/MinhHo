/* Run inside functions.exec with its injected tools. Read the file before using it.
 * 'check' and 'recent' are read-only on Upload-Post. Only 'schedule' can upload.
 * Never print raw tool responses, article text or base64 video data. */
(async function facebook(tools, mode='check', key='') {
  const user='phimtrong60s',page='1435839252956318',tz='Asia/Ho_Chi_Minh'
  const pub='/workspace/work/daily/direct/publish.py'
  const root='/workspace/output/'
  const fail=msg=>{throw new Error(msg)}
  const must=(condition,msg)=>{if(!condition)fail(msg)}
  const safe=value=>/^[A-Za-z0-9_-]{1,120}$/.test(String(value))?String(value):fail('invalid_value')
  const slot=v=>/^\d{8}-(0730|1130|1400|1700|2000|2200)$/.test(v)
  const iso=t=>Date.parse(/[zZ]$|[+-]\d\d:\d\d$/.test(t)?t:t+'Z')
  async function cmd(command,...args) {
    const x=await tools.exec_command({cmd:'python3 '+pub+' '+[command,...args].map(safe).join(' '),max_output_tokens:8500})
    must(x.exit_code===0,'local_guard')
    return JSON.parse(x.output)
  }
  async function call(op,args={}) {
    const result=await tools['mcp__codex_apps__upload_post_'+op](args)
    const r=result?.structuredContent?.structuredContent??result?.structuredContent
    must(r&&!result.isError&&!r.isError,'connector_error')
    return r.result??r
  }
  async function verifyAccount() {
    const users=await call('list_users')
    const profile=users.profiles?.find(x=>x.username===user)
    const fb=profile?.social_accounts?.facebook
    must(fb&&fb.reauth_required===false,'profile_not_ready')
    const pages=await call('get_facebook_pages',{user})
    must(pages.pages?.some(p=>p.id===page&&p.name==='Phim 60S'),'wrong_page')
    const account=await call('get_account_info')
    const usage=account.api_usage
    must(account.success&&Number.isInteger(usage?.remaining)&&account.auto_upgrade_enabled===false,'quota_unclear')
    return {user,page,remaining:usage.remaining,reset:usage.resets_at}
  }
  async function review(list) {
    if(!list.length)return []
    const h=await call('get_history',{limit:100})
    const updates=[]
    for(const v of list) {
      if(!slot(v.slot)||v.page!==page||v.profile!==user)continue
      const posted=h.history?.find(item=>item.platform==='facebook'&&item.profile_username===user&&
        String(item.facebook_page_id)===page&&item.success===true&&
        ((v.request_id&&item.request_id===v.request_id)||(v.job_id&&item.job_id===v.job_id)))
      if(posted&&/^\d+$/.test(posted.platform_post_id)){
        updates.push(await cmd('fb-result',v.slot,'published',v.job_id||'-',v.request_id||'-',posted.platform_post_id))
      } else {
        updates.push({slot:v.slot,status:v.status,job_id:v.job_id,request_id:v.request_id})
      }
    }
    return updates
  }
  if(mode==='check')return verifyAccount()
  if(mode==='recent')return review(await cmd('fb-recent'))
  must(mode==='schedule'&&slot(key),'bad_command')
  const meta=await cmd('fb-info',key)
  const file='phim-'+key+'.mp4'
  must(meta.key===key&&meta.page===page&&meta.user===user&&meta.file===file&&meta.path===root+file,'identity_mismatch')
  const due=iso(meta.time)
  const save=(status,job='-',req='-',when='-',reason='-')=>cmd('fb-result',key,status,job,req,'-',when,reason)
  const skip=reason=>save('not_sent','-','-','-',reason)
  let account,base64=''
  try {
    account=await verifyAccount()
    if(account.remaining<1)return skip('no_free_quota')
    if(!(meta.size>0&&meta.size<=7350000))return skip('media_size')
    const schedule=await call('list_scheduled')
    const hist=await call('get_history',{limit:100})
    const queue=await call('preview_queue',{profile_username:user})
    must(Array.isArray(schedule.scheduled_posts)&&schedule.scheduled_posts.length===schedule.total&&
         Array.isArray(hist.history)&&Array.isArray(hist.in_progress)&&queue.success&&queue.timezone===tz,'unclear_queue')
    const held=schedule.scheduled_posts.filter(x=>x.platforms?.includes('facebook')&&!x.published_platforms?.includes('facebook'))
    const match=x=>[x.title,x.post_title,x.caption,x.post_caption].some(t=>t&&[meta.title,meta.description].includes(t))
    if(held.some(x=>x.profile_username===user&&(Math.abs(iso(x.scheduled_date)-due)<60000||match(x)||x.source_filename===file)))return skip('slot_or_title_reserved')
    if(hist.history.some(x=>x.platform==='facebook'&&String(x.facebook_page_id)===page&&x.success&&match(x)))return skip('already_posted')
    if(hist.in_progress.some(x=>x.platform==='facebook'||x.platforms?.includes('facebook')||match(x)))return skip('in_progress')
    const fixed=queue.slots?.find(x=>iso(x.datetime_local)===due)
    if(!fixed||!fixed.available||fixed.post_count!==0)return skip('queue_not_free')
    if(account.remaining<=held.length)return skip('quota_reserved')
    for(let offset=0;offset<meta.size;offset+=750000) {
      const r=await tools.exec_command({cmd:'dd if='+root+file+' bs=750000 count=1 skip='+(offset/750000)+' status=none | base64 -w0',max_output_tokens:1300000})
      must(r.exit_code===0&&r.output.length===4*Math.ceil(Math.min(750000,meta.size-offset)/3),'read_error')
      base64+=r.output
    }
    must(base64.length===4*Math.ceil(meta.size/3),'read_error')
    const quota=await call('get_account_info')
    if(quota.auto_upgrade_enabled!==false||!(quota.api_usage?.remaining>held.length))return skip('quota_unclear')
  } catch(e) {
    const reasons=['profile_not_ready','wrong_page','quota_unclear','connector_error','unclear_queue','read_error']
    return skip(reasons.includes(e.message)?e.message:'precheck_failed')
  }
  const final=await cmd('fb-reserve',key)
  must(final.reserved&&final.sha256===meta.sha256&&final.time===meta.time&&final.description===meta.description,'changed')
  let job='-',req='-'
  try {
    const r=await call('upload_video',{user,platforms:['facebook'],scheduledDate:meta.time,timezone:tz,
        title:meta.title,description:meta.description,videoFilename:file,videoBase64:base64,
        platformOptions:{facebookPageId:page,facebookMediaType:'REELS',facebookTitle:meta.title,
          facebookDescription:meta.description,facebookIsAiGenerated:true}})
    base64=''
    job=safe(r.job_id||'-')
    req=safe(r.request_id||'-')
    await save('submitted',job,req)
    let status
    if(req!=='-')status=await call('get_status',{requestId:req})
    if(job==='-'&&status?.job_id)job=safe(status.job_id)
    if(job!=='-')status=await call('get_job_status',{jobId:job})
    if(req==='-'&&status?.request_id)req=safe(status.request_id)
    if(status?.job_id&&status.job_id!==job)fail('job_mismatch')
    const result=status?.results?.find(x=>x.platform==='facebook')
    if(result?.facebook_page_id&&String(result.facebook_page_id)!==page)fail('page_mismatch')
    const jobs=await call('list_scheduled')
    const j=jobs.scheduled_posts?.find(x=>x.job_id===job&&x.profile_username===user&&
      x.platforms?.length===1&&x.platforms[0]==='facebook'&&iso(x.scheduled_date)===due)
    if(j&&(!j.fields?.facebook_page_id||String(j.fields.facebook_page_id)===page))
      return save('scheduled',job,req,due/1000)
    if(result?.status==='failed'&&!result.retryable)return save('failed',job,req,'-','upload_failed')
    return save('unconfirmed',job,req,'-','verify_status')
  } catch(e) {
    return save('unconfirmed',job,req,'-','check_before_retry')
  }
})
