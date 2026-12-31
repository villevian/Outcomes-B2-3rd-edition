"""Photo layout as in Tamara's cabinet (ge-tamara): photo header, picture steps, photo bands, vocabulary photo cards.
Run it last: after gen.py (Units 3-16) and images.py (Units 1-2). Safe to run again."""
import re,glob,os,hashlib,html
from urllib.parse import quote
import pics,ptasks as PTK
ROOT='/home/claude/outcomes-b2-3rd-edition/';R=ROOT+'units/'
ns={};exec(re.search(r"^T=.*?^P=dict\(.*?\)\)$",open('images.py').read().replace("import","#import"),re.S|re.M)[0] if False else re.search(r"P=dict\(.*?'The fair in Münster, Germany'\)\)",open('images.py').read(),re.S)[0],ns)
P={}
for k,(path,a,l,alt,n) in ns['P'].items(): P[k]=dict(base=pics.T+path,file=path.split('/')[-1],author=a,lic=l,alt=alt,name=n)
P.update(pics.P)
NEW='''pain|Painted_Ladies_San_Francisco_January_2013_panorama_2.jpg|King of Hearts|CC BY-SA 3.0|A row of colourful old family houses|San Francisco
viln|Vilnius_CBD.jpg|Y1337|CC BY-SA 4.0|Tall modern towers in a city centre|Vilnius
mans|Palacio_de_Sobrellano,_Comillas.jpg|Rodelar|CC BY-SA 3.0|A palace with a big garden|Comillas, Spain
roth|Rothenburg_BW_4.JPG|Berthold Werner|public domain|An old town street with a tower|Rothenburg, Germany
schl|Schloss_Neuschwanstein_(45_mm).jpg|AuHaidhausen|CC BY 4.0|A white castle in the mountains|Neuschwanstein, Germany
shor|View_from_Curtain_Road,_Shoreditch.jpg|DanielMichaelPerry|CC BY 4.0|A street in a fashionable part of London|Shoreditch, London
bost|Boston_City_Hall_(54958978424).jpg|ajay_suresh|CC BY 4.0|A huge grey concrete building|Boston City Hall
dorn|Dornstetten-p01_crop.JPG|Traveler100|CC BY-SA 3.0|Very old houses with wooden frames|Dornstetten, Germany
capr|House_painters_in_Capri_(cropped).jpg|Jorge Royan|CC BY-SA 3.0|Painters working on a white house|Capri, Italy
pick|Policemen_apprehend_a_pickpocket_taking_a_license_from_a_pub_Wellcome_V0019439.jpg|Wellcome Collection|CC BY 4.0|An old drawing of a thief caught by the police|A pickpocket, old print
demo|House_at_Gilmour_RD_being_demolished_b.jpg|Celco85, Georgfotoart|CC BY-SA 4.0|A house being destroyed by a machine|A demolition
flor|Café_de_Flore.jpg|Arnaud 25|public domain|A café on a street corner|Café de Flore, Paris
bura|Burano_Venice_17.jpg|kallerna|CC BY-SA 4.0|Bright houses along a canal|Burano, Italy
guid|Tour_Guide.jpg|Si Griffiths|CC BY-SA 3.0|A guide talks to a group of visitors|A tour guide
posi|Positano_Sunset.JPG|JeCCo|CC BY 4.0|Houses on a hill above the sea at sunset|Positano, Italy
cast|Castle_combe_cotswolds.jpg|Saffron Blaze|CC BY-SA 3.0|Small stone houses in a village|Castle Combe, England
hall|Hallstatt_-_Zentrum_.JPG|C.Stadler/Bwag|CC BY-SA 4.0|A village by a lake under a mountain|Hallstatt, Austria
brug|Brügge_Blick_vom_Belfried_4.jpg|Zairon|CC BY-SA 4.0|Red roofs of an old city from above|Bruges, Belgium
cube|GraphyArchy_-_Wikipedia_00096.jpg|GraphyArchy|CC BY-SA 4.0|Unusual modern houses shaped like cubes|Cube houses, Rotterdam
albe|Alberobello_con_il_drone.jpg|ParisTaras|CC BY-SA 4.0|White houses with round stone roofs|Alberobello, Italy'''
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
for l in NEW.splitlines()+open(HERE+'newpics.txt').read().split('\n'):
    if not l: continue
    k,f,a,li,alt,n=l.split('|');m=hashlib.md5(f.encode()).hexdigest();q=quote(f,safe="()!*,'~");P[k]=dict(file=q,author=a,lic=li,alt=alt,name=n,base=f'{pics.T}{m[0]}/{m[:2]}/{q}')
