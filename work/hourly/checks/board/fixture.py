import json
a='<g transform="translate(360 404)"><rect x="-191" y="-107" width="382" height="246" rx="30" fill="#da8256"/><rect x="-168" y="-84" width="266" height="185" rx="19" fill="#F5EBD7"/><circle cx="143" cy="-44" r="23"/><path d="M124 18h38m-38 21h38m-38 21h38M-27 -109l-72 -56m73 54l69 -61"/><path d="M-85 -41v105l68 -51zM-10 -41v105l68 -51z" fill="#498bbc"/></g>'
b='<g transform="translate(334 727)"><g transform="rotate(-12)"><rect x="-139" y="-83" width="278" height="166" rx="7" fill="#fff9ef"/><path d="M-93 -80V82m184 -162V82" stroke-dasharray="8 11"/><path d="M0 -53l15 36 40 4-30 27 9 38-34 -20-34 20 9 -38-30 -27 40 -4z" fill="#e29450"/></g><path d="M152 -95l55 -39m-40 63 53 -7m-87 -39 24 -36" stroke="#cd483b"/></g>'
m='<g transform="translate(357 392)"><rect x="-68" y="-132" width="136" height="187" rx="56" fill="#82aac2"/><path d="M-99 -40q0 134 99 134t99 -134M0 95v52m-61 0H61M-33 -87h66m-78 29h90m-90 28h90m-90 29h90"/><path d="M142 -33l52 -43m-42 72 56 -9M-142 -33l-52 -43m42 72 -56 -9" stroke="#d0573e"/></g>'
c='<g transform="translate(356 735)"><ellipse cx="0" cy="68" rx="130" ry="43" fill="#eda763"/><path d="M-130 68V5h260v63" fill="#dc8841"/><ellipse rx="130" ry="43" fill="#efa758"/><path d="M-84 -30v-52h168v52" fill="#dc8841"/><ellipse cy="-82" rx="84" ry="32" fill="#efa758"/></g>'
rows=[]
for i,(title,x,y) in enumerate([('Bạn có bấm tua?',a,b),('Sáu tập đầu',m,a),('Giấc mơ',a,c),('Chuyện mưu sinh',m,c),('Câu chuyện của bạn',a,b)]):
 rows.append(dict(heading=title,parts=[dict(cue=1+i*4,label='Tivi' if x==a else 'Micro',art=x),dict(cue=3+i*4,label='Tấm vé' if y==b else 'Đồng xu',art=y if y!=a else b)]))
open('boards.json','w').write(json.dumps(rows,ensure_ascii=False))
