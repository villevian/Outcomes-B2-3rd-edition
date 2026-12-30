from tbk import *
import tbk
F='unit-02-sightseeing/2b-a-carnival-atmosphere'
tbk.L=R+F+'/';os.makedirs(tbk.L+'student',exist_ok=True)
tbk.OUT=['use words for festivals and carnivals','read about three carnivals','guess words from context','invent a festival and invite people to it']
tbk.SECT=[('vocabulary','Vocabulary'),('reading','Reading'),('practice','Speaking')]
tbk.PANEL=''
J=JS.split('const vb=')[0]
def pg(f,*a):
    page(f'student/{f}.html',*a);recode(tbk.L+f'student/{f}.html','2B',2,'Sightseeing')
COL=[('put on','a costume'),('hide behind','a mask'),('ride on','a float'),('watch','a parade go by'),('set off','fireworks'),('sit round','a bonfire'),('turn up','a sound system'),('join in','the celebrations')]
VG=[('Everyone on our street spends weeks sewing a {} for the big night.','costume'),('Her {} covered her whole face, so I didn’t recognize my own sister.','mask'),('The biggest {} looked like a ship and carried twenty dancers.','float'),('The {} starts at the station and goes all the way to the harbour.','parade'),('We could hear the {} from three streets away. The windows were shaking!','sound system'),('It got cold after midnight, so we warmed our hands at the {}.','bonfire')]
TQ=['When did you last put on a costume? What were you?','Do you join in the celebrations, or do you prefer to watch?','Fireworks: beautiful, or too loud? Should cities stop using them?']
rs=sorted(b for _,b in COL)
def vocab():
    r=card(1,'Match the verbs with the nouns',5,ex([f'<label for="a{i}">{a}</label> '+pick(f'a{i}',b,rs,a) for i,(a,b) in enumerate(COL,1)],[f'<b>{a}</b> {b}' for a,b in COL],cls='match'),'Learn the verb and the noun together.')
    r+=card(2,'Complete the sentences',5,ex([s.format(gap(f'g{i}',a)) for i,(s,a) in enumerate(VG,1)],[f'<strong>{a}</strong>' for _,a in VG]))
    r+=card(3,'Talk about your own experience',5,'<ol class="sent-list">'+''.join(f'<li>{t}</li>' for t in TQ)+'</ol>'+note('n1','My notes'))
    pg('vocabulary','Vocabulary','Festivals and carnivals','Section 1 · Vocabulary','Eight useful phrases for a street party',lead('Lead-in','A street full of people',3,'Think of the last time you were in a big, happy crowd.',['Where was it, and what was everyone celebrating?','What did you like about it? What did you not like?'],'n0','My ideas')+chips('Word bank · Exercise 2',sorted(a for _,a in VG)),r,foot(0),J%'vocab',[0],'Vocabulary')
