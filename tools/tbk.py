import re,os,html
src=open('/home/claude/build/b2a.py').read().split('# ---------- content')[0]
exec(src,globals())
CSS='''
mark{background:#fff0b3;color:inherit;font-weight:700;padding:0 4px}.answers{display:block}
.scr{border-left:4px solid var(--yellow);background:#fffdf4;padding:14px 18px;margin-top:16px;font-size:15px;line-height:1.6}.scr p{margin:7px 0}.scr h3{font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.scr .s{color:#2e5a40;font-style:italic;padding-left:18px}.scr .n{background:#f3f6fb;padding:9px 12px}
.leadin ul.plan{list-style:none;padding:0}.plan li{display:flex;justify-content:space-between;gap:12px;font-size:13.5px}.plan span{color:var(--muted);white-space:nowrap}
.exercise-card{scroll-margin-top:16px}
'''
k=lambda a:f'<mark>{a}</mark>'
fill=lambda xs:'<ol class="sent-list">'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def scr(t):
    o=''
    for l in t.strip().splitlines():
        a,x=l.strip().split(':',1)
        o+={'T':f'<p><b>You:</b> {x}</p>','S':f'<p class="s">Student: {x}</p>','N':f'<p class="n">{x}</p>'}[a]
    return '<div class="scr"><h3>Script</h3>'+o.replace("'",'’')+'</div>'
def book(folder,code,unit,utitle,title,out,blocks,first,extra=''):
    """blocks: (section, title, minutes, student link or '', filled exercise, script)"""
    global L,OUT,PANEL,SECT
    L=R+folder+'/';OUT=out;PANEL='';os.makedirs(L+'teacher',exist_ok=True)
    assert sum(b[2] for b in blocks)==60,sum(b[2] for b in blocks)
    t=0;rows=r=''
    for i,(s,n,m,h,d,x) in enumerate(blocks):
        rows+=f'<li><a href="#t{i}">{s} · {n}</a> <span>{t}–{t+m}</span></li>';t+=m
        lk=f'<p class="ex-intro"><a href="../student/{h}">Open this exercise on the student page →</a></p>' if h else ''
        r+=f'<section class="exercise-card" id="t{i}"><div class="ex-head"><h2 class="ex-instr">{s} · {n}</h2><span class="ex-meta">{m} min</span></div>{lk}{d}{scr(x)}</section>'
    left=f'<section class="leadin"><div class="leadin-head"><span class="leadin-badge">60 minutes</span><h2 class="leadin-title">Lesson plan</h2></div><ul class="plan">{rows}</ul>{extra}</section>'
    page('teacher/lesson-plan.html','Teacher’s Book',title,'Teacher’s Book · 60 minutes','Each exercise with the answers filled in, and what to say',left,r,f'<nav class="nav-foot"><a class="btn btn-ghost" href="../../opener.html">← Unit {unit}</a><a class="btn btn-primary" href="../student/{first}">Open the lesson →</a></nav>','',range(9),'Teacher’s Book',CSS)
    p=L+'teacher/lesson-plan.html';recode(p,code,unit,utitle)
def recode(p,code,unit,utitle):
    s=open(p).read()
    s=s.replace('<title>2A ·',f'<title>{code} ·').replace('Unit 2 · Sightseeing',f'Unit {unit} · {utitle}').replace('<span>2A</span>',f'<span>{code}</span>').replace('lesson-tag-num">2A<',f'lesson-tag-num">{code}<').replace('outcomes-2a-',f'outcomes-{code.lower()}-').replace('Lesson 2A progress',f'Lesson {code} progress')
    open(p,'w').write(s)
def anchors(f,ids):
    p=R+f;s=open(p).read();it=iter(ids)
    if 'id="s2"' in s: return
    s=re.sub(r'<section class="(leadin|use|exercise-card)">',lambda m:f'<section class="{m[1]}" id="{next(it)}">',s);assert next(it,None) is None,p;open(p,'w').write(s)
