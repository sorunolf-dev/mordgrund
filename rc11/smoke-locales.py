from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,os
root=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 for lg in ['ja','ko','id','hi','th','vi','ar','uk']:
  page=browser.new_page(viewport={'width':320,'height':800},is_mobile=True,has_touch=True,device_scale_factor=1,locale=lg,reduced_motion='reduce')
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  def route_game(route):
   rel=route.request.url.split('/assets/game/',1)[-1].split('?',1)[0];f=root/rel
   if f.name=='index.html' and f.is_file():
    html=f.read_text();needle='.then(boot);\n}\n</script>';assert needle in html
    html=html.replace(needle,'.then(boot);\nwindow.__testEval=expr=>{const value=eval(expr);return typeof value==="function"?value():value};\n}\n</script>',1)
    route.fulfill(body=html,content_type='text/html; charset=utf-8')
   elif f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
   else:route.abort()
  page.route('**/*',route_game)
  page.goto('https://appassets.androidplatform.net/assets/game/index.html')
  def ev(expr):return page.evaluate('(expr)=>window.__testEval(expr)',expr)
  page.wait_for_function('window.__testEval && window.__testEval("LOADED && CASES.length===1426")')
  assert ev('LANG')==lg
  assert page.locator('html').get_attribute('dir')==('rtl' if lg=='ar' else 'ltr')
  ev('''() => {let i=CASES.findIndex(c=>c.level==="Super IQ"&&c.people.some(n=>n.length>=6));if(i<0)i=listOf("Super IQ")[0];load(i);S.pos=CASES[ci].sol.map(p=>p.slice());render()}''')
  assert ev('document.documentElement.scrollWidth <= innerWidth'),lg
  assert page.locator('#board').evaluate('b=>getComputedStyle(b).direction')=='ltr'
  assert ev('''() => {const e=document.querySelectorAll('#board .cell');return e[1].getBoundingClientRect().left>e[0].getBoundingClientRect().left}'''),lg
  assert ev('CASES[ci].people.every(n=>[...document.querySelectorAll("#board .token-name")].some(e=>e.textContent===n))'),lg
  for x in page.locator('#board .token-name').evaluate_all('els=>els.map(e=>({text:e.textContent,scroll:e.scrollWidth,width:e.clientWidth}))'):
   assert x['scroll']<=x['width']+1,(lg,x)
  assert ev('[...document.querySelectorAll("#clues .ct")].every(e=>e.textContent.length>0&&!/\\{[^}]+\\}|undefined/.test(e.textContent))'),lg
  page.locator('#lang').click()
  assert page.locator('[data-lg]').count()==18
  page.locator('#cl').click()
  page.locator('#pass-shop').click()
  assert page.locator('[data-demo="pass"]').is_visible()
  assert ev('document.documentElement.scrollWidth <= innerWidth'),lg
  assert not errors,(lg,errors)
  page.close()
  print(lg,'small-screen, names, clue labels, direction, language menu and pass checked',flush=True)
 browser.close()
