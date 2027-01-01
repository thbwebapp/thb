# Ruang Aplikasi THB

Portal aplikasi belajar dan alat guru Sekolah Tunas Harum Bangsa.

**Alamat:** https://portal.thbschool.com/

Pindahan dari `nikokusuma/thb` (Desember 2026), lengkap dengan riwayat perubahannya.

## Isi

| Kelompok | Folder |
|---|---|
| Alat Guru | `data-sekolah` (daftar siswa dan guru untuk semua aplikasi), `request-guru` (permintaan guru yang dikerjakan otomatis), `presensi-jurnal` (presensi, jurnal mengajar, rekap kehadiran untuk Rapor), `bank-soal`, `rapor` (Rapor SD, termasuk cetak sampul), `3Dmodel` (pengalih ke Koleksi Model 3D di repo `nikokusuma/model-3d`) |
| Pelajaran | `ujian` (simulasi TKA, ulangan, ujian semester), `kelas-juara`, `lab-blok`, `spasial`, `belajar-3d`, `rantai-makanan`, `unsur-rupa`, `grammar-lab`, `a-atau-an` |
| Mandarin | `urutan-goresan`, `lengkapi-goresan`, `cari-radikal`, `susun-kalimat` |
| Game | `satrianusantara` (pengalih ke Satria Nusantara di satrianusantara.thbschool.com, repo `thbwebapp/satrianusantara`), `simpul-semesta` (RPG 3D dengan karakter dari repo `nikokusuma/model-3d`), `nusablok`, `penjaga-kode`, `3D-fashion`, `tebak-vocab` |
| Video | `video-cerita`, `video-faceless` |
| Pendukung | `_inti` (inti keamanan database untuk aplikasi baru), `sampul` (aplikasi Cetak Sampul lama, sudah menyatu dengan `rapor`), `nusablok-apk` dan `simpul-semesta-apk` (pembungkus Android), `index.html` (portal), `pindah.html` (penerima progres dari alamat lama) |

## Menambah aplikasi

Buat folder baru berisi `index.html`. Menu di portal muncul otomatis. Untuk mengatur nama, ikon, dan warnanya, tambahkan `app.json`:

```json
{"nama":"Nama Aplikasi","ikon":"🎨","warna":"merah","kategori":"Game","deskripsi":"Penjelasan singkat."}
```

Pilihan `warna`: merah, biru, kuning, hijau, ungu, oranye, toska, merah muda, cokelat, abu, atau kode seperti `#6a4bd0`.

## Folder yang saling bergantung

Jangan mengganti nama folder ini tanpa mengubah aplikasi yang memakainya:

- `kelas-juara` dan `ujian` memakai `bank-soal`; `ujian` juga memakai font aksara Jawa di `kelas-juara/assets`
- `data-sekolah`, `presensi-jurnal`, dan `ujian` memakai akun dan daftar siswa yang sama (awalan database `pj_`)
- `data-sekolah` mengirim akun ke `kelas-juara`, `nusablok`, `penjaga-kode`, `lab-blok`, `3D-fashion`, `request-guru`, Satria Nusantara, serta Crush Bot dan Tambang Gua (repo `nikokusuma/games`); `rapor` terhubung lewat tombol di menu Kelas & Siswa
- `rantai-makanan` dan `simpul-semesta` memuat model dari repo `nikokusuma/model-3d` (https://nikokusuma.github.io/model-3d/, berkas di `models/<kategori>/`; jangan mengganti nama atau menghapusnya). Semua GLB di sana disimpan ringkas (meshopt), jadi aplikasi wajib memakai `GLTFLoader().setMeshoptDecoder(MeshoptDecoder)`; petunjuk: `kode-sumber/ringkas/BACA_RINGKAS.md` di repo itu. Folder `3Dmodel` di sini hanya halaman pengalih; model lama ada di riwayat git sebelum 3Dmodel v1.10.1
- `simpul-semesta` memakai akun `pj_` dan koin `kelas-juara` (awalan database `ss_`)
- `cari-radikal` dan `lengkapi-goresan` memakai `urutan-goresan`

## Database

Siswa dan guru hanya diisi di `data-sekolah`. Aplikasi baru yang memerlukan akun sebaiknya memakai tabel `pj_siswa` dan `pj_akun` langsung, bukan membuat daftar siswa sendiri. Cara menyambungkannya ada di `data-sekolah/README.md`.

Sebagian besar aplikasi memakai Supabase. `rapor` memakai Firebase (project `raporthb`); aturan keamanannya ada di `rapor/firestore.rules` dan dipasang manual lewat Firebase Console.

## Otomatis

- `.github/workflows/jaga-aktif.yml`: menyentuh database Supabase setiap hari.
- `.github/workflows/nusablok-apk.yml`: membuat `NusaBlok.apk` di halaman Releases.
- `.github/workflows/simpul-semesta-apk.yml`: membuat `SimpulSemesta.apk` di halaman Releases.
