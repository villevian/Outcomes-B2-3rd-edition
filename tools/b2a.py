import re,html,os
R='/home/claude/outcomes-b2-3rd-edition/units/'
U1=R+'unit-01-entertainment/';U2=R+'unit-02-sightseeing/';L=U2+'2a-ill-show-you-round/'
os.makedirs(L+'teacher',exist_ok=True);os.makedirs(L+'audio',exist_ok=True)
base=open(U1+'1b-its-a-big-world-out-there/student/vocabulary.html').read()
STYLE=re.search(r'<style>.*?</style>',base,re.S)[0].replace('</style>','.answers-list li strong{color:var(--ink)}.exercise-card .ex-intro a,.exercise-card .do a{color:var(--accent-blue)}\n</style>')
G=open(L+'student/grammar.html').read()
PANEL=re.search(r'<section class="vocab-toggle-wrap">.*?</section>',G,re.S)[0]
if re.search(r'\.vt-ipa::?before',STYLE): PANEL=PANEL.replace('ipa">/','ipa">').replace('/</span>','</span>')
SECT=[('vocabulary','Vocabulary'),('listening','Listening'),('grammar','Grammar'),('conversations','Developing Conversations'),('practice','Conversation Practice')]
OUT=['describe buildings and areas','understand a tour of a city','add details with relative clauses','agree without repeating the same word','show a visitor round your town']
JS='''const pre="outcomes-2a-%s-",st=document.getElementById("st");
const box=el=>el.type==="checkbox";
document.querySelectorAll("[data-save]").forEach(el=>{
  try{const v=localStorage.getItem(pre+el.id)||"";if(box(el))el.checked=v==="1";else el.value=v}catch(e){}
  el.addEventListener("input",()=>{el.classList.remove("good","bad");
    try{localStorage.setItem(pre+el.id,box(el)?(el.checked?"1":""):el.value);st.textContent="✓ Saved on this device"}catch(e){st.textContent="Saving is not available in this browser"}});
});
const norm=s=>s.trim().toLowerCase().replace(/[’‘]/g,"'").replace(/[?.!,…]+$/,"").replace(/\\s+/g," ");
document.querySelectorAll("[data-check]").forEach(b=>b.onclick=()=>b.closest(".ex").querySelectorAll("[data-a]").forEach(el=>{
  const ok=el.dataset.a.split("|").some(a=>norm(a)===norm(el.value));el.classList.toggle("good",ok);el.classList.toggle("bad",!ok)}));
document.querySelectorAll("[data-reveal]").forEach(b=>{const t=b.textContent;b.onclick=()=>{
  const a=b.closest(".ex").querySelector(".answers");a.hidden=!a.hidden;b.textContent=a.hidden?t:"Hide answers"}});
const vb=document.getElementById("vocabToggleBtn"),vp=document.getElementById("vocabTogglePanel");
vb.onclick=()=>{vp.hidden=!vp.hidden;vb.setAttribute("aria-expanded",String(!vp.hidden))};
'''
def card(n,title,mins,body,intro=''):
    return f'''<section class="exercise-card" id="s{n}">
<div class="ex-head"><span class="ex-num">{n}</span><h2 class="ex-instr">{title}</h2><span class="ex-meta">{mins} min</span></div>
{f'<p class="ex-intro">{intro}</p>' if intro else ''}
{body}
</section>'''
def ex(items,answers,check=True,cls=''):
    c='<button class="btn btn-primary" data-check type="button">Check</button>' if check else ''
    return f'''<div class="ex"><ol class="sent-list {cls}">{''.join(f'<li>{i}</li>' for i in items)}</ol>
<div class="btns">{c}<button class="reveal-btn" data-reveal type="button">Reveal answers</button></div>
<div class="answers" hidden><div class="answers-head">Answers</div><ol class="answers-list">{''.join(f'<li>{a}</li>' for a in answers)}</ol></div></div>'''
gap=lambda i,a:f'<input aria-label="Gap {i[1:]}" autocomplete="off" spellcheck="false" class="gap" id="{i}" data-save data-a="{html.escape(a)}">'
def pick(i,a,opts,label):
    return f'<select class="pick" id="{i}" aria-label="{html.escape(label)}" data-save data-a="{html.escape(a)}"><option value="">Choose</option>{"".join(f"<option>{o}</option>" for o in opts)}</select>'
