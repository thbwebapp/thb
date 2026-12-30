# Data Sekolah

Satu daftar siswa dan guru untuk semua aplikasi sekolah. Data diisi sekali di sini, lalu dikirim otomatis ke aplikasi lain. Setiap orang memakai satu username dan satu PIN (guru: satu kata sandi).
Alamat: https://portal.thbschool.com/data-sekolah/

Akun adminnya **sama dengan Presensi dan Jurnal serta Ujian THB** (awalan database `pj_`).

## Menyiapkan (admin)
1. **Siswa**: di Rapor SD buka **Kelas & Siswa → Data Sekolah → Kirim ke Data Sekolah**. Siswa, NIS, NISN, agama, dan guru beserta kelasnya ikut terkirim. Bisa juga **Siswa → Impor** dari Excel.
2. **Guru**: periksa daftarnya, tambah yang belum ada, lalu cetak kartu untuk yang belum pernah masuk.
3. **Akun lama**: akun yang dulu dibuat langsung di game dicocokkan dengan siswanya. Kemajuannya tetap. Bila keliru, tekan **Lepas** dan akunnya kembali seperti semula.
4. **Kartu akun**: buat dan cetak. PIN hanya tampil sekali. Siswa yang akun lamanya sudah disambungkan tetap memakai username lamanya, dengan PIN baru.

Kerjakan **Akun lama sebelum Kartu akun**, supaya username lama siswa terpakai lagi. Bila terbalik, akun lama tetap bisa disambungkan; usernamenya mengikuti kartu.

## Sehari-hari
- Siswa baru, pindah kelas, atau keluar: ubah di menu **Siswa** saja. Kolom Aktif = Tidak menutup akunnya di semua aplikasi, kemajuannya tetap tersimpan.
- Lupa PIN: **Kartu akun → PIN baru**. Guru juga bisa, untuk kelas yang diajarnya.
- Guru lupa kata sandi: **Guru → Sandi baru**.
- Awal tahun ajaran: **Naik kelas**. Setelah itu tekan **Ambil dari Data Sekolah** di Rapor SD.

## Aplikasi yang tersambung
| Aplikasi | Siswa | Guru | Catatan |
|---|---|---|---|
| Presensi dan Jurnal, Ujian THB | ya | ya | memakai tabel yang sama persis |
| Kelas Juara | kelas 1–6 | kelas 1–6 | siswa di atas kelas 6 dianggap lulus |
| NusaBlok, Penjaga Kode | kelas 1–6 | – | halaman gurunya memakai kode guru |
| Lab Blok, Crush Bot, Tambang Gua | ya | – | halaman gurunya memakai kode guru |
| 3D Fashion | ya | – | akunnya muncul setelah pertama kali menyimpan |
| Satria Nusantara | ya | ya | |
| Request Guru | – | ya | |
| Rapor SD | tombol Kirim dan Ambil | tombol Kirim | login Rapor tetap memakai email (Firebase); absensinya terisi otomatis dari Presensi dan Jurnal |

NusaBlok, Crush Bot, dan Tambang Gua memperlihatkan nama ke pemain lain, jadi yang dikirim nama pendek ("Adelia P.").

## Aturan
- PIN dan kata sandi hanya bisa diganti di tempat yang aturannya sama kuat: Presensi, Ujian, Data Sekolah, Kelas Juara, Satria Nusantara, dan Request Guru. Penggantian di satu tempat berlaku di semuanya.
- Mengubah nama, kelas, atau PIN akun yang tersambung dari aplikasi lain ditolak dengan pesan yang menunjuk ke sini.
- Akun lama yang belum disambungkan tidak pernah diubah. Bila usernamenya bentrok, menu **Aplikasi** melaporkannya.
- Salah PIN 5 kali di game mengunci akun game itu 5, 15, lalu 60 menit, dihitung bersama untuk semua game.
- Data yang disimpan: nama, kelas, NIS, NISN, agama. Agama hanya terlihat oleh admin dan guru kelasnya, dan dipakai Rapor SD serta Kelas Juara untuk pelajaran agama.

## Menyambungkan aplikasi baru
Aplikasi baru sebaiknya langsung memakai awalan `pj_` (tabel `pj_akun` dan `pj_siswa`). Bila harus punya tabel akun sendiri: tambahkan satu baris di `pj_aplikasi()`, isian kolomnya di `pj_kirim_satu()`, dan kolom yang dijaga di blok `do` (semua di `sql/khusus.sql`), lalu tekan **Aplikasi → Kirim ulang semua**.

## Mengubah aplikasi ini
Ubah `spesifikasi.json`, `js/khusus.js`, `css/khusus.css`, atau `sql/khusus.sql`; naikkan versi dan `CHANGELOG.md`; lalu `sh alat/bangun.sh SKILL`, `aplikasi.py uji .`, dan `MODUL_UJI=~/.cache/modul-uji GAME=/jalur/repo/games TAMBAHAN=/jalur/satrianusantara/guru/sql/pasang.sql node alat/uji.mjs SKILL` (`SKILL` = folder skill aplikasi-sekolah). Tabel `siswa` dan bagian BERSAMA di `sql/khusus.sql` harus sama persis dengan yang ada di `presensi-jurnal` dan `ujian`.
