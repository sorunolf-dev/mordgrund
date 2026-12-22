from pathlib import Path
import re
r=Path('MordgrundAndroid')
p=r/'app/src/main/assets/game/index.html'
s=p.read_text()
# Preserve the existing daily allowance. Enforce one free use per case, regardless of restarting or date change.
s=s.replace('DUEL_HINTS=2','DUEL_HINTS=1')
s=s.replace('Solo: 3 Gratis-Tipps täglich. Dauerhaft werbefrei: 5 Tipps täglich und einmalig 20 Extra-Tipps. Ermittlerpass: 8 tägliche Tipps. Im Duell haben beide je 2 Tipps pro Runde, unabhängig von Käufen. Alle Kaufangebote in RC11 sind kostenlose Simulationen.','Solo: 3 Gratis-Tipps täglich, höchstens 1 pro Fall. Weitere Tipps durch freiwillige Werbung oder Kauf. Dauerhaft werbefrei: 2 zusätzliche tägliche Kauf-Tipps und einmalig 20 Extra-Tipps. Ermittlerpass: 5 zusätzliche tägliche Kauf-Tipps. Im Duell haben beide je 1 Tipp pro Runde. Alle Kaufangebote in RC11 sind kostenlose Simulationen.')
s=s.replace('8 tägliche Gratis-Tipps statt 3','8 tägliche Tipps inklusive 5 Pass-Tipps').replace('8 daily free hints instead of 3','8 daily hints including 5 pass hints')
s=s.replace('5 tägliche Tipps + einmalig 20 Extra-Tipps','5 tägliche Tipps inklusive 2 Kauf-Tipps + einmalig 20 Extra-Tipps').replace('5 daily hints + 20 bonus hints once','5 daily hints including 2 paid hints + 20 bonus hints once')
s=s.replace('Je Runde erhalten beide weiterhin 2 Tipps.','Je Runde erhalten beide 1 Tipp.').replace('both players get 2 per round.','both players get 1 per round.')
s=s.replace('Faire Duelle: Beide erhalten 2 Tipps pro Runde. Käufe bringen keinen Vorteil im Duell.','Faire Duelle: Beide erhalten 1 Tipp pro Runde. Käufe bringen keinen Vorteil im Duell.')
s=s.replace('rewardRun:0,lastWeek:', 'rewardRun:0,giftMarks:0,lastWeek:')
s=s.replace('"rewardRun","shields"','"rewardRun","giftMarks","shields"')
s=s.replace('case "rewarded":if(d.rewardedDate!==today()){d.rewardedDate=today();d.rewardedUsed=0}if(d.rewardedUsed>=2)return;d.rewardedUsed++;d.giftTips++;break;','case "rewarded":if(!creditDemoReward(d))return;hintLabel();demoShop();return;')
s=s.replace('function claimDailyGift(){','function creditDemoReward(d=demoState()){if(d.rewardedDate!==today()){d.rewardedDate=today();d.rewardedUsed=0}if(d.rewardedUsed>=VIDEO_LIMIT)return false;d.rewardedUsed++;d.paidTips++;return demoSave(d)}\nfunction claimDailyGift(){')
s=s.replace('const streak=x.rewardDate===yesterday()?x.rewardRun+1:1,amount=(streak-1)%7+1+(passActive(x)?1:0);\n x.rewardRun=streak;x.rewardDate=now;x.giftTips+=amount;', 'const streak=x.rewardDate===yesterday()?x.rewardRun+1:1,amount=(streak-1)%7+1;\n x.rewardRun=streak;x.rewardDate=now;x.giftMarks+=amount;if(passActive(x))x.paidTips++;')
s=s.replace('(next+bonus)+" "+P("Extra-Tipps","extra hints")','next+" "+P("Ermittlermarken","detective tokens")')
s=s.replace('P("Extra-Tipps werden gespeichert. Die Geschenkestrecke ist kostenlos.","Extra hints are saved. The gift track is free.")','P("Ermittlermarken gesammelt:","Detective tokens collected:")+" "+d.giftMarks+" · "+P("Sammelbelohnung – keine Gratis-Tipps.","Collectible reward – no free hints.")')
s=s.replace('toast("+"+amount+" "+P("Extra-Tipps","extra hints"))','toast("+"+amount+" "+P("Ermittlermarken","detective tokens"))')
s=s.replace('const MON={','''/* Free hints are tracked by stable case ID, separately from purchased allowances.
   The record survives restarting a case, navigation and day changes. */
const HINT_LEDGER="tr-hint-ledger-v1";
function hintCaseId(){try{return CASES[ci]?.id}catch(e){return undefined}}
function hintLedger(){
 const raw=ls.get(HINT_LEDGER,{}),old=ls.get("tr-hints",{d:"",u:0});
 const cases=objectRecord(raw.cases)?Object.fromEntries(Object.entries(raw.cases).filter(([id,v])=>validCaseId(id)&&v===true)):{};
 const fresh=raw.d===today(),legacy=!raw.d&&old.d===today()?Math.min(FREE_HINTS,safeInt(old.u)):0;
 return {d:today(),freeUsed:fresh?safeInt(raw.freeUsed,FREE_HINTS):legacy,paidUsed:fresh?safeInt(raw.paidUsed):0,cases};
}
let demoRewardBusy=false;
const MON={''')
old='''  freeLeft(){const h=ls.get("tr-hints",{d:"",u:0});return h.d===today()?Math.max(0,this.dailyLimit()-Math.max(0,Number(h.u)||0)):this.dailyLimit()},
  bank:()=>safeInt(ls.get("tr-bank",0))+demoState().paidTips+demoState().giftTips,
  hintsLeft(){return this.legacy()?Infinity:this.freeLeft()+this.bank()},
  videosLeft(){return 0},
  useHint(){if(this.legacy())return true;const left=this.freeLeft();if(left>0){const h=ls.get("tr-hints",{d:"",u:0});ls.set("tr-hints",{d:today(),u:(h.d===today()?Math.max(0,Number(h.u)||0):0)+1});return true}const original=safeInt(ls.get("tr-bank",0));if(original>0){return ls.set("tr-bank",original-1)}const d=demoState();if(d.giftTips>0){d.giftTips--;return demoSave(d)}if(d.paidTips>0){d.paidTips--;return demoSave(d)}return false},'''
