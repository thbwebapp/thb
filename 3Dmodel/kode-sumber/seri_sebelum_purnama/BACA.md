# Seri video "Sebelum Purnama"

Dua puluh lima episode pendek (2 menit), satu per tokoh dari `Tokoh Nusantara`, dihitung mundur dari Malam 25 sampai Malam 1, lalu bermuara ke video *Pertarungan di Candi Purnama* (folder `pertarungan`).

Cerita lengkap ke-25 episode, peta sambungan, dan kalimat kunci: https://claude.ai/artifact/SwbdERxWMiRfDfXKGekW6o (dokumen milik pembuat seri).

Urutan: 1 damar, 2 laras, 3 ki_wungkal, 4 ratri, 5 bimo, 6 nala, 7 togar, 8 karang, 9 rimau, 10 pipit, 11 sagara, 12 jagat, 13 wulung, 14 mpu_gendis, 15 tirta_baja, 16 mbak_kilat, 17 kapten_kerupuk, 18 dokter_kabel, 19 si_mager, 20 pak_rt_baja, 21 suri, 22 gentala, 23 arang, 24 lintang, 25 kakek_panca.

Selesai: episode 1.

## Aturan seri
- Gulita Kecil (`gulita_kecil`) muncul tersembunyi di setiap episode dan makin besar. Sebelum episode 22 ia belum bertanduk; tanduknya topeng buatan Gentala. Mulai kisah sesudah itu dipakai model `gulita`.
- Akhir setiap episode menyerahkan satu benda atau kejadian ke episode berikutnya, lalu kartu "Bersambung" dengan potret tokoh berikutnya dan pertanyaan mencari Gulita.
- Narator Kakek Panca. Suara tiap tokoh tetap (lihat `TOKOH` di `cerita.py` episode dan pertarungan).
- Semua tokoh orisinal, benar-benar berjalan dengan rangkanya, mulut bergerak saat bicara. Tidak ada darah. Kilatan cahaya paling banyak tiga kali per detik.
- Tema musik "api" (Bes mayor) dari episode 1 boleh muncul lagi setiap kali ada yang berbagi.

## Membuat satu episode
Butuh skill `video-3d-cerita` (mesin suara, mulut, teks, dan render; `V` = folder skill itu).

```bash
mkdir -p seri && cp -r bersama ep01 seri/ && cd seri && mkdir -p bersama/model bersama/muka
cp ../../../models/karakter/<tokoh>.glb bersama/model/          # tokoh yang dipakai
cp /usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf bersama/judul.ttf
mkdir -p epNN && cd epNN && for f in efek.js latar.js judul.ttf model; do ln -s ../bersama/$f $f; done
# tulis cerita.py (naskah, durasi shot), lalu:
python3 $V/mesin/buat.py suara                                   # rekam dialog dan buat garis waktu (target 116 dtk + kartu 5 dtk)
# tulis dunia.js (satu fungsi per shot) dan periksa:
python3 ../bersama/lihat.py "s01:1,4;s02:2" .4 kerja/L.jpg 3     # gambar diam
python3 ../bersama/alir.py s01,s02 2                             # lembar gerakan
python3 ../bersama/potret.py laras:2.1:.24                       # potret kartu penutup
python3 $V/mesin/dunia/dunia.py klip s01,s03 &                   # render, dua proses sekaligus
python3 bunyi.py && python3 ../bersama/dengar.py                 # musik, efek, cek ucapan
python3 ../bersama/gabung.py                                     # hasil/<FILE>.mp4
python3 ../bersama/periksa.py                                    # lembar akhir dan hitungan kilat
```

`lihat.py` dan `alir.py` memuat letak skill di baris pertamanya; sesuaikan bila foldernya berbeda.

## Yang sudah dipelajari
- `latar.js`: `kampung()` (Kampung Sela malam hari), `lampuJalan`, `rumah`, `bukitGong`, `cahayaLentera`, `lampion`, `telan` (cahaya ditelan), `aliran`, `mataGulita`, `lepas` (sembunyikan bagian model). `kampung()` memanggil `pasca()` sendiri.
- Gerak `bebas()` tetap melangkah bila `a.kurva=1` dan `letak` mengembalikan `s` (jarak) dan `v` (laju).
- Ekspresi takut, sedih, kaget harus menolkan `senyum`; sudah diatur di `MIMIK` lewat `latar.js`.
- Cahaya lentera sangat dekat dengan tangan, jadi pakai `cahayaLentera`, bukan `lampu` langsung.
- Kamera menyamping di kampung: pakai `rumah2:false`, sebab ada rumah di z 8,6.
- Render 1080p kampung kira-kira 2 detik per frame per proses (dua proses), sekitar satu jam per episode.
