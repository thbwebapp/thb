# Panduan menambah wilayah (untuk Claude)

Satu wilayah baru dirilis setiap dua minggu. Dokumen ini cukup untuk mengerjakannya dari sesi kosong.

## 1. Urutan rilis dan cerita yang sudah disetujui pemilik (jangan diubah)
Bersatu lewat persahabatan, bukan penaklukan. Orang-orang Juragan Topeng mencuri pusaka tiap kerajaan dan meninggalkan jejak palsu yang menuduh tetangganya, berputar: Jawa menuduh Bali, Bali menuduh Sumatra, lalu Kalimantan, Sulawesi, Nusa Tenggara, Maluku, Papua, dan Papua menuduh Jawa. Setiap bab: jelajah, 3 bukti, teka-teki budaya, bos penjaga bertopeng, pusaka kembali, satu pahlawan baru, satu pecahan zirah.

| Bab | Wilayah | Versi | Pahlawan | Kuasa zirah | Bentang yang harus dikenali |
|---|---|---|---|---|---|
| 1 | Jawa | 1.0.0 | Gatotkaca, Srikandi, Timun Mas | Brajamusti | sudah rilis |
| 2 | Bali | 1.1.0 | Kebo Iwa | perisai | Gunung Agung, Danau Batur, Tanah Lot, Uluwatu, Jatiluwih, Besakih, Penglipuran |
| 3 | Sumatra | 1.2.0 | Cindua Mato | melayang jauh (`bayu`) | Toba dan Samosir, Bukit Barisan, Kerinci, Muaro Jambi, Muara Takus, Sriwijaya, rumah gadang, rumah bolon, omo hada |
| 4 | Kalimantan | 1.3.0 | Putri Junjung Buih | panjat cepat dan akar | Kapuas, Mahakam, Barito, pasar terapung, rumah betang, Kutai |
| 5 | Sulawesi | 1.4.0 | Sawerigading | berlayar | tongkonan Toraja, karst Maros, Danau Poso, Bunaken, pinisi, benteng Buton |
| 6 | Nusa Tenggara | 1.5.0 | Putri Mandalika | api gunung | Rinjani, Komodo, Tambora, Kelimutu, Wae Rebo, tenun ikat |
| 7 | Maluku | 1.6.0 | kapitan laut (tokoh baru) | petir | Ternate, Tidore, Gamalama, Banda, cengkih dan pala, kora-kora |
| 8 | Papua | 1.7.0, lalu 2.0.0 untuk penutup | Biwar | terbang | Raja Ampat, Jayawijaya, Danau Sentani, honai, Asmat |

Kejutan bab 8: Juragan Topeng adalah Paman Sabda, pedagang ramah yang selalu muncul. Tanam satu petunjuk halus di setiap bab (di adegan pembuka ia sudah berdiri di belakang para raja). Penutup: zirah utuh hanya bila semua raja memberikan pecahannya dengan sukarela, lalu setiap kerajaan menyimpan satu pecahan.
Raja dan ratu yang sudah ada modelnya: `raja_bali`, `ratu_sumatra`, `ratu_kalimantan`, `raja_sulawesi`, `ratu_nusa_tenggara`, `raja_maluku`, `raja_papua`.

## 2. Aturan tetap
- Ornamen, rumah, kain, senjata, musik, dan makanan harus khas daerahnya. Periksa setiap fakta di sumber tepercaya sebelum ditulis di `CATATAN`. Tempat ibadah dan tarian sakral digambarkan hormat: tidak bisa dipanjat (`licin`) dan tidak menjadi arena bertarung.
- Tokoh rancangan sendiri, bertulang dan beranimasi, tangan memegang alat dengan wajar (`pergelangan ok`, lihat skill model-3d-rig).
- Tanpa iklan, pembelian, undian hadiah, obrolan bebas, pelacakan. Kalimat pendek untuk murid SD.
- Naikkan `VERSI` di `js/inti.js`, `?v=` bila ada, dan CHANGELOG. PR lalu langsung merge.

