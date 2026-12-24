"""Laki-laki dewasa v3.0 (nyata): kemeja biru lengan pendek, celana gelap, sabuk kulit, pantofel. Klip: Diam, Jalan, Lari, Lambai, Duduk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Laki-laki dewasa', 1.72, 1, kulit='#ab7850', detail=wajah(11, 'oval'), seed=11); rambut(o, 'belah'); o.B = Busana(o)
celana(o, '#2b3550', lurus=.7); kemeja(o, '#4f86c6'); sabuk(o); sepatu(o, 'pantofel', '#241812', sol='#100d0b', kasar=.35); jam_tangan(o); o.rakit()
g = rig_awal(o); g.diam(4.); g.jalan(); g.lari(); g.lambai(2.6); g.duduk(4.); simpan(o, 'laki_laki_dewasa', 'Laki-laki dewasa')
