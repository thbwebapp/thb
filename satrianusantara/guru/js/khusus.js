// khusus.js - halaman Kemajuan murid. File ini tidak ditimpa oleh aplikasi.py.
const MISI = { u: 9, s: 6 };
const waktu = (t) => (t ? new Date(t).toLocaleString('id-ID', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : 'Belum bermain');
const hitung = (m, h) => (m || []).filter((x) => x[0] === h).length;
export const menu = (akun) => (akun.peran === 'murid' ? [] : [{ kunci: 'maju', judul: 'Kemajuan murid', ikon: 'laporan' }]);
export async function halaman(kunci, alat) {
  const { S, h, judul, daftar, kosong, tombol, simpanExcel } = alat; const r = await S.panggil('kemajuan'); const semua = r.baris || []; const kelas = [...new Set(semua.map((b) => b.kelas).filter(Boolean))].sort();
  const kolom = [{ judul: 'Nama', isi: (b) => b.nama }, { judul: 'Kelas', isi: (b) => b.kelas || '-' }, { judul: 'Tingkat', isi: (b) => b.tingkat || '-' }, { judul: 'Misi cerita', isi: (b) => `${hitung(b.misi, 'u')} dari ${MISI.u}` }, { judul: 'Misi sampingan', isi: (b) => `${hitung(b.misi, 's')} dari ${MISI.s}` }, { judul: 'Catatan sejarah', isi: (b) => b.catatan || 0 }, { judul: 'Aksara', isi: (b) => b.aksara || 0 }, { judul: 'Lama main', isi: (b) => (b.menit ? b.menit + ' menit' : '-') }, { judul: 'Terakhir', isi: (b) => waktu(b.terakhir) }];
  const tempat = h('div'), pilih = h('select', { 'aria-label': 'Kelas', saatChange: () => isi() }, h('option', { value: '' }, 'Semua kelas'), kelas.map((k) => h('option', { value: k }, k))), saring = () => semua.filter((b) => !pilih.value || b.kelas === pilih.value);
  const isi = () => { const b = saring(); tempat.replaceChildren(b.length ? daftar(kolom, b) : kosong('Belum ada akun murid. Buat di menu Akun.')); };
  const excel = () => simpanExcel('Kemajuan Satria Nusantara', [{ nama: 'Kemajuan', kolom: kolom.map((k) => ({ judul: k.judul })), baris: saring().map((b) => kolom.map((k) => String(k.isi(b)))) }]);
  isi(); return [judul('Kemajuan murid', tombol('Unduh Excel', excel)), h('div', { kelas: 'alat' }, h('label', { kelas: 'isian baris' }, h('span', {}, 'Kelas'), pilih)), tempat];
}
export const beranda = ({ S, h }) => [h('div', { kelas: 'panel' }, h('p', {}, S.akun.peran === 'murid' ? 'Halaman ini untuk guru. Petualanganmu ada di sini:' : 'Murid bermain di halaman game dengan username dan PIN yang sama:'), h('p', {}, h('a', { href: '../' }, 'Buka Satria Nusantara')))];
export const sebelumSimpan = () => undefined;
