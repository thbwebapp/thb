// skema.js - dibuat dari spesifikasi.json oleh aplikasi.py. Jangan diubah tangan.
export const APP = {
 "nama": "Data Sekolah",
 "versi": "1.0.0",
 "awalan": "pj_",
 "sekolah": "Sekolah Tunas Harum Bangsa",
 "kota": "Semarang",
 "url": "https://lrhagtxqswcwnpdorbuk.supabase.co",
 "kunci": "sb_publishable_O4xp8AHLKTgwcorGihycLA_dbb8LK6a",
 "tabel": [
  {
   "nama": "siswa",
   "judul": "Siswa",
   "urut": "nama",
   "ikon": "akun",
   "kolom": [
    {
     "nama": "nis",
     "judul": "NIS",
     "maks": 20,
     "unik": true,
     "bantuan": "Boleh kosong. Bila diisi, dipakai untuk mencocokkan dengan Rapor SD"
    },
    {
     "nama": "nisn",
     "judul": "NISN",
     "maks": 20,
     "unik": true,
     "sembunyi": true,
     "bantuan": "Boleh kosong. Dipakai Rapor SD"
    },
    {
     "nama": "nama",
     "wajib": true,
     "maks": 120
    },
    {
     "nama": "kelas",
     "wajib": true,
     "maks": 12,
     "saring": true,
     "bantuan": "Misalnya 4A atau 7B"
    },
    {
     "nama": "agama",
     "judul": "Agama",
     "jenis": "pilihan",
     "isi": [
      "Islam",
      "Kristen",
      "Katolik",
      "Hindu",
      "Buddha",
      "Khonghucu"
     ],
     "sembunyi": true,
     "bantuan": "Untuk pelajaran agama di Rapor SD dan Kelas Juara"
    },
    {
     "nama": "aktif",
     "jenis": "ya_tidak",
     "bawaan": true,
     "bantuan": "Pilih Tidak untuk siswa yang pindah atau lulus"
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus",
    "guru": "lihat"
   },
   "batas": {
    "guru": "kelas"
   }
  }
 ],
 "laporan": []
};
