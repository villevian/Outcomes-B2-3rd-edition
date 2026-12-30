from tbk import *
import tbk
F='unit-02-sightseeing/2c-a-welcome-change';A2=R+'unit-02-sightseeing/2a-ill-show-you-round/'
tbk.L=R+F+'/'
for d in('student','teacher','audio'): os.makedirs(tbk.L+d,exist_ok=True)
tbk.OUT=['understand five people talking about change','choose the right form to talk about the future','use due to, likely to and bound to','present and defend a plan for your area']
tbk.SECT=[('listening','Listening'),('grammar','Grammar'),('practice','Speaking Task')];tbk.PANEL=''
J=JS.split('const vb=')[0]
def fix(p): recode(p,'2C',2,'Sightseeing')
def pg(f,*a): page(f'student/{f}.html',*a);fix(tbk.L+f'student/{f}.html')
V=[('Rosa, café owner',"The new ferry line is due to open on the first of June, and I can't wait. I've just ordered ten more tables for the terrace. The locals say I'm mad, but think about it: four boats a day, two hundred hungry people on each one. Business is bound to pick up. My only problem is that I still haven't found a second cook."),
('Glen, neighbour',"It starts at about six in the morning. Little wheels on old stones: trrr, trrr, trrr. Half the flats on my street are holiday lets now, and I don't know my neighbours any more. How could I? They change every three days. The landlord says my rent is likely to go up again in the autumn. I was born on this street, but I'm not sure I'll be able to stay."),
('Councillor Webb',"Good evening, everyone, and thank you for coming. As you know, from next spring there will be no cars in the old town. Work on the new square is due to begin in March. Some shop owners are worried, and I understand that. But look at other cities that have done it: people walk more, and they stop and buy more. We're going to plant sixty trees, too."),
('Priya, student',"I'm working at the bike hire place this summer. It's brilliant: I'm outside all day and I meet people from everywhere. The only thing is, they never look at the map. Yesterday a couple cycled up Laurel Heights by mistake. They came back three hours later, completely red, and asked for a taxi. When I finish my degree, I'm going to start my own tours. Flat ones."),
('Omar, fisherman',"My father sold fish on that dock, and his father did, too. Now they want to build a hotel there. They say it'll create two hundred jobs. Maybe it will. But who wants to look at an empty dock from a hotel window? We're meeting the owners on Friday. I'm going to tell them: keep the market, and your guests will love you for it.")]
PM=[('is worried about losing a home',2),('wants two things to exist side by side',5),('expects to earn more soon',1),('is explaining an official plan',3),('has found an idea for a future business',4)]
DT=[('When does the ferry line open?','On the first of June.'),('What wakes Glen up?','The wheels of tourists’ suitcases on the old stones.'),('What does the councillor say about people in car-free cities?','They walk more, and they stop and buy more.'),('What mistake did the couple on bikes make?','They cycled up the hill, Laurel Heights.'),('What will Omar ask the hotel owners to do?','Keep the fish market.')]
nm=[v[0].split(',')[0] for v in V]
def listening():
    pl='''<div class="player" id="player"><div class="player-info"><div class="player-track-no">Track 2C · Ex 1–2</div><div class="player-title">Five voices from Port Ellis</div>
<div class="player-sub" id="noaudio">🎧 The recording is being made in Google AI Studio. Until it is here, your teacher reads the five texts to you.</div></div>
<audio id="talk" controls preload="metadata" hidden></audio></div>'''
    r=pl+card(1,'Who is it?',6,ex([f'<label for="o{i}">This person {w}.</label> '+pick(f'o{i}',nm[n-1],nm,w) for i,(w,n) in enumerate(PM,1)],[f'<strong>{V[n-1][0]}</strong>: {w}' for w,n in PM]),'You will hear '+', '.join(nm[:-1])+' and '+nm[-1]+', in this order.')
    r+=card(2,'Listen again and answer',7,'<div class="ex">'+''.join(note(f'q{i}',q) for i,(q,_) in enumerate(DT,1))+'<div class="btns"><button class="reveal-btn" data-reveal type="button">Reveal answers</button></div><div class="answers" hidden><div class="answers-head">Answers</div><ol class="answers-list">'+''.join(f'<li>{a}</li>' for _,a in DT)+'</ol></div></div>','Key words only.')
    r+=card(3,'Your view',5,'<ol class="sent-list"><li>Who do you agree with most?</li><li>Who should be more flexible, Omar or the hotel?</li><li>What would these five people say about your town?</li></ol>'+note('n2','My notes'))
    pg('listening','Listening','Five voices from Port Ellis','Section 1 · Listening','The city from lesson 2A is changing. Not everybody is happy.',lead('Before you listen','Good or bad news?',4,'Port Ellis is becoming popular with tourists.',['Who in the city will be pleased?','Who will not? Why?','What has changed in your area in the last five years?'],'n1','My ideas'),r,foot(0),J%'listening'+'''// The player appears by itself once the recording is in the lesson folder: audio/2c_port_ellis_voices.mp3
const talk=document.getElementById("talk");
talk.addEventListener("loadedmetadata",()=>{talk.hidden=false;document.getElementById("noaudio").hidden=true});
talk.src="../audio/2c_port_ellis_voices.mp3";
''',[0],'Listening')
EX=['The ferry line is <strong>due to</strong> open on the first of June.','My rent is <strong>likely to</strong> go up in the autumn.','Business is <strong>bound to</strong> pick up.','<strong>I’m going to</strong> start my own tours.','<strong>We’re meeting</strong> the owners on Friday.','<strong>It’ll</strong> create two hundred jobs.']
G1=[('It has a fixed time or date.','a'),('It is probable.','b'),('The speaker feels certain.','c'),('It is a plan or intention.','d'),('It is an arrangement with other people.','e'),('It is a prediction or opinion.','f')]
G1=[G1[j] for j in (2,4,0,5,1,3)]
G2=[('The museum is {} reopen at ten on 5 May.','due to',['due to','bound to']),('He never checks the map, so he’s {} get lost.','bound to',['due to','bound to']),('It’s cloudy, so it’s {} rain later, but I’m not sure.','likely to',['likely to','bound to']),('Don’t carry that alone! {} you.','I’ll help',['I’ll help','I’m helping']),('I can’t come on Thursday. {} my dentist at four.','I’m seeing',['I’ll see','I’m seeing']),('Look at that queue! We {} the start.','’re going to miss',['’re going to miss','’re missing'])]
G3=[('The work will finish in July. That’s the official date. (due)','The work','is due to finish|is due to be finished','in July.'),('I’m sure the locals will complain. (bound)','The locals','are bound to complain','.'),('Prices will probably rise. (likely)','Prices','are likely to rise','.'),('They probably won’t agree. (unlikely)','They','are unlikely to agree','.')]
def grammar():
    box='<div class="grammar-box"><div class="grammar-label">📘 Talking about the future</div><p class="grammar-intro">English has several ways to talk about the future. The form shows how you see it: as a plan, a timetable, a guess or something you’re sure about.</p><ol class="grammar-examples">'+''.join(f'<li>{x}</li>' for x in EX)+'</ol></div>'
    r=card(1,'Match the meanings with sentences a–f',5,ex([f'<label for="r{i}">{q}</label> '+pick(f'r{i}',a,'abcdef',q) for i,(q,a) in enumerate(G1,1)],[f'<strong>{a}</strong>' for _,a in G1]))
    r+=card(2,'Choose the best form',5,ex([q.format(pick(f'c{i}',a,o,f'Gap {i}')) for i,(q,a,o) in enumerate(G2,1)],[f'<strong>{a}</strong>' for _,a,_ in G2]))
    r+=card(3,'Say it in another way',5,ex([f'{q}<br>{b} {gap(f"g{i}",a)}{"" if e=="." else " "}{e}' for i,(q,b,a,e) in enumerate(G3,1)],[f'{b} <strong>{a.split("|")[0]}</strong>{"" if e=="." else " "}{e}' for _,b,a,e in G3]),'Use the word in brackets.')
    r+=card(4,'Your area, five years from now',6,note('n1','My sentences'),'Write four sentences. Use <b>due to</b>, <b>likely to</b>, <b>bound to</b> and <b>going to</b>.')
    pg('grammar','Grammar','Talking about the future','Section 2 · Grammar','Plans, timetables, guesses and things you’re sure about',box,r,foot(1),J%'grammar',[1,2],'Grammar')
