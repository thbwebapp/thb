# Catatan perubahan · Rapor SD

## v2.3.0 (30 Desember 2026)
**Absensi terisi otomatis dari Presensi dan Jurnal**
- Sakit, ijin, dan alpa terisi sendiri saat wali kelas membuka menu Absensi atau Cetak. Tidak perlu mengunduh dan mengimpor file lagi; cara lama tetap ada.
- Admin menyalakannya satu kali: Kelas & Siswa, bagian Data Sekolah, Hubungkan, lalu Nyalakan.
- Angka yang diubah manual tidak ditimpa dan diberi tanda. Kosongkan kotaknya untuk kembali ke angka otomatis, atau tekan Pakai semua angka Presensi.
- Semester 1 dihitung Juli sampai Desember, semester 2 Januari sampai Juni, menurut tahun ajaran di Pengaturan. Kelas atau semester yang belum punya presensi dan semester yang dikunci tidak diubah.
- Setiap perubahan otomatis tercatat di Riwayat. Kunci sambungannya hanya bisa membaca jumlah kehadiran dan tidak ikut ke file backup.

## v2.2.0 (29 Desember 2026)
**Terhubung dengan Data Sekolah**
- Menu Kelas & Siswa punya bagian Data Sekolah (khusus admin). **Kirim** mengisi Data Sekolah dengan siswa dan guru yang sudah ada di Rapor. **Ambil** menambah dan memperbarui siswa Rapor: nama, NIS, NISN, agama, dan kelas.
- Sebelum disimpan, perubahan ditampilkan dulu. Siswa yang tidak ada di Data Sekolah dibiarkan; tidak ada siswa atau nilai yang dihapus.
- Menu Tambah User bisa mengambil nama guru dan kelasnya dari Data Sekolah. Email tetap diisi, karena Rapor masuk dengan email.

## v2.1.0 (24 Desember 2026)
**Rencana penilaian untuk Mandarin dan Inggris**
- Pelajaran 4 bagian kini bisa memakai rencana penilaian di menu Nilai. Reading, Listening, Writing, dan Speaking masing-masing punya 1 sampai 10 kolom, dengan nama dan tautan capaian sendiri.
- Deskripsi terisi otomatis dari nilai capaian dan tetap bisa diubah manual, sama seperti pelajaran lain.
- Cetakan rapor Inggris/Mandarin tidak berubah: tetap hanya berisi nilai. Rumus nilai akhir juga tetap sama.
- Pelajaran yang belum memakai rencana tetap 10 kolom per bagian. Nilai yang sudah ada tidak bergeser; kolom yang berisi nilai tidak bisa dihapus atau dipindah, dan nilai di luar kolom rencana diberi peringatan.
- Impor nilai dari file memberi tahu bila ada kolom nilai yang tidak dikenali, bukan melewatinya diam-diam.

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
