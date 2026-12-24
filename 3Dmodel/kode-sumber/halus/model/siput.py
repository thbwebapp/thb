"""Siput v2.0 (halus): siput darat bertubuh krem karamel dengan kaki perut lebar, dua tentakel mata panjang, dua tentakel peraba pendek, dan
cangkang ulir berpita cokelat-krem. Tubuh dan tentakel = satu permukaan mulus yang lentur; mata, senyum, pipi, bintik = cat.
Cangkang = tabung ulir logaritmik yang disapu sebagai mesh analitik (puncak ulir di sisi kanan siput, seperti kebanyakan siput asli), lengkap dengan
bibir mulut cangkang dan bagian dalamnya, jadi tubuh benar-benar keluar masuk dari mulut cangkang.
Tulang: akar, cangkang, badan, ekor1, ekor2, leher, kepala, mata1_*, mata2_*, peraba_*. Klip: Diam (tentakel meliuk, melihat-lihat),
Jalan (merayap dengan gelombang memanjang-memendek), Sembunyi (tentakel mengerut, tubuh masuk ke cangkang, lalu keluar lagi).
python3 siput.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from halus import *

SISI = {'kanan': -1, 'kiri': 1}
B = {'kulit': mat('#dcae78', .5), 'telapak': mat('#f3dcb4', .55), 'bintik': mat('#c08a54', .55), 'putih': mat('#ffffff', .3), 'mata': mat('#1c1412', .2), 'kilau': mat('#ffffff', .2),
     'pipi': mat('#ef9a84', .6), 'mulut': mat('#7c4630', .6), 'karamel': mat('#d58a48', .34), 'cokelat': mat('#7b4124', .34), 'krem': mat('#f6dfb2', .36), 'dalam': mat('#f1cfa6', .45)}

# ---- ukuran cangkang ulir (bidang YZ; phi dari +Z ke +Y, membesar ke depan-bawah)
C = np.array([0, .222, -.055]); RU, RT, GR, HP, PE = .128, .096, 2.25, .165, np.radians(-38)
class ModelHalus(Model):
    """Segitiga diperhalus sesuai letak: sangat halus di mata dan senyum, sisi pendek di tentakel supaya bulat sempurna."""
    rinci = (); bulat = ()
    def _perhalus_batas(s, V, F, N, res=.008):
        C = V[F].mean(1); Ls = np.max([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 0); vf = V[F].reshape(-1, 3); near = np.zeros(len(F), bool)
        for c in s.cat_list: near |= ((c['b'].d(vf).reshape(-1, 3) < 0) != (c['b'].d(C) < 0)[:, None]).any(1)
        batas = np.full(len(F), .0105)
        for p, r, L in s.rinci: batas = np.where(np.linalg.norm(C - p, axis=1) < r, L, batas)
        near &= Ls > batas
        for b, L in s.bulat: near |= (b.d(C) < .004) & (Ls > L)
        return s._pecah(V, F, N, near)
m = ModelHalus('Siput', B)
m.tulang('akar', None, (0, 0, 0)); m.tulang('cangkang', 'akar', C - (0, .06, 0))
m.tulang('badan', 'akar', (0, .155, .02)); m.tulang('ekor1', 'badan', (0, .05, -.13)); m.tulang('ekor2', 'ekor1', (0, .035, -.27))
m.tulang('leher', 'badan', (0, .075, .13)); m.tulang('kepala', 'leher', (0, .145, .27))

# ---- tubuh: kaki perut lebar meruncing ke ekor, mantel di mulut cangkang, leher, kepala
m.tambah(elips((0, .030, .02), (.098, .058, .235)), 'badan', 'kulit', k=.03, lentur=.10)
m.tambah(kapsul((0, .030, -.10), (0, .026, -.27), .066, .044), 'ekor1', 'kulit', k=.06, lentur=.10)
m.tambah(kapsul((0, .026, -.27), (0, .012, -.42), .044, .012), 'ekor2', 'kulit', k=.03, lentur=.08)
m.tambah(elips((0, .105, .035), (.078, .085, .105)), 'badan', 'kulit', k=.05, lentur=.08)                       # mantel masuk ke cangkang
m.tambah(kapsul((0, .060, .12), (0, .135, .265), .070, .056), 'leher', 'kulit', k=.06, lentur=.09)
m.tambah(elips((0, .034, .20), (.080, .045, .115)), 'leher', 'kulit', k=.05, lentur=.08)                        # telapak depan
m.tambah(elips((0, .152, .300), (.066, .060, .070)), 'kepala', 'kulit', k=.045, lentur=.06)
UJ = {}
for sn, s in SISI.items():
    a = np.array([s * .030, .190, .305]); d = np.array([s * .36, .90, .20]); d /= np.linalg.norm(d); b, c = a + d * .080, a + d * .165
    m.tulang('mata1_' + sn, 'kepala', a); m.tulang('mata2_' + sn, 'mata1_' + sn, b); UJ[sn] = (a, b, c, d)
    m.tambah(kapsul(a - d * .02, b, .0165, .0125), 'mata1_' + sn, 'kulit', k=.026, lentur=.035)
    m.tambah(kapsul(b, c - d * .012, .0125, .0115), 'mata2_' + sn, 'kulit', k=.001, lentur=.035)
    m.tambah(elips(c, .0270), 'mata2_' + sn, 'kulit', k=.012, lentur=.02)
    p = np.array([s * .043, .142, .345]); e = np.array([s * .62, -.06, .80]); e /= np.linalg.norm(e); m.tulang('peraba_' + sn, 'kepala', p)
    m.tambah(kapsul(p - e * .012, p + e * .034, .0125, .0100), 'peraba_' + sn, 'kulit', k=.018, lentur=.025); m.tambah(elips(p + e * .037, .0122), 'peraba_' + sn, 'kulit', k=.01, lentur=.02)
m.kurang(kotak((0, -.2, 0), (4, .4, 4), .001), k=.008)

# ---- cat: tepi telapak terang, bintik punggung, mata, senyum, pipi
m.cat(daerah(lambda Q: Q[:, 1] - .0150, (-.2, -.1, -.5), (.2, .06, .5)), 'telapak')
rng = np.random.default_rng(4)
for x, y, z, r in ((.075, .072, -.13, .0105), (-.078, .068, -.10, .0125), (.052, .068, -.24, .0095), (-.045, .070, -.23, .0085), (.028, .055, -.33, .0075), (-.022, .056, -.345, .006), (.072, .100, .165, .0095), (-.074, .095, .155, .0105),
                   (.070, .130, .215, .0070), (-.068, .133, .225, .0065), (.092, .062, .045, .011), (-.094, .060, .035, .010), (.0, .205, .235, .0085), (.022, .196, .205, .006), (-.024, .193, .195, .0065), (.090, .050, .115, .0075), (-.090, .052, .105, .007)):
    p = np.array([[x, y, z]]);
    for _ in range(12): p = p - m.normal(p) * m.sdf(p)[:, None]
    m.cat(elips(p[0], r), 'bintik')
for sn, s in SISI.items():
    a, b, c, d = UJ[sn]; ar = np.array([s * .10, .02, 1.]); ar /= np.linalg.norm(ar)
    m.cat(daerah(lambda Q, c=c, ar=ar: np.maximum(np.linalg.norm(Q - c, axis=1) - .036, .0065 - (Q - c) @ ar), c - .04, c + .04), 'putih')
    pu = np.array([-s * .05, .0, 1.]); pu /= np.linalg.norm(pu); m.cat(daerah(lambda Q, c=c, pu=pu: np.maximum(np.linalg.norm(Q - c - pu * .027, axis=1) - .0155, .005 - (Q - c) @ pu), c - .05, c + .05), 'mata')
    m.cat(elips(c + pu * .026 + np.array([.0052, .0066, 0]), .0052), 'kilau')
    m.cat(elips((s * .047, .171, .345), (.0135, .0100, .03)), 'pipi')
def senyum(Q):
    x, y = Q[:, 0], Q[:, 1]; return np.maximum.reduce([np.abs(y - (.1270 + 11 * x * x)) - .0027, np.abs(x) - .0235, .33 - Q[:, 2]])
m.cat(daerah(senyum, (-.04, .10, .33), (.04, .16, .42)), 'mulut')
m.perhalus = 5; m.rinci = [((0, .135, .36), .05, .0035)] + [(UJ[sn][2], .04, .0042) for sn in SISI]
m.bulat = [(kapsul(UJ[sn][0], UJ[sn][2], .030), .0095) for sn in SISI] + [(elips((SISI[sn] * .058, .140, .366), .036), .0075) for sn in SISI] + [(elips((0, .150, .300), (.075, .070, .080)), .016)]

# ---- cangkang ulir
class Cangkang(Bagian):
    """Tabung ulir logaritmik: cincin berjari-jari membesar, bibir membulat, lalu masuk kembali sebagai dinding dalam."""
    def mesh(s, res=None, segitiga=None):
        n = 44; al = 2 * np.pi * np.arange(n) / n; T, K, D_, bh = [], [], [], []
        th = np.concatenate([np.linspace(-3.6 * 2 * np.pi, -2 * np.pi, 52, endpoint=False), np.linspace(-2 * np.pi, 0, 58)])
        for t in th: T.append(t); K.append(1.); D_.append(0)
        for a in np.linspace(0, np.pi, 8): T.append(.055 * np.sin(a) + .02); K.append(1.035 - .055 * (1 - np.cos(a)) / 1.); D_.append(1 if a < 2.6 else 2)      # bibir
        for t in np.linspace(-.04, -1.9, 16): T.append(t); K.append(.925 + .10 * t / 1.9); D_.append(2)
        V = []
        for t, k in zip(T, K):
            g = GR ** (t / (2 * np.pi)); ph = PE - t; er = np.array([0, np.sin(ph), np.cos(ph)]); c = C + er * RU * g + np.array([-HP * (1 - g), 0, 0])
            V.append(c + (np.cos(al)[:, None] * er + np.sin(al)[:, None] * np.array([-1., 0, 0])) * RT * g * k)
        V = np.array(V); nr = len(V); V = V.reshape(-1, 3); F, lab = [], []; ad = np.degrees((al + np.pi / n + np.pi) % (2 * np.pi) - np.pi)
        for i in range(nr - 1):
            for j in range(n):
                j2 = (j + 1) % n; a_, b_, c_, d_ = i * n + j, i * n + j2, (i + 1) * n + j2, (i + 1) * n + j; F += [(a_, b_, c_), (a_, c_, d_)]
                q = ad[j]; x = 'karamel'
                if -14 < q < 12 or 58 < q < 74: x = 'cokelat'
                elif 12 < q < 58 or -46 < q < -14: x = 'krem' if (12 < q < 20 or 50 < q < 58 or -22 < q < -14) else 'karamel'
                if D_[i] == 1: x = 'krem'
                if D_[i] == 2: x = 'dalam'
                lab += [s.matidx[x]] * 2
        F = np.array(F); lab = np.array(lab)
        e0 = len(V); V = np.vstack([V, V[:n].mean(0)[None], V[(nr - 1) * n:nr * n].mean(0)[None]])
        F = np.vstack([F, [(j, e0, (j + 1) % n) for j in range(n)], [((nr - 1) * n + (j + 1) % n, e0 + 1, (nr - 1) * n + j) for j in range(n)]]); lab = np.concatenate([lab, [s.matidx['karamel']] * n, [s.matidx['dalam']] * n])
        fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
        for i in range(3): np.add.at(N, F[:, i], fn)
        N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
        i0 = 80 * n; pusat = V[i0:i0 + n].mean(0)
        if ((V[i0:i0 + n] - pusat) * N[i0:i0 + n]).sum() < 0: F = F[:, ::-1].copy(); N = -N
        return V, F, N, lab
ck = Cangkang(B); m.pasang(ck, 'cangkang'); YMIN = ck.mesh()[0][:, 1].min()

# ---- klip
BTG = ('badan', 'ekor1', 'ekor2', 'leher', 'kepala')
def tentakel(t, D, amp=1.):
    o = {}
    for sn, s in SISI.items():
        f = .0 if s > 0 else 1.9
        o['mata1_' + sn] = (amp * .09 * gel(t, D, 1, f), 0, amp * s * .09 * gel(t, D, 1, f + 1.1)); o['mata2_' + sn] = (amp * .16 * gel(t, D, 1, f - .8), 0, amp * s * .14 * gel(t, D, 1, f + .3))
        o['peraba_' + sn] = (amp * .16 * gel(t, D, 2, f), amp * s * .10 * gel(t, D, 1, f), 0)
    return o
def diam_o(t, D=5.0):
    return {**tentakel(t, D), 'cangkang': (.012 * gel(t, D), 0, .014 * gel(t, D, 1, 1.)), 'badan': (0, 0, 0, 0, .0015 * gel(t, D), 0), 'leher': (.045 * gel(t, D, 1, .5), .10 * gel(t, D), 0), 'kepala': (.05 * gel(t, D, 1, -.2), .15 * gel(t, D, 1, -.6), .03 * gel(t, D, 1, .4)),
            'ekor1': (0, .035 * gel(t, D, 1, .6), 0), 'ekor2': (0, .07 * gel(t, D, 1, .1), 0)}
def jalan_o(t, D=2.6):
    A = .021; g = lambda f: gel(t, D, 1, f)                      # gelombang merambat dari ekor ke kepala (geser relatif antar ruas)
    dz = {'kepala': A * .6 * g(-2.4), 'leher': A * g(-1.8), 'badan': A * .55 * g(-.9), 'ekor1': A * g(2.6), 'ekor2': A * 1.1 * g(3.1)}
    o = tentakel(t, D, .8)
    for b, v in dz.items(): o[b] = (0, 0, 0, 0, 0, v)
    o['kepala'] = (.05 * g(-1.2), .04 * g(.4), 0, 0, .004 * g(-1.6), dz['kepala']); o['leher'] = (-.03 * g(-1.4), .03 * g(1.), 0, 0, 0, dz['leher'])
    o['ekor1'] = (0, .03 * g(.3), 0, 0, 0, dz['ekor1']); o['ekor2'] = (0, .05 * g(-.4), 0, 0, 0, dz['ekor2'])
    o['cangkang'] = (.030 * g(-1.7), 0, .020 * g(-.2), 0, .0030 * gel(t, D, 2, .4), A * .55 * g(-1.15))
    return o
def sembunyi(t, D=8.0):
    e = lambda a, b, c, d: float(ss((t - a) / (b - a)) * ss((d - t) / (d - c)))
    et, ek, eb = e(.35, 1.25, 6.2, 7.6), e(.7, 1.9, 5.2, 6.7), e(1.2, 2.5, 4.5, 6.0)      # tentakel dulu, lalu kepala dan ekor, lalu seluruh tubuh; keluar urutan terbalik
    o = {k: tuple(x * (1 - .9 * ek) for x in v) for k, v in diam_o(t * 5. / D).items()}
    goy = .05 * np.sin(2 * np.pi * (t - 3.0) / .9) * float(ss((t - 2.9) / .3) * ss((4.5 - t) / .8))
    ad = {'kepala': (.35 * ek, 0, 0, 0, -.010 * ek, -.100 * ek), 'leher': (-.25 * ek, 0, 0, 0, .025 * ek, -.095 * ek), 'ekor1': (.10 * ek, 0, 0, 0, .040 * ek, .085 * ek), 'ekor2': (.15 * ek, 0, 0, 0, .010 * ek, .085 * ek),
          'cangkang': (.0, 0, goy, 0, -(YMIN - .001) * eb, 0), 'badan': (0, 0, goy, 0, -(YMIN - .001) * eb + .030 * eb, .006 * eb)}
    for sn, s in SISI.items(): ad['mata1_' + sn] = (.25 * et, 0, s * .10 * et)
    off = gabung(o, ad); sk = {'badan': 1 - .72 * eb, 'leher': 1 - .42 * ek, 'kepala': 1 - .34 * ek, 'ekor1': 1 - .35 * ek, 'ekor2': 1 - .45 * ek}
    for sn in SISI: sk['mata1_' + sn] = 1 - .62 * et; sk['mata2_' + sn] = 1 - .30 * et; sk['peraba_' + sn] = 1 - .70 * et
    return skala_tulang(off, sk)
def klip(): return [('Diam', 5.0, lambda t: gabung(diam_o(t)), True), ('Jalan', 2.6, lambda t: gabung(jalan_o(t)), True), ('Sembunyi', 8.0, sembunyi, False)]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    print('YMIN', YMIN, tulis_glb(os.path.join(out, 'siput.glb'), m, klip(), res=.0045, segitiga=9000, info={'nama': 'Siput', 'versi': '2.0', 'kategori': 'hewan'}))
