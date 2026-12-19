"""Only trusted local SVG paths, centered on the origin."""
SHAPES={
'tv': '<rect x="-191" y="-107" width="382" height="246" rx="30" fill="#da8256"/><rect x="-168" y="-84" width="266" height="185" rx="19" fill="#fff9ef"/><circle cx="143" cy="-44" r="23"/><path d="M124 18h38m-38 21h38m-38 21h38M-27 -109l-72 -56m73 54l69 -61"/><path d="M-85 -41v105l68 -51zM-10 -41v105l68 -51z" fill="#498bbc"/>',
'mic':'<rect x="-68" y="-132" width="136" height="187" rx="56" fill="#82aac2"/><path d="M-99 -40q0 134 99 134t99 -134M0 95v52m-61 0H61M-33 -87h66m-78 29h90m-90 28h90m-90 29h90"/><path d="M142 -33l52 -43m-42 72 56 -9M-142 -33l-52 -43m42 72 -56 -9" stroke="#d0573e"/>',
'ticket':'<g transform="rotate(-12)"><rect x="-151" y="-83" width="302" height="166" rx="7" fill="#fff9ef"/><path d="M-93 -80V82m184 -162V82" stroke-dasharray="8 11"/><path d="M0 -53l15 36 40 4-30 27 9 38-34 -20-34 20 9 -38-30 -27 40 -4z" fill="#e29450"/></g><path d="M152 -95l55 -39m-40 63 53 -7m-87 -39 24 -36" stroke="#cd483b"/>',
'phone':'<rect x="-90" y="-149" width="180" height="298" rx="25" fill="#73b8bd"/><path d="M-27 -130h54m-16 257h-22"/><path d="M-45 -77h196v90h-38l-31 35 1-35H-45z" fill="#fff9ef"/><path d="M-12 -38h127m-127 20h64"/>',
'cup':'<path d="M-80 -104H-148Q-154 4 -44 5M80 -104H148Q154 4 44 5"/><path d="M-99 -134Q-108 12 -16 33V88L-65 110H65L16 88V33Q108 12 99-134Z" fill="#f4b552"/><path d="M-44 -87Q-42 -51 -17 -36" stroke="#fff9ef"/><path fill="#478b98" d="M-81 110H81V143H-81Z"/>',
'clock':'<circle r="135" fill="#df7549"/><circle r="113" fill="#fff9ef"/><path d="M0 -91v15M0 91v-15M91 0H76M-91 0h15M-56 -46L0 0 45 -62"/><circle r="8" fill="#df7549"/>',
'ball':'<circle r="137" fill="#fff9ef"/><path fill="#303039" d="M0 -61L56 -21 35 46H-35L-56 -21Z"/><path d="M0 -61V-111L-45 -129M0 -111L45 -129M56 -21L112 -37 130 39M112 -37L96 -93M35 46L71 88 34 131M71 88H104M-35 46L-71 88 -34 131M-71 88H-104M-56 -21L-112 -37 -130 39M-112 -37L-96 -93"/>',
'record':'<circle r="141" fill="#40677c"/><circle r="116"/><circle r="95"/><circle r="60" fill="#ed7f52"/><circle r="12" fill="#fff9ef"/><path d="M169 -75V25l55 -14V-89Z" fill="#e9b246"/><ellipse cx="152" cy="35" rx="19" ry="16" fill="#e9b246"/>',
'news':'<path d="M-177 -123H135V-72H182V108Q182 135 145 135H-146Q-177 135 -177 108Z" fill="#fff9ef"/><path d="M135 -72V112Q135 130 147 134M-144 -92H101V-51H-144Z" fill="#e9b246"/><path d="M-144 -16H-31V56H-144Z" fill="#629da2"/><path d="M0 -14H100M0 18H100M0 51H100M-144 91H100"/>'
}
def boards(shot):
    rows=[]
    for i in range(0,11,2):
        items=[]
        for j,n in enumerate((i,i+1)):
            kind=shot[n]['icon'] if n<11 else ('mic' if shot[10]['icon']=='phone' else 'phone')
            art=f'<g transform="translate(352 {399+j*328}) scale(.91)">{SHAPES[kind]}</g>'
            # One opening line, two lines per scene thereafter.
            cue=1 if n==0 else (n*2 if n<11 else 21)
            items.append(dict(cue=cue,label=kind,art=art))
        rows.append(dict(heading=shot[i]['heading'],parts=items))
    return rows
