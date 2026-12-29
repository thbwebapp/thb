# Presensi dan Jurnal

Presensi tiap pertemuan dan jurnal mengajar dalam satu halaman, catatan siswa, serta rekap kehadiran yang bisa langsung diimpor ke Rapor SD.
Alamat: https://portal.thbschool.com/presensi-jurnal/

## Mulai (admin, sekali saja)
1. Buka aplikasi, masukkan kode penyiapan, buat akun admin. Admin juga bisa mengajar dan mengisi jurnal.
2. **Siswa → Impor**: tempel kolom NIS, Nama, Kelas dari Excel. Penulisan kelas dirapikan otomatis (`kelas 7 a` menjadi `7A`).
3. **Akun → Akun baru**: buat akun guru dan isi kelas yang diajar. Kosong berarti semua kelas.
4. **Hari libur**: isi libur sekolah supaya jurnal di hari itu tidak ditagih.

## Setiap guru
1. **Jadwal saya**: isi sekali untuk satu semester.
2. **Beranda** menampilkan kelas hari ini. Tekan kelasnya, ubah siswa yang tidak hadir (awalnya semua Hadir), tulis materi, simpan.
3. Pertemuan yang terlewat muncul di **Belum diisi** selama 14 hari.
4. **Jurnal mengajar** dan **Rekap kehadiran** bisa dicetak F4 atau diunduh ke Excel.

## Absensi untuk Rapor
Rekap kehadiran → bentuk **Per hari** → **Unduh untuk Rapor**, lalu impor di menu Absensi aplikasi Rapor. Aturan per hari: hadir di salah satu pertemuan berarti hadir hari itu; bila tidak hadir di semua pertemuan, dipakai urutan Sakit, Izin, Alpa.

## Hak akses
| | Admin | Guru |
|---|---|---|
| Siswa, hari libur | kelola | lihat (siswa: hanya kelasnya) |
| Jadwal, presensi, jurnal | semua guru | miliknya sendiri |
| Rekap kehadiran, catatan siswa | semua kelas | kelas yang diajar |

Akun, sandi, dan daftar siswa dipakai bersama aplikasi **Ujian THB** (awalan database `pj_`). Akun siswa hanya berguna di Ujian THB.

## Mengubah aplikasi
Ubah `spesifikasi.json`, `js/khusus.js`, `css/khusus.css`, atau `sql/khusus.sql`; naikkan versi dan `CHANGELOG.md`; lalu `sh alat/bangun.sh SKILL`, `aplikasi.py uji .`, dan `MODUL_UJI=~/.cache/modul-uji node alat/uji.mjs SKILL` (`SKILL` = folder skill aplikasi-sekolah). Tabel `siswa` dan bagian BERSAMA di `sql/khusus.sql` harus sama persis dengan yang ada di folder `ujian` dan `data-sekolah`.
