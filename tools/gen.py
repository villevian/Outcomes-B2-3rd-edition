import re,os,html,random,glob
from tbk import *
import tbk,pics
ROOT='/home/claude/outcomes-b2-3rd-edition/';R=ROOT+'units/'
raw=open(R+'unit-02-sightseeing/2c-a-welcome-change/student/practice.html').read()
TICK=raw[raw.index('const ticks='):raw.rindex('</script>')]
im=open('images.py').read();PCSS=re.search(r"CSS='''(.*?)'''",im,re.S)[1]
XCSS=PCSS+'''
.bl{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;margin-bottom:10px}
.b1{background:#dbeafe;color:#1e40af}.b2{background:#d8f3ea;color:#0b5c43}.b3{background:#fff0b3;color:#6b4e00}.b4{background:#fde2cf;color:#8a3a0c}.b5{background:#f6dcea;color:#8b1e57}.b6{background:#e7ddfb;color:#5a2ca0}
.flips{display:grid;grid-template-columns:1fr 1fr;gap:10px}.flip{min-height:74px;text-align:left;font:inherit;font-size:14.5px;line-height:1.4;background:#fafaf7;border:1px solid var(--line);border-left:4px solid var(--yellow);padding:12px 14px;cursor:pointer}.flip[aria-pressed=true]{background:#fff4cc;font-weight:700}.flip small{display:block;color:#6b6b6b;font-weight:400;font-size:11.5px;margin-top:4px}
.opinion{font-size:19px;font-weight:700;line-height:1.4;border-left:4px solid #c23b7e;padding:8px 16px;margin:4px 0 12px}
.frames{padding-left:20px;margin:0 0 12px}.frames li{margin:4px 0}
.reading article{background:#fff;border:1px solid var(--line);border-top:4px solid var(--yellow);padding:18px 20px}.reading h2{font-size:19px;margin-bottom:8px}.reading p{font-size:15.5px;line-height:1.7;margin-bottom:12px}
.convs{padding:0;list-style:none}.convs li{background:#fafaf7;padding:11px 14px;margin-bottom:8px;line-height:1.5}
#go,#reset{white-space:nowrap}.work-area-left .timer-panel{margin-top:16px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}.work-area-left .timer-info{display:none}
@media(max-width:560px){.flips{grid-template-columns:1fr}}
'''
def cred(k):
    p=pics.P[k];return f'<a href="https://commons.wikimedia.org/wiki/File:{p["file"]}" target="_blank" rel="noopener">{p["name"]}</a> · {p["author"]}, {p["lic"]}'
