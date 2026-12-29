// kerja.js - halaman siswa mengerjakan ujian: waktu menurut server, jawaban tersimpan otomatis, dan antrean bila internet putus.
import { tampilSoal, bacaan, lengkap, terisi } from './soal.js';
const mmss = (d) => { const j = Math.floor(d / 3600), m = Math.floor((d % 3600) / 60), s = Math.floor(d % 60); return (j ? j + ':' : '') + String(m).padStart(2, '0') + ':' + String(s).padStart(2, '0'); };
let henti = null; export const hentikan = () => { henti?.(); henti = null; };
// data: hasil ku_mulai. o.coba = pratinjau guru (tidak menghubungi server)
export function kerjakan(alat, id, data, o = {}) {
  hentikan(); const { S, h, tombol, pesan, dialog, ikon } = alat; const N = data.soal, kunciAntre = 'uji_antre_' + id; let antre = {}; if (!o.coba) try { antre = JSON.parse(sessionStorage.getItem(kunciAntre) || '{}'); } catch { antre = {}; }
  const J = { ...data.jawaban, ...antre }, ragu = new Set((data.ragu || []).map(Number)); let kini = Math.max(0, N.findIndex((s) => !lengkap(s, J[s.id]))), akhir = Date.now() + data.sisa * 1000, sibuk = false, jeda = null, pindah = 0, usai = false, ulang = false, ingat5 = data.sisa <= 300; if (kini < 0) kini = 0;
  const wadah = h('div', { kelas: 'kerja', gaya: { '--huruf': '1.0625rem' } }), jam = h('strong', { kelas: 'jam', role: 'timer' }), status = h('span', { kelas: 'status', 'aria-live': 'polite' }), isi = h('div', { kelas: 'kerja-isi' }), petak = h('div', { kelas: 'petak' }), kaki = h('div', { kelas: 'kerja-kaki' }); let huruf = 1.0625;
  const tulis = () => { if (!o.coba) try { sessionStorage.setItem(kunciAntre, JSON.stringify(antre)); } catch {} };
  const tampilStatus = () => { const n = Object.keys(antre).length; status.className = 'status' + (ulang ? ' putus' : ''); status.textContent = o.coba ? 'Pratinjau' : ulang ? 'Belum terkirim, mencoba lagi …' : n || sibuk ? 'Menyimpan …' : 'Tersimpan'; };
  async function kirim(kumpul = false) {
    if (o.coba || usai) return null; if (sibuk) { if (!kumpul) return null; while (sibuk) await new Promise((r) => setTimeout(r, 200)); if (usai) return null; }
    sibuk = true; tampilStatus(); const p = { ...antre }, pd = pindah; clearTimeout(jeda);
    try { const r = await S.panggil('ku_jawab', { p_id: id, p_isi: p, p_ragu: [...ragu], p_pindah: pd, p_kumpul: kumpul }); for (const k in p) if (antre[k] === p[k]) delete antre[k]; pindah -= pd; tulis(); ulang = false; const a = Date.now() + r.sisa * 1000; if (Math.abs(a - akhir) > 1500) akhir = a; if (r.selesai) selesai(r); return r; }
    catch (e) { ulang = true; if (S.akun) { clearTimeout(jeda); jeda = setTimeout(() => kirim(), 5000); } return null; }
    finally { sibuk = false; tampilStatus(); if (!ulang && !usai && Object.keys(antre).length) jeda = setTimeout(() => kirim(), 300); }
  }
  const jawab = (s, v, cepat) => { J[s.id] = v; if (!o.coba) { antre[s.id] = v; tulis(); clearTimeout(jeda); jeda = setTimeout(() => kirim(), cepat ? 500 : 1500); } gambarPetak(); tampilStatus(); };
  const ke = (i) => { kini = Math.min(N.length - 1, Math.max(0, i)); gambarSoal(); };
  function gambarPetak() { petak.replaceChildren(...N.map((s, i) => h('button', { type: 'button', kelas: (i === kini ? 'kini ' : '') + (ragu.has(s.id) ? 'ragu' : lengkap(s, J[s.id]) ? 'isi' : terisi(J[s.id]) ? 'separuh' : ''), 'aria-label': `Soal ${i + 1}${ragu.has(s.id) ? ', ragu-ragu' : lengkap(s, J[s.id]) ? ', sudah dijawab' : ', belum lengkap'}`, 'aria-current': i === kini ? 'true' : null, saatClick: () => { ke(i); document.querySelector('dialog.nomor')?.close(); } }, i + 1))); }
  function gambarSoal() {
    const s = N[kini], b = bacaan(s); const c = h('input', { type: 'checkbox', checked: ragu.has(s.id), saatChange: () => { c.checked ? ragu.add(s.id) : ragu.delete(s.id); gambarPetak(); clearTimeout(jeda); jeda = setTimeout(() => kirim(), 800); } });
    isi.className = 'kerja-isi' + (b ? ' dua' : ''); isi.replaceChildren(...[b, h('section', { kelas: 'lembar', 'aria-label': `Soal ${kini + 1}` }, h('div', { kelas: 'no-soal' }, h('span', {}, `Soal ${kini + 1}`, h('small', {}, ` dari ${N.length}`))), tampilSoal(s, { jawaban: J[s.id], saat: (v) => jawab(s, v, s.jenis === 'pg' || s.jenis === 'bs') }))].filter(Boolean));
    kaki.replaceChildren(tombol('Sebelumnya', () => ke(kini - 1), { mati: kini === 0 }), h('label', { kelas: 'ragu-pilih' }, c, 'Ragu-ragu'), kini === N.length - 1 ? tombol('Selesai', tanyaSelesai, { jenis: 'utama' }) : tombol('Berikutnya', () => ke(kini + 1), { jenis: 'utama' })); gambarPetak(); isi.scrollTop = 0; scrollTo(0, 0);
  }
  function tanyaSelesai() {
    const k = N.map((s, i) => [s, i + 1]).filter(([s]) => !lengkap(s, J[s.id])).map(([, i]) => i), r = N.map((s, i) => [s, i + 1]).filter(([s]) => ragu.has(s.id)).map(([, i]) => i);
    dialog('Kumpulkan jawaban?', [k.length ? h('p', { kelas: 'galat' }, `Belum lengkap: nomor ${k.join(', ')}.`) : h('p', {}, 'Semua soal sudah dijawab.'), r.length ? h('p', {}, `Masih ragu-ragu: nomor ${r.join(', ')}.`) : null, h('p', { kelas: 'redup' }, 'Setelah dikumpulkan, jawaban tidak bisa diubah lagi.')], [(t) => tombol('Periksa lagi', () => { t(); if (k.length) ke(k[0] - 1); }, { jenis: 'polos' }), (t) => tombol('Kumpulkan', () => { t(); kumpulkan(); }, { jenis: 'utama' })]);
  }
  let mengumpulkan = false; async function kumpulkan(habis) {
    if (mengumpulkan || usai) return; if (o.coba) { usai = true; hentikan(); return o.selesai(J); } mengumpulkan = true; const t = h('p', {}, 'Mengirim jawaban. Jangan tutup halaman ini.'); const d = dialog(habis ? 'Waktu habis' : 'Mengumpulkan', t, [], { wajib: true });
    for (let i = 0; !usai && S.akun; i++) { const r = await kirim(true); if (r) break; t.textContent = 'Internet terputus. Jawabanmu masih ada di perangkat ini dan dikirim lagi otomatis. Jangan tutup halaman ini.'; await new Promise((x) => setTimeout(x, 3000)); } d.tutup(); mengumpulkan = false;
  }
  function selesai(r) { if (usai) return; usai = true; hentikan(); try { sessionStorage.removeItem(kunciAntre); } catch {} if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); document.querySelectorAll('dialog').forEach((d) => d.remove()); o.selesai(r); }
  const detik = () => { const d = Math.max(0, (akhir - Date.now()) / 1000); jam.textContent = mmss(d); jam.classList.toggle('mepet', d <= 300); if (d <= 300 && !ingat5) { ingat5 = true; pesan('Waktu tinggal 5 menit.', 'salah'); } if (d <= 0) kumpulkan(true); };
  const tik = setInterval(detik, 500), denyut = setInterval(() => kirim(), 45000);
  const tampak = () => { if (o.coba || usai) return; if (document.hidden) { pindah++; } else { pesan('Kamu tadi meninggalkan halaman ujian. Guru bisa melihat catatannya.', 'salah'); kirim(); } }; document.addEventListener('visibilitychange', tampak);
  const jaga = (e) => { if (!usai && !o.coba && Object.keys(antre).length) { e.preventDefault(); e.returnValue = ''; } }; addEventListener('beforeunload', jaga); const nyala = () => { ulang && kirim(); }; addEventListener('online', nyala);
  henti = () => { clearInterval(tik); clearInterval(denyut); clearTimeout(jeda); document.removeEventListener('visibilitychange', tampak); removeEventListener('beforeunload', jaga); removeEventListener('online', nyala); };
  const besar = (n) => { huruf = Math.min(1.6, Math.max(0.9, huruf + n)); wadah.style.setProperty('--huruf', huruf + 'rem'); };
  const ket = () => h('p', { kelas: 'ket-petak' }, h('i', { kelas: 'isi' }), 'dijawab', h('i', { kelas: 'ragu' }), 'ragu-ragu', h('i', {}), 'belum');
  const nomor = () => { const p = petak.cloneNode(false); p.replaceChildren(...[...petak.children].map((x, i) => { const y = x.cloneNode(true); y.addEventListener('click', () => { ke(i); d.tutup(); }); return y; })); const d = dialog('Daftar soal', [p, ket()], [(t) => tombol('Selesai ujian', () => { t(); tanyaSelesai(); }, { jenis: 'utama' })]); };
  wadah.append(h('header', { kelas: 'kerja-atas' }, h('div', { kelas: 'kerja-judul' }, h('strong', {}, data.ujian.judul), status), h('div', { kelas: 'kerja-alat' }, h('button', { type: 'button', 'aria-label': 'Perkecil huruf', saatClick: () => besar(-0.12) }, 'A−'), h('button', { type: 'button', 'aria-label': 'Perbesar huruf', saatClick: () => besar(0.12) }, 'A+'), h('button', { type: 'button', kelas: 'hp', 'aria-label': 'Daftar soal', saatClick: nomor }, ikon('massal'))), jam, o.coba ? tombol('Tutup', () => { usai = true; hentikan(); o.selesai(null); }, { jenis: 'kecil' }) : null),
    h('div', { kelas: 'kerja-badan' }, h('div', { kelas: 'kerja-utama' }, isi, kaki), h('aside', { kelas: 'kerja-sisi' }, h('h2', {}, 'Daftar soal'), petak, ket(), tombol('Selesai ujian', tanyaSelesai, { jenis: 'lebar' }))));
  gambarSoal(); detik(); tampilStatus(); if (Object.keys(antre).length) kirim(); return wadah;
}
