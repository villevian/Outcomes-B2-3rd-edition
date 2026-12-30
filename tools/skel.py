import re,os,html
R='/home/claude/outcomes-b2-3rd-edition/';exec(open('b2a.py').read().split('OUT=[')[0]) if False else None
base=open(R+'units/unit-02-sightseeing/2a-ill-show-you-round/student/vocabulary.html').read()
STYLE=re.search(r'<style>.*?</style>',base,re.S)[0].replace('</style>','''.sk-vocab{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.sk-vocab span{background:#FFF4CC;border:1px solid #f0d47a;padding:5px 11px;font-size:14px;font-weight:600}
.sk-fill{border:1px dashed #cfcfcf;background:#fff;padding:14px 16px;color:#5f5f5f;font-size:14px}
.exercise-card textarea.pad{width:100%}main{max-width:900px;margin-left:auto;margin-right:auto}
.sk-list{padding-left:20px;margin:0 0 14px}.sk-list li{margin:5px 0;line-height:1.5}
.tick{display:block}
</style>''')
op2=open(R+'units/unit-02-sightseeing/opener.html').read()
OSTYLE=re.search(r'<style>.*?</style>',op2,re.S)[0];OJS=re.search(r'<script>.*?</script>',op2,re.S)[0]
cb=open(R+'course-book.html').read()
U={}
for m in re.finditer(r'href="units/(unit-(\d\d)-[^/]+)/opener.html" aria-label="Open Unit \d+ ([^"]+)"',cb):U[int(m[2])]=dict(dir=m[1],title=html.unescape(m[3]),out=[],les=[])
W=[];cur=None
for ln in open('skel_data.txt').read().splitlines():
    p=ln.split('|')
    if re.match(r'U\d+$',p[0]): u=U[int(p[0][1:])];u['out']=p[1].split(';')
    elif re.match(r'W\d$',p[0]): W.append(p)
    elif re.match(r'\d+[A-C]$',p[0]): cur=dict(code=p[0],title=p[1],out=p[2],parts=[]);u['les'].append(cur)
    else: cur['parts'].append(p)
slug=lambda c,t:c.lower()+'-'+re.sub(r'[^a-z0-9]+','-',t.lower().replace("'",'').replace('’','')).strip('-')
ty=lambda s:s.replace("'",'’')
FONT='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">'''
SAVE='''// Answers are saved on this device
const KEY=%r;
document.querySelectorAll("[data-save]").forEach(e=>{const k=KEY+e.id,b=e.type==="checkbox";
  try{const v=localStorage.getItem(k);if(v!==null)b?e.checked=v==="1":e.value=v}catch(_){}
  e.addEventListener("input",()=>{try{localStorage.setItem(k,b?(e.checked?"1":"0"):e.value)}catch(_){}})});'''
