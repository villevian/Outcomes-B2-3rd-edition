from tbk import *
import tbk
B='unit-01-entertainment/1b-its-a-big-world-out-there';C='unit-01-entertainment/1c-in-the-picture'
S=['s1','s2','s3','s4']
anchors(B+'/student/vocabulary.html',S);anchors(B+'/student/practice.html',S+['s5'])
anchors(C+'/student/vocabulary.html',S);anchors(C+'/student/listening.html',S);anchors(C+'/student/grammar.html',S);anchors(C+'/student/practice.html',['s2','s1','s3','s4','s5'])
def words(f):
    s=open(R+f).read();j=s[s.index('const words=['):];return re.findall(r'\["([^"]+)","([^"]+)"\]',j[:j.index('];')])
WB=words(B+'/student/vocabulary.html');WC=words(C+'/student/vocabulary.html')
book(B,'1B',1,'Entertainment','It’s a big world out there',['use twelve words and phrases for plots','explain what a film is about','say why it appeals to people','choose something to watch together'],[
('Start','Hello and lead-in',5,'','','''T:Hello! How are you? What did you do last night: did you watch anything?
S:Yes, I watched a series. / No, I was too tired.
T:What was it about? Give me one sentence.
S:It's about a man who…
T:Today we'll make that sentence much better. By the end of the lesson you'll explain a plot, say why people like it, and we'll choose a film together.
T:Quick question first. How often do you watch something that wasn't made in English or in your own language?
S:Quite often. / Hardly ever.
T:Do you prefer subtitles or dubbing? Why?
N:<b>Listen for</b> habits from 1A: tend to, hardly ever, not as much as I used to. Say one correct phrase back to the student and go on.'''),
('Reading','A text about films from many countries',12,'','<p class="ex-intro">Coursebook, pages 10–11. There is no page for this text in the course. If you skip it, give the time to Vocabulary 3 and Vocabulary 4.</p>','''T:Look only at the title and the photo. What do you think the writer will say?
S:Maybe that people watch more foreign films now.
T:Read quickly, two minutes, and tell me: is the writer happy about this change?
S:Yes, because…
T:Which words show you that?
N:Ask for the <b>line in the text</b> every time. The first reading is for the main idea, the second for details.
T:Now we'll share the work. You read one of the short texts at the back, I'll read the other. Take notes: country, story, why it was a success.
T:Close the book. Tell me about yours from your notes.
S:It's a series about…
T:Which of the two would you rather watch? What do they have in common?
N:<b>If the student reads the notes aloud,</b> say: “Tell me as if we were in a café.”'''),
('Vocabulary 1','Match the phrases with their meanings',7,'vocabulary.html#s1',fill([f'<b>{a}</b>: {k(b)}' for a,b in WB]),'''T:Here are twelve phrases for talking about films. Do the ones you know first.
T:What's the difference between a remake and a sequel?
S:A remake is the same story again. A sequel is what happens next.
T:And an adaptation? What does it start from?
S:From a book.
T:Tackle or touch on: which one goes deeper?
S:Tackle.
N:<b>Lead to the answer:</b> don't translate. Ask for a real film: “Which film has a sequel?” The example shows if the word is clear.
N:Drill the chunks, not single words: a <b>SMASH</b> hit, twists and <b>TURNS</b>, re<b>VOLVES</b> around.'''),
('Vocabulary 2','Complete the comments',7,'vocabulary.html#s2',fill([s.replace('_',k(a)) for s,a in [('The comedy was a _ hit. Tickets sold out for weeks.','smash'),('The _ picks up the story ten years later.','sequel'),('This _ keeps the plot of the 1970s original but moves it to modern Chicago.','remake'),('It’s a faithful _ of a short novel.','adaptation'),('There isn’t one weak actor in the _.','cast'),('Its only real _ is that it’s forty minutes too long.','flaw'),('After so many _ and turns, I didn’t know who to trust.','twists'),('Three generations of my family love it. It’s an all-time _.','classic'),('The drama _ the housing crisis directly and honestly.','tackles'),('It only _ on politics. The focus is on family life.','touches'),('The desert scenes were _ in New Mexico.','shot'),('The plot _ around two sisters who inherit a theatre.','revolves')]]),'''T:Read each comment to the end before you choose. The help is usually in the second half.
T:Number 2: ten years later. So is it the same story or the next one?
S:The next one, so sequel.
T:Number 10: “It only…”. Is politics important in this film?
S:Not really. Touches on.
T:Check your answers. Which one surprised you?
N:<b>If a gap is wrong,</b> read the sentence with the student's word and ask: “Does it still make sense?”
N:<b>Set in / shot in:</b> set = where the story happens, shot = where they filmed it. They're often different places.'''),
('Vocabulary 3','Take a position',5,'vocabulary.html#s3',fill(['A remake is only worth making if it changes something important.','A great cast can’t save a weak plot.','It’s better to tackle one issue well than to touch on five.'])+f'<p class="ex-intro">{k("Open answers.")} A film or series as an example each time.</p>','''T:Choose the opinion you agree with least. Why?
S:I don't agree with the second one. For example…
T:Good example. But would you watch it a second time?
T:Now I'll disagree with you. Convince me.
N:Take the other side politely: “I see what you mean, but…” It makes the student give a second argument.'''),
('Speaking 1','Choose and plan',5,'practice.html#s1',fill(['What does the plot revolve around?','Where is it set, and where was it shot?','Why do people like it?','What is its biggest flaw?'])+f'<p class="ex-intro">{k("Key words only")}: for example, two brothers · small town · great cast · slow start.</p>','''T:Pick two titles: one for almost anyone, and one that's popular but not for you. Four minutes, key words only.
T:Look at the yellow box too. Which five phrases will you try to use?
N:Stay quiet while the student plans. Help only with a word the student asks for, and write it down for the end.'''),
('Speaking 2','Have the conversation',13,'practice.html#s3',fill(['<b>Student:</b> describes both titles without the ending. <b>You:</b> ask what makes the story different.','<b>Student:</b> explains why each one is popular. <b>You:</b> raise one doubt.','<b>Student:</b> recommends one for tonight. <b>You:</b> suggest another title. Decide together.'])+f'<p class="ex-intro">{k("Model:")} It’s a remake of an old French comedy. The plot revolves around two neighbours who can’t stand each other. It’s full of twists and turns, and it’s got an amazing cast. If it has a flaw, it’s the ending, but I think it appeals to people because everybody has a neighbour like that.</p>','''T:I'll start the timer. It's Friday evening and I've no idea what to watch. Help me!
S:Well, there's a film called… The plot revolves around…
T:Hmm, I've seen lots of films like that. What makes this one different?
S:It's got…
T:Isn't it a bit long, though?
S:Maybe, but…
T:I was thinking of an old comedy instead. What do you think?
S:Let's…
T:Great. Now let's do it again in two minutes. This time use the phrases you haven't ticked.
N:<b>The second round matters most.</b> The student already knows what to say and can think about how to say it.
N:Don't interrupt to correct. Write down two good phrases and two to improve.'''),
('Finish','Feedback and goodbye',6,'practice.html#s5',f'<p class="ex-intro">Which new phrase felt natural? Which one needs more practice? {k("Open answers.")}</p>','''T:You said this really well: “…”. Write it down, it's yours now.
T:Look at this sentence. How could we make it sound more natural?
S:Maybe…
T:Exactly. Say the whole sentence again.
T:Which phrase from today will you use this week? Where?
T:For homework, write the short dialogue in Vocabulary 4 and record a voice message about one film from your country. Send it to me before our next lesson.
T:Thank you, I've got a film for tonight! See you next time. Bye!
N:<b>Homework:</b> <a href="../student/vocabulary.html#s4">Vocabulary 4</a> and the <a href="../student/practice.html#s4">voice message</a>.''')],'vocabulary.html')

