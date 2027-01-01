# Model ringkas (v1.0, 1 Januari 2027)

Situs GitHub Pages dibatasi 1 GB, dan model 3D dulu memakai hampir semuanya. Sejak Koleksi Model 3D v1.42.0, **semua GLB di `3Dmodel/models/` disimpan ringkas**: gambar WebP, titik 14 bit, kompresi meshopt. Bentuk tidak disederhanakan dan semua gerakan tetap ada.

## Memakai model di aplikasi

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);   // wajib
```

- Halaman dengan Content-Security-Policy perlu `'wasm-unsafe-eval'` di `script-src`.
- Ukuran model dalam meter ada di `asset.extras.kotak` = `[[x, y, z] terkecil, [x, y, z] terbesar]`. Jangan membaca `min`/`max` titik langsung dari berkas; nilainya bilangan bulat. `Box3.setFromObject` di three.js tetap benar.

## Model baru: kecilkan sebelum disimpan

```
cd 3Dmodel/kode-sumber/ringkas && npm install --no-audit --no-fund     # sekali; node_modules jangan ikut di-commit
node ringkas.mjs /jalur/model.glb                                      # berkasnya sendiri diganti
```

Jalankan paling akhir, sesudah `cek.py`, `cek_tangan.py`, dan foto cek. Alat ini membandingkan gerakan, tulang, segitiga, bahan, dan kotak batas dengan berkas asli serta menjalankan validator. Bila ada yang berbeda, tertulis `TIDAK DIGANTI` dan berkas asli dibiarkan; simpan saja berkas asli itu.

## Membuka di PowerPoint atau Blender

Tombol **Unduh model** di halaman Koleksi Model 3D memberi GLB biasa (`3Dmodel/glb_biasa.js` membukanya di peramban). Berkas asli sebelum diringkas ada di riwayat git, tepat sebelum v1.42.0 (commit `d7d622d`).

Tidak diringkas: `pelajaran/rangka_manusia` (nama tiap tulang dipakai pelajaran), `pelajaran/tabung`, dan berkas di bawah 200 KB.
