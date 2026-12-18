import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
const source = await readFile(new URL('../duel-v2.js',import.meta.url),'utf8');
const {joinDuelV2} = await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
function fake(){
 const writes=[]; let value; const ref={
 child(){return ref}, async set(v){await Promise.resolve();value=structuredClone(v);writes.push(value)},
 async remove(){value=null;writes.push(null)},onDisconnect(){return {async remove(){},async cancel(){}}},
 on(event,cb){return cb},off(){}
 };return {db:{ref(){return ref}},writes,get value(){return value}};
}
test('invalid admission rejected before database access',async()=>{
 await assert.rejects(joinDuelV2(null,'uid','bad','h',{}),/Invalid admission/);
});
test('parallel presence patches preserve both changes',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host'});
 await Promise.all([r.presence({e:2}),r.presence({h:3})]);
 assert.deepEqual(f.value.presence,{nm:'Host',role:'h',e:2,h:3});
});
test('null patch removes field and role remains fixed',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host',fin:{s:1}});
 await r.presence({fin:null,role:'g'});
 assert.equal(f.value.presence.role,'h');assert.equal('fin' in f.value.presence,false);
});
test('leave drains writes and rejects later patches',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','g',{nm:'Guest'});
 const p=r.presence({e:1});const settled=Promise.allSettled([p]);
 await r.leave();await settled;
 assert.equal(f.value,null);await assert.rejects(r.presence({e:2}),/Room closed/);
});

test('concurrent leave calls remove the slot only once',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host'});
 await Promise.all([r.leave(),r.leave(),r.leave()]);
 assert.equal(f.writes.filter(x=>x===null).length,1);
});
test('old unsubscribe does not detach newer listener',async()=>{
 const f=fake(),ref=f.db.ref(),removed=[];
 ref.off=(event,cb)=>removed.push(cb);
 const r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host'});
 const old=r.onPeers(()=>{}),next=r.onPeers(()=>{});
 old();next();
 assert.equal(removed.length,3);
 assert.equal(removed[0],removed[1]);
 assert.notEqual(removed[1],removed[2]);
});

test('invalid player names rejected before database access',async()=>{
 for(const nm of ['', '   ', '12345678901234567', 42, null]){
  await assert.rejects(joinDuelV2(null,'uid','abcdefgh','h',{nm}),/Invalid player name/);
 }
});
test('closed room rejects new peer subscriptions',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host'});
 await r.leave();
 assert.throws(()=>r.onPeers(()=>{}),/Room closed/);
});

test('connection changes are reported and ignored after leave',async()=>{
 const f=fake(),r=await joinDuelV2(f.db,'uid','abcdefgh','h',{nm:'Host'});
 const ref=f.db.ref(),states=[];let cb;
 ref.on=(event,listener)=>{cb=listener;return listener};
 r.onConnection(v=>states.push(v));
 cb({val:()=>true});cb({val:()=>false});
 await r.leave();cb({val:()=>true});
 assert.deepEqual(states,[true,false]);
 assert.throws(()=>r.onConnection(()=>{}),/Room closed/);
});
