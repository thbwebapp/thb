# Ruang Aplikasi THB

Portal aplikasi belajar dan alat guru Sekolah Tunas Harum Bangsa.

**Alamat:** https://portal.thbschool.com/

Pindahan dari `nikokusuma/thb` (Desember 2026), lengkap dengan riwayat perubahannya.

## Isi

| Kelompok | Folder |
|---|---|
| Alat Guru | `request-guru` (permintaan guru yang dikerjakan otomatis), `presensi-jurnal` (presensi, jurnal mengajar, rekap kehadiran untuk Rapor), `bank-soal`, `rapor` (Rapor SD, termasuk cetak sampul), `3Dmodel` (Koleksi Model 3D) |
| Pelajaran | `ujian` (simulasi TKA, ulangan, ujian semester), `kelas-juara`, `lab-blok`, `spasial`, `belajar-3d`, `rantai-makanan`, `unsur-rupa`, `grammar-lab`, `a-atau-an` |
| Mandarin | `urutan-goresan`, `lengkapi-goresan`, `cari-radikal`, `susun-kalimat` |
| Game | `satrianusantara` (pengalih ke Satria Nusantara di satrianusantara.thbschool.com, repo `thbwebapp/satrianusantara`), `nusablok`, `penjaga-kode`, `3D-fashion`, `tebak-vocab` |
| Video | `video-cerita`, `video-faceless` |
| Pendukung | `_inti` (inti keamanan database untuk aplikasi baru), `sampul` (aplikasi Cetak Sampul lama, sudah menyatu dengan `rapor`), `nusablok-apk` (pembungkus Android), `index.html` (portal), `pindah.html` (penerima progres dari alamat lama) |

## Menambah aplikasi

Buat folder baru berisi `index.html`. Menu di portal muncul otomatis. Untuk mengatur nama, ikon, dan warnanya, tambahkan `app.json`:

```json
{"nama":"Nama Aplikasi","ikon":"🎨","warna":"merah","kategori":"Game","deskripsi":"Penjelasan singkat."}
```

## Folder yang saling bergantung

Jangan mengganti nama folder ini tanpa mengubah aplikasi yang memakainya:

- `kelas-juara` dan `ujian` memakai `bank-soal`; `ujian` juga memakai font aksara Jawa di `kelas-juara/assets`
- `presensi-jurnal` dan `ujian` memakai akun dan daftar siswa yang sama (awalan database `pj_`)
- `rantai-makanan` memakai `3Dmodel`
- `cari-radikal` dan `lengkapi-goresan` memakai `urutan-goresan`

## Database

Sebagian besar aplikasi memakai Supabase. `rapor` memakai Firebase (project `raporthb`); aturan keamanannya ada di `rapor/firestore.rules` dan dipasang manual lewat Firebase Console.

## Otomatis

- `.github/workflows/jaga-aktif.yml`: menyentuh database Supabase setiap hari.
- `.github/workflows/nusablok-apk.yml`: membuat `NusaBlok.apk` di halaman Releases.
