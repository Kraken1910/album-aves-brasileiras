// Página e dados: tenta a internet, cai para a cópia guardada. Figurinhas: usa a cópia primeiro.
const C='album-aves';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const q=e.request,u=new URL(q.url);
  if(q.method!=='GET')return;
  const font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if(u.origin!==location.origin&&!font)return;
  e.respondWith((async()=>{
    const c=await caches.open(C),old=await c.match(q,{ignoreSearch:true});
    if(old&&(font||u.pathname.includes('/fig/')))return old;
    const net=fetch(q).then(r=>{if(r.ok||r.type==='opaque')e.waitUntil(c.put(q,r.clone()));return r});
    if(!old)return net;
    net.catch(()=>{});
    return Promise.race([net.catch(()=>old),new Promise(ok=>setTimeout(ok,4000,old))]);
  })());
});
