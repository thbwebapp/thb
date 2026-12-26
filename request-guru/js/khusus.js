// khusus.js - halaman Request Guru: kirim permintaan, pantau status, unduh hasil, buka aplikasi, dan pengaturan antrean untuk admin.
// File ini tidak pernah ditimpa oleh aplikasi.py. Teks selalu lewat h()/textContent.
export const menu = (akun) => {
  document.documentElement.dataset.peran = akun.peran;
  if (akun.peran === 'admin') return [{ kunci: 'baru', judul: 'Buat permintaan', ikon: 'tambah' }, { kunci: 'semua', judul: 'Semua permintaan', ikon: 'massal' }, { kunci: 'antrean', judul: 'Antrean otomatis', ikon: 'saring' }, { kunci: 'guru', judul: 'Tambah banyak guru', ikon: 'akun' }];
  return akun.peran === 'guru' ? [{ kunci: 'baru', judul: 'Buat permintaan', ikon: 'tambah' }] : [];
};
export const beranda = async (alat) => {
  const { S, h, ikon, judul } = alat; if (!['guru', 'admin'].includes(S.akun.peran)) return [h('p', { kelas: 'panel' }, 'Aplikasi ini hanya untuk guru dan admin.')];
  const [q, isi] = await Promise.all([S.panggil('antrean'), daftarKartu(alat, false)]);
  return [h('a', { kelas: 'tombol utama besar', href: '#/khusus/baru' }, ikon('tambah'), 'Buat permintaan'), keterangan(alat, q), q.izin ? h('a', { kelas: 'panel ajakan', href: '#/khusus/semua' }, `${q.izin} permintaan menunggu izin Anda.`) : null, judul('Permintaan saya'), isi];
};
export function halaman(kunci, alat) {
  return { baru: halamanBaru, semua: halamanSemua, antrean: halamanAntrean, guru: halamanGuru }[kunci]?.(alat) || alat.kosong('Halaman tidak ditemukan.');
}

const JAM = '08.14, 13.14, dan 18.14';
const TANDA = { Menunggu: ['Menunggu', 'c5'], Dikerjakan: ['Sedang dikerjakan', 'c1'], 'Perlu jawaban': ['Perlu jawaban', 'c2'], 'Menunggu izin': ['Menunggu izin admin', 'c4'], Selesai: ['Selesai', 'c0'], 'Tidak bisa dibuat': ['Tidak bisa dibuat', 'c3'], Dibatalkan: ['Dibatalkan', 'c5'] };
const ukuran = (n) => (n >= 1048576 ? (n / 1048576).toFixed(1).replace('.', ',') + ' MB' : Math.max(1, Math.round(n / 1024)) + ' KB');
const keterangan = ({ h }, q) => h('p', { kelas: 'redup' }, q.jatah.jeda ? 'Pengerjaan otomatis sedang dijeda admin.' : `Dikerjakan otomatis setiap hari pukul ${JAM} WIB, paling banyak ${q.jatah.jatah} permintaan per hari. Sekarang ada ${q.menunggu} yang menunggu.`);

