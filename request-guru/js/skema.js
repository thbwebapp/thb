// skema.js - dibuat dari spesifikasi.json oleh aplikasi.py. Jangan diubah tangan.
export const APP = {
 "nama": "Request Guru",
 "versi": "1.0.0",
 "awalan": "rq_",
 "sekolah": "Sekolah Tunas Harum Bangsa",
 "kota": "Semarang",
 "url": "https://lrhagtxqswcwnpdorbuk.supabase.co",
 "kunci": "sb_publishable_O4xp8AHLKTgwcorGihycLA_dbb8LK6a",
 "tabel": [
  {
   "nama": "permintaan",
   "judul": "Rekap permintaan",
   "urut": "dibuat",
   "turun": true,
   "ikon": "tabel",
   "kolom": [
    {
     "nama": "judul",
     "wajib": true,
     "maks": 120
    },
    {
     "nama": "guru",
     "judul": "Nama guru",
     "maks": 120
    },
    {
     "nama": "jenis",
     "jenis": "pilihan",
     "isi": [
      "Dokumen / soal / LKPD",
      "Presentasi",
      "Excel",
      "Gambar / poster",
      "Video / audio",
      "Aplikasi / game",
      "Perubahan aplikasi",
      "Lainnya"
     ],
     "wajib": true,
     "saring": true
    },
    {
     "nama": "kelas",
     "maks": 40
    },
    {
     "nama": "mapel",
     "judul": "Mata pelajaran",
     "maks": 60
    },
    {
     "nama": "uraian",
     "judul": "Penjelasan",
     "jenis": "paragraf",
     "maks": 4000,
     "wajib": true,
     "sembunyi": true
    },
    {
     "nama": "tenggat",
     "judul": "Dibutuhkan tanggal",
     "jenis": "tanggal"
    },
    {
     "nama": "status",
     "jenis": "pilihan",
     "isi": [
      "Menunggu",
      "Dikerjakan",
      "Perlu jawaban",
      "Menunggu izin",
      "Selesai",
      "Tidak bisa dibuat",
      "Dibatalkan"
     ],
     "bawaan": "Menunggu",
     "wajib": true,
     "saring": true
    },
    {
     "nama": "dahulukan",
     "jenis": "ya_tidak",
     "bawaan": false
    },
    {
     "nama": "aplikasi",
     "judul": "Folder aplikasi",
     "maks": 41,
     "bantuan": "Diisi otomatis bila hasilnya berupa aplikasi di portal."
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus"
   }
  }
 ],
 "laporan": [
  {
   "judul": "Rekap per guru",
   "tabel": "permintaan",
   "baris": "guru",
   "kolom": "status",
   "peran": [
    "admin"
   ]
  }
 ]
};
