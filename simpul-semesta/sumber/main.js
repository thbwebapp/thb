// main.js - permainan: memuat dunia, menghitung serangan, menjalankan setiap bingkai
import { THREE, C, V3, TAU, G, $, h, jeda, jepit, campur, sudut, arahKe, jarak2, kabar, saat, simpanSetelan, ukurLayar, KASAR } from './alat.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { waktuS } from './bahan.js';
import { Dunia, MUTU, duniaRuang } from './dunia.js';
import { JAGAT, DUNIA } from './jagat.js';
import { TOKOH, SENJATA, UNSUR, kaliUnsur, MUSUH } from './data.js';
import { Efek } from './efek.js';
import { Suara } from './suara.js';
import { I, pasang, bersih } from './masukan.js';
import { Aktor, ambilModel, PENGATURAN } from './model.js';
import { Pemain } from './pemain.js';
import { Musuh } from './musuh.js';
import { Panggung } from './panggung.js';
import { Sinema } from './sinema.js';
import { Misi } from './misi.js';
import { Antarmuka } from './antarmuka.js';
import { E } from './ekonomi.js';
import { versiBaru, pasangVersi } from './gudang.js';
const kanvas = $('#kanvas'), v = new V3();
export const progAwal = (awal) => ({ v: 1, regu: [awal], pasang: {}, dunia: TOKOH[awal].dunia, urut: [TOKOH[awal].dunia, ...DUNIA.filter((d) => d !== TOKOH[awal].dunia)], utama: 0, ut: 0, kisah: {}, aktif: 'utama', kawan: {}, waktu: 0 });
class Permainan {
  constructor() {
    const r = this.r = new THREE.WebGLRenderer({ canvas: kanvas, antialias: true, powerPreference: 'high-performance' }); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.setClearColor('#150f33'); this.lingkungan = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture;
    this.kamera = new THREE.PerspectiveCamera(52, 1, .1, 900); this.scene = new THREE.Scene(); this.lapis = $('#lapis'); this.suara = new Suara(); this.musuh = []; this.T = []; this.B = []; this.goy = 0; this.henti = 0; this.sorotT = 0; this.skala = 1; this.prog = null; this.kotor = false; this.fps = 60;
    this.pemain = new Pemain(this); this.panggung = new Panggung(r, this.lingkungan); this.ui = new Antarmuka(this); this.sinema = new Sinema(this); this.misi = new Misi(this); this.aturMutu(); this.ukuran(); addEventListener('resize', () => this.ukuran()); pasang(kanvas, $('#kendali')); addEventListener('pagehide', () => this.simpan(true)); document.addEventListener('visibilitychange', () => { if (document.hidden) this.simpan(true); else this.cekVersi(); }); setInterval(() => this.cekVersi(), 6e5); setInterval(() => this.simpan(), 25000);
    kanvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); this.ui.putus('Kartu grafis perangkat ini kehabisan memori. Muat ulang halaman, lalu pilih mutu Ringan di Setelan.'); });
  }
  // ---- mutu gambar
  aturMutu() { let m = G.set.mutu; if (m === 'auto') { const hp = KASAR, mem = navigator.deviceMemory || 4, inti = navigator.hardwareConcurrency || 4; m = hp ? (mem >= 6 && inti >= 8 ? 'sedang' : 'rendah') : mem >= 8 && inti >= 8 ? 'tinggi' : 'sedang'; } this.kunciMutu = m; this.mutu = MUTU[m]; PENGATURAN.bayangan = !!this.mutu.bayangan; PENGATURAN.garis = this.mutu.garis; this.r.shadowMap.enabled = true; this.skala = 1; }
  ukuran() { const { w, t } = ukurLayar(); this.w = w; this.t = t; this.r.setPixelRatio(Math.min(devicePixelRatio || 1, this.kunciMutu === 'tinggi' ? 2 : 1.5) * this.mutu.skala * this.skala); this.r.setSize(w, t, false); this.kamera.aspect = w / t; this.kamera.updateProjectionMatrix(); this.panggung.ukuran(w, t); document.body.classList.toggle('tegak', t > w); }
  get level() { return this.ruang ? [3, 8, 14, 21, 28][this.ruang.level - 1] : Math.round(1 + 2 * Math.min(8, this.prog?.utama || 0)); }
  // ---- versi baru keluar saat permainan masih terbuka (aplikasi Android bisa terbuka berhari-hari)
  async cekVersi() { const t = performance.now(); if (document.hidden || !this.prog || t - (this.cekT || 0) < 3e5) return; this.cekT = t; const v = await versiBaru(); if (v && v !== this.vBaru) { this.vBaru = v; this.ui.versi(v, async () => { await this.simpan(true); pasangVersi(v, true); }); } }
  // ---- simpan
  tandai() { this.kotor = true; }
  async simpan(paksa) { if (!this.prog || !E.S.awal || (!this.kotor && !paksa)) return; this.kotor = false; const p = this.pemain; if (this.dunia && !this.ruang && this.dunia.id !== 'simpul') { this.prog.dunia = this.dunia.id; this.prog.pos = [+p.pos.x.toFixed(1), +p.pos.y.toFixed(1), +p.pos.z.toFixed(1)]; } try { await E.panggil('simpan', { prog: this.prog }); } catch { this.kotor = true; } }
  // ---- dunia
  async keDunia(id, o = {}) { if (this.pindah) return; try { await this.#muatDunia(id, o); } catch (e) { console.error(e); this.ui.putus('Dunia ini belum berhasil dimuat. Periksa internet, lalu muat ulang. Kemajuanmu tetap tersimpan.'); } }
  async #muatDunia(id, o) {
    if (this.pindah) return; this.pindah = true; const D = JAGAT[id]; G.mode = 'muat'; this.ui.muat(D.n, D.ket || 'Pecahan dunia di antara retakan.'); await jeda(260); this.misi.lepas(); for (const m of this.musuh) m.buang(); this.musuh = []; this.T = []; this.B = []; this.lapis.replaceChildren(); const lama = this.dunia; this.dunia = null; this.medan = null; if (lama) { for (const k in this.pemain.aktor) this.pemain.aktor[k].grup.removeFromParent(); lama.buang(); }
    const W = new Dunia(id, this.mutu); await W.bangun((n) => this.ui.maju(n * .7)); this.scene = W.scene; W.scene.environment = this.lingkungan; W.scene.environmentIntensity = .35; this.medan = W.medan; this.efek = new Efek(W.scene, this.kamera, this.lapis); this.dunia = W; W.pasangPeti((x) => !!E.S.klaim[x]);
    const P = this.pemain; P.aturRegu(this.prog.regu); const g = W.tempat('gerbang'), d = W.D.tempat[id === 'simpul' || id === 'ruang' ? 'arena' : 'desa']; let p = new V3(g.x + (d.x - g.x) * .06, g.y, g.z + (d.z - g.z) * .06 - 2.5); if (o.pos) p = new V3(...o.pos); p.y = this.medan.lantai(p.x, p.z, p.y + 2, 3); P.letak(p, arahKe(g, d)); P.siapkanLain(); if (!this.ruang) { this.prog.dunia = id === 'simpul' ? this.prog.dunia : id; this.tandai(); }
    await Promise.race([P.a.siap.catch(() => {}), jeda(9000)]); this.ui.maju(.9); await this.misi.pasangDunia(o); P.tik(.016); P.kam.kini = P.kam.jauh; P.kamera(.016); W.tik(.016, P.pos, this.kamera); try { await Promise.race([this.r.compileAsync(W.scene, this.kamera), jeda(6000)]); } catch {} this.ui.maju(1); this.suara.main(this.ruang ? 'tarung' : D.lagu); this.pindah = false; this.kini = performance.now(); G.mode = 'main'; bersih(); this.ui.masukDunia(D); this.misi.mulai();
  }
  async masukRuang(dunia, level) { await E.panggil('ruang', { dunia, level }); this.asal = { dunia: this.dunia.id, pos: this.pemain.pos.toArray() }; duniaRuang(dunia); this.ruang = { dunia, level }; await this.keDunia('ruang'); }
  async keluarRuang() { const a = this.asal || { dunia: this.prog.dunia }; this.ruang = null; await this.keDunia(a.dunia, { pos: a.pos }); }
  // ---- pertarungan
  lantai(x, z, y) { return this.medan.lantai(x, z, y + 1, 1.2); }
  goyang(n) { if (!G.set.tenang) this.goy = Math.max(this.goy, n); }
  tunda(t, f) { this.T.push({ t, f }); }
  tiapBingkai(lama, f) { this.B.push({ t: 0, lama, f }); }
  kena(L, kali, unsur) {
    const P = this.pemain, s = P.stat(); let n = 0; for (const m of L) { if (m.mati) continue; const kr = Math.random() < s.kritis; m.luka(s.atk * kali * kaliUnsur(unsur, m.u) * (kr ? 1.7 : 1) * (P.semangat > 0 ? 1.25 : 1) * (.93 + Math.random() * .14), kr, UNSUR[unsur][1]); n++; }
    if (n) { P.isi[P.id] = Math.min(100, (P.isi[P.id] || 0) + Math.min(9, 2.4 * kali + Math.min(n, 4) * .9)); P.tempur = 6; this.suara.ef_('kena'); this.henti = Math.max(this.henti, kali > 1.6 ? .075 : .04); if (G.set.getar && I.sentuh) navigator.vibrate?.(12); } return n;
  }
  kenaDepan(r, lebar, kali, u) { const p = this.pemain.pos, a = this.pemain.arah; return this.kena(this.musuh.filter((m) => { const d = jarak2(m.pos, p) - m.r; return d < r && Math.abs(m.pos.y - p.y) < 3 && (d < .7 || Math.abs(sudut(arahKe(p, m.pos) - a)) < lebar / 1.6); }), kali, u); }
  kenaDi(q, r, kali, u) { return this.kena(this.musuh.filter((m) => jarak2(m.pos, q) - m.r < r && Math.abs(m.pos.y - (q.y ?? m.pos.y)) < 6), kali, u); }
  kenaGaris(pj, lb, kali, u) { const p = this.pemain.pos, a = this.pemain.arah, s = Math.sin(a), c = Math.cos(a); return this.kena(this.musuh.filter((m) => { const x = m.pos.x - p.x, z = m.pos.z - p.z, l = x * s + z * c; return l > -.5 && l < pj + m.r && Math.abs(x * c - z * s) < lb / 2 + m.r; }), kali, u); }
  tambahMusuh(jenis, pos, level = this.level, o = {}) { if (this.musuh.length > 18) return null; const p = pos.clone(); p.y = this.medan.lantai(p.x, p.z, p.y + 1.5, 2); const m = new Musuh(this, jenis, p, level, o), i = Math.min(8, this.iba || 0); m.atk *= .8 ** i; m.maks = m.hp = Math.round(m.hp * .9 ** i); this.musuh.push(m); return m; }
  musuhGugur(m) { if (!m.bantuan) E.kalah(m.bos ? 5 : 1); const P = this.pemain; P.isi[P.id] = Math.min(100, (P.isi[P.id] || 0) + (m.bos ? 0 : 5)); if (m.bos) { this.henti = .3; for (const q of this.musuh) if (!q.mati && q !== m) q.gugur(); } this.misi.gugur(m); }
  sorot(D) { this.ui.jurus(D); if (!G.set.tenang) { this.sorotT = .85; this.sorotA = Math.random() < .5 ? .55 : -.55; } }
  kalah() { if (this.jatuh) return; this.jatuh = true; G.mode = 'jatuh'; this.suara.ef_('luka'); this.pemain.a.main('Diam'); this.ui.kalah(); }
  async bangkit() { const P = this.pemain; this.iba = (this.iba || 0) + 1; for (const k of P.regu) P.hp[k] = P.stat(k).hp * .7; this.jatuh = false; for (const m of this.musuh) m.buang(); this.musuh = []; G.mode = 'main'; this.misi.ulangi(); kabar('regu'); }
  gantiMutu(m) { G.set.mutu = m; simpanSetelan(); this.aturMutu(); this.ukuran(); if (this.dunia && !this.pindah) return this.keDunia(this.dunia.id, { pos: this.pemain.pos.toArray() }); }
  // ---- setiap bingkai
  jalan(t) {
    requestAnimationFrame((x) => this.jalan(x)); const nyata = Math.min(.1, (t - (this.kini || t)) / 1000); this.kini = t; let dt = Math.min(.05, nyata); if (document.hidden) return; this.#ritme(nyata); G.waktu += dt;
    if (G.mode === 'panel' && this.panggungAda) { this.panggung.tik(dt); this.ui.tik(dt); bersih(); return; } if (!this.dunia || G.mode === 'muat') { if (this.panggungAda) this.panggung.tik(dt); this.ui.tik(dt); bersih(); return; } if (G.mode === 'panel') { this.ui.tik(dt); bersih(); return; }
    const P = this.pemain; if (this.henti > 0) { this.henti -= dt; dt *= .08; } if (this.lambat) dt *= this.lambat; const beku = this.sorotT > 0; P.tik(dt); if (!beku) { for (const m of [...this.musuh]) if (!m.tik(dt)) this.musuh.splice(this.musuh.indexOf(m), 1); for (const q of [...this.T]) if ((q.t -= dt) <= 0) { this.T.splice(this.T.indexOf(q), 1); q.f(); } for (const q of [...this.B]) { q.t += dt; q.f(jepit(q.t / q.lama)); if (q.t >= q.lama) this.B.splice(this.B.indexOf(q), 1); } }
    this.misi.tik(dt); this.sinema.tik(dt); const c = this.kamera;
    if (beku && G.mode === 'main') { this.sorotT -= nyata; const u = 1 - jepit(this.sorotT / .85), a = P.arah + this.sorotA * (1 + u * .5), tg = (P.a?.tinggi || 1.6), j = campur(2.3, 3.1, u), kp = P.a?.tulang?.kepala, nk = kp ? Math.max(0, kp.matrixWorld.elements[13] - P.pos.y - tg + .24) : 0; c.position.set(P.pos.x + Math.sin(a) * j, P.pos.y + tg * .62 + nk * .8, P.pos.z + Math.cos(a) * j); c.fov = 42; c.updateProjectionMatrix(); c.lookAt(P.pos.x, P.pos.y + tg * .62 + nk, P.pos.z); if (P.a?.model) P.a.model.visible = true; if (this.sorotT <= 0) P.kam.kini = 1.6; }
    this.dunia.tik(dt, G.mode === 'sinema' ? v.copy(c.position).setY(P.pos.y) : P.pos, c); this.efek.tik(dt, this.w, this.t); if (this.goy > 0) { const g = this.goy * .16; v.set((Math.random() - .5) * g, (Math.random() - .5) * g, (Math.random() - .5) * g); c.position.add(v); this.goy = Math.max(0, this.goy - nyata * 1.6); this.r.render(this.scene, c); c.position.sub(v); } else this.r.render(this.scene, c); this.ui.tik(nyata); bersih(); this.prog.waktu += nyata;
  }
  #ritme(dt) { if (!dt || G.mode !== 'main') return; this.fps = campur(this.fps, 1 / dt, .04); this.rt = (this.rt || 0) + dt; if (this.rt < 3) return; this.rt = 0; const s = this.skala; if (this.fps < 27 && s > .55) this.skala = Math.max(.55, s - .12); else if (this.fps > 56 && s < 1 && !this.turun) this.skala = Math.min(1, s + .08); if (s !== this.skala) { if (this.skala < s) this.turun = (this.turun || 0) + 1; this.ukuran(); } }
  async mulaiMain() { const S = E.S; if (S.prog?.v) this.prog = { ...progAwal(S.awal), ...S.prog }; else this.prog = progAwal(S.awal); if (!S.prog?.v) { const s = Object.keys(S.senjata)[0]; if (s) this.prog.pasang[S.awal] = s; } this.panggung.kosong(); this.panggungAda = false; const p = this.prog.pos, baru = !S.prog?.v; await this.keDunia(baru ? this.prog.urut[0] : this.prog.dunia, baru ? {} : { pos: p }); if (baru) { const s = I.sentuh; this.ui.kata(s ? 'Geser sisi kiri layar untuk berjalan.' : 'Tekan W A S D untuk berjalan, gerakkan tetikus untuk melihat.'); setTimeout(() => this.ui.kata(s ? 'Geser sisi kanan layar untuk melihat sekeliling.' : 'Ikuti tanda kuning menuju desa.'), 4300); } if (baru && S.tiket) setTimeout(() => this.ui.hadiah(`Hadiah pemain baru: ${S.tiket} tarikan gratis di Tenun`, {}), 9500); }
}
try { const M = new Permainan(); if (location.hash === '#uji') window.M = Object.assign(M, { E, I, G }); requestAnimationFrame((t) => M.jalan(t)); M.ui.judul(); } catch (e) { console.error(e); const gl = /webgl|context/i.test(e.message); $('#antarmuka').replaceChildren(h('div', { kelas: 'penutup ada' }, h('div', { kelas: 'muat-isi' }, h('div', { kelas: 'utas' }), h('h2', {}, gl ? 'Perangkat ini belum bisa menampilkan 3D' : 'Game belum bisa dibuka'), h('p', {}, gl ? 'Nyalakan akselerasi perangkat keras (hardware acceleration) di setelan peramban, perbarui Chrome atau Edge, atau buka game ini di perangkat lain.' : 'Muat ulang halaman ini. Bila tetap gagal, buka dengan Chrome atau Edge versi terbaru.'), h('button', { type: 'button', kelas: 'utama', saatclick: () => location.reload() }, 'Coba lagi')))); }
