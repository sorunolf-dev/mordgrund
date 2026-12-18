import {readFile} from 'node:fs/promises';
import {before,after,test} from 'node:test';
import {initializeTestEnvironment,assertFails,assertSucceeds} from '@firebase/rules-unit-testing';

let env;
before(async()=>{env=await initializeTestEnvironment({projectId:'demo-mordgrund',database:{rules:await readFile(new URL('../database.rules.v2.candidate.json',import.meta.url),'utf8')}})});
after(async()=>{await env?.cleanup()});
test('duel access and validation',async()=>{
 const h=env.authenticatedContext('host').database(),g=env.authenticatedContext('guest').database(),x=env.authenticatedContext('outsider').database(),a=env.unauthenticatedContext().database();
 const path='duels_v2/abcd1234',slot=(db,r)=>db.ref(path+'/'+r),room=db=>db.ref(path);
 const set=(r,v)=>r.set(v),get=r=>r.once('value'),remove=r=>r.remove();
 const entry=(uid,role,extra={})=>({uid,presence:{nm:'Player',role,...extra}});
 await assertFails(set(slot(g,'g'),entry('guest','g')));
 await assertFails(set(slot(a,'h'),entry('host','h')));
 await assertSucceeds(set(slot(h,'h'),entry('host','h')));
 await assertFails(get(room(x)));
 await assertFails(get(room(a)));
 await assertFails(set(slot(h,'g'),entry('host','g')));
 await assertSucceeds(set(slot(g,'g'),entry('guest','g')));
 await assertSucceeds(get(room(h)));
 await assertSucceeds(get(room(g)));
 await assertFails(set(slot(x,'g'),entry('outsider','g')));
 await assertFails(remove(slot(g,'h')));
 await assertFails(set(slot(h,'h'),entry('host','h',{nm:'12345678901234567'})));
 await assertFails(set(slot(h,'h'),entry('host','h',{nm:''})));
 await assertFails(set(slot(h,'h'),entry('host','h',{unknown:1})));
 await assertFails(set(slot(h,'h'),entry('host','h',{fin:{s:10,e:1,h:0,sc:1}})));
 await assertSucceeds(set(slot(h,'h'),entry('host','h',{fin:{s:10,e:1,h:0,sc:30}})));
 await assertSucceeds(remove(slot(g,'g')));
 await assertFails(get(room(g)));
 await assertSucceeds(remove(slot(h,'h')));
});

test('concurrent admission and room isolation',async()=>{
 const h=env.authenticatedContext('race-host').database(),a=env.authenticatedContext('race-a').database(),b=env.authenticatedContext('race-b').database();
 const path='duels_v2/race1234';
 const entry=(uid,role)=>({uid,presence:{nm:'Player',role}});
 await assertSucceeds(h.ref(path+'/h').set(entry('race-host','h')));
 const attempts=await Promise.allSettled([a.ref(path+'/g').set(entry('race-a','g')),b.ref(path+'/g').set(entry('race-b','g'))]);
 if(attempts.filter(x=>x.status==='fulfilled').length!==1)throw Error('Exactly one guest must be admitted');
 const winner=attempts[0].status==='fulfilled'?a:b,loser=winner===a?b:a;
 await assertSucceeds(winner.ref(path).once('value'));
 await assertFails(loser.ref(path).once('value'));
 await assertFails(h.ref('duels_v2').once('value'));
 await assertFails(h.ref('duels_v2/other123').once('value'));
 await assertFails(winner.ref(path+'/g/presence/pl').set(7));
 await assertFails(winner.ref(path+'/g/presence/e').set(0.5));
 await assertFails(winner.ref(path+'/g/presence/role').set('h'));
 await assertSucceeds(winner.ref(path+'/g').remove());
 await assertSucceeds(h.ref(path+'/h').remove());
});

test('invalid room identifiers rejected at server',async()=>{
 const db=env.authenticatedContext('code-host').database();
 const entry={uid:'code-host',presence:{nm:'Host',role:'h'}};
 for(const code of ['abcd','ABCDEFGHI','ABCD1234','abc-1234','abcdefghi']){
  await assertFails(db.ref('duels_v2/'+code+'/h').set(entry));
 }
 await assertSucceeds(db.ref('duels_v2/code1234/h').set(entry));
 await assertSucceeds(db.ref('duels_v2/code1234/h').remove());
});
