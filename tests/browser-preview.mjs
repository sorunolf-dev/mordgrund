import {chromium} from 'playwright';
import assert from 'node:assert/strict';
const browser=await chromium.launch({headless:true,...(process.env.CHROME?{executablePath:process.env.CHROME}:{channel:'chrome'})});
try{
 const page=await browser.newPage({locale:'de-DE',viewport:{width:390,height:844},isMobile:true,hasTouch:true});
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.route('https://**/*',r=>r.abort());
 await page.goto(process.env.TEST_URL||'http://127.0.0.1:8765/');
 await page.locator('#board .cell').first().waitFor();
 if(await page.locator('#tsk').isVisible())await page.locator('#tsk').click();
 await page.locator('#tray .chip').first().waitFor();
 await page.locator('#dsg').click();
 await page.locator('#card').getByText('Datenschutz',{exact:true}).waitFor();
 await page.locator('#cl').click();
 await page.locator('#lang').click();
 await page.locator('[data-lg="en"]').click();
 await page.waitForFunction(()=>document.documentElement.lang==='en');
 await page.locator('#board .cell').first().waitFor();
 assert.deepEqual(errors,[]);
 console.log('Mobile preview startup, tutorial exit, privacy and language switch passed');
}finally{await browser.close()}
