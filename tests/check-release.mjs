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