// ------------------------------------------------------------------ kartu permintaan
async function daftarKartu(alat, semua) {
  const { S, h, kosong, tombol, jalan } = alat; const w = h('div', { kelas: 'kartu-minta', 'aria-live': 'polite' }), q = { status: '', hal: 1 };
  const muat = async () => {
    const r = await S.panggil('daftar', { p_semua: semua, p_status: q.status || null, p_halaman: q.hal }); const hl = Math.max(1, Math.ceil(r.total / 20));
    w.replaceChildren(...(r.baris.length ? r.baris.map((b) => kartu(alat, b, semua, muat)) : [kosong(q.status ? 'Tidak ada permintaan dengan status ini.' : semua ? 'Belum ada permintaan dari guru.' : 'Belum ada permintaan. Tekan Buat permintaan untuk memulai.')]),
      hl > 1 ? h('div', { kelas: 'halaman' }, tombol('Sebelumnya', () => { q.hal--; jalan(null, muat); }, { jenis: 'polos kecil', mati: q.hal <= 1 }), `${q.hal} / ${hl}`, tombol('Berikutnya', () => { q.hal++; jalan(null, muat); }, { jenis: 'polos kecil', mati: q.hal >= hl })) : '');
  };
  await muat(); const pilih = h('select', { 'aria-label': 'Status', saatChange: () => { q.status = pilih.value; q.hal = 1; jalan(null, muat); } }, h('option', { value: '' }, 'Semua status'), Object.entries(TANDA).map(([k, [t]]) => h('option', { value: k }, t)));
  return h('div', {}, semua ? h('div', { kelas: 'alat' }, pilih) : null, w);
}
function kartu(alat, b, semua, muat) {
  const { S, h, ikon, tombol, pesan, tanya, tgl, jalan } = alat, [teks, warna] = TANDA[b.status]; const adm = S.akun.peran === 'admin'; const hasil = b.berkas.filter((x) => x.arah === 'hasil'), lampiran = b.berkas.filter((x) => x.arah === 'lampiran');
  const kirim = (fungsi, isi) => jalan(null, async () => { const r = await S.panggil(fungsi, { p_id: b.id, ...isi }); pesan(r.pesan || 'Tersimpan.', r.ok ? 'baik' : 'salah'); if (r.ok) await muat(); return r; });
  const info = [semua && b.guru, b.jenis, b.kelas && 'Kelas ' + b.kelas.replace(/^kelas\s*/i, ''), b.mapel].filter(Boolean).join(' · ');
  const waktu = [`Dikirim ${tgl(b.dibuat)}`, b.tenggat && b.status !== 'Selesai' && `dibutuhkan ${tgl(b.tenggat)}`, b.status === 'Selesai' && b.selesai && `selesai ${tgl(b.selesai, true)}`].filter(Boolean).join(' · ');
  const aksi = [];
  if (b.aplikasi && b.status === 'Selesai') aksi.push(h('a', { kelas: 'tombol utama', href: `../${encodeURIComponent(b.aplikasi)}/`, target: '_blank', rel: 'noopener' }, ikon('beranda'), 'Buka aplikasi'));
  hasil.forEach((f, i) => { const t = tombol(`Unduh ${f.nama} (${ukuran(f.ukuran)})`, () => jalan(t, () => unduhBerkas(alat, f)), { jenis: (i === 0 ? 'utama' : '') + ' berkas', ikon: 'unduh' }); aksi.push(t); });
  if (b.status === 'Perlu jawaban') aksi.push(tombol('Jawab', () => tulis(alat, 'Jawab pertanyaan', 'Jawaban Anda', (t) => kirim('balas', { p_teks: t })), { jenis: 'utama', ikon: 'ubah' }));
  if (b.status === 'Selesai' && (b.milik_saya || adm)) aksi.push(tombol('Minta perbaikan', () => tulis(alat, 'Minta perbaikan', 'Apa yang perlu diubah?', (t) => kirim('balas', { p_teks: t })), { ikon: 'ubah' }));
  if (b.status === 'Menunggu izin' && adm) aksi.push(tombol('Izinkan', () => kirim('putuskan', { p_setuju: true }), { jenis: 'utama' }), tombol('Tolak', () => tulis(alat, 'Tolak permintaan', 'Alasan untuk guru', (t) => kirim('putuskan', { p_setuju: false, p_teks: t }))));
  if (b.status === 'Menunggu' && adm && semua) aksi.push(tombol(b.dahulukan ? 'Jangan dahulukan' : 'Dahulukan', () => kirim('dahulukan', { p_ya: !b.dahulukan })));
  if (['Menunggu', 'Perlu jawaban', 'Menunggu izin'].includes(b.status)) aksi.push(tombol('Batalkan', async () => { if (await tanya('Batalkan permintaan?', `"${b.judul}" tidak akan dikerjakan.`, 'Batalkan', true)) kirim('batal'); }, { jenis: 'bahaya polos' }));
  return h('article', { kelas: 'panel minta ' + warna },
    h('div', { kelas: 'minta-kepala' }, h('h2', {}, b.judul), h('span', { kelas: 'cip ' + warna }, teks + (b.posisi ? `, antrean ke-${b.posisi}` : ''))),
    h('p', { kelas: 'redup' }, info), h('p', { kelas: 'redup' }, waktu),
    h('details', {}, h('summary', {}, 'Lihat permintaan'), h('p', { kelas: 'uraian' }, b.uraian), lampiran.length ? h('p', {}, 'Lampiran: ', lampiran.map((f) => (f.ada ? tombol(f.nama, () => jalan(null, () => unduhBerkas(alat, f)), { jenis: 'polos kecil', ikon: 'unduh' }) : h('span', { kelas: 'redup' }, f.nama + ' (sudah dihapus) ')))) : null),
    b.pesan.length ? h('div', { kelas: 'percakapan' }, b.pesan.map((p) => h('div', { kelas: 'ucapan ' + p.dari }, h('strong', {}, p.dari === 'claude' ? 'Claude' : p.nama || 'Guru'), h('small', {}, tgl(p.waktu, true)), h('p', { kelas: 'uraian' }, p.teks)))) : null,
    aksi.length ? h('div', { kelas: 'aksi' }, aksi) : null);
}
function tulis({ h, dialog, tombol, jalan }, judul, label, kirim) {
  const a = h('textarea', { rows: 5, maxlength: 2000, required: true }), f = h('form', { saatSubmit: (e) => { e.preventDefault(); jalan(b, async () => { const r = await kirim(a.value); if (r?.ok) d.tutup(); }); } }, h('label', { kelas: 'isian' }, h('span', {}, label), a));
  const b = tombol('Kirim', () => f.requestSubmit(), { jenis: 'utama' }); const d = dialog(judul, f, [(t) => tombol('Batal', t, { jenis: 'polos' }), b]); a.focus();
}

