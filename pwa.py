import json,hashlib,shutil,os
# the app asks for this file to find newly published books
for f in ('library.json','readings.json'):
    if os.path.exists(f): shutil.copy(f,'site/'+f)
for n in (180,192,512): shutil.copy(f'icons/icon-{n}.png',f'site/icon-{n}.png')
json.dump({"name":"المنجلية","short_name":"المنجلية","lang":"ar","dir":"rtl","start_url":"./","scope":"./","display":"standalone","background_color":"#0f5c57","theme_color":"#0f5c57",
 "icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png"} for n in (192,512)]},open('site/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
v=hashlib.md5(open('site/index.html','rb').read()).hexdigest()[:8]
open('site/sw.js','w').write('''// offline copy: try the network first so updates arrive, fall back to the saved copy
const CACHE='slides-%s';
const FILES=['./','readings.json','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('slides-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const copy=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copy))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
''' % v)
