# Kaizen v1.1: kode sumber

Pendekar bela diri orisinal bergaya anime. Dibuat dengan Blender sebagai modul Python (`pip install bpy`), numpy, scipy, opencv, dan Pillow.

Anatomi dasar memakai data CC0 dari MakeHuman/MPFB (`github.com/makehumancommunity/mpfb2`, folder `src/mpfb/data`). Wajah, rambut, pakaian, aksesori, rig tambahan, dan gerakannya dibuat oleh kode di folder ini.

Skrip memakai jalur tetap: folder kerja `/home/claude/kaizen` (dengan subfolder `tekstur`, `hasil`, `cek`) dan data MPFB di `/home/claude/unduh/mpfb2` (lihat `dasar.py`).

| Urutan | Isi |
|---|---|
| `s2.py` | celana dan tunik (simulasi kain), ekor tunik |
| `s3.py` | kerah, lis emas, sabuk, simpul |
| `s4.py` | pelindung pergelangan, sepatu, mata, alis, rambut (`rambut.py`) |
| `s5.py`, `s6.py` | UV, tekstur PBR, bayangan celah (AO) |
| `s7.py` | 68 tulang, bobot, 17 morph wajah |
| `s8.py` | 11 klip dari `gerak.py` |
| `s9.py`, `s10.py` | ekspor GLB; `s9.py --ringan` untuk versi ringan; `s10.py` menambah kedip dan gerak mulut |
| `s11.py`, `akhir.py` | berkas .blend dan render studio |

Jalankan `cek_pergelangan.py kaizen.glb` setelah mengubah gerakan; hasilnya harus `pergelangan ok`.

Riwayat: v1.0 (2026-12-30) model pertama; v1.1 (2026-12-31) tendangan disusun ulang (angkat lutut, hentak lurus, tarik, kembali), rambut mengikuti arah tumbuh dari pusar, versi ringan.
