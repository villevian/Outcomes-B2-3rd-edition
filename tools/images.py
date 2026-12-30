"""Adds pictures to Units 1-2. Safe to run again; run it after the lesson generators."""
import re,html
from urllib.parse import unquote
R='/home/claude/outcomes-b2-3rd-edition/units/';T='https://thumb.wikimedia.org/wikipedia/commons/thumb/'
P=dict( # path, author, licence, alt, short name
aud=('7/78/Cambridge_Film_Festival_Audience_2023.jpg','Kitsonian','CC BY-SA 4.0','A full cinema: people in red seats look at the screen and smile','Cambridge Film Festival'),
pop=('e/e2/Cinema_popcorn_bucket.jpg','مانفی','CC BY-SA 4.0','A big bucket of cinema popcorn on a red background','Popcorn'),
kan=('b/b4/Vassily_Kandinsky%2C_1913_-_Composition_7.jpg','Wassily Kandinsky','public domain','Bright shapes and lines, with no real objects','Composition VII, Kandinsky, 1913'),
tur=('3/30/The_Fighting_Temeraire%2C_JMW_Turner%2C_National_Gallery.jpg','J. M. W. Turner','public domain','A small steamboat pulls an old sailing ship at sunset','The Fighting Temeraire, Turner, 1839'),
ver=('2/20/Johannes_Vermeer_-_Het_melkmeisje_-_Google_Art_Project.jpg','Johannes Vermeer','public domain','A woman pours milk in a simple kitchen','The Milkmaid, Vermeer, around 1660'),
mun=('c/c5/Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg','Edvard Munch','public domain','A person on a bridge holds their face under a red sky','The Scream, Munch, 1893'),
fri=('b/b9/Caspar_David_Friedrich_-_Wanderer_above_the_sea_of_fog.jpg','Caspar David Friedrich','public domain','A man stands on a rock with his back to us and looks at mountains in the fog','Wanderer above the Sea of Fog, Friedrich, around 1818'),
gog=('e/ea/Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg','Vincent van Gogh','public domain','A village under a night sky full of moving stars','The Starry Night, Van Gogh, 1889'),
nyh=('3/3c/Nyhavn%2C_Copenhagen%2C_20220618_1726_7351.jpg','Jakub Hałun','CC BY-SA 4.0','Old colourful houses, cafés and wooden ships along a canal','Nyhavn, Copenhagen'),
hig=('7/7e/White_high-rise_with_arched_stairwell_glazing_in_Porlamar%2C_Margarita_Island%2C_Venezuela.jpg','Wilfredo Rodríguez','CC0','A white block of flats with many floors','Porlamar, Venezuela'),
wat=('a/a5/2025-06-29_D300-7495_Achim-Lammerts_Wasserturm-Hatzenb%C3%BChl.jpg','Achim Lammerts','CC BY-SA 4.0','A big concrete water tower above small houses','A water tower in Germany'),
bri=('d/d1/Sydney_Harbour_Bridge_from_Circular_Quay.jpg','JJ Harrison','CC BY-SA 3.0','A long bridge over the water, lit up at night','Sydney Harbour Bridge'),
syd=('7/7d/Sydney_Opera_House_and_Harbour_Bridge_Dusk_%283%29_2019-06-21.jpg','Benh LIEU SONG','CC BY-SA 4.0','An opera house, a bridge and a sailing ship at sunset','Sydney, Australia'),
hel=('2/29/Ferry_terminal_South_Harbour._Helsinki%2C_Finland.jpg','Ввласенко','CC BY-SA 3.0','A city seen from the sea, with a white cathedral above the harbour','Helsinki, Finland'),
boa=('c/cc/Blue_fishing_boat_harbour_Eretria_Euboea_Greece.jpg','Jebulon','CC0','A small blue fishing boat in a harbour','Eretria, Greece'),
bik=('9/9d/Haukilahdenkatu_with_city_bikes.jpg','JIP','CC BY-SA 4.0','A long row of yellow city bikes','City bikes, Finland'),
bas=('a/a8/Lat%C3%A4%C3%A4rne_Gasseg%C3%B6tter_Morgestraich_2025.jpg','Paradise Chronicle','CC BY-SA 4.0','A huge painted lantern shines in a dark street','A lantern in Basel, 2025'),
ven=('c/ca/Venice_Carnival_-_Masked_Lovers_%282010%29.jpg','Frank Kovalchek','CC BY 2.0','Two people in golden masks and hats with orange feathers','Masks in Venice'),
mar=('2/2f/Marimonda_-_Carnaval_de_Barranquilla_2012.jpg','Michele Mariani','CC BY-SA 2.0','A bright figure with a very long nose and enormous ears','A marimonda in Barranquilla'),
par=('9/93/MarimondasCB.JPG','Jdvillalobos','CC BY-SA 3.0','Dancers in red, blue and yellow costumes in a street parade','The parade in Barranquilla'),
fai=('6/6b/M%C3%BCnster%2C_Schlossplatz%2C_Fr%C3%BChjahrssend_--_2019_--_4208.jpg','Dietmar Rabich','CC BY-SA 4.0','A big wheel spins at night in bright colours','The fair in Münster, Germany'))
def url(k,w):p=P[k][0];return f'{T}{p}/{w}px-{p.split("/")[-1]}'
def cred(k):
    p,a,l,_,n=P[k];return f'<a href="https://commons.wikimedia.org/wiki/File:{p.split("/")[-1]}" target="_blank" rel="noopener">{n}</a> · {a}, {l}'
