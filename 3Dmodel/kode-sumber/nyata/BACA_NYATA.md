# Alat pembuat model 3D "nyata" v3.0

Alat ini membuat model 3D yang menyerupai aslinya: tubuh manusia anatomi dengan jari beruas, hewan dengan rangka lengkap, dan benda keras berbahan nyata. Semua dibuat dari kode, langsung bersama rangka dan animasinya. Hasilnya satu berkas GLB biasa tanpa ekstensi wajib, jadi bisa dibuka di halaman web, PowerPoint, dan penampil 3D lain. Sebelum disimpan ke `3Dmodel/models/`, berkas itu dikecilkan dengan `../ringkas/ringkas.mjs` (lihat `../ringkas/BACA_RINGKAS.md`); tombol **Unduh model** di halaman koleksi tetap memberi GLB biasa.

Standar ini menggantikan alat `../halus` (v2.0). Berkas `../halus/halus.py` dan `../halus/bentuk_putar.py` masih dipakai sebagai pustaka kecil di dalamnya, jadi jangan dihapus.

## Menjalankan

```
pip install numpy scipy numba scikit-image pyfqmr xatlas embreex pillow mapbox_earcut playwright
npm install            # three dan gltf-validator, hanya untuk foto cek dan validasi
python3 model/guru.py  # hasil: keluar/guru.glb
python3 cek.py keluar/guru.glb
node ../ringkas/ringkas.mjs keluar/guru.glb   # paling akhir, sesudah semua pemeriksaan
```

Saat menjalankan dua model sekaligus, pakai `NUMBA_NUM_THREADS=1` supaya cepat (sekitar 20-30 detik per orang).

## Isi

| Berkas | Guna |
|---|---|
| `inti.py` | rangka, bahan PBR, penulis GLB (animasi hemat int16) |
| `medan.py` | bentuk dari medan jarak (SDF), marching cubes, keliman, bobot kulit |
| `panggang.py` | membuka UV dan memanggang tekstur warna, normal, dan ORM (bayangan celah, kekasaran, logam) |
| `dasar.py`, `manusia.py` | tubuh manusia segala usia dari `data/manusia_dasar.npz`, 63 tulang, wajah, mata, kuku |
| `rambut.py`, `topi.py` | gaya rambut dan tutup kepala |
| `pakaian.py`, `busana.py` | baju, celana, rok, jas, rompi, celemek, kerudung, sepatu, sabuk, saku, kancing, sarung tangan; `lilit()` untuk syal dan selempang yang tidak tertembus baju, `isi_kerah()` dan `isi_kerah_lipat()` untuk kain di atas kerah, `tepi_leher()` dan `jalur_tengkuk()` untuk lis dan tali yang mengikuti lubang leher, `muka()` untuk titik jalur tepat di permukaan |
| `gerak.py` | pose dengan IK, langkah alami, klip siap pakai |
| `tangan.py` | genggaman otomatis: tiap ruas jari menutup sampai menyentuh alat |
| `benda.py`, `alat.py` | benda keras (bubut, sapuan, ekstrusi, balok, SDF), bahan prosedural, alat kerja |
| `orang_dasar.py` | wajah beragam, kumis dan janggut, motif batik, stetoskop, jam, klip memegang alat |
| `hewan.py` | hewan: tubuh dari rangka, bulu, sisik, mata, dan gerakannya |
| `model/<id>.py` | satu berkas untuk satu model |
| `foto.py`, `view.html` | foto cek dengan pencahayaan yang sama dengan galeri |
| `cek.py` | validator Khronos, lompatan gerak, dan kelim klip berulang |
| `cek_tangan.py` | pemeriksa pergelangan tangan pada setiap klip dan arah telapak saat melambai (untuk model v3 dan v2) |

## Contoh paling pendek

```python
from orang_dasar import *
o = Orang('Guru', 1.60, 0, kulit='#c08e68', detail=wajah(111)); rambut(o, 'sanggul'); o.B = B = Busana(o); k = B.k
rk = rok(o, '#4a3226', y_hem=.10); atasan(o, '#22356b', lapis=[rk], lengan=1.9); sepatu(o, 'datar', '#2a1c16'); o.rakit()
g = Tangan(o); G = pakai(g, 'kanan', 'penunjuk', tongkat_tunjuk()); g.diam(4., jari_kanan=G); g.jalan(); simpan(o, 'guru', 'Guru')
```

## Aturan mutu

