// tokoh.js - memuat model bertulang, klip bersama, wajah hidup, garis tepi
import { THREE, campur, redam } from './alat.js';
import { bahanGaris, bahanTokoh } from './bahan.js';
import { GLTFLoader } from '../lib/GLTFLoader.js';
import * as SU from '../lib/SkeletonUtils.js';
const muat = new GLTFLoader(), simpan = new Map(), L_ACU = .9224;             // tinggi pinggul kerangka acuan (gerak.glb)
let klipBersama = null; export const LAJU = { Melangkah: 1.26, Berlari: 5.26, Melesat: 9.09 };
export async function siapkanGerak(url = 'model/gerak.glb') { const g = await muat.loadAsync(url); klipBersama = g.animations; let y = L_ACU; g.scene.traverse((o) => { if (o.name === 'pinggul') y = o.position.y; }); klipBersama.acuan = y; }
export function ambilModel(jalur) {                                             // sekali per berkas
  if (!simpan.has(jalur)) simpan.set(jalur, muat.loadAsync(`model/${jalur}.glb`).then((g) => {
    const nama = new Set(), M = { scene: g.scene, klip: {} }; let pg = null, tinggi = 0; g.scene.traverse((o) => { nama.add(o.name); if (o.name === 'pinggul') pg = o; if (o.isSkinnedMesh) { const e = o.skeleton.boneInverses[0].elements; o.userData.S = Math.hypot(e[0], e[1], e[2]); o.userData.C = [e[12], e[13], e[14]]; } });
    if (klipBersama && pg && nama.has('lengan_bawah_kiri')) { const k = pg.position.y / klipBersama.acuan; for (const a of klipBersama) { const T = []; for (const t of a.tracks) { const [n, s] = t.name.split('.'); if (!nama.has(n)) continue; if (s === 'position') { if (n !== 'pinggul') continue; const v = Float32Array.from(t.values, (x, i) => i % 3 === 1 ? pg.position.y + (x - klipBersama.acuan) * k : x * k); T.push(new THREE.VectorKeyframeTrack(t.name, t.times, v)); } else T.push(t); } M.klip[a.name] = new THREE.AnimationClip(a.name, a.duration, T); } }
    for (const a of g.animations) M.klip[a.name] ||= a; return M;
  })); return simpan.get(jalur);
}
const EKSPRESI = { biasa: {}, senang: { senyum: .85, alis_naik: .25 }, tawa: { tawa: .9, alis_naik: .4 }, sedih: { cemberut: .9, alis_sedih: 1 }, marah: { cemberut: .55, alis_marah: 1 }, kaget: { alis_naik: 1, mulut_E: .7 }, ragu: { alis_sedih: .35, alis_naik: .3, cemberut: .25 }, sakit: { cemberut: .8, alis_marah: .6, kedip_kanan: .8, kedip_kiri: .8 } };
const HURUF = { a: 'mulut_D', i: 'mulut_C', e: 'mulut_C', o: 'mulut_E', u: 'mulut_F', m: 'mulut_A', b: 'mulut_A', p: 'mulut_A' };
export class Aktor {
  constructor(jalur, o = {}) { this.jalur = jalur; this.grup = new THREE.Group(); this.pos = this.grup.position; this.arah = 0; this.skala = o.skala || 1; this.laju = 1; this.kini = null; this.aksi = {}; this.muka = 'biasa'; this.mimik = {}; this.kedip = 1 + Math.random() * 3; this.kilatT = 0; this.larut = 0; this.mulut = null; this.o = o; this.siap = ambilModel(jalur).then((M) => this.#pasang(M)); }
  #pasang(M) {
    const m = this.model = SU.clone(M.scene); this.M = M; m.scale.setScalar(this.skala); this.bahan = bahanTokoh(); this.garis = null; this.wajah = [];
    const tambah = []; m.traverse((o) => { if (!o.isMesh) return; o.frustumCulled = false; o.material = this.bahan; this.bahan.dudukS.value = o.userData.S || 1; if (o.userData.C) this.bahan.pusatS.value.fromArray(o.userData.C); if (o.morphTargetDictionary) { this.wajah.push(o); o.castShadow = false; } else { o.castShadow = this.o.bayangan !== false; o.receiveShadow = true; if (this.o.garis !== false && o.isSkinnedMesh && Aktor.garis) tambah.push(o); } });
    for (const o of tambah) { const g = new THREE.SkinnedMesh(o.geometry, this.garis = bahanGaris(this.o.tebal || .0026)); g.bind(o.skeleton, o.bindMatrix); g.frustumCulled = false; g.renderOrder = -1; o.parent.add(g); }
    this.mixer = new THREE.AnimationMixer(m); this.grup.add(m); this.tulang = {}; m.traverse((o) => { if (o.isBone) this.tulang[o.name] = o; }); if (this.o.warna) this.o.warna(this); const k = this.antre || ['Diam', {}]; this.antre = null; this.main(k[0], k[1]); this.mixer.update(Math.random() * 2); return this;
  }
  punya(n) { return !!this.M?.klip[n]; }
  main(n, o = {}) {                                                             // {sekali, laju, silang, ulang(paksa dari awal), selesai}
    if (!this.mixer) { this.antre = [n, o]; return null; } if (!this.M.klip[n]) { if (n !== 'Diam' && this.M.klip.Diam) return this.main('Diam', o); return null; } if (this.kini === n && !o.ulang) { this.aksi[n].timeScale = o.laju || 1; return this.aksi[n]; }
    const a = this.aksi[n] ||= this.mixer.clipAction(this.M.klip[n]), b = this.kini && this.kini !== n ? this.aksi[this.kini] : null; a.reset(); a.enabled = true; a.setEffectiveWeight(1); a.setEffectiveTimeScale(o.laju || 1); a.setLoop(o.sekali ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); a.clampWhenFinished = !!o.sekali; a.play(); if (b) { const s = o.silang ?? .16; a.crossFadeFrom(b, s, false); } this.kini = n; return a;
  }
  lama(n) { return this.M?.klip[n]?.duration || .5; }
  bicara(teks) { this.mulut = teks ? { t: teks.toLowerCase().replace(/[^a-z]/g, ''), w: 0 } : null; }
  kilat(warna = '#ffffff', t = .12) { this.kilatT = t; this.kilatL = t; this.bahan?.warnaKilat.value.set(warna); }
  tik(dt, ringan = false) {
    if (!this.mixer) return; this.model.rotation.y = 0; this.grup.rotation.y = this.arah; this.mixer.update(dt * this.laju); if (this.kilatT > 0) { this.kilatT -= dt; this.bahan.kilat.value = Math.max(0, this.kilatT / this.kilatL) * .5; } this.bahan.larut.value = this.larut; if (this.garis) this.garis.larut.value = this.larut;
    if (ringan || !this.wajah.length) return; const E = { ...EKSPRESI[this.muka] }; this.kedip -= dt; if (this.kedip < 0) { const k = Math.sin(Math.min(1, -this.kedip / .16) * Math.PI); E.kedip_kanan = E.kedip_kiri = k; if (this.kedip < -.16) this.kedip = 1.6 + Math.random() * 3.4; }
    if (this.mulut) { this.mulut.w += dt * 13; const h = this.mulut.t[Math.floor(this.mulut.w) % Math.max(1, this.mulut.t.length)]; const b = HURUF[h] || (this.mulut.w % 2 < 1 ? 'mulut_C' : 'mulut_A'); E[b] = Math.max(E[b] || 0, .9); }
    const q = redam(22, dt); for (const w of this.wajah) for (const n in w.morphTargetDictionary) { const i = w.morphTargetDictionary[n]; w.morphTargetInfluences[i] = campur(w.morphTargetInfluences[i], E[n] || 0, q); }
  }
  buang() { this.grup.removeFromParent(); this.mixer?.stopAllAction(); this.bahan?.dispose(); this.garis?.dispose(); }
}
Aktor.garis = true;