def img(k,w): return f'<img src="{pics.url(k,w)}" alt="{html.escape(pics.P[k]["alt"])}" loading="lazy" onerror="this.onerror=null;this.src=\'{pics.url(k,500)}\'">'
band=lambda k,t:f'<div class="photo-band"><div class="photo-band-inner">{img(k,1280)}<div class="photo-caption">{t}</div></div><p class="pic-credit">{cred(k)}</p></div>'
one=lambda k,t:f'<figure class="pic">{img(k,500)}<figcaption>{t}<br><span>{cred(k)}</span></figcaption></figure>'
EXTRA={'3A':['torch','pegs','cork','tap'],'5A':['climb','knit','run','para'],'6A':['hostel','tents','hotel','van'],'7A':['fog','hail','flood','light'],'7B':['fox','hedge','racc','bees'],'7C':['sunf','bonsai','veg','hamm'],'8A':['graf','cams','cells','atm'],'10A':['ball','cake','wed','hamm'],'11C':['bikel','jam','van','back'],'14B':['pig','atm','lott','stall'],'15A':['bors','varen','wok','ramen'],'15C':['street','veg','waste','stall'],'16C':['bulb','proto','phone','clock']}
STRIPQ={'3A':'Say what each thing is for. Then find a second, unusual use.','5A':'Which one would you try? Which one never?','6A':'Where would you like to stay? Use two adjectives for each place.','7A':'Tell one sentence of a story for each picture.','7B':'Give each picture a headline.','7C':'Which picture is most like you today? Why?','8A':'What could the story behind each picture be?','10A':'Which celebration is most like you?','11C':'What is good and what is bad about each way to travel?','14B':'Which of these teaches people most about money?','15A':'Describe the taste without saying the name. Your teacher guesses.','15C':'What is the healthiest here, and what would you choose?','16C':'Which invention changed people’s lives the most?'}
strip=lambda c:f'<p class="pic-q">{STRIPQ[c]}</p><div class="pic-strip">'+''.join(f'<figure class="pic"><b>{"ABCD"[i]}</b>{img(k,500)}<figcaption><span>{cred(k)}</span></figcaption></figure>' for i,k in enumerate(EXTRA[c]))+'</div>'
# ---- data
D={};cur=None
for l in (open('d1.txt').read()+open('d2.txt').read()).splitlines():
    if not l.strip(): continue
    p=l.split('|')
    if l[0]=='@': cur=D[p[0][1:]]=dict(pic=p[1],cap=p[2])
    elif p[0]=='V': cur['V']=[x.split('=',1) for x in p[1].split(';')];assert len(cur['V'])==8,p
    elif p[0]=='G': cur['G']=p[1].split(';');assert len(cur['G'])==6,p
    elif p[0]=='L': cur['L']=(p[1],p[2].split(';'))
    elif p[0]=='R':
        tf=[]
        for x in p[3].split(';'):
            a,b=x.rsplit('=',1);t,w=b.split(':',1);tf.append((a,dict(T='True',F='False',N='Not given')[t],w))
        assert len(tf)==5;cur['R']=(p[1],p[2].split('¶'),tf)
    elif p[0]=='GR': cur['GR']=(p[1],p[2],p[3].split(';'),p[4].split(';'));assert len(cur['GR'][3])==5,p
    elif p[0]=='C': cur['C']=(p[1],[x.split('=>') for x in p[2].split(';')]);assert all(len(x)==2 for x in cur['C'][1]),p
    elif p[0] in 'UA': cur[p[0]]=[x.split('=>') for x in p[1].split(';')];assert all(len(x)==2 for x in cur[p[0]]),p
    elif p[0] in('N','E','TIP'): cur[p[0]]=p[1]
    elif p[0]=='K': cur['K']=(p[1],p[2].split(';'),p[3])
    else: raise SystemExit(l[:60])
assert len(D)==42 and all(('L' in d)!=('R' in d) for d in D.values())
SK={};U={}
for l in open('skel_data.txt'):
    p=l.rstrip('\n').split('|')
    if re.match(r'\d+[A-C]$',p[0]): c=p[0];SK[c]=dict(title=p[1].replace("'",'’'),out=p[2].replace("'",'’'))
    elif p[0]=='start': SK[c]['start']=[x.replace("'",'’') for x in p[1].split(';')]
    elif p[0]=='vocab': SK[c]['vt']=p[1].replace("'",'’')
cb=open(ROOT+'course-book.html').read()
for m in re.finditer(r'href="units/(unit-(\d\d)-[^/]+)/opener.html" aria-label="Open Unit \d+ ([^"]+)"',cb):U[int(m[2])]=(m[1],html.unescape(m[3]))
slug=lambda c,t:c.lower()+'-'+re.sub(r'[^a-z0-9]+','-',t.lower().replace("’",'')).strip('-')
VT={'3B':'Keeping and throwing away','5B':'Winning and losing','6B':'Common idioms','7B':'Animals in the news','9B':'Changes at work','10B':'Embarrassing moments','11B':'Recommending books and films','12B':'Humour','13B':'Looking after yourself','14B':'Attitudes to money','16B':'Success in business'}
cap1=lambda s:s[0].upper()+s[1:]
def gaps(s,i,mode):
    n=[0]
    def f(m):
        n[0]+=1
        return k(m[1]) if mode=='tb' else f'<strong>{m[1]}</strong>' if mode=='ans' else gap(f'g{i}_{n[0]}',m[1])
    return re.sub(r'\{([^}]+)\}',f,s)
def choose(s,i,mode):
    def f(m):
        r,w=m[1].split('/');o=[r,w];random.Random(s).shuffle(o)
        return k(r) if mode=='tb' else f'<strong>{r}</strong>' if mode=='ans' else pick(f'c{i}',r,o,f'Gap {i}')
    return re.sub(r'\{([^}]+/[^}]+)\}',f,s)