- Nama klip dan alamat berkas model lama tidak boleh berubah; game memakainya.
- Menghadap +Z, berdiri di y = 0, 1 satuan = 1 meter, kanan = -X.
- Benda di tangan dipasang lewat `pakai()` supaya jari benar-benar menyentuhnya. Alat yang dipegang dua tangan: daftarkan genggaman kedua dengan `g.alat('kiri', ..., [], bentuk)`.
- **Pergelangan tangan tidak boleh bengkok** (permintaan pengguna 25 Desember 2026). `python3 cek_tangan.py keluar/<id>.glb` harus menulis "pergelangan ok" sebelum model dikirim. Aturannya di bagian "Pergelangan tangan".
- **Melambai: telapak menghadap depan, tangan kosong** (permintaan pengguna 25 Desember 2026). Aturannya di bagian "Melambai".
- `cek.py` harus: galat 0, gerak ok. Lalu lihat fotonya dari depan, dekat, dan pada tiap klip.
- Tubuh selalu berpakaian. Kulit di bawah pakaian dibuang dari jala.
- Tanpa merek, lambang resmi, atau tokoh terkenal.

## Pakaian berlapis

`o.rakit()` menjalankan `rapikan_lapis()`: baju di bawah jas/rompi/kerudung, celana di bawah baju, kaus kaki di bawah sepatu, dan kulit di bawah pakaian ditekan sedikit supaya tidak saling menembus saat bergerak. Agar bekerja, sebut lapisan di bawahnya: `jas(o, ..., lapis=[baju, celana])`. Kepala, wajah, dan tangan tidak pernah diubah. Rambut di balik topi ditekan otomatis oleh `pangkas_rambut()`. Setelah mengubah alat ini, bangun ulang dan foto SEMUA model orang (termasuk astronaut), bukan hanya model yang sedang dikerjakan.

## Pergelangan tangan

`gerak.py` (`Gerak._luwes`) menjaga pergelangan secara otomatis pada setiap `tangan_kanan`/`tangan_kiri`: letak alat tetap di `di`, sedangkan siku berputar dan arah tangan mengalah secukupnya supaya tangan tetap segaris dengan lengan bawah. Batas nyaman: 22° ke telapak, 28° ke punggung tangan, 9° ke sisi ibu jari, 17° ke sisi kelingking, telapak ke bawah 74° dan ke atas 82°.

- Pilih `telapak`, `jari`, dan `y` alat yang masuk akal untuk letak tangannya: **lengan bawah menunjuk ke alat**, `jari` kira-kira searah siku ke tangan. Kalau alat berakhir miring dari yang diminta, pindahkan `di` atau `siku`, jangan paksa pergelangannya.
- `kaku=2` atau lebih pada `ik_alat(...)` mempertahankan arah alat (nampan, palet, papan jepit tetap datar); siku yang menyesuaikan.
- `longgar=dict(punggung=95)` hanya untuk tangan yang menumpu badan (merangkak, mendorong), tidak pernah untuk memegang alat.
- `g.riwayat` mencatat koreksi tiap pose. Koreksi arah tangan di atas 40° berarti pose yang diminta tidak wajar; tulis ulang posenya.

## Melambai

Lambaian yang benar: telapak terbuka menghadap **depan** (+Z, ke arah penonton), jari ke atas setinggi wajah, siku di samping badan sedikit di bawah bahu, lengan bawah berayun kiri-kanan di siku, dan pergelangan menyusul lembut. `cek_tangan.py` memeriksanya pada klip `Lambai` dan `Melambai`.

- Tangan kosong: `g.lambai(2.6, sisi='kanan', dasar=P0)`. Jangan menulis pose melambai sendiri.
- Tangan yang melambai tidak boleh memegang alat. Pilih tangan yang kosong. Bila kedua tangan terisi, titipkan dulu alatnya: pasang dengan `pakai(..., lepas=True)`, tentukan tempatnya dengan `g.titip(...)` (di alat lain) atau `g.titip_saku(...)` (saku dada), lalu `lambai_titip(g, alat, sisi, P0, K)`. Contoh: `koki.py` (spatula ke wajan), `guru.py` (penunjuk ke buku), `dokter.py` dan `perawat.py` (pena dan termometer ke saku). `nelayan.py` menaruh ember di lantai dengan `g.kunci_lambai`.
- Robot (`robot.py`): `P['lambai_kanan'] = dict(e=.., x=.., w=..)`, contoh `botika.py`.

## Sumber data

`data/manusia_dasar.npz` diolah dari data dasar MakeHuman / MPFB2 (bentuk tubuh, rangka, dan ukuran wajah) yang berlisensi CC0 1.0 (domain publik). Teks lisensinya ada di `data/LISENSI_CC0.txt`. Data lain dibuat sendiri dengan kode di folder ini.
