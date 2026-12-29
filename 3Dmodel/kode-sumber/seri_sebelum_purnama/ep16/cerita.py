import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,.25),(14,.25),(16,.5),(19,.5),(16,.5),(14,.5),(12,.5),(16,.5),(14,.5),(9,1),(12,1.5),(7,1)]; DASAR=50
LATAR_BUNYI=[('jangkrik',0,1e9,.35)]
globals().update(episode(16,"""
s01 1.0 .5 1.2
panca: Malam kesepuluh. Mbak Kilat, kurir tercepat di Nusantara.
panca: Dan yang paling sering salah alamat.
s02 .8 .5 1.2
panca: Ini undangan untuk semua pendekar. Antarkan sebelum fajar, ya.
kilat: Siap, Kek! Secepat kilat!
s03 .7 .5 1.6
kilat: Satu robot rusak, satu tas undangan. Berangkat!
s04 5.6
s05 .8 .4 1.6
kilat: Paket untuk Bimo!
ratri: Tapi aku Ratri.
s06 .8 .5 1.4
karang: Ini undangan untuk Togar. Di mana orangnya?
s07 .6 .4 1.2
kilat: Ini! Ini! Dan ini! Selesai!
s08 4.8
s09 .9 .5 1.2
kilat: Bimo, kuberikan ke Ratri. Togar, ke Karang. Aduh, semuanya tertukar!
s10 1.2 .5 1.6
kilat: Cepat, tapi selalu salah. Aku kurir paling payah.
s11 .9 .5 1.2
ratri: Permisi. Kamu yang bernama Bimo?
bimo: Iya! Dari mana kamu tahu namaku?
s12 .8 .5 1.4
togar: Karang! Terima kasih, waktu itu kamu menolongku.
karang: Akhirnya kita berkenalan.
s13 1.0 .5 1.4
kilat: Mereka... jadi berteman?
s14 6.0
s15 .8 .5 1.6
kilat: Kadang salah alamat itu jalan pintas menuju teman.
s16 .8 .5 1.4
kilat: Paket terakhir! Robot untuk rumah Dokter Kabel!
kerupuk: Ini warung kerupuk, Mbak.
s17 .9 .5 2.6
panca: Robot itu tertinggal di warung kerupuk. Dan penjualnya punya rahasia.
""",tanya='Siapa yang ikut lomba lari dengan Mbak Kilat?',latar=('s14',4.0)))