OPT=['homes people can afford','green spaces','public transport','jobs for young people','culture and events','safer streets']
GO=['Work is due to start in …','This is likely to …','It’s bound to …','We’re going to …','Not everybody will be happy, but …','The main benefit is …','If we don’t do this, …']
def practice():
    left=lead('Prepare','Two million for your area',5,'You have two million euros to improve the place where you live. Choose one or two priorities: '+', '.join(OPT)+'.',['What exactly are you going to do?','What is likely to change?','Who is bound to complain, and what will you tell them?'],'n1','My plan: key words only')
    left+='<section class="use" id="goal"><h2 class="use-h">🎯 Your language goal</h2><div class="use-s">Use at least five of these. Tick each one as you use it.</div><div id="ticks">'+''.join(f'<label class="tick"><input id="t{i}" type="checkbox" data-save><span>{x}</span></label>' for i,x in enumerate(GO,1))+'</div><p id="count" role="status"></p></section>'
    tm='<div class="timer-panel"><div class="timer-display" id="time" role="timer">3:00</div><div class="timer-info"><div class="timer-label">Speaking timer</div></div><div class="timer-controls"><button class="tbtn" id="go" type="button">Start timer</button><button class="tbtn tbtn-sec" id="reset" type="button">Reset timer</button></div></div>'
    r=card(1,'Present your plan at a town meeting',10,'<ol class="sent-list"><li>Present your plan in two or three minutes.</li><li>Answer two questions from people in the room.</li><li>Change one thing in your plan so that more people support it.</li></ol>'+tm,'Your teacher plays the people of the town.')
    r+=card(2,'After the lesson: a short post',5,note('n2','My post'),'Write 80–100 words for a local group online. Explain the plan and ask people to support it.')
    r+=card(3,'End of Unit 2',3,'<ol class="sent-list"><li>What can you say about places now that was difficult before?</li><li>Which three phrases from this unit will you really use?</li></ol>'+note('n3','My reflection'))
    j=open(A2+'student/practice.html').read();j=j[j.index('const ticks='):j.rindex('</script>')]
    pg('practice','Speaking Task','A plan for my area','Section 3 · Speaking Task','Present it, defend it and make it better',left.replace('<section class="leadin">','<section class="leadin" id="s0">'),r,foot(2),J%'practice'+j,[3],'Speaking Task')
