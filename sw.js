// Mordgrund: cache only known public game assets.
const CACHE = "mordgrund-v8";
const FILES = ["./","index.html","cases.json","manifest.webmanifest","icon-192.png","icon-512.png","maskable-512.png","sorunolf.png","datenschutz.html","datenloeschung.html","rechtliches.html",...["en","es","fr","it","nl","pl","pt","tr","zh"].map(l=>"lang-"+l+".json")];
const allowed = new Set(FILES.map(f=>new URL(f,self.registration.scope).href));
self.addEventListener("install",e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("mordgrund-")&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{
 const req=e.request,u=new URL(req.url);
 if(req.method!=="GET"||u.origin!==location.origin)return;
 if(!allowed.has(u.href)&&req.mode!=="navigate")return;
 e.respondWith((async()=>{
  const cache=await caches.open(CACHE);
  try{
   const response=await fetch(req);
   if(response.ok&&allowed.has(u.href))await cache.put(req,response.clone()).catch(()=>{});
   return response;
  }catch(error){
   const cached=await cache.match(req);
   if(cached)return cached;
   if(req.mode==="navigate")return (await cache.match(new URL("index.html",self.registration.scope).href))||Response.error();
   return Response.error();
  }
 })());
});
