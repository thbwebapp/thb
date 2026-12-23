"""Merak v2.0 (halus): burung merak jantan berleher biru, dada toska, punggung hijau dengan batas warna berlekuk seperti lapisan bulu,
jambul kipas biru di kepala, muka bergaris putih, sayap berpalang cokelat krem, dan ekor hias panjang berisi 34 helai bulu bermata
(nila, toska, perunggu, emas, hijau). Badan, leher, kepala, paruh, sayap, dan kaki = satu permukaan mulus; mata dan motif dicat.
Bulu ekor = lembar tipis bermesh analitik (sangat ringan), tiga baris pada 13 tulang kipas, sehingga ekor bisa terlipat dan mekar.
Tulang: akar, badan, leher1-3, kepala, paruh_bawah, jambul, ekor, kipas_01..13, sayap_*, paha_*, betis_*, telapak_*.
Klip: Diam (ekor terlipat), Jalan (kepala mengangguk), Membuka Ekor (ekor naik, mekar, bergetar, lalu menutup lagi), Pamer Ekor (loop: ekor mekar, badan berlenggok).
python3 merak.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from halus import *
from bentuk_putar import Kawat, Bubut

BAHAN = {'biru': mat('#1559b5', .5), 'toska': mat('#118a93', .55), 'hijau': mat('#2f8f57', .6), 'hijau_tua': mat('#1f6a48', .65),
         'krem': mat('#e6d3ab', .75), 'cokelat': mat('#7a5a3c', .75), 'jingga': mat('#c77a3a', .7), 'putih': mat('#f8f8f4', .6),
         'mata': mat('#15110f', .25), 'kilau': mat('#ffffff', .3), 'paruh': mat('#b9b2a4', .5), 'kaki': mat('#a08a78', .65),
         'bulu': mat('#3f9a3c', .6), 'bulu2': mat('#7cc043', .6), 'batang': mat('#d9c56a', .55),
         'nila': mat('#1b2a86', .4), 'toska2': mat('#19b7c4', .4), 'perunggu': mat('#b5672a', .5), 'emas': mat('#e8c64c', .5)}
SISI = {'kanan': -1, 'kiri': 1}
def V(*a): return np.array(a, float)
LH = [V(0, .660, .160), V(0, .775, .197), V(0, .885, .203), V(0, .985, .222)]       # pangkal leher .. pangkal kepala
HC = V(0, 1.022, .245)
HIP = {sn: V(s * .058, .47, -.01) for sn, s in SISI.items()}
JT = {sn: V(s * .062, .285, -.045) for sn, s in SISI.items()}
FT = {sn: V(s * .062, .04, .0) for sn, s in SISI.items()}
EK = V(0, .612, -.225)                          # pangkal ekor hias
NK = 6                                          # tulang kipas -6..6

class ModelHemat(Model):
    """Model yang hemat segitiga: pemecahan batas cat sekali untuk seluruh tubuh, tambahan hanya di area penting (mis. wajah),
    lalu titik-titik yang nyaris berimpit di batas warna disatukan (tanpa celah, garis cat tetap tajam)."""
    area = (); batas = 1.6; rapat = 3e-4; ramping = None
    def mesh(s, res=.008, segitiga=20000, chunk=400000):
        s._lvl = 0; V, F, N, lab = super().mesh(res, segitiga, chunk)
        return V, F, N, lab
    def _perhalus_batas(s, V, F, N, res=.008):
        s._lvl += 1; C = V[F].mean(1); L = np.max([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 0)
        near = np.zeros(len(F), bool); vf = V[F].reshape(-1, 3)
        for c_ in s.cat_list:
            dc = c_['b'].d(C); dv = c_['b'].d(vf).reshape(-1, 3)
            near |= ((dv < 0) != (dc < 0)[:, None]).any(1) | ((np.abs(dc) < L * .3) & (s._lvl > 1))
        dekat = np.zeros(len(F), bool)
        for pc, pr, f in s.area: dekat |= (np.linalg.norm(C - pc, axis=1) < pr) & (L > res * f)
        near &= (L > res * s.batas) if s._lvl == 1 else dekat
        if s._lvl == 1 and s.ramping: near |= (C[:, 1] < s.ramping) & (L > res * 2.2)          # kaki ramping: dibagi rata supaya bulat
        return s._pecah(V, F, N, near)
    def _potong_warna(s, V, F, N):
        V, F, N = super()._potong_warna(V, F, N)
        pr = cKDTree(V).query_pairs(s.rapat, output_type='ndarray')
        if len(pr):
            g = sparse.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V), len(V)))
            _, k = connected_components(g, directed=False); _, wakil = np.unique(k, return_index=True); F = wakil[k][F]
        F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
        pakai = np.unique(F); peta = -np.ones(len(V), int); peta[pakai] = np.arange(len(pakai))
        return V[pakai], peta[F], N[pakai]

def M4(R):
    M = np.eye(4); M[:3, :3] = R; return M

def buat():
    m = ModelHemat('Merak', BAHAN)
    m.tulang('akar', None, (0, 0, 0)); m.tulang('badan', 'akar', (0, .56, 0))
    m.tulang('leher1', 'badan', LH[0]); m.tulang('leher2', 'leher1', LH[1]); m.tulang('leher3', 'leher2', LH[2]); m.tulang('kepala', 'leher3', LH[3])
    m.tulang('paruh_bawah', 'kepala', HC + V(0, -.010, .035)); m.tulang('jambul', 'kepala', HC + V(0, .030, -.012))
    m.tulang('ekor', 'badan', EK)
    for i in range(-NK, NK + 1): m.tulang('kipas_%02d' % (i + NK + 1), 'ekor', EK)
    for sn, s in SISI.items():
        m.tulang('sayap_' + sn, 'badan', (s * .10, .625, .06))
        m.tulang('paha_' + sn, 'badan', HIP[sn]); m.tulang('betis_' + sn, 'paha_' + sn, JT[sn]); m.tulang('telapak_' + sn, 'betis_' + sn, FT[sn])
    # badan
    m.tambah(elips((0, .555, -.02), (.122, .128, .235)), 'badan', 'hijau', k=.05, lentur=.1)
    m.tambah(elips((0, .580, .105), (.108, .118, .14)), 'badan', 'hijau', k=.06, lentur=.09)
    m.tambah(elips(EK + V(0, -.012, .015), (.070, .056, .100), rotx(.22)), 'ekor', 'hijau', k=.06, lentur=.08)      # pangkal ekor
    # leher berlekuk
    jr = [.077, .057, .045, .038]
    m.tambah(kapsul(V(0, .60, .135), LH[0], .092, jr[0]), 'badan', 'hijau', k=.06, lentur=.08)
    for i, nm in enumerate(['leher1', 'leher2', 'leher3']):
        m.tambah(kapsul(LH[i], LH[i + 1], jr[i], jr[i + 1]), nm, 'biru', k=.03 if i == 0 else .006, lentur=.07)
    # kepala + paruh
    m.tambah(elips(HC, (.038, .038, .050)), 'kepala', 'biru', k=.028, lentur=.035)
    pb = HC + V(0, -.004, .040)
    m.tambah(kapsul(pb, pb + V(0, -.004, .030), .0155, .0095), 'kepala', 'paruh', k=.010, lentur=.02, prioritas=.002)
    m.tambah(kapsul(pb + V(0, -.004, .030), pb + V(0, -.015, .047), .0095, .0035), 'kepala', 'paruh', k=.006, lentur=.015, prioritas=.002)
    m.tambah(kapsul(pb + V(0, -.012, .002), pb + V(0, -.014, .032), .0095, .0045), 'paruh_bawah', 'paruh', k=.005, lentur=.014, prioritas=.002)
    # sayap terlipat di sisi badan
    for sn, s in SISI.items():
        R = rotx(.16) @ rotz(s * .16)
        m.tambah(elips((s * .108, .575, -.015), (.026, .082, .155), R), 'sayap_' + sn, 'krem', k=.018, lentur=.035, prioritas=.004)
        m.tambah(kapsul((s * .094, .553, -.12), (s * .072, .572, -.268), .034, .012), 'sayap_' + sn, 'jingga', k=.022, lentur=.04, prioritas=.003)
    # kaki
    for sn, s in SISI.items():
        m.tambah(kapsul(HIP[sn], JT[sn] + V(0, .035, .006), .056, .022), 'paha_' + sn, 'hijau_tua', k=.035, lentur=.05)
        m.tambah(kapsul(JT[sn] + V(0, .04, .006), JT[sn], .015, .0125), 'paha_' + sn, 'kaki', k=.010, lentur=.03)
        m.tambah(kapsul(JT[sn], FT[sn], .0125, .0098), 'betis_' + sn, 'kaki', k=.006, lentur=.025)
        for dx, dz in ((-.036, .072), (0, .092), (.036, .072), (0, -.042)):
            m.tambah(kapsul(FT[sn] + V(0, -.024, 0), V(FT[sn][0] + dx, .0085, FT[sn][2] + dz), .0098, .0066), 'telapak_' + sn, 'kaki', k=.010, lentur=.018)
    m.kurang(kotak((0, -.05, 0), (3, .1, 3), .001), k=.002)
    # ---- cat: batas warna leher -> dada -> punggung berlekuk seperti lapisan bulu
    ax0, ax1 = V(0, .56, .09), V(0, .80, .235); ax = (ax1 - ax0) / np.linalg.norm(ax1 - ax0); e2 = np.cross(ax, (1, 0, 0))
    def tepi(P, h, fase):                       # < 0 di atas garis berlekuk setinggi h sepanjang sumbu leher
        q = P - ax0; u = q @ ax; a = np.arctan2(q[:, 0], q @ e2)
        return h + .024 * (np.abs(np.sin(7 * a + fase)) - .5) - u
    kotak_l = (V(-.3, .4, -.3), V(.3, .86, .5))
    m.cat(daerah(lambda P: np.maximum(tepi(P, .108, np.pi / 2), P[:, 1] - .80), *kotak_l), 'toska')
    m.cat(daerah(lambda P: np.maximum(tepi(P, .150, 0.), P[:, 1] - .80), *kotak_l), 'biru')
    # palang sayap
    for sn, s in SISI.items():
        def palang(P, s=s):
            u = P[:, 2] * 1.0 + .35 * (P[:, 1] - .575) + .006 * np.sin(P[:, 1] * 90)
            d = np.abs((u / .050) % 1. - .5) * .050 - .0088
            W = [t['b'] for t in m.tambah_list if t['tulang'].startswith('sayap')]
            lain = np.min([t['b'].d(P) for t in m.tambah_list if not t['tulang'].startswith('sayap')], 0)
            return np.maximum.reduce([d, P[:, 2] * -1 - .30, -s * P[:, 0], W[0 if s < 0 else 2].d(P) - .004 - W[1 if s < 0 else 3].d(P), W[0 if s < 0 else 2].d(P) - .005 - lain])
        m.cat(daerah(palang, V(-.2, .45, -.2), V(.2, .7, .2)), 'cokelat')
    # muka: garis putih di atas dan bawah mata, mata hitam
    for s in (-1, 1):
        e = HC + V(s * .035, .006, .012)
        m.cat(elips(e + V(0, .0180, -.006), (.03, .0034, .0165), rotx(-.42)), 'putih')
        m.cat(elips(e + V(0, -.0185, -.004), (.03, .0075, .0170), rotx(.10)), 'putih')
        m.cat(elips(e, (.03, .0102, .0112)), 'mata')
        m.cat(elips(e + V(0, .0032, .0036), (.032, .0024, .0026)), 'kilau')
    m.perhalus = 2; m.ramping = .30; m.area = [(HC + V(0, 0, .02), .075, .6)] + [(V(s * .12, .575, -.03), .15, 2.1) for s in (-1, 1)]
    return m

# ---------------------------------------------------------------- bulu ekor (lembar tipis analitik)
class Bulu(Bagian):
    """Beberapa helai bulu ekor pada satu tulang kipas. Tiap helai: tangkai melebar + ujung bermata (cincin warna).
    helai = [(panjang, sudut, z, skala)], arah +Y, muka +Z; lalu diputar R dan digeser ke O."""
    CINCIN = [(.0, 'nila'), (.13, 'nila'), (.27, 'nila'), (.40, 'toska2'), (.52, 'perunggu'), (.66, 'perunggu'), (.75, 'emas'), (.82, 'bulu'), (.92, 'bulu2'), (1.0, None)]
    def __init__(s, mats, helai, R, O_):
        super().__init__(mats); s.helai, s.R, s.O = helai, R, O_
    def mesh(s, res=None, segitiga=None):
        VV, NN, FF, LL = [], [], [], []
        def taruh(P, N, F, lab):
            b = sum(len(x) for x in VV); VV.append(P); NN.append(N); FF.append(np.array(F, np.int64) + b); LL.append(np.array([s.matidx[x] for x in lab]))
        for L, sud, z0, sk in s.helai:
            a, b_ = .060 * sk, .082 * sk; yc = L - b_
            Rz = rotz(sud); kap = .042
            def tempat(P, N):                   # lengkung ke belakang + putaran helai + pose lipat
                P = P.copy(); N = N.copy(); sl = -2 * kap * P[:, 1]; P[:, 2] += z0 * (.4 + .6 * ss(P[:, 1] / .45)) - kap * P[:, 1] ** 2
                N[:, 1] -= sl * N[:, 2]; N /= np.linalg.norm(N, axis=1, keepdims=True)
                T = s.R @ Rz; return P @ T.T + s.O, N @ T.T
            # tangkai: kolom x, baris y; muka dan belakang
            ys = np.linspace(0.0, yc - .25 * b_, 9); cs = np.array([-1, -.66, -.085, .085, .66, 1.]); nc = len(cs)
            u = ys / yc; w = (.011 + .043 * ss(u / .80) - .017 * ss((u - .74) / .26)) * sk; t = .0016       # helai melebar lembut lalu menyempit ke mata bulu
            for sg in (1, -1):
                if sg < 0: cs = np.array([-1, -.4, .4, 1.]); nc = 4                    # sisi belakang lebih sederhana
                X = w[:, None] * cs[None]; zc = t * (1 - cs ** 2)
                P = np.stack([X, np.repeat(ys[:, None], nc, 1), sg * np.repeat(zc[None], len(ys), 0)], -1).reshape(-1, 3)
                N = np.stack([(2 * t * cs[None] / w[:, None]), np.zeros((len(ys), nc)), np.full((len(ys), nc), float(sg))], -1).reshape(-1, 3)
                F, lab = [], []
                for i in range(len(ys) - 1):
                    for k in range(nc - 1):
                        q = (i * nc + k, i * nc + k + 1, (i + 1) * nc + k + 1, (i + 1) * nc + k)
                        q = q if sg > 0 else q[::-1]; F += [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
                        lab += [('batang' if k == 2 and sg > 0 else ('bulu' if 0 < k < nc - 2 else 'bulu2'))] * 2
                P, N = tempat(P, N); taruh(P, N, F, lab)
            # ujung bermata: cincin elips; pusat cincin bergeser ke pangkal (mata berbentuk hati lembut)
            ns = 20; th = 2 * np.pi * np.arange(ns) / ns; tt = .0034
            for sg in (1, -1):
                P, N = [], []
                CC = s.CINCIN if sg > 0 else [(.0, 'bulu'), (.75, 'bulu2'), (1.0, None)]
                for rho, _ in CC:
                    x = a * rho * np.sin(th); y = yc + b_ * rho * np.cos(th) - .012 * sk * (1 - rho) - .10 * b_ * rho * (np.abs(np.sin(th)) ** 2)
                    P.append(np.stack([x, y, np.full(ns, sg * (tt * (1 - rho ** 2) + .0002))], 1))
                    N.append(np.stack([2 * tt * rho * np.sin(th) / a, 2 * tt * rho * np.cos(th) / b_, np.full(ns, float(sg))], 1))
                P, N = np.vstack(P), np.vstack(N); F, lab = [], []
                for i in range(len(CC) - 1):
                    bh = CC[i][1]
                    for k in range(ns):
                        k2 = (k + 1) % ns; q = (i * ns + k, (i + 1) * ns + k, (i + 1) * ns + k2, i * ns + k2)
                        q = q[::-1] if sg > 0 else q
                        tri = [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
                        if i == 0: tri = [x for x in tri if len(set(int(v // ns) for v in x)) == 2 and sum(v < ns for v in x) == 1]
                        F += tri; lab += [bh] * len(tri)
                P, N = tempat(P, N); taruh(P, N, F, lab)
        Vv, Nn, F, lb = np.vstack(VV), np.vstack(NN), np.vstack(FF), np.concatenate(LL)
        fn = np.cross(Vv[F[:, 1]] - Vv[F[:, 0]], Vv[F[:, 2]] - Vv[F[:, 0]]); bal = (fn * Nn[F].sum(1)).sum(1) < 0
        F[bal] = F[bal][:, ::-1]; return Vv, F, Nn, lb

LANGKAH = np.radians(15.6)                      # jarak antar tulang kipas saat mekar
def R_kipas(i, naik, buka):
    """naik 0..1 (terlipat ke belakang -> tegak), buka 0..1 (rapat -> mekar)."""
    el = (-np.pi / 2 - .24 - .020 * abs(i)) * (1 - naik) + .07 * naik
    sud = -i * (np.radians(2.0) * (1 - buka) + LANGKAH * buka)
    return rotx(el) @ rotz(sud) @ roty(i * np.radians(9.0) * (1 - buka))

def helai(i):
    lap = -(2 * abs(i) - (1 if i > 0 else 0)) * .0034
    h = [(1.10 - .010 * abs(i), 0., -.030 + lap, 1.0)]
    if i != 0: h.append((.845 - .006 * abs(i), np.sign(i) * LANGKAH / 2, .012 + lap, .95))
    if abs(i) <= 4: h.append((.60 - .006 * abs(i), 0., .046 + lap, .86))
    return h

def jambul():
    k = Kawat(BAHAN, 'biru', .0017, sisi=8); out = [k]; O_ = HC + V(0, .026, -.010)
    for i in range(-3, 4):
        d = rotx(-.28) @ rotz(-i * .19) @ V(0, 1, 0); L = .074 - .003 * abs(i)
        k.tambah_jalur(np.array([O_ + d * L * t for t in np.linspace(0, 1, 4)]))
        prof = [(0. if j in (0, 8) else .0085 * np.sin(q) * (1 + .25 * np.cos(q) * -1), -.0115 * np.cos(q), 'toska2') for j, q in enumerate(np.linspace(0, np.pi, 9))]
        out.append(Bubut(BAHAN, prof, c=O_ + d * (L + .006), sumbu=d, sisi=14))
    return out

def model_lengkap():
    m = buat()
    for i in range(-NK, NK + 1): m.pasang(Bulu(BAHAN, helai(i), R_kipas(i, 0, 0), EK), 'kipas_%02d' % (i + NK + 1))
    for o in jambul(): m.pasang(o, 'jambul')
    return m

# ---------------------------------------------------------------- gerak
KAKI = ['telapak_kanan', 'telapak_kiri']
def ekor(o, naik=lambda i: 0., buka=lambda i: 0., getar=lambda i: 0.):
    for i in range(-NK, NK + 1):
        R = R_kipas(i, naik(i), buka(i)) @ rotx(getar(i)); o['kipas_%02d' % (i + NK + 1)] = M4(R @ R_kipas(i, 0, 0).T)
    return o

def p_diam(t, D=4.0):
    return {'badan': (.012 * gel(t, D), 0, 0), 'leher1': (.035 * gel(t, D, 1, .4), .05 * gel(t, D, 1, 1.), 0), 'leher2': (.04 * gel(t, D, 1, .8), .08 * gel(t, D, 1, 1.4), 0),
            'leher3': (.03 * gel(t, D, 1, 1.2), .10 * gel(t, D, 1, 1.8), 0), 'kepala': (.05 * gel(t, D, 2, .3), .16 * gel(t, D, 1, 2.2), .05 * gel(t, D)),
            'paruh_bawah': (.02 + .02 * gel(t, D, 2), 0, 0), 'jambul': (.05 * gel(t, D, 2, 1.), 0, .03 * gel(t, D, 1, .5)), 'ekor': (.018 * gel(t, D, 1, .7), .03 * gel(t, D, 1, .2), 0),
            'sayap_kanan': (0, 0, -.015 + .015 * gel(t, D)), 'sayap_kiri': (0, 0, .015 - .015 * gel(t, D))}
def diam(t, D=4.0): return ekor(gabung(p_diam(t, D)), getar=lambda i: .008 * gel(t, D, 1, .25 * i))

def jalan(t, D=1.6):
    o = {}; ph = 2 * np.pi * t / D
    for sn, ph0 in (('kanan', 0), ('kiri', np.pi)):
        p = ph + ph0; up = lembut_pos(np.cos(p + .3), .25)
        o['paha_' + sn] = (-.36 * np.sin(p) - .12 * up, 0, 0); o['betis_' + sn] = (.05 + .85 * up, 0, 0); o['telapak_' + sn] = (.36 * np.sin(p) - .05 - .60 * up, 0, 0)
    o.update({'badan': (.02 + .012 * np.sin(2 * ph), .05 * np.sin(ph), .045 * np.sin(ph)), 'leher1': (.10 * np.sin(2 * ph + .5), -.03 * np.sin(ph), 0),
              'leher2': (-.13 * np.sin(2 * ph + .1), 0, 0), 'leher3': (.11 * np.sin(2 * ph - .3), 0, 0), 'kepala': (-.09 * np.sin(2 * ph - .1), 0, -.03 * np.sin(ph)),
              'jambul': (.10 * np.sin(2 * ph - 1.2), 0, 0), 'ekor': (.025 * np.sin(2 * ph + 1), .07 * np.sin(ph + .4), 0),
              'sayap_kanan': (0, 0, -.012), 'sayap_kiri': (0, 0, .012), 'paruh_bawah': (.02, 0, 0)})
    return ekor(gabung(o), getar=lambda i: .012 * np.sin(2 * ph + .2 * i))

POSE_PAMER = {'badan': (-.10, 0, 0), 'leher1': (-.22, 0, 0), 'leher2': (-.12, 0, 0), 'leher3': (.16, 0, 0), 'kepala': (.20, 0, 0), 'ekor': (.10, 0, 0),
              'sayap_kanan': (.16, 0, -.10), 'sayap_kiri': (.16, 0, .10), 'paha_kanan': (.10, 0, 0), 'paha_kiri': (.10, 0, 0)}
def membuka(t, D=9.0):
    e = amplop(t, D, 2.0, 2.0)
    def naik(i): return float(ss((t - .5 - .03 * abs(i)) / 1.9) * ss((D - .35 - .03 * abs(i) - t) / 1.9))
    def buka(i): return float(ss((t - 1.0 - .03 * abs(i)) / 2.0) * ss((D - .95 - .03 * abs(i) - t) / 1.9))
    g = ss((t - 3.4) / .5) * ss((D - 3.2 - t) / .5)
    lenggok = kunci(t, [(0, 0), (2.8, 0), (3.9, .26), (5.2, -.26), (6.3, 0), (D, 0)])
    add = skala(POSE_PAMER, e)
    add2 = {'badan': (0, .45 * lenggok, 0), 'leher1': (0, .4 * lenggok, 0), 'kepala': (0, .9 * lenggok, 0), 'ekor': (.02 * g * np.sin(2 * np.pi * 3 * t), 0, 0),
            'paha_kanan': (0, -.45 * lenggok, 0), 'paha_kiri': (0, -.45 * lenggok, 0)}
    return ekor(gabung(p_diam(t * 4. / D), add, add2), naik, buka, lambda i: .014 * g * np.sin(2 * np.pi * 3 * t + .9 * i))

def pamer(t, D=4.0):
    l = .30 * gel(t, D)
    add = {'badan': (0, .45 * l, .02 * gel(t, D, 2)), 'leher1': (0, .4 * l, 0), 'kepala': (0, .8 * gel(t, D, 1, -.4) * .3, 0),
           'paha_kanan': (0, -.45 * l, 0), 'paha_kiri': (0, -.45 * l, 0)}
    return ekor(gabung(p_diam(t, D), POSE_PAMER, add), lambda i: 1., lambda i: 1., lambda i: .016 * gel(t, D, 6, .9 * i) + .02 * gel(t, D, 1, .3 * i))

def klip():
    return [('Diam', 4.0, diam, True), ('Jalan', 1.6, jalan, True), ('Membuka Ekor', 9.0, membuka, False), ('Pamer Ekor', 4.0, pamer, True)]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    m = model_lengkap()
    print(tulis_glb(os.path.join(out, 'merak.glb'), m, klip(), res=.005, segitiga=7600, ground=(KAKI, m.bind[KAKI[0]][1, 3]),
                    info={'nama': 'Merak', 'versi': '2.0', 'kategori': 'hewan'}))
