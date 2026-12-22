import fs from 'node:fs';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=new URL('../app/src/main/assets/game/',import.meta.url),read=n=>fs.readFileSync(new URL(n,root),'utf8'),h=read('index.html');
const base=JSON.parse(read('cases.json')),cases=base.cases.concat(JSON.parse(read('special-cases.json')));
const languageFiles=fs.readdirSync(root).filter(x=>/^lang-.+\.json$/.test(x));assert.equal(languageFiles.length,17);
const preview=new Set(['ja','ko','id','hi','th','vi','ar','uk']);
const code=h.slice(h.indexOf('const LANGS='),h.indexOf('function portrait(cs,k)'));
const clue=h.slice(h.indexOf('function clueTr('),h.indexOf('function clueText('));
for(const file of languageFiles){
 const lang=file.slice(5,-5),tr=JSON.parse(read(file));
 assert.ok(tr.locale);assert.ok(tr.ui);assert.ok(tr.clue);
 const context=vm.createContext({cases,lang,tr,ROOMIN:{},navigator:{languages:[lang]},localStorage:{getItem:()=>JSON.stringify(lang)}});
 vm.runInContext(code+clue+`TR=tr; const itemName=k=>TR.items[k]||k;
 let checks=0;
 for(const raw of cases){
  const c=trCase(raw);
  if(new Set(Object.values(c.roomNames)).size!==Object.keys(c.roomNames).length)throw Error('Ambiguous room name '+lang+' '+raw.id);
  if(c.people.some((n,k)=>n!==short(raw.people[k])))throw Error('Name truncated '+lang+' '+raw.id);
  const a=portraitAssignments(c);
  if(new Set(a).size!==c.people.length)throw Error('Duplicate portraits '+raw.id);
  for(let k=0;k<c.people.length;k++){
   const name=short(raw.people[k]),p=AVATAR_ART[a[k]];
   if(!FEMALE_NAMES.has(name)&&!MALE_NAMES.has(name))throw Error('Unknown name '+name);
   if(p.group!==(FEMALE_NAMES.has(name)?'f':'m'))throw Error('Portrait gender mismatch '+name);
  }
  for(const name of Object.values(raw.roomNames))if(!TR.rooms[name])throw Error('Missing room '+lang+' '+name);
  for(const item of Object.values(raw.items))if(!TR.items[item])throw Error('Missing item '+lang+' '+item);
  for(const q of raw.clues){
   const text=clueTr(q,c);
   if(!text||/\\{[^}]+\\}|undefined/.test(text))throw Error('Unrendered clue '+lang+' '+raw.id+' '+text);
   if(q[0]==='on'&&!TR.on[q[2]])throw Error('missing on clue');
   if(['next','notnext'].includes(q[0])&&!TR.next[q[2]])throw Error('missing adjacent item');
   checks++;
  }
 } globalThis.result=checks;`,context);
 if(preview.has(lang)){assert.equal(Object.keys(tr.rooms).length,83);assert.equal(Object.keys(tr.items).length,28);assert.equal(Object.keys(tr.clue).length,15);assert.equal(Object.keys(tr.storyPreview.specialTitles).length,26);assert.equal(Object.keys(tr.storyPreview.themes).length,11)}
 console.log(lang,context.result,'rendered clues across',cases.length,'cases');
}
console.log('18 language choices: all case-specific name, portrait, item, clue and room mapping checks passed');