g=lambda s,*a:s.replace('_','%s')%tuple(k(x) for x in a)
book(C,'1C',1,'Entertainment','In the picture',['describe a picture’s style','make careful guesses about what it shows','listen to a museum guide','use adjectives and adverbs precisely','present a painting to a visitor'],[
('Start','Hello and lead-in',5,'vocabulary.html#s1',fill(['If a picture needs a long explanation, it has failed.','An advert can be a work of art.','A good photo is worth as much as a good painting.'])+f'<p class="ex-intro">{k("Open answers.")}</p>','''T:Hello! How are you? I listened to your film message. I really want to see it now.
T:Today we move from films to pictures. At the end you'll be a museum guide, and I'll be your visitor.
T:What's on the wall in your living room? Why did you choose it?
S:It's a photo of…
T:Now read the three opinions. Which one do you agree with most?
S:The second one, because…
T:Can you think of an advert that is really art?
N:Keep it short. The aim is an opinion with one example, not a discussion of modern art.'''),
('Vocabulary 1','Match the words with their meanings',6,'vocabulary.html#s2',fill([f'<b>{a}</b>: {k(b)}' for a,b in WC]),'''T:Nine adjectives for pictures. Start with the three you know best.
T:Which two are opposites?
S:Bold and subtle. / Abstract and realistic.
T:If I say “It's ambiguous”, do we know exactly what it means?
S:No, there are different explanations.
N:<b>Pronunciation:</b> the <b>b</b> in subtle is silent. Stress: con<b>VEN</b>tional, dra<b>MAT</b>ic, atmos<b>PHER</b>ic, am<b>BIG</b>uous. Say each one, the student repeats twice.'''),
('Vocabulary 2','Make a careful guess',6,'vocabulary.html#s3',fill([g('She looks _ she’s just heard bad news.','as if'),g('The building looks _ an old train station.','like'),g('They’re all in the same uniform, so they _ work together.','must'),g('The streets are empty. It could _ be early morning.','well'),g('I get the _ that they’ve been arguing.','impression'),g('The man by the door appears _ waiting for somebody.','to be'),g('The child _ bored. He’s staring out of the window.','looks'),g('There’s broken glass everywhere. Something has _ gone wrong.','obviously')]),'''T:When we look at a picture, we guess. These phrases show how sure we are.
T:Look like, look as if, look bored. What comes after each one?
S:A noun, a whole sentence, an adjective.
T:In which two sentences is the speaker almost sure?
S:Number 3 and number 8. Must and obviously.
N:<b>Common mistake:</b> She looks <s>like tired</s>. Show three examples: looks tired, looks like a teacher, looks as if she's lost.'''),
('Listening 1','Look first',4,'listening.html#s1',fill(['What do you notice first?','What do you notice after 30 seconds?','What could the couple in front be looking at?'])+f'<p class="ex-intro">{k("For example:")} I notice the umbrellas first. They look as if they’ve just seen somebody they know.</p>','''T:Look at the painting for thirty seconds. Don't say anything yet.
T:What did you see first? And what did you see later?
S:First the couple, then…
T:What could they be looking at?
S:It could well be…
N:If the student only names objects, ask: “How do you know?” It leads to <b>looks, seems, must</b>.'''),
('Listening 2','Listen for the adjectives',5,'listening.html#s2',fill([k(x) for x in ['ambiguous','atmospheric','conventional','dramatic (nothing dramatic is happening)','subtle']]),'''T:Rebecca is a guide in the museum. Listen once and tick the five adjectives you hear.
T:One of them is about something that doesn't happen. Which one?
S:Dramatic.
N:Until the recording is ready, read the <a href="listening-script.html">script</a> aloud at normal speed.'''),
('Listening 3','Listen again and think',8,'listening.html#s3',fill(['Why might a first impression be wrong? '+k('It looks ordinary, but the couple’s gaze and the silence make it mysterious.'),'What does the guide suggest about a big city? '+k('You can be among people and still feel alone.'),'Why does she mention the new streets? '+k('People may still be getting used to a changed city.'),'How might his money have affected his reputation? '+k('He didn’t need to sell his work, so people saw him mainly as a collector.')]),'''T:Read the four questions first. The answers aren't said directly. You'll have to think.
T:Listen again and write key words only.
T:What did you write for number 2?
S:People don't talk. They are lonely.
T:Which words made you think so?
S:“Lost in their own thoughts.”
T:Would you hang this picture at home?
N:<b>If the student is stuck,</b> play or read only the sentence with the answer. Don't give the answer yourself.'''),
('Grammar 1','Discover the rules',5,'grammar.html#s1',fill([g('In a) the adjective comes _ a noun.','before'),g('In b) we use an _ after look.','adjective'),g('In c) the adverb describes a _.','verb'),g('In d) the adverb describes an _.','adjective'),g('In e) the adverb comments on the _.','whole sentence')]),'''T:Look at the green box. “She's reading quietly.” What does quietly describe: her or the reading?
S:The reading.
T:And “The woman looks tired”. Why not tiredly?
S:Because it describes her.
T:So after look, seem and feel we need…?
S:An adjective.
N:Let the student say the rule. Your job is only to ask about the examples.'''),
('Grammar 2','Choose the correct word',4,'grammar.html#s2',fill([g('The sky looks _.','threatening'),g('Look _ at the mirror and you’ll see the artist.','closely'),g('There is _ any colour in the picture.','hardly'),g('The boy seems _ of his new shoes.','proud'),g('She worked _ on this portrait for two years.','hard'),g('The faces are _ modern.','surprisingly')]),'''T:Before you choose, ask yourself: what does this word describe?
T:Number 3 and number 5: hardly and hard. What's the difference?
S:Hardly means almost not. Hard means with a lot of effort.
T:So if I say “I hardly worked yesterday”, was it a busy day?
S:No!
N:Grammar 3 and 4 are homework. If this exercise is difficult, do the first line of Grammar 3 together.'''),
('Speaking task 1','Prepare your talk',5,'practice.html#s1',fill(['What can we see?','What mood does it create, and how?','Who are the people, and what might have just happened?','What surprising fact can you add?'])+f'<p class="ex-intro">{k("Key words only.")} Invented facts are fine.</p>','''T:Now you're the guide. Choose a painting you like. You may invent the facts, and I'll try to guess which ones aren't true.
T:Four minutes. Key words, please, not full sentences.
N:<b>If the student can't choose,</b> offer the painting from Listening 1 or the one in the coursebook, page 12.'''),
('Speaking task 2','Give the talk',8,'practice.html#s3',f'<p class="ex-intro">{k("Model:")} At first, it looks like an ordinary kitchen. But look carefully at the window. The woman seems to be waiting for someone, and I get the impression that she’s been there for hours. Interestingly, the artist painted it in one night. It’s open to interpretation, but I think he’s just missed his train.</p>'+fill(['Your question: What should I look at first?','Your question: Why did the artist use these colours?','Your question: What happened a minute later?']),'''T:Good morning! I'm here for the tour. What are we looking at?
S:Good morning. This is…
T:What should I look at first?
T:Why is it so dark, do you think?
S:It could well be…
T:Really? I see it differently. I think she's happy to be alone. Do you agree?
S:Up to a point, but…
T:Thank you! And now tell me: which fact did you invent?
N:Ask three questions, then give your own interpretation. The student has to react, not only present.'''),
('Finish','Feedback and goodbye',4,'practice.html#s5',f'<p class="ex-intro">What can you say now that was difficult before? {k("Open answers.")}</p>','''T:My favourite sentence from your tour was: “…”.
T:Let's look at one sentence again. What does this word describe? So which form do we need?
T:That's the end of Unit 1. What can you say about films or art now that was hard before?
S:I can…
T:For homework, do Grammar 3 and 4 and record a voice message about a picture for a friend's living room.
T:Thank you, you were a great guide. See you next time. Bye!
N:<b>Homework:</b> <a href="../student/grammar.html#s3">Grammar 3 and 4</a>, <a href="../student/practice.html#s4">voice message</a>. Extra: <a href="../student/vocabulary.html#s4">Vocabulary 4</a>.''')],'vocabulary.html','<p class="leadin-intro"><a href="listening-script.html">Listening script →</a></p>')