def script():
    left='<section class="leadin"><div class="leadin-head"><span class="leadin-badge">Recording</span></div><p class="leadin-intro">Google AI Studio, five different voices, natural pace, two seconds of silence between speakers, no music.</p><p class="leadin-intro">Save the file as <strong>2c_port_ellis_voices.mp3</strong> in the folder <strong>2c-a-welcome-change/audio</strong>. The player on the student page then appears by itself.</p></section>'
    r='<section class="exercise-card">'+''.join(f'<p style="margin-bottom:16px;line-height:1.7"><b>{i}. {a}</b><br>{t.replace(chr(39),"’")}</p>' for i,(a,t) in enumerate(V,1))+'</section>'
    page('teacher/listening-script.html','Listening script','Five voices from Port Ellis','Teacher · Listening script','For the recording and for reading aloud · five voices',left,r,'<nav class="nav-foot"><a class="btn btn-ghost" href="lesson-plan.html">← Teacher’s Book 2C</a><a class="btn btn-primary" href="../student/listening.html">Open the student page →</a></nav>','',[0],'Listening script');fix(tbk.L+'teacher/listening-script.html')
listening();grammar();practice();script()
open(tbk.L+'audio/README.txt','w').write('Put the recording here as 2c_port_ellis_voices.mp3. The script is in ../teacher/listening-script.html.\n')
book(F,'2C',2,'Sightseeing','A welcome change',list(tbk.OUT),[
('Start','Hello and lead-in',5,'listening.html','<p class="ex-intro">Port Ellis is becoming popular. Who will be pleased, and who won’t? What has changed in your area in the last five years?</p>','''T:Hello! How are you? Your festival message made me smile. I'd really go!
T:Do you remember Port Ellis, Megan's city? Tell me three things about it.
S:There was an ugly tower, a bridge, …
T:Well, now it's on every travel blog, and tourists are coming. Who's happy?
S:Hotels, cafés, …
T:And who isn't? Why?
S:People who live there, because prices…
T:What has changed in your own area in the last five years? Is it a welcome change?
N:Explain <b>a welcome change</b> through the question: a change that you're glad about.'''),
('Listening 1','Who is it?',6,'listening.html#s1',fill([f'This person {w}: {k(V[n-1][0])}' for w,n in PM]),'''T:You'll hear five people from the city. First read the five descriptions. Which words do you expect to hear in each one?
T:Listen once. Just decide who is who.
T:How did you know it was Glen?
S:He said his rent may go up and he isn't sure he can stay.
N:Until the recording is ready, read the <a href="listening-script.html">script</a> aloud. Change your voice a little for each person.
N:<b>If two are mixed up,</b> ask: “Does this person speak for himself or for the whole city?”'''),
('Listening 2','Listen again and answer',7,'listening.html#s2',fill([f'{q} {k(a)}' for q,a in DT]),'''T:Now the details. Read the questions. Which ones can you answer already?
T:Listen again. Key words are enough.
T:Glen never says the word “suitcase”. So how do we know?
S:Little wheels on old stones, at six in the morning.
T:Rosa says business is bound to pick up. Is she sure, or is she only hoping?
S:She's sure.
N:<b>Bridge to grammar:</b> write “bound to” on the board. You'll come back to it in five minutes.'''),
('Listening 3','Your view',4,'listening.html#s3',fill(['Who do you agree with most?','Who should be more flexible, Omar or the hotel?','What would these five people say about your town?'])+f'<p class="ex-intro">{k("Open answers.")}</p>','''T:Who do you agree with most?
S:With Omar, because…
T:But two hundred jobs! Isn't that more important than a fish market?
S:Maybe, but…'''),
('Grammar 1','Match the meanings',5,'grammar.html#s1',fill([f'{q} {k(a)}' for q,a in G1]),'''T:Six sentences from the listening, and all of them are about the future. In which one do we know the date?
S:In a). The first of June.
T:So due to is like a timetable. And who's more certain, b) or c)?
S:C). Bound to.
T:“We're meeting the owners on Friday.” Have they agreed on it already?
S:Yes, so it's an arrangement.
N:<b>Don't give a list of rules.</b> Ask three questions: Is there a date? How sure is the speaker? Did they agree with somebody?
N:Say it naturally: <b>DUE to</b>, <b>LIKEly to</b>, <b>BOUND to</b>. “To” is always weak.'''),
('Grammar 2','Choose the best form',5,'grammar.html#s2',fill([q.format(k(a)) for q,a,_ in G2]),'''T:Number 2: he never checks the map. How sure are you that he'll get lost?
S:Very sure. Bound to.
T:Number 4: did I plan to help you, or did I decide this second?
S:This second. I'll help.
T:Number 5: is the dentist waiting for me?
S:Yes. I'm seeing my dentist.
N:<b>Common mistakes:</b> <s>I help you</s> → I'll help you. <s>I will see my dentist on Thursday</s> → I'm seeing my dentist.'''),
('Grammar 3','Say it in another way',4,'grammar.html#s3',fill([f'{b} {k(a.split("|")[0])}{"" if e=="." else " "}{e}' for _,b,a,e in G3]),'''T:Same meaning, different words. Say it first, then write it.
T:What's the opposite of likely?
S:Unlikely.
T:Tell me one thing that's bound to happen this week.
S:I'm bound to be late for something!
N:Grammar 4 is homework. If you have three minutes left, do one sentence together.'''),
('Speaking task 1','Prepare your plan',6,'practice.html#s0',f'<p class="ex-intro">{k("For example:")} a park by the river · work due to start in April · likely to be popular with families · drivers bound to complain about parking.</p>','''T:You've got two million euros for the place where you live. What would you do first?
T:Choose one or two priorities. Five minutes, key words only.
T:And think: who's bound to be against it?
N:<b>If the student can't choose,</b> ask: “What annoyed you on your street this week?” Start the plan from there.'''),
('Speaking task 2','Town meeting',13,'practice.html#s1',f'<p class="ex-intro">{k("Model:")} Good evening. We’re going to turn the old car park into a small park. Work is due to start in April. It’s likely to be popular with families, and the cafés nearby are bound to get more customers. Not everybody will be happy about parking, but we’re going to add thirty spaces near the station.</p>'+fill(['<b>You, a driver:</b> Where am I going to park?','<b>You, a pensioner:</b> Why don’t you spend it on buses?','<b>You, the chair:</b> What can you change so that more people say yes?']),'''T:Good evening, everybody. Tonight we have a plan for our area. The floor is yours!
S:Good evening. We're going to…
T:Excuse me, I drive to work every day. Where am I going to park?
S:I understand, but…
T:I'm seventy-five, and I need a bus, not a park!
S:That's a good point. We could…
T:So what are you going to change in your plan?
S:We're going to…
T:Thank you. Let's vote. I'm voting yes!
T:Now give me the final version in one minute.
N:Play two or three people with different voices. Stop before it becomes an argument: the goal is a better plan.
N:<b>Listen for</b> will used for everything. Write down two sentences to improve with going to, due to or likely to.'''),
('Finish','Feedback and goodbye',5,'practice.html#s3',f'<p class="ex-intro">What can you say about places now that was difficult before? {k("Open answers.")}</p>','''T:The best moment for me was when you said: “…”.
T:Look at this sentence. You said “will”. But you've already planned it. So…?
S:We're going to…
T:That's the end of Unit 2. Which three phrases will you really use?
T:For homework, write four sentences about your area in five years, and a short post about your plan.
T:Thank you! I hope somebody gives you those two million. See you next time. Bye!
N:<b>Homework:</b> <a href="../student/grammar.html#s4">Grammar 4</a> and the <a href="../student/practice.html#s2">short post</a>. Next: <a href="../../../../writing/writing-1.html">Writing 1</a> and <a href="../../../../review/review-1.html">Review 1</a>.''')],'listening.html','<p class="leadin-intro"><a href="listening-script.html">Listening script →</a></p>')
q=R+F+'/student/lesson.html'
if os.path.exists(q): os.remove(q)
o=open(U2+'opener.html').read()
cs=[('listening','Listening','Five voices from Port Ellis','Who is it? · details · your view'),('grammar','Grammar','Talking about the future','Due to, likely to, bound to · plans'),('practice','Speaking Task','A plan for my area','Two million euros · town meeting')]
c=''.join(f'<a class="li-card" href="2c-a-welcome-change/student/{f}.html"><span class="li-num">{i}</span><div class="li-body"><div class="li-kind">{a}</div><div class="li-title">{t}</div><div class="li-meta">{m}</div></div><span class="li-arrow">→</span></a>' for i,(f,a,t,m) in enumerate(cs,1))
o=re.sub(r'<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2C</div>.*?</section>',lambda _:f'<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2C · A welcome change</div></div><div class="li-grid">{c}</div></section>',o,flags=re.S);open(U2+'opener.html','w').write(o)
