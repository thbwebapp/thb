import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,.5),(15,.5),(19,1),(17,.5),(15,.5),(14,1),(10,.5),(12,.5),(15,1),(12,2)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,'s10',.32)]
globals().update(episode(23,"""
s01 1.0 .5 1.4
panca: Malam ketiga. Apa pun yang digambar Arang menjadi pintu.
panca: Sayangnya, ia cuma menggambar pintu keluar.
s02 .8 .4 .8
ibu: Arang! Piringnya belum dicuci!
arang: Maaf, Bu, ada urusan!
s03 5.6
s04 .8 .5 1.2
gentala: Arang, tolong gambarkan pintu masuk ke dalam kegelapan.
s05 .8 .5 1.0
arang: Masuk? Aku cuma bisa menggambar pintu keluar.
s06 4.6
s07 1.4 .5 1.2
arang: Aman.
s08 .8 .5 1.4
pakrt: Kok dia tidak kembali?
suri: Kita tunggu saja di sini.
s09 1.0 .5 1.8
arang: Mereka masih menungguku?
s10 .9 .4 5.6
arang: Lukis pintu!
s11 5.8
s12 .9 .7 1.4
arang: Halo? Tidak ada monster. Tidak ada apa-apa.
s13 6.0
s14 1.0 .5 1.8
arang: Kalau aku keluar sendiri, ia sendirian lagi.
s15 7.4
s16 .9 .5 1.8
arang: Pintu keluar mudah digambar. Pintu pulang butuh orang lain.
s17 .9 .5 2.8
panca: Ada bisikan kecil yang ikut pulang. Tidak ada yang mengerti artinya.
""",tanya='Seberapa besar ruangan gelap itu?',latar=('s13',4.6)))