note=lambda i,l:f'<label class="f" for="{i}">{l}</label><textarea class="pad" id="{i}" data-save></textarea>'
chips=lambda t,ws:f'<section class="word-bank"><h2 class="word-bank-head">{t}</h2><div class="word-bank-grid">{"".join(f"<span class=\'word-chip\'>{w}</span>" for w in ws)}</div></section>'
def lead(b,t,m,intro,qs,i,l): return f'''<section class="leadin"><div class="leadin-head"><span class="leadin-badge">{b}</span><h2 class="leadin-title">{t}</h2><span class="leadin-meta">{m} min</span></div>
<p class="leadin-intro">{intro}</p><ul>{''.join(f'<li>{q}</li>' for q in qs)}</ul><label for="{i}">{l}</label><textarea class="leadin-q-input" id="{i}" data-save></textarea></section>'''
def page(path,kind,title,tag,sub,left,right,foot,js,active,cur,extra=''):
    out=''.join(f'<li{" class=active" if i in active else ""}>{o}</li>' for i,o in enumerate(OUT))
    h=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>2A · {kind} · {title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{STYLE.replace('</style>',extra+'</style>')}
</head>
<body class="layout-horizontal">
<nav class="crumb" aria-label="Breadcrumb"><div class="crumb-left"><a href="../../../../course-book.html">Course Book</a><span class="crumb-sep">›</span><a href="../../opener.html">Unit 2 · Sightseeing</a><span class="crumb-sep">›</span><span>2A</span><span class="crumb-sep">›</span><span class="crumb-current">{cur}</span></div></nav>
<header class="lesson-head"><div><div class="lesson-tag"><span class="lesson-tag-num">2A</span><span class="lesson-tag-section">{tag}</span></div><h1 class="lesson-title">{title}</h1></div>
<aside class="lesson-outcomes"><div class="lesson-outcomes-label">In this lesson, you:</div><ul>{out}</ul></aside></header>
{PANEL}
<main><div class="section-head"><span class="section-kind">{kind}</span><span class="section-sub">{sub}</span></div>
<div class="work-area"><div class="work-area-left">{left}</div><div class="work-area-right">{right}
<div class="save-note"><span id="st" role="status">{'Your answers are saved on this device.' if 'data-save' in left+right else ''}</span></div></div></div></main>
{foot}
<script>
{js}</script>
</body>
</html>
'''
    open(L+path,'w').write(h)
def foot(k):
    n=len(SECT);prev=(SECT[k-1][0]+'.html','← '+SECT[k-1][1]) if k else ('../../opener.html','← Unit 2')
    nxt=(SECT[k+1][0]+'.html',f'Continue to {SECT[k+1][1]} →') if k<n-1 else ('../../opener.html','Finish: back to Unit 2 ↑')
    st=''.join(f'<span class="step {"done" if i<k else "current" if i==k else ""}" title="{s[1]}"></span>' for i,s in enumerate(SECT))
    return f'<nav class="nav-foot" aria-label="Lesson sections"><a class="btn btn-ghost" href="{prev[0]}">{prev[1]}</a><div class="section-progress" aria-label="Lesson 2A progress">{st}<span class="step-label">{k+1} / {n}</span></div><a class="btn btn-primary" href="{nxt[0]}">{nxt[1]}</a></nav>'

# ---------- content ----------
ADJ=[('residential','full of homes, not offices or shops'),('hideous','extremely ugly'),('high-rise','very tall, with many floors'),('wealthy','rich'),('historic','important because of its past'),('rough','poor and possibly not safe'),('stunning','extremely beautiful'),('trendy','modern and popular with young people')]
VG=[("They're going to {} that old car park. Nobody will miss it.",'knock down'),('Several banks {} their main offices in this part of town.','base'),('Some of the houses on this street {} to the 1820s.','date back'),('The market gets very crowded, so {} your phone.','keep an eye on'),('Since the tram line was finished, a lot of small cafés have started to {}.','open up'),('If someone agreed to {} that old cinema, it would look stunning again.','do up')]
TALK=['Which part of your town is the most residential? Would you like to live there?','Is there a building near you that you would knock down? Which one would you do up?','Which area has become trendy? What has opened up there?','What is the oldest building you know? When does it date back to?']
ms=sorted(m for _,m in ADJ)
def vocab():
    r=card(1,'Match the adjectives with their meanings',5,ex([f'<label for="a{i}">{w}</label> '+pick(f'a{i}',m,ms,w) for i,(w,m) in enumerate(ADJ,1)],[f'<b>{w}</b>: {m}' for w,m in ADJ],cls='match'))
    r+=card(2,'Complete the sentences with the verbs from the box',5,ex([s.format(gap(f'g{i}',a)) for i,(s,a) in enumerate(VG,1)],[f'<strong>{a}</strong>' for _,a in VG]))
    r+=card(3,'Talk about places you know',5,'<ol class="sent-list">'+''.join(f'<li>{t}</li>' for t in TALK)+'</ol>'+note('n1','My notes'),'Use at least one word from Exercise 1 or 2 in every answer.')
    page('student/vocabulary.html','Vocabulary','Buildings and areas','Section 1 · Vocabulary','Fourteen words and phrases for describing a town',
      chips('Word bank · Exercise 1',[w for w,_ in ADJ])+chips('Verbs · Exercise 2',sorted(a for _,a in VG)),r,foot(0),JS%'vocab',[0],'Vocabulary')

SC=[('Daniel',"Thanks for picking me up, Megan. It's nice to finally see where you live."),
('Megan',"I'm glad you're here. It's been a long winter, so you've picked a good week. OK, we're coming into Eastbank now."),
('Daniel','There are so many high-rise buildings.'),
('Megan','I know. Most of them are residential. It was all factories round here once, but a lot of tech companies have based their offices here, and new cafés are opening up all the time.'),
('Daniel','It looks quite trendy.'),
('Megan',"It is, but it's still a bit rough at night, so keep an eye on your bag. Now, see that round building on the left? That's the Dome, where all the big concerts are held."),
('Daniel',"Wow. It's huge."),
('Megan',"Yeah, it's enormous. And this is the Harbour Bridge. It's one of the most famous landmarks on the coast. They light it up after dark."),
('Daniel','What a stunning view! What are all those little boats?'),
('Megan','Fishing boats. The families who own them sell fish on the dock on Saturdays.'),
('Daniel',"And that grey tower? It's so ugly."),
('Megan',"Yeah, it's hideous. It was the main post office. They're going to knock it down next year, and it's not really a loss, to be honest."),
('Daniel',"What's the house with the green roof?"),
('Megan',"That's Whitcomb House, which is a museum now. It was the home of Clara Whitcomb, who designed the city's first park. They did it up a couple of years ago, and it's got a great collection of old maps."),
('Daniel',"I'd love to see it."),
('Megan',"We can go tomorrow. Right, this is the historic centre. Some of these buildings date back to the 1790s. That's St Anne's Church, which contains the tomb of the man who founded the city."),
('Daniel',"It's beautiful."),
('Megan',"Yeah, it's gorgeous. And up on the hill is Laurel Heights, which is where the wealthy families live."),
('Daniel','The houses are lovely.'),
('Megan',"They're amazing. My street is just behind the hill. Sadly, it looks nothing like this!")]
ORD=[('a tomb',6),('some little boats',3),('a museum',5),('a place for concerts',1),('a famous bridge',2),('an ugly tower',4)]
CH=[('to finally see where you live',"It's nice|It is nice|nice"),('long winter',"It's been a|It has been a|been a"),('most famous landmarks on the coast',"It's one of the|It is one of the|one of the"),('a loss, to be honest',"It's not really|It is not really|not really")]
NT=[('Eastbank','high-rise, residential, trendy, a bit rough at night; tech companies are based there; new cafés are opening up'),('the Dome','round and enormous; all the big concerts are held there'),('the Harbour Bridge','one of the most famous landmarks on the coast; lit up after dark'),('the grey tower','hideous; used to be the main post office; will be knocked down next year'),('Whitcomb House',"was Clara Whitcomb's home; done up a couple of years ago; now a museum with old maps"),("St Anne's Church",'in the historic centre; contains the tomb of the city’s founder'),('Laurel Heights','on the hill; where the wealthy families live; lovely houses')]
def listening():
    pl='''<div class="player" id="player"><div class="player-info"><div class="player-track-no">Track 2A · Ex 1–3</div><div class="player-title">Megan shows Daniel round Port Ellis</div>
<div class="player-sub" id="noaudio">🎧 The recording is being made in Google AI Studio. Until it is here, your teacher reads the conversation to you.</div></div>
<audio id="talk" controls preload="metadata" hidden></audio></div>'''
    r=pl+card(1,'Number these things in the order you hear them',4,ex([f'<label for="o{i}">{w}</label> '+pick(f'o{i}',str(n),'123456',w) for i,(w,n) in enumerate(ORD,1)],[f'{w}: <strong>{n}</strong>' for w,n in ORD],cls='match'))
    r+=card(2,'Fast speech: write the words you hear',4,ex([gap(f'c{i}',a)+' '+t for i,(t,a) in enumerate(CH,1)],[f'<strong>{a.split("|")[0]}</strong> {t}' for t,a in CH]),'Each phrase starts with <b>It’s</b>. In fast speech we often hear only the /s/ at the end, joined to the next word.')
    r+=card(3,'Listen again and take notes on each place',6,'<div class="ex">'+''.join(note(f'p{i}',w) for i,(w,_) in enumerate(NT,1))+'<div class="btns"><button class="reveal-btn" data-reveal type="button">Reveal answers</button></div><div class="answers" hidden><div class="answers-head">Possible notes</div><ol class="answers-list">'+''.join(f'<li><b>{w}</b>: {n}</li>' for w,n in NT)+'</ol></div></div>','Key words only. What is it like, and what is special about it?')
    page('student/listening.html','Listening','A drive through Port Ellis','Section 2 · Listening','Two friends in a car: one lives in the city, the other is visiting',
      lead('Before you listen','A new city',2,'Daniel has just arrived in Port Ellis, a city by the sea. His friend Megan is driving him home.',['What do people usually point out from a car?','What would you ask about first?'],'n1','My ideas'),r,foot(1),
      JS%'listening'+'''// The player appears by itself once the recording is in the lesson folder: audio/2a_port_ellis.mp3
const talk=document.getElementById("talk");
talk.addEventListener("loadedmetadata",()=>{talk.hidden=false;document.getElementById("noaudio").hidden=true});
talk.src="../audio/2a_port_ellis.mp3";
''',[1],'Listening')

SY=[("What an ugly building!","it's",'hideous'),('These old houses are amazing.',"they're",'stunning'),('The river looks lovely tonight.',"it's",'gorgeous'),('This seems like a rich part of town.',"it's",'wealthy'),("I've heard it's not very safe round there.","it's",'rough'),('This café is really fashionable.',"it's",'trendy')]
TG=[("That tower's so ugly.","it's hideous","isn't it"),('The houses are lovely round here.',"they're gorgeous","aren't they"),('That was a great museum.','it was amazing',"wasn't it"),('The bridge looks beautiful at night.','it looks stunning',"doesn't it")]
RP=[('That castle is incredible!',"Yes, it's stunning, isn't it?"),("It's not a very pretty station.","No, it's hideous."),('All the houses here are so big and expensive.',"Yeah, it's a very wealthy area."),('The view from up here is wonderful.',"Yes, it's amazing, isn't it?")]
def conv():
    op=sorted(a for *_,a in SY)
    r=card(1,'Agree with a synonym',2,ex([f"{q}<br>Yeah, {s} {pick(f'y{i}',a,op,q)}." for i,(q,s,a) in enumerate(SY,1)],[f'<strong>{a}</strong>' for *_,a in SY]))
    r+=card(2,'Add a question tag',2,ex([f"{q}<br>Yeah, {s}, {gap(f'q{i}',a)}?" for i,(q,s,a) in enumerate(TG,1)],[f'<strong>{a}</strong>' for *_,a in TG]),'A short tag keeps the conversation going.')
    r+=card(3,'Your turn: agree in your own words',2,ex([f'<label for="r{i}">{q}</label><br><textarea class="pad" id="r{i}" data-save></textarea>' for i,(q,_) in enumerate(RP,1)],[a for _,a in RP],check=False),'Don’t repeat the adjective. Use a synonym.')
    box='''<div class="grammar-box"><div class="grammar-label">💬 Agreeing using synonyms</div><p class="grammar-intro">When we agree, we often use a word with a similar meaning instead of repeating the same one. It sounds warmer and more natural.</p>
<ol class="grammar-examples"><li>It's beautiful. – Yeah, it's <strong>gorgeous</strong>.</li><li>The houses are lovely. – They're <strong>amazing</strong>.</li><li>It's so ugly. – Yeah, it's <strong>hideous</strong>.</li></ol></div>'''
    page('student/conversations.html','Developing Conversations','Agreeing using synonyms','Section 4 · Developing Conversations','Show you agree without repeating the same word',box,r,foot(3),JS%'conversations',[3],'Developing Conversations')

GOALS=['It’s one of the most … in the city.','…, which dates back to …','…, where …','They’re going to knock it down / do it up.','A lot of … have opened up here.','It’s a residential / wealthy / trendy area.','Yeah, it’s stunning, isn’t it?','Keep an eye on your …']
VIS=['Say something about the weather.','Ask which area you are in.','Comment on a building.','Ask about another place.']
LOC=['Agree and add a comment.','Explain. Then point out a building.','Agree with a synonym.','Explain. Say if it is worth visiting.']
def practice():
    left=lead('Prepare','Plan your tour',2,'Choose a town or area you know well. Write down four or five places a visitor will see.',['What is each place, and how old is it?','What do you think of it?','Would you recommend going inside?'],'n1','My places: key words only')
    left+='<section class="use"><h2 class="use-h">🎯 Your language goal</h2><div class="use-s">Use at least five of these. Tick each one as you use it.</div><div id="ticks">'+''.join(f'<label class="tick"><input id="t{i}" type="checkbox" data-save><span>{g}</span></label>' for i,g in enumerate(GOALS,1))+'</div><p id="count" role="status"></p></section>'
    col=lambda c,n,xs:f'<div class="role-col role-{c}"><div class="role-header">{n}</div>'+''.join(f'<div class="step-card"><span class="step-n">{i}</span><div class="step-text">{x}</div></div>' for i,x in enumerate(xs,1))+'</div>'
    tm='<div class="timer-panel"><div class="timer-display" id="time" role="timer">3:00</div><div class="timer-info"><div class="timer-label">Speaking timer</div></div><div class="timer-controls"><button class="tbtn" id="go" type="button">Start timer</button><button class="tbtn tbtn-sec" id="reset" type="button">Reset timer</button></div></div>'
    r=card(1,'Show your visitor round',5,'<div class="guide"><div class="guide-flow">'+col('a','Visitor (teacher)',VIS)+col('b','Local person (student)',LOC)+'</div></div>'+tm,'Follow the guide, then keep going with your other places. Swap roles if you have time.')
    r+=card(2,'After the lesson: voice message',5,note('n2','My plan'),'Record 60–90 seconds for a friend who is coming to visit. Describe three places and say which one to see first.')
    r+=card(3,'Look back',1,note('n3','My reflection'),'Which new phrase felt natural? Which one do you want to practise again?')
    page('student/practice.html','Conversation Practice','I’ll show you round','Section 5 · Conversation Practice','Take a visitor on a tour of a place you know well',left,r,foot(4),JS%'practice'+'''const ticks=[...document.querySelectorAll("#ticks input")];
const count=()=>document.getElementById("count").textContent=`Used: ${ticks.filter(t=>t.checked).length} / ${ticks.length}`;
ticks.forEach(t=>t.addEventListener("change",count));count();
const time=document.getElementById("time"),go=document.getElementById("go"),FULL=180;
let left=FULL,end=0,id=null;
const draw=()=>time.textContent=left?`${Math.floor(left/60)}:${String(left%60).padStart(2,"0")}`:"Time's up!";
const stop=()=>{clearInterval(id);id=null;go.textContent="Start timer"};
go.onclick=()=>{if(id){stop();return}if(!left)left=FULL;end=Date.now()+left*1000;go.textContent="Pause timer";draw();
  id=setInterval(()=>{left=Math.max(0,Math.ceil((end-Date.now())/1000));draw();if(!left)stop()},250)};
document.getElementById("reset").onclick=()=>{stop();left=FULL;draw()};
''',[4],'Conversation Practice')

# ---------- teacher ----------
VT="const vb=document.getElementById('vocabToggleBtn'),vp=document.getElementById('vocabTogglePanel');\nvb.onclick=()=>{vp.hidden=!vp.hidden;vb.setAttribute('aria-expanded',String(!vp.hidden))};\n"
def script():
    left='''<section class="leadin"><div class="leadin-head"><span class="leadin-badge">Recording</span></div><p class="leadin-intro">Google AI Studio, two speakers: <strong>Megan</strong> (local, relaxed, friendly) and <strong>Daniel</strong> (visitor, curious). Natural pace, light traffic at most, no music.</p><p class="leadin-intro">Save the file as <strong>2a_port_ellis.mp3</strong> in the folder <strong>2a-ill-show-you-round/audio</strong>. The player on the student page then appears by itself.</p></section>'''
    r='<section class="exercise-card script">'+''.join(f'<p><b>{a}:</b> {t}</p>' for a,t in SC)+'</section>'
    page('teacher/listening-script.html','Listening script','A drive through Port Ellis','Teacher · Listening script','For the recording and for reading aloud · two voices',left,r,'<nav class="nav-foot"><a class="btn btn-ghost" href="lesson-plan.html">← Teacher’s Book 2A</a><a class="btn btn-primary" href="../student/listening.html">Open the student page →</a></nav>',VT,[1],'Listening script')

def tb():
    say=lambda *x:'<div class="say"><b>Say</b>'+''.join(f'<p>“{t}”</p>' for t in x)+'</div>'
    do=lambda *x:'<ul class="do">'+''.join(f'<li>{t}</li>' for t in x)+'</ul>'
    fill=lambda xs:'<ol class="sent-list">'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
    k=lambda a:f'<mark>{a}</mark>'
    def c(id,sec,t,m,link,done,body):
        l=f'<p class="ex-intro"><a href="../student/{link}">Open this exercise on the student page →</a></p>' if link else ''
        return f'<section class="exercise-card" id="{id}"><div class="ex-head"><h2 class="ex-instr">{sec} · {t}</h2><span class="ex-meta">{m} min</span></div>{l}{done}{body}</section>'
    r=[]
    A=lambda *a:r.append((a[3],a[0],a[1],a[2],c(*a)))
    A('t0','Start','Hello and lead-in',4,'','',say('Hello! How are you today? What have you been up to since our last lesson?','Today you’re going to show me round your town. By the end of the lesson you’ll be able to describe places, add interesting details and react naturally when someone says it’s lovely here.','First question: if I came to visit you for one day, where would you take me?')+do('Listen and note two adjectives the student uses. You will upgrade them later (for example <i>nice → stunning</i>).'))
    A('t1','Vocabulary 1','Match the adjectives',5,'vocabulary.html#s1',fill([f'<b>{w}</b>: {k(m)}' for w,m in ADJ]),say('Read the eight adjectives. Which ones do you already know? Match those first.','Which three words are positive? Which two are negative?','What’s the difference between <i>historic</i> and just <i>old</i>?')+do('If the student is stuck on <i>rough</i>, ask: Would you walk there alone at night?','<b>Lead to the answer:</b> positive = stunning, trendy, historic; negative = hideous, rough. A historic place is old <b>and</b> important.','Drill the stress: resi<b>DEN</b>tial, hi<b>STO</b>ric, <b>HID</b>eous.'))
    A('t2','Vocabulary 2','Complete the sentences',5,'vocabulary.html#s2',fill([s.format(k(a)) for s,a in VG]),say('Now six verbs. Read each sentence to the end before you choose.','Number 1: nobody will miss it. So will the building stay or go?','Number 6: do we destroy the cinema or make it beautiful again?')+do('Word order: <i>knock <b>it</b> down, do <b>it</b> up</i>. Ask: “The car park. They’re going to …?” → <i>knock it down</i>.','<i>date back <b>to</b></i> + a year or a century; <i>be based in</i> is the more common form.'))
    A('t3','Vocabulary 3','Talk about places you know',4,'vocabulary.html#s3',fill(TALK),say('Choose two of these questions. Use a new word in every answer.','Why has it become trendy? What was there before?')+do('Do not correct at once. Write down one good sentence and one to improve, and show both at the end.'))
    A('t4','Listening 1','Put the places in order',4,'listening.html#s1',fill([f'{w}: {k(n)}' for w,n in ORD]),say('Daniel is visiting Megan for the first time. What do you think he’ll ask about?','Listen once. Don’t worry about the details. Just put six things in order.')+do('Until the recording is ready, read the <a href="listening-script.html">script</a> aloud at normal speed.','<b>If the order is wrong,</b> ask: What did they see from the bridge? (the boats)'))
    A('t5','Listening 2','Fast speech',4,'listening.html#s2',fill([k(a.split('|')[0])+' '+t for t,a in CH]),say('In fast speech, ‘It’s’ almost disappears. Listen: ’snice, ’sbeen a, ’sone of the, ’snot really.','Say it with me, faster each time.')+do('Read or play each sentence twice. The student writes, then repeats with the same rhythm.'))
    A('t6','Listening 3','Notes on each place',6,'listening.html#s3',fill([f'<b>{w}</b>: {k(n)}' for w,n in NT]),say('Listen again. Write key words only: what is it like, and what’s special about it?','What do we know about Clara Whitcomb?','Would you like to live in Eastbank? Why?')+do('Any correct detail is fine. The student does not need every word.','<b>Bridge to grammar:</b> write “Clara Whitcomb, <u>who designed the city’s first park</u>” and ask: Is this part necessary, or is it an extra detail? (extra)'))
    A('t7','Grammar 1','Find the examples',4,'grammar.html#s1',fill([k('Sentences a and b')+'. They have commas, and we can’t use <i>that</i>.',k('Sentences c, d and e')+'. No commas.',k('Sentence d')+'. You could add <i>which</i> or <i>that</i>.','place = '+k('where')+' · possession = '+k('whose')]),say('Look at the green box. If I take away ‘which dates back to the 1890s’, do we still know which market it is?','So is it essential or extra? And what do we put around extra information?')+do('Let the student say the rule: <b>extra detail → commas; essential → no commas.</b>'))
    A('t8','Grammar 2','Who, which, where, whose',3,'grammar.html#s2',fill(['Park Street, '+k('where')+' my grandparents met','The woman '+k('who')+' runs this café (<i>that</i> is also correct)','The theatre, '+k('which')+' was built in 1902','the sculptor '+k('whose')+' work is all over the city','The office tower, '+k('which')+' nobody likes','anywhere near here '+k('where')+' we can sit']),say('Is it a person, a thing, a place, or something that belongs to someone?')+do('A gap on this page turns green when it is filled in, right or wrong. Check with <b>Reveal answers</b>.'))
    A('t9','Grammar 3','Join the sentences',4,'grammar.html#s3',fill(['We’re passing City Hall, '+k('where my sister got married')+'.','On the right is the Grand Hotel, '+k('which was once a hospital')+'.','That’s Mr. Daniels, '+k('whose family owns half the street')+'.','This is the bakery '+k('(which / that) I told you about')+'.']),say('Say it first, then write it. Don’t add ‘there’ at the end.')+do('Common mistake: <i>where my sister got married <s>there</s></i>.','Grammar 4 (writing about your town) is homework.'))
    A('t10','Conversations 1','Agree with a synonym',2,'conversations.html#s1',fill([f'{q} – Yeah, {s} {k(a)}.' for q,s,a in SY]),say('If I say ‘It’s lovely’, and you say ‘Yes, it’s lovely’, it sounds a bit flat. What did Megan say?')+do('<b>Lead to the answer:</b> beautiful → gorgeous; lovely → amazing; ugly → hideous.'))
    A('t11','Conversations 2','Question tags',2,'conversations.html#s2',fill([f'{q} – Yeah, {s}, {k(a)}?' for q,s,a in TG]),say('Your voice goes down on the tag. You’re not asking. You’re agreeing.'))
    A('t12','Conversations 3','Your own replies',2,'conversations.html#s3',fill([f'{q} – {k(a)}' for q,a in RP]),say('I’ll say something about a place. Agree with me straight away, with a different word.')+do('Quick oral round. Any natural synonym is correct.'))
    A('t13','Practice','Plan and show your visitor round',8,'practice.html#s1','<p class="ex-intro">Two or three minutes to plan, then five to talk. You are the visitor.</p>'+fill([f'<b>Visitor:</b> {v} <b>Local person:</b> {l}' for v,l in zip(VIS,LOC)]),say('Choose four or five places in your town. Key words only. You’ve got two minutes.','What a beautiful day! So, where are we now?','That building is really unusual. What is it?','And what’s over there? Is it worth visiting?')+'<div class="answers"><div class="answers-head">Model answer</div>Yes, it’s gorgeous, isn’t it? We’re in the old town now, which is the most historic part of the city. That’s the theatre, where I saw my first play. It dates back to 1901, and they did it up last year. Over there is the station. It’s hideous, but they’re going to knock part of it down.</div>'+do('Start the timer on the page. Tick the phrases the student uses. Goal: five.'))
    A('t14','Finish','Feedback and goodbye',3,'','',say('You used a lot of new language today. This was my favourite sentence of yours: …','Let’s look at one sentence together. How could we make it even better?','For next time, write about three places in your town and record the voice message. Send it to me before our lesson.','Thank you, that was a great tour. See you next time. Goodbye!')+do('<b>Homework:</b> <a href="../student/grammar.html#s4">Grammar 4</a> and the <a href="../student/practice.html#s2">voice message</a>.'))
    tot=sum(x[0] for x in r);assert tot==60,tot
    t=0;rows=''
    for m,i,s,n,_ in r: rows+=f'<li><a href="#{i}">{s} · {n}</a> <span>{t}–{t+m}</span></li>';t+=m
    left=f'<section class="leadin"><div class="leadin-head"><span class="leadin-badge">60 minutes</span><h2 class="leadin-title">Lesson plan</h2></div><ul class="plan">{rows}</ul><p class="leadin-intro"><a href="listening-script.html">Listening script →</a></p></section>'
    css='''
mark{background:#fff0b3;color:inherit;font-weight:700;padding:0 4px}
.say{background:#f3f6fb;border-left:4px solid #2b4a7a;padding:14px 18px;margin-top:16px;font-size:15px;line-height:1.6}.say>b{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#2b4a7a}.say p{margin-top:6px}
.do{margin-top:14px;padding-left:20px;font-size:14.5px;line-height:1.6}.answers{display:block}
.leadin ul.plan{list-style:none;padding:0}.plan li{display:flex;justify-content:space-between;gap:12px;font-size:13.5px}.plan span{color:var(--muted);white-space:nowrap}
.exercise-card{scroll-margin-top:16px}
'''
    page('teacher/lesson-plan.html','Teacher’s Book','I’ll show you round','Teacher’s Book · 60 minutes','Every exercise as the student sees it, with the answers filled in and what to say',left,''.join(x[4] for x in r),'<nav class="nav-foot"><a class="btn btn-ghost" href="../../opener.html">← Unit 2</a><a class="btn btn-primary" href="../student/vocabulary.html">Open the lesson →</a></nav>',VT,[0,1,2,3,4],'Teacher’s Book',css)

# ---------- opener ----------
def opener():
    o=open(U1+'opener.html').read()
    st=re.search(r'<style>.*?</style>',o,re.S)[0].replace('</style>','''
/* simple light cover until the unit gets its own photo */
.hero{height:auto;min-height:0;background:var(--yellow-soft)}.hero::before,.hero::after{display:none}
.hero-inner{height:auto;align-items:center;gap:40px;padding:48px}.unit-card{box-shadow:0 10px 30px rgba(0,0,0,.08)}
.li-soon{padding:18px 20px;border:1px dashed #cfcfcf;color:var(--muted);font-size:14px;background:#fff}
@media(max-width:800px){.hero-inner{flex-direction:column;align-items:flex-start;padding:28px 20px}}
</style>''')
    q=lambda i,n,t:f'''<div class="question" data-id="u2-q{i}"><div class="q-text"><span class="q-num">{n}</span>{t}</div><textarea class="q-input" aria-label="My answer {i}" placeholder="Reflect in English before class…"></textarea><div class="q-foot"><span>Your notes stay on this device</span><span class="save-status">✓ Saved</span></div></div>'''
    qs=['Do you enjoy visiting famous sights, or do you prefer to get away from the crowds?','What’s the best place you’ve ever been sightseeing? What about the most disappointing one?','Which of these have you done: a bike or bus tour, a tower with a view, an unusual museum, a theme park, watching wildlife? What was it like?','Is your area a good place for tourists? Why?']
    cards=[('vocabulary','Vocabulary','Buildings and areas','8 adjectives · 6 verbs · places you know'),('listening','Listening','A drive through Port Ellis','Put in order · fast speech · notes'),('grammar','Grammar','Relative clauses','Who, which, where, whose · extra details'),('conversations','Developing Conversations','Agreeing using synonyms','Synonyms · question tags · your replies'),('practice','Conversation Practice','I’ll show you round','Roleplay · speaking timer · voice message')]
    cs=''.join(f'<a class="li-card" href="2a-ill-show-you-round/student/{f}.html"><span class="li-num">{i}</span><div class="li-body"><div class="li-kind">{k}</div><div class="li-title">{t}</div><div class="li-meta">{m}</div></div><span class="li-arrow">→</span></a>' for i,(f,k,t,m) in enumerate(cards,1))
    soon=lambda l,d:f'<section class="lessons-index"><div class="li-head"><div class="li-label">{l}</div></div><div class="li-soon">{d} · coming soon</div></section>'
    js=re.search(r'<script>.*?</script>',o,re.S)[0].replace('outcomes-u1-opener-v1','outcomes-u2-opener-v1')
    head=o[:o.index('<style>')].replace('Unit 1','Unit 2').replace('Entertainment','Sightseeing')
    open(U2+'opener.html','w').write(head+st+f'''
</head>
<body>
<section class="hero"><div class="hero-inner"><article class="unit-card"><div class="unit-tag">2</div><div class="unit-content"><h1 class="unit-title">Sightseeing</h1><div class="unit-section-label">In this unit, you:</div><ul class="unit-outcomes"><li>show people round a town or city</li><li>discuss festivals and carnivals</li><li>talk about how your area might change</li></ul></div></article></div></section>
<main>
<header class="section-header"><div class="section-label">Speaking</div><h2 class="section-title">Tourists &amp; you</h2></header>
<div class="exercise"><div class="ex-header"><span class="ex-number">1</span><div class="ex-instruction">Think about these questions, then discuss them in the lesson.</div></div><div class="questions">{''.join(q(i,i,t) for i,t in enumerate(qs,1))}</div></div>
<div class="final-task" data-id="u2-task2"><div class="ex-header"><span class="ex-number">2</span><div class="ex-instruction">A friend is visiting your area for one day. Choose three places to go and one thing to do. Say why.</div></div><textarea class="final-task-input" aria-label="My plan" placeholder="1. &#10;2. &#10;3. "></textarea><div class="q-foot"><span>Bring this list to your lesson</span><span class="save-status">✓ Saved</span></div></div>
<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2A · I’ll show you round</div><div class="li-sub">5 sections · work through them in order or jump straight in</div></div><div class="li-grid">{cs}</div></section>
{soon('Lesson 2B · A carnival atmosphere','Festivals and carnivals')}{soon('Lesson 2C · A welcome change','Talking about the future')}
</main>
<nav class="nav-foot"><a class="btn btn-ghost" href="../../course-book.html">← All units</a><a class="btn btn-primary" href="2a-ill-show-you-round/student/vocabulary.html">Start Lesson 2A →</a></nav>
{js}
</body>
</html>
''')
vocab();listening();conv();practice();script();tb();opener()
# grammar: real links instead of "coming soon"
g=G
g=g.replace('<span class="btn btn-ghost btn-soon" aria-disabled="true">← Listening · coming soon</span>','<a class="btn btn-ghost" href="listening.html">← Listening</a>')
g=g.replace('<span class="btn btn-ghost btn-soon" aria-disabled="true">Developing Conversations · coming soon →</span>','<a class="btn btn-primary" href="conversations.html">Continue to Developing Conversations →</a>')
g=g.replace('<a href="../../../../course-book.html">Unit 2 · Sightseeing</a>','<a href="../../../../course-book.html">Course Book</a>\n    <span class="crumb-sep">›</span>\n    <a href="../../opener.html">Unit 2 · Sightseeing</a>')
g=re.sub(r'\n+\.btn-soon,\.btn-soon:hover\{[^}]*\}','',g)
open(L+'student/grammar.html','w').write(g)
open(L+'audio/README.txt','w').write('Put the recording here as 2a_port_ellis.mp3. The script is in ../teacher/listening-script.html.\n')
