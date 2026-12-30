/* hadir.js: absensi Rapor terisi otomatis dari aplikasi Presensi dan Jurnal.
   Admin menyalakannya sekali di Kelas & Siswa > Data Sekolah. Kunci baca-saja disimpan di pengaturan/presensi (Firestore),
   yang hanya bisa dibaca staf terdaftar. Saat wali kelas membuka Absensi atau Cetak, angkanya disamakan dengan Presensi.
   Angka otomatis terakhir dicatat di kolom p pada dokumen absen. Bila angka rapor berbeda dari catatan itu, berarti diubah manual, dan tidak ditimpa.
   Variabel S, C, BT, W, T, E, $, R, adm, wl, ro, sis, aApply, rwPut, dll. berasal dari index.html. */
(function () {
'use strict';
const K = ['s', 'i', 'a'], NAMA = { s: 'Sakit', i: 'Ijin', a: 'Alpa' }, JEDA = 3 * 60e3;
const st = { k: undefined, info: {}, lama: {}, jalan: '' };   // k: undefined = belum dibaca, null = tidak menyala
const idk = () => S.k + '|' + S.sem, nm = x => String(x || '').toLowerCase().replace(/\s+/g, ' ').trim(), an = x => String(x == null ? '' : x).replace(/\s/g, '');

/* semester 1 = Juli sampai Desember tahun pertama, semester 2 = Januari sampai Juni tahun kedua */
function rentang(tahun, sem) { const m = String(tahun || '').match(/(20\d\d)\D+(20\d\d)/); return m ? sem == '2' ? [m[2] + '-01-01', m[2] + '-06-30'] : [m[1] + '-07-01', m[1] + '-12-31'] : null }

/* membandingkan rekap Presensi dengan absensi rapor. Tidak menyentuh database, supaya mudah diuji */
function banding(D, siswa, absen, sem) {
  const H = { ubah: [], beda: [], tanpa: [] }, isi = s => absen[s.id + '_' + sem] || {}, L = [...D.baris];
  if (!D.hari && !siswa.some(s => isi(s).p)) return H;   // belum ada presensi: isian manual dibiarkan
  const ambil = f => { const c = L.filter(f); if (c.length != 1) return null; L.splice(L.indexOf(c[0]), 1); return c[0] }, pas = new Map();
  siswa.forEach(s => { const b = an(s.nis) && ambil(b => an(b.nis) == an(s.nis)); if (b) pas.set(s, b) });
  siswa.forEach(s => { if (pas.has(s) || siswa.filter(q => nm(q.nama) == nm(s.nama)).length != 1) return; const b = ambil(b => nm(b.nama) == nm(s.nama) && !(an(b.nis) && an(s.nis))); if (b) pas.set(s, b) });
  siswa.forEach(s => {
    const b = pas.get(s), x = isi(s), p = x.p || {}, v = {}, q = {}; if (!b) return H.tanpa.push(s.nama);
    K.forEach(k => { const n = b[k], kini = x[k] == null ? null : x[k], auto = p[k] == null ? null : p[k];
      if (kini === null || kini === auto || kini === n) { if (kini !== n) v[k] = n; if (auto !== n) q[k] = n } else H.beda.push({ sid: s.id, nama: s.nama, k, kini, n }) });
    if (Object.keys(v).length || Object.keys(q).length) H.ubah.push({ sid: s.id, nama: s.nama, v, q, dari: x });
  });
  return H;
}

async function ambil(kelas, r) {
  let x, d; try { x = await fetch(PS.db.url + '/rest/v1/rpc/pj_rapor_absensi', { method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', headers: { apikey: PS.db.kunci, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_kunci: st.k, p_isi: { kelas, dari: r[0], sampai: r[1] } }) }); d = await x.json() } catch (e) { throw new Error('Presensi dan Jurnal tidak bisa dihubungi. Angka terakhir tetap dipakai.') }
  if (!x.ok || !d || !d.ok) throw new Error((d && d.pesan) || 'Presensi dan Jurnal tidak bisa dihubungi (kode ' + x.status + '). Angka terakhir tetap dipakai.');
  return d;
}

/* tampilan disegarkan, kecuali pengguna sedang mengetik: tunggu sampai kotaknya ditinggalkan */
function segar() { const a = document.activeElement; if (a && a.closest('main') && /INPUT|SELECT/.test(a.tagName)) return a.addEventListener('blur', () => setTimeout(R, 60), { once: true }); R() }
const boleh = () => ['absen', 'cetak'].includes(S.v) && !!S.k && !!st.k && !!S.sl && !!(S.ld || {}).a && !ro() && wl(S.k) && !S.set['kunci' + S.sem];

async function isi(paksa) {
  if (!boleh()) return; const id = idk(), sem = S.sem, kl = S.k; if (st.jalan == id || (!paksa && Date.now() - (st.lama[id] || 0) < JEDA)) return;
  st.jalan = id; st.lama[id] = Date.now(); let ganti = 0;
  try {
    const r = rentang(S.set.tahun, sem); if (!r) throw new Error('Tahun ajaran di menu Pengaturan belum diisi, misalnya 2026/2027.');
    const D = await ambil(((S.kelas.find(k => k.id == kl) || {}).nama || ''), r); if (idk() != id || !boleh()) return void (st.lama[id] = 0);
    let H = banding(D, sis(), S.absen, sem);
    if (H.ubah.length) {
      // baca ulang dari server, supaya angka yang baru diubah di perangkat lain tidak tertimpa
      const q = await C('absen').where('kelas', '==', kl).where('sem', '==', sem).get({ source: 'server' }); if (idk() != id || !boleh()) return void (st.lama[id] = 0);
      q.docs.forEach(d => { S.absen[d.id] = d.data() }); H = banding(D, sis(), S.absen, sem);
    }
    if (H.ubah.length) {
      const bt = BT(), ket = [];
      H.ubah.forEach(u => {
        const did = u.sid + '_' + sem, d = { kelas: kl, sem, siswa: u.sid, ...u.v, ...(Object.keys(u.q).length ? { p: u.q } : {}) };
        bt.set(C('absen').doc(did), d, { merge: true }); S.absen[did] = { ...S.absen[did], ...d, p: { ...(u.dari.p || {}), ...u.q } };
        const c = Object.keys(u.v).filter(k => u.v[k] || u.dari[k]).map(k => NAMA[k] + ' ' + (u.dari[k] == null ? '–' : u.dari[k]) + ' → ' + u.v[k]); if (c.length) ket.push(u.nama + ': ' + c.join(', ')); if (Object.keys(u.v).length) ganti++;
      });
      W(bt.commit()); if (ganti) rwPut({ j: 'Absensi', kl, sem, ket: 'Otomatis dari Presensi dan Jurnal, ' + ganti + ' siswa' + (ket.length ? '. ' + ket.join('; ') : ' (semua 0)') });
    }
    st.info[id] = { hari: D.hari, terakhir: D.terakhir, beda: H.beda, tanpa: D.hari ? H.tanpa : [] };
  } catch (e) { st.info[id] = { ...(st.info[id] || {}), salah: e.code ? em(e) : e.message } } finally { st.jalan = '' }
  if (idk() == id && ['absen', 'cetak'].includes(S.v)) { if (ganti) T('Absensi ' + ganti + ' siswa disamakan dengan Presensi'); if (ganti || S.v == 'absen') segar() }
}

/* ---------- tampilan di menu Absensi ---------- */
const tglT = t => { const m = /^(\d{4})-(\d\d)-(\d\d)/.exec(t || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]).toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric' }) : '' };
function bilah() {
  if (st.k === undefined || ro() || !wl(S.k) || S.set['kunci' + S.sem]) return '';
  if (!st.k) return adm() ? `<p class=noprint>Absensi bisa terisi otomatis dari aplikasi Presensi dan Jurnal. <button class="btn s" onclick="PS.buka(true);nav('kelas')">Nyalakan</button></p>` : '';
  const I = st.info[idk()], ulang = `<button class="btn s" onclick="AO.isi(1)">Perbarui</button>`;
  if (!I) return `<div class="lkb hijau noprint">Mengambil kehadiran dari Presensi dan Jurnal...</div>`;
  if (I.salah) return `<div class="lkb noprint">${E(I.salah)} <button class="btn s" onclick="AO.isi(1)">Coba lagi</button></div>`;
  if (!I.hari) return `<div class="lkb noprint">Belum ada presensi kelas ini di semester ${S.sem}. Kotak di bawah terisi sendiri setelah guru mengisi Presensi dan Jurnal. ${ulang}</div>`;
  return `<div class="lkb hijau noprint"><b>Terisi otomatis dari Presensi dan Jurnal.</b> ${I.hari} hari tercatat, terakhir ${tglT(I.terakhir)}. Angka yang Anda ubah sendiri tidak ditimpa; kosongkan kotaknya untuk kembali ke angka otomatis. ${ulang}</div>`
    + (I.beda.length ? `<div class="lkb noprint">${I.beda.length} angka berbeda dari Presensi karena diisi manual. Angka Presensi tertulis di bawah kotaknya. <button class="btn s" onclick="AO.pakai()">Pakai semua angka Presensi</button></div>` : '')
    + (I.tanpa.length ? `<div class="lkb noprint">Tidak ditemukan di Presensi, jadi diisi manual: ${E(I.tanpa.join(', '))}. Periksa NIS dan kelasnya di Data Sekolah.</div>` : '');
}
function tanda(sid, k) { if (!st.k || S.set['kunci' + S.sem]) return ''; const b = ((st.info[idk()] || {}).beda || []).find(x => x.sid == sid && x.k == k), x = S.absen[sid + '_' + S.sem] || {}; return b && x[k] === b.kini ? `<small class="pgs noprint">Presensi: ${b.n}</small>` : '' }
/* setelah satu kotak diubah: dikosongkan = kembali ke angka otomatis; diisi angka lain = ditandai manual */
function setelah(sid, k, v) {
  const I = st.info[idk()]; if (!boleh() || !I || !I.hari) return; if (v === null) return void isi(1);
  const a = ((S.absen[sid + '_' + S.sem] || {}).p || {})[k]; I.beda = I.beda.filter(b => !(b.sid == sid && b.k == k)); if (a != null && a !== v) I.beda.push({ sid, nama: '', k, kini: v, n: a }); segar();
}
function pakai() { const I = st.info[idk()]; if (!I || !I.beda.length || lkw()) return; aApply(I.beda.map(b => ({ sid: b.sid, k: b.k, v: b.n })), 'Pakai angka Presensi'); isi(1) }

/* ---------- menyalakan dan mematikan (admin, di kartu Data Sekolah) ---------- */
const nyala = () => PS.kerja('Menyalakan...', async () => {
  const r = await PS.panggil('rapor_sambung', { p_token: PS.token() });
  await C('pengaturan').doc('presensi').set({ k: r.kunci, oleh: (S.me || {}).nama || (S.u || {}).email || '', wkt: new Date().toISOString() });
  rwPut({ j: 'Pengaturan', ket: 'Absensi otomatis dari Presensi dan Jurnal dinyalakan' }); st.info = {}; st.lama = {}; T('Absensi otomatis menyala') });
const mati = () => confirm('Matikan absensi otomatis? Angka yang sudah terisi tetap ada.') && PS.kerja('Mematikan...', async () => {
  await PS.panggil('rapor_putus', { p_token: PS.token() }); await C('pengaturan').doc('presensi').delete();
  rwPut({ j: 'Pengaturan', ket: 'Absensi otomatis dari Presensi dan Jurnal dimatikan' }); T('Absensi otomatis dimatikan') });
const kartu = m => st.k === undefined ? '' : `<p><b>Absensi otomatis:</b> ${st.k ? 'menyala' + (st.oleh ? ', dinyalakan ' + E(st.oleh) : '') + '. Sakit, ijin, dan alpa terisi dari Presensi dan Jurnal saat wali kelas membuka Absensi atau Cetak.' : 'belum menyala.'}${PS.token() ? st.k ? ` <button class="btn s" onclick="AO.mati()"${m}>Matikan</button>` : ` <button class="btn s" onclick="AO.nyala()"${m}>Nyalakan</button>` : st.k ? '' : ' Hubungkan dulu, lalu tekan Nyalakan.'}</p>`;
function mulai() { C('pengaturan').doc('presensi').onSnapshot(d => { const x = d.exists ? d.data() : null, k = (x && x.k) || null; if (k !== st.k) { st.info = {}; st.lama = {} } st.k = k; st.oleh = (x && x.oleh) || ''; rf() }, () => { st.k = null }) }
window.AO = { mulai, isi, bilah, tanda, setelah, pakai, kartu, nyala, mati, uji: { banding, rentang } };
})();