def lesson(c):
    d=D[c];sk=SK[c];n=int(c[:-1]);ud,ut=U[n];folder=f'{ud}/{slug(c,sk["title"])}'
    assert os.path.isdir(R+folder),folder
    vt=VT.get(c) or sk.get('vt') or 'Useful phrases'
    if vt=='How’s the business doing?': pass
    has='GR' in d or 'C' in d
    inp=('reading','Reading') if 'R' in d else ('listening','Listening')
    S=[('vocabulary','Vocabulary'),inp]+([('grammar','Grammar' if 'GR' in d else 'Developing Conversations')] if has else [])+[('speaking','Speaking')]
    gt=d['GR'][0] if 'GR' in d else d['C'][0] if 'C' in d else ''
    outs=[f'learn eight phrases: {vt[0].lower()+vt[1:]}' if not vt.startswith('How') else 'learn eight phrases for business','read a story and find details' if 'R' in d else 'listen for the main idea and useful phrases']+([('practise: '+gt)] if has else [])+[sk['out']]
    tbk.L=R+folder+'/';tbk.OUT=outs;tbk.SECT=S;os.makedirs(tbk.L+'student',exist_ok=True)
    tbk.PANEL='<section class="vocab-toggle-wrap"><button class="vocab-toggle-btn" id="vocabToggleBtn" type="button" aria-expanded="false" aria-controls="vocabTogglePanel"><span class="vt-icon">📖</span><span class="vt-label">Key vocabulary for this lesson</span><span class="vt-count">8 phrases</span><span class="vt-arrow">▾</span></button><div class="vocab-toggle-panel" id="vocabTogglePanel" hidden>'+''.join('<div><div class="vt-list">'+''.join(f'<div class="vt-item"><span class="vt-word">{a}</span> <span class="vt-gloss">{b}</span></div>' for a,b in d['V'][q:q+4])+'</div></div>' for q in(0,4))+'</div></section>'
    def fin(p):
        recode(p,c,n,ut);s=open(p).read()
        s=s.replace('← Unit 2<',f'← Unit {n}<').replace('back to Unit 2 ↑',f'back to Unit {n} ↑');open(p,'w').write(s)
    def pg(i,*a):
        f=S[i][0];page(f'student/{f}.html',*a,foot(i),JS%f+(TICK if f=='speaking' else ''),[i],S[i][1],XCSS);fin(tbk.L+f'student/{f}.html')
    ms=sorted(b for _,b in d['V'])
    # 1 vocabulary
    bank=sorted({' … '.join(re.findall(r'\{([^}]+)\}',s)) for s in d['G']},key=str.lower)
    left=band_left=lead('Lead-in','Talk about it',4,d['cap'],sk['start'],'n0','My ideas').replace('<section class="leadin">','<section class="leadin" id="s0">')+chips('Word bank · Exercise 2',bank)
    r=card(1,'Match the phrases with their meanings',5,ex([f'<label for="a{i}">{a}</label> '+pick(f'a{i}',b,ms,a) for i,(a,b) in enumerate(d['V'],1)],[f'<b>{a}</b>: {b}' for a,b in d['V']],cls='match'))
    r+=card(2,'Complete the sentences',5,ex([gaps(s,i,'q') for i,s in enumerate(d['G'],1)],[gaps(s,i,'ans') for i,s in enumerate(d['G'],1)]))
    if c in EXTRA: r+=card(3,'Look and talk',3,strip(c))
    pg(0,'Vocabulary',vt,'Section 1 · Vocabulary','Eight phrases you can use today',left,r)
    p=tbk.L+'student/vocabulary.html';s=open(p).read().replace('<main>',band(d['pic'],d['cap'])+'<main>',1);open(p,'w').write(s)
    # 2 input
    if 'R' in d:
        t,ps,tf=d['R'];fr=[a for a,_ in d['V']]
        left=f'<section class="reading"><article><h2>{t}</h2>'+''.join(f'<p>{x.strip()}</p>' for x in ps)+'</article></section>'
        r=card(1,'Read quickly',3,note('n1','What is the main idea? One sentence.'),'Two minutes. Don’t stop at new words.')
        r+=card(2,'True, false or not given?',6,ex([f'<label for="t{i}">{q}</label> '+pick(f't{i}',a,['True','False','Not given'],q) for i,(q,a,_) in enumerate(tf,1)],[f'<strong>{a}</strong>: {w}' for _,a,w in tf]),'<b>False</b>: the text says the opposite. <b>Not given</b>: the text says nothing about it.')
        r+=card(3,'Tell it again',4,note('n2','Five key words from the text'),'Write five key words. Cover the text and retell it in one minute. Use at least two <b>bold</b> phrases or phrases from Vocabulary.')
        pg(1,'Reading',t,'Section 2 · Reading','Read for the idea first, then for details',left,r)
    else:
        ctx,qs=d['L']
        left='<div class="player"><div class="player-info"><div class="player-track-no">'+f'Lesson {c}</div><div class="player-title">{sk["title"]}</div><div class="player-sub">🎧 Your teacher plays the recording in the lesson.</div></div></div>'+lead('Before you listen','Guess first',3,ctx,qs,'n1','My guesses').replace('<section class="leadin">','<section class="leadin" id="s0">')
        r=card(1,'First listening: the main idea',4,note('q1','Who is speaking, and to whom?')+note('q2','What is the problem or the topic?')+note('q3','How does it end?'),'Listen once. Key words only. Which of your guesses were right?')
        r+=card(2,'Second listening: catch the phrases',5,note('q4','Useful phrases I heard'),'Write down at least four phrases of three words or more. Listen for any phrases from Vocabulary, too.')
        r+=card(3,'Tell it again',4,note('q5','Key words for my retelling'),'Retell what you heard in one minute, as if to a friend who wasn’t there. Then say what <b>you</b> would do in that situation.')
        pg(1,'Listening',sk['title'],'Section 2 · Listening','Guess, listen, catch the phrases, retell',left,r)
    # 3 grammar / conversations
    gi=2
    if has:
        left='';r='';x=1
        if 'GR' in d:
            t,rule,exs,ch=d['GR']
            left+=f'<div class="grammar-box"><div class="grammar-label">📘 {t}</div><p class="grammar-intro">{rule}</p><ol class="grammar-examples">'+''.join(f'<li>{e}</li>' for e in exs)+'</ol></div>'
            r+=card(x,'Choose the correct form',5,ex([choose(s,i,'q') for i,s in enumerate(ch,1)],[choose(s,i,'ans') for i,s in enumerate(ch,1)]));x+=1
            r+=card(x,'Make it yours',5,note('n1','My sentences'),'Look at sentences a–d in the box. Change each one so that it is true for you. Say it first, then write it.');x+=1
        if 'C' in d:
            t,cs=d['C']
            r+=card(x,t,4,'<div class="ex"><ul class="convs">'+''.join(f'<li>{a}</li>' for a,_ in cs)+'</ul><div class="btns"><button class="reveal-btn" data-reveal type="button">Show possible replies</button></div><div class="answers" hidden><div class="answers-head">Possible replies</div><ol class="answers-list">'+''.join(f'<li>{b}</li>' for _,b in cs)+'</ol></div></div>','Your teacher says each line. React in two seconds. Then look at the possible replies and try again.')
        if not left: left=one(d['pic'],d['cap'])
        pg(gi,S[gi][1],gt,f'Section 3 · {S[gi][1]}','Short, clear and ready to use',left,r)
    # 4 speaking: Bloom ladder
    si=len(S)-1;task,roles,model=d['K']
    B=['Remember','Understand','Apply','Analyse','Evaluate','Create'];bl=lambda i:f'<span class="bl b{i}">{B[i-1]}</span>'
    left='<section class="use" id="goal"><h2 class="use-h">🎯 Phrases to use today</h2><div class="use-s">Tick a phrase each time you say it. Aim for five.</div><div id="ticks">'+''.join(f'<label class="tick"><input id="t{i}" type="checkbox" data-save><span>{a}</span></label>' for i,(a,_) in enumerate(d['V'],1))+'</div><p id="count" role="status"></p></section>'
    left+='<div class="timer-panel"><div class="timer-display" id="time" role="timer">3:00</div><div class="timer-info"><div class="timer-label">Speaking timer</div></div><div class="timer-controls"><button class="tbtn" id="go" type="button">Start timer</button><button class="tbtn tbtn-sec" id="reset" type="button">Reset timer</button></div></div>'
    qa=lambda q,lab,cls='':'<div class="ex"><ol class="sent-list">'+''.join(f'<li>{a}</li>' for a,_ in q)+f'</ol><div class="btns"><button class="reveal-btn" data-reveal type="button">{lab}</button></div><div class="answers" hidden><div class="answers-head">Possible answers</div><ol class="answers-list">'+''.join(f'<li>{b}</li>' for _,b in q)+'</ol></div></div>'
    r=card(1,'Say the phrase',3,bl(1)+'<div class="flips">'+''.join(f'<button type="button" class="flip" aria-pressed="false" data-b="{html.escape(a)}">{b}<small>say it, then tap</small></button>' for a,b in d['V'])+'</div>','Read the meaning, say the phrase aloud and tap to check. Do it twice. The second time, be faster.')
    r+=card(2,'Explain it',3,bl(2)+qa(d['U'],'Show possible answers'),'Answer in your own words. No translation.')
    r+=card(3,'What would you say?',5,bl(3)+qa(d['A'],'Show possible answers'),'React to each situation at once. Use a phrase from the list.')
    r+=card(4,'Compare and sort',4,bl(4)+note('n4','My notes'),d['N'])
    r+=card(5,'Take a position',4,bl(5)+f'<p class="opinion">{d["E"]}</p><ul class="frames"><li>I agree up to a point, but …</li><li>It depends on …</li><li>The main reason is …, for example, …</li></ul>'+note('n5','My arguments'),'How far do you agree? Give two reasons and one example. Then answer your teacher’s “but”.')
    r+=card(6,'Create and perform',9,bl(6)+note('n6','My plan: key words only'),task+' Plan for two minutes, then speak for two or three. Do it again and make it better.')
    pg(si,'Speaking',sk['title'],f'Section {si+1} · Speaking','Six steps: from remembering a phrase to using it freely',left,r)
    p=tbk.L+'student/speaking.html';s=open(p).read()
    s=s.replace('</script>\n</body>','document.querySelectorAll(".flip").forEach(b=>{const a=b.innerHTML;b.onclick=()=>{const on=b.getAttribute("aria-pressed")!=="true";b.setAttribute("aria-pressed",String(on));if(on)b.textContent=b.dataset.b;else b.innerHTML=a}});\n</script>\n</body>');open(p,'w').write(s)
    # teacher's book
    v=d['V'];z=list(D).index(c)
    pk=lambda *o:o[z%len(o)]
    q0=sk['start'];lines=lambda xs:'\n'.join(xs)
    T=[]
    T.append(['Start','Hello and lead-in',4,'vocabulary.html#s0',f'<p class="ex-intro">🖼 {d["cap"]}</p>'+fill(q0),lines([
      'T:'+pk('Hello! How are you today? What’s new since our last lesson?','Hi! Good to see you. What was the best moment of your week?','Hello! How’s your day going? Tell me one good thing about it.'),
      f'T:Look at the picture. {d["cap"]}','S:(two or three sentences)',
      f'T:{q0[0]}','S:…','T:Why? Give me an example.',
      f'T:By the end of the lesson you’ll be able to {sk["out"]}. We’ll start with eight phrases, and at the end you’ll use them on your own.',
      'N:Note one idea the student expresses in a long way. One of today’s phrases will probably replace it. Come back to it in Speaking.'])])
    a,b,e=v[z%8],v[(z+3)%8],v[(z+5)%8]
    T.append(['Vocabulary 1','Match the phrases',5,'vocabulary.html#s1',fill([f'<b>{x}</b>: {k(y)}' for x,y in v]),lines([
      'T:'+pk('Eight phrases. Do the ones you know first, then guess the rest.','Read all eight aloud. Which three do you already know? Start there.','Match them in two minutes. If you aren’t sure, look at the words you do know inside the phrase.'),
      f'T:Which phrase means “{a[1]}”?',f'S:{cap1(a[0])}.',f'T:And “{b[1]}”?',f'S:{cap1(b[0])}.',f'T:Give me an example with “{e[0]}” from your own life.','S:…',
      'N:<b>If the student is stuck,</b> describe a situation, not a definition. Don’t translate.',
      'N:Say each phrase as one piece, with the stress on the important word. The student repeats twice.'])])
    g1=d['G'][0];g2=d['G'][3]
    T.append(['Vocabulary 2','Complete the sentences',5,'vocabulary.html#s2',fill([gaps(s,i,'tb') for i,s in enumerate(d['G'],1)]),lines([
      'T:Read each sentence to the end before you choose. The help is usually in the other half.',
      f'T:Number 1. What’s the situation here?','S:(explains it in simple words)','T:So which phrase fits?',f'S:{re.sub(r"[{}]","",g1)}',
      f'T:Number 4. Say it again, but about yourself or someone you know.','S:…',
      'N:<b>If a gap is wrong,</b> read the sentence aloud with the student’s word and ask: “Does it make sense?” Check the form, too: tense and ending.'])])
    if c in EXTRA: T.append(['Vocabulary 3','Look and talk',3,'vocabulary.html#s3',f'<p class="ex-intro">🖼 {STRIPQ[c]} {k("Open answers.")}</p>'+fill([pics.P[x]['alt'] for x in EXTRA[c]]),f'T:{STRIPQ[c]}\nS:…\nT:Can you use one of our phrases for picture B?\nN:One minute per picture at most. Any phrase from the list is a win.'])
    if 'R' in d:
        t,ps,tf=d['R']
        T.append(['Reading 1–2','Main idea, then details',9,'reading.html#s1',f'<p class="ex-intro">Text: <b>{t}</b></p>'+fill([f'{q} {k(a)}: {w}' for q,a,w in tf]),lines([
          f'T:The title is “{t}”. What do you think it’s about?','S:…','T:You’ve got two minutes. Don’t stop at new words. Then tell me the main idea in one sentence.','S:It’s about…',
          f'T:Now sentence 1: “{tf[0][0]}” Find the place in the text. Read me the words.',f'S:{tf[0][1]}, because {tf[0][2]}.',
          f'T:And number {next(i for i,x in enumerate(tf,1) if x[1]=="Not given")}? Does the text say the opposite, or does it say nothing?','S:Nothing. Not given.',
          'N:Ask for proof every time: “Show me the line.” The answer without the line doesn’t count.'])])
        T.append(['Reading 3','Tell it again',4,'reading.html#s3',f'<p class="ex-intro">{k("Five key words")}, text covered, one minute.</p>','T:Write five key words and cover the text. Tell me the story as if I hadn’t read it.\nS:(retells)\nT:What was the best detail? What would you have done?\nN:Ask questions only when the student stops. Count the phrases from the list and say the number at the end.'])
    else:
        ctx,qs=d['L']
        T.append(['Listening 1–2','Main idea, then phrases',9,'listening.html#s1',f'<p class="ex-intro">{ctx} Use the coursebook recording for lesson {c}. The answers are in the official Teacher’s Book.</p>'+fill(qs),lines([
          f'T:{ctx} Before we listen: {qs[0][0].lower()+qs[0][1:]}','S:Maybe…','T:Listen once. Who’s speaking, what’s the topic, and how does it end?','S:…','T:Which of your guesses were right?',
          'T:Now listen again and catch at least four phrases of three words or more.','S:(reads the phrases)','T:Say this one with the same rhythm as in the recording.',
          'N:<b>If the student hears only separate words,</b> stop after one sentence, ask how many words there were and play it again.'])])
        T.append(['Listening 3','Tell it again',4,'listening.html#s3',f'<p class="ex-intro">{k("One minute, own words.")}</p>','T:A friend wasn’t here. Tell her in one minute what happened.\nS:(retells)\nT:And what would you do in that situation?\nN:Say back one sentence with a better phrase from the list. The student repeats it and goes on.'])
    x=1
    if 'GR' in d:
        t,rule,exs,ch=d['GR'];r1=re.search(r'\{([^/]+)/([^}]+)\}',ch[0])
        T.append(['Grammar 1',t,7,'grammar.html#s1',f'<div class="grammar-box"><p class="grammar-intro">{rule}</p><ol class="grammar-examples">'+''.join(f'<li>{q}</li>' for q in exs)+'</ol></div>'+fill([choose(s,i,'tb') for i,s in enumerate(ch,1)]),lines([
          f'T:Look at sentence a: “{exs[0]}” What does it tell us?','S:…',f'T:And sentence b: “{exs[1]}” What’s different?','S:…','T:So what’s the rule? Say it in your own words. Then check the box.',
          f'T:Now the first one. “{r1[1]}” or “{r1[2]}”? Why?',f'S:“{r1[1]}”, because…','N:'+d['TIP']])])
        T.append(['Grammar 2','Make it yours',4,'grammar.html#s2',f'<p class="ex-intro">{k("Open answers.")} Each sentence from the box, changed so that it’s true for the student.</p>',f'T:Take sentence a: “{exs[0]}” Change it so that it’s true for you. Say it, don’t write it yet.\nS:…\nT:Really? Tell me more.\nN:React to the meaning first and correct the form second. A real question after each sentence turns an exercise into a conversation.']);x=3
    if 'C' in d:
        t,cs=d['C']
        T.append(['Conversations',t,4,f'grammar.html#s{x}',fill([f'{q} – {k(w)}' for q,w in cs]),lines([f'T:I’ll say a line. React in two seconds. Ready? “{cs[0][0]}”',f'S:{cs[0][1]}',f'T:Good. “{cs[1][0]}”',f'S:{cs[1][1]}','T:Now you say the lines, and I’ll react. Then we’ll do it again without looking.','N:Speed and intonation matter more than grammar here. Do two quick rounds.']+(['N:'+d['TIP']] if 'GR' not in d else []))])
    um=d['U'];ap=d['A']
    T.append(['Speaking 1–2','Remember and understand',5,'speaking.html#s1',f'<p class="ex-intro"><b>Remember:</b> meaning → phrase, twice.</p>'+fill([f'{q} {k(w)}' for q,w in um]),lines([
      'T:First step: read the meaning, say the phrase, tap the card. Once slowly, once fast.',f'T:I’ll help: “{v[0][1]}”.',f'S:{cap1(v[0][0])}!',f'T:Now explain. {um[0][0]}',f'S:{um[0][1]}',f'T:{um[1][0]}',f'S:{um[1][1]}',
      'N:<b>Why this step:</b> the student can’t use a phrase freely until it comes to mind in two seconds. Put the cards that were slow aside and come back to them before Create.'])])
    T.append(['Speaking 3','Apply: what would you say?',4,'speaking.html#s3',fill([f'{q} {k(w)}' for q,w in ap]),lines(sum([[f'T:{q}',f'S:{w}'] for q,w in ap[:2]],[])+['T:Good. Now I’m the other person. Say it to me, and I’ll answer.','N:<b>If there’s silence,</b> give the first two words of the phrase. Any natural answer is right, not only the model.'])])
    T.append(['Speaking 4–5','Analyse and evaluate',5,'speaking.html#s4',f'<p class="ex-intro"><b>Analyse:</b> {d["N"]}</p><p class="ex-intro"><b>Evaluate:</b> “{d["E"]}” {k("Open answers: two reasons and an example.")}</p>',lines([
      f'T:{d["N"]}','S:…','T:What was the hardest to decide? Why?',f'T:Now an opinion: “{d["E"]}” How far do you agree?','S:I agree up to a point, but…','T:I see it differently. Convince me.',
      'N:Always take the other side, even when you agree. The second argument is where the new language appears.',
      f'N:<b>Short of time?</b> Do only one of the two.'])])
    T.append(['Speaking 6','Create and perform',8,'speaking.html#s6',f'<p class="ex-intro">{task}</p><p class="ex-intro">{k("Model:")} {model}</p>',lines([
      f'T:{task}','T:Two minutes to plan. Key words only. Which five phrases will you use?','S:(speaks for two or three minutes)']+[f'T:{q}' for q in roles]+['S:…','T:That was good. Now do it again in ninety seconds. Use the phrases you haven’t ticked.',
      'N:Don’t interrupt. Write down two strong sentences and two to improve.','N:<b>If the student has no ideas,</b> read the first two sentences of the model and let the student continue.'])])
    T.append(['Finish','Feedback and goodbye',4,'','',lines([
      'T:'+pk('My favourite sentence today was: “…”. Write it down.','You said this really well: “…”. Keep it.','I loved how you said: “…”. That’s yours now.'),
      'T:Look at this sentence. How could we make it better?','S:…','T:Say the whole sentence again.',f'T:How many phrases did you tick? Which one will you use this week, and where?','S:…',
      'T:For next time, record a voice message, about a minute: do the last task again for a friend. Use five phrases.','T:Thank you, that was a great lesson. See you next time. Bye!'])])
    extra=[]
    for nm in ['Grammar 2','Vocabulary 3','Reading 3','Listening 3']:
        if sum(t[2] for t in T)<=63: break
        for t in T:
            if t[0]==nm: T.remove(t);extra.append(t);break
    if extra: T[-1][5]+='\nN:<b>Extra or homework:</b> '+', '.join(f'<a href="../student/{t[3]}">{t[0]} · {t[1]}</a>' for t in extra)+'.'
    tot=sum(t[2] for t in T);diff=60-tot
    order=['Speaking 6','Speaking 3','Start','Finish','Speaking 4–5','Vocabulary 1','Listening 1–2','Reading 1–2','Grammar 1','Vocabulary 2'];j=0
    lim=dict(zip(order,[14,7,5,5,8,6,12,12,9,6]));mn=dict(zip(order,[7,3,3,3,4,4,7,7,6,4]))
    names={t[0]:t for t in T}
    while diff:
        nm=order[j%len(order)];j+=1
        if nm not in names or j>400: 
            assert j<=400,(c,tot);continue
        t=names[nm]
        if diff>0 and t[2]<lim[nm]: t[2]+=1;diff-=1
        elif diff<0 and t[2]>mn[nm]: t[2]-=1;diff+=1
    book(folder,c,n,ut,sk['title'],outs,[tuple(t) for t in T],'vocabulary.html');fin(tbk.L+'teacher/lesson-plan.html')
    q=tbk.L+'student/lesson.html'
    if os.path.exists(q): os.remove(q)
    desc=dict(vocabulary=vt,reading=d['R'][0] if 'R' in d else '',listening='Guess, listen, retell',grammar=gt,speaking='Six steps to free speaking')
    return n,f'<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson {c} · {sk["title"]}</div></div><div class="li-grid">'+''.join(f'<a class="li-card" href="{slug(c,sk["title"])}/student/{f}.html"><span class="li-num">{i}</span><div class="li-body"><div class="li-kind">{a}</div><div class="li-title">{desc[f]}</div></div><span class="li-arrow">→</span></a>' for i,(f,a) in enumerate(S,1))+'</div></section>'
