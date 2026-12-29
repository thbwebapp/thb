import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(12,1),(11,.5),(7,1.5),(4,1),(7,1),(9,1),(7,2)]; DASAR=48
LATAR_BUNYI=[('jangkrik',0,1e9,.20),('angin',0,1e9,.18)]
globals().update(episode(4,"""
s01 1.2 .5 1.0
panca: Malam yang sama, di bukit seberang, Ratri menghitung bintang.
panca: Sudah tiga malam jumlahnya berkurang. Tidak ada yang percaya kepadanya.
s02 .8 .4 1.6
ratri: Empat, lima, enam, tujuh. Selamat malam, Bintang Ketujuh.
s03 .5 .6 1.7
ratri: Hari ini aku ditertawakan lagi. Tapi kamu percaya, kan?
s04 1.7 1.3 .6
ratri: Lho? Bintang kelima hilang!
ratri: Muncul lagi. Apa aku salah lihat?
s05 1.6 .4 .7
ratri: Isyarat lentera! Tiga kali. Ada yang butuh bantuan.
s06 .6 .5 .8
ratri: Pandai besi itu meminta... besi bintang.
s07 .8 .7 .9
ratri: Aku hanya bisa menurunkan satu.
ratri: Yang paling dekat denganku.
s08 .8 .5 1.6
ratri: Waktu kecil, kamu teman bicaraku yang pertama.
s09 .4 .5 1.9
ratri: Kalau kamu pergi, siapa yang mendengarkanku?
s10 .4 .5 1.0
ratri: Kamu mau? Terima kasih, ya. Sudah menemaniku selama ini.
s11 1.8 .4 2.8
ratri: Turunlah pelan-pelan.
s12 5.4
s13 .9 .4 2.7
ratri: Bintangnya pecah dua!
s14 1.3 .4 1.8
ratri: Langitku kosong satu.
s15 1.4 .5 1.8
ratri: Tunggu. Lampu-lampu itu berkelip seperti bintang.
s16 .7 1.1 1.8
ratri: Satu, dua, tiga... tujuh!
ratri: Kehilangan satu bintang, aku menemukan satu kampung.
s17 .8 .4 3.0
panca: Serpihan yang kedua jatuh jauh, di ladang kering, di dekat seorang penggali sumur.
""",tanya='Bintang mana yang sempat ditutupi Gulita?',latar=('s16',2.0)))