def shell(path,key,num,tag,title,outs,crumbs,body,foot):
    cr='<span class="crumb-sep">›</span>'.join(f'<a href="{h}">{t}</a>' if h else f'<span class="crumb-current">{t}</span>' for t,h in crumbs)
    os.makedirs(os.path.dirname(R+path),exist_ok=True)
    open(R+path,'w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{num} · {title}</title>
{FONT}
{STYLE}
</head>
<body class="layout-horizontal">
<nav class="crumb" aria-label="Breadcrumb"><div class="crumb-left">{cr}</div></nav>
<header class="lesson-head"><div><div class="lesson-tag"><span class="lesson-tag-num">{num}</span><span class="lesson-tag-section">{tag}</span></div><h1 class="lesson-title">{title}</h1></div>
<aside class="lesson-outcomes"><div class="lesson-outcomes-label">On this page, you:</div><ul>{''.join(f'<li>{o}</li>' for o in outs)}</ul></aside></header>
<main>
{body}
<div class="save-note"><span role="status">Your answers are saved on this device.</span></div>
</main>
<nav class="nav-foot">{foot}</nav>
<script>
{SAVE%key}
</script>
</body>
</html>
''')
def sec(n,kind,title,body): return f'<!-- SECTION {n}: {kind} -->\n<section class="exercise-card" id="s{n}"><div class="ex-head"><span class="ex-n">{n}</span><h2 class="ex-instr">{kind} · {title}</h2></div>\n{body}\n</section>'
pad=lambda i,l:f'<label for="{i}">{l}</label><br><textarea class="pad" id="{i}" data-save></textarea>'
ol=lambda xs:'<ol class="sk-list">'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
btn=lambda h,t,c='ghost':f'<a class="btn btn-{c}" href="{h}">{t}</a>'
def lesson(n,u,i):
    l=u['les'][i];b=[];outs=[l['out']]
    for k,p in enumerate(l['parts'],1):
        t=p[0]
        if t=='start': b.append(sec(k,'Start','Talk about it',ol(p[1].split(';'))+pad('a1','My ideas')))
        elif t=='vocab': b.append(sec(k,'Vocabulary',p[1],'<div class="sk-vocab">'+''.join(f'<span>{w.strip()}</span>' for w in p[2].split(','))+'</div><p class="ex-intro">Check the words you don’t know. Then use four of them in sentences about your own life.</p>'+pad('a%d'%k,'My sentences')));outs.append('learn words for '+p[1][0].lower()+p[1][1:] if p[1][-1]!='?' else 'learn words for talking about business')
        elif t=='gram': b.append(sec(k,'Grammar',p[1],f'<div class="grammar-box"><p class="grammar-intro">{p[2]}</p><ol class="grammar-examples">'+''.join(f'<li>{x}</li>' for x in p[3].split(';'))+'</ol></div>'+pad('a%d'%k,'Two examples of my own')));outs.append('practise grammar: '+p[1])
        elif t=='conv': b.append(sec(k,'Developing conversations',p[1],'<ul class="sk-list">'+''.join(f'<li>{x}</li>' for x in p[2].split(';'))+'</ul>'+pad('a%d'%k,'A short dialogue with two of these phrases')))
        elif t in('read','listen'): b.append(sec(k,p[1],p[2],f'<div class="sk-fill">{"The text" if t=="read" else "The recording"} will be added here.</div><!-- ADD {"TEXT" if t=="read" else "PLAYER: audio controls"} AND TASKS HERE -->'+pad('a%d'%k,'Before you '+('read' if t=='read' else 'listen')+': what do you expect to learn?')))
        elif t=='speak': b.append(sec(k,'Speaking','Your turn',f'<p class="ex-intro">{p[1]}</p>'+pad('a%d'%k,'My plan: key words only')))
    prev=u['les'][i-1] if i else None;nxt=u['les'][i+1] if i<len(u['les'])-1 else None
    ln=lambda x:f'../../{slug(x["code"],x["title"])}/student/lesson.html'
    f=btn(ln(prev),'← '+prev['code']) if prev else btn('../../opener.html',f'← Unit {n}')
    f+=btn(ln(nxt),f'Continue to {nxt["code"]} →','primary') if nxt else btn('../../opener.html',f'Finish: back to Unit {n} ↑','primary')
    shell(f'units/{u["dir"]}/{slug(l["code"],l["title"])}/student/lesson.html',f'outcomes-{l["code"].lower()}-lesson-',l['code'],f'Unit {n} · {u["title"]}',ty(l['title']),[ty(o) for o in outs],[('Course Book','../../../../course-book.html'),(f'Unit {n} · {u["title"]}','../../opener.html'),(l['code'],None)],ty('\n'.join(b)),f)
NAMES=dict(vocab='Vocabulary',gram='Grammar',conv='Developing conversations',read='Reading',listen='Listening')
def cards(u):
    return ''.join(f'<a class="li-card" href="{slug(l["code"],l["title"])}/student/lesson.html"><span class="li-num" style="font-size:13px">{l["code"]}</span><div class="li-body"><div class="li-title">{ty(l["title"])}</div><div class="li-meta">{ty(" · ".join(p[1] for p in l["parts"] if p[0] in ("vocab","gram","conv")))}</div></div><span class="li-arrow">→</span></a>' for l in u['les'])
def opener(n,u):
    qs=[l['parts'][0][1].split(';')[0] for l in u['les']]
    q=''.join(f'<div class="question" data-id="u{n}-q{i}"><div class="q-text"><span class="q-num">{i}</span>{ty(t)}</div><textarea class="q-input" aria-label="My answer {i}" placeholder="Reflect in English before class…"></textarea><div class="q-foot"><span>Your notes stay on this device</span><span class="save-status">✓ Saved</span></div></div>' for i,t in enumerate(qs,1))
    first=u['les'][0];r=(n+1)//2
    extra=f'<section class="lessons-index"><div class="li-head"><div class="li-label">After Units {2*r-1} and {2*r}</div></div><div class="li-grid"><a class="li-card" href="../../writing/writing-{r}.html"><span class="li-num">W</span><div class="li-body"><div class="li-title">Writing {r}</div><div class="li-meta">{W[r-1][2]}</div></div><span class="li-arrow">→</span></a><a class="li-card" href="../../review/review-{r}.html"><span class="li-num">R</span><div class="li-body"><div class="li-title">Review {r}</div><div class="li-meta">Check what you can do now</div></div><span class="li-arrow">→</span></a></div></section>' if n%2==0 else ''
    U[n]['extra']=extra
    if n==2:return
    open(R+f'units/{u["dir"]}/opener.html','w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Unit {n} — {u["title"]}</title>
{FONT}
{OSTYLE}
</head>
<body>
<section class="hero"><div class="hero-inner"><article class="unit-card"><div class="unit-tag"{' style="font-size:36px"' if n>9 else ''}>{n}</div><div class="unit-content"><h1 class="unit-title" style="overflow-wrap:anywhere;font-size:clamp(28px,5vw,40px)">{u["title"]}</h1><div class="unit-section-label">In this unit, you:</div><ul class="unit-outcomes">{''.join(f'<li>{ty(o)}</li>' for o in u['out'])}</ul></div></article></div></section>
<main>
<header class="section-header"><div class="section-label">Speaking</div><h2 class="section-title">Start here</h2></header>
<div class="exercise"><div class="ex-header"><span class="ex-number">1</span><div class="ex-instruction">Think about these questions, then discuss them in the lesson.</div></div><div class="questions">{q}</div></div>
<section class="lessons-index"><div class="li-head"><div class="li-label">Lessons</div></div><div class="li-grid">{cards(u)}</div></section>
{extra}
</main>
<nav class="nav-foot"><a class="btn btn-ghost" href="../../course-book.html">← All units</a><a class="btn btn-primary" href="{slug(first["code"],first["title"])}/student/lesson.html">Start Lesson {first["code"]} →</a></nav>
{OJS.replace('outcomes-u2-opener-v1',f'outcomes-u{n}-opener-v1')}
</body>
</html>
''')
for n,u in U.items():
    if n==1:continue
    os.makedirs(R+f'units/{u["dir"]}',exist_ok=True);opener(n,u)
    for i in range(len(u['les'])):lesson(n,u,i)
