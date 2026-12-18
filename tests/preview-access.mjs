import assert from 'node:assert/strict';
import {randomBytes} from 'node:crypto';
const base=process.env.TEST_URL||'http://127.0.0.1:8765/';
const code=randomBytes(4).toString('hex');
const p={nm:'Gast',rd:0,cs:0,pl:0,e:0,h:0,fin:null};
async function post(data,status=200){
 const response=await fetch(base+'duel',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code,action:'join',role:'g',p,...data})});
 assert.equal(response.status,status);
 return response.json();
}
for(const path of ['.git/config','database-debug.log','isolated/server.mjs','sw.js'])
 assert.equal((await fetch(base+path)).status,404);
await post({},409);
await post({code:'bad',role:'h'},400);
const host=await post({role:'h'});
await post({role:'h'},409);
const guest=await post({});
assert(!JSON.stringify(guest).includes(host.token));
await post({},409);
await post({action:'sync',token:host.token},403);
await post({action:'leave'},403);
await post({action:'sync',token:guest.token,p:{...p,rd:1}},409);
await post({action:'sync',token:guest.token,p:{...p,pl:999}},400);
await post({action:'sync',token:guest.token,p:{...p,fin:{s:1,e:2,h:0,sc:1}}},400);
await post({action:'leave',role:'h',token:host.token});
await post({action:'sync',token:guest.token},403);
console.log('Preview file isolation, admission, session ownership, round and score checks passed');
