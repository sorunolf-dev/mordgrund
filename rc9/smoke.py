from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,os
root=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
origin='https://appassets.androidplatform.net'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=browser.new_page(viewport={'width':360,'height':800},is_mobile=True,has_touch=True,device_scale_factor=1, reduced_motion='reduce')
 errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 def handle(route):
  rel=route.request.url.split('/assets/game/',1)[-1].split('?',1)[0]
  f=root/rel
  if f.name=='index.html' and f.is_file():
   html=f.read_text();needle='.then(boot);\n}\n</script>';assert needle in html
   html=html.replace(needle,'.then(boot);\nwindow.__testEval=expr=>{const value=eval(expr);return typeof value==="function"?value():value};\n}\n</script>',1)
   route.fulfill(body=html,content_type='text/html; charset=utf-8')
  elif f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
  else:route.abort()
 page.route('**/*',handle);page.goto(origin+'/assets/game/index.html')
 def ev(expr):return page.evaluate('(expr)=>window.__testEval(expr)',expr)
 page.wait_for_function('document.querySelector("#case-progress").getAttribute("aria-valuemax") === "1400" && window.__tr?.on && window.__tr.ac.state === "running"')
 assert page.locator('#title-cover img').evaluate('img => img.complete && img.naturalWidth > 0')
 assert page.locator('#ctitle').evaluate('el=>el.getBoundingClientRect().top') < 220
 assert page.locator('#story').is_visible()
 assert not page.locator('#game-menu').evaluate('el=>el.open')
 page.screenshot(path='rc9-home.png')
 page.locator('#go-clues').click()
 page.wait_for_function('document.querySelector("#clue-heading").getBoundingClientRect().top < 180 && document.querySelector("#clue-heading").getBoundingClientRect().bottom > 0')
 assert page.locator('#clue-heading').evaluate('e=>document.activeElement===e')
 for level in ['Leicht','Mittel','Schwer','Sehr schwer','Episch','Super IQ']:
  page.locator('[data-start-level="'+level+'"]').click();page.locator('.pick-quick').click()
  assert ev('document.documentElement.scrollWidth <= innerWidth')
  assert page.locator('#board').evaluate('b=>b.getBoundingClientRect().width <= innerWidth')
 # Render real placed figures and verify every full first name on small and larger screens.
 for width in [320,360,412]:
  page.set_viewport_size({'width':width,'height':800})
  ev('''() => {let i=CASES.findIndex(c=>c.level==="Super IQ"&&c.people.some(n=>n.length>=6));if(i<0)i=listOf("Super IQ")[0];clearSave();$("ov").classList.remove("on");load(i);S.pos=CASES[ci].sol.map(p=>p.slice());render()}''')
  labels=page.locator('#board .token-name').evaluate_all('els=>els.map(e=>({text:e.textContent,scroll:e.scrollWidth,width:e.clientWidth}))')
  assert ev('CASES[ci].people.every(n=>[...document.querySelectorAll("#board .token-name")].some(e=>e.textContent===n))')
  assert all(t['scroll']<=t['width']+1 for t in labels), (width,labels)
  assert ev('document.documentElement.scrollWidth <= innerWidth')
 page.locator('#board').scroll_into_view_if_needed();page.screenshot(path='rc9-board.png');ev('clearSave()')
 ev("window.dispatchEvent(new Event('mordgrund-background'))");page.wait_for_function('window.__tr.ac.state==="suspended"')
 ev("window.dispatchEvent(new Event('mordgrund-foreground'))");page.wait_for_function('window.__tr.on && window.__tr.ac.state==="running"')
 page.locator('#music').click();page.wait_for_function('window.__tr.ac.state==="suspended"')
 page.reload();page.wait_for_function('window.__tr && document.querySelectorAll("#board .cell").length >= 16')
 assert page.locator('#music').get_attribute('aria-pressed')=='false'
 assert not errors,errors
 print('RC9 home, jump to hints, all difficulties, full names, scrolling, sound passed')
 browser.close()
