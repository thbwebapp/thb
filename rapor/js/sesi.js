/* sesi.js: halaman masuk, batas waktu sesi, aturan kata sandi, dan catatan masuk/keluar.
   Fungsi dipakai lewat window.SE. Variabel S, SV, db, T, E, $ berasal dari index.html. */
(function () {
'use strict';
const DIAM = 30 * 60e3, MAKS = 8 * 3600e3, INGAT = 60e3, VERSI = 'v2.0.0';
const baca = k => { try { return localStorage.getItem(k) } catch (e) { return null } };
const tulis = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v) } catch (e) {} };
const sBaca = k => { try { return sessionStorage.getItem(k) } catch (e) { return null } };
const sTulis = (k, v) => { try { v == null ? sessionStorage.removeItem(k) : sessionStorage.setItem(k, v) } catch (e) {} };

/* ---------- aturan kata sandi (akun baru dan ganti sandi) ---------- */
const LEMAH = /(password|passw0rd|kata ?sandi|123456|654321|abcdef|qwerty|asdfgh|11111|00000|tunas ?harum|semarang|rapor ?thb|admin123|guru123)/i;
function cek(p, email) {
  p = String(p || '');
  if (p.length < 15) return 'Kata sandi minimal 15 karakter. Boleh berupa kalimat dengan spasi, mis. empat kata yang mudah Anda ingat.';
  if (p.length > 64) return 'Kata sandi maksimal 64 karakter.';
  const nm = String(email || '').split('@')[0].toLowerCase();
  if ((nm.length > 3 && p.toLowerCase().includes(nm)) || LEMAH.test(p) || new Set(p.toLowerCase()).size < 6) return 'Kata sandi terlalu mudah ditebak. Pakai kata-kata lain.';
  return '';
}
const KATA = ('kuda payung teras lampu sungai roti jendela kertas gunung sepatu pisang meja kereta bulan kelapa pintu bintang jambu perahu kancing sabun melati kompas pagar tikar ember daun lemari ' +
  'garam topi sawah rantang burung kursi layang gelas mangga jarum pasir kebun cangkir sendok bambu selimut tangga nanas celana pensil angsa buku wortel karpet bola senter kunci ransel semangka ' +
  'kolam piring sapu jaket durian taman kipas bantal cermin apel kardus tenda gula katak kapal zebra panci anggur delima rumput kacang lonceng merpati salju pelangi mentega kelinci obor cincin ' +
  'handuk jagung kerang lebah madu nota ombak pohon rusa sirup tahu ubi vas wajan yoyo almari benang cat dadu engsel fajar gitar hujan intan jala kabut lilin mutiara').split(/\s+/);
function buat() {
  const a = new Uint32Array(5); crypto.getRandomValues(a);
  let p; do { crypto.getRandomValues(a); p = [0, 1, 2, 3].map(i => KATA[a[i] % KATA.length]).join('-') + '-' + (10 + a[4] % 90) } while (cek(p));
  return p;
}

/* ---------- batas waktu: 30 menit tanpa aktivitas, paling lama 8 jam ---------- */
let akhir = 0, kunciT = 0;
function sentuh() { const t = Date.now(); if (t - akhir < 10e3) return; akhir = t; tulis('rk_aktif', t); const w = $('#sesiw'); if (w) w.remove() }
['pointerdown', 'keydown', 'touchstart', 'wheel'].forEach(e => addEventListener(e, () => { if (typeof S != 'undefined' && S.u) sentuh() }, { passive: true, capture: true }));
function sisa() {
  const t = Date.now(), a = +baca('rk_aktif') || 0, m = +baca('rk_masuk') || 0;
  if (!a || !m) { if (!a) tulis('rk_aktif', t); if (!m) tulis('rk_masuk', t); return DIAM }
  return Math.min(a + DIAM - t, m + MAKS - t);
}
const habis = () => sisa() <= 0;
function mulai() { const t = Date.now(); akhir = t; tulis('rk_masuk', t); tulis('rk_aktif', t) }
function jaga() {
  if (typeof S == 'undefined' || !S.u || kunciT) return;
  const s = sisa(), w = $('#sesiw');
  if (s > INGAT) { if (w) w.remove(); return }
  if (s > 0) {
    if (!w) {
      const maks = (+baca('rk_masuk') || 0) + MAKS - Date.now() <= INGAT, d = document.createElement('div'); d.id = 'sesiw'; d.className = 'noprint'; d.setAttribute('role', 'alert');
      d.innerHTML = maks ? 'Sesi sudah 8 jam dan akan ditutup dalam 1 menit. Selesaikan isian terakhir, lalu masuk lagi.' : 'Tidak ada aktivitas. Anda akan keluar otomatis dalam 1 menit. <button type="button">Tetap masuk</button>';
      const b = d.querySelector('button'); if (b) b.onclick = () => { akhir = 0; sentuh() };
      document.body.append(d);
    }
    return;
  }
  if (SV.n > 0 || navigator.onLine === false) return; // tunggu sampai semua perubahan terkirim
  tutup('Anda keluar otomatis karena ' + ((+baca('rk_masuk') || 0) + MAKS <= Date.now() ? 'sesi sudah berjalan 8 jam.' : 'tidak ada aktivitas selama 30 menit.') + ' Data yang sudah tersimpan tetap aman.');
}
setInterval(jaga, 15e3);
document.addEventListener('visibilitychange', () => { if (document.visibilityState == 'visible') jaga() });
const tunggu = (p, ms) => Promise.race([Promise.resolve(p).then(() => 1), new Promise(r => setTimeout(() => r(0), ms))]);

