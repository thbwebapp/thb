import sys; sys.path.insert(0,"/root/video/seri/bersama"); from dasar import *
TEMA=[(12,.5),(14,.5),(17,1),(14,.5),(12,.5),(10,1),(12,.5),(17,.5),(19,1.5),(17,.5),(14,1.5)]; DASAR=45
LATAR_BUNYI=[('jangkrik',0,1e9,.35),('sungai','s05','s13',.22)]
globals().update(episode(21,"""
s01 1.0 .5 1.6
panca: Malam kelima. Di tepi hutan, Suri menganyam bambu paling rapi.
panca: Yang tidak rapi, ia buang.
s02 1.8 .5 1.6
suri: Miring sedikit. Buang.
s03 1.0 .5 1.6
suri: Warnanya salah. Buang juga.
s04 .9 .5 1.0
pakrt: Suri! Jembatan putus! Bayangan itu datang!
s05 5.8
s06 .7 .4 1.2
suri: Beri aku tiga hari. Kubuatkan yang sempurna.
pakrt: Tiga hari? Kita cuma punya tiga menit!
s07 1.2 .7 1.6
suri: Semua ini jelek. Tapi, semua ini banyak.
s08 6.6
s09 1.2 .4 1.0
pakrt: Jembatannya jelek sekali!
suri: Memang. Cepat menyeberang!
s10 6.4
s11 .8 .4 1.0
ibu: Jelek, tetapi kuat!
s12 .8 .5 1.6
suri: Yang tidak sempurna pun kuat, asal saling mengikat.
s13 .8 .4 5.2
suri: Jerat anyaman!
s14 1.8 .5 1.8
suri: Kenapa ia menunduk? Seperti malu.
s15 5.2
s16 1.0 .6 1.6
suri: Tanduk ini dari kayu. Dipahat tangan manusia.
s17 .9 .5 2.4
panca: Hanya satu orang di negeri ini yang memahat wajah seperti itu.
""",tanya='Apa yang jatuh dari jaring?',latar=('s15',3.6)))