# Unit 2: replace "coming soon" with real cards
p=R+'units/unit-02-sightseeing/opener.html';o=op2
o=re.sub(r'<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2B.*?</section><section.*?</section>',lambda m:f'<section class="lessons-index"><div class="li-head"><div class="li-label">Lessons 2B and 2C</div></div><div class="li-grid">{cards(U[2])}</div></section>\n'+U[2]['extra'],o,flags=re.S);open(p,'w').write(o)
# Writing and Review
G1={1:'Talking about habits;Adjectives and adverbs'.split(';'),2:['Relative clauses']}
O1=['discuss how you spend your free time','talk about films and series','describe pictures and art']
for w in W:
    r=int(w[0][1]);_,un,t,task,plan,ph=w;a,b=2*r-1,2*r
    un=f'Units {a} and {b}';ck=lambda xs,s:''.join(f'<label class="tick"><input id="{s}{i}" type="checkbox" data-save> <span>{x}</span></label>' for i,x in enumerate(xs,1))
    body=sec(1,'Task',t,f'<p class="ex-intro">{task}</p>')+sec(2,'Plan','Before you write',ol(plan.split(';'))+pad('a2','My plan'))+sec(3,'Useful language','Phrases to use','<ul class="sk-list">'+''.join(f'<li>{x}</li>' for x in ph.split(';'))+'</ul>')+sec(4,'Write','My text',pad('a4','150–200 words'))+sec(5,'Check','Before you send it',ck(['I answered every part of the task.','My paragraphs have one idea each.','I used at least two useful phrases.','I checked verb forms, articles and spelling.'],'c'))
    shell(f'writing/writing-{r}.html',f'outcomes-writing-{r}-',f'W{r}',f'Writing {r} · {un}',t,['plan and write a text of 150–200 words'],[('Course Book','../course-book.html'),(f'Writing {r}',None)],ty(body),btn(f'../units/{U[b]["dir"]}/opener.html',f'← Unit {b}')+btn(f'../review/review-{r}.html',f'Continue to Review {r} →','primary'))
    outs=(O1 if a==1 else U[a]['out'])+U[b]['out']
    gr=[];wd=[]
    for x in(a,b):
        gr+=G1.get(x,[])+[p[1] for l in U[x]['les'] for p in l['parts'] if p[0]=='gram']
        wd+=[p[1] for l in U[x]['les'] for p in l['parts'] if p[0]=='vocab']
    body=sec(1,'Can you do it?','Tick what you can do now',ck(outs,'c'))+sec(2,'Grammar','Write one sentence for each point',''.join(f'<p>{pad(f"g{i}",g)}</p>' for i,g in enumerate(gr,1)))+sec(3,'Vocabulary','Which words do you remember?','<p class="ex-intro">Write five words for each topic without looking.</p>'+''.join(f'<p>{pad(f"v{i}",g)}</p>' for i,g in enumerate(wd,1)))+sec(4,'Speaking','Two minutes',f'<p class="ex-intro">Choose the topic you enjoyed most in {un}. Speak for two minutes, then ask your partner a question.</p>'+pad('a4','My notes'))
    f=btn(f'../writing/writing-{r}.html',f'← Writing {r}')+(btn(f'../units/{U[b+1]["dir"]}/opener.html',f'Continue to Unit {b+1} →','primary') if b<16 else btn('../course-book.html','Finish the course ↑','primary'))
    shell(f'review/review-{r}.html',f'outcomes-review-{r}-',f'R{r}',f'Review {r}',un,['check what you remember and what to repeat'],[('Course Book','../course-book.html'),(f'Review {r}',None)],ty(body),f)