new='''  freeLeft(){return Math.max(0,FREE_HINTS-hintLedger().freeUsed)},
  freeForCase(id=hintCaseId()){const s=hintLedger();return validCaseId(String(id))&&this.freeLeft()>0&&!s.cases[id]?1:0},
  paidDailyLeft(){return Math.max(0,this.dailyLimit()-FREE_HINTS-hintLedger().paidUsed)},
  dailyLeft(){return this.freeLeft()+this.paidDailyLeft()},
  bank:()=>safeInt(ls.get("tr-bank",0))+demoState().paidTips+demoState().giftTips,
  hintsLeft(id=hintCaseId()){return this.legacy()?Infinity:this.freeForCase(id)+this.paidDailyLeft()+this.bank()},
  videosLeft(){const d=demoState();return Math.max(0,VIDEO_LIMIT-(d.rewardedDate===today()?d.rewardedUsed:0))},
  useHint(id=hintCaseId()){if(this.legacy())return true;
    const ledger=hintLedger();if(this.freeForCase(id)>0){ledger.freeUsed++;ledger.cases[id]=true;return ls.set(HINT_LEDGER,ledger)}
    if(this.paidDailyLeft()>0){ledger.paidUsed++;return ls.set(HINT_LEDGER,ledger)}
    const original=safeInt(ls.get("tr-bank",0));if(original>0){return ls.set("tr-bank",original-1)}
    const d=demoState();if(d.giftTips>0){d.giftTips--;return demoSave(d)}if(d.paidTips>0){d.paidTips--;return demoSave(d)}return false},'''
assert old in s;s=s.replace(old,new)
old_reward='  async rewarded(){if(!this.videosLeft())return false;const ok=SHOP_PREVIEW?await demoAd(true):NAT&&NAT.showRewarded?!!(await NAT.showRewarded()):false;if(ok&&this.videosLeft()){const v=ls.get("tr-rewarded-v2",{d:"",u:0});ls.set("tr-rewarded-v2",{d:today(),u:(v.d===today()?Math.max(0,Number(v.u)||0):0)+1});ls.set("tr-bank",this.bank()+1);return true}return false},'
assert old_reward in s
s=s.replace(old_reward,'''  async rewarded(){if(demoRewardBusy||!this.videosLeft())return false;demoRewardBusy=true;try{const ok=await demoAd(true);return !!ok&&creditDemoReward()}finally{demoRewardBusy=false}},''')
# Shop shows global remaining allowances, while in-game shows what can actually be used on this case.
s=s.replace('MON.freeLeft()} / ${MON.dailyLimit()','MON.dailyLeft()} / ${MON.dailyLimit()').replace('MON.freeLeft()+" / "+MON.dailyLimit()','MON.dailyLeft()+" / "+MON.dailyLimit()')
s=s.replace('SHOP_PREVIEW?L("Testvideo für 1 Tipp"):L("Video ansehen für 1 Tipp")','L("Testvideo für 1 Tipp")')
s=s.replace('L("Deine täglichen Tipps sind verbraucht. Morgen gibt es neue, oder du kannst Extra-Tipps im Shop holen.")','P("Für diesen Fall ist kein Gratis-Tipp mehr verfügbar. Pro Tag gibt es 3 Gratis-Tipps, maximal 1 pro Fall. Weitere Tipps per Testvideo oder im Testshop.","No free hint is available for this case. Get 3 free hints per day, at most 1 per case. More hints via test video or the test shop.")')
s=s.replace('CASES.filter(a=>a.special===group).map','CASES.filter(a=>a.special===group).sort((a,b)=>LVS.indexOf(a.level)-LVS.indexOf(b.level)).map')
s=s.replace('"tr-rc10-demo-v1"])localStorage.removeItem','"tr-rc10-demo-v1","tr-hint-ledger-v1"])localStorage.removeItem')
# Add explicit rules near allowance; keep all new purchase buttons preview-only.
s=s.replace('<h3>${P("Einmalige Angebote","One-time offers")}</h3>', '<p class="demo-small">${P("3 Gratis-Tipps täglich · höchstens 1 je Fall.","3 free hints daily · at most 1 per case.")}</p><h3>${P("Einmalige Angebote","One-time offers")}</h3>')
p.write_text(s)
# Preserve base package guard; allow preview-only reward simulator. No native monetization.
q=r/'tests/check-package.mjs';t=q.read_text().replace(r'assert.match(js,/videosLeft\(\)\{return 0\}/);',r'assert.match(js,/async rewarded\(\).*demoAd\(true\)/);');q.write_text(t)
