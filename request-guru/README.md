# Request Guru

Guru menulis kebutuhannya (dokumen, presentasi, Excel, gambar, video, aplikasi). Claude mengecek antrean setiap hari pukul 08.14, 13.14, dan 18.14 WIB, membuatnya, lalu mengisi statusnya. File diunduh dari halaman ini; aplikasi baru muncul di portal.

## Untuk admin
1. Buka aplikasi, masukkan kode penyiapan, buat akun admin.
2. **Tambah banyak guru**: tulis nama guru, satu per baris. Cetak kartunya atau unduh Excel-nya saat itu juga.
3. **Antrean otomatis**: isi pemakaian mingguan Claude. Di bawah 50% = 3 permintaan per hari, 50–70% = 2, di atas 70% = 1. Angka berlaku 3 hari; bila kosong atau kedaluwarsa = 1.
4. **Semua permintaan**: dahulukan, izinkan, tolak, atau batalkan.

## Status
Menunggu → Dikerjakan → Selesai. Selain itu: Perlu jawaban (Claude bertanya), Menunggu izin (perubahan aplikasi yang sudah ada, atau gagal 3 kali), Tidak bisa dibuat, Dibatalkan.

## File hasil
Repo ini publik, jadi file hasil (termasuk kunci jawaban) disimpan terkunci di `hasil/<nomor>/*.bin` (AES-256-GCM). Kuncinya hanya ada di database dan diberikan kepada guru pemilik permintaan serta admin. Lampiran guru dihapus 90 hari setelah permintaan selesai.

## Untuk Claude (lewat `execute_sql`, proyek thb-app)
| Fungsi | Guna |
|---|---|
| `private.rq_ambil()` | ambil satu permintaan; memeriksa jatah harian dan jeda |
| `private.rq_lampiran(id)` | isi lampiran, base64 |
| `node alat/kemas.mjs ID file…` | mengunci file hasil dan mencetak SQL `private.rq_hasil(…)` |
| `private.rq_selesai(id, catatan, folder)` | selesai; `folder` hanya untuk aplikasi |
| `private.rq_tanya(id, teks)`, `rq_minta_izin(id, teks)`, `rq_tolak(id, teks)`, `rq_kembalikan(id, alasan)` | bertanya, minta izin admin, tidak bisa dibuat, gagal teknis |
| `private.rq_jatah()` | jatah dan pemakaian hari ini |

Mengubah aplikasi ini: ubah `spesifikasi.json`, `js/khusus.js`, atau `sql/khusus.sql`, naikkan versi, lalu `sh alat/bangun.sh <folder skill aplikasi-sekolah>` (jangan `aplikasi.py buat` langsung, karena izin memuat file hasil ditambahkan oleh `bangun.sh`).