TXT=[('Basel, Switzerland','Set your alarm. Carnival in Basel begins on a Monday at four in the morning, when all the street lights in the old town <b>go out</b>. In the dark, thousands of people in masks start to march with drums, small flutes and huge painted lanterns. The jokes on the lanterns often <b>poke fun at</b> politicians and the news of the year. The party goes on for exactly 72 hours, and then it stops. To warm up, try the local flour soup. It tastes better than it sounds.'),
('Venice, Italy','Three hundred years ago, a mask in Venice was more than a decoration. Behind it, a servant could talk to a lord, and nobody knew who was who. The carnival later <b>died out</b> and was only brought back around 1980. Today visitors from all over the world <b>stroll</b> through the narrow streets in long cloaks and white masks. It’s quieter than most carnivals: people come to look and to be looked at. Hotels are expensive, so book early.'),
('Barranquilla, Colombia','If you can’t stand still when you hear music, this one is for you. For four days before Lent, the city on the Caribbean coast almost <b>comes to a standstill</b>, because everybody is dancing. It opens with a parade of floats covered in flowers. The dances mix African, European and native traditions, and one of the favourite costumes has a long nose and enormous ears. The locals say that only those who live it enjoy it, so don’t just watch. <b>Get stuck in!</b>')]
TF=[('Basel’s carnival starts before sunrise.','True','four in the morning, in the dark'),('The lanterns in Basel are made by schoolchildren.','Not given','the text only says they are huge and painted'),('In old Venice, masks helped people of different classes to mix.','True','a servant could talk to a lord'),('The carnival in Venice has taken place every year for 300 years.','False','it died out and came back around 1980'),('Barranquilla’s carnival is longer than Basel’s.','True','four days, not 72 hours'),('Visitors in Barranquilla need a ticket to dance.','Not given','nothing is said about tickets')]
MW=[('stop shining','go out'),('make jokes about','poke fun at'),('disappear completely','die out'),('walk slowly for pleasure','stroll'),('stop moving or working','come to a standstill'),('join in with energy','get stuck in')]
WH=['I’d go to … because …','I’d find it hard to …','It reminds me of …']
def reading():
    left='<section class="reading">'+''.join(f'<article><h2>{t}</h2><p>{x}</p></article>' for t,x in TXT)+'</section>'
    r=card(1,'Read quickly and choose',4,note('n1','Which carnival is for you, and why?'),'You have two minutes. Don’t stop at new words.')
    r+=card(2,'True, false or not given?',7,ex([f'<label for="t{i}">{q}</label> '+pick(f't{i}',a,['True','False','Not given'],q) for i,(q,a,_) in enumerate(TF,1)],[f'<strong>{a}</strong>: {w}' for _,a,w in TF]),'<b>False</b>: the text says the opposite. <b>Not given</b>: the text says nothing about it.')
    ops=sorted(b for _,b in MW)
    r+=card(3,'Guess from context',6,ex([f'<label for="m{i}">{a}</label> '+pick(f'm{i}',b,ops,a) for i,(a,b) in enumerate(MW,1)],[f'{a}: <strong>{b}</strong>' for a,b in MW],cls='match'),'Find the <b>bold</b> phrases in the text. What happens before and after them?')
    r+=card(4,'Your view',4,'<ul class="sk">'+''.join(f'<li>{x}</li>' for x in WH)+'</ul>'+note('n2','My answer'),'Would you still choose the same carnival after the second reading?')
    pg('reading','Reading','Three ways to do carnival','Section 2 · Reading','Three cities, three very different parties',left,r,foot(1),J%'reading',[1,2],'Reading','.reading article{background:#fff;border:1px solid var(--line);border-top:4px solid var(--yellow);padding:18px 20px;margin-bottom:14px}.reading h2{font-size:18px;margin-bottom:8px}.reading p{font-size:15.5px;line-height:1.65}.sk{padding-left:20px;margin-bottom:12px}')
GO=['People put on …','There’s a parade that …','Everyone joins in the celebrations.','The whole town comes to a standstill.','You can stroll …','It goes on for …','At midnight they set off / light …','Don’t just watch. Get stuck in!']
YOU=['Say what the festival is called and what it celebrates.','Describe the best moment of the day.','Answer the worries of a neighbour.','Invite your visitor to join in.'];TE=['Ask when and where it happens.','Ask what people wear and eat.','Say that it will be noisy and crowded.','Accept or refuse. Give a reason.']
def practice():
    left=lead('Prepare','Invent a festival',4,'Your town needs a new festival. It can be serious or completely silly.',['What does it celebrate?','What do people wear, eat and do?','What happens at midnight?'],'n1','My festival: key words only')
    left+='<section class="use" id="goal"><h2 class="use-h">🎯 Your language goal</h2><div class="use-s">Use at least five of these. Tick each one as you use it.</div><div id="ticks">'+''.join(f'<label class="tick"><input id="t{i}" type="checkbox" data-save><span>{x}</span></label>' for i,x in enumerate(GO,1))+'</div><p id="count" role="status"></p></section>'
    col=lambda c,n,xs:f'<div class="role-col role-{c}"><div class="role-header">{n}</div>'+''.join(f'<div class="step-card"><span class="step-n">{i}</span><div class="step-text">{x}</div></div>' for i,x in enumerate(xs,1))+'</div>'
    tm='<div class="timer-panel"><div class="timer-display" id="time" role="timer">3:00</div><div class="timer-info"><div class="timer-label">Speaking timer</div></div><div class="timer-controls"><button class="tbtn" id="go" type="button">Start timer</button><button class="tbtn tbtn-sec" id="reset" type="button">Reset timer</button></div></div>'
    r=card(1,'Present your festival',8,'<div class="guide"><div class="guide-flow">'+col('a','Organizer (student)',YOU)+col('b','Neighbour (teacher)',TE)+'</div></div>'+tm)
    r+=card(2,'After the lesson: voice message',5,note('n2','My plan'),'Record 60–90 seconds for a friend. Describe a real festival you know and invite them to come.')
    r+=card(3,'Look back',1,note('n3','My reflection'),'Which new phrase will you use this week?')
    j=open(R+'unit-02-sightseeing/2a-ill-show-you-round/student/practice.html').read();j=j[j.index('const ticks='):j.rindex('</script>')]
    pg('practice','Speaking','A festival for my town','Section 3 · Speaking','Invent it, present it and defend it',left.replace('<section class="leadin">','<section class="leadin" id="s0">'),r,foot(2),J%'practice'+j,[3],'Speaking')
