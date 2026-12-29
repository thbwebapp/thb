import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(12,.5),(7,.5),(12,.5),(14,.5),(16,1),(14,.5),(12,.5),(9,1),(7,1),(12,2)]; DASAR=48
LATAR_BUNYI=[('ombak',0,1e9,.45)]
globals().update(episode(9,"""
s01 1.0 .5 1.0
panca: Malam ketujuh belas. Rimau anak harimau laut. Badannya kecil.
panca: Suaranya tidak.
s02 .9 .5 1.6
rimau: Halo, teman-teman! Aku Rim... AUUUM!
s03 1.2 .5 .8
rimau: Yah. Lari semua lagi.
s04 .8 .6 .9
rimau: Aku cuma mau bilang halo.
s05 1.6 .5 .7
rimau: Eh, ada yang tidak lari. Hai, kecil!
s06 .6 .5 1.6
rimau: Mau berteman? Aku Rimau. Rim... AUUM!
s07 .8 .5 1.0
rimau: Tunggu! Maaf! Aku tidak sengaja!
s08 .8 .5 1.0
rimau: Mulai malam ini aku tidak akan bersuara lagi.
s09 1.0 .5 .8
karang: Jadi kamu yang memanggil ombak itu.
karang: Suara besar bukan kesalahan. Bernapaslah dulu.
s10 1.0 .5 .9
pipit: Tolong! Perahu ayahku terseret arus!
s11 .6 .5 .9
rimau: Kalau aku mengaum, ombaknya bisa menghancurkan perahu itu.
karang: Tarik napas. Pelan. Lalu berikan, jangan lemparkan.
s12 1.6 .4 4.4
rimau: Haaa... uuuum.
s13 5.0
s14 .9 .4 .9
ayah: Ombaknya... mengantar kita pulang!
s15 1.0 .4 .9
pipit: Terima kasih, Kucing Laut! Aumanmu lucu!
rimau: Kamu tidak lari?
s16 .6 .5 1.1
rimau: Suaraku tidak salah. Aku hanya perlu belajar kapan.
s17 .8 .5 2.4
panca: Di ekornya tersangkut seutas benang layangan. Dari mana asalnya?
""",tanya='Siapa bayangan kecil yang hampir jadi teman Rimau?',latar=('s13',2.0)))
