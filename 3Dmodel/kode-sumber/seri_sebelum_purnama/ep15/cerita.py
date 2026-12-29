import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(0,.5),(0,.5),(7,.5),(7,.5),(9,.5),(7,.5),(4,1),(5,.5),(2,.5),(0,1),(7,1),(0,1)]; DASAR=48
LATAR_BUNYI=[('ramai',0,'s10',.45),('jangkrik','s15',1e9,.30)]
globals().update(episode(15,"""
s01 1.0 .5 1.5
panca: Malam kesebelas. Babak akhir. Wasitnya sebuah robot, Tirta Baja.
panca: Programnya sederhana. Selalu ada satu pemenang.
s02 .7 .5 1.4
tirta: Selamat malam. Aturan nomor satu. Pemenang hanya satu.
s03 .6 .4 1.5
mc: Jagat melawan Wulung! Mulai!
s04 5.6
s05 1.0 .5 1.6
tirta: Krek. Ada gula merah di roda gigi saya. Manis.
s06 1.2 .4 1.3
anak: Awas! Tiangnya jatuh!
s07 .5 .3 1.6
jagat: Wulung, kiri!
wulung: Jagat, kanan!
s08 .8 .4 3.4
tirta: Tinju roket! || Tinju, roket!
s09 .8 .5 1.5
mc: Semua selamat! Jadi, siapa pemenangnya?
s10 .8 .5 1.3
tirta: Menghitung. Jagat satu. Wulung satu. Menghitung ulang.
s11 .8 .5 1.6
tirta: Hitungan ke seribu. Hasil tetap sama. Kepala saya panas.
s12 4.8
s13 1.0 .5 1.2
tirta: Daya tinggal satu persen. Cukup untuk satu keputusan.
s14 1.6 .5 2.6
tirta: Hitungan selesai. Pemenang, lebih dari satu.
s15 4.6
s16 .8 .5 1.8
jagat: Tirta? Hei, Tirta Baja! || Tirta? Hei, Tirta Baja!
wulung: Dadanya terbuka. Ada kertas di dalamnya.
s17 .9 .5 3.0
panca: Itu sobekan yang ketiga. Dan robot yang baik hati ini harus segera diperbaiki.
""",tanya='Di mana pantulan Gulita terlihat?',latar=('s14',4.6)))
