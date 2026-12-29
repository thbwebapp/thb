import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(7,1),(12,1),(11,.5),(12,.5),(14,1),(7,1),(9,1),(12,1),(16,1),(14,2)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,1e9,.25),('ramai','s15','s17',.25)]
globals().update(episode(25,"""
s01 1.0 .5 1.4
panca: Malam terakhir. Kali ini, kisahku sendiri. Kalau aku tidak lupa.
s02 .8 .5 1.4
panca: Seratus purnama yang lalu, hanya ada satu perguruan.
s03 .8 .5 4.4
panca: Lima muridku bertengkar, siapa yang terbaik.
s04 .8 .5 1.2
panca: Gulungan jurus terakhir robek menjadi lima. Dan aku lupa isinya.
s05 .8 .6 2.0
lintang: Kakek, dengarkan ini dulu.
gulita: Lapar. Gelap. Ada orang? || Lapar... Gelap... Ada orang?
s06 1.4 .5 1.6
panca: Seratus purnama ia menunggu. Kasihan sekali.
s07 .8 .5 1.0
kilat: Empat sobekan, lengkap, Kek!
panca: Empat? Seharusnya lima!
s08 2.2 .5 1.4
lintang: Kek, itu, pembatas bukunya.
s09 6.6
s10 1.0 .5 1.0
panca: Oh! Ternyata mudah sekali!
s11 2.4 .5 1.4
panca: Eh. Tadi isinya apa, ya?
s12 5.4
s13 .8 .6 1.6
damar: Selamat malam, Kek. Ini lentera nenek saya.
panca: Api itu, aku yang memberikannya.
s14 1.0 .5 1.8
panca: Tidak apa-apa lupa namanya, asal ingat orangnya.
s15 9.0
s16 .9 .5 1.4
panca: Semuanya sudah datang. Mari kita jawab dia, bersama-sama.
s17 6.8
""",tanya='Apa yang menggigit tepi bulan?',latar=('s17',3.0)))