def img(k,w): return f'<img src="{url(k,w)}" alt="{html.escape(P[k][3])}" loading="lazy" onerror="this.onerror=null;this.src=\'{url(k,500)}\'">'
O,C='<!-- pic -->','<!-- /pic -->'
band=lambda k,t,pos='center 40%':f'{O}<div class="photo-band"><div class="photo-band-inner" style="--pos:{pos}">{img(k,1280)}<div class="photo-caption">{t}</div></div><p class="pic-credit">{cred(k)}</p></div>{C}'
one=lambda k,t='':f'{O}<figure class="pic">{img(k,500)}<figcaption>{t+"<br>" if t else ""}<span>{cred(k)}</span></figcaption></figure>{C}'
strip=lambda ks,q:f'{O}<p class="pic-q">{q}</p><div class="pic-strip">'+''.join(f'<figure class="pic"><b>{"ABCD"[i]}</b>{img(k,500)}<figcaption><span>{cred(k)}</span></figcaption></figure>' for i,k in enumerate(ks))+f'</div>{C}'
CSS='''/*pic*/
.photo-band{max-width:1400px;margin:18px auto 0;padding:0 40px}.photo-band-inner{position:relative;height:380px;overflow:hidden;background:#eee}.photo-band-inner img{width:100%;height:100%;object-fit:cover;object-position:var(--pos,center);display:block}
.photo-caption{position:absolute;bottom:16px;left:20px;right:20px;width:fit-content;background:rgba(255,255,255,.95);padding:11px 16px;font-size:14px;max-width:420px;line-height:1.45;border-left:3px solid var(--yellow)}
.pic-credit,.pic figcaption span{font-size:11.5px;color:#6b6b6b;line-height:1.4}.pic-credit{margin-top:6px}.pic-credit a,.pic figcaption a{color:inherit}
.pic{position:relative;margin:0 0 16px}.pic img{width:100%;height:auto;display:block;background:#eee}.pic figcaption{font-size:14px;margin-top:6px;line-height:1.45}.pic>b{position:absolute;top:0;left:0;background:var(--yellow);width:30px;height:30px;display:grid;place-items:center;z-index:1}
.pic-q{font-weight:600;margin:20px 0 12px;line-height:1.5}.pic-strip{display:grid;grid-template-columns:1fr 1fr;gap:14px}.pic-strip .pic img{height:200px;object-fit:cover;object-position:center 30%}.pic-strip img[src*=Scream]{object-position:center 82%}.pic.tall img{max-width:320px}
@media(max-width:640px){.photo-band{padding:0 20px}.photo-band-inner{height:260px}.pic-strip .pic img{height:120px}}
.work-area-left:has(.reading){position:static!important;max-height:none!important;overflow:visible!important}
/*endpic*/'''
def do(f,*ins):
    p=R+f;s=open(p).read()
    s=re.sub(re.escape(O)+'.*?'+re.escape(C),'',s,flags=re.S);s=re.sub(r'/\*pic\*/.*?/\*endpic\*/\n?','',s,flags=re.S)
    s=s.replace('</style>',CSS+'\n</style>',1)
    for a,h,where in ins:
        assert s.count(a)>=1,(f,a)
        s=s.replace(a,h+a if where=='before' else a+h,1)
    open(p,'w').write(s)
