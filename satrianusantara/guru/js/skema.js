// skema.js - dibuat dari spesifikasi.json oleh aplikasi.py. Jangan diubah tangan.
export const APP = {
 "nama": "Satria Nusantara - Guru",
 "versi": "1.0.0",
 "awalan": "satria_",
 "sekolah": "Sekolah Tunas Harum Bangsa",
 "kota": "Semarang",
 "url": "https://lrhagtxqswcwnpdorbuk.supabase.co",
 "kunci": "sb_publishable_O4xp8AHLKTgwcorGihycLA_dbb8LK6a",
 "tabel": [
  {
   "nama": "jurnal",
   "judul": "Jurnal kelas",
   "ikon": "tabel",
   "urut": "tanggal",
   "turun": true,
   "kolom": [
    {
     "nama": "tanggal",
     "jenis": "tanggal",
     "bawaan": "hari ini",
     "wajib": true
    },
    {
     "nama": "kelas",
     "wajib": true,
     "maks": 12,
     "saring": true
    },
    {
     "nama": "catatan",
     "judul": "Catatan guru",
     "jenis": "paragraf",
     "maks": 600,
     "wajib": true
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus",
    "guru": "lihat tambah ubah hapus"
   },
   "batas": {
    "guru": "kelas"
   }
  }
 ],
 "laporan": []
};
