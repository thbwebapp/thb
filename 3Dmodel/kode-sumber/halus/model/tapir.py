"""Tapir v2.0 (halus): tapir Asia (tenuk) bertubuh gempal, hitam di depan dan kaki dengan pelana putih di punggung sampai pantat,
moncong berbelalai pendek yang lentur, telinga bulat berujung putih, kaki pendek berkuku, dan ekor sangat pendek.
Badan, leher, kepala, belalai, kaki = satu permukaan mulus (sendi lentur); pelana, mata, lubang hidung, mulut, kuku = cat.
Tulang: akar, pinggul, badan, leher, kepala, rahang, belalai1, belalai2, telinga_*, ekor, paha_/betis_/kaki_ x (depan|belakang) x (kanan|kiri).
Klip: Diam (bernapas, telinga berkibas, belalai bergerak), Jalan (langkah), Mengendus (menunduk mengendus tanah lalu mengangkat belalai).
python3 tapir.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from halus import *
from hewan_halus import *

BAHAN = {'hitam': mat('#41444e', .78), 'putih_bulu': mat('#eceae4', .8), 'abu': mat('#6e717b', .75), 'kuku': mat('#8d8578', .5), 'mata': mat('#120d0c', .22),
         'iris': mat('#5b3a22', .3), 'kilau': mat('#ffffff', .3), 'hidung': mat('#17161a', .5), 'dalam': mat('#c08a86', .7), 'mulut': mat('#17161a', .6)}


class ModelWajah(Model):
    """Pemecahan segitiga ekstra HANYA di sekitar kepala (mata, hidung, garis mulut tetap tajam)."""
    pusat = None; radius = .2; lanjut = 1; bulat = 0.
    def mesh(s, res=.008, segitiga=20000, chunk=400000):
        s._lvl = 0; return super().mesh(res, segitiga, chunk)
    def _perhalus_batas(s, V, F, N, res=.008):
        s._lvl += 1
        if s._lvl <= s.lanjut: return super()._perhalus_batas(V, F, N, res)
        C = V[F].mean(1); L = np.linalg.norm(V[F[:, 0]] - V[F[:, 1]], axis=1)
        near = np.zeros(len(F), bool)
        for c in s.cat_list:
            dc = c['b'].d(C); near |= np.abs(dc) < L * .7
            dv = c['b'].d(V[F].reshape(-1, 3)).reshape(-1, 3)
            near |= ((dv < 0) != (dc < 0)[:, None]).any(1)
        near &= (L > res * .4) & (np.linalg.norm(C - s.pusat, axis=1) < s.radius)
        Ls = np.max([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 0)
        near |= (np.linalg.norm(C - s.pusat, axis=1) < s.bulat) & (Ls > .019)          # siluet moncong dan telinga tetap bulat
        return s._pecah(V, F, N, near)


m = ModelWajah('Tapir', BAHAN)
m.tulang('akar', None, (0, 0, 0)); m.tulang('pinggul', 'akar', (0, .76, -.38)); m.tulang('badan', 'pinggul', (0, .76, .12))
N0, N1 = np.array([0, .84, .62]), np.array([0, .955, .90])
m.tulang('leher', 'badan', N0); m.tulang('kepala', 'leher', N1)
P0 = np.array([0, .985, 1.0]); hd = np.array([0, -.40, .92]); hd /= np.linalg.norm(hd); R = sumbu(hd, (0, 1, 0))
def Hk(x, y, z): return P0 + R[:, 0] * x + R[:, 1] * y + R[:, 2] * z      # x lateral, y ke moncong, z ke dahi
m.tulang('rahang', 'kepala', Hk(0, .05, -.075))
B0, B1, B2 = Hk(0, .275, .030), Hk(0, .375, .012), Hk(0, .455, -.045)
m.tulang('belalai1', 'kepala', B0); m.tulang('belalai2', 'belalai1', B1)
TEL = {sn: Hk(s * .092, -.075, .105) for sn, s in SISI.items()}
for sn in SISI: m.tulang('telinga_' + sn, 'kepala', TEL[sn])
m.tulang('ekor', 'pinggul', (0, .86, -.80))

# ---- badan gempal: bahu, perut, pantat bulat sedikit lebih tinggi
m.tambah(elips((0, .735, .40), (.255, .300, .40)), 'badan', 'hitam', k=.12, lentur=.2)
m.tambah(elips((0, .700, .02), (.295, .325, .56)), 'badan', 'hitam', k=.16, lentur=.25)
m.tambah(elips((0, .765, -.44), (.275, .310, .40)), 'pinggul', 'hitam', k=.16, lentur=.22)
m.tambah(kapsul(N0 - (0, .03, .10), N1, .215, .150), 'leher', 'hitam', k=.13, lentur=.17)
m.tambah(elips((0, 1.03, .70), (.075, .085, .24), rotx(-.38)), 'leher', 'hitam', k=.12, lentur=.15)        # tengkuk berjambul rendah
# ---- kepala: tengkorak, pipi, moncong, rahang, belalai pendek
m.tambah(elips(Hk(0, 0, .010), (.122, .175, .130), R), 'kepala', 'hitam', k=.09, lentur=.1)
m.tambah(elips(Hk(0, .15, .000), (.092, .170, .098), R), 'kepala', 'hitam', k=.08, lentur=.08)
for s in (-1, 1):
    m.tambah(elips(Hk(s * .055, .04, -.055), (.065, .115, .080), R), 'kepala', 'hitam', k=.06, lentur=.06)
    m.tambah(elips(Hk(s * .078, .105, .052), (.034, .050, .030), R), 'kepala', 'hitam', k=.045, lentur=.05)  # tonjolan alis
m.tambah(kapsul(Hk(0, .06, -.085), Hk(0, .285, -.078), .060, .036), 'rahang', 'hitam', k=.035, lentur=.05)
m.tambah(kapsul(Hk(0, .17, .022), B0, .078, .064), 'kepala', 'hitam', k=.06, lentur=.06)
m.tambah(kapsul(B0, B1, .064, .050), 'belalai1', 'hitam', k=.035, lentur=.085)
m.tambah(kapsul(B1, B2, .050, .042), 'belalai2', 'hitam', k=.03, lentur=.080)
# ---- telinga bulat
UJ = {}
for sn, s in SISI.items():
    d = R @ np.array([s * .42, -.30, .86]); d /= np.linalg.norm(d); dp = R @ np.array([s * .55, .80, .10]); Rt = sumbu(d, dp); c = TEL[sn] + d * .075; UJ[sn] = (c, d, Rt)
    m.tambah(kapsul(TEL[sn] - d * .01, TEL[sn] + d * .03, .036, .036), 'telinga_' + sn, 'hitam', k=.03, lentur=.04)
    m.tambah(elips(c, (.052, .068, .021), Rt), 'telinga_' + sn, 'hitam', k=.025, lentur=.03)
m.tambah(kapsul((0, .870, -.77), (0, .735, -.885), .042, .024), 'ekor', 'hitam', k=.06, lentur=.05)
# ---- kaki pendek kokoh dengan jari berkuku
for sn, s in SISI.items():
    kaki_hewan(m, 'depan', sn, [(s * .165, .66, .44), (s * .170, .46, .39), (s * .170, .235, .425), (s * .170, 0, .435)], [.135, .092, .068, .062], 'badan', 'hitam', 'hitam', (.074, .045, .080), k_lebur=.045)
    kaki_hewan(m, 'belakang', sn, [(s * .165, .69, -.46), (s * .175, .47, -.38), (s * .172, .255, -.530), (s * .172, 0, -.505)], [.165, .108, .066, .060], 'pinggul', 'hitam', 'hitam', (.072, .045, .080), k_lebur=.045)
    for lt, z0, xs in (('depan', .435, (-.046, 0, .046)), ('belakang', -.505, (-.044, 0, .044))):
        for x in xs:
            p = np.array([s * (.170 if lt == 'depan' else .172) + x, .026, z0 + .083 - 6 * x * x]); m.tambah(elips(p, (.025, .030, .036)), 'kaki_%s_%s' % (lt, sn), 'hitam', k=.016, lentur=.02)
            m.cat(elips(p + (x * .12, -.004, .026), (.0205, .024, .028)), 'kuku')
m.kurang(kotak((0, -.2, 0), (6, .4, 6), .001), k=.010)

# ---- cat: pelana putih, ujung telinga, wajah
def pelana(Q):
    x, y, z = np.abs(Q[:, 0]), Q[:, 1], Q[:, 2]
    depan = z - (.235 + .075 * np.sin(y * 7.5 - 4.6)); bawah = .470 + .175 * ss((-z - .20) / .32) + .015 * np.sin(z * 14) - y
    return np.maximum(smax(depan, bawah, .10), -.86 - z) * .85
m.cat(daerah(pelana, (-.6, .3, -1.2), (.6, 1.3, .6)), 'putih_bulu')
m.cat(kapsul((0, .800, -.838), (0, .735, -.885), .043, .034), 'hitam')                                   # ujung ekor gelap
for sn, s in SISI.items():
    c, d, Rt = UJ[sn]
    sg = np.sign((R @ np.array([0, 1., 0])) @ Rt[:, 2])
    m.cat(daerah(lambda Q, c=c, d=d: np.maximum(.040 - (Q - c) @ d, np.linalg.norm(Q - c, axis=1) - .10), c - .1, c + .1), 'putih_bulu')
    m.cat(elips(c + Rt[:, 2] * sg * .021 - d * .006, (.031, .040, .013), Rt), 'dalam')
    e = Hk(s * .104, .108, .040)
    m.cat(elips(e, (.032, .032, .029), R), 'abu')
    m.cat(elips(e, (.032, .0245, .0230), R), 'mata')
    m.cat(elips(e + R @ np.array([s * .004, .006, .0090]), (.024, .0072, .0072), R), 'kilau')
    dn = (B2 - B1) / np.linalg.norm(B2 - B1); m.cat(elips(B2 + dn * .036 + np.array([s * .0165, .004, 0]), (.0095, .013, .013)), 'hidung')
    m.cat(daerah(lambda Q, s=s: (lambda q: np.maximum.reduce([np.abs(q[:, 2] + .054 + .10 * (q[:, 1] - .22) ** 2 * 6) - .0036, .125 - q[:, 1], q[:, 1] - .318]))((Q - P0) @ R), Hk(0, .2, -.05) - .25, Hk(0, .2, -.05) + .25), 'mulut')
m.perhalus = 3; m.pusat = Hk(0, .15, 0); m.radius = .42; m.bulat = .33
def bobot_muka(m, V, J4, W4):
    """Belalai melengkung bertahap sepanjang moncong; rahang bawah terpisah halus dari bibir atas."""
    b = {n: i for i, n in enumerate(m.names)}; idx = [b[n] for n in ('kepala', 'rahang', 'belalai1', 'belalai2')]
    q = (V - P0) @ R; tot = np.where(np.isin(J4, idx), W4, 0).sum(1); w = np.zeros((len(V), len(m.names)))
    for j in range(4): np.add.at(w, (np.arange(len(V)), J4[:, j].astype(int)), W4[:, j])
    y, z = q[:, 1], q[:, 2]
    rh = ss((-.030 - z) / .050) * ss((y - .03) / .14) * (1 - ss((y - .322) / .022)); bl = ss((y - .15) / .21) * (1 - rh); b2 = bl * ss((y - .30) / .15)
    f = np.where((tot > .5) & (y > .02), 1., 0.); baru = np.stack([1 - rh - bl, rh, bl - b2, b2], 1)
    for i, j in enumerate(idx): w[:, j] = np.where(f > 0, baru[:, i] * tot, w[:, j])
    top = np.argsort(-w, 1)[:, :4]; w4 = np.take_along_axis(w, top, 1); return top.astype(np.uint8), w4 / w4.sum(1, keepdims=True)
m.kait_bobot = [bobot_muka]

# ---- klip
KAKI = ['kaki_depan_kanan', 'kaki_depan_kiri', 'kaki_belakang_kanan', 'kaki_belakang_kiri']
def kibas(t, a, b): return float(ss((t - a) / .25) * ss((b - t) / .30) * np.sin(2 * np.pi * (t - a) / .46))
def diam(t, D=4.0):
    return {'badan': (.012 * gel(t, D), 0, 0), 'pinggul': (0, 0, .008 * gel(t, D, 1, .6)), 'leher': (.03 * gel(t, D, 1, .4), .05 * gel(t, D, 1, 1.0), 0),
            'kepala': (.035 * gel(t, D, 1, .8), .06 * gel(t, D, 1, 1.5), .02 * gel(t, D, 1, .9)), 'rahang': (.012 + .012 * gel(t, D, 2), 0, 0),
            'belalai1': (.07 * gel(t, D, 2, .3), .10 * gel(t, D, 1, 2.0), 0), 'belalai2': (.12 * gel(t, D, 2, -.4), .14 * gel(t, D, 1, 1.4), 0),
            'telinga_kanan': (.05 * gel(t, D), 0, .10 * gel(t, D, 1, .5) + .24 * kibas(t, .9, 1.85)), 'telinga_kiri': (.05 * gel(t, D, 1, 1.4), 0, -.10 * gel(t, D, 1, 1.7) - .24 * kibas(t, 2.2, 3.15)),
            'ekor': (.05 * gel(t, D, 2), 0, .22 * gel(t, D, 2, .4))}
def jalan(t, D=1.5):
    o = pose_jalan4(t, D, kaki_list(m), .30, 'langkah', .85)
    return gabung(o, {'badan': (.012 * gel(t, D, 2), .02 * gel(t, D), .025 * gel(t, D)), 'pinggul': (0, .03 * gel(t, D, 1, 2.), .025 * gel(t, D, 1, .5)),
                      'leher': (.05 + .03 * gel(t, D, 2, 1), .03 * gel(t, D), 0), 'kepala': (.03 - .035 * gel(t, D, 2, .4), .02 * gel(t, D, 1, .6), 0), 'rahang': (.012, 0, 0),
                      'belalai1': (.07 * gel(t, D, 2, -.4), .05 * gel(t, D), 0), 'belalai2': (.10 * gel(t, D, 2, -1.1), .08 * gel(t, D, 1, -.6), 0), 'ekor': (.08, 0, .25 * gel(t, D, 2)),
                      'telinga_kanan': (.06 * gel(t, D, 2), 0, .07 * gel(t, D, 2, .4)), 'telinga_kiri': (.06 * gel(t, D, 2, .5), 0, -.07 * gel(t, D, 2, 1.1))})
def mengendus(t, D=8.0):
    e = float(ss((t - .2) / 1.4) * ss((4.7 - t) / 1.2)); u = float(ss((t - 4.3) / 1.1) * ss((D - .3 - t) / 1.1))       # e = menunduk, u = belalai diangkat
    en = float(ss((t - 1.3) / .5) * ss((4.0 - t) / .5)); un = float(ss((t - 5.1) / .4) * ss((7.0 - t) / .5))
    add = {'badan': (.07 * e - .03 * u, 0, 0), 'leher': (.62 * e - .16 * u, .12 * e * gel(t, 2.8, 1, 0.) * en, 0), 'kepala': (.34 * e - .30 * u, .10 * gel(t, 2.8, 1, -.5) * en, 0), 'rahang': (.16 * u, 0, 0),
           'belalai1': (-.12 * e - .42 * u + .10 * gel(t, .62) * en + .07 * gel(t, .55) * un, .16 * gel(t, 1.25) * en, 0),
           'belalai2': (-.10 * e - .46 * u + .16 * gel(t, .62, 1, -.8) * en + .10 * gel(t, .55, 1, -.8) * un, .20 * gel(t, 1.25, 1, -.7) * en, 0),
           'paha_depan_kanan': (-.16 * e, 0, 0), 'betis_depan_kanan': (.22 * e, 0, 0), 'kaki_depan_kanan': (-.06 * e, 0, 0), 'paha_depan_kiri': (.10 * e, 0, 0), 'betis_depan_kiri': (-.05 * e, 0, 0), 'kaki_depan_kiri': (-.05 * e, 0, 0),
           'telinga_kanan': (-.12 * u + .10 * e, 0, .12 * e), 'telinga_kiri': (-.12 * u + .10 * e, 0, -.12 * e), 'ekor': (.1 * (e + u), 0, .2 * gel(t, 1.0) * (en + un))}
    return gabung(diam(t * 4.0 / D), add)
def klip(): return [('Diam', 4.0, lambda t: gabung(diam(t)), True), ('Jalan', 1.5, jalan, True), ('Mengendus', 8.0, mengendus, False)]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    print(tulis_glb(os.path.join(out, 'tapir.glb'), m, klip(), res=.0085, segitiga=16000, ground=(KAKI, m.bind[KAKI[0]][1, 3]),
                    info={'nama': 'Tapir', 'versi': '2.0', 'kategori': 'hewan'}))
