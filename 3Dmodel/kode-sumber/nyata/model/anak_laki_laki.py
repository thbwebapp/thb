"""Anak laki-laki v3.0 (nyata): seragam SD putih-merah (kemeja bersaku, celana pendek merah, sabuk, kaus kaki, sepatu hitam). Klip: Diam, Jalan, Lari, Lompat, Lambai, Duduk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Anak laki-laki', 1.28, .9, usia=.19, berat=.42, kulit='#b5805a', detail=wajah(31, 'round', anak=True), seed=31, senyum=.36, alis_tebal=.8); rambut(o, 'pendek', tebal=.9); o.B = B = Busana(o); k = B.k
kaus_kaki(o, '#f4f3ef', .22); celana(o, '#b3202a', y_hem=B.pk['kiri'][1][1] + .035 * k, lurus=.9, ujung=.082, longgar=.012); kemeja(o, '#eeece6', kancing_='#e9e7e0'); sabuk(o, warna='#17181b', gesper='#c9ccd0'); sepatu(o, 'kets', '#1b1c1f', '#2b2d32', sol='#f1efe9', tali='#1b1c1f'); o.rakit()
g = rig_awal(o); g.diam(4.); g.jalan(1.0); g.lari(.66); g.lompat(1.2, tinggi=.24); g.lambai(2.6); g.duduk(4., tinggi=.40); simpan(o, 'anak_laki_laki', 'Anak laki-laki')
