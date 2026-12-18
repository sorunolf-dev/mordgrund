const cs={"title":"Unter Verdacht im Grandhotel","level":"Leicht","story":"In der Silvesternacht entdeckt jemand kurz vor dem Frühstück die Leiche von Botschafter Kurt. Ein Manschettenknopf liegt unter dem Tisch. Drei Menschen waren im Grandhotel. Einer von ihnen lügt.","rooms":["CCCC","CBBA","CBAA","BBAA"],"roomNames":{"A":"Hotelküche","B":"Restaurant","C":"Dachterrasse"},"items":{"2,0":"teppich","1,2":"bett","0,3":"tisch","3,2":"teppich","1,1":"pflanze","3,1":"bett","2,1":"sofa"},"people":["Botschafter Kurt","Pagin Clara","Detektiv Nils","Zimmermädchen Dora"],"sol":[[0,1],[1,0],[3,3],[2,2]],"clues":[["next",3,"sofa"],["room",2,"A"],["notnext",0,"sofa"],["next",3,"teppich"],["room",1,"C"],["next",1,"teppich"]],"murderer":1,"score":3,"id":3,"s":[2,0,3,4,9,3],"h":[1,43]};
const CASES=[cs],ci=0,T=null,$=id=>document.getElementById(id);
let S,sel,mark,H,lifted,elapsed;
const STAND=new Set(['teppich','sofa']);
function fx(kind){if(kind==='error')notice('Prüfe die rot umrandeten Felder.')}
function saveGame(){ $('progress').textContent=document.querySelectorAll('li.off').length+' / 6' }
// Placement, clue highlighting and scoring copied from the game at 75a451c
function snap(){H.push({pos:S.pos.map(p=>p&&[p[0],p[1]]),marks:[...S.marks]});if(H.length>300)H.shift()}
function undo(){if(S.solved||!H.length)return;fx("lift");const h=H.pop();S.pos=h.pos;S.marks=new Set(h.marks);lifted=false;sel=S.pos.findIndex(p=>!p);render()}
function starsFor(e,h){return e===0&&h===0?3:e+h<=2?2:1}
function check(){
  const cs=CASES[ci];
  if(S.pos.some(p=>!p))return;
  const wrong=S.pos.map((p,k)=>p[0]!==cs.sol[k][0]||p[1]!==cs.sol[k][1]?k:-1).filter(k=>k>=0);
  if(!wrong.length){S.solved=true;accuse();return}
  S.errs++;fx("error");render();
  for(const k of wrong){const p=S.pos[k];$("board").querySelector(`[data-r="${p[0]}"][data-c="${p[1]}"]`).classList.add("bad")}
}

$("board").addEventListener("click",e=>{if(hiJ>=0)clearHi();
  const el=e.target.closest(".cell");if(!el||S.solved)return;
  const cs=CASES[ci],r=+el.dataset.r,c=+el.dataset.c,key=r+","+c,it=cs.items[key];
  const k=S.pos.findIndex(p=>p&&p[0]===r&&p[1]===c);
  if(mark){if(k<0){snap();lifted=false;S.marks.has(key)?S.marks.delete(key):S.marks.add(key);fx("mark");render()}return}
  if(sel<0){if(k>=0){snap();lifted=true;S.pos[k]=null;sel=k;fx("lift");render()}return}
  if(it&&!STAND.has(it)){notice("Dieses Möbelstück blockiert das Feld.");return}
  if(!lifted)snap();lifted=false;
  if(k>=0)S.pos[k]=null;
  S.pos[sel]=[r,c];S.marks.delete(key);
  sel=T?-1:S.pos.findIndex(p=>!p);fx("place");
  render();check();
});
$("tray").addEventListener("click",e=>{const b=e.target.closest(".chip");if(!b||S.solved)return;const k=+b.dataset.p;sel=sel===k?-1:k;mark=false;$("mark").setAttribute("aria-pressed","false");render()});
let hiJ=-1;
function clearHi(){hiJ=-1;for(const e of document.querySelectorAll(".hint"))e.classList.remove("hint");for(const e of document.querySelectorAll("#clues li.sel"))e.classList.remove("sel")}
function hiClue(j){
  const was=hiJ;clearHi();if(was===j)return;hiJ=j;
  const cs=CASES[ci],[t,p,x]=cs.clues[j],N=cs.rooms.length,pairs=["above","leftof","same","diff"].includes(t);
  $("clues").children[j].classList.add("sel");
  for(const el of $("board").children){const r=+el.dataset.r,c=+el.dataset.c,it=cs.items[r+","+c];
    let on=false;
    if(t==="room"||t==="notroom")on=cs.rooms[r][c]===x;
    else if(t==="on"||t==="next"||t==="notnext")on=it===x;
    else if(t==="row")on=r===x;else if(t==="col")on=c===x;
    const who=[p].concat(pairs?[x]:[]);
    if(who.some(q=>S.pos[q]&&S.pos[q][0]===r&&S.pos[q][1]===c))on=true;
    if(on)el.classList.add("hint");}
  for(const q of [p].concat(pairs?[x]:[])){const ch=$("tray").querySelector(`.chip[data-p="${q}"]`);if(ch)ch.classList.add("hint")}
}
$("clues").addEventListener("click",e=>{const li=e.target.closest("li");if(!li)return;
  if(e.target.closest(".ck")){li.classList.toggle("off");saveGame();return}
  hiClue(+li.dataset.i)});
