// Firebase tiruan di memori untuk uji layar Rapor
(() => {
  const D = window.__D = JSON.parse(localStorage.getItem('__D') || 'null') || window.__AWAL; const dengar = []; window.__tulis = [];
  const simpan = () => localStorage.setItem('__D', JSON.stringify(D)); const salin = x => JSON.parse(JSON.stringify(x));
  const gabung = (a, b) => { for (const k in b) { if (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object') gabung(a[k], b[k]); else a[k] = b[k]; } return a; };
  const snapD = (c, id) => { const x = (D[c] || {})[id]; return { id, exists: x !== undefined, data: () => x === undefined ? undefined : salin(x) }; };
  const kabar = () => { simpan(); setTimeout(() => dengar.forEach(f => f()), 0); };
  const tul = (c, id, d, o) => { D[c] = D[c] || {}; D[c][id] = o && o.merge ? gabung(D[c][id] || {}, salin(d)) : salin(d); window.__tulis.push([c, id, salin(d)]); };
  const doc = (c, id) => ({ id, c, get: async () => snapD(c, id), set: async (d, o) => { tul(c, id, d, o); kabar(); }, update: async d => { tul(c, id, d, { merge: true }); kabar(); }, delete: async () => { delete (D[c] || {})[id]; window.__tulis.push([c, id, null]); kabar(); }, onSnapshot(f) { const g = () => f(snapD(c, id)); dengar.push(g); setTimeout(g, 5); return () => dengar.splice(dengar.indexOf(g), 1); } });
  const kueri = (c, w, n) => ({ where: (k, o, v) => kueri(c, [...w, [k, v]], n), limit: m => kueri(c, w, m), orderBy: () => kueri(c, w, n), startAfter: () => kueri(c, w, n),
    async get(o) { window.__baca = (window.__baca || []).concat([[c, o]]); const L = Object.keys(D[c] || {}).filter(id => w.every(([k, v]) => D[c][id][k] === v)).slice(0, n || 1e9).map(id => snapD(c, id)); return { docs: L, size: L.length, empty: !L.length, forEach: f => L.forEach(f), metadata: {} }; },
    onSnapshot(f) { const g = async () => f(await this.get()); dengar.push(g); setTimeout(g, 5); return () => dengar.splice(dengar.indexOf(g), 1); } });
  let nid = 0; const db = { settings() {}, enablePersistence: async () => {}, waitForPendingWrites: async () => {}, terminate: async () => {}, clearPersistence: async () => {},
    collection: c => ({ ...kueri(c, []), doc: id => doc(c, id || 'baru' + ++nid), add: async d => { const id = 'baru' + ++nid + Math.random().toString(36).slice(2, 6); tul(c, id, d); kabar(); return { id }; } }),
    batch: () => { const L = []; return { set: (r, d, o) => L.push([r, d, o]), update: (r, d) => L.push([r, d, { merge: true }]), delete: r => L.push([r, null]), commit: async () => { L.forEach(([r, d, o]) => d === null ? delete D[r.c][r.id] : tul(r.c, r.id, d, o)); kabar(); } }; } };
  const u = window.__USER; const auth = { currentUser: u, onAuthStateChanged: f => setTimeout(() => f(u), 5), signOut: async () => {}, setPersistence: async () => {}, signInWithEmailAndPassword: async () => {} };
  const fs = () => db; fs.FieldValue = { serverTimestamp: () => 'waktu', delete: () => null }; const au = () => auth; au.Auth = { Persistence: { LOCAL: 'local', SESSION: 'session' } };
  window.firebase = { initializeApp: () => ({}), firestore: fs, auth: au, app: () => ({}) };
})();
