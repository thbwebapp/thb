/* pusat.js: menghubungkan Rapor SD dengan aplikasi Data Sekolah (khusus admin).
   Kirim = mengisi Data Sekolah dari Rapor. Ambil = memperbarui siswa Rapor dari Data Sekolah. Login Rapor sendiri tetap memakai email.
   Token Data Sekolah hanya disimpan di memori halaman. Variabel S, C, BT, T, E, $, R, adm, dll. berasal dari index.html. */
(function () {
'use strict';
const DB = { url: 'https://lrhagtxqswcwnpdorbuk.supabase.co', kunci: 'sb_publishable_O4xp8AHLKTgwcorGihycLA_dbb8LK6a' }; // kunci publik, sama dengan aplikasi Data Sekolah
const st = { t: '', nama: '', sibuk: '', kirim: null, ambil: null, guru: [], ket: '', buka: null, u: '' };
const ROMAWI = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
const rapi = k => { const t = String(k || '').replace(/^\s*kelas\s*/i, '').replace(/\s+/g, '').toUpperCase(), m = /^(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)([^IVX].*)?$/.exec(t); return m ? ROMAWI.indexOf(m[1]) + 1 + (m[2] || '') : t };
const nm = x => String(x || '').toLowerCase().replace(/\s+/g, ' ').trim(), an = x => String(x == null ? '' : x).replace(/\s/g, '');
const agR = a => a == 'Khonghucu' ? 'Konghucu' : a || '';
async function rpc(f, isi) {
  let r; try { r = await fetch(DB.url + '/rest/v1/rpc/pj_' + f, { method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', headers: { apikey: DB.kunci, 'Content-Type': 'application/json' }, body: JSON.stringify(isi) }) } catch (e) { throw new Error('Tidak bisa terhubung ke Data Sekolah. Periksa internet.') }
  const d = await r.json().catch(() => null); if (r.ok) { if (d && d.ok === false) throw new Error(d.pesan); return d }
  const p = (d && d.message) || ''; if (/SESI_HABIS/.test(p)) { st.t = ''; throw new Error('Sesi Data Sekolah berakhir. Hubungkan lagi.') }
  if (/WAJIB_GANTI/.test(p)) { st.t = ''; throw new Error('Ganti dulu kata sandi sementara Anda di aplikasi Data Sekolah.') } if (/TIDAK_BERHAK/.test(p)) throw new Error('Hanya admin Data Sekolah yang bisa melakukan ini.');
  throw new Error('Data Sekolah tidak bisa dihubungi (kode ' + r.status + ').');
}
const kerja = async (t, f) => { if (st.sibuk) return; st.sibuk = t; R(); try { await f() } catch (e) { T(e.code ? em(e) : e.message, 1) } st.sibuk = ''; R() };
const hubung = () => { const p_user = $('#dsu').value.trim(), p_rahasia = $('#dsp').value; st.u = p_user; if (!p_user || !p_rahasia) return T('Isi username dan kata sandi Data Sekolah', 1); return kerja('Menghubungkan...', async () => {
  const r = await rpc('masuk', { p_user, p_rahasia, p_perangkat: 'Rapor SD' }); if (r.akun.peran != 'admin') { rpc('keluar', { p_token: r.token }).catch(() => {}); throw new Error('Pakai akun admin Data Sekolah.') } st.t = r.token; st.nama = r.akun.nama; st.guru = (await rpc('ds_rapor_ambil', { p_token: st.t })).guru; T('Terhubung ke Data Sekolah') }) };
const putus = () => { const t = st.t; Object.assign(st, { t: '', nama: '', kirim: null, ambil: null, guru: [], ket: '' }); if (t) rpc('keluar', { p_token: t }).catch(() => {}); R() };
const semuaSiswa = async () => (await C('siswa').get()).docs.map(d => ({ id: d.id, ...d.data() })).filter(s => !s.lulus && s.kelas);
const kn = id => (S.kelas.find(k => k.id == id) || {}).nama || '';

/* ================= kirim: Rapor -> Data Sekolah ================= */
const siapKirim = () => kerja('Membaca data rapor...', async () => {
  const sw = (await semuaSiswa()).filter(s => kn(s.kelas) && String(s.nama || '').trim()).map(s => ({ nama: s.nama, kelas: kn(s.kelas), nis: an(s.nis), nisn: an(s.nisn), agama: s.agama || '' }));
  const gr = S.users.filter(u => u.id != S.u.uid && !u.admin && !u.kepsek && !u.koor && u.email && ((u.wali || []).length || (u.gm || []).length)).map(u => { const umum = (u.gm || []).some(k => { const m = S.mapel.find(x => x.id == String(k).split('|')[0]); return m && gl(m) }); return { nama: u.nama || u.email.split('@')[0], email: u.email, kelas: umum ? [] : [...new Set([...(u.wali || []), ...(u.gk || [])].map(kn).filter(Boolean))] } });
  st.kirim = { sw, gr, guru: true }; st.ket = '' });
const kirim = () => kerja('Mengirim...', async () => {
  const K = st.kirim, H = { baru: 0, dilengkapi: 0, guru: 0, beda: [], gagal: [] }, G = K.guru ? K.gr : [], tambah = r => { H.baru += r.baru; H.dilengkapi += r.dilengkapi; H.guru += r.guru; H.beda.push(...r.beda); H.gagal.push(...r.gagal) };
  for (let i = 0; i < K.sw.length; i += 150) tambah(await rpc('ds_rapor_kirim', { p_token: st.t, p_siswa: K.sw.slice(i, i + 150), p_guru: [] })); for (let i = 0; i < G.length; i += 10) tambah(await rpc('ds_rapor_kirim', { p_token: st.t, p_siswa: [], p_guru: G.slice(i, i + 10) }));
  st.kirim = null; st.guru = (await rpc('ds_rapor_ambil', { p_token: st.t })).guru; rwPut({ j: 'Data Sekolah', ket: 'Kirim ke Data Sekolah: ' + H.baru + ' siswa baru, ' + H.dilengkapi + ' dilengkapi, ' + H.guru + ' guru baru' });
  st.ket = '<div class="lkb hijau"><b>Selesai.</b> ' + H.baru + ' siswa baru, ' + H.dilengkapi + ' siswa dilengkapi, ' + H.guru + ' guru baru. Berikutnya, buka <a href="../data-sekolah/" target="_blank" rel="noopener">Data Sekolah</a> untuk mencetak kartu akunnya.</div>'
    + (H.beda.length ? '<details><summary>' + H.beda.length + ' siswa berbeda nama atau kelas (tidak diubah)</summary><ul>' + H.beda.map(b => '<li>Data Sekolah: ' + E(b.nama + ' (' + b.kelas + ')') + ' · Rapor: ' + E(b.rapor) + '</li>').join('') + '</ul></details>' : '') + (H.gagal.length ? '<details open><summary>' + H.gagal.length + ' tidak terkirim</summary><ul>' + H.gagal.map(b => '<li>' + E((b.nama || '(tanpa nama)') + ': ' + b.pesan) + '</li>').join('') + '</ul></details>' : '') });

/* ================= ambil: Data Sekolah -> Rapor ================= */
function banding(pusat, rapor, kelas) {
  const KL = {}; kelas.forEach(k => { KL[rapi(k.nama)] = k.id }); const sisa = new Map(rapor.map(s => [s.id, s])), H = { baru: [], ubah: [], tanpaKelas: {}, tanpaAgama: [], sisa: [] };
  const ambil = f => { const L = [...sisa.values()].filter(f); if (L.length != 1) return null; sisa.delete(L[0].id); return L[0] };
  const P = pusat.filter(p => p.aktif), pas = new Map();   // yang nomornya cocok didahulukan, lalu nama dan kelas, terakhir nama saja
  for (const cara of [p => p.nis && (s => an(s.nis) == an(p.nis)), p => p.nisn && (s => an(s.nisn) == an(p.nisn)), p => s => nm(s.nama) == nm(p.nama) && s.kelas == KL[p.kelas] && !(p.nis && an(s.nis)), p => P.filter(q => nm(q.nama) == nm(p.nama)).length == 1 && (s => nm(s.nama) == nm(p.nama) && !(p.nis && an(s.nis)))]) P.forEach(p => { if (pas.has(p)) return; const f = cara(p), s = f && ambil(f); if (s) pas.set(p, s) });
  P.forEach(p => { const k = KL[p.kelas], s = pas.get(p); if (!k) { if (s || /^[1-6](?!\d)/.test(p.kelas)) (H.tanpaKelas[p.kelas] = H.tanpaKelas[p.kelas] || []).push(p.nama); return }
    const isi = { nama: p.nama, nis: an(p.nis), nisn: an(p.nisn), agama: agR(p.agama), kelas: k }; if (!s) return isi.agama ? H.baru.push(isi) : H.tanpaAgama.push(p.nama + ' (' + p.kelas + ')');
    const v = {}, ket = []; Object.keys(isi).forEach(x => { const l = x == 'nis' || x == 'nisn' ? an(s[x]) : s[x] || ''; if (isi[x] && isi[x] != l) { v[x] = isi[x]; ket.push(x == 'kelas' ? 'kelas ' + (kelas.find(q => q.id == l) || {}).nama + ' → ' + p.kelas : { nama: 'nama', nis: 'NIS', nisn: 'NISN', agama: 'agama' }[x] + ' ' + (l || 'kosong') + ' → ' + isi[x]) } }); if (ket.length) H.ubah.push({ id: s.id, nama: s.nama, v, ket }) });
  H.sisa = [...sisa.values()]; return H;
}
const siapAmbil = () => kerja('Membandingkan...', async () => { const [r, sw] = await Promise.all([rpc('ds_rapor_ambil', { p_token: st.t }), semuaSiswa()]); st.guru = r.guru; st.ket = ''; if (!r.siswa.length) throw new Error('Data Sekolah masih kosong. Pakai Kirim ke Data Sekolah dulu.'); st.ambil = banding(r.siswa, sw, S.kelas) });
const terapkan = () => kerja('Menyimpan...', async () => {
  const A = st.ambil, W = [...A.baru.map((x, i) => b => b.set(C('siswa').doc(), { ...x, urut: Date.now() + i })), ...A.ubah.map(x => b => b.update(C('siswa').doc(x.id), x.v))]; for (let i = 0; i < W.length; i += 400) { const b = BT(); W.slice(i, i + 400).forEach(f => f(b)); await b.commit() }
  rwPut({ j: 'Siswa', ket: 'Ambil dari Data Sekolah: ' + A.baru.length + ' siswa baru, ' + A.ubah.length + ' diperbarui' }); st.ambil = null; st.ket = '<div class="lkb hijau"><b>Selesai.</b> ' + A.baru.length + ' siswa baru, ' + A.ubah.length + ' siswa diperbarui.</div>' });

/* ================= tampilan ================= */
const ul = (L, f) => '<ul>' + L.slice(0, 60).map(x => '<li>' + E(f(x)) + '</li>').join('') + (L.length > 60 ? '<li>dan ' + (L.length - 60) + ' lainnya</li>' : '') + '</ul>', bagian = (n, t, isi, buka) => n ? `<details${buka ? ' open' : ''}><summary><b>${n}</b> ${t}</summary>${isi}</details>` : '';
function kartu() {
  if (!adm()) return ''; const m = st.sibuk ? ' disabled' : '', K = st.kirim, A = st.ambil; let h;
  if (!st.t) h = `<p>Daftar siswa dan guru untuk semua aplikasi sekolah disimpan di Data Sekolah. Hubungkan dengan akun admin Data Sekolah (sama dengan Presensi dan Jurnal), supaya tidak perlu mengetik ulang.</p><div class=bar><input id=dsu value="${E(st.u)}" placeholder="Username Data Sekolah" autocomplete=off autocapitalize=none><input id=dsp type=password placeholder="Kata sandi" autocomplete=off onkeydown="if(event.key=='Enter')PS.hubung()"><button class=btn onclick="PS.hubung()"${m}>${st.sibuk || 'Hubungkan'}</button></div>`;
  else {
    h = `<p>Terhubung sebagai <b>${E(st.nama)}</b>.</p><div class=bar><button class=btn onclick="PS.siapKirim()"${m}>Kirim ke Data Sekolah</button><button class=btn onclick="PS.siapAmbil()"${m}>Ambil dari Data Sekolah</button><button class="btn ot" onclick="PS.putus()"${m}>Putuskan</button><span>${st.sibuk}</span></div>${st.ket}`;
    if (K) h += `<div class=lkb><p><b>${K.sw.length} siswa</b> di ${new Set(K.sw.map(s => s.kelas)).size} kelas akan dikirim. Yang sudah ada di Data Sekolah tidak digandakan dan tidak diubah, hanya NIS, NISN, dan agama yang kosong dilengkapi.</p>${K.gr.length ? `<p><label><input type=checkbox ${K.guru ? 'checked' : ''} onchange="PS.guru(this.checked)"> Kirim juga <b>${K.gr.length} guru</b> beserta kelas yang diajar</label></p>${bagian(K.gr.length, 'guru beserta kelasnya', ul(K.gr, g => g.nama + ': ' + (g.kelas.length ? g.kelas.join(', ') : 'semua kelas')))}` : ''}<div class=bar><button class=btn onclick="PS.kirim()"${m}>Kirim sekarang</button><button class="btn ot" onclick="PS.batal()"${m}>Batal</button></div></div>`;
    if (A) { const TK = Object.entries(A.tanpaKelas), n = A.baru.length + A.ubah.length; h += `<div class=lkb>${n ? '' : '<p>Siswa di Rapor sudah sama dengan Data Sekolah.</p>'}${bagian(A.baru.length, 'siswa baru akan ditambahkan', ul(A.baru, x => x.nama + ' (' + kn(x.kelas) + ')'), 1)}${bagian(A.ubah.length, 'siswa akan diperbarui', ul(A.ubah, x => x.nama + ': ' + x.ket.join(', ')), 1)}${TK.length ? `<p>Kelas ini belum ada di Rapor, jadi siswanya dilewati: ${TK.map(([k, L]) => E(k) + ' (' + L.length + ' siswa)').join(', ')}. Tambahkan kelasnya di atas, lalu ambil lagi.</p>` : ''}${A.tanpaAgama.length ? `<p>Agama siswa ini belum diisi di Data Sekolah, jadi dilewati: ${E(A.tanpaAgama.join(', '))}. Isi agamanya di Data Sekolah, lalu ambil lagi.</p>` : ''}${bagian(A.sisa.length, 'siswa di Rapor tidak ada di Data Sekolah (dibiarkan)', ul(A.sisa, x => x.nama + ' (' + kn(x.kelas) + ')'))}<div class=bar>${n ? `<button class=btn onclick="PS.terapkan()"${m}>Terapkan ${n} perubahan</button>` : ''}<button class="btn ot" onclick="PS.batal()"${m}>${n ? 'Batal' : 'Tutup'}</button></div></div>` }
  }
  h += AO.kartu(m);
  return `<details class="card noprint"${(st.buka == null ? st.t || !S.kelas.length : st.buka) ? ' open' : ''} id=dsk ontoggle="PS.buka(this.open)"><summary><b>Data Sekolah</b></summary>${h}</details>`;
}
/* menu Tambah User: nama dan kelas guru diambil dari Data Sekolah; email tetap diisi karena Rapor masuk dengan email */
const pilihGuru = () => !st.t || !st.guru.length ? '' : `<p><select onchange="PS.isiGuru(this.value)" style="width:100%;max-width:380px"><option value="">Ambil nama guru dari Data Sekolah</option>${st.guru.map((g, i) => `<option value="${i}">${E(g.nama)}</option>`).join('')}</select></p>`;
const isiGuru = i => { const g = st.guru[i]; if (!g) return; S.nu.n = g.nama; S.nu.r = 'guru'; S.nu.gk = (g.kelas || []).map(k => (S.kelas.find(x => rapi(x.nama) == k) || {}).id).filter(Boolean); R() };
window.PS = { db: DB, panggil: rpc, kerja, token: () => st.t, kartu, hubung, putus, siapKirim, kirim, siapAmbil, terapkan, pilihGuru, isiGuru, guru(v) { st.kirim.guru = v }, buka(v) { st.buka = v }, batal() { st.kirim = st.ambil = null; R() }, uji: { rapi, banding } };
})();
