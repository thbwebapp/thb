"""Dokter v3.0 (nyata): jas putih berkelepak di atas kemeja biru muda berdasi, stetoskop, papan jepit di tangan kiri, pena di tangan kanan. Klip: Diam, Jalan, Memeriksa, Lambai."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Dokter', 1.74, 1, usia=.55, kulit='#b88560', detail=wajah(101, 'rectangular'), seed=101); rambut(o, 'belah'); o.B = B = Busana(o); k = B.k
celana(o, '#39414f', lurus=.8); bj = kemeja(o, '#a9c6e6', lengan=1.95, saku_=()); dasi(o, '#8a2433', motif=[(lambda P, i: np.abs(((P[:, 0] * .8 + P[:, 1]) / (.026 * k)) % 1. - .5) * .026 * k - .003 * k, '#c9a14a')]); jas(o, '#efeee9', lapis=[bj]); stetoskop(o); sepatu(o, 'pantofel', '#1b1512', sol='#0f0d0c', kasar=.35); kacamata(o, 'kotak'); o.rakit()
g = rig_awal(o); GL = pakai(g, 'kiri', 'papan', papan_jepit()); GR = pakai(g, 'kanan', 'pena', pena(), lepas=True)
kr = lambda x=.125, y=-.13, z=.255, ty=.30: g.ik_alat('papan', (x, y, z), (0, 1, -ty), (-.45, .18, .85), siku=(.6, -1, -.4), kaku=2); kn = lambda x, y, z: g.ik_alat('pena', (x, y, z), (.32, -.80, .38), telapak=(.7, -.6, -.1), jari=(.35, -.25, .9), siku=(-.8, -1, -.2)); sm = dict(depan=.12, samping=.14, siku=.55, pronasi=.4)
P0 = dasar_klip(g, dict(jari=GR, lengan=sm), dict(jari=GL, tangan=kr())); A = P0
def tulis_(x, y, **e): return g.pose(P0, tangan_kiri=kr(.06, -.10, .29, .55), tangan_kanan=kn(x, y, .345), kepala=(.22, .06, 0), leher=(.10, 0, 0), dada=(.05, 0, 0), pandang=(0, -.15), **e)
lh = g.pose(P0, tangan_kiri=kr(.06, -.10, .29, .55), tangan_kanan=dict(di=(-.17, -.05, .30), telapak=(.6, .5, .2), jari=(.5, .5, .8)), kepala=(-.02, -.10, .06), badan=(.03, 0, 0))
klip_jalur(g, 'Memeriksa', 6., [(0, A), (.8, tulis_(-.045, -.045)), (1.2, tulis_(-.01, -.050)), (1.6, tulis_(.03, -.045)), (1.95, tulis_(-.04, -.062)), (2.4, tulis_(.02, -.066)), (3.1, lh), (3.7, g.pose(lh, kepala=(.10, -.08, .04))), (4.2, g.pose(lh, kepala=(-.03, -.10, .06))), (5.0, lh), (6., A)]); 
# melambai: pena diselipkan di saku dada jas, tangan kanan yang kosong melambai, lalu pena diambil lagi
g.titip_saku('pena', .092 * k, B.y_dada + .055 * k, .045, masuk=.088); lambai_titip(g, 'pena', 'kanan', P0, g.pose(P0, kepala=(.24, .16, 0), pandang=(.1, -.2)), pra=(-.03, .04, .07), jarak=(-.004, .062, .014), geser_ambil=.12, arah=dict(kaku=.5, telapak=(.25, -.45, -.9), jari=(.85, -.1, -.35), siku=(-.5, -1, .1)))
simpan(o, 'dokter', 'Dokter')
