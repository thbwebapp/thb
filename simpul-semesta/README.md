# Simpul Semesta

RPG petualangan 3D orisinal Sekolah Tunas Harum Bangsa. Tujuh dunia bertabrakan, tujuh permata harus dimurnikan, dan kisah 54 karakter bertemu di satu simpul.

**Main:** https://portal.thbschool.com/simpul-semesta/

**Aplikasi Android:** https://github.com/thbwebapp/thb/releases/tag/simpul-semesta-apk (proyeknya di `../simpul-semesta-apk`). APK memuat permainan dari alamat di atas, jadi pembaruan game tidak perlu pasang ulang.

## Isi folder

| Bagian | Isi |
|---|---|
| `sumber/` | Kode asli. `data.js` = karakter, senjata, peluang, musuh. `cerita.js` = seluruh naskah. `jagat.js` = bentuk dunia dan peti. |
| `permainan.js` | Hasil rakitan `sumber/`. Jangan diubah langsung. |
| `gambar/` | Potret 54 karakter |
| `model/` | Model musuh yang diringankan. Karakter dimuat dari repo `nikokusuma/model-3d` (https://nikokusuma.github.io/model-3d/models/karakter/) |
| `sql/pasang.sql` | Aturan server dan simpanan akun sekolah (tabel `ss_simpan`, fungsi `ss_main`). Dibuat oleh `alat/buat_sql.mjs` |
| `alat/` | Perakit, pemeriksa naskah, pembuat SQL |

## Mengubah

1. Ubah berkas di `sumber/`, naikkan `VERSI` di `sumber/alat.js`, nomor `?v=` di `index.html`, dan isi `CHANGELOG.md`.
2. `npm install three@0.188 esbuild`, lalu `bash alat/rakit.sh`. Skrip ini juga membuat `sumber/berkas.js`, daftar sidik isi setiap model. Wajib dijalankan setiap kali model di `nikokusuma/model-3d` atau `model/` berubah, karena daftar inilah yang menentukan berkas mana yang diunduh ulang oleh pemain.
3. Naskah: `MODEL_3D=<salinan repo model-3d> node alat/periksa_cerita.mjs` harus LULUS (bawaan: folder `model-3d` di sebelah repo ini).
4. Bila `data.js` berubah: `node alat/buat_sql.mjs`, lalu pasang `sql/pasang.sql` di Supabase THB.

## Patch tanpa unduh ulang APK

- APK hanya pembungkus; permainan selalu dimuat dari portal. Cukup terbitkan versi baru seperti di atas.
- Model disimpan di perangkat (`sumber/gudang.js`, Cache API). Saat `VERSI` naik, layar judul memasang versi baru lalu mengunduh hanya model yang sidiknya berubah.
- APK baru hanya perlu bila `../simpul-semesta-apk` berubah (ikon, izin, pengaturan Android). Naikkan versi di `package.json` dan `capacitor.config.json` di sana serta `APK_TERBARU` di `sumber/alat.js`; pemain dengan aplikasi lama akan melihat tautan unduh.

## Aturan permainan

- Peluang Tenun: SSR 1%, senjata bintang 5 3%, karakter biasa 16%, senjata bintang 4 20%, senjata bintang 3 60%. Tarikan ke-70 tanpa SSR pasti SSR, dihitung bersama untuk karakter dan senjata.
- Pemain baru mendapat 50 tarikan gratis (`TIKET_BARU` di `data.js`, kolom `tiket` di simpanan). Tarikan gratis dipakai sebelum koin.
- Bintang karakter: bintang 2 perlu 1 karakter yang sama, bintang 3 perlu 2, bintang 4 perlu 3, bintang 5 perlu 4.
- Senjata bintang 3 menjadi bintang 4 dengan 3 senjata yang sama. Bintang 4 tidak bisa menjadi bintang 5.
- Peti Kecil 5, Peti Sedang 10, Peti Besar 30 Koin Simpul.
- 2 koin Kelas Juara menjadi 1 Koin Simpul, paling banyak 100 koin Kelas Juara sehari. Akun Kelas Juara tersambung lewat Data Sekolah.
- Tidak ada pembelian dengan uang sungguhan.

Semua hasil Tenun dan hadiah akun sekolah dihitung di server. Mode tamu menyimpan kemajuan di perangkat.