/* menutup sesi tanpa membuang perubahan yang belum terkirim */
async function tutup(pesan) {
  if (kunciT) return; kunciT = 1; sTulis('rk_pesan', pesan || null);
  try {
    if (S.me) await tunggu(Promise.all([rwFlush(), catat('Keluar otomatis')]), 2500);
    const bersih = db.waitForPendingWrites ? await tunggu(db.waitForPendingWrites(), 3000) : 0;
    await firebase.auth().signOut();
    if (bersih && S.pers) { await db.terminate(); await db.clearPersistence() }
  } catch (e) {}
  tulis('rk_aktif', null); tulis('rk_masuk', null); location.reload();
}

/* ---------- catatan masuk dan keluar (koleksi riwayat) ---------- */
function catat(ket) {
  if (!S.u || !S.me || !SE.punyaHak(S.me)) return Promise.resolve();
  try {
    return db.collection('riwayat').add({ t: firebase.firestore.FieldValue.serverTimestamp(), u: S.u.uid, n: S.me.nama || S.u.email || '', e: S.u.email || '', j: 'Masuk/Keluar', kl: '', sem: '', ket }).catch(() => {});
  } catch (e) { return Promise.resolve() }
}
const punyaHak = m => !!m && (!!m.admin || !!m.kepsek || !!KRN[m.koor] || (m.wali || []).length > 0 || (m.gm || []).length > 0);

/* ---------- halaman masuk ---------- */
const PESAN = {
  'auth/invalid-email': 'Format email tidak valid.', 'auth/missing-password': 'Isi kata sandi.', 'auth/user-disabled': 'Akun ini dinonaktifkan. Hubungi admin.',
  'auth/too-many-requests': 'Terlalu banyak percobaan salah. Akun dikunci sementara; coba lagi beberapa menit lagi.', 'auth/network-request-failed': 'Tidak ada koneksi internet. Coba lagi saat tersambung.'
};
const salah = e => PESAN[e.code] || (/invalid-credential|wrong-password|user-not-found|invalid-login/i.test(e.code + e.message) ? 'Email atau kata sandi salah.' : /referer|blocked|api-key/i.test(e.message || '') ? 'Alamat situs ini belum diizinkan di Firebase. Hubungi admin. [' + (e.code || '') + ']' : 'Gagal masuk: ' + (e.message || e.code));
function layarMasuk() {
  if (kunciT) { $('main').innerHTML = '<p>Menutup sesi...</p>'; return } // halaman segera dimuat ulang oleh tutup()
  $('header').innerHTML = '<b>Aplikasi Rapor</b><a class="pt" href="../">‹ Portal THB</a>';
  const ps = sBaca('rk_pesan'); sTulis('rk_pesan', null);
  $('main').innerHTML = `<form class="card masuk" id="fm" novalidate><h3>Masuk Aplikasi Rapor</h3>${ps ? `<div class="lkb" role="status">${E(ps)}</div>` : ''}
<p><label for="em">Email</label><input id="em" type="email" autocomplete="username" required></p>
<p><label for="pw">Kata sandi</label><span class="lihat"><input id="pw" type="password" autocomplete="current-password" required><button type="button" id="pwl" aria-pressed="false">Lihat</button></span></p>
<div id="mx" class="mx" role="alert" hidden></div><button class="btn" id="mb">Masuk</button>
<p class="kecil">Nilai, deskripsi, absensi, cetak rapor, leger, sampul, dan identitas siswa. Keluar otomatis setelah 30 menit tanpa aktivitas.<br>Aplikasi Rapor ${VERSI}</p></form>`;
  const f = $('#fm'), x = $('#mx'), b = $('#mb'), pw = $('#pw');
  $('#pwl').onclick = e => { const t = pw.type == 'password'; pw.type = t ? 'text' : 'password'; e.target.textContent = t ? 'Sembunyikan' : 'Lihat'; e.target.setAttribute('aria-pressed', String(t)) };
  f.onsubmit = async e => {
    e.preventDefault(); const em = $('#em').value.trim(), p = pw.value; x.hidden = true;
    if (!em || !p) { x.textContent = 'Isi email dan kata sandi.'; x.hidden = false; return }
    b.disabled = true; b.textContent = 'Memeriksa...'; mulai(); sTulis('rk_baru', '1'); sTulis('rk_lemah', cek(p, em) ? '1' : null);
    try { await firebase.auth().signInWithEmailAndPassword(em, p) }
    catch (er) { sTulis('rk_baru', null); sTulis('rk_lemah', null); x.textContent = salah(er); x.hidden = false; b.disabled = false; b.textContent = 'Masuk'; pw.select() }
  };
}
/* dipanggil sekali setelah hak akses akun terbaca */
function sudahMasuk() { if (sBaca('rk_baru')) { sTulis('rk_baru', null); catat('Masuk') } }

