// main.js - memuat dunia, layar judul, dan putaran utama
import { THREE, campur, h, jepit, redam, ss } from './alat.js';
import { G, VERSI, dataBaru, kabar, pada } from './inti.js';
import { Medan } from './medan.js';
import { Langit } from './langit.js';
import { buatRumput } from './rumput.js';
import { Tumbuhan } from './tumbuhan.js';
import { BERINGIN, bangunJawa, tanamJawa } from './wilayah/jawa_dunia.js';
import { Aktor, siapkanGerak } from './tokoh.js';
import { Efek } from './efek.js';
import { Pemain } from './pemain.js';
import { Kolam } from './serangan.js';
import { PasukanMusuh } from './musuh.js';
import { Dunia } from './dunia.js';
import { Misi } from './misi.js';
import { Dialog } from './dialog.js';
import { Adegan } from './adegan.js';
import { Teka } from './teka.js';
import { UI } from './ui.js';
import { muatPeta } from './peta.js';
import { Suara } from './suara.js';
import { I, ambil, bersihkan, pasangMasukan } from './masukan.js';
import { dataTerbaik, hapusLokal, hapusTamu, lokal, muatSet, pasangSimpan, tamu } from './simpan.js';
import { AWAN } from './pengaturan.js';
G.uji = location.hash.includes('uji'); muatSet();
const hp = matchMedia('(pointer: coarse)').matches, MUTU = { ringan: { bayangan: 0, rumput: 2600, jarakRumput: 36, pohonDekat: 34, pohonJauh: 120, pr: 1, garis: false, jauh: 420 }, sedang: { bayangan: 1024, rumput: 7000, jarakRumput: 48, pohonDekat: 50, pohonJauh: 170, pr: 1.25, garis: true, jauh: 560 }, tinggi: { tinggi: true, bayangan: 2048, rumput: 16000, jarakRumput: 64, pohonDekat: 74, pohonJauh: 230, pr: 1.75, garis: true, jauh: 700 } };
const pilihMutu = () => G.set.mutu !== 'otomatis' ? G.set.mutu : hp ? ((navigator.deviceMemory || 4) >= 6 ? 'sedang' : 'ringan') : (navigator.hardwareConcurrency || 4) >= 8 ? 'tinggi' : 'sedang';
const lapis = document.getElementById('lapis'), judul = document.getElementById('judul'), batang = document.getElementById('batang'), pesan = document.getElementById('pesan'); let maju = 0; const lapor = (n, t) => { maju = Math.max(maju, n); batang.style.width = maju + '%'; if (t) pesan.textContent = t; };
const ambilB = async (u) => { const r = await fetch(u); if (!r.ok) throw new Error('Berkas ' + u + ' tidak ditemukan'); return r.arrayBuffer(); };
async function siapkan() {
  const mutu = G.mutu = MUTU[pilihMutu()]; Aktor.garis = mutu.garis; let r; try { r = new THREE.WebGLRenderer({ antialias: !hp || !!mutu.tinggi, powerPreference: 'high-performance' }); } catch { throw new Error('Perangkat ini tidak mendukung gambar 3D (WebGL 2). Coba perbarui perambanmu.'); }
  G.r = r; r.setPixelRatio(Math.min(devicePixelRatio || 1, mutu.pr)); r.setSize(innerWidth, innerHeight); r.shadowMap.enabled = mutu.bayangan > 0; r.shadowMap.type = THREE.PCFShadowMap; r.domElement.id = 'kanvas'; document.body.prepend(r.domElement); const s = G.scene = new THREE.Scene(), k = G.kamera = new THREE.PerspectiveCamera(hp ? 56 : 52, innerWidth / innerHeight, .12, 1500);
  lapor(6, 'Menggambar pantai dan gunung…'); const [info, H, J, W] = await Promise.all([ambilB('data/jawa_medan.json').then((b) => JSON.parse(new TextDecoder().decode(b))), ambilB('data/jawa_tinggi.bin'), ambilB('data/jawa_lahan.bin'), ambilB('data/jawa_warna.jpg').then((b) => createImageBitmap(new Blob([b], { type: 'image/jpeg' }), { colorSpaceConversion: 'none' }))]); lapor(26);
  G.T = info.tempat; const M = G.medan = new Medan(info, new Uint16Array(H), new Uint8Array(J), W); s.add(M.grup); G.langit = new Langit(s, M, mutu); G.rumput = buatRumput(M, mutu); if (G.rumput) s.add(G.rumput); await jeda1(); lapor(38, 'Membangun candi dan kampung…'); const D = bangunJawa(M, G.T); G.bangunan = D.jaring; for (const m of D.jaring) { m.updateMatrixWorld(true); s.add(m); } await jeda1(); lapor(52, 'Menanam jati, bambu, dan kelapa…'); G.tumbuhan = new Tumbuhan(M, mutu, tanamJawa(G.T), BERINGIN(G.T)); s.add(G.tumbuhan.grup); await jeda1(); lapor(62, 'Memanggil para tokoh…');
  G.efek = new Efek(s, k, lapis); G.kolam = new Kolam(); G.suara = new Suara(); await Promise.all([siapkanGerak(), muatPeta(W), document.fonts?.load('700 20px Almendra')]); lapor(80); G.titik = D.titik; G.api = D.api; pasangMasukan(r.domElement, lapis); addEventListener('resize', ukur); ukur(); G.beku = 0; r.setAnimationLoop(putar); lapor(100, 'Siap');
}
const jeda1 = () => new Promise((r) => setTimeout(r, 0));
function ukur() { const w = innerWidth, hh = innerHeight; G.r.setSize(w, hh); G.kamera.aspect = w / hh; G.kamera.fov = w < hh ? 68 : hp ? 56 : 52; G.kamera.updateProjectionMatrix(); }
async function mulai(data) {
  G.data = data; judul.classList.add('muat'); lapor(0, 'Membuka dunia…'); maju = 0; G.langit.jam = data.jam; G.ui = new UI(lapis); G.dialog = new Dialog(lapis); G.adegan = new Adegan(lapis); G.teka = new Teka(lapis); G.musuh = new PasukanMusuh(lapis); G.pemain = new Pemain(); lapor(30); await G.pemain.siap(G.scene); lapor(70); G.dunia = new Dunia(G.scene, G.T, G.titik, G.api); await G.dunia.kancil().siap; G.misi = new Misi(G.T); lapor(100);
  G.ui.segarRegu(); G.ui.segarMisi(); pasangSimpan(); G.mode = 'main'; G.mulai = true; kabar('mode'); bersihkan(); judul.classList.add('tutup'); setTimeout(() => judul.remove(), 900); lapis.classList.add('main'); G.misi.lanjutkan(); if (data.main < 5) G.dunia.kc.pos.set(G.pemain.pos.x + 1.4, G.pemain.pos.y, G.pemain.pos.z + 1); G.pemain.a.main('Diam');
  pada('tombol', (n) => { if (n === 'aksi' && G.mode === 'main') sentuh(); }); setTimeout(istirahat, 20 * 60e3);
}
const istirahat = () => { if (G.mode === 'main') G.ui.kabar('Sudah 20 menit bermain. Istirahatkan matamu sebentar, ya.'); setTimeout(istirahat, 20 * 60e3); };
const sentuh = () => { ambil('aksi'); G.dunia.sentuh?.f(); };
// ---- satu langkah permainan (terpisah dari gambar supaya bisa diuji tanpa layar)
export function langkah(dt) {
  if (!G.mulai) return; const m = G.mode; if (m === 'main' || m === 'dialog' || m === 'adegan') { const g = G.beku > 0 ? dt * .06 : dt; G.beku -= dt; if (m === 'main') { G.data.main += dt; if (I.tekan.has('aksi')) sentuh(); } G.langit.tik(m === 'adegan' ? dt * .2 : g, G.pemain.pos); if (m !== 'adegan') G.pemain.tik(g); G.musuh.tik(m === 'main' ? g : 0, G.kamera, innerWidth, innerHeight); G.dunia.tik(m === 'dialog' ? dt : g); G.misi.tik(dt); if (m === 'dialog') G.dialog.tik(dt); if (m === 'adegan') G.adegan.tik(dt); const P = G.pemain.pos, T = G.T.alas_purwo, d = Math.hypot(P.x - T.x, P.z - T.z), sr = Math.max(G.misi.sudah('u8') ? .2 : .85, 0) * ss(170, 60, d); G.langit.suram = campur(G.langit.suram, sr, redam(.8, dt)); lagu(dt); }
  G.efek.tik(m === 'menu' || m === 'teka' ? 0 : dt, innerWidth, innerHeight);
}
let tL = 0; function lagu(dt) { tL -= dt; if (tL > 0) return; tL = .5; const P = G.pemain.pos, k = G.T.majapahit; const tarung = G.musuh.L.some((m) => m.hidup && !['diam', 'pulang', 'roboh'].includes(m.st)); G.suara.aturLagu(G.musuh.bos ? 'bos' : tarung ? 'tarung' : Math.hypot(P.x - k.x, P.z - k.z) < 70 ? 'kota' : G.langit.malam ? 'malam' : 'siang'); if (tarung) tL = 2; }
const timer = new THREE.Timer(); timer.connect?.(document); let tb = 0, nB = 0, jB = 0, pr = 0, tm = 0, bk = 0; const kl = new THREE.Vector3();
function putar(t) {
  timer.update(t); const dt = Math.min(timer.getDelta(), .05); if (G.jeda) return; const k = G.kamera, M = G.medan;
  if (!G.mulai) { tm += dt; const b = G.T.borobudur, a = tm * .045 + 2.5; G.langit.jam = 17.05; kl.set(b.x, b.h, b.z); G.langit.tik(dt * .001, kl); k.position.set(b.x + Math.sin(a) * 50, b.h + 17 + Math.sin(tm * .1) * 2, b.z + Math.cos(a) * 50); k.lookAt(b.x, b.h + 7, b.z); gambar(kl.set(b.x + Math.sin(a) * 25, b.h, b.z + Math.cos(a) * 25)); return; }
  if (G.mode === 'menu' || G.mode === 'teka') { bk = (bk + 1) % 6; if (bk) return; }
  for (let s = dt; s > 0; s -= .034) langkah(Math.min(s, .034)); const q = G.mode === 'dialog' ? G.dialog.kam : G.mode === 'adegan' ? G.adegan.kam : null; if (q) { k.position.copy(q.p); k.lookAt(q.l); } else if (G.mode !== 'adegan') G.pemain.kamera(k, dt); G.ui.tik(dt, k, innerWidth, innerHeight); gambar(q && G.mode === 'adegan' ? q.l : G.pemain.pos);
  // jaga kelancaran: turunkan atau naikkan ketajaman gambar
  tb += dt; nB++; if (tb > 2.5) { const f = nB / tb, mx = Math.min(devicePixelRatio || 1, G.mutu.pr); pr ||= G.r.getPixelRatio(); const b = f < 27 ? Math.max(.55, pr * .82) : f > 54 ? Math.min(mx, pr * 1.1) : pr; if (Math.abs(b - pr) > .03) { pr = b; G.r.setPixelRatio(pr); G.r.setSize(innerWidth, innerHeight); } tb = nB = 0; }
}
export function gambar(p) { const M = G.medan, k = G.kamera; M.perbarui(k.position.x, k.position.z, G.mutu.jauh); G.tumbuhan.perbarui(p.x, p.z); if (G.rumput) { const u = G.rumput.uni; u.uPus.value.set(campur(p.x, k.position.x, .2) + (p.x - k.position.x) * .8, 0, campur(p.z, k.position.z, .2) + (p.z - k.position.z) * .8); if (G.pemain) u.uInjak.value.copy(G.pemain.pos); } for (const b of G.bangunan) { const s = b.geometry.boundingSphere; b.visible = Math.hypot(s.center.x - k.position.x, s.center.z - k.position.z) - s.radius < Math.min(b.jauh, G.mutu.jauh); } G.r.render(G.scene, k); }
// ---- layar judul
async function layarJudul() {
  const T = document.getElementById('pilih'), tb2 = (k, t, f) => h('button', { type: 'button', kelas: k, saatClick: f }, t); const tampil = async () => { const d = await dataTerbaik(), n = G.awan ? G.awan.nama : null; const jalan = (x) => { T.replaceChildren(); mulai(x).catch(galat); }; T.replaceChildren(...[n ? h('p', {}, `Halo, ${n}!`) : null, d && d.main > 5 ? tb2('utama', `Lanjutkan · tingkat ${d.lv}`, () => jalan(d)) : tb2('utama', 'Mulai petualangan', () => jalan(Object.assign(dataBaru(), { nama: n || '' }))), !(d && d.main > 5) && tamu()?.main > 60 ? tb2('', `Bawa petualangan tamu di perangkat ini · tingkat ${tamu().lv}`, () => { const x = tamu(); x.nama = n || ''; hapusTamu(); jalan(x); }) : null, !G.awan && AWAN.url ? tb2('', 'Masuk dengan akun', masukAkun) : null, G.awan && G.awan.S.akun.peran !== 'murid' ? tb2('', 'Halaman guru', () => { location.href = 'guru/'; }) : null, d && d.main > 5 ? tb2('halus', 'Mulai dari awal', (e) => { if (e.target.dataset.y) { hapusLokal(); jalan(Object.assign(dataBaru(), { nama: n || '' })); } else { e.target.dataset.y = 1; e.target.textContent = 'Yakin? Petualangan lama akan hilang. Ketuk lagi.'; } }) : null].filter(Boolean)); };
  async function masukAkun() { try { const { masuk } = await import('./masuk.js'); const S = await masuk({ url: AWAN.url, kunci: AWAN.kunci, awalan: 'satria_', nama: 'Satria Nusantara', versi: VERSI, warna: '#8c1f28', peran: ['murid', 'guru', 'admin'], batal: tampil, saatKeluar: () => { if (G.mulai) { G.simpan?.(); location.reload(); } G.awan = null; } }); G.awan = { S, user: S.akun.username, nama: S.akun.nama, menu: () => S.menu() }; await tampil(); } catch (e) { pesan.textContent = e.message; } }
  if (AWAN.url && sessionStorage.getItem('thb_satria_')) await masukAkun(); else await tampil(); judul.classList.add('siap'); if (G.uji) window.SN.siap = true;
}
const galat = (e) => { console.error(e); judul.classList.remove('siap'); pesan.textContent = e.message || 'Terjadi kesalahan. Muat ulang halaman ini.'; judul.classList.add('galat'); };
document.getElementById('versi').textContent = 'Versi ' + VERSI; if (G.uji) window.SN = { G, I, langkah, gambar, mulai, dataBaru, THREE };
siapkan().then(layarJudul).catch(galat);
