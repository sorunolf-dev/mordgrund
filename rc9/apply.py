"""Apply the RC9 UI and language changes onto the exact RC8 source."""
from pathlib import Path
import json,shutil,re,sys
SRC=Path(__file__).resolve().parent
PROJECT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else SRC.parent/'MordgrundAndroid'
ROOT=PROJECT/'app/src/main/assets/game'
p=ROOT/'index.html';s=p.read_text()
def replace(a,b):
 global s
 assert a in s,a[:150]
 s=s.replace(a,b,1)
replace('Krimi-Logikrätsel · RC8','Krimi-Logikrätsel · RC9')
replace('art/title-cover.webp" alt="Mordgrund: Herrenhaus bei Nacht mit Rätselraster" width="1400" height="788"','art/title-cover-rc9.webp" alt="Herrenhaus in der Abenddämmerung mit einer Ermittlungsakte und gezeichnetem Grundriss" width="1400" height="788"')
replace('  <details id="room-key"', '  <button id="go-clues" type="button" aria-controls="clue-section"><span id="go-clues-label">Hinweise</span><span class="arrow" aria-hidden="true">↓</span></button>\n  <details id="room-key"')
replace('<section class="side" aria-label="Hinweise">\n  <h2>Hinweise</h2>','<section class="side" id="clue-section" aria-label="Hinweise">\n  <h2 id="clue-heading" tabindex="-1">Hinweise</h2>')
replace('function personBoardName(cs,k){return Array.from(short(cs.people[k])).slice(0,4).join("")}', 'function personBoardName(cs,k){return short(cs.people[k])}')
replace('const STAND=new Set(["stuhl","teppich","sofa","klappsitz","sitzbank","matte","hocker"]);','const STAND=new Set(["stuhl","teppich","sofa","klappsitz","sitzbank","matte","hocker","bett","sessel"]);')
replace('"bett":["Bett","einem Bett","kein Bett",false]', '"bett":["Bett","einem Bett","kein Bett",false],"sessel":["Sessel","einem Sessel","keinen Sessel",true]')
replace('case"on":return ITEM_INFO[x]?.[3]?', 'case"on":if(x==="bett")return `${name} lag auf einem Bett.`;if(x==="sessel")return `${name} saß in einem Sessel.`;return ITEM_INFO[x]?.[3]?')
replace('case"notnext":return `${name} hatte im selben Raum ${ITEM_INFO[x][2]} direkt neben sich.`;', '''case"notnext":return `${name} hatte ${ITEM_INFO[x][2]} direkt neben sich (im selben Raum).`;
    case"withitem":return `${name} war in einem Raum mit ${ART[x]}.`;
    case"notwithitem":return `${name} war in einem Raum ohne ${itemName(x)}.`;
    case"corner":return `${name} befand sich in einer Raumecke (an zwei aufeinandertreffenden Wänden).`;
    case"notcorner":return `${name} befand sich nicht in einer Raumecke.`;''')
replace('else if(t==="next"||t==="notnext")s=s.replace("{i}",TR.next[x]||x);','else if(t==="next"||t==="notnext")s=s.replace("{i}",TR.next[x]||x);\n  else if(t==="withitem"||t==="notwithitem")s=s.replace("{i}",itemName(x));\n  else if(t==="corner"||t==="notcorner"){}')
replace('function tokenMarkup(cs,k){return `<span class="tok ${k===0?"v":""}" style="--person-color:${PCOL[k]}" title="${esc(cs.people[k])}">${portrait(cs,k)}<span class="token-name">${esc(personBoardName(cs,k))}</span></span>`}', 'function tokenMarkup(cs,k){const name=personBoardName(cs,k);return `<span class="tok ${k===0?"v":""}" style="--person-color:${PCOL[k]};--namechars:${Math.max(4,Array.from(name).length)}" title="${esc(cs.people[k])}">${portrait(cs,k)}<span class="token-name">${esc(name)}</span></span>`}')
replace('if(it&&!STAND.has(it))cl+=" block";','if(it&&!STAND.has(it))cl+=" block";else if(it)cl+=" support";if(k>=0)cl+=" occupied";')
replace('el.classList.toggle("auto-block",auto);','el.classList.toggle("auto-block",auto);el.classList.toggle("occupied",k>=0);')
replace('function hiClue(j){','''function atRoomCorner(cs,r,c){
 const n=cs.rooms.length,R=cs.rooms[r][c],wall=(y,x)=>y<0||x<0||y>=n||x>=n||cs.rooms[y][x]!==R;
 return (wall(r-1,c)||wall(r+1,c))&&(wall(r,c-1)||wall(r,c+1))
}
function roomHasItem(cs,r,c,it){
 const R=cs.rooms[r][c];return Object.entries(cs.items).some(([key,value])=>{if(value!==it)return false;const[y,x]=key.split(",").map(Number);return cs.rooms[y][x]===R})
}
function hiClue(j){''')
replace('$("clue-exclusion").hidden=t!=="notroom"&&t!=="notnext";', '$("clue-exclusion").hidden=!["notroom","notnext","notwithitem","notcorner"].includes(t);')
replace('}else if(t==="on")on=it===x;', '''}else if(t==="on")on=it===x;
    else if(t==="withitem")on=roomHasItem(cs,r,c,x);
    else if(t==="notwithitem")excluded=roomHasItem(cs,r,c,x);
    else if(t==="corner")on=(!it||STAND.has(it))&&atRoomCorner(cs,r,c);
    else if(t==="notcorner")excluded=(!it||STAND.has(it))&&atRoomCorner(cs,r,c);''')
