// Mordgrund Offline-Modus: Spiel und Fälle werden zwischengespeichert.
const CACHE = "mordgrund-v4";
const FILES = ["./", "index.html", "cases.json", "manifest.webmanifest", "icon-192.png", "icon-512.png", "sorunolf.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return; // Firebase usw. nie zwischenspeichern
  // Erst Netz (damit Updates sofort ankommen), bei Offline aus dem Zwischenspeicher
  e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(CACHE).then(c => c.put(e.request, cp)); return r; })
    .catch(() => caches.match(e.request).then(m => m || caches.match("index.html"))));
});
