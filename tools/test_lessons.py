import asyncio,os,re,functools,threading,http.server
from playwright.async_api import async_playwright
ROOT='/home/claude/outcomes-b2-3rd-edition'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
B='http://127.0.0.1:8123/units/unit-02-sightseeing/';L=B+'2a-ill-show-you-round/'
U='http://127.0.0.1:8123/units/unit-01-entertainment/';D=B+'2b-a-carnival-atmosphere/';P=[B+'opener.html',D+'teacher/lesson-plan.html',B+'2c-a-welcome-change/teacher/lesson-plan.html',B+'2c-a-welcome-change/teacher/listening-script.html',U+'1b-its-a-big-world-out-there/teacher/lesson-plan.html',U+'1c-in-the-picture/teacher/lesson-plan.html']+[D+'student/'+f+'.html' for f in('vocabulary','reading','practice')]+[B+'2c-a-welcome-change/student/'+f+'.html' for f in('listening','grammar','practice')]+[U+'1b-its-a-big-world-out-there/student/'+f+'.html' for f in('vocabulary','practice')]+[U+'1c-in-the-picture/student/'+f+'.html' for f in('vocabulary','listening','grammar','practice')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':1280,'height':900})
    await c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort())
    g=await c.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
    links=set();ids={}
    for u in P:
      await g.goto(u);n='_'.join(u.split('/')[-3:])
      ids[u]=await g.evaluate("[...document.querySelectorAll('[id]')].map(e=>e.id)");assert len(ids[u])==len(set(ids[u])),('dup',n)
      links|={h for h in await g.evaluate("[...document.links].map(a=>a.href)")}
      res=''
      if await g.locator('[data-a]').count():
        await g.evaluate("""()=>document.querySelectorAll('[data-a]').forEach(e=>{e.value='zzz';if(e.tagName=='SELECT')e.selectedIndex=0;})""")
        for x in await g.locator('[data-check]').all(): await x.click()
        bad=await g.locator('.bad').count()
        await g.evaluate("""()=>document.querySelectorAll('[data-a]').forEach(e=>{e.value=e.dataset.a.split('|')[0].replace("'","’");e.dispatchEvent(new Event('input'))})""") if False else None
        for e in await g.locator('[data-a]').all():
          a=(await e.get_attribute('data-a')).split('|')[0]
          if await e.evaluate("e=>e.tagName")=='SELECT': await e.select_option(a)
          else: await e.fill(a.replace("'","’").capitalize())
        for x in await g.locator('[data-check]').all(): await x.click()
        good=await g.locator('.good').count();tot=await g.locator('[data-a]').count()
        await g.reload();kept=await g.evaluate("[...document.querySelectorAll('[data-a]')].filter(e=>e.value).length")
        res=f'wrong flagged {bad}/{tot}, right {good}/{tot}, kept {kept}'
      rv=0
      for x in await g.locator('[data-reveal]').all():
        await x.click();rv+=1;assert await x.evaluate("e=>getComputedStyle(e.closest('.ex').querySelector('.answers')).display")!='none'
      await g.screenshot(path=f'/home/claude/build/{n}.png',full_page=True)
      if n.endswith('practice.html') and '2b' in n:
        await g.click('#go');await g.wait_for_timeout(1300);res+=' timer '+await g.inner_text('#time');await g.check('#t1');res+=' '+await g.inner_text('#count')
      await g.set_viewport_size({'width':375,'height':800});ov=await g.evaluate("document.documentElement.scrollWidth-innerWidth")
      await g.screenshot(path=f'/home/claude/build/m_{n}.png',full_page=True);await g.set_viewport_size({'width':1280,'height':900})
      print(n,res,'reveals',rv,'overflow',ov)
    for h in sorted(links):
      if '127.0.0.1' not in h: continue
      u,_,f=h.partition('#');r=await c.request.get(u)
      if r.status!=200: print('BROKEN',h)
      if f and u in ids and f not in ids[u]: print('NO ANCHOR',h)
    print(len(links),'links; errors',errs);await b.close()
asyncio.run(main())