replace('function renderBar(i){const cs=CASES[i];','function renderBar(i){const cs=CASES[i];$("go-clues-label").textContent=L("Hinweise");')
replace('$("go-board").addEventListener("click",()=>{$("board-view").closest("section").scrollIntoView({block:"start",behavior:"smooth"})});', '''$("go-board").addEventListener("click",()=>{$("board-view").closest("section").scrollIntoView({block:"start",behavior:"smooth"})});
$("go-clues").addEventListener("click",()=>{
 const target=$("clue-section"),heading=$("clue-heading");
 heading.focus({preventScroll:true});target.scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"instant":"smooth"});
});''')
# Existing help text remains, adding the definition for bed and corner as part of the actual clues.
# Prevent older RC8 cached UI or catalog from being mixed with new constraints.
p.write_text(s)
css=ROOT/'design.css';css.write_text(css.read_text()+'\n'+(SRC/'design-rc9.css').read_text())
sw=ROOT/'sw.js';sw.write_text(sw.read_text().replace('mordgrund-preview-rc8','mordgrund-preview-rc9').replace('FILES.push("art/title-cover.webp");','FILES.push("art/title-cover-rc9.webp","art/sessel.webp");'))
for filename in ('title-cover-rc9.webp','sessel.webp'):
 shutil.copyfile(SRC/filename,ROOT/'art'/filename)
# Localized clues; item name grammar uses existing standalone item translations.
translations={
'en':('lying on a bed','sitting in an armchair','an armchair','armchair','{n} was in a room containing this object: {i}.','{n} was in a room without this object: {i}.','{n} was in a room corner (where two perpendicular walls meet).','{n} was not in a room corner.'),
'fr':('allongé{g:|e} sur un lit','assis{g:|e} dans un fauteuil',"d’un fauteuil",'fauteuil','{n} était dans une pièce contenant cet objet : {i}.','{n} était dans une pièce sans cet objet : {i}.','{n} était dans un coin de la pièce (intersection de deux murs perpendiculaires).'," {n} n'était pas dans un coin de la pièce.".strip()),
'es':('tumbad{g:o|a} sobre una cama','sentad{g:o|a} en un sillón','un sillón','sillón','{n} estaba en una habitación con este objeto: {i}.','{n} estaba en una habitación sin este objeto: {i}.','{n} estaba en una esquina de la habitación (donde se unen dos paredes perpendiculares).','{n} no estaba en una esquina de la habitación.'),
'it':('sdraiat{g:o|a} su un letto','sedut{g:o|a} in una poltrona','una poltrona','poltrona','{n} era in una stanza contenente questo oggetto: {i}.','{n} era in una stanza senza questo oggetto: {i}.','{n} era in un angolo della stanza (incontro di due pareti perpendicolari).','{n} non era in un angolo della stanza.'),
'nl':('lag op een bed','zat in een fauteuil','een fauteuil','fauteuil','{n} was in een kamer met dit voorwerp: {i}.','{n} was in een kamer zonder dit voorwerp: {i}.','{n} was in een hoek van de kamer (waar twee loodrechte muren samenkomen).','{n} was niet in een hoek van de kamer.'),
'pl':('leżał{g:|a} na łóżku','siedział{g:|a} w fotelu','fotela','fotel','{n} był{g:|a} w pomieszczeniu z tym przedmiotem: {i}.','{n} był{g:|a} w pomieszczeniu bez tego przedmiotu: {i}.','{n} był{g:|a} w rogu pomieszczenia (przy dwóch prostopadłych ścianach).','{n} nie był{g:|a} w rogu pomieszczenia.'),
'pt':('deitad{g:o|a} numa cama','sentad{g:o|a} numa poltrona','uma poltrona','poltrona','{n} estava numa divisão com este objeto: {i}.','{n} estava numa divisão sem este objeto: {i}.','{n} estava num canto da divisão (encontro de duas paredes perpendiculares).','{n} não estava num canto da divisão.'),
'tr':('bir yatakta yatıyordu','bir koltukta oturuyordu','bir koltuğun','koltuk','{n} şu eşyanın bulunduğu odadaydı: {i}.','{n} şu eşyanın bulunmadığı odadaydı: {i}.','{n} iki dik duvarın birleştiği oda köşesindeydi.','{n} oda köşesinde değildi.'),
'zh':('躺在床上','坐在扶手椅里','扶手椅','扶手椅','{n}所在的房间里有这个物品：{i}。','{n}所在的房间里没有这个物品：{i}。','{n}在房间的角落（两面垂直墙壁相交处）。','{n}不在房间的角落。')
}
for path in ROOT.glob('lang-*.json'):
 d=json.loads(path.read_text());t=translations[path.stem.split('-')[1]]
 d['on'].update(bett=t[0],sessel=t[1]);d['next']['sessel']=t[2];d['items']['sessel']=t[3]
 d['clue'].update(withitem=t[4],notwithitem=t[5],corner=t[6],notcorner=t[7])
 path.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
# Android package remains explicitly private, independent of Play testing.
gradle=PROJECT/'app/build.gradle';gradle.write_text(gradle.read_text().replace("'.rc8test'","'.rc9test'").replace("versionNameSuffix '-debug'","versionNameSuffix '-rc9-debug'"))
strings=PROJECT/'app/src/main/res/values/strings.xml';strings.write_text(strings.read_text().replace('>Mordgrund<','>Mordgrund RC9 Test<'))
prov=PROJECT/'ASSET-PROVENANCE.md';prov.write_text(prov.read_text()+'\nRC9: original new image-generated atmospheric title art and armchair asset commissioned for Mordgrund; retained earlier cover in source. No external game artwork or stock imagery used in the new assets.\n')
