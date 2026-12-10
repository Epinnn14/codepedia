/*
 * codepedia's service worker:
 *  1. adds the cross-origin isolation headers the WebAssembly compilers need (GitHub Pages and
 *     simple servers can't send them), and
 *  2. keeps a copy of the site and of every compiler you have used, so codepedia works offline.
 * Requests to other sites (the Kotlin compiler service) pass straight through.
 */
const VERSION = 'v1';
const SITE = `codepedia-site-${VERSION}`;
const RUNTIMES = `codepedia-runtimes-${VERSION}`;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('codepedia-') && k !== SITE && k !== RUNTIMES).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

function isolate(res) {
  if (!res || res.status === 0 || res.type === 'opaque') return res;
  const headers = new Headers(res.headers);
  headers.set('Cross-Origin-Opener-Policy', 'same-origin');
  headers.set('Cross-Origin-Embedder-Policy', 'require-corp');
  headers.set('Cross-Origin-Resource-Policy', 'same-origin');
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers });
}

async function cacheFirst(req, name) {
  const cache = await caches.open(name);
  const hit = await cache.match(req, { ignoreSearch: true });
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok && res.type === 'basic') await cache.put(req, res.clone()).catch(() => {});
  return res;
}

async function networkFirst(req) {
  const cache = await caches.open(SITE);
  try {
    const res = await fetch(req);
    if (res.ok && res.type === 'basic') await cache.put(req, res.clone()).catch(() => {});
    return res;
  } catch {
    return (await cache.match(req, { ignoreSearch: true })) ?? (await cache.match(new URL('./', self.registration.scope).href)) ?? Response.error();
  }
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  if (req.cache === 'only-if-cached' && req.mode !== 'same-origin') return;
  const path = url.pathname;
  let res;
  if (path.includes('/rt/')) res = cacheFirst(req, RUNTIMES);
  else if (path.includes('/assets/') || /\.(woff2?|svg|png|ico|webmanifest)$/.test(path)) res = cacheFirst(req, SITE);
  else res = networkFirst(req);
  e.respondWith(res.then(isolate));
});
