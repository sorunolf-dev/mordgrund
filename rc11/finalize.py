from pathlib import Path
r=Path('MordgrundAndroid')
game=r/'app/src/main/assets/game'
p=game/'index.html';s=p.read_text()
s=s.replace('DUEL_PREFIX="design-preview-duel-rc10-"','DUEL_PREFIX="design-preview-duel-rc11-"')
s=s.replace('paidTips:0,giftTips:0,','paidTips:0,giftTips:0,rewardedTips:0,')
s=s.replace('"paidTips","giftTips","rewardedUsed"','"paidTips","giftTips","rewardedTips","rewardedUsed"')
s=s.replace('d.rewardedUsed++;d.paidTips++;return demoSave(d)','d.rewardedUsed++;d.rewardedTips++;return demoSave(d)')
s=s.replace('demoState().paidTips+demoState().giftTips,','demoState().paidTips+demoState().giftTips+demoState().rewardedTips,')
s=s.replace('if(d.giftTips>0){d.giftTips--;return demoSave(d)}if(d.paidTips>0)','if(d.giftTips>0){d.giftTips--;return demoSave(d)}if(d.rewardedTips>0){d.rewardedTips--;return demoSave(d)}if(d.paidTips>0)')
s=s.replace('button.onclick=()=>demoAction(button.dataset.demo);','button.onclick=async()=>{if(button.dataset.demo==="rewarded"){button.disabled=true;await MON.rewarded();hintLabel();demoShop()}else demoAction(button.dataset.demo)};',1)
# Text in the hint modal and shop is a test-only claim, never a production billing request.
p.write_text(s)
g=r/'app/build.gradle';g.write_text(g.read_text().replace("'.rc10test'","'.rc11test'").replace("'-rc10-debug'","'-rc11-debug'"))
for f in [r/'app/src/main/res/values/strings.xml',r/'app/src/debug/res/values/strings.xml']:
 if f.exists():f.write_text(f.read_text().replace('Mordgrund RC8 Test','Mordgrund RC11 Test').replace('Mordgrund RC10 Test','Mordgrund RC11 Test'))
q=r/'tests/check-package.mjs';q.write_text(q.read_text().replace('10 languages','18 languages'))
p=r/'tests/smoke-rc10.py';s=p.read_text().replace("reduced_motion='reduce')","reduced_motion='reduce',locale='de-DE')");p.write_text(s)
