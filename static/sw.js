// Yōkoso — keeps the menu working on weak signal once it has been opened.
const V = 'yokoso-v4';
const CORE = ['/', '/menu/', '/visit/', '/manifest.webmanifest', '/icons/icon-192.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  // pages: try the network first so prices stay current; fall back to the saved copy
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(res => { const c = res.clone(); caches.open(V).then(k => k.put(r, c)); return res; })
      .catch(() => caches.match(r).then(m => m || caches.match('/menu/'))));
    return;
  }
  // fonts, images, icons: serve the saved copy instantly, refresh it quietly
  const fonts = u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com';
  const asset = u.origin === location.origin && /\.(png|jpe?g|webp|avif|svg|woff2?|webmanifest|mp4|webm)$/i.test(u.pathname);
  if (fonts || asset) {
    e.respondWith(caches.open(V).then(k => k.match(r).then(m => {
      const net = fetch(r).then(res => { if (res && (res.ok || res.type === 'opaque')) k.put(r, res.clone()); return res; }).catch(() => m);
      return m || net;
    })));
  }
});
