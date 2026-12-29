# 3D Fashion — v1.1.0
Misi pelajaran → koin → beli bahan → jahit (aksesoris, baju, celana/rok, dress, sepatu) → fashion show tiap jam (skor 80+ = koin tambahan).
- Karakter cewek/cowok: tiap gender hanya bisa membuat pakaian gendernya (beberapa model unisex).
- Warna kostum bebas diatur (saat menjahit & di Lemari).
- Tiap 15 hari (mulai 1 Des 2026) muncul 1 jenis pakaian baru; daftar ada di `MODELS` (field `rilis`) di index.html.
- Buka: https://portal.thbschool.com/3D-fashion/
- Database: jalankan `supabase_setup.sql` (tabel fashion_pemain), progres tersimpan online per nama + PIN.

## Catatan versi

- **1.2.0** (29 Desember 2026): siswa yang ada di Data Sekolah masuk dengan username dan PIN sekolahnya (6 angka), dan salah PIN berulang mengunci akunnya sementara. Akun lama tetap memakai PIN lama sampai disambungkan admin.
