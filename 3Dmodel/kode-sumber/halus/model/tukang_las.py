"""Tukang Las v2.0 (halus): tukang las laki-laki berkumis, kemeja biru keabu-abuan, celemek kulit cokelat yang menjuntai di depan paha, sarung tangan
kulit kuning, celana gelap, sepatu bot berujung baja, dan mesin las mini merah di punggung. Topeng las punya engsel di pelipis sehingga bisa diturunkan
dan dinaikkan. Tangan kanan menggenggam stang las berelektroda yang kabelnya lentur sampai ke mesin; tangan kiri menggenggam tang penjepit
yang memegang dua pelat besi. Busur las dan percik api punya tulang sendiri (tersembunyi bila tidak mengelas). Posisi tangan dihitung dengan IK sehingga
ujung elektroda selalu berjalan tepat di atas alur las.
Tulang: 18 tulang standar + topeng, busur, percik1..8, kabel1..10. Klip: Diam, Jalan, Mengelas, Memeriksa Hasil.
python3 tukang_las.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
from scipy import sparse
from scipy.optimize import least_squares
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from orang_umum import *
from bentuk_putar import Bubut, Kawat


class ModelHemat(Model):
    """Model yang hemat segitiga: segitiga di batas cat dibelah pada sisi terpanjangnya, lebih halus hanya di area penting (mis. wajah),
    lalu titik-titik yang nyaris berimpit di batas warna disatukan (tanpa celah, garis cat tetap tajam)."""
    area = (); batas = 1.6; rapat = 3e-4; bulat = (); rata = ()
    def mesh(s, res=.008, segitiga=20000, chunk=400000):
        s._lvl = 0; V, F, N, lab = super().mesh(res, segitiga, chunk)
        return V, F, N, lab
    def _tanda(s, V, F, res):
        """Panjang sisi maksimum yang diizinkan untuk tiap segitiga (di batas cat dan area penting lebih kecil)."""
        C = V[F].mean(1); vf = V[F].reshape(-1, 3); batas = np.zeros(len(F), bool); maks = np.full(len(F), 9.)
        for c_ in s.cat_list: batas |= ((c_['b'].d(vf).reshape(-1, 3) < 0) != (c_['b'].d(C) < 0)[:, None]).any(1)
        for fn, L in s.rata: maks = np.where(fn(C), np.minimum(maks, L), maks)
        for pc, pr, f in s.bulat: maks = np.where(np.linalg.norm(C - pc, axis=1) < pr, np.minimum(maks, res * f), maks)
        tepi = np.full(len(F), res * s.batas)
        for pc, pr, f in s.area: tepi = np.where(np.linalg.norm(C - pc, axis=1) < pr, np.minimum(tepi, res * f), tepi)
        return np.where(batas, np.minimum(maks, tepi), maks)
    def _perhalus_batas(s, V, F, N, res=.008):
        """Belah dua sisi TERPANJANG (bukan 1->4) berulang kali: segitiga tetap gemuk, jumlahnya hemat."""
        for _ in range(9):
            L = np.stack([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 1); j = np.argmax(L, 1); r = np.arange(len(F))
            mk = L[r, j] > s._tanda(V, F, res)
            if not mk.any(): break
            E = np.unique(np.sort(np.stack([F[r, j], F[r, (j + 1) % 3]], 1)[mk], 1), axis=0); M = (V[E[:, 0]] + V[E[:, 1]]) / 2
            for _i in range(3): M = M - s.normal(M) * s.sdf(M)[:, None]
            base = len(V); V = np.vstack([V, M]); N = np.vstack([N, s.normal(M)]); key = {(int(a), int(b)): base + i for i, (a, b) in enumerate(E)}; out = []
            for a, b, c_ in F.tolist():
                ms = [key.get((min(p, q), max(p, q)), -1) for p, q in ((a, b), (b, c_), (c_, a))]; n_ = sum(x >= 0 for x in ms); vs = [a, b, c_]
                if n_ == 0: out.append((a, b, c_)); continue
                if n_ == 3: ab, bc, ca = ms; out += [(a, ab, ca), (ab, b, bc), (ca, bc, c_), (ab, bc, ca)]; continue
                for _r in range(3):
                    if (n_ == 1 and ms[0] >= 0) or (n_ == 2 and ms[2] < 0): break
                    vs = vs[1:] + vs[:1]; ms = ms[1:] + ms[:1]
                a, b, c_ = vs; ab, bc, ca = ms
                out += [(a, ab, c_), (ab, b, c_)] if n_ == 1 else [(ab, b, bc), (a, ab, bc), (a, bc, c_)]
            F = np.array(out, np.int64)
        return V, F, N
    def _potong_warna(s, V, F, N):
        V, F, N = super()._potong_warna(V, F, N)
        pr = cKDTree(V).query_pairs(s.rapat, output_type='ndarray')
        if len(pr):
            g = sparse.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V), len(V)))
            _, k = connected_components(g, directed=False); _, wakil = np.unique(k, return_index=True); F = wakil[k][F]
        F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
        pakai = np.unique(F); peta = -np.ones(len(V), int); peta[pakai] = np.arange(len(pakai))
        return V[pakai], peta[F], N[pakai]


# ---------------------------------------------------------------- IK lengan (posisi tangan dihitung agar pas pada sasaran)
def siapkan_ik(m, c):
    """Mengembalikan alat bantu: INFO tangan (pusat telapak pc, arah telapak n, arah jari d2, sisi ibu jari zf) dan fungsi ik()."""
    k = c['k']; W0 = m.W0(); iW0 = {n: np.linalg.inv(W0[n]) for n in m.names}; INFO = {}
    for sn, s in SISI.items():
        sh, el, wr, d, d2 = c['arah_lengan'][sn]; n = np.array([-s * np.cos(c['sudut_a']), -np.sin(c['sudut_a']), 0.]); zf = np.cross(n, d2); zf *= np.sign(zf[2])
        INFO[sn] = dict(pc=wr + d2 * .075 * k, n=n, zf=zf, d2=d2, wr=wr)
    LB = np.array([-2.9, -1.4, -2.7, -2.6, -1.7, -.9, -.6, -.9]); UB = np.array([.9, 1.4, 2.7, 0., 1.7, .9, .6, .9])
    def arm(sn, x): return {'lengan_atas_' + sn: (x[0], x[1], x[2]), 'lengan_bawah_' + sn: (x[3], x[4], 0.), 'tangan_' + sn: (x[5], x[6], x[7])}
    def W_dari(pose): return m.fk(gabung(pose, kerangka=c['kerangka']))
    def ik(sn, dasar, titik, target, ori, x0, w_ori=.35, reg=.03):
        """titik: daftar titik pada pose ikat; target: posisi dunia; ori: [(vektor pose ikat, vektor dunia, bobot)]"""
        nm = 'tangan_' + sn; x0 = np.asarray(x0, float)
        def res(x):
            p = dict(dasar); p.update(arm(sn, x)); M = W_dari(p)[nm] @ iW0[nm]; R, t = M[:3, :3], M[:3, 3]
            r = [12 * (R @ np.asarray(a) + t - b) for a, b in zip(titik, target)] + [w_ori * w * (R @ a - b) for a, b, w in ori] + [reg * (x - x0)]
            return np.concatenate(r)
        s = least_squares(res, np.clip(x0, LB + 1e-3, UB - 1e-3), bounds=(LB, UB)); r = res(s.x)
        print('IK %s: galat posisi %.4f m, sudut %s' % (sn, max(np.linalg.norm(r[3 * i:3 * i + 3]) / 12 for i in range(len(titik))), np.round(s.x, 2)))
        return arm(sn, s.x)
    return INFO, ik, W_dari

def campur(p0, p1, e):
    """Campuran pose (kamus sudut) tulang demi tulang; e = angka atau fungsi(nama_tulang)."""
    out = {}
    for b in set(p0) | set(p1):
        a, z = np.zeros(6), np.zeros(6); va, vz = p0.get(b, (0,)), p1.get(b, p0.get(b, (0,))); a[:len(va)] = va; z[:len(vz)] = vz
        w = e(b) if callable(e) else e; out[b] = tuple(a + (z - a) * w)
    return out


B = bahan({'kulit': '#c98f66', 'rambut': '#241a16', 'atas': '#5f7a96', 'bawah': '#39414f', 'sepatu': '#2c2624', 'celemek': '#a56a38', 'jahit': '#e0b57e', 'sarung': '#e3a83c', 'sarung_tua': '#b57a22', 'tali': '#2b2f37', 'baja': '#9aa3ad',
           'topeng': '#333a45', 'jingga': '#ef7a2a', 'mesin': '#d8472f', 'panel': '#2a2e36', 'karet': '#1f2228', 'kabel': '#23262c', 'elektroda': '#c9c2b4', 'lasan': '#d3d8dd', 'tembaga': '#c9743a', 'mulut': '#8f4238', 'pipi': '#dd9478', 'kancing': '#dfe5ea'},
          {'sepatu': .45, 'rambut': .6, 'atas': .7, 'baja': .35, 'topeng': .38, 'jingga': .4, 'mesin': .38, 'celemek': .6, 'lasan': .3, 'karet': .6})
B['kaca_gelap'] = mat('#10261f', .08, .1); B['busur'] = mat('#ffffff', .4, 0, '#eaf6ff'); B['cahaya'] = mat('#9fd4ff', .5, 0, '#7cc4ff', .30); B['percik'] = mat('#ffd27a', .5, 0, '#ffa62b')
m = ModelHemat('Tukang Las', B)
c = tubuh(m, dict(tinggi_total=1.74, lengan='panjang', bawah='celana', rambut='pendek', bahu_lebar=1.08, perut=1.08))
k = c['k']; HC = np.array([0, 1.645, .005]) * k; kh = k
def H(x, y, z): return HC + np.array([x, y, z]) * kh
def P(x, y, z): return np.array([x, y, z]) * k
X = lambda *a: np.array(a, float)
def arah(v): v = np.array(v, float); return v / np.linalg.norm(v)

# ---- jari menggenggam (sarung tangan kulit): telapak + empat jari melingkar + ibu jari
def genggam(sn, Rc, bh='sarung'):
    """Ganti tangan datar dengan tangan menggenggam silinder berjari-jari Rc (sumbu = arah ibu jari). Mengembalikan titik tengah genggaman (pose ikat)."""
    s = SISI[sn]; sh, el, wr, d, d2 = c['arah_lengan'][sn]; n = np.array([-s * np.cos(c['sudut_a']), -np.sin(c['sudut_a']), 0.]); zf = np.cross(n, d2); zf *= np.sign(zf[2])
    nm = 'tangan_' + sn; m.tambah_list[:] = [t for t in m.tambah_list if t['tulang'] != nm]
    pc = wr + d2 * .062 * k; R = np.stack([n, d2, zf], 1); C_ = pc + n * (.0185 * k + Rc) + d2 * .012 * k
    m.tambah(kapsul(wr - d2 * .012 * k, wr + d2 * .030 * k, .035 * k), nm, bh, k=.02, lentur=.03)
    m.tambah(elips(pc, np.array([.0235, .047, .044]) * k, R), nm, bh, k=.018, lentur=.03)
    def lingkar(b, z, r): return C_ + (Rc + r * .80) * (-n * np.cos(b) + d2 * np.sin(b)) + zf * z
    for j, z in enumerate((-.0315, -.0105, .0105, .0315)):
        r = (.0102 if j == 0 else .0112) * k; bs = np.radians(np.linspace(22, (165, 185, 190, 180)[j], 7)); q = [lingkar(b, z * k + .004 * k * np.sin(b), r) for b in bs]
        m.tambah(tabung_jalur(q, r), nm, bh, k=.0045, lentur=.02)
    r = .0128 * k; q = [pc - d2 * .020 * k + zf * .028 * k] + [lingkar(np.radians(b), .0330 * k + e * k, r) for b, e in ((-38, .004), (-80, .008), (-120, .010))]
    m.tambah(tabung_jalur(q, r), nm, bh, k=.010, lentur=.02)
    m.tambah(kapsul(wr - d2 * .115 * k, wr - d2 * .004 * k, .0535 * k, .0400 * k), 'lengan_bawah_' + sn, bh, k=.010, lentur=.05, prioritas=.012)       # manset panjang
    m.cat(daerah(lambda Q: np.maximum((Q - wr) @ d2 + .1230 * k, np.linalg.norm(Q - wr, axis=1) - .195 * k), wr - .2, wr + .2), 'atas')
    m.cat(daerah(lambda Q: np.maximum(np.abs((Q - wr) @ d2 + .1150 * k) - .0080 * k, np.linalg.norm(Q - wr, axis=1) - .16 * k), wr - .2, wr + .2), 'sarung_tua')
    return dict(C=C_, n=n, d2=d2, zf=zf)
RS, RJ = .0165 * k, .0165 * k
m.cat_list[:] = [q for q in m.cat_list if not (np.abs((q['b'].lo + q['b'].hi) / 2)[0] > .25)]          # manset bawaan dibuang
GN = {'kanan': genggam('kanan', RS), 'kiri': genggam('kiri', RJ)}

# ---- celemek kulit: lembar depan yang menjuntai (satu permukaan dengan tubuh) + dada celemek (cat)
Y0, Y1 = 1.04 * k, .56 * k
kc = kerucut_elips(1.075 * k, Y1, (.158 * k, .108 * k), (.214 * k, .175 * k), .009 * k)
def lembar(Q):
    d = kc.d(Q); return smax(smax(d, -(d + .019 * k), .009 * k), .050 * k + .10 * np.maximum(Y0 - Q[:, 1], 0) * 0 - Q[:, 2], .010 * k)
lb_ = daerah(lembar, (-.23 * k, Y1 - .01, -.01), (.23 * k, 1.08 * k, .20 * k)); m.tambah(lb_, 'pinggul', 'celemek', k=.014, lentur=.05, prioritas=.012)
m.rok = dict(prim=len(m.tambah_list) - 1, y_atas=.95 * k, y_bawah=Y1); m.kait_bobot = [bobot_rok]
def dada_(Q): y = Q[:, 1] / k; lebar = np.interp(y, [1.02, 1.10, 1.17, 1.34], [.170, .158, .112, .092]) * k; return np.maximum.reduce([np.abs(Q[:, 0]) - lebar, Q[:, 1] - 1.340 * k, .985 * k - Q[:, 1], .030 * k - Q[:, 2]]) * .9
def garis_(f, lebar): return lambda Q: np.abs(f(Q) + .012 * k) - lebar * k
m.cat(daerah(lambda Q: np.maximum(np.abs(np.abs(Q[:, 0]) - np.interp(Q[:, 1] / k, [1.32, 1.47], [.078, .066]) * k) - .0135 * k, np.maximum(1.32 * k - Q[:, 1], 1.50 * k - 9 * 0 - Q[:, 1] * 0 - 1.50 * k + Q[:, 1] - 1.50 * k)), P(-.12, 1.3, -.12), P(.12, 1.5, .2)), 'celemek')
m.cat(daerah(dada_, P(-.25, .9, 0), P(.25, 1.4, .3)), 'celemek')
m.cat(daerah(lambda Q: np.maximum(np.maximum(np.abs(dada_(Q) + .0135 * k) - .0040 * k, 1.10 * k - Q[:, 1]), .04 * k - Q[:, 2]), P(-.25, 1.05, 0), P(.25, 1.4, .3)), 'jahit')          # jahitan
m.cat(daerah(lambda Q: np.maximum(np.abs(Q[:, 1] - 1.066 * k) - .0190 * k, np.abs(Q[:, 0]) - .19 * k), P(-.22, 1.0, -.2), P(.22, 1.1, .2)), 'tali')                                   # tali pinggang
def saku_(Q): x, y = np.abs(Q[:, 0]) / k, (Q[:, 1] / k - .845); return (np.maximum(np.abs(x) - .085, np.abs(y) - .055)) * k
m.cat(daerah(lambda Q: np.maximum(np.maximum(np.abs(saku_(Q)) - .0040 * k, np.abs(Q[:, 0]) * 0 + .09 * k - Q[:, 2]), lembar(Q) - .003), P(-.12, .75, .05), P(.12, .93, .25)), 'jahit')
m.cat(daerah(lambda Q: np.maximum(np.maximum(np.abs(Q[:, 0]) - .0038 * k, np.abs(Q[:, 1] - .845 * k) - .055 * k), .09 * k - Q[:, 2]), P(-.02, .75, .05), P(.02, .93, .25)), 'jahit')
# ---- kerah, sepatu berujung baja, sol
m.cat(daerah(lambda Q: np.maximum.reduce([np.abs(Q[:, 0]) - (Q[:, 1] - 1.385 * k) * .60, 1.385 * k - Q[:, 1], Q[:, 1] - 1.48 * k, .015 * k - Q[:, 2]]) * .85, P(-.2, 1.3, 0), P(.2, 1.5, .3)), 'kulit')
for sn, s in SISI.items():
    m.tambah(kapsul(P(s * .1, .10, -.008), P(s * .1, .185, -.004), .054 * k, .056 * k), 'betis_' + sn, 'sepatu', k=.012, lentur=.05, prioritas=.012)
    m.cat(daerah(lambda Q, s=s: np.maximum(np.linalg.norm((Q - P(s * .1, .04, .135)) / np.array([1.25, 1, 1.]), axis=1) - .060 * k, .024 * k - Q[:, 1]), P(s * .1 - .1, 0, 0), P(s * .1 + .1, .15, .25)), 'baja')
m.cat(daerah(lambda Q: Q[:, 1] - .019 * k, (-1, -.1, -1), (1, .1, 1)), 'karet')

m.perhalus = 1; m.batas = 3.2; m.rata = [(lambda C: (C[:, 2] > .02 * k) & (C[:, 1] > Y1 - .02) & ((C[:, 1] < Y1 + .016) | ((np.abs(C[:, 2] - .050 * k) < .018 * k) & (np.abs(C[:, 0]) > .12 * k) & (np.abs(C[:, 0]) < .23 * k) & (C[:, 1] < 1.0 * k))), .0095), (lambda C: (np.abs(C[:, 0]) < .13 * k) & (C[:, 2] > .05 * k) & (((C[:, 1] > 1.08 * k) & (C[:, 1] < 1.36 * k)) | ((C[:, 1] > .77 * k) & (C[:, 1] < .92 * k) & (kc.d(C) > -.008 * k))), .023), (lambda C: (C[:, 1] > Y1 - .02) & (C[:, 1] < 1.10 * k) & (C[:, 2] > 0), .034), (lambda C: C[:, 1] < .22 * k, .024), (lambda C: C[:, 1] < .93 * k, .050), (lambda C: (np.abs(C[:, 0]) > .15 * k) & (C[:, 1] > .95 * k), .026)]
m.area = [(H(0, -.01, .09), .10 * k, .7), (P(0, 1.22, .10), .19 * k, 1.0), (P(0, .84, .15), .13 * k, 1.1)]; m.bulat = [(HC, .17 * k, 3.2)] + [(GN[sn]['C'], .075 * k, 1.8) for sn in SISI]
# ---- wajah: alis tebal, kumis, bibir
for s_ in (-1, 1):
    m.cat(elips(H(s_ * .047, .043, .107), np.array([.029, .0085, .045]) * kh, rotz(-s_ * .10)), 'rambut')
for s_ in (-1, 1): m.cat(elips(H(s_ * .124, -.012, -.010), np.array([.020, .033, .026]) * kh), 'kulit')
def kumis(Q):
    x, y = Q[:, 0] / kh, (Q[:, 1] - HC[1]) / kh; return np.maximum(np.abs(y + .0445 + 7 * x * x) - np.maximum(.0088 - .16 * np.abs(x), .001), np.maximum(np.abs(x) - .040, .08 - (Q[:, 2] - HC[2]) / kh)) * kh * .8
m.cat(daerah(kumis, H(-.06, -.09, .05), H(.06, -.02, .2)), 'rambut')

# ---------------------------------------------------------------- bagian kaku
def normal_mulus(V, F):
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], fn)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
class Balok(Bagian):
    """Balok bersudut bulat (c pusat, uk ukuran, rad jari-jari sudut, R rotasi) sebagai mesh analitik: sisi rata, sudut mulus."""
    def __init__(s, bahan, c, uk, rad, R=None, n=4):
        super().__init__(B); s.a = (bahan, np.asarray(c, float), np.asarray(uk, float) / 2 - rad, rad, np.eye(3) if R is None else np.asarray(R, float), n)
    def mesh(s, res=None, segitiga=None):
        bahan, c, h, rad, R, n = s.a; la = np.linspace(0, np.pi / 2, n); V, N = [], []
        lat = [(-np.pi / 2 + x, -1) for x in la] + [(x, 1) for x in la]; lon = [(q * np.pi / 2 + x, q) for q in range(4) for x in la]; SG = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
        for t, sy in lat:
            for p, q in lon:
                nr = np.array([np.cos(t) * np.cos(p), np.sin(t), np.cos(t) * np.sin(p)]); V.append(np.array([SG[q][0], sy, SG[q][1]]) * h + nr * rad); N.append(nr)
        nl, nk = len(lat), len(lon); F = []
        for i in range(nl - 1):
            for j in range(nk):
                a_, b_, c_, d_ = i * nk + j, i * nk + (j + 1) % nk, (i + 1) * nk + (j + 1) % nk, (i + 1) * nk + j; F += [(a_, c_, b_), (a_, d_, c_)]
        for i in (0, nl - 1): q = [i * nk + j * n for j in range(4)]; F += [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
        V, N, F = np.array(V), np.array(N), np.array(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        ok = np.linalg.norm(fn, axis=1) > 1e-12; F, fn = F[ok], fn[ok]; bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]
        return c + V @ R.T, F, N @ R.T, np.full(len(F), s.matidx[bahan])
def bubut(prof, bh, c_, w, sisi=20): return Bubut(B, [(p[0] * k, p[1] * k, p[2] if len(p) > 2 else bh) for p in prof], c=c_, sumbu=w, sisi=sisi)

# ---- mesin las mini di punggung + tali bahu (cat)
MC = P(0, 1.205, -.178)
m.pasang(Balok('mesin', MC, X(.235, .205, .112) * k, .020 * k, n=6), 'badan')
m.pasang(Balok('panel', MC - P(0, 0, .0575), X(.185, .155, .010) * k, .0045 * k), 'badan')
for i in range(5): m.pasang(Balok('baja', MC + P(.040, .046 - .021 * i, -.0635), X(.080, .0085, .006) * k, .0028 * k, n=3), 'badan')          # kisi angin
m.pasang(bubut([(0, -.004), (.022, -.004), (.0225, .006), (.0205, .011), (.012, .013), (0, .013)], 'jingga', MC + P(-.050, .028, -.0625), (0, 0, -1), 24), 'badan')
m.pasang(bubut([(0, -.004), (.011, -.004), (.0112, .004), (.008, .008), (0, .009)], 'baja', MC + P(-.050, -.030, -.0625), (0, 0, -1), 18), 'badan')
pg = Kawat(B, 'karet', .0085 * k, sisi=12); pg.tambah_jalur(np.array([MC + P(x, .098 + .030 * np.sin(np.pi * t) ** .6, 0) for t, x in zip(np.linspace(0, 1, 15), -.055 * np.cos(np.linspace(0, np.pi, 15)))])); m.pasang(pg, 'badan')
for s in (-1, 1): m.cat(daerah(lambda Q, s=s: np.maximum(np.minimum(np.maximum(np.abs(s * Q[:, 0] - .138 * k) - .0150 * k, 1.200 * k - Q[:, 1]), np.maximum(np.abs(Q[:, 1] - 1.200 * k) - .0150 * k, .123 * k - s * Q[:, 0])), np.maximum(Q[:, 1] - 1.52 * k, np.abs(Q[:, 0]) - .215 * k)), P(s * .138 - .03, 1.17, -.2), P(s * .138 + .03, 1.5, .2)), 'tali')
KS = MC + P(-.112, -.052, .0)                                    # soket kabel di sisi kanan mesin
m.pasang(bubut([(0, -.006), (.017, -.006), (.0175, .008), (.014, .012), (.0125, .026), (0, .027)], 'karet', KS, (-1, 0, 0), 18), 'badan')

# ---- topeng las: cangkang halus berengsel di pelipis
O_ = H(0, .038, -.004); m.tulang('topeng', 'kepala', O_)
def kulit_topeng(D):                                             # titik cangkang (superelipsoid meruncing ke dagu) pada arah D
    t = np.full(len(D), .17)
    for _ in range(25):
        y = t * D[:, 1]; a = .152 * (1 - .30 * ss(-y / .22)); b = np.where(D[:, 1] > 0, .172, .186); t = .5 * t + .5 / (np.abs(D[:, 0] / a) ** 3 + np.abs(D[:, 1] / b) ** 3 + np.abs(D[:, 2] / .182) ** 3) ** (1 / 3)
    return D * t[:, None]
def arah_topeng(th, ph): return np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3)
def titik_topeng(D, naik=0.):                                    # titik dunia + normal luar
    e = 1e-4; p = kulit_topeng(D); u = np.cross(D, (0, 1, 0)); u[np.linalg.norm(u, axis=1) < 1e-6] = (1, 0, 0); u /= np.linalg.norm(u, axis=1, keepdims=True); v = np.cross(D, u)
    n = np.cross(kulit_topeng(D + u * e) - kulit_topeng(D - u * e), kulit_topeng(D + v * e) - kulit_topeng(D - v * e)); n /= np.linalg.norm(n, axis=1, keepdims=True); n *= np.sign((n * D).sum(1))[:, None]
    return O_ + (p + n * naik - (0, .028, 0)) * kh, n
class Topeng(Bagian):
    """Cangkang topeng: lembar luar, bibir membulat, lembar dalam (satu jaring mulus dari puncak depan ke tepi)."""
    def mesh(s, res=None, segitiga=None):
        nr, ns, T = 22, 72, .0105; ph = 2 * np.pi * np.arange(ns) / ns; mx = np.pi / 2 - .02 - .10 * np.maximum(-np.sin(ph) - .2, 0)
        LU = [titik_topeng(arah_topeng(np.maximum(mx * f, 1e-4), ph)) for f in np.linspace(0, 1, nr) ** .9]; V = [p for p, _ in LU]; N = [n for _, n in LU]; pe, ne = LU[-1]
        tp_ = np.cross(ne, np.roll(pe, -1, 0) - np.roll(pe, 1, 0)); tp_ /= np.linalg.norm(tp_, axis=1, keepdims=True); tp_ *= np.sign((tp_ * (pe - LU[-2][0])).sum(1))[:, None]
        for b in np.linspace(0, np.pi, 8)[1:-1]: V.append(pe - ne * T / 2 * kh + (ne * np.cos(b) + tp_ * np.sin(b)) * T / 2 * kh); N.append(ne * np.cos(b) + tp_ * np.sin(b))
        for p, n in LU[::-1]: V.append(p - n * T * kh); N.append(-n)
        m_ = len(V); V, N = np.vstack(V), np.vstack(N); F = np.array([t for i in range(m_ - 1) for q in range(ns) for t in ((i * ns + q, i * ns + (q + 1) % ns, (i + 1) * ns + (q + 1) % ns), (i * ns + q, (i + 1) * ns + (q + 1) % ns, (i + 1) * ns + q))])
        fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ok = np.linalg.norm(fn, axis=1) > 1e-13; F, fn = F[ok], fn[ok]; bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]
        return V, F, N, np.full(len(F), s.matidx['topeng'])
m.pasang(Topeng(B), 'topeng')
class Garis(Bagian):
    """Pita warna tipis yang mengikuti lengkung topeng."""
    def mesh(s, res=None, segitiga=None):
        sg = s.a; nu, nv = 26, 5; U, W_ = np.meshgrid(np.linspace(0, 1, nu), np.linspace(-1, 1, nv), indexing='ij'); el = .30 + (1.52 - .30) * U; az = sg * (.225 + .16 * U) + W_ * .052
        D = np.stack([np.sin(az) * np.cos(el * .93), np.sin(el * .93), np.cos(az) * np.cos(el * .93)], -1); D[..., 0] = np.sin(az) * (.35 + .65 * np.cos(el * .93)); D = D.reshape(-1, 3); D /= np.linalg.norm(D, axis=1, keepdims=True)
        V, N = titik_topeng(D, .0008 + 0 * D[:, :1]); F = np.array([t for i in range(nu - 1) for q in range(nv - 1) for t in ((i * nv + q, i * nv + q + 1, (i + 1) * nv + q + 1), (i * nv + q, (i + 1) * nv + q + 1, (i + 1) * nv + q))])
        fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]; return V, F, N, np.full(len(F), s.matidx['jingga'])
for s in (-1, 1): g_ = Garis(B); g_.a = s; m.pasang(g_, 'topeng')
YJ = O_[1] - .030 * kh; ZJ = O_[2] + .177 * kh                   # jendela kaca di depan mata
m.pasang(Balok('topeng', (0, YJ, ZJ), X(.150, .082, .030) * kh, .011 * kh, n=6), 'topeng'); m.pasang(Balok('jingga', (0, YJ, ZJ + .0125 * kh), X(.128, .062, .010) * kh, .0045 * kh), 'topeng'); m.pasang(Balok('kaca_gelap', (0, YJ, ZJ + .0150 * kh), X(.114, .049, .009) * kh, .0035 * kh), 'topeng')
for s in (-1, 1): m.pasang(bubut([(0, -.012), (.020, -.012), (.0215, -.004), (.0215, .008), (.018, .013), (.010, .0145), (0, .0145)], 'jingga', O_ + X(s * .149, 0, .010) * kh, (s, 0, 0), 24), 'topeng')
bd = Kawat(B, 'tali', .0085 * kh, sisi=12); th = np.linspace(0, 2 * np.pi, 49); bd.tambah_jalur(np.stack([O_[0] + .1385 * kh * np.cos(th), O_[1] + .022 * kh * np.sin(th) * 1., O_[2] - .012 * kh + .1475 * kh * np.sin(th)], 1), tutup=True); m.pasang(bd, 'kepala')

# ---- stang las + elektroda (tangan kanan)
I, J = GN['kanan'], GN['kiri']
m.pasang(bubut([(0, -.066), (.012, -.066), (.0150, -.060), (.0158, -.050), (.0150, -.040), (.0160, .0), (.0150, .040), (.0175, .047), (.0180, .054), (.0150, .060), (.0135, .064), (0, .064)], 'karet', I['C'], I['zf'], 22), 'tangan_kanan')
KJ = I['C'] + I['zf'] * .088 * k; Rk = np.stack([I['n'], I['zf'], I['d2']], 1)
m.pasang(Balok('tembaga', KJ, X(.026, .056, .030) * k, .008 * k, Rk), 'tangan_kanan'); m.pasang(Balok('karet', KJ + I['zf'] * .024 * k, X(.030, .018, .036) * k, .006 * k, Rk), 'tangan_kanan')
rd = arah(I['n'] * .86 + I['d2'] * .40 + I['zf'] * .18); E0 = KJ + I['zf'] * .006 * k; LE = .165
UE = E0 + rd * LE * k                                            # ujung elektroda
m.pasang(bubut([(0, -.022), (.0030, -.022), (.0032, .010), (.0032, .022, 'elektroda'), (.0052, .023, 'elektroda'), (.0052, LE - .004, 'elektroda'), (.0034, LE - .001, 'baja'), (0, LE)], 'baja', E0, rd, 14), 'tangan_kanan')
# ---- tang penjepit + dua pelat yang disambung (tangan kiri): a1 = arah pelat, a2 = atas pelat, a3 = melintang
a1, a2, a3 = J['zf'], -J['n'], J['d2']
m.pasang(bubut([(0, -.070), (.010, -.070), (.0150, -.064), (.0160, -.050), (.0155, .0), (.0160, .046), (.0140, .056), (.0110, .062), (0, .062)], 'mesin', J['C'], a1, 22), 'tangan_kiri')
R3 = np.stack([a1, a2, a3], 1); LP = .150; PC = J['C'] + a1 * (.130 + LP / 2) * k
for s in (-1, 1): m.pasang(Balok('baja', J['C'] + a1 * .092 * k + a2 * s * .0115 * k, X(.110, .010, .024) * k, .0045 * k, R3 @ rotz(-s * .09)), 'tangan_kiri')
m.pasang(bubut([(0, -.020), (.0085, -.020), (.0088, .020), (0, .021)], 'karet', J['C'] + a1 * .064 * k, a2, 16), 'tangan_kiri')
for s in (-1, 1): m.pasang(Balok('baja', PC + a3 * s * .0385 * k, X(LP, .011, .074) * k, .0025 * k, R3), 'tangan_kiri')
ln = Bagian(B, res=.0022, segitiga=1500); ln.perhalus = 0; SM = PC + a2 * .0058 * k                                                            # manik las bersisik di alur
for i in range(17): ln.tambah(elips(SM + a1 * (-.064 + .008 * i) * k, np.array([.0068, .0036, .0074]) * k, R3), None, 'lasan', k=.0016)
m.pasang(ln, 'tangan_kiri'); JALUR0 = SM + a2 * .0036 * k

# ---- busur las dan percik api
m.tulang('busur', 'tangan_kanan', UE)
bs = Bagian(B, res=.0026, segitiga=1600); bs.perhalus = 0; bs.tambah(elips(UE, .0125 * k), None, 'busur', k=.004); g = np.random.default_rng(5)
for i in range(12):
    v = 1 - 2 * (i + .5) / 12; a = i * 2.39996; q = X(np.sqrt(1 - v * v) * np.cos(a), v, np.sqrt(1 - v * v) * np.sin(a)); bs.tambah(kapsul(UE, UE + q * (.034 + .016 * g.random()) * k, .0060 * k, .0009 * k), None, 'busur', k=.004)
m.pasang(bs, 'busur'); m.pasang(bubut([(.040 * np.sin(a) if 0 < i < 14 else 0., -.040 * np.cos(a)) for i, a in enumerate(np.linspace(0, np.pi, 15))], 'cahaya', UE, (0, 1, 0), 24), 'busur')
NPR = 8
for i in range(NPR):
    q = P(0, 1.18, 0); m.tulang('percik%d' % (i + 1), 'akar', q); r = (.0046 + .0014 * (i % 3)); m.pasang(bubut([(r * np.sin(a) if 0 < j < 6 else 0., -r * np.cos(a)) for j, a in enumerate(np.linspace(0, np.pi, 7))], 'percik', q, (0, 1, 0), 10), 'percik%d' % (i + 1))
m.skala_awal = {'busur': .001, **{'percik%d' % (i + 1): .001 for i in range(NPR)}}

# ---- kabel lentur sembilan ruas + ujung: kurva Bezier dari soket mesin ke pangkal stang las, dihitung ulang tiap saat
NK = 9; UK = I['C'] - I['zf'] * .064 * k                         # ujung kabel di stang
LK = .800 * k                                                    # panjang kabel tetap; kelebihannya menjuntai ke bawah
def kurva(S, E_, dE, h, n=81):
    t = np.linspace(0, 1, n)[:, None]; q = (S, S + P(-.130, -.015, 0), (S + E_) / 2 + P(-.110, -h / k, -.050), E_ + dE * .130 * k, E_); u = 1 - t
    return u ** 4 * q[0] + 4 * u ** 3 * t * q[1] + 6 * u * u * t * t * q[2] + 4 * u * t ** 3 * q[3] + t ** 4 * q[4]
def panjang(T): return np.linalg.norm(np.diff(T, axis=0), axis=1)
def bentang(S, E_, dE):
    """Cari kedalaman juntai agar panjang kabel = LK, lalu bagi rata menjadi NK ruas (titik + arah singgung)."""
    lo_, hi_ = -.2, 1.2
    for _ in range(30):
        md = (lo_ + hi_) / 2
        if panjang(kurva(S, E_, dE, md)).sum() < LK: lo_ = md
        else: hi_ = md
    T = kurva(S, E_, dE, md, 161); a_ = np.concatenate([[0], np.cumsum(panjang(T))]); g_ = np.gradient(T, axis=0); x = np.linspace(0, a_[-1], NK + 1); bentang.sisa = a_[-1] / LK
    po, tg = (np.stack([np.interp(x, a_, w[:, i]) for i in range(3)], 1) for w in (T, g_)); return po, tg / np.linalg.norm(tg, axis=1, keepdims=True)
def ruas(T):                                                     # posisi + arah tiap ruas
    d = np.diff(T, axis=0); tg = np.vstack([d[:1], (d[1:] + d[:-1]) / 2, d[-1:]]); return T, tg / np.linalg.norm(tg, axis=1, keepdims=True)
S0 = KS + P(-.022, 0, 0); BK = np.array([S0 + P(-.12, -.03, -.16) * t + P(0, -.72, 0) * t * t for t in np.linspace(0, 1, NK + 1)])         # bentuk pada pose ikat (jauh dari tubuh)
BK = np.array([[np.interp(x, np.concatenate([[0], np.cumsum(panjang(BK))]), BK[:, i]) for i in range(3)] for x in np.linspace(0, panjang(BK).sum(), NK + 1)]); BK = S0 + (BK - S0) * LK / panjang(BK).sum()
BP, BT = ruas(BK)
for i in range(NK + 1): m.tulang('kabel%d' % (i + 1), 'akar' if i == 0 else 'kabel%d' % i, BP[i])
for i in range(NK): m.tambah(kapsul(BK[i], BK[i + 1], .0092 * k), 'kabel%d' % (i + 1), 'kabel', k=.0005, lentur=.080)
m.tambah(kapsul(BK[NK], BK[NK] + BT[NK] * .012 * k, .0092 * k), 'kabel%d' % (NK + 1), 'kabel', k=.0005, lentur=.06)
for i in range(NK): m.bulat.append(((BK[i] + BK[i + 1]) / 2, .06 * k, 2.0))
def bobot_kabel(m, V, J4, W4):
    """Kabel: tiap titik dibagi halus (smoothstep) antara dua tulang ruas terdekat, jadi melengkung tanpa patah."""
    bk = np.stack([t['b'].d(V) for t in m.tambah_list if t['tulang'].startswith('kabel')]); ln_ = np.stack([t['b'].d(V) for t in m.tambah_list if not t['tulang'].startswith('kabel')])
    sel = np.where(bk.min(0) < np.minimum(ln_.min(0), .004))[0]; Q = V[sel]; A_, D_ = BK[:-1], np.diff(BK, axis=0); u = np.clip(((Q[:, None] - A_) * D_).sum(2) / (D_ ** 2).sum(1), 0, 1); i = np.argmin(np.linalg.norm(Q[:, None] - A_ - u[..., None] * D_, axis=2), 1); u = u[np.arange(len(sel)), i]
    b0 = m.names.index('kabel1'); w = u * u * (3 - 2 * u); J4[sel] = 0; W4[sel] = 0; J4[sel, 0] = b0 + i; J4[sel, 1] = b0 + i + 1; W4[sel, 0] = 1 - w; W4[sel, 1] = w; return J4, W4
m.kait_bobot.append(bobot_kabel)
def putar_ke(a, b):                                              # rotasi terpendek a -> b
    v = np.cross(a, b); s_, c_ = np.linalg.norm(v), a @ b
    if s_ < 1e-9: return np.eye(3)
    K_ = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K_ + K_ @ K_ * ((1 - c_) / s_ ** 2)

# ---------------------------------------------------------------- pose (IK)
_, ik, W_dari = siapkan_ik(m, c); W0 = m.W0(); iW0 = {n: np.linalg.inv(W0[n]) for n in m.names}
def tenang():
    p = {b: (0., 0., 0.) for b in m.names if b not in ('akar', 'topeng', 'busur') and not b.startswith(('percik', 'kabel'))}
    for sn, s in SISI.items():
        for a, v in (('lengan_atas_', (0, 0, -s * .40)), ('lengan_bawah_', (-.16, 0, 0)), ('tangan_', (0, 0, -s * .04))): p[a + sn] = v
    return p
def vec(p, sn): return [*p['lengan_atas_' + sn], *p['lengan_bawah_' + sn][:2], *p['tangan_' + sn]]
T0 = tenang(); PH = dict(T0)
PH.update(ik('kiri', PH, [J['C']], [P(.235, .985, .275)], [(a1, arah((-.62, .10, .75)), 1.), (a2, arah((.05, .98, .0)), .8)], [-.3, .1, -.45, -1.2, 0, 0, 0, 0]))
PH.update(ik('kanan', PH, [I['C']], [P(-.262, .955, .235)], [(I['zf'], arah((.45, .42, .80)), .8), (rd, arah((.30, -.80, .35)), .6)], [-.2, 0, .45, -1.1, .6, 0, 0, 0]))
PM = dict(T0); PM.update({'badan': (.10, 0, 0), 'kepala': (.27, 0, 0)})
SW = P(-.005, 1.115, .425)                                       # tengah alur las (dunia)
PM.update(ik('kiri', PM, [JALUR0, J['C']], [SW, SW + (P(.205, -.010, -.012))], [(a1, arah((-1, .02, .05)), 1.2), (a2, arah((.02, 1, -.05)), 1.2)], [-.7, .2, -.45, -1.2, 0, 0, 0, 0]))
ML = W_dari(PM)['tangan_kiri'] @ iW0['tangan_kiri']
def alur(x, naik=0.): return (ML @ np.append(JALUR0 + a1 * x * k + a2 * naik * k, 1))[:3]
RDW = arah((.22, -.86, .42)); NT = 9; UT = np.linspace(0, 1, NT); JL = []; x0 = [-.7, 0, .5, -1.4, 1.2, 0, 0, 0]
for u in UT:                                                     # elektroda berjalan dari ujung jauh ke ujung dekat tangan kanan
    p = ik('kanan', PM, [UE], [alur(-.052 + .104 * u, .0025)], [(rd, RDW, 1.), (I['zf'], arah((.93, .10, .10)), .35)], x0); x0 = vec(p, 'kanan'); JL.append(x0)
JL = np.array(JL)
def jalan_las(u):
    v = [kunci(u, list(zip(UT, JL[:, i]))) for i in range(8)]; return {'lengan_atas_kanan': tuple(v[:3]), 'lengan_bawah_kanan': (v[3], v[4], 0.), 'tangan_kanan': tuple(v[5:])}
PS = dict(PM); PS.update(ik('kanan', PM, [UE], [alur(-.052, .060) + P(-.030, 0, -.010)], [(rd, RDW, 1.), (I['zf'], arah((.93, .10, .10)), .35)], JL[0]))               # siap, 6 cm di atas alur
PP = dict(PH); PP.update({'badan': (-.02, .10, 0), 'kepala': (.10, .16, .04)})
PP.update(ik('kiri', PP, [J['C']], [P(.225, 1.300, .330)], [(a1, arah((-.75, .30, .50)), 1.), (a2, arah((-.35, .45, -.82)), 1.)], [-1.0, .1, -.4, -1.6, 0, 0, 0, 0]))

NAIK = -1.88                                                     # sudut topeng terangkat
SISA = []
def selesai(pose, tp_=NAIK, api=0., t=0.):
    off = gabung(pose, kerangka=c['kerangka']); off['topeng'] = O(tp_, 0, 0); W = m.fk(off)
    f = api * (.88 + .16 * np.sin(2 * np.pi * 3.1 * t) + .12 * np.sin(2 * np.pi * 4.7 * t + 1.)) if api > .002 else .001
    off['busur'] = O(.5 * np.sin(2 * np.pi * 1.3 * t), 1.1 * np.sin(2 * np.pi * .9 * t), .5 * np.sin(2 * np.pi * 1.1 * t + 1)) @ np.diag([f, f, f, 1])
    ujung = (W['tangan_kanan'] @ iW0['tangan_kanan'] @ np.append(UE, 1))[:3]
    for i in range(NPR):                                         # percik: parabola dari ujung elektroda, muncul dan hilang halus
        nm = 'percik%d' % (i + 1); L = .72; tau = ((t / L + i / NPR) % 1.); a = 2.4 * i + .7; v = X(np.cos(a) * (.26 + .07 * (i % 3)), .62 + .13 * ((i * 5) % 4), np.sin(a) * .24 + .10); q = ujung + X(0, .006, 0) + (v * tau * L + X(0, -2.6, 0) * (tau * L) ** 2) * 1.
        sk_ = max(api * np.sin(np.pi * tau) ** .8 * 1.1, .001); off[nm] = iW0[nm] @ Tm(*q) @ np.diag([sk_, sk_, sk_, 1])
    MB, MT = W['badan'] @ iW0['badan'], W['tangan_kanan'] @ iW0['tangan_kanan']
    po, tg = bentang((MB @ np.append(S0, 1))[:3], (MT @ np.append(UK, 1))[:3], MT[:3, :3] @ -I['zf']); SISA.append(bentang.sisa); Wp = np.eye(4)      # Wp = matriks tulang induk yang sudah jadi
    for i in range(NK + 1):
        M = np.eye(4); M[:3, :3] = putar_ke(BT[i], tg[i]); M[:3, 3] = po[i]; nm = 'kabel%d' % (i + 1); ind = m.parent[nm]
        off[nm] = np.linalg.inv((np.eye(4) if i == 0 else Wp) @ iW0[ind] @ W0[nm]) @ M if i else iW0[nm] @ M; Wp = M
    return off
LENGAN = ('lengan', 'tangan')
def pegang(d, t, D, h=1.):
    p = campur(d, PH, lambda b: 1. if b.startswith(LENGAN) else 0.); n = .014 * gel(t, D) * h
    for b in ('lengan_atas_kanan', 'lengan_atas_kiri'): v = p[b]; p[b] = (v[0] + n, v[1], v[2])
    return p
def diam_p(t, D=4.0): return selesai(pegang(pose_diam(t, D), t, D))
def jalan_p(t, D=1.15): p = pose_jalan(t, D, A=.34); p['badan'] = (p['badan'][0], p['badan'][1] * .6, p['badan'][2]); return selesai(pegang(p, t, D, 1.6))
def E_(t, a, b, c_, d_): return float(ss((t - a) / (b - a)) * ss((d_ - t) / (d_ - c_)))
def mengelas(D=10.0):
    t0, t1 = 3.1, 6.9
    def fn(t):
        e = E_(t, .1, 1.5, 8.3, 9.9); tb = t * 4. / D; p = campur(pegang(pose_diam(tb), tb, 4.), PS, e); s = E_(t, 2.4, 3.0, 7.0, 7.7); u = float(np.clip((t - t0) / (t1 - t0), 0, 1)); u = .75 * u + .25 * ss(u)
        p = campur(p, jalan_las(u), lambda b: s if b.endswith('kanan') and b.startswith(LENGAN) else 0.)
        angguk = E_(t, 1.45, 1.85, 1.95, 2.5) * .16 - E_(t, 7.5, 7.9, 8.0, 8.6) * .14; v = p['kepala']; p['kepala'] = (v[0] + angguk, v[1] + .07 * (u - .5) * s, v[2])
        tp_ = NAIK * (1 - float(ss((t - 1.55) / .75) * ss((8.45 - t) / .85))); return selesai(p, tp_, E_(t, 3.0, 3.25, 6.75, 7.05), t)
    return ('Mengelas', D, fn, False)
def memeriksa(D=6.0):
    def fn(t):
        e = E_(t, .1, 1.4, 4.5, 5.9); tb = t * 4. / D; p = campur(pegang(pose_diam(tb), tb, 4.), PP, e); g = E_(t, 1.4, 2.0, 3.2, 3.8); w = np.sin(2 * np.pi * (t - 1.5) / 1.9); an = np.sin(2 * np.pi * (t - 3.5) / .8) * E_(t, 3.4, 3.8, 4.3, 4.9)
        v = p['tangan_kiri']; p['tangan_kiri'] = (v[0] + .10 * w * g, v[1] + .16 * w * g, v[2]); v = p['kepala']; p['kepala'] = (v[0] + .09 * an, v[1] + .04 * w * g, v[2] + .05 * w * g); return selesai(p)
    return ('Memeriksa Hasil', D, fn, False)

if __name__ == '__main__':
    print(tulis_glb(os.path.join(sys.argv[1], 'tukang_las.glb'), m, [('Diam', 4.0, diam_p, True), ('Jalan', 1.15, jalan_p, True), mengelas(), memeriksa()],
                    ground=(['kaki_kanan', 'kaki_kiri'], c['y_kaki']), res=.0054, segitiga=7500, info={'nama': 'Tukang Las', 'versi': '2.0', 'kategori': 'profesi'}))
    print('panjang kabel relatif', min(SISA), max(SISA))
