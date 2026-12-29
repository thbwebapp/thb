# Tokoh Nusantara v1.0

Dua puluh lima tokoh orisinal, lima per tema, ditambah lawan mereka: Sang Gulita. Dibuat dengan mesin skill `model-3d-rig` (folder skill bisa ditunjuk lewat variabel `RIG3D`).

| tema | tokoh |
|---|---|
| Penjaga Malam | damar, laras, bimo, ratri, ki_wungkal |
| Petarung Keliling | jagat, mpu_gendis, sagara, tirta_baja, wulung |
| Penjelajah Laut | nala, rimau, karang, pipit, togar |
| Pahlawan Kocak | pak_rt_baja, kapten_kerupuk, mbak_kilat, dokter_kabel, si_mager |
| Perguruan Rahasia | lintang, gentala, suri, kakek_panca, arang |
| Raksasa bayangan | gulita, gulita_kecil (tokoh3.py) |

```bash
python3 tokoh.py -o hasil            # semua tokoh
python3 tokoh2.py -o hasil           # 15 tokoh berikutnya + gulita
python3 tokoh.py damar laras -o hasil
python3 cek_pergelangan.py hasil/*.glb
```

- Klip dasar semua tokoh: Diam, Jalan, Lari, Lompat, Duduk, Bicara, ditambah klip khas. `Lambai` hanya ada pada tokoh yang punya tangan kosong.
- Rangka 18 tulang yang sama dengan tokoh skill lain; tulang tambahan: `lentera`, `gong`, `kentongan`, `topeng`, `tampah`, `syal*`, `ujung*`, `ekor*`, `telinga_*`.