## 3. Pekerjaan mesin yang harus dilakukan sekali, saat Bab 2
Versi 1.0.0 mengimpor berkas Jawa langsung di `main, dialog, dunia, misi, peta, teka, ui, adegan`. Buat dulu:
1. `js/wilayah/daftar.js`: `RILIS = { jawa: { bab, dunia: () => import('./jawa_dunia.js'), data: 'jawa' }, bali: … }`; gabungkan `TOKOH, TOKOH_MODEL, MISI, DIALOG, CATATAN, BUKTI` dari semua `*_cerita.js`; sediakan `WARGA, GRUP, PETI, AKSARA, GERBANG, HEWAN, KEMAH, panen, bangun, tanam` milik wilayah yang sedang aktif lewat `export let` yang diisi `muatWilayah(id)`. Semua berkas mesin hanya mengimpor `daftar.js`.
2. `G.data.wil` (bawaan `'jawa'` di `dataBaru`). Hanya satu dunia dimuat; pindah wilayah = simpan, catat wilayah di localStorage, muat ulang halaman, lalu lanjut otomatis. Ini menjaga memori HP. Simpanan 1.0.0 harus tetap terbaca.
3. Misi wilayah lain tetap tampil di daftar, tetapi titik dan bendanya hanya dipasang bila wilayahnya aktif; penunjuk misi mengarah ke pelabuhan.
4. Pelabuhan Blambangan membuka penyeberangan ke Bali setelah `u9` selesai; matikan badai wilayah yang sudah rilis (`#badai` di `dunia.js`, `WILAYAH` di `peta.js`). Teks akhir bab di `ui.js tamatBab` dan `adegan.js a_penutup_jawa` dibuat umum.
5. Tempat khusus yang tertulis di mesin (`borobudur` latar judul, `majapahit` lagu kota, `alas_purwo` suasana suram, letak badai) dipindah ke `SUASANA` di berkas dunia wilayah.
6. Aksara: id Jawa 0–19 jangan berubah; wilayah lain memakai id teks (`bali3`). Id peti dan misi diberi awalan wilayah (`b01`, `b_u1`).

## 4. Langkah per wilayah
1. **Medan**: salin `alat/peta_jawa.py` ke `alat/peta_<wilayah>.py`. Garis pantai sudah ada di `alat/pantai_indonesia.json`; satuan dunia sama (x = (bujur−110)·200, z = −(lintang+7,3)·240). Pulau kecil diperbesar dengan `m.pulau`. Hasil: `data/<wilayah>_*.{json,bin,jpg}`. Lihat relief: `python3 alat/peta_<wilayah>.py lihat`.
2. **Tokoh**: tambah fungsi di `alat/tokoh.py`, lalu
   `python3 alat/tokoh.py /tmp/t NAMA` dan `python3 alat/padat.py /tmp/t/NAMA.glb model/tokoh/NAMA.glb --klip tanpa --pola /tmp/t/NAMA.json`. Klip gerak bersama ada di `model/gerak.glb`. Foto wajah: `python3 alat/foto_tokoh.py http://127.0.0.1:8123 NAMA`. Hewan: `alat/hewan_ringan.py`.
3. **Bangunan**: tambah ke `js/bangunan.js` memakai kelas `Bangun` (`kotak, limas, silinder, tiang, padat`), motif lewat `POLA`.
4. **Dunia**: `js/wilayah/<wilayah>_dunia.js` meniru `jawa_dunia.js`: `bangun, tanam, GERBANG, KEMAH, PETI, AKSARA, HEWAN, panen`.
5. **Cerita**: `js/wilayah/<wilayah>_cerita.js`: 7–9 misi utama, 4–6 sampingan, 15–25 catatan sejarah, 3–5 teka-teki baru di `js/teka.js` (jangan mengulang yang lama). Jenis langkah: `adegan, dialog, pergi, bicara, kumpul, peti, kalah, teka, periksa, hitung, antar, banyak`.
6. **Pahlawan dan musuh**: `HERO` di `js/inti.js`, serangan di `js/serangan.js`, musuh di `TIPE` (`js/musuh.js`). Unsur baru cukup lewat `UNSUR`/`reaksi`.
7. **Akun**: bila jumlah misi berubah, ubah `MISI` di `guru/js/khusus.js`. Tabel `satria_progres` tidak perlu diubah.

## 5. Uji sebelum rilis
```bash
python3 alat/uji/server.py &                         # http://127.0.0.1:8123
python3 alat/uji/cek_letak.py                        # tidak boleh ada <<<<
python3 alat/uji/main_bot.py u1 u2 … u9              # bot menamatkan cerita; semua harus True
python3 alat/uji/samping.py                          # misi sampingan dan jalan kaki
python3 alat/uji/foto_contoh.py                      # foto /tmp/g_*.jpg, lihat satu per satu
python3 alat/uji/uji_akun.py                         # masuk dan simpan online
```
Lihat juga layar HP mendatar 844×390 dan tegak 390×844. Batas mutu Ringan: 150 panggilan gambar, 300 ribu segitiga. Total unduhan awal paling banyak 25 MB; jangan memuat model wilayah lain.

## 6. Rilis
1. Repo: `thbwebapp/thb`, folder `satrianusantara` (alamat `portal.thbschool.com/satrianusantara/`, menu portal dari `app.json`). Jangan menyentuh folder aplikasi lain. Bila pemilik kelak membuat repo `thbwebapp/satrianusantara` untuk alamat `satrianusantara.thbschool.com`, pindahkan isi folder ini ke sana dan tambah berkas `CNAME`.
2. Naikkan versi, tulis CHANGELOG, buat PR, merge.
3. Model game bergaya kartun ringan, jadi tetap di repo ini; Koleksi Model 3D punya gaya sendiri.
4. Laporkan ke pemilik dalam bahasa Indonesia, paling banyak 10 baris: tautan, versi, isi wilayah, yang belum diuji.
