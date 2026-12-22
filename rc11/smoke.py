from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,os
root=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=browser.new_page(viewport={'width':360,'height':800},is_mobile=True,has_touch=True,device_scale_factor=1,reduced_motion='reduce',locale='de-DE')
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 def handle(route):
  rel=route.request.url.split('/assets/game/',1)[-1].split('?',1)[0];f=root/rel
  if f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
  else:route.abort()
 page.route('**/*',handle);page.goto('https://appassets.androidplatform.net/assets/game/index.html')
 page.wait_for_function('typeof LOADED!=="undefined" && LOADED && CASES.length===1426')
 assert page.locator('#case-progress').get_attribute('aria-valuemax')=='1400'
 assert page.evaluate('LVS.reduce((s,l)=>s+listOf(l).length,0)')==1400
 assert page.evaluate('MON.dailyLimit()')==3
 page.locator('#rewards-nav').click();page.locator('#claim-gift').click()
 assert page.evaluate('MON.bank()')==0
 assert page.evaluate('demoState().giftMarks')==1
 assert page.locator('#claim-gift').is_disabled()
 page.screenshot(path='rc10-gifts.png');page.locator('#cl').click()
 assert page.evaluate('MON.freeForCase(CASES[ci].id)')==1
 page.locator('#hint').click()
 assert page.evaluate('MON.freeForCase(CASES[ci].id)')==0
 assert page.evaluate('MON.freeLeft()')==2
 page.locator('#hint').click()
 assert page.locator('#vid').is_visible()
 page.locator('#vid').click()
 page.locator('#adok').wait_for(timeout=12000)
 page.locator('#adok').click()
 page.wait_for_function('S.hints === 2')
 assert page.evaluate('MON.freeLeft()')==2
 assert page.evaluate('MON.bank()')==0
 assert page.evaluate('MON.videosLeft()')==1
 page.locator('#specials-nav').click();assert page.locator('[data-special="1400"]').inner_text()=='Gesperrt'
 page.locator('[data-special="1400"]').click();assert page.locator('[data-demo="pass"]').is_visible()
 page.screenshot(path='rc10-shop.png')
 page.locator('[data-demo="pass"]').click();assert page.evaluate('MON.dailyLimit()')==8
 assert page.evaluate('MON.adfree()') is True
 page.locator('[data-demo="tips35"]').click();assert page.evaluate('MON.bank()')==35
 page.locator('[data-demo="pack"]').click()
 page.locator('[data-demo="skin"]').click();page.locator('[data-demo="theme-gold"]').click()
 assert page.locator('body').get_attribute('data-detective-theme')=='gold'
 page.locator('#cl').click();page.locator('#specials-nav').click()
 assert page.locator('[data-special="1400"]').inner_text()=='Spielen'
 page.screenshot(path='rc10-specials.png')
 page.locator('[data-special="1400"]').click()
 assert page.evaluate('CASES[ci].id')==1400
 assert page.locator('#ctitle').inner_text()=='Der Mitternachtsexpress'
 page.evaluate('''() => {S.pos=CASES[ci].sol.map(x=>x.slice());render();check()}''')
 page.locator('[data-a="'+str(page.evaluate('CASES[ci].murderer'))+'"]').click()
 assert page.evaluate('done[1400]===1')
 assert page.locator('#case-progress').get_attribute('aria-valuenow')=='0'
 page.locator('#cl').click()
 page.reload();page.wait_for_function('LOADED && CASES.length===1426')
 assert page.evaluate('MON.dailyLimit()')==8
 assert page.evaluate('demoState().casePack') is True
 assert page.evaluate('MON.bank()')==35
 assert page.evaluate('done[1400]===1')
 assert page.evaluate('D.on=false; O.on=false; duelHintsLeft()')==1
 page.locator('#pass-shop').click();page.locator('[data-demo="endpass"]').click()
 assert page.evaluate('MON.dailyLimit()')==3
 assert page.evaluate('!specialAccessible(CASES.find(c=>c.id===1400))')
 assert page.evaluate('specialAccessible(CASES.find(c=>c.id===1404))')
 assert not errors,errors
 print('RC10 gift idempotence, pass, purchases, themes, cases, saved state and equal duel hints passed')
 browser.close()
