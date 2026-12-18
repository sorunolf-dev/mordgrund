import {readFile,readdir} from 'node:fs/promises';
import {spawnSync} from 'node:child_process';
import assert from 'node:assert/strict';
const root=new URL('../',import.meta.url);
for(const name of await readdir(root)){
 if(name.endsWith('.json')||name.endsWith('.webmanifest'))JSON.parse(await readFile(new URL(name,root),'utf8'));
}
const html=await readFile(new URL('index.html',root),'utf8');
for(const match of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)){
 if(/\bsrc\s*=/.test(match[1])||!match[2].trim())continue;
 const result=spawnSync(process.execPath,['--check'],{input:match[2],encoding:'utf8'});
 assert.equal(result.status,0,result.stderr);
}
const result=spawnSync(process.execPath,['--check',new URL('sw.js',root).pathname],{encoding:'utf8'});
assert.equal(result.status,0,result.stderr);
console.log('JSON and JavaScript syntax checks passed');

const legalPages=['datenschutz.html','datenloeschung.html','rechtliches.html'];
const swSource=await readFile(new URL('sw.js',root),'utf8');
for(const name of legalPages){
 const page=await readFile(new URL(name,root),'utf8');
 assert.match(page,/<html\b[^>]*lang=/i,name+' language missing');
 assert.match(page,/<title>[^<]+<\/title>/i,name+' title missing');
 assert.ok(swSource.includes('"'+name+'"'),name+' missing from offline assets');
 for(const match of page.matchAll(/href="([^"]+)"/g)){
  const href=match[1];
  if(/^(?:https?:|mailto:|#)/i.test(href)||href==='./')continue;
  await readFile(new URL(href,root),'utf8');
 }
}
assert.ok(html.includes('href="rechtliches.html"'),'Legal navigation missing');
assert.ok(html.includes('a.href="datenloeschung.html"'),'In-game deletion link missing');
const legal=await readFile(new URL('rechtliches.html',root),'utf8');
assert.ok(legal.includes('mailto:'),'Support contact missing');
assert.ok(!/href="[^"]*(?:entwurf|draft)[^"]*"/i.test(legal),'Unapproved legal draft linked');
console.log('Legal resource and offline link checks passed');