vocab();reading();practice()
P=dict(VQ=TQ)
O=list(tbk.OUT)
book(F,'2B',2,'Sightseeing','A carnival atmosphere',O,[
('Start','Hello and lead-in',5,'vocabulary.html','<p class="ex-intro">Where was your last big, happy crowd? What did you like and not like about it?</p>','''T:Hello! How are you? I listened to your tour of the town. Where did you get the idea for the second place?
T:Today your town is having a party. We'll read about three carnivals, and at the end you'll invent your own.
T:When were you last in a big, happy crowd?
S:At a concert last summer.
T:What did you like about it? And was there anything you didn't like?
S:It was too loud. / There were too many people.
T:So why might people who live there not like carnival?
S:Because of the noise and the rubbish.
N:Collect one good and one bad side. You'll need the bad side later, when you play the neighbour.'''),
('Vocabulary 1','Match the verbs with the nouns',5,'vocabulary.html#s1',fill([f'<b>{a}</b> {k(b)}' for a,b in COL]),'''T:These words live in pairs. Which verb goes with fireworks?
S:Set off.
T:What's a float? Does it go on water?
S:No, it's a big decorated vehicle in a parade.
T:Can you hide behind a mask when you aren't wearing one?
S:Yes, when you don't show your feelings.
N:Drill the pairs: <b>set off FIREworks</b>, <b>join in the celeBRAtions</b>, <b>SOUND system</b>.
N:<b>Common mistake:</b> <s>make a costume on</s>. Put on = the action, wear = you already have it on.'''),
('Vocabulary 2','Complete the sentences',4,'vocabulary.html#s2',fill([s.format(k(a)) for s,a in VG]),'''T:Look for the word that helps you. Number 5: what makes windows shake?
S:Loud music, so sound system.
T:And number 6: cold hands after midnight?
S:Bonfire.'''),
('Vocabulary 3','Your own experience',5,'vocabulary.html#s3',fill(TQ),'''T:Choose two questions. Use one phrase from Exercise 1 in each answer.
S:I last put on a costume at…
T:Who made it? Did people recognize you?
N:Answer one question yourself first, in two sentences. It gives a model and makes it a conversation.'''),
('Reading 1','Read quickly and choose',4,'reading.html#s1',f'<p class="ex-intro">{k("Open answer.")} For example: Basel, because I’d love to see the lanterns in the dark.</p>','''T:You've got two minutes for three short texts. Don't stop at new words. Just decide: where would you go?
T:Time's up. Which one, and why?
S:I'd go to Venice because…
T:What would be difficult for you there?
N:The aim is speed. If the student stops at a word, say: “We'll come back to it in ten minutes.”'''),
('Reading 2','True, false or not given?',8,'reading.html#s2',fill([f'{q} {k(a)}: {w}' for q,a,w in TF]),'''T:Read sentence 1. Which city do we need? Find the place in the text, don't read everything again.
S:Basel. Four in the morning.
T:So is it before sunrise? True. How do you know? Show me the words.
T:Number 2. Does the text say who makes the lanterns?
S:No.
T:So is it false or not given?
S:Not given.
N:<b>Lead to the difference:</b> ask “Does the text say the opposite, or does it say nothing?” The opposite = false. Nothing = not given.
N:Number 5: help with the numbers. 72 hours is how many days?'''),
('Reading 3','Guess from context',6,'reading.html#s3',fill([f'{a}: {k(b)}' for a,b in MW]),'''T:Find “go out” in the first text. What goes out? What is it like after that?
S:The lights. It's dark.
T:So go out means…?
S:Stop shining.
T:Now do the others in the same way: look at the sentence before and after.
T:When did your city last come to a standstill?
N:Don't translate. Ask about the situation, and the student finds the meaning.
N:Verbs in the text are in different forms: died out → die out, comes → come.'''),
('Reading 4','Your view',3,'reading.html#s4',fill(WH),'''T:Has your choice changed after the second reading?
S:Yes, now I'd rather…
T:Is there anything like this near you?'''),
('Speaking 1','Invent a festival',5,'practice.html#s0',f'<p class="ex-intro">{k("For example:")} The Night of Lost Umbrellas · first rain in October · everyone brings an old umbrella · hot soup · at midnight we give the umbrellas away.</p>','''T:Your town needs a new festival. It can be serious or silly. Mine is the Night of Lost Umbrellas.
T:Four minutes. What does it celebrate? What do people wear and eat? What happens at midnight?
N:<b>If there are no ideas,</b> ask: What do people in your town love? What do they complain about? Make a festival out of it.'''),
('Speaking 2','Present your festival',11,'practice.html#s1',fill([f'<b>Student:</b> {a} <b>You:</b> {b}' for a,b in zip(YOU,TE)])+f'<p class="ex-intro">{k("Model:")} It’s called the Night of Lost Umbrellas. People put on yellow raincoats, and there’s a parade that starts at the station. At midnight we give all the umbrellas to people who need one. It only goes on for one night, so the noise won’t be a problem. Don’t just watch. Get stuck in!</p>','''T:I live on your street, and I've just heard about this festival. What is it?
S:It's called… It celebrates…
T:And what will people do all night?
S:There's a parade that…
T:Oh no. My children go to bed at nine! It'll be so noisy.
S:Don't worry, it only goes on until…
T:Hmm. And who's going to clean the street?
S:…
T:All right, I'm coming! What should I wear?
T:That was great. Now again in ninety seconds, for a tourist. Use two phrases you haven't ticked.
N:Be a slightly difficult neighbour, but a funny one. The student needs a reason to convince you.
N:Write down two strong sentences and two to improve. Don't interrupt.'''),
('Finish','Feedback and goodbye',4,'practice.html#s3',f'<p class="ex-intro">Which new phrase will you use this week? {k("Open answer.")}</p>','''T:I loved this sentence: “…”.
T:Let's fix one together. What do we say with fireworks: make or…?
S:Set off.
T:For homework, record a message about a real festival you know, and invite a friend.
T:Thank you! See you next time. Bye!
N:<b>Homework:</b> the <a href="../student/practice.html#s2">voice message</a>.''')],'vocabulary.html')
import shutil
q=tbk.L+'student/lesson.html'
if os.path.exists(q): os.remove(q)
o=open(U2+'opener.html').read()
if '2b-a-carnival-atmosphere/student/lesson.html' in o:
    cs=[('vocabulary','Vocabulary','Festivals and carnivals','8 phrases · gap-fill · your experience'),('reading','Reading','Three ways to do carnival','True, false, not given · guess from context'),('practice','Speaking','A festival for my town','Invent · present · defend')]
    c=''.join(f'<a class="li-card" href="2b-a-carnival-atmosphere/student/{f}.html"><span class="li-num">{i}</span><div class="li-body"><div class="li-kind">{a}</div><div class="li-title">{t}</div><div class="li-meta">{m}</div></div><span class="li-arrow">→</span></a>' for i,(f,a,t,m) in enumerate(cs,1))
    m=re.search(r'<a class="li-card" href="2c-.*?</a>',o,re.S)[0]
    o=re.sub(r'<section class="lessons-index"><div class="li-head"><div class="li-label">Lessons 2B and 2C.*?</section>',lambda _:f'<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2B · A carnival atmosphere</div></div><div class="li-grid">{c}</div></section>\n<section class="lessons-index"><div class="li-head"><div class="li-label">Lesson 2C</div></div><div class="li-grid">{m}</div></section>',o,flags=re.S)
    open(U2+'opener.html','w').write(o)
p=R+'unit-02-sightseeing/2c-a-welcome-change/student/lesson.html';s=open(p).read().replace('2b-a-carnival-atmosphere/student/lesson.html','2b-a-carnival-atmosphere/student/vocabulary.html');open(p,'w').write(s)
