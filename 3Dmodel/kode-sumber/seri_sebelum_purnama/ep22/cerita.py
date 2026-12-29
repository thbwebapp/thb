import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,1),(8,1),(12,.5),(13,.5),(15,1),(13,.5),(12,.5),(8,1),(7,2)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,1e9,.28)]
globals().update(episode(22,"""
s01 1.0 .5 1.6
panca: Malam keempat. Di bengkel Gentala, ada seribu wajah untuk dijual.
s02 .9 .5 1.4
gentala: Ini wajah untuk yang pemalu. Ini untuk yang pemarah. Mau yang mana?
s03 .8 .5 1.2
suri: Gentala, kamu mengenal kayu ini?
s04 1.6 .5 1.4
gentala: Dari mana kamu mendapatkannya?
s05 .7 .6 1.4
suri: Dari bayangan raksasa itu.
gentala: Aku yang memahatnya.
s06 .9 .5 1.2
gentala: Dua malam yang lalu, ada yang mengetuk pintuku.
s07 6.0
s08 .8 .5 1.6
gentala: Ia berkata, aku ingin punya wajah.
s09 5.4
s10 .7 .5 1.2
gentala: Aku takut. Kuberi wajah paling seram, supaya ia cepat pergi.
s11 7.4
s12 1.0 .6 1.6
gentala: Sejak malam itu semua orang menjerit melihatnya. Akulah yang membuat monster itu.
s13 .9 .5 1.8
gentala: Orang menjadi seperti wajah yang kita berikan kepadanya.
s14 .8 .5 1.0
suri: Kalau begitu, beri ia wajah yang baru.
s15 7.0
s16 1.0 .5 1.4
gentala: Selesai. Wajah yang tersenyum.
suri: Siapa yang mengantarnya? Tempatnya tidak punya pintu.
s17 .9 .5 2.4
panca: Tidak punya pintu? Kita butuh orang yang bisa menggambarnya.
""",tanya='Apa yang diminta bayangan itu?',latar=('s07',4.4)))
