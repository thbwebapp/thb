/* sampul.js: menu Biodata Siswa, menu Cetak Sampul, identitas sekolah, dan pemindahan data dari aplikasi Cetak Sampul lama.
   Bentuk halaman ada di gambar.js. Data: biodata/{id siswa}, pengaturan/sampul, pengaturan/logo_twh, pengaturan/logo_sekolah.
   Variabel S, C, W, T, E, $, R, bar, sis, dll. berasal dari index.html. */
(function () {
'use strict';
const G = window.SPG, DOCS = G.DOCS;
const BF = G.FIELDS.filter(f => !['nama', 'nis', 'nisn', 'agama'].includes(f.k));           // kolom yang disimpan di biodata
const WAJIB = BF.filter(f => f.g == 'siswa' || f.g == 'ortu').map(f => f.k);                 // dasar hitungan kelengkapan
const LAMA = { url: 'https://lrhagtxqswcwnpdorbuk.supabase.co', kunci: 'sb_publishable_O4xp8AHLKTgwcorGihycLA_dbb8LK6a' }; // aplikasi Cetak Sampul lama (kunci publik)
const AWAL = { npsn: '', alamat: '', kodepos: '', desa: '', kecamatan: '', kabupaten: '', provinsi: '', website: '', email: '', nip: '', kota: 'Semarang', tanggal: '', kemen1: 'KEMENTERIAN PENDIDIKAN DAN KEBUDAYAAN', kemen2: 'REPUBLIK INDONESIA', font: 'helvetica' };
const ISI = G.SCHOOL_FIELDS.concat(G.SIGN_FIELDS, G.TEXT_FIELDS).filter(f => f.k in AWAL);
const st = { bio: {}, ld: {}, muat: '', galat: '', sch: null, schB: 0, aturan: '', docs: { cover: 1, sekolah: 1, siswa: 1, mutasi: 1 }, urut: 'siswa', lepas: {}, pv: '', pd: 'cover', q: '', sibuk: '', hasil: null, imp: null, impB: 0, impS: { sch: 1, bio: 1 } };
const boleh = () => !ro() && wl(S.k), kelasNama = id => (S.kelas.find(k => k.id == id) || {}).nama || '';
const KOSONG = Object.fromEntries(BF.map(f => [f.k, ''])); // kolom kosong tetap dicetak sebagai garis titik-titik
const siswaLengkap = s => ({ ...KOSONG, ...(st.bio[s.id] || {}), id: s.id, nama: s.nama || '', nis: String(s.nis || ''), nisn: String(s.nisn || ''), agama: s.agama || '' });
const terisi = id => { const b = st.bio[id] || {}; return WAJIB.filter(k => G.clean(b[k])).length };
const potong = async (a, n, f) => { for (let i = 0; i < a.length; i += n) await Promise.all(a.slice(i, i + n).map(f)) };

/* ================= membaca data ================= */
async function muatBio(k, paksa) {
  if (!k || !wl(k) || st.muat == k) return; const ids = sis().map(s => s.id); if (!ids.length) return;
  if (!paksa && st.ld[k] && Date.now() - st.ld[k].t < 6e5 && ids.every(i => st.ld[k].i.has(i))) return;
  st.muat = k; st.galat = '';
  try { await potong(ids, 20, async id => { const d = await C('biodata').doc(id).get(); st.bio[id] = d.exists ? d.data() : {} }); st.ld[k] = { t: Date.now(), i: new Set(ids) } }
  catch (e) { st.ld[k] = { t: Date.now(), i: new Set(ids) }; if (e.code == 'permission-denied') st.galat = 'aturan'; else er(e) }
  st.muat = ''; if (S.v == 'biodata' || S.v == 'sampul') rf();
}
async function muatSch(paksa) {
  if (st.schB || (st.sch && !paksa)) return; st.schB = 1;
  try {
    const [a, b, c] = await Promise.all(['sampul', 'logo_twh', 'logo_sekolah'].map(i => C('pengaturan').doc(i).get())), lg = d => d.exists && d.data().data ? d.data() : null;
    st.sch = { ...AWAL, ...(a.exists ? a.data() : {}), logoTWH: lg(b), logoSekolah: lg(c) };
  } catch (e) { st.sch = { ...AWAL, logoTWH: null, logoSekolah: null }; er(e) }
  st.schB = 0; if (['sampul', 'umum', 'biodata'].includes(S.v)) rf();
}
const sekolah = () => { const o = S.set || {}, s = st.sch || AWAL; return { ...s, nama: o.sekolah || '', kepsek: o.kepsek || '', tanggal: s.tanggal || o.tgl || '' } };
/* Biodata memuat alamat dan data orang tua, jadi baru boleh disimpan bila database tertutup untuk akun yang belum diberi hak. */
async function cekAturan(tampil) {
  if (ro() || st.aturan == 'cek') return; st.aturan = 'cek';
  try { await db.collection('uji_aturan').doc('uji').get({ source: 'server' }); st.aturan = 'buka' } catch (e) { st.aturan = e.code == 'permission-denied' ? 'tutup' : 'x' }
  if (tampil) T(st.aturan == 'tutup' ? 'Aturan keamanan sudah terpasang' : st.aturan == 'buka' ? 'Aturan keamanan belum terpasang. Setelah klik Publish, tunggu sekitar 1 menit lalu cek lagi.' : 'Belum bisa memeriksa. Pastikan internet tersambung.', st.aturan != 'tutup');
  if (S.v == 'biodata') R();
}
async function salinAturan() {
  try { const r = await fetch('firestore.rules', { cache: 'no-cache' }); if (!r.ok) throw 0; await navigator.clipboard.writeText(await r.text()); T('Aturan disalin. Tempel di Firebase Console, lalu klik Publish.') }
  catch (e) { window.open('firestore.rules', '_blank', 'noopener'); T('Tidak bisa menyalin otomatis. Salin seluruh isi berkas yang terbuka.', 1) }
}
const aman = () => st.aturan == 'tutup';
const kartuAturan = () => st.aturan == 'buka' && !adm() ? '<div class="card ko"><p>Biodata belum bisa diisi: admin perlu memasang aturan keamanan database dulu (langkahnya tampil di menu ini bila admin yang masuk).</p></div>' : st.aturan == 'buka' ? `<div class="card ko"><h3>Pasang aturan keamanan database dulu (sekali saja)</h3><p>Database rapor masih terbuka untuk semua akun yang bisa masuk, termasuk akun yang belum diberi hak. Biodata memuat alamat dan data orang tua, jadi penyimpanannya baru dibuka setelah aturan ini terpasang. Sampul tetap bisa dicetak sekarang.</p><ol><li>Klik <b>Salin aturan</b>.</li><li>Buka <a href="https://console.firebase.google.com/project/raporthb/firestore/rules" target="_blank" rel="noopener">halaman Rules di Firebase Console</a> dan masuk dengan akun Google pemilik project.</li><li>Hapus semua isi lama, tempel, lalu klik <b>Publish</b>. Isi lama bisa dikembalikan dari daftar riwayat di sisi kiri halaman itu.</li><li>Tunggu sekitar 1 menit, lalu klik <b>Cek lagi</b>.</li></ol><div class="bar"><button class="btn" onclick="SP.salinAturan()">Salin aturan</button><button class="btn ot" onclick="SP.cekAturan(1)">Cek lagi</button></div></div>` : '';
const kartuGalat = () => st.galat == 'aturan' ? `<div class="card ko"><p>Biodata belum bisa dibaca oleh akun ini. ${adm() ? 'Pasang isi berkas firestore.rules terbaru di Firebase Console, lalu muat ulang.' : 'Minta admin memasang aturan keamanan database di menu Biodata Siswa.'}</p></div>` : '';

/* ================= menu Biodata Siswa ================= */
function vBio() {
  const h = bar({}); if (!S.k) return h + nok(); if (!sis().length) return h + nos();
  if (!ro() && !st.aturan) setTimeout(cekAturan, 0);
  setTimeout(() => muatBio(S.k), 0);
  const L = sis(), n = L.filter(s => terisi(s.id) == WAJIB.length).length, siap = st.ld[S.k] && !st.muat, ed = boleh() && aman();
  return h + (ro() ? lkbn() : '') + kartuAturan() + kartuGalat() + (adm() ? kartuLama() : '')
    + `<div class="card"><h3>Biodata siswa kelas ${E(kelasNama(S.k))}</h3><p>Data ini dipakai di halaman Identitas Peserta Didik dan Mutasi. Nama, NIS, NISN, dan agama diambil dari menu Kelas & Siswa. ${siap ? `<span class="${n == L.length ? 'cko' : 'ckw'}">${n} dari ${L.length} siswa lengkap</span>` : 'Memuat biodata...'}</p>`
    + (boleh() ? `<div class="bar noprint"><button class="btn s" onclick="SP.tpl()">Unduh template kelas ini</button>${ed ? `<input type="file" id="bof" accept=".xlsx,.xls,.csv" aria-label="File biodata"><button class="btn s" onclick="SP.impor()">Impor dari file</button>` : ''}<span id="pst"></span></div><p class="noprint">Template berisi nama siswa dan data yang sudah ada. Sel yang kosong di file tidak menghapus data yang sudah tersimpan. Template lama dari aplikasi Cetak Sampul juga bisa dipakai.</p>` : '')
    + `<div class="sc sv"><table class="t sh"><tr><th>No<th>Nama<th>L/P<th>Tempat, tanggal lahir<th>Orang tua<th>Kelengkapan<th></tr>${L.map((s, i) => {
      const b = st.bio[s.id] || {}, t = terisi(s.id), z = WAJIB.length;
      return `<tr><td>${i + 1}<td><b>${E(s.nama)}</b><br><small>${E(G.nisLine(s))}</small><td>${b.jk == 'Laki-laki' ? 'L' : b.jk == 'Perempuan' ? 'P' : ''}<td>${E(G.ttl(b))}<td>${E([b.ayah, b.ibu].filter(Boolean).join(' / '))}<td align="center"><span class="p-${t >= z ? 'ok' : t ? 'wa' : 'no'}">${t}/${z}</span>${progBar(t, z)}<td><button class="btn s" onclick="SP.ubah('${s.id}')"${siap ? '' : ' disabled'}>${ed ? 'Ubah' : 'Lihat'}</button></tr>`;
    }).join('')}</table></div></div>`;
}
function ubah(id) {
  const s = S.siswa.find(x => x.id == id), b = st.bio[id] || {}, ed = boleh() && aman(); if (!s) return;
  const o = $('#dlg'); if (o) o.remove(); const d = document.createElement('div'); d.id = 'dlg'; d.className = 'noprint'; let g = '';
  const isi = f => { const v = b[f.k] || '', dis = ed ? '' : ' disabled';
    return (f.g != g ? `<div class="spg">${E(G.GROUPS[g = f.g])}</div>` : '') + `<label${f.span == 2 ? ' class="s2"' : ''}>${E(f.l)}` + (f.opts ? `<select id="bi_${f.k}"${dis}>${opt([['', '']].concat((f.opts.includes(v) || !v ? f.opts : f.opts.concat(v)).map(x => [x, x])), v)}</select>` : `<input id="bi_${f.k}" value="${E(v)}" placeholder="${E(f.ph || '')}" autocomplete="off"${dis}>`) + '</label>' };
  d.innerHTML = `<form class="bx lebar" role="dialog" aria-modal="true" aria-label="Biodata siswa"><h3>${E(s.nama)}</h3><div class="dls spf dua"><p class="s2 kecil">NIS / NISN: ${E(G.nisLine(s) || 'belum diisi')} · Agama: ${E(s.agama || 'belum diisi')} (diubah di menu Kelas & Siswa)</p>${BF.map(isi).join('')}</div><div class="dbt"><button type="button" class="btn ot" id="bix">${ed ? 'Batal' : 'Tutup'}</button>${ed ? '<button class="btn">Simpan</button>' : ''}</div></form>`;
  document.body.append(d); $('#bix').onclick = () => d.remove(); d.onkeydown = e => { if (e.key == 'Escape') d.remove() }; const f1 = d.querySelector('input,select'); if (f1 && ed) f1.focus();
  d.querySelector('form').onsubmit = e => {
    e.preventDefault(); const v = {}; BF.forEach(f => { const x = $('#bi_' + f.k).value; v[f.k] = /tanggal/.test(f.k) ? G.parseDate(x) : G.clean(x) });
    const ub = BF.filter(f => (b[f.k] || '') !== v[f.k]); d.remove(); if (!ub.length) return;
    simpanBio(id, Object.fromEntries(ub.map(f => [f.k, v[f.k]])), 'Biodata ' + s.nama + ' · Kelas ' + kelasNama(s.kelas) + ' — ubah: ' + ub.map(f => f.l).join(', '), s.kelas); R();
  };
}
/* Riwayat hanya mencatat nama kolom yang berubah, bukan isi alamat atau data orang tua. */
function simpanBio(id, v, ket, kl) {
  st.bio[id] = { ...(st.bio[id] || {}), ...v }; if (ket) rwPut({ j: 'Biodata', kl: kl || '', ket });
  return W(C('biodata').doc(id).set({ ...v, wkt: firebase.firestore.FieldValue.serverTimestamp() }, { merge: true }));
}
async function tpl() {
  await muatBio(S.k); const H = G.FIELDS.map(f => f.x), rows = sis().map(s => { const x = siswaLengkap(s); return G.FIELDS.map(f => x[f.k] || '') });
  if (typeof XLSX == 'undefined') return T('Pustaka Excel belum termuat. Periksa internet lalu muat ulang.', 1);
  const ws = XLSX.utils.aoa_to_sheet([H, ...rows]); ws['!cols'] = H.map(h => ({ wch: Math.max(14, h.length + 2) }));
  const wb = XLSX.utils.book_new(); XLSX.utils.book_append_sheet(wb, ws, 'Data Siswa'); XLSX.writeFile(wb, 'biodata-' + fnm(kelasNama(S.k) || 'kelas') + '.xlsx');
}
const nm = x => String(x || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(), nol = x => String(x || '').replace(/\D/g, '').replace(/^0+/, '');
/* cocokkan: NISN, lalu NIS, lalu nama; hasil ganda dianggap tidak cocok */
function cocok(L, x) {
  const c = [x.nisn && nol(x.nisn) ? L.filter(s => nol(s.nisn) == nol(x.nisn)) : [], x.nis && nol(x.nis) ? L.filter(s => nol(s.nis) == nol(x.nis)) : [], L.filter(s => nm(s.nama) == nm(x.nama))];
  const r = c.find(a => a.length == 1); return r ? r[0] : null;
}
const kolomIsi = x => { const v = {}; BF.forEach(f => { const y = G.clean(x[f.k]); if (y) v[f.k] = y }); return v };
/* NIS/NISN kosong di daftar siswa dilengkapi dari file (hanya admin) */
const lengkapiNis = (s, x) => { const v = {}; if (adm()) ['nis', 'nisn'].forEach(k => { if (!String(s[k] || '').trim() && G.clean(x[k])) v[k] = G.clean(x[k]) }); return Object.keys(v).length ? C('siswa').doc(s.id).set(v, { merge: true }) : null };
async function impor() {
  const f = (($('#bof') || {}).files || [])[0]; if (!f) return T('Pilih file Excel terlebih dahulu', 1); if (!boleh() || !aman()) return;
  try {
    if (typeof XLSX == 'undefined') throw new Error('Pustaka Excel belum termuat. Periksa internet lalu muat ulang.');
    const wb = XLSX.read(await f.arrayBuffer(), { type: 'array' }), sh = wb.SheetNames.find(n => G.norm(n) == 'datasiswa') || wb.SheetNames[0],
      r = G.parseRows(XLSX.utils.sheet_to_json(wb.Sheets[sh], { header: 1, raw: true, defval: '', blankrows: false })); if (r.error) return T(r.error, 1);
    await muatBio(S.k); const L = sis(), A = [], tak = [], ada = new Set();
    r.students.forEach(x => { const s = cocok(L, x); if (!s) tak.push(x.nama); else if (ada.has(s.id)) tak.push(x.nama + ' (ganda)'); else { ada.add(s.id); const v = kolomIsi(x); if (Object.keys(v).length) A.push([s, v, x]) } });
    if (!A.length) return T('Tidak ada siswa kelas ini yang cocok dengan isi file.' + (tak.length ? ' Tidak ditemukan: ' + tak.slice(0, 5).join(', ') : ''), 1);
    if (!confirm('Simpan biodata ' + A.length + ' siswa kelas ' + kelasNama(S.k) + '? Data pada sel yang terisi di file akan menggantikan yang lama.' + (tak.length ? '\n\nTidak ditemukan di kelas ini (' + tak.length + '): ' + tak.slice(0, 8).join(', ') + (tak.length > 8 ? ', ...' : '') : ''))) return;
    await potong(A, 20, ([s, v, x]) => Promise.all([simpanBio(s.id, v), lengkapiNis(s, x)])); rwPut({ j: 'Biodata', kl: S.k, ket: 'Impor biodata ' + A.length + ' siswa kelas ' + kelasNama(S.k) });
    R(); pinfo('Biodata ' + A.length + ' siswa tersimpan' + (tak.length ? '. Tidak ditemukan: ' + tak.slice(0, 5).join(', ') : ''), tak.length ? 1 : 0);
  } catch (e) { er(e) }
}

/* ================= identitas sekolah dan logo (menu Pengaturan) ================= */
function vSekolah() {
  if (!st.sch) { setTimeout(muatSch, 0); return '<div class="card"><h3>Identitas sekolah untuk sampul</h3><p>Memuat...</p></div>' }
  const s = st.sch, f = x => `<label${x.span == 2 ? ' class="s2"' : ''}>${E(x.l)}` + (x.opts ? `<select id="si_${x.k}">${opt(x.opts, s[x.k])}</select>` : `<input id="si_${x.k}" type="${x.type || 'text'}" value="${E(s[x.k] || '')}">`) + '</label>',
    lg = (k, l) => `<div class="splogo"><div class="kt2">${s[k] ? `<img src="${E(s[k].data)}" alt="${l}">` : 'Belum ada'}</div><div><b>${l}</b><div class="bar"><label class="btn s">Pilih gambar<input type="file" accept="image/*" hidden onchange="SP.logo('${k}',this)"></label>${s[k] ? `<button class="btn s x" onclick="SP.logo('${k}')">Hapus</button>` : ''}</div></div></div>`;
  return `<div class="card"><h3>Identitas sekolah untuk sampul</h3><p>Dipakai di menu Cetak Sampul. Nama sekolah dan nama kepala sekolah memakai isian pengaturan umum di atas. Tanggal yang kosong memakai tanggal cetak rapor. Kolom lain yang kosong dicetak sebagai garis titik-titik.</p><div class="spf dua">${ISI.map(f).join('')}</div><div class="bar" style="margin-top:10px"><button class="btn" onclick="SP.simpanSch()">Simpan identitas sekolah</button></div><h3 style="margin-top:14px">Logo sampul</h3><p>Pakai gambar PNG berlatar transparan. Ukurannya diperkecil otomatis dan langsung tersimpan.</p>${lg('logoTWH', 'Logo Tut Wuri Handayani')}${lg('logoSekolah', 'Logo sekolah')}</div>`;
}
function simpanSch() {
  if (!adm()) return; const v = Object.fromEntries(ISI.map(f => [f.k, String($('#si_' + f.k).value).trim()])), ub = ISI.filter(f => (st.sch[f.k] || '') !== v[f.k]); if (!ub.length) return T('Tidak ada yang berubah');
  Object.assign(st.sch, v); rwPut({ j: 'Pengaturan', ket: 'Identitas sekolah untuk sampul — ubah: ' + ub.map(f => f.l).join(', ') }); W(C('pengaturan').doc('sampul').set(v, { merge: true }));
}
async function logo(k, el) {
  if (!adm()) return; const doc = C('pengaturan').doc(k == 'logoTWH' ? 'logo_twh' : 'logo_sekolah'), L = k == 'logoTWH' ? 'Tut Wuri Handayani' : 'sekolah';
  try {
    if (el) { const f = el.files[0]; if (!f) return; let d = await G.processLogo(f); if (d.data.length > 9e5) return T('Gambar terlalu besar. Pakai PNG dengan warna lebih sederhana atau ukuran lebih kecil.', 1); st.sch[k] = d; W(doc.set(d)) }
    else { if (!confirm('Hapus logo ' + L + '?')) return; st.sch[k] = null; W(doc.delete()) }
    rwPut({ j: 'Pengaturan', ket: (el ? 'Ganti' : 'Hapus') + ' logo ' + L + ' untuk sampul' }); R();
  } catch (e) { er(e) }
}

/* ================= menu Cetak Sampul ================= */
const pilih = () => sis().filter(s => !st.lepas[s.id]), dok = () => DOCS.filter(d => st.docs[d.id]);
const cari = () => { const q = st.q.toLowerCase(); return sis().filter(s => !q || (s.nama + ' ' + s.nis + ' ' + s.nisn).toLowerCase().includes(q)) };
function daftar() { const L = cari(); return L.map(s => `<label class="spc"><input type="checkbox" ${st.lepas[s.id] ? '' : 'checked'} onchange="SP.tandai('${s.id}',this.checked)"><span>${E(s.nama)}</span><small>${E(G.nisLine(s))}</small></label>`).join('') || '<p style="padding:0 10px">Tidak ada siswa yang cocok.</p>' }
function vSampul() {
  const h = bar({}); if (!S.k) return h + nok(); if (!sis().length) return h + nos();
  setTimeout(() => { muatSch(); muatBio(S.k) }, 0);
  if (!st.sch) return h + '<p>Memuat identitas sekolah...</p>';
  const L = sis(), s = st.sch, kur = [], pv = L.find(x => x.id == st.pv) || L[0], n = pilih().length, d = dok().length, tl = L.filter(x => terisi(x.id) < WAJIB.length).length;
  if (!s.logoTWH || !s.logoSekolah) kur.push(['Logo ' + [s.logoTWH ? '' : 'Tut Wuri Handayani', s.logoSekolah ? '' : 'sekolah'].filter(Boolean).join(' dan ') + ' belum ada, jadi tercetak kotak kosong.', gb('umum', 'Buka Pengaturan')]);
  if (!s.npsn || !s.alamat) kur.push(['NPSN atau alamat sekolah belum diisi.', gb('umum', 'Buka Pengaturan')]);
  const nn = L.filter(x => !x.nis && !x.nisn).length; if (nn) kur.push([nn + ' siswa belum punya NIS dan NISN.', gb('kelas', 'Buka Kelas & Siswa')]);
  if (st.ld[S.k] && !st.muat && tl) kur.push([tl + ' siswa biodatanya belum lengkap (Identitas Peserta Didik).', gb('biodata', 'Buka Biodata Siswa')]);
  return h + kartuGalat() + `<div class="spw"><div><div class="card"><h3>Halaman yang dicetak</h3>${DOCS.map(x => `<label class="spc"><input type="checkbox" ${st.docs[x.id] ? 'checked' : ''} onchange="SP.dok('${x.id}',this.checked)"><span><b>${x.name}</b><small>${x.note}</small></span></label>`).join('')}<p style="margin:10px 0 4px"><b>Urutan halaman</b></p><label class="spc"><input type="radio" name="spu" ${st.urut == 'siswa' ? 'checked' : ''} onchange="SP.urut('siswa')"><span>Per siswa<small>Semua halaman siswa pertama, lalu siswa berikutnya</small></span></label><label class="spc"><input type="radio" name="spu" ${st.urut == 'dokumen' ? 'checked' : ''} onchange="SP.urut('dokumen')"><span>Per jenis halaman<small>Semua sampul dulu, lalu identitas sekolah, dan seterusnya</small></span></label></div>`
    + `<div class="card"><h3>Siswa kelas ${E(kelasNama(S.k))}</h3><div class="bar"><input type="search" placeholder="Cari siswa" aria-label="Cari siswa" value="${E(st.q)}" oninput="SP.cari(this.value)"><button class="btn s ot" onclick="SP.semua(1)">Pilih semua</button><button class="btn s ot" onclick="SP.semua(0)">Kosongkan</button></div><div class="spl" id="spl">${daftar()}</div></div></div>`
    + `<div class="card spp"><div class="bar"><label>Pratinjau <select onchange="SP.lihat(this.value)">${opt(L.map(x => [x.id, x.nama]), pv.id)}</select></label></div><div class="bar">${DOCS.map(x => `<button class="btn s${st.pd == x.id ? '' : ' ot'}" onclick="SP.hal('${x.id}')">${x.name.replace('Peserta Didik', 'Siswa')}</button>`).join('')}</div>${kur.length ? `<div class="lkb">${kur.map(x => berIt(0, E(x[0]), x[1])).join('')}</div>` : ''}<div class="spk" id="spk"><canvas id="spcv" aria-label="Pratinjau halaman"></canvas></div></div></div>`
    + `<div class="spa"><div><b id="spn">${n * d} halaman</b><span id="spm">${n} siswa, ${d} jenis halaman, F4 (215 × 330 mm)</span></div><button class="btn" id="spb" onclick="SP.pdf()"${n && d && !st.sibuk ? '' : ' disabled'}>${st.sibuk || 'Buat PDF'}</button></div>${st.hasil ? `<div class="lkb hijau">PDF siap: ${st.hasil.n} halaman. <a href="${st.hasil.url}" target="_blank" rel="noopener">Buka untuk dicetak</a> atau <a href="${st.hasil.url}" download="${E(st.hasil.nama)}">unduh lagi</a>.</div>` : ''}<p>Cetak PDF di kertas F4 / Folio dengan skala 100% (Ukuran sebenarnya). Pilihan "Fit" menggeser margin dan mengecilkan kotak foto 3x4.</p>`;
}
function hitung() { const n = pilih().length, d = dok().length, a = $('#spn'); if (!a) return; a.textContent = n * d + ' halaman'; $('#spm').textContent = n + ' siswa, ' + d + ' jenis halaman, F4 (215 × 330 mm)'; $('#spb').disabled = !n || !d || !!st.sibuk }
let tk = 0;
async function gambar() {
  const cv = $('#spcv'), kt = $('#spk'); if (!cv || !kt || !st.sch) return; const t = ++tk, w = Math.min(kt.clientWidth, 460); if (!w) return;
  const im = await G.getImages(st.sch); if (t != tk || !cv.isConnected) return; const s = sis().find(x => x.id == st.pv) || sis()[0]; if (!s) return;
  const r = Math.min(devicePixelRatio || 1, 2.5); cv.width = Math.round(w * r); cv.height = Math.round(w * r * G.PH / G.PW); cv.style.width = w + 'px'; cv.style.height = w * G.PH / G.PW + 'px';
  const sk = sekolah(), g = new G.CanvasG(cv, sk.font); g.clear(); DOCS.find(d => d.id == st.pd).draw({ g, school: sk, st: siswaLengkap(s), imgs: im });
}
const muatPdf = () => window.jspdf ? Promise.resolve() : new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'lib/jspdf.umd.min.js'; s.onload = () => ok(); s.onerror = () => no(new Error('Pustaka PDF gagal dimuat. Periksa internet lalu coba lagi.')); document.head.append(s) });
async function pdf() {
  if (st.sibuk) return; const L = pilih(), D = dok(); if (!L.length || !D.length) return; const lb = x => { st.sibuk = x; const b = $('#spb'); if (b) { b.textContent = x || 'Buat PDF'; b.disabled = !!x } };
  lb('Menyusun halaman...');
  try {
    await muatPdf(); await muatBio(S.k); const im = await G.getImages(st.sch), sk = sekolah(), doc = new window.jspdf.jsPDF({ unit: 'mm', format: [G.PW, G.PH], orientation: 'portrait', compress: true }); doc.setProperties({ title: 'Sampul dan identitas rapor' });
    const g = new G.PdfG(doc, sk.font), q = st.urut == 'siswa' ? L.flatMap(s => D.map(d => [s, d])) : D.flatMap(d => L.map(s => [s, d]));
    for (let i = 0; i < q.length; i++) { if (i) doc.addPage(); q[i][1].draw({ g, school: sk, st: siswaLengkap(q[i][0]), imgs: im }); if (i % 8 == 7) { lb('Menyusun ' + (i + 1) + ' dari ' + q.length + '...'); await G.tick() } }
    if (st.hasil) URL.revokeObjectURL(st.hasil.url); const nama = 'sampul-' + G.slug(L.length == 1 ? L[0].nama : 'kelas-' + kelasNama(S.k)) + '.pdf';
    st.hasil = { url: URL.createObjectURL(doc.output('blob')), nama, n: q.length }; const a = document.createElement('a'); a.href = st.hasil.url; a.download = nama; document.body.append(a); a.click(); a.remove();
  } catch (e) { T('PDF gagal dibuat: ' + (e.message || e), 1) }
  lb(''); if (S.v == 'sampul') R();
}

/* ================= pindahkan data dari aplikasi Cetak Sampul lama (Supabase), khusus admin ================= */
function kartuLama() {
  const I = st.imp, sd = (st.sch || {}).impor; if (!st.sch) setTimeout(muatSch, 0);
  if (!I) return `<details class="card noprint"${sd ? '' : ' open'}><summary><b>Ambil data dari aplikasi Cetak Sampul lama</b>${sd ? ` <span class="cko">sudah diambil ${E(new Date(sd).toLocaleDateString('id-ID'))}</span>` : ''}</summary><p>Masuk sekali dengan akun aplikasi Cetak Sampul lama. Identitas sekolah, logo, dan biodata disalin ke aplikasi ini; data lama tidak diubah. Kata sandinya tidak disimpan.</p><form class="bar" onsubmit="event.preventDefault();SP.lama()"><input id="lme" type="email" placeholder="Email akun lama" aria-label="Email akun lama" autocomplete="off"><input id="lmp" type="password" placeholder="Kata sandi" aria-label="Kata sandi akun lama" autocomplete="off"><button class="btn"${st.impB ? ' disabled' : ''}>${st.impB ? 'Membaca...' : 'Baca data lama'}</button></form></details>`;
  const ok = I.rows.filter(r => r.s), no = I.rows.filter(r => !r.s), pilihan = [['', 'Lewati'], ...S.kelas.map(k => [k.id, 'Tambah ke ' + k.nama])];
  return `<div class="card noprint"><h3>Data dari aplikasi Cetak Sampul lama</h3><p><label><input type="checkbox" ${st.impS.sch ? 'checked' : ''} onchange="SP.impS('sch',this.checked)"> Identitas sekolah dan logo${I.sch ? ' (' + E(I.sch.nama || '') + ')' : ' (tidak ada)'}</label><br><label><input type="checkbox" ${st.impS.bio && aman() ? 'checked' : ''}${aman() ? '' : ' disabled'} onchange="SP.impS('bio',this.checked)"> Biodata ${ok.length} siswa yang cocok dengan daftar siswa${aman() ? '' : ' (pasang aturan keamanan dulu)'}</label></p>`
    + (ok.length ? `<p>Kelas: ${E([...new Set(ok.map(r => kelasNama(r.s.kelas) || 'tanpa kelas'))].sort().join(', '))}</p>` : '')
    + (no.length ? `<p class="ckw">${no.length} siswa tidak ditemukan di daftar siswa. Pilih kelas bila ingin ditambahkan sebagai siswa baru.</p><div class="sc"><table class="t"><tr><th>Nama<th>NIS / NISN<th>Tindakan</tr>${no.map(r => `<tr><td>${E(r.o.nama)}<td>${E(G.nisLine(r.o))}<td><select${aman() ? '' : ' disabled'} onchange="SP.impK(${I.rows.indexOf(r)},this.value)">${opt(pilihan, r.ke)}</select></tr>`).join('')}</table></div>` : '')
    + `<div class="bar" style="margin-top:10px"><button class="btn" onclick="SP.lamaSimpan()"${st.impB ? ' disabled' : ''}>${st.impB ? 'Menyimpan...' : 'Simpan ke aplikasi ini'}</button><button class="btn ot" onclick="SP.lamaBatal()">Batal</button></div></div>`;
}
async function lama() {
  const em = $('#lme').value.trim(), pw = $('#lmp').value; if (!em || !pw) return T('Isi email dan kata sandi akun lama', 1); if (st.impB) return; st.impB = 1; R();
  const h = { apikey: LAMA.kunci, 'Content-Type': 'application/json' };
  try {
    const a = await fetch(LAMA.url + '/auth/v1/token?grant_type=password', { method: 'POST', headers: h, body: JSON.stringify({ email: em, password: pw }) }), j = await a.json().catch(() => ({}));
    if (!a.ok || !j.access_token) throw new Error(a.status == 400 ? 'Email atau kata sandi akun lama salah.' : 'Akun lama tidak bisa masuk (kode ' + a.status + ').');
    h.Authorization = 'Bearer ' + j.access_token;
    const ambil = async t => { const r = await fetch(LAMA.url + '/rest/v1/' + t + '?select=*', { headers: h }); if (!r.ok) throw new Error('Tabel ' + t + ' tidak bisa dibaca (kode ' + r.status + ').'); return r.json() };
    const [sk, sw, q] = await Promise.all([ambil('rapor_sekolah'), ambil('rapor_siswa'), C('siswa').get()]); fetch(LAMA.url + '/auth/v1/logout', { method: 'POST', headers: h }).catch(() => {});
    const L = q.docs.map(d => ({ id: d.id, ...d.data() })).filter(s => !s.lulus), pakai = new Set();
    st.imp = { sch: sk[0] || null, rows: sw.sort((x, y) => String(x.nama).localeCompare(y.nama)).map(o => { let s = cocok(L, o); if (s && pakai.has(s.id)) s = null; if (s) pakai.add(s.id); return { o, s, ke: '' } }) };
  } catch (e) { T(/fetch|network/i.test(e.message) ? 'Tidak bisa terhubung ke database lama. Periksa internet, atau databasenya sedang dijeda.' : em2(e), 1) }
  st.impB = 0; R();
}
const em2 = e => e.code ? em(e) : e.message;
async function lamaSimpan() {
  const I = st.imp; if (!I || !adm() || st.impB) return; st.impB = 1; R(); let n = 0, bn = 0;
  try {
    if (st.impS.sch && I.sch) {
      const v = {}; ISI.forEach(f => { const x = I.sch[f.k]; if (x != null && String(x).trim()) v[f.k] = String(x).trim() });
      await C('pengaturan').doc('sampul').set(v, { merge: true }); for (const [k, d] of [['logo_twh', 'logo_twh'], ['logo_sekolah', 'logo_sekolah']]) { const g = I.sch[k]; if (g && g.data) await C('pengaturan').doc(d).set({ data: g.data, w: +g.w || 600, h: +g.h || 600 }) }
      const u = {}; if (!(S.set || {}).sekolah && I.sch.nama) u.sekolah = I.sch.nama; if (!(S.set || {}).kepsek && I.sch.kepsek) u.kepsek = I.sch.kepsek; if (Object.keys(u).length) await C('pengaturan').doc('umum').set(u, { merge: true });
    }
    if (st.impS.bio && aman()) {
      const AL = { protestan: 'Kristen', khonghucu: 'Konghucu', budha: 'Buddha', katholik: 'Katolik' }, ag = a => AG.find(x => x.toLowerCase() == String(a || '').toLowerCase()) || AL[String(a || '').toLowerCase()] || '', wkt = firebase.firestore.FieldValue.serverTimestamp();
      await potong(I.rows.filter(r => r.s || r.ke), 20, async r => {
        const v = kolomIsi(r.o); let id = r.s && r.s.id;
        if (!id) { const d = C('siswa').doc(); id = d.id; await d.set({ nama: G.clean(r.o.nama), nis: G.clean(r.o.nis), nisn: G.clean(r.o.nisn), agama: ag(r.o.agama), kelas: r.ke, urut: Date.now() + bn }); bn++ } else await lengkapiNis(r.s, r.o);
        await C('biodata').doc(id).set({ ...v, wkt }, { merge: true }); n++;
      });
    }
    if (n || !I.rows.length) await C('pengaturan').doc('sampul').set({ impor: new Date().toISOString() }, { merge: true });
    rwPut({ j: 'Biodata', ket: 'Ambil data dari aplikasi Cetak Sampul lama: ' + (st.impS.sch && I.sch ? 'identitas sekolah dan logo, ' : '') + n + ' biodata' + (bn ? ', ' + bn + ' siswa baru' : '') });
    st.imp = null; st.bio = {}; st.ld = {}; st.sch = null; T('Selesai: ' + (n ? n + ' biodata siswa tersimpan' : 'identitas sekolah tersimpan') + (bn ? ', ' + bn + ' siswa baru' : ''));
  } catch (e) { er(e) }
  st.impB = 0; R();
}

window.SP = {
  vBio, vSampul, vSekolah, gambar, ubah, tpl, impor, simpanSch, logo, pdf, lama, lamaSimpan, cekAturan, salinAturan,
  lamaBatal() { st.imp = null; R() }, impS(k, v) { st.impS[k] = v }, impK(i, v) { st.imp.rows[i].ke = v },
  tandai(id, on) { if (on) delete st.lepas[id]; else st.lepas[id] = 1; hitung() }, dok(id, on) { st.docs[id] = on; hitung() }, urut(v) { st.urut = v },
  semua(on) { cari().forEach(s => { if (on) delete st.lepas[s.id]; else st.lepas[s.id] = 1 }); $('#spl').innerHTML = daftar(); hitung() }, cari(v) { st.q = v; $('#spl').innerHTML = daftar() },
  lihat(id) { st.pv = id; gambar() }, hal(id) { st.pd = id; R() }, hapus(id) { delete st.bio[id]; return C('biodata').doc(id).delete().catch(() => {}) }, segar() { st.bio = {}; st.ld = {}; st.sch = null; st.aturan = '' }
};
let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (typeof S != 'undefined' && S.v == 'sampul') gambar() }, 150) });
})();