const dialog=document.querySelector('dialog'),article=document.querySelector('article');
const symbol=k=>'<i>'+icon(k)+'</i>';
for(const el of document.querySelectorAll('[data-icon]'))el.innerHTML=icon(el.dataset.icon);
for(const el of document.querySelectorAll('.tape'))el.innerHTML='<b>POLIZEI</b>'.repeat(3);
$('hotel').innerHTML=hotel();
document.querySelector('.legend').innerHTML=['C','B','A'].map((key,i)=>'<span style="background:'+['#c5dda2','#f2b982','#c6e4e6'][i]+'">'+symbol(['leaf','dining','chef'][i])+cs.roomNames[key]+'</span>').join('');
const clueText=['Dora war direkt neben einem Sofa.','Nils war in der Hotelküche.','Kurt war nicht direkt neben einem Sofa.','Dora war direkt neben einem Teppich.','Clara war auf der Dachterrasse.','Clara war direkt neben einem Teppich.'];
let tid;
function notice(message){clearTimeout(tid);$('toast').textContent=message;tid=setTimeout(()=>$('toast').textContent='',2400)}
function restart(){
 S={pos:Array(4).fill(null),marks:new Set(),hints:0,errs:0,solved:false};
 H=[];sel=0;mark=lifted=false;hiJ=-1;elapsed=0;
 $('time').textContent='0:00';
 $('clues').innerHTML=clueText.map((text,i)=>`<li data-i="${i}"><b>${i+1}</b><button>${text}</button><button aria-label="Hinweis ${i+1} abhaken" class="ck">${symbol('check')}</button></li>`).join('');
 saveGame();render();
}
function chip(k,choice=false){
 const [role,name]=cs.people[k].replace("Zimmermädchen","Zimmer&shy;mädchen").split(" "),placed=!choice&&S.pos[k];
 return `<button class="chip ${placed?'placed':''}" data-p="${k}" aria-pressed="${!choice&&sel===k}">${portrait(k)}<span><strong>${name}</strong>${role}${!k?'<em>OPFER</em>':''}</span>${placed?symbol('check'):''}</button>`;
}
function render(){
 $('tray').innerHTML=cs.people.map((_,k)=>chip(k)).join('');
 $('board').replaceChildren();
 for(let r=0;r<4;r++)for(let c=0;c<4;c++){
  const key=r+','+c,room=cs.rooms[r][c],item=cs.items[key],k=S.pos.findIndex(p=>p&&p.join()===key);
  const el=document.createElement('button');el.className='cell';el.dataset.r=r;el.dataset.c=c;
  if(r&&room!==cs.rooms[r-1][c])el.style.borderTop='4px solid #18333b';
  if(c&&room!==cs.rooms[r][c-1])el.style.borderLeft='4px solid #18333b';
  if(k>=0&&S.pos.some((p,i)=>i!==k&&p&&(p[0]===r||p[1]===c)))el.classList.add('clash');
  el.setAttribute('aria-label',`Reihe ${r+1}, Spalte ${c+1}, ${cs.roomNames[room]} ${item||''} ${cs.people[k]||''}`);
  el.innerHTML=floor(room)+(item?object(item):'')+(k>=0?`<span class="figure ${k===0?'victim':''}">${portrait(k)}</span>`:S.marks.has(key)?symbol('mark'):'');
  $('board').append(el);
 }
 $('count').textContent=S.pos.filter(Boolean).length+' / 4 GESETZT';
 $('errs').textContent=S.errs+' Fehler';
 $('undo').disabled=!H.length||S.solved;
 $('mark').setAttribute('aria-pressed',String(mark));
 $('hint').disabled=S.hints>=3;
 const j=hiJ;if(j>=0){clearHi();hiClue(j)}
}
function openCard(html,actions){
 article.innerHTML=html;
 for(const [title,fn] of actions){
  const button=document.createElement('button');button.innerHTML=title;
  button.onclick=()=>{dialog.close();fn?.()};article.append(button);
 }
 if(!dialog.open)dialog.showModal();
}
dialog.oncancel=e=>{if(S.solved)e.preventDefault()};
function story(){openCard('<h3>Die Fallakte</h3>'+hotel()+'<p>'+cs.story+'</p>',[['Zum Tatort']])}
function portraits(){
 const cards=cs.people.map((_,k)=>chip(k,true)).join('');
 openCard('<h3>Personenakte</h3><p>Grandhotel · Silvesternacht</p><div class="choices">'+cards+'</div>',[['Zurück zum Fall']]);
 for(const b of article.querySelectorAll('.chip')){
   b.onclick=()=>{dialog.close();sel=+b.dataset.p;mark=false;clearHi();render();$('board').scrollIntoView({block:'center'})};
 }
}
function rules(){openCard('<h3>So ermittelst du</h3><p>Tippe auf eine Person und dann auf ein Feld. Jede Zeile und Spalte braucht genau eine Person. Auf Teppichen und dem Sofa darf jemand stehen.</p><p>Direkt daneben bedeutet oben, unten, links oder rechts. Tippe auf einen Hinweis, um passende Felder zu sehen. Mit dem Kästchen hakst du ihn ab.</p><p>Die Person im selben Raum wie Kurt ist schuldig. Für drei Sterne löst du den Fall ohne Fehler und Tipps.</p>',[['Verstanden']])}
function reset(){openCard('<h3>Fall neu starten?</h3><p>Damit löschst du alle Platzierungen und Notizen in diesem Musterfall.</p>',[['Neu starten',restart],['Weiterspielen']])}
$('help').onclick=rules;$('story').onclick=story;$('reset').onclick=reset;
$('menu').onclick=()=>openCard('<h3>Ermittlungsbüro</h3>',[[symbol('file')+'Fallakte',story],[symbol('person')+'Personenakte',portraits],[symbol('rules')+'Spielregeln',rules],[symbol('reset')+'Neu starten',reset],['Zurück zum Fall']]);
$('undo').onclick=undo;
$('mark').onclick=()=>{mark=!mark;sel=-1;render()};
$('hint').onclick=()=>{
 const k=S.pos.findIndex((p,i)=>!p||p.join()!==cs.sol[i].join());
 if(k<0||S.hints>=3)return;
 snap();lifted=mark=false;const key=cs.sol[k].join();
 S.pos=S.pos.map((p,i)=>i===k?[...cs.sol[k]]:p&&p.join()===key?null:p);
 S.hints++;S.marks.delete(key);sel=S.pos.findIndex(p=>!p);render();check();
};
function accuse(){
 openCard('<h3>Wer war es?</h3><p>Alle stehen richtig. Wer war mit Botschafter Kurt im selben Raum?</p><div class="choices suspects">'+[1,2,3].map(k=>chip(k,true)).join('')+'</div><p id="answer" role="status"></p>',[]);
 for(const b of article.querySelectorAll('.chip'))b.onclick=()=>{
  if(+b.dataset.p!==cs.murderer){S.errs++;$('answer').textContent='Schau noch einmal auf die Raumgrenzen.';return}
  const stars=starsFor(S.errs,S.hints);
  openCard(`<div class="win"><small>GRANDHOTEL &nbsp; / &nbsp; FALL 01</small><div class="stars" aria-label="${stars} von 3 Sternen">${[0,1,2].map(n=>`<i class="${n<stars?'earned':''}" style="--n:${n}">${icon('star')}</i>`).join('')}</div><h3>Fall gelöst!</h3><p>Clara war mit Kurt auf der Dachterrasse.</p>${portrait(cs.murderer)}<p>${$('time').textContent} &nbsp; · &nbsp; ${S.errs} Fehler &nbsp; · &nbsp; ${S.hints} Tipps</p></div>`,[['Erneut spielen',restart]]);
 };
}
setInterval(()=>{if(!S.solved&&!document.hidden){elapsed++;$('time').textContent=Math.floor(elapsed/60)+':'+String(elapsed%60).padStart(2,'0')}},1000);
restart();