// ------------------------------------------------------------------ unduhan: file hasil dikunci di GitHub, kuncinya diberikan server hanya kepada pemilik permintaan
const heksa = (s) => Uint8Array.from(s.match(/../g), (x) => parseInt(x, 16));
async function unduhBerkas({ S, unduh }, f) {
  const r = await S.panggil('unduh', { p_id: f.id }); if (!r.ok) throw new Error(r.pesan); const tipe = r.tipe || 'application/octet-stream';
  if (r.isi) return unduh(r.nama, Uint8Array.from(atob(r.isi), (c) => c.charCodeAt(0)), tipe);
  let q; try { q = await fetch(r.alamat, { cache: 'no-store', credentials: 'omit' }); } catch { throw new Error('Internet terputus. Coba lagi.'); }
  if (!q.ok) throw new Error('File sedang disiapkan. Coba lagi beberapa menit lagi.'); const d = new Uint8Array(await q.arrayBuffer());
  try { const k = await crypto.subtle.importKey('raw', heksa(r.kunci), 'AES-GCM', false, ['decrypt']); unduh(r.nama, await crypto.subtle.decrypt({ name: 'AES-GCM', iv: d.slice(0, 12) }, k, d.slice(12)), tipe); } catch { throw new Error('File rusak atau tidak lengkap. Beri tahu admin.'); }
}

