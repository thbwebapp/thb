// dunia.js - memasang satu dunia ke dalam adegan: tanah, langit, pohon, bangunan, peti, gerbang, bahan
import { THREE, C, V3, TAU, G, jeda, jepit } from './alat.js';
import { Medan, buatRumput, BATAS } from './medan.js';
import { Langit } from './langit.js';
import { Tumbuhan } from './tumbuhan.js';
import { Bangun, buatPeti, buatPermata } from './bangunan.js';
import { JAGAT, sebar } from './jagat.js';
import { bahanAjaib } from './bahan.js';
export const MUTU = { rendah: { nama: 'Ringan', bayangan: 0, rumput: 0, jarakRumput: 30, pohonDekat: 22, pohonJauh: 90, skala: .7, garis: false }, sedang: { nama: 'Sedang', bayangan: 1024, rumput: 6000, jarakRumput: 36, pohonDekat: 34, pohonJauh: 140, skala: .85, garis: true }, tinggi: { nama: 'Bagus', bayangan: 2048, rumput: 16000, jarakRumput: 50, pohonDekat: 50, pohonJauh: 210, skala: 1, garis: true, tinggi: true } };
export class Dunia {
  constructor(id, mutu) { this.id = id; this.D = JAGAT[id]; this.mutu = mutu; this.scene = new THREE.Scene(); this.hidup = []; }
  async bangun(kabarkan = () => {}) {
    const D = this.D, s = this.scene; kabarkan(.1); await jeda(0); const M = this.medan = new Medan(D); s.add(M.grup); kabarkan(.35); await jeda(0); const B = new Bangun(M); D.bangun(B, D, M); s.add(B.selesai()); this.B = B; kabarkan(.55); await jeda(0);
    for (const q of B.hidup) if (q.jenis === 'kincir') { const g = new THREE.Group(), m = new THREE.MeshToonMaterial({ color: '#f4ead4', side: THREE.DoubleSide }), k = new THREE.MeshToonMaterial({ color: '#6a4a34' }); for (let i = 0; i < 4; i++) { const a = i / 4 * TAU, l = new THREE.Mesh(new THREE.BoxGeometry(.16, 6, .12), k), p = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 4.6), m); l.position.set(Math.sin(a) * 3, Math.cos(a) * 3, 0); l.rotation.z = -a; p.position.set(Math.sin(a) * 3.4 + Math.cos(a) * .6, Math.cos(a) * 3.4 - Math.sin(a) * .6, 0); p.rotation.z = -a; g.add(l, p); } g.position.copy(q.p); g.rotation.y = q.r; g.traverse((o) => { o.castShadow = true; }); s.add(g); this.hidup.push((dt) => { g.rotation.z += dt * .5; }); }
    this.langit = new Langit(s, M, D.langit, this.mutu); this.tumbuhan = new Tumbuhan(M, this.mutu, D); s.add(this.tumbuhan.grup); this.rumput = buatRumput(M, this.mutu, D.rumput || {}); if (this.rumput) s.add(this.rumput); kabarkan(.8); await jeda(0); this.isi = sebar(D, M); return this;
  }
  // peti, bahan, dan permata muncul sesuai kemajuan pemain
  pasangPeti(sudah) { this.peti = []; for (const p of this.isi.peti) { const id = `peti:${this.id}:${p.j}${p.i}`, g = buatPeti(p.j), y = this.medan.lantai(p.x, p.z, this.medan.tinggi(p.x, p.z) + 1.2, 1); g.position.set(p.x, y, p.z); g.rotation.y = (p.x * 7 + p.z * 3) % TAU; const buka = sudah(id); if (buka) g.tutup.rotation.x = -1.9; this.scene.add(g); this.peti.push({ ...p, id, g, y, buka, kunci: !buka && (p.teka ? 'teka' : p.ruang ? 'ruang' : p.sarang !== undefined ? 'sarang' : null) }); } return this.peti; }
  tempat(n) { const T = this.D.tempat[n] || this.D.tempat.desa || this.D.tempat.arena; return new V3(T.x, this.medan.lantai(T.x, T.z, this.medan.tinggi(T.x, T.z) + 2, 2), T.z); }
  permata(p) { const [, a, b] = this.D.permata || [0, '#fff', '#ffe08a'], m = buatPermata(a, b, .55); m.position.copy(p); this.scene.add(m); this.hidup.push((dt) => { m.rotation.y += dt * 1.2; }); return m; }
  tik(dt, p, kamera) { this.langit.tik(dt, p); this.tumbuhan.perbarui(p.x, p.z); if (this.rumput) { this.rumput.uni.uPus.value.copy(kamera ? kamera.position.clone().lerp(p, .7) : p); this.rumput.uni.uInjak.value.copy(p); } for (const f of this.hidup) f(dt); }
  batasi(p) { const d = Math.hypot(p.x, p.z); if (d > BATAS - 4) { p.x *= (BATAS - 4) / d; p.z *= (BATAS - 4) / d; } }
  buang() { this.medan.buang(); this.tumbuhan.buang(); this.scene.traverse((o) => { if (o.isMesh && !o.isSkinnedMesh && o.geometry && !o.geometry.userData.tetap) o.geometry.dispose(); }); this.langit.sinar.shadow.map?.dispose(); this.langit.sinar.dispose(); }
}
// ruang dungeon: lorong pecahan di tengah kehampaan
export function duniaRuang(asal, benih = 1) {
  const A = JAGAT[asal], w = A.permata?.[2] || '#a58bff'; const D = { id: 'ruang', n: 'Ruang Retakan', permata: A.permata, lagu: 'tarung', warna: { rumput: ['#3c3458', '#5a4e80'], tanah: '#4a4068', jalan: '#7a6ca0', tebing: '#2c2444' }, lubang: -20, dasar: -30, jembatan: true, lebarJalan: 3, langit: { ...A.langit, atas: '#0c0820', kaki: w, sinar: '#ffe8ff', kuat: 1.8, hemiA: '#a090d8', hemiB: '#3a2c50', hemi: 1.7, malam: .95, tebalAwan: .12, kabut: [50, 260], air: { awan: true, dangkal: w, dalam: '#1c1238', y: -26 }, butir: { n: 120, w: [w, '#ffffff'], gerak: [.1, .5, .1], uk: .06, pijar: true } }, tempat: { gerbang: { x: 0, z: 34, r: 8, h: 0 }, arena: { x: 0, z: 0, r: 21, h: 0 }, desa: { x: 0, z: 0 } }, jalan: [['gerbang', 'arena']], bentuk: (x, z) => Math.hypot(x, z) < 26 || Math.hypot(x, z - 34) < 11 ? 0 : -42, pohon: { kristal: ['kristal', { daun: [w, '#ffffff'], pijar: 1 }] }, tanam: (x, z, y, a) => y > -2 && a > .55 ? ['kristal', .8] : null, rumput: { kosong: true }, bangun(B) { B.di(0, 0).arena(20, '#3c3454', '#584c7c', w); B.di(0, 38).gerbangRuang(w); for (let i = 0; i < 22; i++) { const a = i * 2.4, r = 34 + i % 5 * 9; B.di(Math.sin(a) * r, Math.cos(a) * r, a, -6 + (i * 7 % 11) * 2).kotak(0, 0, 0, 2 + i % 3 * 2, 1 + i % 4 * 2, 3, '#3a3054', { pola: 'batu', miring: .6 }).kotak(0, 1 + i % 4 * 2, 0, .5, .5, .5, w, { pola: 'nyala' }); } } }; JAGAT.ruang = D; return D;
}
