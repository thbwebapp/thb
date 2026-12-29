import sys; sys.path.insert(0,'/root/video/seri/bersama'); from dasar import *
TEMA=[(0,.5),(4,.5),(7,1),(12,1.5),(11,.5),(9,1),(7,1),(4,2)]; DASAR=45
LATAR_BUNYI=[('ombak',0,1e9,.42)]
globals().update(episode(6,"""
s01 1.0 .5 1.0
panca: Malam kedua puluh. Di atas pasir, sebuah kapal sudah lama tidak bertemu laut.
panca: Setiap hari Nala tetap menjaganya, seolah besok akan berlayar.
s02 .7 .6 .9
nala: Awak kapal, siap! Tarik layar! Putar kemudi!
nala: Bagus. Kalian memang awak terbaik.
s03 .8 .4 .9
bapak: Nala, kapal itu tidak akan pernah berlayar.
nala: Ibu bilang, kapal hanya sedang menunggu.
s04 1.9 .6 1.2
nala: Eh? Pasirnya basah.
nala: Air dari mana ini?
s05 1.8 .5 2.8
nala: Kapalnya bergerak! Kapalnya mengapung!
s06 1.0 .6 1.5
nala: Ini yang kutunggu dari dulu. Kenapa kakiku gemetar?
s07 .9 .5 .6
nala: Besok saja. Aku belum siap.
s08 3.0 .4 1.6
nala: Mercusuarnya padam?
s09 1.3 .4 1.3
nala: Perahu-perahu itu berputar-putar. Mereka tersesat.
s10 .6 .6 1.0
nala: Ibu pernah bilang, laut tidak menunggu kita siap.
s11 1.0 .4 3.4
nala: Tarik layar! Kali ini sungguhan!
s12 6.4
s13 .9 .6 1.4
nala: Ikuti lampuku! Karang di kiri!
ayah: Ada kapal! Kita selamat!
s14 1.0 .4 .7
nala: Aku jadi mata mereka malam ini. Tapi besok malam?
s15 .6 .4 .9
ayah: Lampu mercusuar hanya bisa diganti mutiara dari palung terdalam.
nala: Siapa yang bisa menyelam sedalam itu?
s16 .8 .5 2.6
panca: Ada satu orang. Sayangnya, ia sendiri yang paling sering mengatakannya.
""",tanya='Siapa yang berenang di samping kapal?',latar=('s12',2.5)))