// ------------------------------------------------------------------ formulir permintaan
const MAKS = 1.5 * 1048576;
async function siapkan(f) {                       // foto dari HP dikecilkan dulu supaya cepat terkirim
  let b = f, nama = f.name; if (/^image\/(jpeg|png|webp)$/.test(f.type) && f.size > 400000) { try { const g = await createImageBitmap(f), s = Math.min(1, 1800 / Math.max(g.width, g.height)), c = document.createElement('canvas'); c.width = Math.round(g.width * s); c.height = Math.round(g.height * s); const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(g, 0, 0, c.width, c.height); const k = await new Promise((r) => c.toBlob(r, 'image/jpeg', 0.82)); if (k && k.size < f.size) { b = k; nama = nama.replace(/\.\w+$/, '') + '.jpg'; } } catch { /* pakai file asli */ } }
  if (b.size > MAKS) throw new Error(`${f.name} terlalu besar. Maksimal 1,5 MB per file.`);
  const u = await new Promise((r, x) => { const p = new FileReader(); p.onload = () => r(p.result); p.onerror = () => x(new Error(f.name + ' tidak terbaca.')); p.readAsDataURL(b); }); return { p_nama: nama, p_tipe: b.type || f.type, p_isi: u.slice(u.indexOf(',') + 1) };
}
function halamanBaru(alat) {
  const { S, T, h, judul, tombol, pesan, jalan } = alat; const jenis = T.permintaan?.kolom.find((k) => k.nama === 'jenis').isi; const CONTOH = { 'Dokumen / soal / LKPD': 'Contoh: LKPD pecahan senilai, 2 halaman F4, 8 soal bertahap, ada kunci jawaban. Bentuk Word supaya bisa diubah.', Presentasi: 'Contoh: 10 slide siklus air untuk 35 menit, banyak gambar, ada 3 pertanyaan pemantik.', Excel: 'Contoh: rekap nilai ulangan 28 murid, rata-rata dan yang belum tuntas ditandai otomatis (KKTP 75).', 'Gambar / poster': 'Contoh: poster A3 cara mencuci tangan, 6 langkah, warna cerah.', 'Video / audio': 'Contoh: video 1 menit tentang rantai makanan di sawah, ada suara narasi.', 'Aplikasi / game': 'Contoh: game tebak ibu kota provinsi untuk kelas 5, 38 provinsi, ada skor dan 3 tingkat kesulitan.', 'Perubahan aplikasi': 'Tulis nama aplikasinya dan apa yang perlu diubah. Perlu izin admin dulu.', Lainnya: 'Jelaskan apa yang Anda butuhkan dan akan dipakai untuk apa.' };
  const j = h('input', { required: true, maxlength: 120, placeholder: 'Contoh: LKPD pecahan kelas 4' }), js = h('select', { required: true }, h('option', { value: '' }, 'Pilih …'), jenis.map((x) => h('option', { value: x }, x))), kl = h('input', { maxlength: 40, placeholder: 'Contoh: 4A' }), mp = h('input', { maxlength: 60, placeholder: 'Contoh: Matematika' }), tg = h('input', { type: 'date' }), u = h('textarea', { required: true, rows: 7, maxlength: 4000 }), c = h('small', {}, 'Makin jelas isinya (jumlah, ukuran, bentuk file), makin tepat hasilnya.');
  js.addEventListener('change', () => { c.textContent = CONTOH[js.value] || ''; });
  let F = []; const df = h('ul', { kelas: 'lampiran' }), fl = h('input', { type: 'file', multiple: true, accept: '.jpg,.jpeg,.png,.webp,.pdf,.docx,.xlsx,.pptx,.txt,.csv', saatChange: () => { F = [...F, ...fl.files]; fl.value = ''; if (F.length > 3) { F = F.slice(0, 3); pesan('Lampiran maksimal 3 file.', 'salah'); } gambar(); } });
  const gambar = () => df.replaceChildren(...F.map((f, i) => h('li', {}, `${f.name} (${ukuran(f.size)})`, tombol('Hapus', () => { F.splice(i, 1); gambar(); }, { jenis: 'polos kecil' }))));
  const e = h('p', { kelas: 'galat', role: 'alert' }); const kirim = async () => {
    e.textContent = ''; const id = []; for (const [i, f] of F.entries()) { b.lastChild.textContent = `Mengirim lampiran ${i + 1} dari ${F.length} …`; const r = await S.panggil('lampir', await siapkan(f)); if (!r.ok) { e.textContent = `${f.name}: ${r.pesan}`; return; } id.push(r.id); }
    const r = await S.panggil('minta', { p_isi: { judul: j.value, jenis: js.value, kelas: kl.value, mapel: mp.value, uraian: u.value, tenggat: tg.value, lampiran: id } }); if (!r.ok) { e.textContent = r.pesan; return; }
    pesan(r.status === 'Menunggu izin' ? 'Terkirim. Admin akan memeriksanya dulu.' : 'Terkirim dan masuk antrean.', 'baik'); location.hash = '#/';
  };
  const b = h('button', { kelas: 'tombol utama' }, 'Kirim permintaan'); const f = h('form', { kelas: 'panel sedang', saatSubmit: (x) => { x.preventDefault(); jalan(b, kirim).then(() => { b.lastChild.textContent = 'Kirim permintaan'; }); } });
  const isian = (t, i, ...k) => h('label', { kelas: 'isian' }, h('span', {}, t, i.required ? h('i', {}, ' *') : null), i, k);
  f.append(isian('Apa yang dibutuhkan?', j), isian('Jenis', js), h('div', { kelas: 'form-data' }, isian('Kelas', kl), isian('Mata pelajaran', mp), isian('Dibutuhkan tanggal', tg)), isian('Penjelasan', u, c), isian('Lampiran (maksimal 3 file, masing-masing 1,5 MB)', fl), df, h('p', { kelas: 'redup' }, 'Jangan menulis atau melampirkan NIK, alamat, nomor telepon, atau foto murid.'), e, b);
  return [judul('Buat permintaan'), f];
}