M=('<main>',)
def card_end(f,i):
    "text of the i-th exercise card's heading block, to insert right after it"
    s=open(R+f).read();s=re.sub(re.escape(O)+'.*?'+re.escape(C),'',s,flags=re.S)
    m=re.search(rf'<section class="exercise-card" id="{i}">.*?</section>',s,re.S)[0];return m[:-len('</section>')]
B='unit-01-entertainment/1b-its-a-big-world-out-there/student/';D='unit-01-entertainment/1c-in-the-picture/student/';A2='unit-02-sightseeing/2a-ill-show-you-round/student/';B2='unit-02-sightseeing/2b-a-carnival-atmosphere/student/';C2='unit-02-sightseeing/2c-a-welcome-change/student/'
LEFT='<div class="work-area-left">'
do(B+'vocabulary.html',('<main>',band('aud','What are they watching? Give the film a title and a plot in one sentence.'),'before'))
do(B+'practice.html',(LEFT,one('pop','Friday night. The popcorn is ready, but nobody has chosen a film yet.'),'after'))
p=R+D+'vocabulary.html';s=open(p).read().replace('Look at the painting on page 12 of your coursebook. Who might','Look at the painting. Who might');open(p,'w').write(s)
e2=card_end(D+'vocabulary.html','s2')
do(D+'vocabulary.html',(e2,strip(['kan','tur','ver','mun'],'Which two adjectives fit each picture best? Say why.'),'after'),('<p class="ex-intro">Look at the painting. Who might',one('fri').replace('class="pic"','class="pic tall"'),'before'))
do(D+'grammar.html',('<label for="n1"' if '<label for="n1"' in open(R+D+'grammar.html').read() else '<textarea class="pad" data-save="" id="n1"',one('gog','No picture in mind? Use this one.'),'before'))
do(D+'practice.html',(card_end(D+'practice.html','s1'),strip(['fri','gog','mun','ver'],'Can’t choose? Take one of these.'),'after'))
do(A2+'vocabulary.html',('<main>',band('nyh','You’ve got one hour here. Where do you go first?','center 60%'),'before'),(card_end(A2+'vocabulary.html','s1'),strip(['hig','nyh','wat','bri'],'Which adjectives fit each picture? You can use more than one.'),'after'))
do(A2+'listening.html',(LEFT,one('bri','Megan and Daniel will drive past a bridge like this one.'),'after'))
g=open(R+A2+'grammar.html').read();do(A2+'grammar.html',('<main>',band('hel','Make one sentence about this city: “This is Helsinki, where …” or “That’s the cathedral, which …”','center 45%'),'before'))
do(A2+'conversations.html',(LEFT,one('wat','“That tower’s so ugly!” What do you say?'),'after'))
do(A2+'practice.html',('<main>',band('syd','No ideas? Show your visitor round this city.','center 60%'),'before'))
do(B2+'vocabulary.html',('<main>',band('par','What can you see, and what can you probably hear?','center 65%'),'before'))
do(B2+'reading.html',('<h2>Basel, Switzerland</h2>',one('bas'),'before'),('<h2>Venice, Italy</h2>',one('ven'),'before'),('<h2>Barranquilla, Colombia</h2>',one('mar'),'before'))
do(B2+'practice.html',('<main>',band('fai','Your festival can look like anything. What happens here at midnight?'),'before'))
do(C2+'listening.html',(card_end(C2+'listening.html','s1'),strip(['nyh','bik','boa','hel'],'Who would you meet in each place: Rosa, Glen, Councillor Webb, Priya or Omar?'),'after'))
do(C2+'grammar.html',(LEFT,one('boa','What’s going to happen to this harbour? Guess.'),'after'))
do(C2+'practice.html',('<main>',band('hel','Every city has a plan. What’s yours?','center 45%'),'before'))
# Unit 2 cover
p=R+'unit-02-sightseeing/opener.html';s=open(p).read()
s=re.sub(r'/\*pic\*/.*?/\*endpic\*/\n?','',s,flags=re.S).replace('</style>',f'''/*pic*/
.hero{{height:min(70vh,560px);min-height:440px;background:#dfe6f2 url("{url('syd',1280)}") center/cover no-repeat}}.hero-inner{{height:100%;align-items:flex-end}}
.hero-caption{{box-shadow:none}}@media(max-width:800px){{.hero{{height:auto;min-height:460px}}.hero-inner{{justify-content:flex-end;min-height:460px}}.hero-caption{{display:none}}}}
/*endpic*/
</style>''',1)
s=re.sub(r'<div class="hero-caption">.*?</div>(?=</section>)','',s,flags=re.S).replace('</article></div></section>',f'</article></div><div class="hero-caption">{cred("syd")}</div></section>',1);open(p,'w').write(s)
# Recordings come from Google Drive
import glob
for f in glob.glob(R+'unit-0[12]*/**/*.html',recursive=True):
    s=open(f).read();n=s
    n=re.sub(r'The recording is being made in Google AI Studio\. Until it is here, your teacher (reads|says) ([^<]*)',r'Your teacher plays the recording in the lesson, or \1 \2',n)
    n=n.replace('Google AI Studio, ','').replace('Offer the painting from Listening 1 or the one in the coursebook, page 12','Offer one of the four pictures on the page').replace('offer the painting from Listening 1 or the one in the coursebook, page 12','offer one of the four pictures on the page')
    if n!=s:open(f,'w').write(n)

