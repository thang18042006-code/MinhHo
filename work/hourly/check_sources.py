"""Live RSS and HTML parser contract test. No media, no identities, no publication."""
import hourly as h
from studio import editor
from concurrent.futures import ThreadPoolExecutor
def check(host):
    current=h.now()
    for feed in editor.FEEDS[host][:2]:
        rows=editor.feed('https://'+host+'/rss/'+feed,current)
        for row in rows[:2]:
            result=editor.article(row,current)
            if result and result['host']==host and editor.recent(result['date'],current):
                return host
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:hosts=set(pool.map(check,editor.FEEDS))-{None}
    print('Nguồn có RSS, thời gian và thân bài đọc được',len(hosts),sorted(hosts))
    if len(hosts)<2:raise SystemExit('Chưa xác nhận được hai bộ phân tích nội dung báo.')
