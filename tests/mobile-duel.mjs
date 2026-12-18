import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const url=process.env.TEST_URL||'http://127.0.0.1:8765/';
const browser=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{channel:'chrome'});
const errors=[];
async function player(width){
 const page=await browser.newPage({locale:'de-DE',viewport:{width,height:780},isMobile:true,hasTouch:true});
 page.setDefaultTimeout(7500);
 page.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
 page.on('request',r=>{if(r.url().startsWith('https:'))errors.push(r.url())});
 await page.goto(url);
 await page.tap('#tsk');
 await page.waitForSelector('#tray .chip');
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow '+width);
 if(process.env.CAPTURE)await page.screenshot({path:process.env.CAPTURE+width+'.png',fullPage:true});
 return page;
}
const cs=JSON.parse(readFileSync('cases.json')).cases[0];
async function place(page,k){
 const [r,c]=cs.sol[k];
 if(await page.getAttribute('[data-p="'+k+'"]','aria-pressed')!=='true')await page.tap('[data-p="'+k+'"]');
 await page.tap('[data-r="'+r+'"][data-c="'+c+'"]');
}
try{
 const solo=await player(320);
 await solo.tap("#clues .ck");await solo.reload();await solo.waitForSelector("#clues li.off");
 await place(solo,0);await solo.tap("#reset");assert.equal(await solo.locator(".slot .tok").count(),0);
 await place(solo,0);await solo.tap('#undo');
 assert.equal(await solo.locator('.slot .tok').count(),0);
 for(let i=0;i<cs.sol.length;i++)await place(solo,i);
 await solo.tap('[data-a="'+cs.murderer+'"]');
 await solo.waitForSelector('.case-stamp');
 assert.equal(await solo.locator('.victory-stars b').count(),3);
 console.log('Solo solved');
 const host=await player(390),guest=await player(360);
 for(const p of [host,guest])await p.tap('[data-m=o]');
 await host.tap('#mk');
 const code=await host.innerText('.code');
 await guest.fill('#oc',code);await guest.tap('#jn');
 await host.tap('#st');
 await guest.waitForSelector('.big');
 await guest.waitForSelector('#ov.on',{state:'hidden'});
 await guest.context().setOffline(true);
 await guest.waitForSelector('#networkStatus:not(:empty)');
 await place(guest,0);
 await guest.context().setOffline(false);
 await host.waitForFunction(()=>document.querySelector('#turn').textContent.includes('1/'));
 assert.equal(await guest.locator('.slot .tok').count(),1);
 for(const page of [guest,host]){
   for(let i=page===guest?1:0;i<cs.sol.length;i++)await place(page,i);
   await page.tap('[data-a="'+cs.murderer+'"]');
 }
 for(const page of [host,guest])await page.waitForSelector('#card[data-v=result]');
 await host.tap('#rv');
 await guest.waitForSelector('#card[data-v=count]');
 await guest.waitForSelector('#ov.on',{state:'hidden'});
 assert.equal(await guest.locator('.slot .tok').count(),0);
 assert.deepEqual(errors,[]);
 console.log('Duel joined, reconnected, completed and restarted');
}finally{await browser.close()}
