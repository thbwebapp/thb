# Catatan perubahan · Rapor SD

## v2.0.0 (24 Desember 2026)
Aplikasi Rapor pindah ke Portal THB dan menyatu dengan aplikasi Cetak Sampul. Dasarnya versi terakhir di repo `games/raporthb` (23 Desember 2026, Tahap 2 bagian 5). Database tetap sama, jadi nilai, siswa, dan akun guru tidak perlu diisi ulang.

**Sampul menyatu dengan rapor**
- Menu baru **Cetak Sampul**: sampul, identitas sekolah, identitas peserta didik (foto 3x4), dan mutasi, dalam PDF F4. Bentuk halamannya sama dengan aplikasi Cetak Sampul.
- Menu baru **Biodata Siswa** per kelas: data diri, orang tua, wali, dan mutasi. Bisa diisi satu per satu atau diimpor dari Excel. Nama, NIS, NISN, dan agama memakai daftar siswa yang sudah ada.
- **Ambil data dari aplikasi Cetak Sampul lama** (admin): identitas sekolah, logo, dan biodata disalin dan dicocokkan lewat NISN, NIS, lalu nama.
- Identitas sekolah dan logo sampul diatur di menu Pengaturan.
- Admin, Kepala Sekolah (hanya lihat), dan wali kelas (kelasnya sendiri) bisa membuka kedua menu ini.
- Backup lengkap dan restore ikut menyimpan biodata, identitas sekolah, dan logo.

**Keamanan**
- `firestore.rules` baru: akun yang belum diberi hak tidak bisa membaca data apa pun, hak akses hanya diubah admin, biodata hanya untuk admin, Kepala Sekolah, dan wali kelasnya, riwayat tidak bisa diubah atau dihapus. Biodata baru bisa disimpan setelah aturan ini dipasang di Firebase Console.
- Keluar otomatis setelah 30 menit tanpa aktivitas (dengan peringatan 1 menit) dan paling lama 8 jam. Perubahan yang belum terkirim ditunggu dulu.
- Kata sandi baru minimal 15 karakter dan tidak mudah ditebak. Setiap pengguna bisa menggantinya lewat tombol Kata sandi; sandi lama yang lemah diberi saran ganti.
- Masuk, keluar, dan ganti kata sandi tercatat di Riwayat. Riwayat biodata hanya mencatat nama kolom, bukan isinya.

## Sebelum v2.0.0
Riwayat lengkap ada di repo `nikokusuma/games`, folder `raporthb`.
