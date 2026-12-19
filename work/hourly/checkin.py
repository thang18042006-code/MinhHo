"""Record exactly one local start per assigned YouTube window. No uploads or API keys."""
import fcntl,sys
from datetime import timedelta
import hourly as h

def resolve(t):
    t=t.astimezone(h.VN)
    m=t.replace(second=0,microsecond=0)+timedelta(minutes=5)
    planned=(m-timedelta(minutes=(m.minute-28)%30))
    target=planned+timedelta(minutes=32)
    h.require(-300<=(t-planned).total_seconds()<20*60,'Ngoài giờ chuẩn bị, không chuyển sang khung khác.')
    return planned,target.strftime(h.SLOT)

def checkin(t):
    planned,key=resolve(t)
    d=h.BASE/'checkins'
    d.mkdir(exist_ok=True,mode=0o700)
    with (h.p.STATE/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        mark=d/(key+'.json')
        h.require(not mark.exists() and not (h.STATE/(key+'.json')).exists() and not (h.BASE.parent/key).exists(),'Đã có lượt của khung này. Không gửi thêm.')
        h.check_window(key)
        row=dict(slot=key,style=h.style(key),planned=planned.isoformat(),actual=t.isoformat(timespec='seconds'),publish=h.hour(key).isoformat())
        h.api.atomic(mark,row)
        return row
if __name__=='__main__':
    try:h.p.show(checkin(h.now()))
    except Exception as e:h.p.show({'error':h.p.message(e)});sys.exit(1)
