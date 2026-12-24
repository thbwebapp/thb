"""Guru v3.0 (nyata): guru perempuan berkerudung, blus biru tua berbintik emas, rok panjang cokelat tua, kacamata, buku di tangan kiri, tongkat penunjuk di tangan kanan. Klip: Diam, Jalan, Mengajar, Lambai."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *
o = Orang('Guru', 1.60, 0, usia=.52, kulit='#c08e68', detail=wajah(111, 'oval'), seed=111, bibir='#ad5f58'); rambut(o, 'sanggul', warna='#1c120f'); o.B = B = Busana(o); k = B.k
rk = rok(o, '#4a3226', y_hem=.10, kembang=.062); atasan(o, '#22356b', lapis=[rk], lengan=1.90, leher=('v', .050, 1.45), y_hem=B.y_pinggul - .10 * k, longgar=.014, kembang=.016, bobot=B.bobot_rok, motif=bintik(o, '#d9b04a', .042, .0040)); sabuk(o, warna='#b98f35', lebar=.026, gesper='#d8b45a', cat=polos('#b98f35', .4, .5)); sepatu(o, 'datar', '#2a1c16', sol='#15100d', kasar=.35); kacamata(o, 'oval', '#5a2a2a'); anting(o); o.rakit()
g = rig_awal(o); GL = pakai(g, 'kiri', 'buku', buku_satu('#a8322d')); GR = pakai(g, 'kanan', 'penunjuk', tongkat_tunjuk(), lepas=True)
kr = dict(di=(.150, -.17, .20), telapak=(-1, .05, .12), jari=(-.18, -.10, 1), siku=(.6, -1, -.4)); kn = dict(depan=.10, samping=.14, siku=.40, pronasi=.1); P0 = dasar_klip(g, dict(jari=GR, lengan=kn), dict(jari=GL, tangan=kr), D=4.)
T = lambda x, y, z, **e: g.pose(P0, tangan_kanan=dict(di=(x, y, z), telapak=(.35, -.75, .3), jari=(-.72, .30, .62), siku=(-.6, -1, .1)), pinggul=(0, -.16, 0), badan=(0, -.14, 0), dada=(0, -.16, 0), **e)
klip_jalur(g, 'Mengajar', 6., [(0, P0), (.9, T(-.36, .13, .36, kepala=(-.06, -.30, 0), pandang=(-.2, .05))), (1.5, T(-.36, .19, .36, kepala=(-.08, -.32, 0))), (2.1, T(-.33, .11, .38, kepala=(-.02, -.26, 0))), (2.9, T(-.34, .15, .37, kepala=(0, .28, .04))), (3.6, T(-.34, .15, .37, kepala=(.05, .30, .04))), (4.3, T(-.37, .17, .35, kepala=(-.05, -.28, 0))), (4.9, T(-.34, .10, .37, kepala=(0, .05, 0))), (6., P0)]); 
# melambai: tongkat penunjuk diselipkan di antara ibu jari kiri dan sampul buku, tangan kanan yang kosong melambai, lalu tongkat diambil lagi
y_ = satuan((0, .90, .43)); g.titip('penunjuk', 'buku', np.stack([(1., 0, 0), y_, np.cross((1., 0, 0), y_)], 1), np.array([-.0218, .014, -.020]) + .060 * y_)
lambai_titip(g, 'penunjuk', 'kanan', P0, g.pose(P0, kepala=(.20, .12, 0), dada=(.03, .12, 0), pandang=(0, -.12)), pra=(-.05, .03, .02), jarak=(-.026, 0, .004), arah=dict(telapak=(.75, -.6, -.3), jari=(.62, .1, .78), siku=(-.7, -1, -.1)))
simpan(o, 'guru', 'Guru')