P['coll']=dict(local='u1a_collage.jpg',alt='A collage: a singer, friends at the cinema, a reader',name='',author='',lic='')
USED=[]
def url(k,w):
    p=P[k]
    if 'local' in p: return p['local']
    if k not in USED: USED.append(k)
    return f"{p['base']}/{w}px-{p['file']}"
def img(k,w,a=None): return f'<img src="{url(k,w)}" alt="{html.escape(P[k]["alt"] if a is None else a)}" loading="lazy" decoding="async"'+('' if 'local' in P[k] else f' onerror="this.onerror=null;this.src=\'https://commons.wikimedia.org/wiki/Special:FilePath/{P[k]["file"]}?width=500\'"')+'>'
CSS='''/*ps*/
.crumb,main,.vocab-toggle-wrap,nav.steps,.nav-foot,.cred,.hero-in,.photo-band,body.layout-horizontal main,body.layout-horizontal .crumb,body.layout-horizontal .nav-foot,body.layout-horizontal .vocab-toggle-wrap,body.layout-horizontal .photo-band{max-width:min(94vw,1900px)!important;width:100%;box-sizing:border-box;padding-left:0!important;padding-right:0!important;margin-left:auto!important;margin-right:auto!important}
.crumb{padding-bottom:14px}
.hero{position:relative;height:clamp(420px,27vw,640px);overflow:hidden;background:#fff4cc}.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero-in{position:relative;height:100%;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding-bottom:32px}
.hero-t{background:#fff;border-left:10px solid var(--yellow);padding:26px 38px 30px;max-width:62%}.hero .lesson-title{font-size:clamp(32px,3.4vw,64px);line-height:1.06;margin:0}
.hero .lesson-outcomes{background:#fff;width:min(380px,34%);max-width:none;border:0;border-left:4px solid var(--yellow);box-sizing:border-box}
.vocab-toggle-wrap{padding-top:16px;margin-top:0!important;margin-bottom:0!important}
nav.steps{position:sticky;top:0;z-index:20;background:var(--bg,#faf9f6);display:flex;gap:10px;padding:16px 0 14px!important;overflow-x:auto}
nav.steps a{flex:1 0 190px;height:68px;box-sizing:border-box;display:flex;align-items:center;gap:12px;padding-right:12px;background:#fff;border:1px solid var(--line,#e8e8e8);font-size:14px;font-weight:700;line-height:1.25;color:#1a1a1a;text-decoration:none;overflow:hidden}
nav.steps a img{width:72px;height:100%;object-fit:cover;flex:none}nav.steps a small{display:block;font-size:12px;color:#8a6a00;font-weight:800}nav.steps a span{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
nav.steps a:hover{border-color:var(--yellow-dark,#D9A700)}nav.steps a.on{background:var(--yellow,#F2B900);border-color:var(--yellow-dark,#D9A700)}nav.steps a.on small{color:#1a1a1a}
main{padding-top:26px!important}html{scroll-padding-top:110px}body.layout-horizontal .work-area-left{top:104px;max-height:calc(100vh - 120px)}
body.layout-horizontal .work-area{grid-template-columns:minmax(340px,32%) minmax(0,1fr)}
.band{display:grid;gap:12px;margin:0 0 28px;height:clamp(200px,17vw,380px)}.band.b2{grid-template-columns:1.4fr 1fr}.band.b3{grid-template-columns:1.3fr 1fr 1fr}.band.b4{grid-template-columns:repeat(4,1fr)}
.band figure{position:relative;margin:0;overflow:hidden;min-width:0;min-height:0}.band img{width:100%;height:100%;object-fit:cover;display:block}.band figcaption{position:absolute;left:0;bottom:0;background:#fff;font-size:13px;padding:6px 12px}
.pcs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),260px));gap:16px;margin-bottom:22px;grid-column:1/-1}.pc{background:#fff;border:1px solid var(--line,#e8e8e8);display:flex;flex-direction:column}.pc .ph{aspect-ratio:3/2;overflow:hidden}.pc img{width:100%;height:100%;object-fit:cover;display:block}
.pc .tx{padding:12px 14px 14px;font-size:14px;line-height:1.5}.pc .tx b{display:block;font-size:16.5px;line-height:1.3}.pc .vt-gloss{display:block;margin-top:3px}
.vocab-toggle-panel>div:has(.vt-group-head):not(:has(.vt-item:not([hidden]))){display:none}
.cred{margin:0 auto 24px;font-size:12.5px;color:#6b6b6b}.cred summary{cursor:pointer;min-height:32px}.cred ul{columns:2;padding-left:18px}.cred a{color:inherit}
@media(max-width:1100px){body.layout-horizontal .work-area{display:block}body.layout-horizontal .work-area-left{max-height:none}}
@media(max-width:860px){.crumb,main,.vocab-toggle-wrap,nav.steps,.nav-foot,.cred,.photo-band,body.layout-horizontal main,body.layout-horizontal .crumb,body.layout-horizontal .nav-foot,body.layout-horizontal .vocab-toggle-wrap,body.layout-horizontal .photo-band{max-width:100%!important;padding-left:16px!important;padding-right:16px!important}
.hero{height:auto}.hero>img{position:static;height:230px;display:block}.hero-in{max-width:100%!important;flex-direction:column;align-items:stretch;gap:0;padding:0!important}.hero-t{max-width:none;padding:18px 16px}.hero .lesson-outcomes{width:100%;border-left:10px solid #fff4cc}
nav.steps a{flex:none;width:158px;height:54px;font-size:12.5px}nav.steps a img{width:46px}.band,.band.b2,.band.b3{height:190px;grid-template-columns:1fr}.band figure:nth-child(n+2){display:none}.band.b4{grid-template-columns:1fr 1fr;height:260px}.band.b4 figure:nth-child(n){display:block}.pcs{grid-template-columns:1fr 1fr;gap:10px}.pc .tx{padding:9px 10px}.pc .tx b{font-size:15px}.cred ul{columns:1}}
/*endps*/'''
KIND={'vocabulary':'Vocabulary','listening':'Listening','grammar':'Grammar','listening-2':'Listening 2','conversations':'Conversations','practice':'Speaking','reading':'Reading','speaking':'Speaking'}
ORDER={'1A':['listening','grammar','vocabulary','listening-2','conversations','practice'],'1B':['vocabulary','practice'],'1C':['vocabulary','listening','grammar','practice'],'2A':['vocabulary','listening','grammar','conversations','practice'],'2B':['vocabulary','reading','practice'],'2C':['listening','grammar','practice']}
# lesson: header photo, its position, one photo per step
L={'1A':('coll','50% 35%',['aud','mic','pop','talk','lift','back']),'1B':('aud','50% 60%',['pop','talk']),'1C':('gog','50% 40%',['kan','fri','tur','mun']),
'2A':('bura','50% 55%',['pain','bri','roth','bost','guid']),'2B':('ven','50% 40%',['par','bas','fai']),'2C':('nyh','50% 60%',['boa','hel','bik']),
'3A':('cork','50% 45%',['pegs','torch','tap','cork']),'3B':('hoard','50% 50%',['shoes','hoard','clock','bag']),'3C':('shoes','50% 50%',['shoes','phone','proto','talk']),
'4A':('shop','50% 45%',['shop','riga','veg','talk']),'4B':('water','50% 50%',['water','volun','sunf','bees']),'4C':('volun','50% 60%',['volun','mic','graf','bikel']),
'5A':('climb','50% 50%',['knit','run','climb','para']),'5B':('run','50% 30%',['run','ball','clock','talk']),'5C':('para','50% 40%',['para','climb','run','mic']),
'6A':('hotel','50% 60%',['hostel','tents','hotel','van']),'6B':('riga','50% 60%',['bag','back','tea','talk']),'6C':('tap','50% 50%',['tap','phone','proto','hotel']),
'7A':('light','50% 60%',['hail','fog','flood','light']),'7B':('fox','50% 40%',['racc','hedge','fox','bees']),'7C':('sunf','50% 40%',['bonsai','sunf','veg','hamm']),
'8A':('cams','50% 40%',['graf','cams','lift','cells']),'8B':('riga','50% 40%',['riga','graf','cams','clock']),'8C':('cells','50% 55%',['cells','lift','cams','talk']),
'9A':('cowork','50% 50%',['cowork','phone','clock','talk']),'9B':('bees','50% 35%',['bees','knit','proto','mic']),'9C':('mic','50% 35%',['mic','cowork','bulb','talk']),
'10A':('ball','50% 45%',['cake','ball','wed','talk']),'10B':('lift','50% 60%',['lift','wed','clown','talk']),'10C':('talk','50% 40%',['talk','cake','tea','ball']),
'11A':('van','50% 55%',['van','jam','phone','bag']),'11B':('back','50% 35%',['back','riga','hamm','mic']),'11C':('jam','50% 60%',['jam','bikel','van','cams']),
'12A':('tea','50% 55%',['tea','phone','clock','hamm']),'12B':('clown','50% 40%',['clown','ball','tea','mic']),'12C':('xray','50% 50%',['xray','bag','hotel','talk']),
'13A':('wed','50% 40%',['wed','phone','back','talk']),'13B':('hamm','50% 60%',['hamm','tea','clock','sunf']),'13C':('hara','50% 40%',['hara','wed','cake','mic']),
'14A':('atm','50% 50%',['atm','phone','shop','talk']),'14B':('pig','50% 45%',['pig','stall','atm','sunf']),'14C':('lott','50% 45%',['lott','pig','ball','mic']),
'15A':('bors','50% 50%',['bors','veg','wok','varen']),'15B':('ramen','50% 50%',['ramen','varen','wok','pop']),'15C':('veg','50% 50%',['waste','street','veg','mic']),
'16A':('phone','50% 50%',['phone','cowork','clock','talk']),'16B':('stall','50% 45%',['stall','bees','proto','mic']),'16C':('bulb','50% 40%',['bulb','proto','phone','mic'])}
CARDS={}
# only words that a picture explains at once; abstract words stay as text
for l in open(HERE+'cards.txt'):
    c,v=l.strip().split('|');CARDS[c]=dict(x.split('=') for x in v.split(';'))
