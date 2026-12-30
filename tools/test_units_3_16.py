import asyncio,re,functools,threading,http.server,glob
from playwright.async_api import async_playwright
ROOT='/home/claude/outcomes-b2-3rd-edition/'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8127),functools.partial(H,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8127/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':900})
    await c.route(lambda u:'127.0.0.1' not in u,lambda r:r.fulfill(status=200,content_type='image/svg+xml',body='<svg xmlns="http://www.w3.org/2000/svg" width="960" height="640"><rect width="960" height="640" fill="#9db4cf"/></svg>') if 'wikimedia' in r.request.url else r.abort())
    g=await c.new_page();errs=[];g.on('pageerror',lambda e:errs.append((g.url,str(e))))
    P=[f[len(ROOT):] for n in range(3,17) for f in glob.glob(ROOT+f'units/unit-{n:02}-*/*/*/*.html')+glob.glob(ROOT+f'units/unit-{n:02}-*/opener.html')]+['teacher.html','course-book.html']
    links=set();ids={};ov=[];tot=bad=good=kept=0;prob=[]
    for u in P:
      await g.goto(B+u);ids[B+u]=await g.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id)")
      if len(ids[B+u])!=len(set(ids[B+u])):prob.append(('dup',u))
      links|=set(await g.evaluate("[...document.links].map(a=>a.href)"))
      n=await g.locator('[data-a]').count()
      if n:
        await g.evaluate("document.querySelectorAll('[data-check]').forEach(b=>b.click())");bd=await g.locator('.bad').count()
        opts=await g.evaluate("[...document.querySelectorAll('select[data-a]')].filter(e=>[...e.options].filter(o=>o.value===e.dataset.a).length!==1).length")
        await g.evaluate("document.querySelectorAll('[data-a]').forEach(e=>{e.value=e.dataset.a;e.dispatchEvent(new Event('input',{bubbles:true}))});document.querySelectorAll('[data-check]').forEach(b=>b.click())")
        gd=await g.locator('.good').count();await g.reload();kp=await g.evaluate("[...document.querySelectorAll('[data-a]')].filter(e=>e.value).length")
        tot+=n;bad+=bd;good+=gd;kept+=kp
        if not(n==bd==gd==kp) or opts:prob.append((u,n,bd,gd,kp,opts))
      if u.endswith('speaking.html'):
        f=g.locator('.flip').first;await f.click();a=await f.inner_text();
        if a!=await f.get_attribute('data-b'):prob.append(('flip',u))
        await g.check('#t1')
        if 'Used: 1 / 8' not in await g.inner_text('#count'):prob.append(('tick',u))
      if 'undefined' in await g.inner_text('body') or re.search(r'\{|\}|Unit 2\b|\b2A\b',await g.inner_text('body')): 
        m=re.search(r'.{0,30}(\{|\}|Unit 2\b|\b2A\b).{0,30}',await g.inner_text('body'));prob.append(('text',u,m and m[0]))
      await g.set_viewport_size({'width':375,'height':800})
      if await g.evaluate("document.documentElement.scrollWidth-innerWidth")>0:ov.append(u)
      await g.set_viewport_size({'width':1280,'height':900})
    br=[]
    for h in links:
      if not h.startswith(B):continue
      u,_,f=h.partition('#')
      if (await c.request.get(u)).status!=200:br.append(h)
      elif f and u in ids and f not in ids[u]:br.append('anchor '+h)
    print(len(P),'pages; gaps',tot,'empty flagged',bad,'right',good,'kept',kept);print('broken',br[:8],len(br));print('errors',errs[:3]);print('overflow',ov[:8]);print('problems',prob[:20],len(prob));await b.close()
asyncio.run(main())
