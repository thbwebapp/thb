// skema.js - dibuat dari spesifikasi.json oleh aplikasi.py. Jangan diubah tangan.
export const APP = {
 "nama": "Presensi dan Jurnal",
 "versi": "1.1.0",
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
   },
   "tampil": "nama"
  },
  {
   "nama": "jadwal",
   "judul": "Jadwal semua guru",
   "urut": "hari",
   "ikon": "tabel",
   "unik": [
    [
     "guru_id",
     "hari",
     "jam",
     "kelas"
    ]
   ],
   "kolom": [
    {
     "nama": "guru_id",
     "judul": "Guru",
     "jenis": "rujukan",
     "ke": "akun",
     "peran": "guru",
     "wajib": true,
     "ikut_hapus": true,
     "saring": true
    },
    {
     "nama": "hari",
     "jenis": "pilihan",
     "isi": [
      "Senin",
      "Selasa",
      "Rabu",
      "Kamis",
      "Jumat",
      "Sabtu"
     ],
     "wajib": true,
     "saring": true
    },
    {
     "nama": "jam",
     "judul": "Jam ke",
     "wajib": true,
     "maks": 12,
     "bantuan": "Misalnya 1 atau 1-2"
    },
    {
     "nama": "mulai",
     "jenis": "waktu"
    },
    {
     "nama": "selesai",
     "jenis": "waktu"
    },
    {
     "nama": "kelas",
     "wajib": true,
     "maks": 12
    },
    {
     "nama": "mapel",
     "judul": "Mata pelajaran",
     "wajib": true,
     "maks": 60
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus"
   }
  },
  {
   "nama": "pertemuan",
   "judul": "Pertemuan",
   "urut": "tanggal",
   "turun": true,
   "ikon": "tabel",
   "sembunyi": [
    "admin"
   ],
   "unik": [
    [
     "guru_id",
     "tanggal",
     "jam",
     "kelas"
    ]
   ],
   "kolom": [
    {
     "nama": "tanggal",
     "jenis": "tanggal",
     "wajib": true,
     "bawaan": "hari ini",
     "saring": true
    },
    {
     "nama": "guru_id",
     "judul": "Guru",
     "jenis": "rujukan",
     "ke": "akun",
     "peran": "guru",
     "wajib": true
    },
    {
     "nama": "jam",
     "judul": "Jam ke",
     "wajib": true,
     "maks": 12
    },
    {
     "nama": "kelas",
     "wajib": true,
     "maks": 12,
     "saring": true
    },
    {
     "nama": "mapel",
     "judul": "Mata pelajaran",
     "wajib": true,
     "maks": 60
    },
    {
     "nama": "materi",
     "jenis": "paragraf",
     "wajib": true,
     "maks": 1000
    },
    {
     "nama": "kegiatan",
     "jenis": "paragraf",
     "maks": 2000
    },
    {
     "nama": "catatan",
     "judul": "Catatan dan tindak lanjut",
     "jenis": "paragraf",
     "maks": 2000
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus"
   },
   "tampil": "tanggal"
  },
  {
   "nama": "presensi",
   "judul": "Presensi",
   "ikon": "massal",
   "sembunyi": [
    "admin"
   ],
   "unik": [
    [
     "pertemuan_id",
     "siswa_id"
    ]
   ],
   "kolom": [
    {
     "nama": "pertemuan_id",
     "judul": "Pertemuan",
     "jenis": "rujukan",
     "ke": "pertemuan",
     "wajib": true,
     "ikut_hapus": true,
     "tampil": "tanggal"
    },
    {
     "nama": "siswa_id",
     "judul": "Siswa",
     "jenis": "rujukan",
     "ke": "siswa",
     "wajib": true,
     "tampil": "nama"
    },
    {
     "nama": "status",
     "jenis": "pilihan",
     "isi": [
      "Hadir",
      "Terlambat",
      "Sakit",
      "Izin",
      "Alpa"
     ],
     "wajib": true,
     "bawaan": "Hadir"
    },
    {
     "nama": "catatan",
     "maks": 120
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus"
   }
  },
  {
   "nama": "catatan",
   "judul": "Catatan siswa",
   "urut": "tanggal",
   "turun": true,
   "ikon": "ubah",
   "saring": [
    "siswa_id.kelas"
   ],
   "kolom": [
    {
     "nama": "siswa_id",
     "judul": "Siswa",
     "jenis": "rujukan",
     "ke": "siswa",
     "wajib": true,
     "saring": true,
     "tampil": "nama"
    },
    {
     "nama": "tanggal",
     "jenis": "tanggal",
     "wajib": true,
     "bawaan": "hari ini",
     "saring": true
    },
    {
     "nama": "jenis",
     "jenis": "pilihan",
     "isi": [
      "Prestasi",
      "Sikap baik",
      "Perlu bimbingan",
      "Tata tertib",
      "Lainnya"
     ],
     "wajib": true,
     "saring": true
    },
    {
     "nama": "isi",
     "judul": "Catatan",
     "jenis": "paragraf",
     "wajib": true,
     "maks": 1000
    },
    {
     "nama": "tindak_lanjut",
     "jenis": "paragraf",
     "maks": 1000
    },
    {
     "nama": "selesai",
     "judul": "Sudah ditindaklanjuti",
     "jenis": "ya_tidak",
     "bawaan": false,
     "saring": true
    },
    {
     "nama": "penulis",
     "judul": "Ditulis oleh",
     "maks": 120,
     "bantuan": "Kosongkan. Terisi nama Anda secara otomatis"
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus",
    "guru": "lihat tambah ubah"
   },
   "batas": {
    "guru": "siswa_id.kelas"
   }
  },
  {
   "nama": "libur",
   "judul": "Hari libur",
   "urut": "mulai",
   "ikon": "tabel",
   "umum": true,
   "kolom": [
    {
     "nama": "nama",
     "judul": "Keterangan",
     "wajib": true,
     "maks": 120
    },
    {
     "nama": "mulai",
     "jenis": "tanggal",
     "wajib": true
    },
    {
     "nama": "sampai",
     "jenis": "tanggal",
     "bantuan": "Kosongkan bila hanya satu hari"
    }
   ],
   "hak": {
    "admin": "lihat tambah ubah hapus",
    "guru": "lihat"
   }
  }
 ],
 "laporan": []
};
