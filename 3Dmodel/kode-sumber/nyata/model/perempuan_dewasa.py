"""Perempuan dewasa v3.0 (nyata): blus salem lengan tiga perempat, rok biru tua, rambut sebahu, anting. Klip: Diam, Jalan, Lari, Lambai, Duduk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Perempuan dewasa', 1.60, 0, kulit='#c79670', detail=wajah(21, 'oval'), seed=21, bibir='#b0605c'); rambut(o, 'bob', warna='#1d1310'); o.B = Busana(o); k = o.B.k
rok(o, '#27365c', y_hem=.44, kembang=.07); atasan(o, '#e79a84', lengan=1.45, leher=('v', .055, 1.35), masuk=True, ujung_lengan=.006); sabuk(o, warna='#5a3422', lebar=.024); sepatu(o, 'datar', '#27365c', sol='#15161a', kasar=.35); anting(o); gelang(o, 'kanan'); o.rakit(dua_sisi=True)
g = rig_awal(o); g.diam(4.); g.jalan(); g.lari(); g.lambai(2.6); g.duduk(4.); simpan(o, 'perempuan_dewasa', 'Perempuan dewasa')