# Teacher's Book: what to ask about each picture
def tb(folder,link,text):
    p=R+folder+'/teacher/lesson-plan.html';s=open(p).read();a=f'<a href="../student/{link}">Open this exercise on the student page →</a></p>'
    assert a in s,(folder,link)
    s=s.replace(a,a+f'{O}<p class="ex-intro" style="background:#fff8dc;padding:10px 14px"><b>🖼 Picture.</b> {text}</p>{C}',1);open(p,'w').write(s)
F1,F2='unit-01-entertainment/','unit-02-sightseeing/'
for f in(F1+'1b-its-a-big-world-out-there',F1+'1c-in-the-picture',F2+'2a-ill-show-you-round',F2+'2b-a-carnival-atmosphere',F2+'2c-a-welcome-change'):
    p=R+f+'/teacher/lesson-plan.html';s=open(p).read();s=re.sub(re.escape(O)+'.*?'+re.escape(C),'',s,flags=re.S);open(p,'w').write(s)
tb(F1+'1b-its-a-big-world-out-there','vocabulary.html#s1','Before you match: “What are they watching? How do you know?” For example: <mark>a comedy, because everybody is smiling</mark>. Come back after Vocabulary 2: “Now describe that film with three new phrases.”')
tb(F1+'1c-in-the-picture','vocabulary.html#s2','Possible answers: A <mark>abstract, bold</mark> · B <mark>atmospheric, subtle</mark> · C <mark>domestic, realistic</mark> · D <mark>dramatic, bold</mark>. Other answers are fine with a reason.')
tb(F1+'1c-in-the-picture','practice.html#s1','If the student can’t choose, offer one of the four pictures: a man in the fog, a night sky, The Scream or The Milkmaid.')
tb(F2+'2a-ill-show-you-round','vocabulary.html#s1','Possible answers: A <mark>high-rise, residential</mark> · B <mark>historic, stunning, trendy</mark> · C <mark>hideous</mark> (or not?) · D <mark>stunning</mark>. Ask: “Which one would you knock down?”')
tb(F2+'2a-ill-show-you-round','conversations.html#s1','Point to the tower and say: “It’s so ugly!” The student agrees with another word: <mark>Yeah, it’s hideous.</mark>')
tb(F2+'2a-ill-show-you-round','practice.html#s1','If the student has no place in mind, use the picture of Sydney: the opera house, the bridge, the ship.')
tb(F2+'2b-a-carnival-atmosphere','vocabulary.html#s1','“What can you see? What can you probably hear?” For example: <mark>costumes, a parade, a crowd; drums and a sound system</mark>.')
tb(F2+'2b-a-carnival-atmosphere','reading.html#s1','Before the student reads: “Look at the three pictures only. Which carnival is the quietest?”')
tb(F2+'2c-a-welcome-change','listening.html#s1','Possible answers: A, café terraces: <mark>Rosa</mark>, or Glen, who lives in the old town · B, city bikes: <mark>Priya</mark> · C, fishing boat: <mark>Omar</mark> · D, city centre: <mark>Councillor Webb</mark>.')
tb(F2+'2c-a-welcome-change','grammar.html#s1','“What’s going to happen to this harbour?” For example: <mark>They’re going to build a hotel. It’s bound to change.</mark>')
