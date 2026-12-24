"""Lonceng Sekolah v2.0 (halus): lonceng perunggu berpita emas yang tergantung pada kerangka kayu beratap genteng kecil di atas alas batu,
dengan tali tarik berpilin dua warna dan pegangan kayu. Lonceng berayun pada poros besi di penjepit bawah balok, anak lonceng berayun
di dalamnya, dan tali terdiri atas lima ruas sehingga ikut melengkung lembut.
Bagian datar (kayu, batu, genteng) dibuat sebagai mesh analitik supaya benar-benar rata; tali = satu permukaan lentur.
Tulang: akar, lonceng, anak_lonceng, tali1..tali5. Klip: Diam (terayun angin pelan), Berdentang (loop berayun penuh),
Ditarik (tali ditarik, lonceng berdentang lalu berhenti perlahan).
python3 lonceng_sekolah.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from halus import *
from bentuk_putar import Bubut

B = {'kayu': mat('#a5673a', .7), 'kayu_tua': mat('#6f4226', .7), 'batu': mat('#b9b6ad', .85), 'batu_tua': mat('#8f8c84', .85),
     'genteng': mat('#c8553a', .7), 'bubungan': mat('#9c3b29', .7), 'perunggu': mat('#c98a34', .32, .35), 'emas': mat('#f2c65a', .28, .35),
     'dalam': mat('#7a5120', .5, .2), 'besi': mat('#4d545e', .4, .4), 'tali': mat('#efe3c4', .85), 'tali_merah': mat('#d8483c', .8)}

PV = np.array([0, 1.50, 0.])                                     # poros lonceng
PA = np.array([0, 1.375, 0.])                                    # gantungan anak lonceng
XP = .52                                                         # letak tiang
m = Model('Lonceng Sekolah', B)
m.tulang('akar', None, (0, 0, 0)); m.tulang('lonceng', 'akar', PV); m.tulang('anak_lonceng', 'lonceng', PA)
YT = [.925, .83, .735, .64, .545, .45]                           # sambungan ruas tali
for i in range(5): m.tulang('tali%d' % (i + 1), 'anak_lonceng' if i == 0 else 'tali%d' % i, (0, YT[i], 0))

# ---- bagian kaku berbentuk mesh analitik (permukaan rata benar-benar rata, sudut membulat mulus)
def normal_mulus(V, F):
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], fn)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
class Balok(Bagian):
    """Balok bersudut bulat (c pusat, uk ukuran, rad jari-jari sudut, R rotasi) tanpa marching cubes."""
    def __init__(s, bahan, c, uk, rad, R=None, n=4):
        super().__init__(B); s.a = (bahan, np.asarray(c, float), np.asarray(uk, float) / 2 - rad, rad, np.eye(3) if R is None else np.asarray(R, float), n)
    def mesh(s, res=None, segitiga=None):
        bahan, c, h, rad, R, n = s.a; la = np.linspace(0, np.pi / 2, n); V, N = [], []
        lat = [(-np.pi / 2 + x, -1) for x in la] + [(x, 1) for x in la]; lon = [(q * np.pi / 2 + x, q) for q in range(4) for x in la]
        SG = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
        for t, sy in lat:
            for p, q in lon:
                nr = np.array([np.cos(t) * np.cos(p), np.sin(t), np.cos(t) * np.sin(p)]); V.append(np.array([SG[q][0], sy, SG[q][1]]) * h + nr * rad); N.append(nr)
        nl, nk = len(lat), len(lon); F = []
        for i in range(nl - 1):
            for k in range(nk):
                a_, b_, c_, d_ = i * nk + k, i * nk + (k + 1) % nk, (i + 1) * nk + (k + 1) % nk, (i + 1) * nk + k; F += [(a_, c_, b_), (a_, d_, c_)]
        for i, sg in ((0, 1), (nl - 1, -1)):                     # sisi bawah dan atas
            q = [i * nk + j * n for j in range(4)]; F += [(q[0], q[1], q[2])[::sg], (q[0], q[2], q[3])[::sg]]
        V, N, F = np.array(V), np.array(N), np.array(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        ok = np.linalg.norm(fn, axis=1) > 1e-12; F, fn = F[ok], fn[ok]; bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]
        return c + V @ R.T, F, N @ R.T, np.full(len(F), s.matidx[bahan])
def balok(bahan, c, uk, rad, R=None, n=4): m.pasang(Balok(bahan, c, uk, rad, R, n), 'akar')
def miring(bahan, a, b, l, t, rad, up=(0, 0, 1)):                 # balok dari a ke b
    a, b = np.array(a, float), np.array(b, float); balok(bahan, (a + b) / 2, (l, np.linalg.norm(b - a), t), rad, sumbu(b - a, up))

# ---- kerangka: alas batu bertingkat, dua tiang, balok, penyangga miring, balok bubungan, kaso
balok('batu', (0, .05, 0), (1.46, .10, .84), .024, n=6)
balok('batu', (0, .13, 0), (1.27, .09, .60), .022, n=6)
for s in (-1, 1):
    balok('batu_tua', (s * XP, .205, 0), (.19, .12, .19), .026, n=6)
    balok('kayu', (s * XP, 1.10, 0), (.10, 1.76, .10), .018, n=5)
    for y in (.315, 1.44): balok('besi', (s * XP, y, 0), (.110, .034, .110), .012)                      # pita besi
    miring('kayu', (s * (XP - .02), 1.34, 0), (s * (XP - .27), 1.625, 0), .055, .055, .014)             # penyangga miring
    for z in (-1, 1): miring('kayu_tua', (s * XP, 2.000, z * .02), (s * XP, 1.722, z * .455), .055, .055, .014)     # kaso
    for z in (-1, 1): m.pasang(Bubut(B, [(0, -.012, 'besi'), (.017, -.010, 'besi'), (.0175, .002, 'besi'), (.013, .008, 'besi'), (0, .010, 'besi')], c=(s * XP, 1.655, z * .056), sumbu=(0, 0, z), sisi=20), 'akar')
balok('kayu', (0, 1.655, 0), (1.30, .115, .084), .018, n=5)
balok('kayu_tua', (0, 1.990, 0), (1.42, .07, .07), .018)
for z in (-1, 1): balok('kayu_tua', (0, 1.755, z * .385), (1.42, .045, .045), .012, rotx(z * .57))      # gording bawah

# ---- atap genteng: tiap sisi lima baris genteng bergelombang yang saling menumpuk
SL = np.arctan2(.278, .435); LEB = .75; LB_ = .112; NB = 5; LA = LB_ * NB; YA = 2.052
class Genteng(Bagian):
    def mesh(s, res=None, segitiga=None):
        O_, v, n, w0, z = s.a; nu = 14 * 6 + 1; U = np.linspace(-LEB, LEB, nu)
        prof = [(-.030, .004, 1), (.03, .0085, 1), (.075, .012, 1), (.106, .0145, 1)] + [(.106 + .0085 * np.sin(a), .006 + .0085 * np.cos(a), 1) for a in np.linspace(.4, np.pi, 5)] + [(.03, -.006, 1), (-.030, -.008, 1)]
        np_ = len(prof); V = []
        for w, h, g in prof:
            V.append(O_ + np.outer(U, (1, 0, 0)) + v * (w0 + w) + np.outer(h + .0100 * g * np.cos(2 * np.pi * U / (2 * LEB / 14)), n))
        V = np.array(V).reshape(-1, 3); F = []
        for i in range(np_):
            for k in range(nu - 1):
                j = (i + 1) % np_; F += [(i * nu + k, i * nu + k + 1, j * nu + k + 1), (i * nu + k, j * nu + k + 1, j * nu + k)]
        F = np.array(F)
        if z > 0: F = F[:, ::-1]
        N = normal_mulus(V, F)
        if (N[np_ // 4 * nu + nu // 2] @ n) < 0: F = F[:, ::-1]; N = -N
        VV, NN, FF = [V], [N], [F]; b = len(V)
        for k, sx in ((0, -1), (nu - 1, 1)):                     # tutup samping
            e = V[k::nu]; VV += [e, e.mean(0)[None]]; NN.append(np.tile([sx, 0., 0.], (np_ + 1, 1))); f = np.array([(b + i, b + (i + 1) % np_, b + np_) for i in range(np_)])
            t = np.vstack(VV); nn = np.cross(t[f[:, 1]] - t[f[:, 0]], t[f[:, 2]] - t[f[:, 0]]).sum(0)[0]; FF.append(f if nn * sx > 0 else f[:, ::-1]); b += np_ + 1
        F = np.vstack(FF).copy(); return np.vstack(VV), F, np.vstack(NN), np.full(len(F), s.matidx['genteng'])
for z in (-1, 1):
    n = np.array([0, np.cos(SL), z * np.sin(SL)]); v = np.array([0, -np.sin(SL), z * np.cos(SL)]); O_ = np.array([0, YA, 0.])
    R = np.stack([(1, 0, 0), n, np.cross((1, 0, 0), n)], 1)
    balok('kayu_tua', O_ + v * (LA / 2 - .01) - n * .020, (2 * LEB - .03, .020, LA - .01), .008, R)        # papan alas genteng
    for j in range(NB): g = Genteng(B); g.a = (O_, v, n, LB_ * j, z); m.pasang(g, 'akar')
pr = [(0, -.79, 'bubungan'), (.030, -.787, 'bubungan'), (.047, -.776, 'bubungan')]                       # bubungan bersambung
for j in range(8):
    x0 = -.77 + j * .1925; pr += [(.050, x0, 'bubungan'), (.0505, x0 + .008, 'bubungan'), (.048, x0 + .016, 'bubungan'), (.043, x0 + .024, 'bubungan'), (.0425, x0 + .10, 'bubungan'), (.043, x0 + .172, 'bubungan'), (.047, x0 + .182, 'bubungan')]
pr += [(.050, .770, 'bubungan'), (.047, .778, 'bubungan'), (.030, .787, 'bubungan'), (0, .79, 'bubungan')]
m.pasang(Bubut(B, pr, c=(0, YA + .012, 0), sumbu=(1, 0, 0), sisi=22), 'akar')

# ---- penjepit poros di bawah balok
pj = Bagian(B, res=.0032, segitiga=1400); pj.perhalus = 0
balok('besi', (0, 1.594, 0), (.13, .018, .15), .005)
for z in (-1, 1): balok('besi', (0, 1.544, z * .043), (.052, .115, .014), .005)
pj.tambah(silinder(PV - (0, 0, .066), PV + (0, 0, .066), .0125, .004), None, 'besi', k=.004)
for z in (-1, 1): pj.tambah(silinder(PV + (0, 0, z * .052), PV + (0, 0, z * .064), .022, .004), None, 'besi', k=.004)
m.pasang(pj, 'akar')

# ---- lonceng: benda putar (profil halus) + mahkota bercincin
P = [(.0, -.122), (.045, -.124), (.082, -.134), (.108, -.158), (.121, -.200), (.128, -.260), (.137, -.325), (.152, -.385), (.172, -.435), (.192, -.468), (.203, -.4775), (.2125, -.473),
     (.2140, -.460), (.2060, -.442), (.1880, -.408), (.1700, -.362), (.1565, -.300), (.1480, -.235), (.1400, -.172), (.1220, -.128), (.0900, -.104), (.0480, -.0945), (.0, -.092)]
def halus(P, n=5):
    P = np.array(P); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); T = np.concatenate([np.linspace(t[i], t[i + 1], n, endpoint=False) for i in range(len(t) - 1)] + [[t[-1]]])
    return np.array([[max(kunci(x, list(zip(t, P[:, 0]))), 0), kunci(x, list(zip(t, P[:, 1])))] for x in T])
Q = halus(P, 3); iz = int(np.argmin(Q[:, 1])); prof = []
for i, (r, h) in enumerate(Q):
    bh = 'dalam' if i < iz - 2 else 'perunggu'
    if i >= iz and (-.437 < h < -.412 or -.402 < h < -.394 or -.190 < h < -.168): bh = 'emas'
    prof.append((0. if i in (0, len(Q) - 1) else r, h, bh))
m.pasang(Bubut(B, prof, c=PV, sisi=56), 'lonceng')
mh = Bagian(B, res=.003, segitiga=2200); mh.perhalus = 0
mh.tambah(torus(PV, .027, .0115, np.stack([[1, 0, 0], [0, 0, 1], [0, 1, 0]], 1)), None, 'perunggu', k=.004)
mh.tambah(kapsul(PV - (0, .034, 0), PV - (0, .098, 0), .017, .024), None, 'perunggu', k=.014)
mh.tambah(elips(PV - (0, .098, 0), (.062, .015, .062)), None, 'emas', k=.012)
m.pasang(mh, 'lonceng')

# ---- anak lonceng: batang, bola, ekor tempat tali diikat
al = Bagian(B, res=.0032, segitiga=2200); al.perhalus = 0
al.tambah(elips(PA + (0, .004, 0), .017), None, 'besi', k=.004)
al.tambah(kapsul(PA, (0, 1.05, 0), .0085, .0105), None, 'besi', k=.006)
al.tambah(elips((0, 1.035, 0), (.042, .048, .042)), None, 'besi', k=.012)
al.tambah(kapsul((0, 1.0, 0), (0, .950, 0), .011, .0095), None, 'besi', k=.012)
al.tambah(torus((0, .932, 0), .0165, .0062, np.stack([[1, 0, 0], [0, 0, 1], [0, 1, 0]], 1)), None, 'besi', k=.006)
m.pasang(al, 'anak_lonceng')

# ---- tali berpilin (cat spiral) lima ruas, ujungnya pegangan kayu
RT = .0135
def pilin(Q):
    a = np.arctan2(Q[:, 0], Q[:, 2]); f = (Q[:, 1] / .062 + a / (2 * np.pi)) % 1.
    return (np.abs(f - .5) - .17) * .045
for i in range(5): m.tambah(kapsul((0, YT[i], 0), (0, YT[i + 1], 0), RT), 'tali%d' % (i + 1), 'tali', k=.004, lentur=.045)
m.tambah(elips((0, YT[0] - .004, 0), (.021, .019, .021)), 'tali1', 'tali', k=.012, lentur=.02)               # simpul
m.cat(daerah(pilin, (-.03, .4, -.03), (.03, YT[0] - .024, .03)), 'tali_merah')
m.tambah(kapsul((0, .452, 0), (0, .372, 0), .024, .028), 'tali5', 'kayu_tua', k=.010, lentur=.02)
m.tambah(elips((0, .352, 0), (.034, .026, .034)), 'tali5', 'kayu', k=.014, lentur=.02)
m.cat(daerah(lambda Q: np.maximum(Q[:, 1] - .476, .39 - Q[:, 1])), 'kayu_tua'); m.cat(daerah(lambda Q: np.abs(Q[:, 1] - .415) - .009), 'emas'); m.cat(daerah(lambda Q: Q[:, 1] - .372), 'kayu')
m.perhalus = 0

# ---- klip: semua gerak di bidang XY (rz). Tulang tali diberi sudut DUNIA lalu diubah ke sudut lokal
def susun(b, a, w):
    """b = sudut lonceng, a = sudut anak lonceng relatif, w = 5 sudut dunia ruas tali."""
    o = {'lonceng': (0, 0, b), 'anak_lonceng': (0, 0, a)}; induk = a + b
    for i, x in enumerate(w): o['tali%d' % (i + 1)] = (0, 0, x - induk); induk = x
    return o
def diam(t, D=4.0):
    return susun(.022 * gel(t, D), .035 * gel(t, D, 1, -.8), [.030 * gel(t, D, 1, -.9 - .35 * i) * (1 + .15 * i) for i in range(5)])
AB, AA_ = .34, .375
def tumbuk(x): return np.tanh(1.5 * x) / np.tanh(1.5)            # anak lonceng menempel sebentar di dinding
def dentang(t, D, amp=1.):
    ph = 2 * np.pi * t / D
    return susun(AB * amp * np.sin(ph), AA_ * min(1., amp * 1.1) * tumbuk(np.sin(ph - 1.15)), [amp * (.23 - .02 * i) * np.sin(ph - .55 - .42 * i) for i in range(5)])
DB = 1.8
def ditarik(t, D=9.0):
    """Tali ditarik ke bawah kiri dua kali, lonceng berayun, lalu mereda sampai diam."""
    e = ss(t / 1.6) * ss((D - t) / 5.6); dg = dentang(t, DB, 1.)
    tarik = kunci(t, [(0, 0), (.45, 1), (.95, 0), (1.8, 0), (2.25, .8), (2.8, 0), (D, 0)])
    dm = diam(t * 4. / D * 2); o = {k: tuple(dm[k][i] * (1 - e) + dg[k][i] * e for i in range(3)) for k in dm}
    for i in range(5): v = o['tali%d' % (i + 1)]; o['tali%d' % (i + 1)] = (v[0], v[1], v[2] + tarik * (.10 if i == 0 else .035))
    return gabung(o)
def klip():
    return [('Diam', 4.0, lambda t: gabung(diam(t)), True), ('Berdentang', DB, lambda t: gabung(dentang(t, DB)), True), ('Ditarik', 9.0, ditarik, False)]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    print(tulis_glb(os.path.join(out, 'lonceng_sekolah.glb'), m, klip(), res=.0034, segitiga=6500,
                    info={'nama': 'Lonceng Sekolah', 'versi': '2.0', 'kategori': 'benda'}))