# Tests list
li=''
for q in range(4):
    rows=''.join(f'<li><b>Unit {n} test</b> · {U[n]["title"]}</li>' for n in range(4*q+1,4*q+5))+f'<li><b>Progress test {q+1}</b> · Units {4*q+1}–{4*q+4}</li>'
    li+=sec(q+1,f'Units {4*q+1}–{4*q+4}','Tests',f'<ul class="sk-list">{rows}</ul><div class="sk-fill">Our own tests will be added here.</div>')
shell('tests/index.html','outcomes-tests-','T','Course Book','Tests',['see which tests go with which units'],[('Course Book','../course-book.html'),('Tests',None)],li.replace('Tests</h2>','Tests</h2>'),btn('../course-book.html','← All units'))
s=open(R+'tests/index.html').read().replace('<div class="save-note"><span role="status">Your answers are saved on this device.</span></div>\n','');open(R+'tests/index.html','w').write(s)
# Course book: Writing/Review links, tests link
for w in W:
    r=w[0][1]
    if f'writing/writing-{r}.html' in cb: continue
    cb=re.sub(rf'<span><span class="label">Writing {r}:</span>(.*?)(<span class="page-ref">.*?</span>)</span>',rf'<a href="writing/writing-{r}.html"><span class="label">Writing {r}:</span>\1\2</a>',cb)
    cb=re.sub(rf'<span><span class="label">Review {r}</span>(<span class="page-ref">.*?</span>)</span>',rf'<a href="review/review-{r}.html"><span class="label">Review {r}</span>\1</a>',cb)
if 'tests/index.html' not in cb: cb=cb.replace('<a class="btn" href="#top">','<a class="btn" href="tests/index.html">Tests →</a>\n  <a class="btn" href="#top">')
open(R+'course-book.html','w').write(cb)
print(sum(len(u['les']) for u in U.values()),[len(u['les']) for u in U.values()])
