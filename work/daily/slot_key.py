"""Map scheduled local runs to their same-day publication slots."""
from datetime import datetime
from zoneinfo import ZoneInfo
import re,sys

VN = ZoneInfo('Asia/Ho_Chi_Minh')
SLOTS = {5:'0730', 8:'1130', 12:'1400', 15:'1700', 18:'2000', 20:'2200'}

def valid_slot(key):
    if not isinstance(key,str) or not re.fullmatch(r'[0-9]{8}-[0-9]{4}',key):
        return False
    if key[9:] not in SLOTS.values():return False
    try:
        datetime.strptime(key,'%Y%m%d-%H%M')
    except ValueError:
        return False
    return True

def for_run(when):
    loc=when.astimezone(VN)
    start=min(SLOTS,key=lambda x: abs(x*60-(loc.hour*60+loc.minute)))
    return loc.strftime('%Y%m%d-')+SLOTS[start]

if __name__=='__main__':
    if len(sys.argv)==1:print(for_run(datetime.now(VN)))
    elif len(sys.argv)!=2 or not valid_slot(sys.argv[1]):
        raise SystemExit('Dùng YYYYMMDD-HHMM theo đúng giờ đăng đã chốt.')
