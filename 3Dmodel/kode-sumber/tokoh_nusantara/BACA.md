# Tokoh Nusantara v1.0

Sepuluh tokoh orisinal, dua per tema. Dibuat dengan mesin skill `model-3d-rig` (folder skill bisa ditunjuk lewat variabel `RIG3D`).

| tema | tokoh |
|---|---|
| Penjaga Malam | damar, laras |
| Petarung Keliling | jagat, mpu_gendis |
| Penjelajah Laut | nala, rimau |
| Pahlawan Kocak | pak_rt_baja, kapten_kerupuk |
| Perguruan Rahasia | lintang, gentala |

```bash
python3 tokoh.py -o hasil            # semua tokoh
python3 tokoh.py damar laras -o hasil
python3 cek_pergelangan.py hasil/*.glb
```

- Klip dasar semua tokoh: Diam, Jalan, Lari, Lompat, Duduk, Bicara, ditambah klip khas. `Lambai` hanya ada pada tokoh yang punya tangan kosong.
- Rangka 18 tulang yang sama dengan tokoh skill lain; tulang tambahan: `lentera`, `gong`, `kentongan`, `topeng`, `tampah`, `syal*`, `ujung*`, `ekor*`, `telinga_*`.