BANDS={('2A','vocabulary'):['pain','viln','roth'],('2A','listening'):['bri','boa','roth'],('2A','grammar'):['hall','cast'],('2A','conversations'):['schl','bost','albe'],('2A','practice'):['guid','brug','cube','posi']}
DROP={('2A','listening'),('2A','conversations'),('2A','grammar'),('2A','practice'),('2A','vocabulary')}
# SPOIL: in "guess" and "remember" tasks the header and the step photos must not show the answer
L.update({'3B':('pegs','50% 50%',['pegs','shoes','clock','bag']),'7A':('light','50% 60%',['rain','fog','flood','light']),'9C':('cowork','50% 50%',['cowork','talk','bulb','talk']),'12C':('surg','50% 40%',['wait','bag','hotel','talk']),'13C':('cake','50% 50%',['cake','wed','gran','talk']),'15B':('ramen','50% 50%',['ramen','stea','wok','pop']),'16A':('talk','50% 40%',['talk','cowork','clock','talk'])})
L['16A']=('talk','50% 40%',['talk','card','bulb','truc'])
for c,(k,ph,*_) in PTK.D.items():
    if k in('zoom','memory'): assert not set(ph)&{L[c][0],*L[c][2],*CARDS.get(c,{}).values()},c
def sub1(rx,rep,s): return re.sub(rx,lambda m:rep,s,count=1,flags=re.S)
def lesson(code,d):
    hero,pos,th=L[code];S=ORDER.get(code) or [f for f in('vocabulary','reading','listening','grammar','speaking') if os.path.exists(f'{d}/student/{f}.html')]
    T={}
    for f in S: T[f]=re.sub(r'<[^>]+>','',re.search(r'<h1 class="lesson-title">(.*?)</h1>',open(f'{d}/student/{f}.html').read(),re.S)[1]).strip().split(' — ')[0]
    for f in S:
        USED.clear();p=f'{d}/student/{f}.html';s=open(p).read()
        s=re.sub(r'/\*ps\*/.*?/\*endps\*/\n?|<nav class="steps".*?</nav>\n?|<!--B-->.*?<!--/B-->|<details class="cred">.*?</details>\n?|<div class="pcs">.*?<!--/pcs-->|/\*pt\*/.*?/\*endpt\*/\n?|<!--PT-->.*?<!--/PT-->|<script id="ptjs">.*?</script>','',s,flags=re.S)
        s=s.replace('class="vt-item" hidden','class="vt-item"')
        head=re.search(r'<header class="(?:lesson-head|hero)">.*?</header>',s,re.S)[0]
        tag=re.search(r'<div class="lesson-tag">.*?</div>',head,re.S)[0];h1=re.search(r'<h1.*?</h1>',head,re.S)[0];h1=re.sub(r' — .*?</h1>','</h1>',h1,flags=re.S);a=re.search(r'<aside.*?</aside>',head,re.S)[0]
        s=s.replace(head,f'<header class="hero"><img src="{url(hero,1280)}" alt="{html.escape(P[hero]["alt"])}" style="object-position:{pos}"><div class="hero-in"><div class="hero-t">{tag}{h1}</div>{a}</div></header>',1)
        # one header photo is enough: drop the old wide photo when it repeats
        n=int(re.match(r'\d+',code)[0])
        if n>2 or (code,f) in DROP or (code,f)==('1A','listening') or (code,f)==('1B','vocabulary'):
            s=re.sub(r'<!-- pic --><div class="photo-band">.*?<!-- /pic -->|<div class="photo-band">.*?</p></div>(?=<main>)|<!-- pic --><figure class="pic">.*?<!-- /pic -->' if (code,f) in DROP else r'<!-- pic --><div class="photo-band">.*?<!-- /pic -->|<div class="photo-band">.*?</p></div>(?=<main>)|<div class="photo-band">\s*<div class="photo-band-inner">.*?</div>\s*</div>\s*</div>','',s,count=1,flags=re.S)
        st='<nav class="steps" aria-label="Lesson sections">'+''.join(f'<a href="{g}.html"{" class=on aria-current=page" if g==f else ""}>{img(th[i%len(th)],330,"")}<span><small>{i+1} · {KIND[g]}</small>{T[g]}</span></a>' for i,g in enumerate(S))+'</nav>\n'
        if '<main>' in s: s=s.replace('<main>',st+'<main>',1)
        else: s=re.sub(r'<main\b',lambda m:st+'<main',s,count=1)
        b=BANDS.get((code,f))
        task=f=='vocabulary' and code in PTK.D
        if task: b=None
        elif not b and f=='speaking' and n>2: b=th[:3] if f=='vocabulary' else th[:0:-1][:3]
        if b: s=s.replace('<div class="work-area">',f'<!--B--><div class="band b{len(b)}">'+''.join(f'<figure>{img(x,960)}<figcaption>{P[x]["name"]}</figcaption></figure>' for x in b)+'</div><!--/B--><div class="work-area">',1) if '<div class="work-area">' in s else re.sub(r'(<main\b[^>]*>)',lambda m:m[1]+f'<!--B--><div class="band b{len(b)}">'+''.join(f'<figure>{img(x,960)}<figcaption>{P[x]["name"]}</figcaption></figure>' for x in b)+'</div><!--/B-->',s,count=1)
        if task:
            s=re.sub(r'<section class="leadin" id="s0">.*?</section>','',s,count=1,flags=re.S)
            s=s.replace('<div class="work-area">',PTK.page(code,img,None)+'<div class="work-area">',1)
            if PTK.D[code][0] in('zoom','memory'): s=s.replace('</body>',PTK.JS+'</body>')
            tp=f'{d}/teacher/lesson-plan.html';t=open(tp).read();o=re.search(r'<section class="exercise-card" id="t0">.*?</section>',t,re.S)[0]
            t=t.replace(o,PTK.tb(code,re.search(r'<p><b>You:</b> By the end of the lesson.*?</p>',o,re.S)[0]));t=re.sub(r'(<a href="#t0">)[^<]*',lambda m:m[1]+'Start · Picture task: '+PTK.K[PTK.D[code][0]][0],t);open(tp,'w').write(t)
        cs=''
        for w,k in CARDS.get(code,{}).items():
            m=re.search(r'<div class="vt-item"[^>]*><span class="vt-word">'+re.escape(w)+r'</span>(.*?)</div>',s,re.S)
            assert m,(code,f,w);s=s.replace(m[0],m[0].replace('class="vt-item"','class="vt-item" hidden') if 'hidden' not in m[0] else m[0],1)
            cs+=f'<div class="pc"><div class="ph">{img(k,500).replace("<img ",'<img style="object-position:top" ') if k in("blus","lifg","eave") else img(k,500)}</div><div class="tx"><b>{w}</b>{m[1]}</div></div>'
        if cs: s=re.sub(r'(<div class="vocab-toggle-panel" id="vocabTogglePanel" hidden>)',lambda m:m[1]+f'<div class="pcs">{cs}</div><!--/pcs-->',s,count=1)
        cr='<details class="cred"><summary>Photo credits (Wikimedia Commons)</summary><ul>'+''.join(f'<li><a href="https://commons.wikimedia.org/wiki/File:{P[k]["file"]}" target="_blank" rel="noopener">{P[k]["name"]}</a>: {P[k]["author"]}, {P[k]["lic"]}, cropped</li>' for k in USED)+'</ul></details>\n'
        if USED: s=re.sub(r'<nav class="nav-foot"',lambda m:cr+'<nav class="nav-foot"',s,count=1)
        s=s.replace('</style>',CSS+'\n'+(PTK.CSS if task else '')+'</style>',1);open(p,'w').write(s)
