"""Local Ollama meter. Never assumes the account's Codex usage."""
from contextlib import contextmanager
from datetime import timedelta
import os, fcntl
import hourly as h
from hourly import api,require
BASE=h.BASE.parent/'reserve'/'meter'
REQUEST=16384
DAY=48*4*REQUEST
def path(now):return BASE/((now-timedelta(hours=5)).date().isoformat()+'.json')
def balance(now):
    p=path(now)
    val=h.get(p) if p.exists() else dict(spent=0,requests=0,completed=0)
    limit=int(os.getenv('PHIM60S_LOCAL_TOKENS',str(DAY)))
    start=now.replace(hour=5,minute=0,second=0,microsecond=0)
    if start>now:start-=timedelta(days=1)
    remaining=48-int((now-start).total_seconds()//1800)
    free=max(0,limit-val['spent'])
    # Hold a proportional share for the remaining windows, carry unused shares forward.
    return dict(val,limit=limit,left=free,periods=remaining,allowance=min(free,max(0,free-(remaining-1)*(limit//48))))
@contextmanager
def charge():
    if not os.getenv('PHIM60S_METER'):
        yield lambda _:None
        return
    BASE.mkdir(parents=True,exist_ok=True)
    with (BASE/'meter.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        now=h.now()
        p=path(now)
        vals=balance(now)
        # Keep the entire allowance charged on process termination or unknown counts.
        require(vals['allowance']>=REQUEST,'Hết phần token cục bộ cho lượt này. Giữ ngân sách các lượt sau.')
        vals['spent']+=REQUEST
        vals['requests']+=1
        def save():api.atomic(p,{k:vals[k] for k in ('spent','requests','completed')})
        save()
        def settle(response):
            n=response.get('prompt_eval_count')
            m=response.get('eval_count')
            if type(n)==type(m)==int and 0<n and 0<m and n+m<=REQUEST:
                vals['spent']-=REQUEST-n-m
                vals['completed']+=1
                save()
        yield settle
