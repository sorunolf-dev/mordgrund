"""Private commercial-feature preview after RC9. Never enables Google Play billing or AdMob."""
from pathlib import Path
import sys,json,re
SRC=Path(__file__).resolve().parent
PROJECT=Path(sys.argv[1]).resolve();ROOT=PROJECT/'app/src/main/assets/game';p=ROOT/'index.html';s=p.read_text()
def replace(a,b):
 global s
 assert a in s,a[:150]
 s=s.replace(a,b,1)
replace('Krimi-Logikrätsel · RC9','Krimi-Logikrätsel · RC10')
replace('  <figure class="title-cover"', '''  <nav class="feature-nav" aria-label="Specials und Shop"><button id="specials-nav" type="button">Specials</button><button id="rewards-nav" type="button">Geschenke</button><button id="pass-shop" type="button">Ermittlerpass</button></nav>
  <figure class="title-cover"''')
replace('function validCaseId(k){return /^(0|[1-9]\\d{0,3})$/.test(k)&&Number(k)<1400}', 'function validCaseId(k){return /^(0|[1-9]\\d{0,3})$/.test(k)&&Number(k)<1419}')
replace('const listOf=lv=>CASES.map((c,k)=>c.level===lv?k:-1).filter(k=>k>=0);','const listOf=lv=>CASES.map((c,k)=>!c.special&&c.level===lv?k:-1).filter(k=>k>=0);')
replace('const label=i=>i===daily?', 'const label=i=>CASES[i].special?P("Spezialakte","Special case")+" · "+L(CASES[i].level):i===daily?')
replace('const stepIdx=(i,d)=>{const L=', 'const stepIdx=(i,d)=>{if(CASES[i].special)return null;const L=')
replace('CASES.map((_,k)=>k).filter(k=>k!==i)', 'CASES.map((c,k)=>c.special?-1:k).filter(k=>k>=0&&k!==i)')
# Keep normal-catalog progress unchanged.
s=s.replace('CASES.filter(c=>done[c.id]).length','CASES.filter(c=>!c.special&&done[c.id]).length').replace('CASES.length)+(streak()', 'CASES.filter(c=>!c.special).length)+(streak()')
s=s.replace('String(CASES.length));p.setAttribute("aria-valuenow"', 'String(CASES.filter(c=>!c.special).length));p.setAttribute("aria-valuenow"').replace('Math.max(1,CASES.length))+"%"','Math.max(1,CASES.filter(c=>!c.special).length))+"%"')
s=s.replace('L("von {0}",CASES.length)', 'L("von {0}",CASES.filter(c=>!c.special).length)')
s=s.replace('solved:Object.keys(done).length','solved:baseSolved()')
replace('const SHOP_PREVIEW=false,NAT=null; // Closed-test build: no artificial rewards or payments.', 'const SHOP_PREVIEW=false,NAT=null; // Native payments and ads disabled. RC10 explicit local test controls below.')
replace('const MON={', (SRC/'premium.js').read_text()+'\nconst MON={')
replace('adfree(){return this.legacy()||this.plus()}', 'adfree(){return this.legacy()||this.plus()||passActive()||demoState().permanent}')
replace('dailyLimit(){return this.plus()?PLUS_HINTS:FREE_HINTS}', 'dailyLimit(){return passActive()?8:this.plus()||demoState().permanent?PLUS_HINTS:FREE_HINTS}')
replace('bank:()=>Math.max(0,Math.floor(Number(ls.get("tr-bank",0))||0))', 'bank:()=>safeInt(ls.get("tr-bank",0))+demoState().paidTips+demoState().giftTips')
replace('if(this.bank()>0){ls.set("tr-bank",this.bank()-1);return true}return false}', 'const original=safeInt(ls.get("tr-bank",0));if(original>0){return ls.set("tr-bank",original-1)}const d=demoState();if(d.giftTips>0){d.giftTips--;return demoSave(d)}if(d.paidTips>0){d.paidTips--;return demoSave(d)}return false}')
# Retain old shop as source history, but replace its entry point; no legacy purchase buttons are reachable.
replace('function shop(){\n  if(NATIVE_ANDROID)', 'function shop(){demoShop()}\nfunction legacyShop(){\n  if(NATIVE_ANDROID)')
replace('function load(i,keep){\n  ci=i;', 'function load(i,keep){\n  if(!CASES[i]||!specialAccessible(CASES[i]))i=0;\n  ci=i;')
replace('catalog.some(c=>String(c.id)===id&&saves[id].p.length===c.rooms.length)', 'catalog.some(c=>String(c.id)===id&&specialAccessible(c)&&saves[id].p.length===c.rooms.length)')
# Special cases retain German/English authored story rather than generating generic story from a template.
replace('const sp=TR.special&&TR.special[c.id];', 'if(c.special){x.title=c.title_en||c.title;x.story=c.story_en||c.story;return x}\n  const sp=TR.special&&TR.special[c.id];')
replace('recordStat(cs.level,s,S.errs,S.hints);const stars=starsFor(S.errs,S.hints);giveStars(cid(ci),stars);', 'if(!cs.special)recordStat(cs.level,s,S.errs,S.hints);const stars=starsFor(S.errs,S.hints);giveStars(cid(ci),stars);registerChampionship(cs,stars);')
replace('const go=f=>()=>{if(isDaily){f();return}afterSolve(f,cs.level)};', 'const go=f=>()=>{if(isDaily||cs.special){f();return}afterSolve(f,cs.level)};')
# Ensure multiplayer remains fair and compatible only within this build (no mixing puzzle revisions).
replace('const DUEL_PREFIX="design-preview-duel-v4-";','const DUEL_PREFIX="design-preview-duel-rc10-";')
replace('cs:num(p.cs,0,CASES.length-1)', 'cs:num(p.cs,0,1399)')
replace('if(b.dataset.m==="o"){if(O.on)', 'if(b.dataset.m!=="1"&&CASES[ci].special){load(0)}\n  if(b.dataset.m==="o"){if(O.on)')
# The native online capability remains unchanged; do not activate any backend.
replace('!validCaseId(String(c.id))||ids.has(c.id)', '!validCaseId(String(c.id))||c.id>=1400||ids.has(c.id)')
# Extras are appended only after validating the exact 1400-case base catalog.
specials=json.loads((ROOT/'special-cases.json').read_text());assert len(specials)==19
replace('let LOADED=false;','const EXTRA_CASES='+json.dumps(specials,ensure_ascii=False,separators=(',',':'))+';\nlet LOADED=false;')
replace('d.cases=d.cases.map(trCase);', 'd.cases=d.cases.concat(EXTRA_CASES).map(trCase);')
s=s.replace('T&&d.cases.length===1400','T&&d.cases.length===1419').replace('if(d.cases.length===1400){','if(d.cases.length===1419){')
replace('trStatic();fxUi();musicUi();', '''trStatic();fxUi();musicUi();applyDemoTheme();boostPassWeek(demoState());
$("specials-nav").textContent=P("Specials","Specials");$("rewards-nav").textContent=P("Geschenke","Gifts");$("pass-shop").textContent=P("Ermittlerpass","Detective pass");
$("specials-nav").onclick=specialsView;$("rewards-nav").onclick=rewardView;$("pass-shop").onclick=demoShop;''')
# The info panel is updated dynamically because the permanent ad-free upgrade and pass have different daily limits.
replace('Solo: 3 Gratis-Tipps täglich. Werbefrei: 5 Tipps täglich und einmalig 20 Extra-Tipps. Weitere Tipps gibt es im Shop. Im Duell haben beide je 2 Tipps pro Runde, unabhängig von Käufen.', 'Solo: 3 Gratis-Tipps täglich. Dauerhaft werbefrei: 5 Tipps täglich und einmalig 20 Extra-Tipps. Ermittlerpass: 8 tägliche Tipps. Im Duell haben beide je 2 Tipps pro Runde, unabhängig von Käufen. Alle Kaufangebote in RC10 sind kostenlose Simulationen.')
replace('function onlineStart(prefill=pendingInvite){','function onlineStart(prefill=pendingInvite){if(CASES[ci].special)load(0);')
replace('!Number.isInteger(k)||!CASES[k]||!Number.isInteger(rd)', '!Number.isInteger(k)||!CASES[k]||CASES[k].special||!Number.isInteger(rd)')
replace('"tr-adfree-v2","tr-rewarded-v2"])localStorage.removeItem(key);','"tr-adfree-v2","tr-rewarded-v2","tr-rc10-demo-v1"])localStorage.removeItem(key);')
p.write_text(s)
css=ROOT/'design.css';css.write_text(css.read_text()+'\n'+(SRC/'premium.css').read_text())
sw=ROOT/'sw.js';sw.write_text(sw.read_text().replace('mordgrund-preview-rc9','mordgrund-preview-rc10'))
g=PROJECT/'app/build.gradle';g.write_text(g.read_text().replace("'.rc9test'","'.rc10test'").replace("'-rc9-debug'","'-rc10-debug'"))
g=PROJECT/'app/src/main/res/values/strings.xml';g.write_text(g.read_text().replace('RC9 Test','RC10 Test'))
