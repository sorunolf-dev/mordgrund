/* RC10 LOCAL-ONLY commercial feature preview. No payment API, no real ads or purchases. */
const P=(de,en)=>LANG==="de"?de:en;
const DEMO_KEY="tr-rc10-demo-v1";
const PASS_PRICE="3,99 €", SKIN_PRICE="1,99 €", CASE_PACK_PRICE="2,49 €";
function demoDefaults(){return {passUntil:0,permanent:false,paidTips:0,giftTips:0,rewardedDate:"",rewardedUsed:0,casePack:false,skin:false,theme:"classic",rewardDate:"",rewardRun:0,lastWeek:"",month:"",monthly:{},weekends:{},shields:0}}
function demoState(){
 const raw=ls.get(DEMO_KEY,{}),d=demoDefaults();
 for(const key of ["permanent","casePack","skin"])d[key]=raw[key]===true;
 for(const key of ["passUntil","paidTips","giftTips","rewardedUsed","rewardRun","shields"])d[key]=safeInt(raw[key]);
 for(const key of ["rewardDate","rewardedDate","lastWeek","month"])d[key]=typeof raw[key]==="string"?raw[key]:"";
 d.theme=["classic","midnight","gold"].includes(raw.theme)?raw.theme:"classic";
 d.monthly=objectRecord(raw.monthly)?Object.fromEntries(Object.entries(raw.monthly).filter(([k,v])=>/^\d{1,4}$/.test(k)&&+k<1400&&Number.isInteger(v)&&v>=1&&v<=3)):{};
 d.weekends=objectRecord(raw.weekends)?Object.fromEntries(Object.entries(raw.weekends).filter(([k,v])=>/^\d{4}-\d{2}-\d{2}$/.test(k)&&v===true)):{};
 return d;
}
function demoSave(s){return ls.set(DEMO_KEY,s)}
function passActive(s=demoState(),now=Date.now()){return s.passUntil>now}
function baseSolved(){return Object.keys(done).filter(id=>+id<1400&&validCaseId(id)).length}
function premiumRank(n=baseSolved()){
 return n>=150?[P("Meisterdetektiv","Master detective"),"🏆"]:n>=50?[P("Kommissar","Inspector"),"🔎"]:n>=10?[P("Spürnase","Investigator"),"🕵"]: [P("Anwärter","Rookie"),"📁"];
}
function monthKey(){return today().slice(0,7)}
function weekKey(date=new Date()){const d=new Date(date);d.setDate(d.getDate()-((d.getDay()+6)%7));return dstr(d)}
function weekendActive(date=new Date()){return date.getDay()===0||date.getDay()===6}
function weekendIndex(date=new Date()){
 const list=listOf("Schwer"),parts=weekKey(date).split("-").map(Number),num=Math.floor(Date.UTC(parts[0],parts[1]-1,parts[2])/864e5);
 return list.length?list[((num*17)%list.length+list.length)%list.length]:null
}
function specialAccessible(c,d=demoState()){
 if(!c||!c.special)return true;
 if(c.special==="pass")return passActive(d);
 if(c.special==="pack")return d.casePack;
 if(c.special==="secret")return baseSolved()>=[10,50,150][c.id-1414];
 return c.special==="season"; // Test preview: seasonal files are playable throughout the test.
}
function currentTheme(d=demoState()){
 return d.theme==="midnight"&&!passActive(d)?"classic":d.theme==="gold"&&!d.skin?"classic":d.theme
}
function applyDemoTheme(){document.body.dataset.detectiveTheme=currentTheme()}
function boostPassWeek(d){
 const w=weekKey();if(passActive(d)&&d.lastWeek<w){d.lastWeek=w;
 // Existing series shield is shared with the free streak feature, but never exceeds its two-shield cap.
 const shields=ls.get("tr-shield",0);if(shields<2){ls.set("tr-shield",shields+1);d.shields++}demoSave(d)}
}
function openDemoModal(view,html){
 const c=$("card");c.dataset.v=view;c.innerHTML=html;$("ov").classList.add("on");c.scrollTop=0;const b=$("cl");if(b)b.onclick=()=>$("ov").classList.remove("on");return c
}
function demoHeader(title){return `<div class="shop-top"><h2>${esc(title)}</h2><button class="g shop-close" id="cl" aria-label="${esc(L("Schließen"))}">×</button></div><p class="demo-note">${P("Private Testversion · Beispielpreise · Keine echte Zahlung","Private preview · example prices · no real payment")}</p>`}
function demoAction(action){
 const d=demoState(),now=Date.now();
 switch(action){
  case "pass":if(!passActive(d))d.passUntil=now+30*864e5;else return;break;
  case "endpass":d.passUntil=0;break;
  case "adfree":if(!d.permanent){d.permanent=true;d.paidTips+=20}else return;break;
  case "tips10":d.paidTips+=10;break;
  case "tips35":d.paidTips+=35;break;
  case "tips100":d.paidTips+=100;break;
  case "pack":d.casePack=true;break;
  case "skin":d.skin=true;break;
  case "rewarded":if(d.rewardedDate!==today()){d.rewardedDate=today();d.rewardedUsed=0}if(d.rewardedUsed>=2)return;d.rewardedUsed++;d.giftTips++;break;
  case "theme-classic":d.theme="classic";break;
  case "theme-midnight":if(passActive(d))d.theme="midnight";break;
  case "theme-gold":if(d.skin)d.theme="gold";break;
  default:return
 }
 if(!demoSave(d)){toast(P("Speichern fehlgeschlagen.","Could not save."));return}
 boostPassWeek(d);applyDemoTheme();hintLabel();demoShop()
}
function demoShop(){
 const d=demoState(),pass=passActive(d),date=pass?new Date(d.passUntil).toLocaleDateString(LOC()):"";
 const offer=(title,desc,price,action,owned=false)=>`<div class="demo-offer"><div><strong>${title}</strong><small>${desc}</small></div><div><b>${price}</b><button type="button" data-demo="${action}" ${owned?"disabled":""}>${owned?P("Aktiv","Active"):P("Testen","Try free")}</button></div></div>`;
 const c=openDemoModal("shop",demoHeader(L("Shop"))+`
 <div class="demo-pass"><div class="demo-pass-art"></div><div class="demo-pass-content"><span class="demo-kicker">${P("Ermittlerpass","Detective pass")}</span><div class="demo-price">${PASS_PRICE}<small> / ${P("Monat","month")}</small></div>
 <ul><li>${P("Keine Pflichtwerbung","No mandatory ads")}</li><li>${P("8 tägliche Gratis-Tipps statt 3","8 daily free hints instead of 3")}</li><li>${P("4 Spezialakten für den Testmonat","4 special files for the preview month")}</li><li>${P("Tägliches Premium-Geschenk","Daily premium gift")}</li><li>${P("Mitternacht-Design und Ermittlerabzeichen","Midnight theme and detective badge")}</li><li>${P("Ein Serien-Schutz pro Woche (max. 2 Vorrat)","One streak shield per week (max. 2 stored)")}</li></ul>
 <button class="demo-primary" data-demo="pass" ${pass?"disabled":""}>${pass?P("Testpass aktiv bis ","Trial active until ")+date:P("30 Tage kostenlos testen (Simulation)","Try 30 days free (simulation)")}</button>
 ${pass?`<button class="g demo-secondary" data-demo="endpass">${P("Testpass beenden","End trial")}</button>`:""}<p class="demo-small">${P("Keine Abbuchung, keine automatische Verlängerung.","No charge or auto-renewal.")}</p></div></div>
 <div class="shop-bal"><div><small>${L("Tägliche Tipps")}</small><b>${MON.freeLeft()} / ${MON.dailyLimit()}</b></div><div><small>${L("Extra-Tipps")}</small><b>${MON.bank()}</b></div></div>
 <h3>${P("Einmalige Angebote","One-time offers")}</h3>
 ${offer(P("Dauerhaft werbefrei","Always ad-free"),P("5 tägliche Tipps + einmalig 20 Extra-Tipps","5 daily hints + 20 bonus hints once"),"7,99 €","adfree",d.permanent||MON.plus()||MON.legacy())}
 ${offer("10 "+P("Tipps","hints"),P("Extra-Tipps bleiben erhalten","Hints remain until used"),"0,99 €","tips10")}
 ${offer("35 "+P("Tipps","hints"),P("Extra-Tipps bleiben erhalten","Hints remain until used"),"2,99 €","tips35")}
 ${offer("100 "+P("Tipps","hints"),P("Extra-Tipps bleiben erhalten","Hints remain until used"),"5,99 €","tips100")}
 ${offer(P("Spezialfall-Paket","Special case pack"),P("10 zusätzliche, eigenständige Rätsel","10 additional original puzzles"),CASE_PACK_PRICE,"pack",d.casePack)}
 ${offer(P("Goldene Akte","Golden dossier"),P("Exklusives Spielfeld-Design (Kosmetik)","Exclusive cosmetic board theme"),SKIN_PRICE,"skin",d.skin)}
 <h3>${P("Design wählen","Choose theme")}</h3><div class="demo-themes"><button data-demo="theme-classic" aria-pressed="${currentTheme(d)==="classic"}">${P("Klassisch","Classic")}</button><button data-demo="theme-midnight" aria-pressed="${currentTheme(d)==="midnight"}" ${pass?"":"disabled"}>${P("Mitternacht","Midnight")}</button><button data-demo="theme-gold" aria-pressed="${currentTheme(d)==="gold"}" ${d.skin?"":"disabled"}>${P("Goldene Akte","Golden dossier")}</button></div>
 <p class="demo-small">${P("Käufe verändern keine Duell-Tipps. Je Runde erhalten beide weiterhin 2 Tipps.","Purchases never change duel hints: both players get 2 per round.")}</p>
 <button class="demo-primary" data-demo="rewarded" ${d.rewardedDate===today()&&d.rewardedUsed>=2?"disabled":""}>${P("Werbevideo simulieren · +1 Tipp","Simulate rewarded ad · +1 hint")} (${Math.max(0,2-(d.rewardedDate===today()?d.rewardedUsed:0))} ${P("übrig","left")})</button>
 <p class="demo-small">${P("Werbung geplant: Leicht/Mittel nach 3, Schwer/Sehr schwer nach 2, Episch/Super IQ nach 1 Fall; Mindestabstand 5 Minuten. Keine echte Werbung im Test.","Planned ads: every 3 easy/medium, 2 hard/very hard, 1 epic/Super IQ case; at least 5 minutes apart. No real ads in the preview.")}</p>
 <button class="g" id="demo-reset">${P("Testkäufe zurücksetzen","Reset test purchases")}</button>`);
 for(const button of c.querySelectorAll("[data-demo]"))button.onclick=()=>demoAction(button.dataset.demo);
 $("demo-reset").onclick=()=>{if(!confirm(P("Nur die simulierten Käufe zurücksetzen? Gelöste Fälle und tägliche Geschenke bleiben erhalten.","Reset simulated purchases only? Solved cases and daily gifts remain.")))return;const x=demoState();Object.assign(x,{passUntil:0,permanent:false,paidTips:0,casePack:false,skin:false,theme:"classic"});demoSave(x);applyDemoTheme();hintLabel();demoShop()};
}
function claimDailyGift(){
 const x=demoState(),now=today();if(x.rewardDate>=now)return 0;
 const streak=x.rewardDate===yesterday()?x.rewardRun+1:1,amount=(streak-1)%7+1+(passActive(x)?1:0);
 x.rewardRun=streak;x.rewardDate=now;x.giftTips+=amount;if(!demoSave(x))return 0;boostPassWeek(x);return amount
}
function rewardView(){
 const d=demoState(),date=today(),claimed=d.rewardDate>=date,run=d.rewardDate===date||d.rewardDate===yesterday()?d.rewardRun:0;
 const next=claimed?Math.max(1,(run-1)%7+1):run%7+1;const bonus=passActive(d)?1:0;
 const c=openDemoModal("rewards",demoHeader(P("Tägliche Geschenke","Daily gifts"))+`<div class="demo-reward-head"><b>${P("Deine Geschenkestrecke","Your gift track")}</b><p>${P("Öffne täglich ein Geschenk. Tag 7 ist das Wochenfinale, danach beginnt die nächste Runde.","Open one gift daily. Day 7 is the weekly finale, then the next track begins.")}</p></div><div class="demo-track">${Array.from({length:7},(_,i)=>`<div class="${i+1<next||claimed&&i+1===next?"earned":i+1===next?"today":""}"><small>${P("Tag","Day")} ${i+1}</small><b>${i+1<next||claimed&&i+1===next?"✓":"🔍"}</b><strong>+${i+1}</strong></div>`).join("")}</div><p>${passActive(d)?P("Premium-Geschenk: +1 Extra-Tipp täglich.","Premium gift: +1 extra hint daily."):P("Mit dem Ermittlerpass gibt es täglich einen zusätzlichen Extra-Tipp.","Detective pass adds one extra hint daily.")}</p><button class="demo-primary" id="claim-gift" ${claimed?"disabled":""}>${claimed?P("Heute abgeholt ✓","Claimed today ✓"):P("Geschenk abholen","Claim gift")+" · "+(next+bonus)+" "+P("Extra-Tipps","extra hints")}</button><p class="demo-small">${P("Extra-Tipps werden gespeichert. Die Geschenkestrecke ist kostenlos.","Extra hints are saved. The gift track is free.")}</p>`);
 $("claim-gift").onclick=()=>{const amount=claimDailyGift();if(!amount)return;hintLabel();rewardView();toast("+"+amount+" "+P("Extra-Tipps","extra hints"))};
}
function registerChampionship(cs,stars){
 if(!cs||cs.special||D.on||O.on||T)return;
 const d=demoState(),month=monthKey();if(d.month!==month){d.month=month;d.monthly={}}
 d.monthly[cs.id]=Math.max(d.monthly[cs.id]||0,stars);
 if(weekendActive()&&weekendIndex()===ci)d.weekends[weekKey()]=true;
 demoSave(d)
}
function specialCard(c,d){
 const locked=!specialAccessible(c,d),star=starStr(c.id),rankUnlock=c.special==="secret"?[10,50,150][c.id-1414]:0;
 const lockText=c.special==="pass"?P("Ermittlerpass","Detective pass"):c.special==="pack"?P("Fallpaket","Case pack"):P("Ab "+rankUnlock+" gelösten Fällen","From "+rankUnlock+" solved cases");
 return `<div class="special-entry"><div><b>${esc(c.title)}</b><small>${esc(L(c.level))}${star?" · "+star:""}${locked?" · "+lockText:""}</small></div><button data-special="${c.id}" ${locked?"data-locked=true":""}>${locked?P("Gesperrt","Locked"):P("Spielen","Play")}</button></div>`
}
function specialsView(){
 if(!LOADED||T)return;
 const d=demoState(),rank=premiumRank(),points=d.month===monthKey()?Object.values(d.monthly).reduce((a,b)=>a+b,0):0,target=points<15?15:points<50?50:points<100?100:Math.max(points,100),week=weekendIndex(),won=!!d.weekends[weekKey()],groups=["pass","pack","secret","season"];
 const heading={pass:P("4 Spezialakten · Ermittlerpass","4 special files · Detective pass"),pack:P("10 zusätzliche Fälle","10 additional cases"),secret:P("Geheime Akten · Karriere","Secret files · career"),season:P("Saison-Specials","Seasonal specials")};
 const c=openDemoModal("specials",demoHeader(P("Specials & Karriere","Specials & career"))+`
 <div class="special-rank"><span>${rank[1]}</span><div><small>${P("Dein Ermittlerrang","Your detective rank")}</small><b>${rank[0]}${passActive(d)?" · ✦":""}</b><small>${baseSolved()} / 1400 ${P("Standardfälle gelöst","standard cases solved")}</small></div></div>
 <div class="demo-champ"><h3>${P("Monatsmeisterschaft","Monthly championship")}</h3><p><strong>${points}</strong> / ${target} ${P("Punkte","points")}</p><div class="demo-meter"><span style="width:${Math.min(100,points/target*100)}%"></span></div><small>${P("Persönliche Meisterschaft · beste Sterne pro Standardfall und Monat, keine bezahlten Punkte. Keine Online-Rangliste im Test.","Personal championship · best stars per standard case per month, no paid points. No online ranking in the preview.")}</small></div>
 <div class="demo-champ"><h3>${P("Wochenend-Challenge","Weekend challenge")}</h3><p>${won?P("🏆 Diese Woche geschafft!","🏆 Completed this week!"):weekendActive()?P("Löse den ausgewählten schweren Fall und verdiene eine Trophäe.","Solve the selected hard case to earn a trophy."):P("Nächste Challenge: Samstag.","Next challenge: Saturday.")}</p><button id="weekend-play" ${weekendActive()&&week!==null?"":"disabled"}>${P("Challenge spielen","Play challenge")}</button><small>${Object.keys(d.weekends).length} ${P("Wochenend-Trophäen","weekend trophies")}</small></div>
 ${groups.map(group=>`<h3>${heading[group]}</h3><div class="special-list">${CASES.filter(a=>a.special===group).map(a=>specialCard(a,d)).join("")}</div>`).join("")}
 <p class="demo-small">${P("Saisonakten sind im Test schon spielbar. Die vier Passfälle bilden den ersten Testmonat; weitere Monatsinhalte folgen als neue Fallpakete.","Seasonal files are playable now. The four pass cases form the first preview month; more monthly content requires new case packs.")}</p>`);
 $("weekend-play").onclick=()=>{if(weekendActive()&&week!==null)openSpecialIndex(week)};
 for(const b of c.querySelectorAll("[data-special]"))b.onclick=()=>{const i=CASES.findIndex(a=>a.id===+b.dataset.special);if(i<0)return;if(!specialAccessible(CASES[i])){if(CASES[i].special==="secret")toast(P("Löse zuerst mehr Standardfälle.","Solve more standard cases first."));else demoShop();return}openSpecialIndex(i)};
}
function openSpecialIndex(i){if(D.on||O.on){toast(P("Beende zuerst dein Duell.","Finish your duel first."));return}if(!LOADED||!CASES[i]||!specialAccessible(CASES[i]))return;daily=-1;dailyDate=null;$("ov").classList.remove("on");load(i);$("board-view").closest("section").scrollIntoView({block:"start",behavior:"smooth"})}
