import http from 'node:http';
import {readFileSync} from 'node:fs';
import {randomBytes} from 'node:crypto';
const read=name=>readFileSync(new URL('../'+name,import.meta.url));
const cases=JSON.parse(read('cases.json')).cases;
const rooms=new Map();
const ttl=120000;
function expire(){
  for(const [code,room] of rooms){
    if(Date.now()-room.h.at>ttl) rooms.delete(code);
    else if(room.g && Date.now()-room.g.at>ttl) delete room.g;
  }
}
setInterval(expire,15000).unref();
const integer=(n,max)=>Number.isInteger(n)&&n>=0&&n<=max;
function validate(p){
  if(!p||typeof p.nm!=='string'||!p.nm.trim()||p.nm.length>16||
    !integer(p.cs,cases.length-1)||!integer(p.rd,1e6)||!integer(p.pl,cases[p.cs].people.length)||
    !integer(p.e,999)||!integer(p.h,99))return false;
  const f=p.fin;
  return f===null||(integer(f?.s,1e6)&&integer(f.e,999)&&integer(f.h,99)&&f.sc===f.s+20*f.e+45*f.h);
}
function duel({code,role,action,token,p},res){
  const fail=status=>{res.writeHead(status);res.end('{}')};
  if(typeof code!=='string'||!/^[a-z0-9]{8}$/.test(code)||!['h','g'].includes(role))return fail(400);
  expire();
  let room=rooms.get(code);
  if(action==='join'){
    if(!validate(p)||p.rd!==0||p.fin!==null)return fail(400);
    if(room?.[role]||(!room&&role==='g')||(!room&&rooms.size>=100))return fail(409);
    room??={};
    token=randomBytes(32).toString('hex');
    room[role]={token};
    rooms.set(code,room);
  }
  const slot=room?.[role];
  if(!slot||slot.token!==token)return fail(403);
  if(action==='leave'){
    if(role==='h')rooms.delete(code);else delete room.g;
    return res.end('{}');
  }
  if(action==='sync'){
    if(!validate(p))return fail(400);
    if(p.rd<slot.p.rd||p.rd>(role==='h'?slot.p.rd+1:room.h.p.rd)||
      (p.rd===slot.p.rd&&p.cs!==slot.p.cs)||
      (role==='g'&&p.rd>0&&p.rd===room.h.p.rd&&p.cs!==room.h.p.cs))return fail(409);
  }else if(action!=='join')return fail(400);
  const {nm,cs,rd,pl,e,h,fin}=p;
  slot.p={role,nm,cs,rd,pl,e,h,fin:fin&&{s:fin.s,e:fin.e,h:fin.h,sc:fin.sc}};
  slot.at=Date.now();
  const other=room[role==='h'?'g':'h'];
  res.end(JSON.stringify({token,peer:other?.p,connected:!!other&&Date.now()-other.at<8000}));
}
const html=()=>read('index.html').toString()
  .replace('else RM=fbRoom;',()=>read('isolated/client.js').toString())
  .replace('navigator.serviceWorker.register("sw.js")','Promise.resolve()')
  .replace('async function initFB(){','async function initFB(){throw Error("Firebase disabled");')
  .replace(/Für das Online-Duell wird eine Verbindung[^"]+/,'Privater Test ohne Firebase. Nutze einen Spitznamen. Spielname und Spielstand bleiben im Arbeitsspeicher bis zum Verlassen oder rund zwei Minuten nach dem letzten Kontakt. Öffne die Spielseite in einem zweiten Tab und gib dort den Code ein.');
const types={json:'application/json',html:'text/html',png:'image/png',webmanifest:'application/manifest+json'};
http.createServer(async(req,res)=>{
  res.setHeader('Cache-Control','no-store');
  res.setHeader('Referrer-Policy','no-referrer');
  res.setHeader('X-Content-Type-Options','nosniff');
  res.setHeader('Content-Security-Policy',"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'");
  try{
    if(req.url==='/duel'&&req.method==='POST'&&req.headers['content-type']==='application/json'&&
        (!req.headers['sec-fetch-site']||req.headers['sec-fetch-site']==='same-origin')){
      let body='';
      for await(const part of req){body+=part;if(body.length>2048)throw Error()}
      res.setHeader('Content-Type','application/json');
      return duel(JSON.parse(body),res);
    }
    const path=new URL(req.url,'http://localhost').pathname.slice(1)||'index.html';
    if(path==='muster'){res.writeHead(302,{Location:'/muster/'});return res.end()}
    if(/^muster\/(index\.html|style\.css|art\.js|play\.js|start\.png|spiel\.png|frage\.png|finale\.png|tablet\.png|story\.png|menu\.png|personen\.png|help\.png)?$/.test(path)){
      const file=path==='muster/'?'muster/index.html':path;
      res.setHeader('Content-Type',({...types,css:'text/css',js:'text/javascript'})[file.split('.').pop()]);
      return res.end(read(file));
    }
    if(!/^(index\.html|cases\.json|lang-[a-z]{2}\.json|manifest\.webmanifest|(maskable-512|icon-192|icon-512|sorunolf)\.png|(datenschutz|datenloeschung|rechtliches)\.html)$/.test(path)){
      res.writeHead(404);return res.end();
    }
    res.setHeader('Content-Type',types[path.split('.').pop()]);
    res.end(path==='index.html'?html():read(path));
  }catch{res.writeHead(400);res.end('{}')}
}).listen(Number(process.env.PORT||3000),'0.0.0.0');