// ------------------------------------------------------------------ admin
async function halamanSemua(alat) { const { S, judul } = alat; const [q, isi] = await Promise.all([S.panggil('antrean'), daftarKartu(alat, true)]); return [judul('Semua permintaan'), keterangan(alat, q), isi]; }
async function halamanAntrean(alat) {
  const { S, h, judul, tombol, pesan, tgl, jalan, arah } = alat; const q = await S.panggil('antrean'), J = q.jatah; const i = h('input', { type: 'number', min: 0, max: 100, step: 1, inputmode: 'numeric', required: true, value: J.segar ? J.pemakaian : '' });
  const atur = (isi, t) => async () => { const r = await S.panggil('antrean_atur', { p_isi: isi() }); if (!r.ok) return pesan(r.pesan, 'salah'); pesan(t, 'baik'); arah(); };
  const f = h('form', { kelas: 'panel sedang', saatSubmit: (e) => { e.preventDefault(); jalan(b, atur(() => ({ pemakaian: i.value }), 'Pemakaian disimpan.')); } }); const b = h('button', { kelas: 'tombol utama' }, 'Simpan');
  f.append(h('label', { kelas: 'isian' }, h('span', {}, 'Pemakaian mingguan Claude (%)'), i, h('small', {}, 'Lihat angkanya di aplikasi Claude: Settings → Usage, bagian batas mingguan.')), b, h('p', { kelas: 'redup' }, J.pemakaian_waktu ? `Terakhir diisi ${J.pemakaian}% pada ${tgl(J.pemakaian_waktu, true)}.` + (J.segar ? '' : ' Sudah lewat 3 hari, jadi tidak dipakai lagi.') : 'Belum pernah diisi.'));
  const baris = (a, x, aktif) => h('tr', { kelas: aktif ? 'aktif' : '' }, h('td', {}, a), h('td', {}, x)); const p = J.segar ? J.pemakaian : null;
  return [judul('Antrean otomatis'), h('div', { kelas: 'kotak-kotak' }, h('div', { kelas: 'kotak' }, h('strong', {}, `${J.terpakai} / ${J.jatah}`), h('span', {}, 'dikerjakan hari ini')), h('div', { kelas: 'kotak' }, h('strong', {}, q.menunggu), h('span', {}, 'menunggu')), h('div', { kelas: 'kotak' }, h('strong', { kelas: 'waktu' }, J.terakhir_cek ? tgl(J.terakhir_cek, true) : 'Belum pernah'), h('span', {}, 'antrean terakhir dicek'))),
    h('h2', {}, 'Batas per hari'), f, h('table', { kelas: 'aturan' }, h('tbody', {}, baris('Di bawah 50%', '3 permintaan per hari', p !== null && p < 50), baris('50% sampai 70%', '2 permintaan per hari', p !== null && p >= 50 && p <= 70), baris('Di atas 70%', '1 permintaan per hari', p !== null && p > 70), baris('Belum diisi atau lebih dari 3 hari', '1 permintaan per hari', p === null))),
    h('h2', {}, 'Jeda'), h('p', {}, J.jeda ? 'Pengerjaan otomatis sedang dijeda. Guru tetap bisa mengirim permintaan.' : `Antrean dicek setiap hari pukul ${JAM} WIB.`), tombol(J.jeda ? 'Lanjutkan pengerjaan' : 'Jeda pengerjaan', () => jalan(null, atur(() => ({ jeda: !J.jeda }), J.jeda ? 'Pengerjaan dilanjutkan.' : 'Pengerjaan dijeda.')), { jenis: J.jeda ? 'utama' : '' })];
}
function halamanGuru(alat) {
  const { S, APP, h, judul, tombol, pesan, dialog, denganSandi, daftar, simpanExcel, cetak, jalan, segarkan } = alat; const a = h('textarea', { rows: 10, 'aria-label': 'Nama guru', placeholder: 'Satu nama per baris\nSiti Aminah\nBudi Santoso' });
  const alamat = location.origin + location.pathname; const b = tombol('Buat akun guru', () => jalan(b, async () => {
    const N = a.value.split('\n').map((x) => x.trim()).filter(Boolean).map((nama) => ({ nama })); if (!N.length) return pesan('Tulis nama gurunya dulu.', 'salah'); let H = [];
    const ok = await denganSandi(`Buat ${N.length} akun guru`, async (sandi) => { while (H.length < N.length) { const r = await S.panggil('guru_impor', { p_baris: N.slice(H.length, H.length + 15), p_sandi: sandi }); if (!r.ok) return r; H = H.concat(r.baris); } return { ok: true }; }); if (!ok) return;
    a.value = ''; segarkan(); const K = [['Nama', 'nama'], ['Username', 'username'], ['Kata sandi sementara', 'pin']].map(([t, k]) => ({ judul: t, isi: (x) => x[k] }));
    dialog(`${H.length} akun guru dibuat`, [h('p', {}, 'Cetak atau unduh sekarang. Kata sandi sementara tidak bisa ditampilkan lagi, dan wajib diganti saat guru masuk pertama kali.'), daftar(K, H)], [tombol('Unduh Excel', () => simpanExcel('Akun guru ' + APP.nama, [{ nama: 'Akun guru', kolom: K.map((k) => ({ judul: k.judul })), baris: H.map((x) => K.map((k) => k.isi(x))) }]), { ikon: 'unduh' }), tombol('Cetak kartu', () => cetak('Kartu masuk', '', h('div', { kelas: 'kartu-kartu' }, H.map((x) => h('div', { kelas: 'kartu' }, h('small', {}, APP.sekolah), h('strong', {}, APP.nama), h('p', {}, x.nama), h('p', {}, 'Username: ', h('b', {}, x.username)), h('p', {}, 'Sandi sementara: ', h('b', {}, x.pin)), h('small', {}, alamat)))), { polos: true }), { ikon: 'cetak', jenis: 'utama' })], { lebar: 'lebar' });
  }), { jenis: 'utama' });
  return [judul('Tambah banyak guru'), h('div', { kelas: 'panel sedang' }, h('label', { kelas: 'isian' }, h('span', {}, 'Nama guru, satu per baris'), a), b)];
}
