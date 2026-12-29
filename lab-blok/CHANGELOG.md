# Catatan perubahan · Lab Blok

## v1.1.0 (29 Desember 2026)
- Akun siswa dan guru bisa berasal dari Data Sekolah: username dan PIN 6 angka yang sama dengan Ujian THB dan Kelas Juara. Akun buatan sendiri tetap memakai PIN 4 angka.
- PIN lama yang sudah diganti ditolak dengan pesan yang jelas dan tidak dihitung sebagai salah PIN. Pada akun sekolah, salah PIN berulang mengunci makin lama (5, 15, 60 menit).

## v1.0.0 (19 Desember 2026)
- Aplikasi baru **Lab Blok**: belajar pemrograman visual blok ala Scratch dengan robot Bito.
- 80+ blok berbahasa Indonesia dalam 11 kategori (Peristiwa, Gerakan, Tampilan, Suara, Pena, Kontrol, Indra, Operator, Variabel, Daftar, Blok Saya), tampilan blok bergaya Scratch (Blockly renderer zelos).
- Mesin penjalan seperti Scratch: banyak skrip berjalan bersamaan, 30 bingkai per detik, pemicu bendera/tombol/klik/pesan, tanya–jawab, pena, kostum, suara & nada.
- 4 paket kurikulum: Dasar (7 pelajaran), Menengah (7), Akhir (6), Detektif Bug (8) — masing-masing dengan materi, contoh blok, cek pemahaman, dan petunjuk bertahap.
- 12 Misi Uji penguasaan (3 per paket) dengan kasus uji tersembunyi; paket berikutnya terbuka setelah paket sebelumnya dikuasai.
- Alat debugging: kecepatan lambat dengan sorotan blok, langkah demi langkah, pengamat variabel/daftar, peringatan blok lepas, “Tonton tes ini” untuk kasus yang gagal.
- Akun siswa (username + PIN) di Supabase: progres bintang, percobaan, tanggal lulus, dan kode terakhir per misi; antrean simpan saat koneksi putus.
- Catatan Progres untuk siswa, Proyek Bebas, Mode Coba tanpa akun.
- Panel Guru: rekap per kelas, rincian per siswa, lihat kode siswa, atur ulang PIN, hapus akun, buka/tutup pendaftaran, buka semua paket, unduh CSV.
- Tampilan responsif untuk komputer, tablet, dan HP.
