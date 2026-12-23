// Network first, so a new version always arrives; the saved copy is used when there is no connection or it is very slow.
const C = 'mh-files';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const q = e.request; if (q.method !== 'GET' || new URL(q.url).origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(C), key = q.url.split(/[?#]/)[0], old = await c.match(key), code = /\/$|\.(html|js|css|json|webmanifest)$/.test(key);
    const net = fetch(q.url, { cache: code ? 'no-cache' : 'default' }).then(r => { if (r.ok) e.waitUntil(c.put(key, r.clone())); return r; });
    if (!old) return net;
    return Promise.race([net.then(r => r.ok ? r : old), new Promise(r => setTimeout(() => r(old), code ? 6000 : 3000))]).catch(() => old);
  })());
});
