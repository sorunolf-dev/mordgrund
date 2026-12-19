from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,json,os
root=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
origin='https://appassets.androidplatform.net'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=browser.new_page(viewport={'width':360,'height':800},is_mobile=True,has_touch=True,device_scale_factor=1)
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 def handle(route):
  rel=route.request.url.split('/assets/game/',1)[-1].split('?',1)[0]
  f=root/rel
  if f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
  else:route.abort()
 page.route('**/*',handle)
 page.goto(origin+'/assets/game/index.html')
 page.wait_for_function('document.querySelector("#case-progress").getAttribute("aria-valuemax") === "1400" && window.__tr?.on && window.__tr.ac.state === "running"')
 page.wait_for_timeout(500)
 assert page.locator('#music').get_attribute('aria-pressed')=='true'
 print('Auto music before gesture: running')
 page.screenshot(path='rc6-home.png',full_page=True)
 for level in ['Leicht','Mittel','Schwer','Sehr schwer','Episch','Super IQ']:
  page.locator('[data-start-level="'+level+'"]').click()
  page.locator('.pick-quick').click()
  page.wait_for_timeout(100)
  res=page.evaluate('''() => ({w:document.documentElement.scrollWidth, viewport:innerWidth, board:document.getElementById("board").getBoundingClientRect().width, cells:document.querySelectorAll("#board .cell").length})''')
  print(level,res);assert res['w']<=res['viewport'];assert res['board']<=res['viewport'];assert res['cells']>=16
 page.screenshot(path='rc6-super-iq.png',full_page=True)
 page.evaluate("window.dispatchEvent(new Event('mordgrund-background'))")
 page.wait_for_function('window.__tr.ac.state==="suspended"')
 page.evaluate("window.dispatchEvent(new Event('mordgrund-foreground'))")
 page.wait_for_function('window.__tr.on && window.__tr.ac.state==="running"')
 print('Background and resume: passed')
 page.locator('#music').click()
 page.wait_for_function('window.__tr.ac.state==="suspended"')
 page.reload()
 page.wait_for_function('window.__tr && document.querySelectorAll("#board .cell").length >= 16')
 assert page.locator('#music').get_attribute('aria-pressed')=='false'
 assert page.evaluate('window.__tr.ac === null')
 print('Music off survives reload: passed')
 assert not errors,errors
 browser.close()
