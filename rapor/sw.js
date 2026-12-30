/* Service worker Aplikasi Rapor.
   - Halaman dan berkas aplikasi: jaringan dulu (selalu versi terbaru bila online), cadangan dari cache bila offline atau jaringan lambat (> 5 detik).
   - Pustaka Firebase dan XLSX dari CDN (berversi): disimpan di cache supaya aplikasi bisa dibuka tanpa internet.
   - Data nilai TIDAK lewat sini: Firestore punya cache sendiri di perangkat. Permintaan lain (API Firebase, dll.) tidak disentuh. */
const V="rapor-v2.3.0",
APP=["./","index.html","css/sampul.css?v=2.3.0","js/gambar.js?v=2.3.0","js/sampul.js?v=2.3.0","js/pusat.js?v=2.3.0","js/hadir.js?v=2.3.0","js/sesi.js?v=2.3.0","manifest.webmanifest","icon-192.png","icon-512.png"],
CDN=["https://www.gstatic.com/firebasejs/10.12.5/firebase-app-compat.js","https://www.gstatic.com/firebasejs/10.12.5/firebase-auth-compat.js","https://www.gstatic.com/firebasejs/10.12.5/firebase-firestore-compat.js","https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"],
isCdn=u=>/^https:\/\/www\.gstatic\.com\/firebasejs\/[\d.]+\/[\w.-]+\.js$/.test(u)||/^https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/xlsx\/[\d.]+\/[\w.-]+\.js$/.test(u);
// "cdn" = cache dulu, "app" = jaringan dulu, "" = tidak disentuh
function rute(method,url,origin,mode){if(method!="GET")return"";if(isCdn(url))return"cdn";try{if(new URL(url).origin!==origin)return""}catch(e){return""}return"app"}
if(typeof self!="undefined"&&typeof self.addEventListener=="function"){
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>Promise.all([...APP.map(u=>c.add(new Request(u,{cache:"reload"})).catch(()=>{})),...CDN.map(u=>c.add(new Request(u,{mode:"no-cors"})).catch(()=>{}))])).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=V&&x.startsWith("rapor-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function jaringanDulu(r){const nav=r.mode=="navigate",ck=nav?new Request(new URL("index.html",self.registration.scope).href):r,
 cad=()=>caches.match(ck,{ignoreSearch:true}).then(h=>h||(nav?caches.match("./",{ignoreSearch:true}):undefined));
 return new Promise(res=>{let selesai=0;const beri=x=>{if(!selesai&&x){selesai=1;res(x)}},
  t=setTimeout(()=>cad().then(beri),5000);
  fetch(r).then(x=>{clearTimeout(t);if(x&&x.ok){const y=x.clone();caches.open(V).then(c=>c.put(ck,y)).catch(()=>{})}if(!selesai){selesai=1;res(x)}}).catch(()=>{clearTimeout(t);cad().then(h=>{if(!selesai){selesai=1;res(h||Response.error())}})})})}
self.addEventListener("fetch",e=>{const r=e.request,k=rute(r.method,r.url,self.location.origin,r.mode);if(!k)return;
 if(k=="cdn")e.respondWith(caches.match(r).then(h=>h||fetch(r).then(x=>{const y=x.clone();caches.open(V).then(c=>c.put(r,y)).catch(()=>{});return x})));
 else e.respondWith(jaringanDulu(r))});
}
if(typeof module!="undefined")module.exports={rute,isCdn};
