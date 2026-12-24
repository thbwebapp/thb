"""Anak perempuan v3.0 (nyata): seragam SD putih-merah (kemeja, rok lipit merah), rambut kuncir dua berpita merah. Klip: Diam, Jalan, Lari, Lompat, Lambai, Duduk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Anak perempuan', 1.24, .08, usia=.185, berat=.42, kulit='#c79670', detail=wajah(41, 'round', anak=True), seed=41, senyum=.36, alis_tebal=.7); rambut(o, 'kuncir_dua', warna='#1a110e'); o.B = B = Busana(o); k = B.k
kaus_kaki(o, '#f4f3ef', .24); rok(o, '#b3202a', y_hem=(B.pk['kiri'][1][1] - .03 * k) / k, kembang=.075, lipit=22, dalam_lipit=.012); kemeja(o, '#eeece6', kancing_='#e9e7e0'); sabuk(o, warna='#17181b', gesper='#c9ccd0', lebar=.028); sepatu(o, 'datar', '#1b1c1f', sol='#101012', kasar=.35)
b = Bahan('ikat_rambut', '#c4202c', .7)
for c, r, sg in o.ikat: j = bubut([(.0 + r * .9, -.006), (r * 1.18, -.004), (r * 1.18, .004), (r * .9, .006)], 20, c, (sg, .35, -.15)); j.bahan = b; o.jala.append(j.kaku(o.r.idx['kepala'])); [o.jala.append(Jala((q := ubah(bola((.017 * k, .010 * k, .006 * k), sisi=12, baris=7), rotz(s2 * .5), c + np.array((sg * .006 + s2 * .012, .014, .010)) * k)).V, q.F, q.N, b).kaku(o.r.idx['kepala'])) for s2 in (-1, 1)]
o.rakit(dua_sisi=True); g = rig_awal(o); g.diam(4.); g.jalan(1.0); g.lari(.66); g.lompat(1.2, tinggi=.22); g.lambai(2.6); g.duduk(4., tinggi=.40); simpan(o, 'anak_perempuan', 'Anak perempuan')
