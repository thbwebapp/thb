# Rapor SD

Nilai, deskripsi, absensi, ekstrakurikuler, cetak rapor, leger, analisis nilai, biodata siswa, serta cetak sampul dan identitas. Alamat: https://portal.thbschool.com/rapor/

Data disimpan di Firebase, project `raporthb`.

| Berkas | Isi |
|---|---|
| `index.html` | Aplikasi utama |
| `js/sampul.js` | Biodata Siswa, Cetak Sampul, identitas sekolah, ambil data lama |
| `js/pusat.js` | Kirim dan Ambil daftar siswa dan guru dari Data Sekolah |
| `js/hadir.js` | Absensi otomatis dari Presensi dan Jurnal (uji layar: `python3 rapor/alat/uji_absensi.py`) |
| `js/gambar.js` | Bentuk halaman sampul, identitas, dan mutasi |
| `js/sesi.js` | Halaman masuk, batas waktu sesi, kata sandi |
| `firestore.rules` | Aturan keamanan database |
| `sw.js`, `manifest.webmanifest` | Pemasangan sebagai aplikasi dan pemakaian tanpa internet |

## Memasang aturan keamanan (sekali saja)

1. Buka [halaman Rules](https://console.firebase.google.com/project/raporthb/firestore/rules) di Firebase Console.
2. Hapus semua isi lama, tempel seluruh isi `firestore.rules`, lalu klik **Publish**.
3. Tunggu sekitar 1 menit, buka menu **Biodata Siswa**, lalu klik **Cek lagi**.

Bila ada guru yang tidak bisa menyimpan setelahnya, kembalikan isi lama dari daftar riwayat di halaman Rules yang sama.

## Setiap rilis

Naikkan nomor versi di `js/sesi.js` (`VERSI`), `sw.js` (`V`), dan akhiran `?v=` di `index.html` dan `sw.js`, lalu catat di `CHANGELOG.md`.