if __name__=='__main__':
    idx={}
    for c in D:
        n,h=lesson(c);idx.setdefault(n,[]).append(h)
    HERO={3:'torch',4:'riga',5:'climb',6:'hotel',7:'fog',8:'cams',9:'cowork',10:'ball',11:'jam',12:'tea',13:'hara',14:'pig',15:'wok',16:'stall'}
    for n,hs in idx.items():
        p=R+U[n][0]+'/opener.html';s=open(p).read()
        s=re.sub(r'<!--L-->.*?<!--/L-->|<section class="lessons-index"><div class="li-head"><div class="li-label">Lessons</div>.*?</section>',lambda m:'<!--L-->'+''.join(hs)+'<!--/L-->',s,count=1,flags=re.S)
        s=re.sub(r'student/lesson\.html','student/vocabulary.html',s)
        s=re.sub(r'/\*pic\*/.*?/\*endpic\*/\n?','',s,flags=re.S).replace('</style>',f'''/*pic*/
.hero{{height:min(70vh,560px);min-height:440px;background:#e9e4d8 url("{pics.url(HERO[n],1280)}") center/cover no-repeat}}.hero-inner{{height:100%;align-items:flex-end}}.hero-caption{{box-shadow:none}}
@media(max-width:800px){{.hero{{height:auto;min-height:460px}}.hero-inner{{justify-content:flex-end;min-height:460px}}.hero-caption{{display:none}}}}
/*endpic*/
</style>''',1)
        s=re.sub(r'<div class="hero-caption">.*?</div>(?=</section>)','',s,flags=re.S).replace('</article></div></section>',f'</article></div><div class="hero-caption">{cred(HERO[n])}</div></section>',1);open(p,'w').write(s)
    # list of Teacher's Books
    rows=''
    for n in range(1,17):
        ls=''
        for p in sorted(glob.glob(R+U[n][0]+'/*/teacher/lesson-plan.html')):
            f=p[len(ROOT):];c=f.split('/')[2].split('-')[0].upper();t=re.search(r'<h1 class="lesson-title">(.*?)</h1>',open(p).read(),re.S)
            ls+=f'<li><a href="{f}"><b>{c}</b> {re.sub("<[^>]+>","",t[1]).strip() if t else ""}</a></li>'
        rows+=f'<section><h2>{n}. {U[n][1]}</h2><ul>{ls}</ul></section>'
    open(ROOT+'teacher.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Teacher’s Books · Outcomes B2</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>body{{font-family:Inter,sans-serif;background:#faf9f6;color:#1a1a1a;margin:0;padding:40px 24px;line-height:1.5}}main{{max-width:1100px;margin:auto}}h1{{font-size:34px;margin:0 0 6px}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:26px}}section{{background:#fff;border:1px solid #e8e8e8;border-top:4px solid #F2B900;padding:16px 20px}}h2{{font-size:18px;margin:0 0 8px}}ul{{list-style:none;padding:0;margin:0}}li a{{display:block;padding:9px 0;color:inherit}}</style></head>
<body><main><a href="course-book.html">← Course Book</a><h1>Teacher’s Books</h1><p>60 minutes each: exercises with answers, a full script and a link to every exercise.</p><div class="g">{rows}</div></main></body></html>''')
    if 'href="teacher.html"' not in cb:
        open(ROOT+'course-book.html','w').write(cb.replace('<a class="btn" href="tests/index.html">','<a class="btn" href="teacher.html">Teacher’s Books →</a>\n  <a class="btn" href="tests/index.html">',1))
    print(len(D),'lessons')