/* ---------- ganti kata sandi sendiri ---------- */
const saran = () => sBaca('rk_lemah') ? `<div class="card ko"><p><b>Kata sandi Anda masih lemah.</b> Data rapor memuat data anak, jadi sebaiknya pakai kata sandi minimal 15 karakter.</p><div class="bar"><button class="btn" onclick="SE.ganti()">Ganti kata sandi</button></div></div>` : '';
function ganti() {
  const o = $('#dlg'); if (o) o.remove(); const d = document.createElement('div'); d.id = 'dlg'; d.className = 'noprint';
  d.innerHTML = `<form class="bx" role="dialog" aria-modal="true" aria-label="Ganti kata sandi"><h3>Ganti kata sandi</h3><div class="dls spf"><label>Kata sandi sekarang<input id="gs0" type="password" autocomplete="current-password"></label><label>Kata sandi baru<input id="gs1" type="password" autocomplete="new-password"></label><label>Ulangi kata sandi baru<input id="gs2" type="password" autocomplete="new-password"></label><label class="cb"><input type="checkbox" id="gsl"> Lihat kata sandi</label><p class="kecil">Minimal 15 karakter, boleh kalimat dengan spasi. Contoh pola: empat kata acak yang mudah Anda bayangkan.</p><div class="mx" id="gsx" role="alert" hidden></div></div><div class="dbt"><button type="button" class="btn ot" id="gsb">Batal</button><button class="btn" id="gso">Simpan kata sandi</button></div></form>`;
  document.body.append(d); const q = i => $('#gs' + i), x = $('#gsx'), tl = m => { x.textContent = m; x.hidden = !m };
  $('#gsl').onchange = e => [0, 1, 2].forEach(i => q(i).type = e.target.checked ? 'text' : 'password');
  $('#gsb').onclick = () => d.remove(); d.onkeydown = e => { if (e.key == 'Escape') d.remove() }; q(0).focus();
  d.querySelector('form').onsubmit = async e => {
    e.preventDefault(); tl(''); const u = firebase.auth().currentUser, a = q(0).value, b = q(1).value;
    if (!a) return tl('Isi kata sandi sekarang.'); const s = cek(b, u.email); if (s) return tl(s); if (b !== q(2).value) return tl('Ulangan kata sandi baru belum sama.'); if (a === b) return tl('Kata sandi baru harus berbeda dari yang sekarang.');
    const k = $('#gso'); k.disabled = true;
    try {
      await u.reauthenticateWithCredential(firebase.auth.EmailAuthProvider.credential(u.email, a)); await u.updatePassword(b);
      sTulis('rk_lemah', null); mulai(); catat('Ganti kata sandi'); d.remove(); T('Kata sandi sudah diganti'); R();
    } catch (er) { k.disabled = false; tl(/invalid-credential|wrong-password/.test(er.code || '') ? 'Kata sandi sekarang salah.' : salah(er)) }
  };
}
window.SE = { VERSI, cek, buat, habis, mulai, tutup, layarMasuk, sudahMasuk, catat, punyaHak, saran, ganti };
})();
