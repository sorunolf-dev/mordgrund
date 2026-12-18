import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {readFileSync,mkdirSync} from 'node:fs';
const cs=JSON.parse(readFileSync('cases.json')).cases[0];
const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium'});
try{
const errors=[];
const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1});
page.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
page.setDefaultTimeout(3000);
const url=process.env.TEST_URL||'http://127.0.0.1:3000/muster/';
await page.goto(url);
const dir=process.env.CAPTURE||'../scratch/muster';
mkdirSync(dir,{recursive:true});
async function shot(name,fullPage=false){
 await page.waitForTimeout(220);
 assert(!/\p{Extended_Pictographic}/u.test(await page.locator('body').innerText()));
 await page.screenshot({path:dir+'/'+name+'.png',fullPage});
}
const tap=s=>page.tap(s);
await shot('start',true);
assert.equal(await page.locator('.cell').count(),16);
assert.deepEqual(await page.evaluate(()=>cs),cs);
for(const width of [320,360,412,820,390]){
 await page.setViewportSize({width,height:844});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 if(width===820)await shot('tablet',true);
}
for(const id of ['menu','help','story']){
 await tap('#'+id);await shot(id);await tap('article>button:last-child');
}
await tap('#menu');await page.getByText('Personenakte',{exact:true}).tap();
await shot('personen');await tap('article>button:last-child');
await tap('#mark');await tap('.cell[data-r="0"][data-c="2"]');await tap('#undo');
await tap('#mark');
await tap('#clues .ck');await tap('#clues li:nth-child(2) button');
for(const [i,[r,c]] of cs.sol.entries()){
 const person='#tray [data-p="'+i+'"]';
 if(await page.getAttribute(person,'aria-pressed')!=='true')await tap(person);
 await tap('.cell[data-r="'+r+'"][data-c="'+c+'"]');
 if(i===1){await page.evaluate(()=>scrollTo(0,0));await shot('spiel',true)}
}
await shot('frage');
await tap('.choices [data-p="'+cs.murderer+'"]');
await page.waitForTimeout(900);await shot('finale');
assert.equal(await page.locator('.earned').count(),3);
await tap('article>button');await tap('#hint');assert.equal(await page.locator('.figure').count(),1);
assert.deepEqual(errors,[]);
console.log('Grandhotel OK');
}finally{await browser.close()}
