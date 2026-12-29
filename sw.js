// Jaringan dahulu supaya pembaruan langsung terlihat; cache dipakai ketika luring.
const C = "tpa-v1";
const G = ["kosakata","padanan","analogi","pemahaman","hitung","deret","komparasi","cerita","formal","analitis","ruang","logis"];
const F = ["./","index.html","style.css","app.js","icon.svg","icon-192.png","icon-512.png","manifest.webmanifest","fonts/archivo.woff2",...G.map(g => `data/${g}.json`)];
self.addEventListener("install", e => e.waitUntil(caches.open(C).then(c => c.addAll(F)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith("tpa-") && x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const s = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(e.request, s))); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});
