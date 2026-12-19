const { chromium }=require('playwright');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||chromium.executablePath(),headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
 let count=0,maxOverflow=0,problems=[];
 for (const w of [320,360,393,430,768,1024]){
  const context=await browser.newContext({viewport:{width:w,height:850},deviceScaleFactor:1,locale:'de-DE',isMobile:w<700,hasTouch:w<700});
  await context.route('**/*',async r=>{
    if(!r.request().url().startsWith('http://127.0.0.1:8765/'))return r.abort();
    if(r.request().url().endsWith('/index.html')){
      const response=await r.fetch(),html=await response.text();
      // Instrument only the local test response, not the published or bundled game.
      const marker='\n}\n</script>';
      if(!html.includes(marker))throw new Error('No test injection point');
      const body=html.replace(marker,'\nwindow.__mordgrundTest={get cases(){return CASES},load,getRects:roomLabelRects};'+marker);
      return r.fulfill({response,body});
    }
    return r.continue();
  });
  await context.addInitScript(()=>{localStorage.setItem('tr-lang',JSON.stringify('de'));localStorage.setItem('tr-tut',JSON.stringify(true))});
  const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(String(e.message)));
  await page.goto('http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  try{await page.waitForFunction(()=>window.__mordgrundTest?.cases?.length===1400,{},{timeout:20000});}catch(e){console.error('Page errors:',errors,'body:',(await page.locator('body').innerText()).slice(0,300));throw e;}
  for(const id of ["size:4","size:5","size:6","size:7","size:8",1200,1224,1253,1263,1293,1345,1347,1376]){
   const info=await page.evaluate(id=>{
    const {cases,load,getRects}=window.__mordgrundTest;
    const i=typeof id==='string'?cases.findIndex(x=>x.rooms.length===Number(id.split(':')[1])):cases.findIndex(x=>x.id===id);
    load(i);
    const cs=cases[i],n=cs.rooms.length,b=document.getElementById('board'),v=document.getElementById('board-view');
    const board=b.getBoundingClientRect(),view=v.getBoundingClientRect(),layer=b.querySelector('.room-label-layer'),lr=layer.getBoundingClientRect(),rects=getRects(cs);
    const labels=[...layer.querySelectorAll('.room-label')].map(e=>{
     const x=e.getBoundingClientRect(),p=rects[e.dataset.room],right=lr.left+(p.c+p.w)*lr.width/n,bottom=lr.top+(p.r+p.h)*lr.height/n;
     return {name:e.textContent,expected:cs.roomNames[e.dataset.room],vertical:x.bottom-bottom,horizontal:x.right-right,clip:e.scrollWidth-e.clientWidth,left:x.left,top:x.top,width:x.width,height:x.height};
    });
    let click=0;
    for(const cell of b.querySelectorAll('.cell')){
     const x=cell.getBoundingClientRect();
     if(x.width>0&&x.height>0)click++;
    }
    const blocked=b.querySelector('.room-label-layer')&&getComputedStyle(layer).pointerEvents!=='none';
    return {id:cs.id,n,boardWidth:board.width,boardLeft:board.left,boardRight:board.right,viewWidth:view.width,viewScroll:v.scrollWidth-v.clientWidth,windowWidth:innerWidth,cellCount:click,labels,blocked,legend:!!document.querySelector('#room-key-list .room-key-entry')};
   },id);
   if(info.boardRight>info.windowWidth+1||info.boardLeft<-1||info.viewScroll>1||info.cellCount!==info.n*info.n||info.blocked||!info.legend)problems.push({w,id,problem:'board fit',info});
   for(const l of info.labels){maxOverflow=Math.max(maxOverflow,l.vertical,l.horizontal,l.clip);if(l.name!==l.expected||l.horizontal>1.5||l.vertical>1.5||l.clip>1.5)problems.push({w,id,problem:'label',l})}
   count++;
   if(w===360&&id===1200){await page.locator('#board').scrollIntoViewIfNeeded();await page.screenshot({path:'super-iq-full-room-360.png'});}
  }
  if(errors.length)problems.push({w,problem:'JS errors',errors:errors.slice(0,5)});
  await context.close();
 }
 console.log(JSON.stringify({tests:count,maxOverflow,problemCount:problems.length,problems:problems.slice(0,12)},null,2));
 await browser.close();
 if(problems.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
