/* Lets the page open without a connection. The newest version is used when the network answers within 3 seconds,
   and the copy kept from the last visit otherwise. */
const CACHE = 'canileavenow';
self.addEventListener('install', (e) => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then((c) => c.add('./'))); });
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', (e) => {
  if (e.request.mode !== 'navigate') return;
  const kept = () => caches.open(CACHE).then((c) => c.match('./'));
  const fresh = fetch(e.request).then((r) => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then((c) => c.put('./', copy))); }
    return r;
  });
  const late = new Promise((done) => setTimeout(done, 3000)).then(kept).then((r) => r || fresh);
  e.respondWith(Promise.race([fresh, late]).catch(() => kept().then((r) => r || Response.error())));
});
