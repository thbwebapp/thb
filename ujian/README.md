# Ujian THB

Ujian berwaktu di komputer atau HP: simulasi TKA, ulangan, tengah semester, dan akhir semester. Nilai dan analisis soal dihitung otomatis.
Alamat: https://portal.thbschool.com/ujian/

Akun guru, sandi, dan daftar siswa **sama dengan Presensi dan Jurnal** (awalan database `pj_`). Cukup menyiapkan satu kali.

## Menyiapkan
1. **Siswa → Impor**: tempel NIS, Nama, Kelas. Lewati bila sudah diisi di Presensi dan Jurnal.
2. **Kartu ujian siswa**: pilih kelas, tekan **Buat akun**, lalu cetak kartunya. PIN hanya tampil sekali; bila hilang, buat PIN baru.

## Membuat ujian
1. **Buat ujian**, pilih jenis dan kelas.
2. Isi soal: **Ambil dari Bank Soal** (acak merata per topik, atau pilih sendiri), **Tulis soal** (boleh bergambar), **Impor Excel**, atau **Salin dari ujian lain**. Bank Soal berisi kelas 1–6; untuk SMP pakai tiga cara lainnya.
3. **Pengaturan**: waktu buka dan tutup, lama mengerjakan, acak soal dan pilihan, kode ujian, KKTP, kapan nilai dan pembahasan tampil.
4. **Coba kerjakan** untuk memeriksa, lalu **Terbitkan**.

## Saat ujian
- **Pantau**: siapa yang mengerjakan, jumlah jawaban, sisa waktu, dan berapa kali siswa meninggalkan halaman. Guru bisa menambah waktu, mengumpulkan, membuka lagi, atau mengulang dari awal.
- Jawaban tersimpan otomatis. Bila internet putus, jawaban menunggu di perangkat dan dikirim lagi. Bila perangkat mati, siswa masuk di perangkat mana pun lalu menekan **Lanjutkan**. Waktu dihitung oleh server.
- Waktu habis berarti dikumpulkan otomatis, termasuk bila perangkat siswa mati.

## Penilaian
- Pilihan ganda, Benar/Salah, dan isian dinilai otomatis dengan aturan yang sama seperti Kelas Juara. Benar/Salah dihitung benar bila semua pernyataan tepat, atau per pernyataan bila diatur begitu.
- Uraian dinilai guru di **Hasil → Nilai uraian**. Sebelum itu nilainya bertanda bintang (sementara).
- Kunci keliru: **Analisis soal → Kunci**, perbaiki, dan semua nilai dihitung ulang.
- Tingkat: di atas 70% benar = mudah, 30–70% = sedang, di bawah 30% = sulit. Daya beda = rata-rata 27% teratas dikurangi 27% terbawah, minimal 8 peserta.

## Keamanan
Kunci jawaban tidak pernah dikirim ke siswa sebelum nilainya dibuka, dan penilaian berjalan di server. Guru hanya melihat ujiannya sendiri; admin melihat semua. Menghapus ujian yang sudah berisi nilai dan mengulang pekerjaan siswa meminta kata sandi lagi. Semuanya tercatat di log.

**Cadangan** di menu Keamanan hanya memuat daftar siswa dan akun. Simpan nilai lewat **Hasil → Unduh Excel**.

## Mengubah aplikasi
Ubah `spesifikasi.json`, `js/khusus.js`, `js/soal.js`, `js/kerja.js`, `css/khusus.css`, atau `sql/khusus.sql`; naikkan versi dan `CHANGELOG.md`; lalu `sh alat/bangun.sh SKILL`, `aplikasi.py uji .`, dan `MODUL_UJI=~/.cache/modul-uji node alat/uji.mjs SKILL` (`SKILL` = folder skill aplikasi-sekolah). Tabel `siswa` dan bagian BERSAMA di `sql/khusus.sql` harus sama persis dengan yang ada di folder `presensi-jurnal` dan `data-sekolah`.