n=0
for code in L:
    d=glob.glob(R+f'unit-{int(re.match(r"[0-9]+",code)[0]):02}-*/{code.lower()}-*');assert len(d)==1,(code,d);lesson(code,d[0]);n+=1
print(n,'lessons')

# contact sheet with the pictures for this layout
ks=[k for k in P if k in {l.split('|')[0] for l in NEW.splitlines()+open(HERE+'newpics.txt').read().split('\n')}]
open(ROOT+'tools/pictures-2.html','w').write('<!doctype html><html lang="en"><meta charset="utf-8"><title>Pictures 2</title><style>body{font:11px sans-serif;margin:8px;display:grid;grid-template-columns:repeat(14,1fr);gap:5px}figure{margin:0}img{width:100%;height:72px;object-fit:cover;background:#eee}</style>'+''.join(f'<figure><img src="{url(k,500)}" alt="" onerror="this.onerror=null;this.style.outline=\'2px solid red\';this.src=\'https://commons.wikimedia.org/wiki/Special:FilePath/{P[k]["file"]}?width=500\'"><figcaption>{k}: {html.escape(P[k]["name"])}</figcaption></figure>' for k in ks))

# zoom check: what the student sees first in the "guess from a detail" tasks
z=''.join(f'<div style="grid-column:span 2;aspect-ratio:16/9;overflow:hidden"><img style="height:100%;transform:scale(4)" src="{url(v[1][0],960)}" alt=""></div>' for c,v in PTK.D.items() if v[0]=='zoom')
f=ROOT+'tools/pictures-2.html';t=open(f).read();open(f,'w').write(t.replace('</style>','</style>'+z,1))

import kitchen;kitchen.run(R)
