"""Penjual Jamu v2.0 (halus): penjual jamu gendong perempuan berkulit sawo matang, rambut disanggul berhias melati, kebaya merah muda berenda dengan
bintik bunga kecil, kain panjang hijau bermotif wajik ciptaan sendiri, selendang kuning bergaris yang menggendong bakul anyaman berisi lima botol jamu.
Tangan kanan menggenggam botol jamu kunyit, tangan kiri menggenggam gelas (jari-jari melingkar, bukan telapak datar). Jamu yang dituang dan isi gelas
punya tulang sendiri, posisi tangan dihitung dengan IK sehingga mulut botol selalu tepat di atas gelas.
Tulang: 18 tulang standar + aliran (jamu yang mengalir) + isi (tinggi jamu di gelas). Klip: Diam, Jalan, Menuang Jamu, Menawarkan (gelas disodorkan ke depan).
python3 penjual_jamu.py <folder_keluaran>"""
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


B = bahan({'kulit': '#b97a50', 'rambut': '#1d1311', 'atas': '#d2517c', 'bawah': '#2f6b52', 'sepatu': '#8a5530', 'renda': '#fbeef0', 'emas': '#e2b23e', 'motif': '#f0dfae', 'selendang': '#f2b632', 'lurik': '#c4562a',
           'bambu': '#dcb673', 'bambu_tua': '#b5813f', 'kain_dalam': '#a8412f', 'kunyit': '#f0951c', 'beras': '#efe0bf', 'pahit': '#5b3a1e', 'secang': '#c5354a', 'sirih': '#5f8a3a', 'tutup': '#c99a5e', 'daun': '#4f9a45', 'mulut': '#b33c44', 'pipi': '#d8836a'},
          {'sepatu': .5, 'rambut': .6, 'atas': .6, 'emas': .35, 'bawah': .7, 'kunyit': .25, 'beras': .25, 'pahit': .25, 'secang': .25, 'sirih': .25})
B['kaca'] = mat('#cfe9f0', .08, 0, None, .40); B['botol'] = mat('#dff0ee', .15)
m = ModelHemat('Penjual Jamu', B)
c = tubuh(m, dict(tinggi_total=1.58, lengan='panjang', bawah='rok', rok_bawah=.150, rok_lebar=.90, rambut='botak', bahu_lebar=.92, perut=.94, sudut_a=.62))
k = c['k']; HC = np.array([0, 1.645, .005]) * k; kh = k
def H(x, y, z): return HC + np.array([x, y, z]) * kh
def P(x, y, z): return np.array([x, y, z]) * k
yb = m.rok['y_bawah']
m.tambah(kerucut_elips(1.0 * k, yb, (.148 * k, .108 * k), (.196 * k, .158 * k), .012 * k), 'pinggul', 'bawah', k=.018, lentur=.06, prioritas=.014)
m.rok['prim'] = len(m.tambah_list) - 1; rokb = m.tambah_list[-1]['b']
m.tambah(elips(P(0, .985, 0), np.array([.158, .120, .116]) * k), 'pinggul', 'atas', k=.045, lentur=.08)

# ---- jari menggenggam: telapak pendek + empat jari melingkari benda bulat + ibu jari dari sisi lain
def genggam(sn, Rc):
    """Ganti tangan datar dengan tangan menggenggam silinder berjari-jari Rc (sumbu = arah ibu jari). Mengembalikan titik tengah genggaman (pose ikat)."""
    s = SISI[sn]; sh, el, wr, d, d2 = c['arah_lengan'][sn]; n = np.array([-s * np.cos(c['sudut_a']), -np.sin(c['sudut_a']), 0.]); zf = np.cross(n, d2); zf *= np.sign(zf[2])
    nm = 'tangan_' + sn; urut = [i for i, t in enumerate(m.tambah_list) if t['tulang'] == nm]
    for i in urut[1:]: m.tambah_list[i]['buang'] = True
    m.tambah_list[:] = [t for t in m.tambah_list if not t.get('buang')]
    m.rok['prim'] = next(i for i, t in enumerate(m.tambah_list) if t['b'] is rokb)
    pc = wr + d2 * .062 * k; R = np.stack([n, d2, zf], 1); C_ = pc + n * (.0165 * k + Rc) + d2 * .012 * k
    m.tambah(elips(pc, np.array([.0205, .044, .040]) * k, R), nm, 'kulit', k=.018, lentur=.03)
    def lingkar(b, z, r): return C_ + (Rc + r * .80) * (-n * np.cos(b) + d2 * np.sin(b)) + zf * z
    for j, z in enumerate((-.0285, -.0095, .0095, .0285)):
        r = (.0088 if j == 0 else .0098) * k; bs = np.radians(np.linspace(22, (150, 165, 168, 160)[j], 6)); q = [lingkar(b, z * k + .004 * k * np.sin(b), r) for b in bs]
        m.tambah(tabung_jalur(q, r), nm, 'kulit', k=.0045, lentur=.02)
    r = .0112 * k; q = [pc - d2 * .020 * k + zf * .026 * k] + [lingkar(np.radians(b), .0300 * k + e * k, r) for b, e in ((-38, .004), (-75, .008), (-112, .010))]
    m.tambah(tabung_jalur(q, r), nm, 'kulit', k=.010, lentur=.02)
    return dict(C=C_, n=n, d2=d2, zf=zf)
RB, RG = .0300 * k, .0285 * k                                     # jari-jari botol dan gelas di tempat genggam
GN = {'kanan': genggam('kanan', RB), 'kiri': genggam('kiri', RG)}

m.perhalus = 1; m.batas = 2.6; m.rata = [(lambda C: (C[:, 1] > .88 * k) & (C[:, 1] < 1.10 * k), .028), (lambda C: (C[:, 1] > yb - .02 * k) & (C[:, 1] < yb + .045 * k), .024), (lambda C: C[:, 1] < .10 * k, .026), (lambda C: C[:, 1] < .93 * k, .026), (lambda C: (np.abs(C[:, 0]) > .15 * k) & (C[:, 1] > .95 * k), .025)]
m.area = [(H(0, -.01, .09), .10 * k, .7), (P(0, 1.36, .10), .12 * k, 1.1), (P(0, 1.10, .06), .21 * k, 1.2)] + [(c['arah_lengan'][sn][2], .04 * k, 1.1) for sn in SISI]; m.bulat = [(HC, .17 * k, 3.2)] + [(GN[sn]['C'], .070 * k, 1.75) for sn in SISI]
# ---- rambut disanggul, telinga terlihat
m.tambah(elips(H(0, .055, -.022), np.array([.1235, .0965, .1235]) * kh), 'kepala', 'rambut', k=.012, lentur=.02)
m.tambah(elips(H(0, -.006, -.056), np.array([.1145, .108, .086]) * kh), 'kepala', 'rambut', k=.015, lentur=.02)
m.tambah(elips(H(0, .020, -.158), np.array([.072, .064, .052]) * kh), 'kepala', 'rambut', k=.014, lentur=.02)
for s_ in (-1, 1): m.cat(elips(H(s_ * .128, -.036, -.008), np.array([.016, .0085, .0085]) * kh), 'emas')
# ---- wajah
for s_ in (-1, 1):
    m.cat(elips(H(s_ * .047, .042, .107), np.array([.030, .009, .045]) * kh), 'kulit')
    m.cat(daerah(lambda Q, s_=s_: np.maximum.reduce([np.abs((Q[:, 1] - HC[1]) / kh - .0475 + 7.5 * ((s_ * Q[:, 0]) / kh - .044) ** 2) - .0036 + .05 * np.abs((s_ * Q[:, 0]) / kh - .044),
                                                      np.abs((s_ * Q[:, 0]) / kh - .046) - .025, .05 - (Q[:, 2] - HC[2]) / kh]) * kh, H(-.1, .02, 0), H(.1, .07, .2)), 'rambut')
    m.cat(elips(H(s_ * .0585, .0165, .100), np.array([.0085, .0026, .04]) * kh, rotz(s_ * .55)), 'mata')
m.cat(elips(H(0, -.0632, .12), np.array([.0135, .0052, .05]) * kh), 'mulut')
def bunga(p, n, r, tengah='emas'):                                # melati lima kelopak (cat)
    n = np.asarray(n, float) / np.linalg.norm(n); u = np.cross(n, (0, 1, 0)); u /= np.linalg.norm(u); v = np.cross(n, u)
    for q in range(5):
        a = 2 * np.pi * q / 5; r_ = u * np.cos(a) + v * np.sin(a); m.cat(elips(p + r_ * r, np.array([.82, .60, 2.1]) * r, np.stack([r_, np.cross(n, r_), n], 1)), 'renda')
    m.cat(elips(p, r * .45), tengah)
_n = np.array([-.86, .40, .10]); _n /= np.linalg.norm(_n)
for f_ in ((-.86, .36, .16), (-.90, .10, -.08), (-.74, .62, -.10)):
    _n = np.array(f_) / np.linalg.norm(f_); q = H(0, .055, -.022) + _n * .30 * kh
    for _ in range(30): q = q - _n * m.sdf(q[None])[0] * .9
    bunga(q, _n, .0125 * kh); m.area.append((q, .035 * k, .75))
# ---- kebaya
def tepi_kebaya(Q): return .925 * k - .035 * k * np.cos(np.clip(np.arctan2(Q[:, 0], Q[:, 2]), -1.6, 1.6)) - Q[:, 1]
m.cat(daerah(lambda Q: np.maximum.reduce([tepi_kebaya(Q), Q[:, 1] - 1.10 * k, np.abs(Q[:, 0]) - .205 * k]), P(-.3, .8, -.3), P(.3, 1.2, .3)), 'atas')
m.cat(daerah(lambda Q: np.maximum(np.abs(tepi_kebaya(Q) + .006 * k) - .009 * k, np.abs(Q[:, 0]) - .205 * k), P(-.3, .8, -.3), P(.3, 1.0, .3)), 'renda')
rng = np.random.default_rng(3)
for a in np.arange(-1.3, 1.31, .52):                              # bintik bunga di badan kebaya
    for iy, y in enumerate((1.000, 1.095, 1.190)):
        a2 = a + (0.26 if iy % 2 else 0); q = P(.16 * np.sin(a2), y, .12 * np.cos(a2)); n_ = np.array([np.sin(a2), 0, np.cos(a2)])
        if abs(q[0]) < .035 * k: continue
        m.cat(elips(q, np.array([.0118, .0118, .06]) * k, np.stack([(np.cos(a2), 0, -np.sin(a2)), (0, 1, 0), n_], 1)), 'renda')
def vk(y0, lebar): return lambda Q: np.maximum.reduce([np.abs(Q[:, 0]) - (Q[:, 1] - y0 * k) * lebar, y0 * k - Q[:, 1], Q[:, 1] - 1.47 * k, .015 * k - Q[:, 2]]) * .85
m.cat(daerah(vk(1.300, .60), P(-.2, 1.1, 0), P(.2, 1.5, .3)), 'renda'); m.cat(daerah(vk(1.332, .60), P(-.2, 1.1, 0), P(.2, 1.5, .3)), 'kulit')
m.cat(elips(P(0, 1.478, .008), np.array([.080, .066, .098]) * k), 'kulit')
for y in (1.235, 1.165, 1.095, 1.025): m.cat(elips(P(0, y, .13), np.array([.0125, .0125, .08]) * k), 'emas')
for sn in SISI:
    wr, d2 = c['arah_lengan'][sn][2], c['arah_lengan'][sn][4]
    m.cat(daerah(lambda Q, wr=wr, d2=d2: np.maximum(np.abs((Q - wr) @ d2 + .012 * k) - .0085 * k, np.linalg.norm(Q - wr, axis=1) - .07 * k), wr - .08, wr + .08), 'renda')
# ---- kain panjang: kisi wajik dengan titik di tengah, pita polos di tepi bawah
m.cat(daerah(lambda Q: np.maximum.reduce([.003 * k - tepi_kebaya(Q), yb + .014 * k - Q[:, 1], np.abs(Q[:, 0]) - .23 * k]), P(-.3, .1, -.3), P(.3, .95, .3)), 'bawah')
NW, TW = 11, .118 * k                                            # motif daun berpasangan dan titik, berselang-seling tiap baris
def sel(Q):
    v = (Q[:, 1] - yb - .102 * k) / TW; iv = np.round(v); u = np.arctan2(Q[:, 0], Q[:, 2]) * NW / (2 * np.pi) + .5 * (iv % 2); r = np.hypot(Q[:, 0], Q[:, 2])
    return (u - np.round(u)) * 2 * np.pi / NW * r, (v - iv) * TW, np.where((iv < 0) | (iv > 5) | (r > .23 * k), 1., -1.)
def lonjong(x, y, cx, cy, a, b_, r):
    p, q = (x - cx) * np.cos(r) + (y - cy) * np.sin(r), -(x - cx) * np.sin(r) + (y - cy) * np.cos(r); k0 = np.hypot(p / a, q / b_); return k0 * (k0 - 1) / np.maximum(np.hypot(p / a ** 2, q / b_ ** 2), 1e-6)
def daun(Q): x, y, luar = sel(Q); return np.maximum(lonjong(np.abs(x), y, .0185 * k, .004 * k, .0230 * k, .0105 * k, .95), luar)
def kuncup(Q): x, y, luar = sel(Q); return np.maximum(lonjong(x, y, 0, -.031 * k, .0098 * k, .0098 * k, 0), luar)
m.cat(daerah(daun, P(-.3, .1, -.3), P(.3, .95, .3)), 'motif'); m.cat(daerah(kuncup, P(-.3, .1, -.3), P(.3, .95, .3)), 'atas')
spt = [t['b'] for t in m.tambah_list if t['tulang'].startswith('kaki')]
m.cat(daerah(lambda Q: np.maximum(np.abs(Q[:, 1] - yb - .048 * k) - .008 * k, rokb.d(Q) - np.min([b.d(Q) for b in spt], 0) + .004), P(-.3, .05, -.3), P(.3, .25, .3)), 'motif')

# ---------------------------------------------------------------- bakul anyaman di punggung berisi botol jamu
def bola(r, p, bh, n=9, sisi=16): return Bubut(B, [(r * np.sin(a) if 0 < i < n - 1 else 0., -r * np.cos(a), bh) for i, a in enumerate(np.linspace(0, np.pi, n))], c=p, sisi=sisi)
def botol(p, warna, tb=.235, r=.0300, sumbu_=(0, 1, 0), sisi=20, isi_=.150):
    """Botol jamu: badan berisi jamu berwarna, leher bening, sumbat daun/gabus."""
    r_ = r * k; pr = [(0, 0), (.80, .000), (.96, .004), (1., .012), (1., .070), (1., isi_ - .012), (.97, isi_), (.86, isi_ + .014), (.62, isi_ + .026), (.44, isi_ + .038), (.40, isi_ + .052), (.40, tb - .016), (.47, tb - .013), (.47, tb - .006), (.40, tb - .003)]
    q = [(x * r_, h * k, warna if h < isi_ - .001 else 'botol') for x, h in pr]; q += [(.31 * r_, (tb - .002) * k, 'tutup'), (.34 * r_, (tb + .012) * k, 'tutup'), (.24 * r_, (tb + .018) * k, 'tutup'), (0, (tb + .019) * k, 'tutup')]
    return Bubut(B, q, c=p, sumbu=sumbu_, sisi=sisi)
BC = P(0, .965, -.268)                                            # dasar bakul
class Bakul(Bubut):
    """Benda putar dengan warna anyaman kotak-kotak berselang."""
    def mesh(s, res=None, segitiga=None):
        V, F, N, lab = super().mesh(); C_ = V[F].mean(1) - s.c; a = np.arctan2(C_ @ s.v, C_ @ s.u) / (2 * np.pi) * s.sisi / 2; h = (C_ @ s.w) / (.0205 * k)
        an = lab == s.matidx['bambu']; lab = np.where(an & ((np.floor(a + 1e-3) + np.floor(h + 1e-3)) % 2 == 0), s.matidx['bambu_tua'], lab); return V, F, N, lab
hb = .0205; prof = [(0, 0, 'bambu_tua'), (.110 * k, .000, 'bambu_tua'), (.120 * k, .004 * k, 'bambu_tua')]
for i in range(1, 11): h = i * hb; prof.append(((.121 + .036 * np.sin(np.pi / 2 * h / .205)) * k, h * k, 'bambu'))
prof += [(.157 * k, .212 * k, 'bambu_tua'), (.1635 * k, .216 * k, 'bambu_tua'), (.1655 * k, .224 * k, 'bambu_tua'), (.1635 * k, .232 * k, 'bambu_tua'), (.156 * k, .236 * k, 'bambu_tua'), (.1485 * k, .232 * k, 'bambu_tua'), (.146 * k, .222 * k, 'bambu_tua'), (.144 * k, .195 * k, 'kain_dalam'), (.075 * k, .188 * k, 'kain_dalam'), (0, .186 * k, 'kain_dalam')]
m.pasang(Bakul(B, prof, c=BC, sisi=44), 'badan')
for (a, r_), w in zip(((18, .088), (90, .092), (162, .088), (232, .084), (308, .084)), ('beras', 'kunyit', 'pahit', 'secang', 'sirih')):
    m.pasang(botol(BC + np.array([r_ * np.cos(np.radians(a)), .112, r_ * np.sin(np.radians(a))]) * k, w), 'badan')

# ---- selendang kuning bergaris: pita tertutup dari bahu kiri, menyilang dada, ke pinggang kanan, melingkari bakul
class Pita(Bagian):
    """Pita lebar tertutup yang mengikuti titik + arah luar (normal); garis-garis warna sepanjang pita."""
    def mesh(s, res=None, segitiga=None):
        T_, NR, L = s.a; n = len(T_); tg = np.roll(T_, -1, 0) - np.roll(T_, 1, 0); tg /= np.linalg.norm(tg, axis=1, keepdims=True)
        nr = NR - (NR * tg).sum(1)[:, None] * tg; nr /= np.linalg.norm(nr, axis=1, keepdims=True); b = np.cross(tg, nr); tb = .0042 * k
        ws = [-1, -.72, -.52, -.12, .12, .52, .72, 1]; wr_ = ['selendang', 'lurik', 'selendang', 'lurik', 'selendang', 'lurik', 'selendang']
        pt = [(w * (1 - tb / L[0] * .5), 1, wr_[i] if i < 7 else 'selendang') for i, w in enumerate(ws)] + [(1.0, 0, 'selendang')] + [(w * (1 - tb / L[0] * .5), -1, 'selendang') for w in ws[::-1]] + [(-1.0, 0, 'selendang')]
        np_ = len(pt); V = np.stack([T_ + b * (w * L)[:, None] + nr * (h * tb) for w, h, _ in pt], 1).reshape(-1, 3); N = np.stack([nr * h + b * (np.sign(w) * (1. if h == 0 else .35 if abs(w) > .9 else 0.)) for w, h, _ in pt], 1).reshape(-1, 3); N /= np.linalg.norm(N, axis=1, keepdims=True)
        F, lab = [], []
        for i in range(n):
            for j in range(np_):
                i2, j2 = (i + 1) % n, (j + 1) % np_; F += [(i * np_ + j, i2 * np_ + j, i2 * np_ + j2), (i * np_ + j, i2 * np_ + j2, i * np_ + j2)]; lab += [s.matidx[pt[j][2]]] * 2
        F = np.array(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]; return V, F, N, np.array(lab)
def keluar_badan(q, naik):                                       # tempelkan titik ke luar permukaan tubuh
    q = np.array(q, float)[None]
    for _ in range(14): q = q - m.normal(q) * (m.sdf(q) - naik)[:, None]
    return q[0], m.normal(q)[0]
KT = []                                                          # (titik, normal)
for q in ((.128, 1.462, .02), (.118, 1.42, .09), (.085, 1.33, .13), (.035, 1.235, .14), (-.03, 1.145, .13), (-.092, 1.075, .11), (-.150, 1.040, .045), (-.160, 1.022, -.030)): KT.append(keluar_badan(P(*q), .0095 * k))
for a, h, e in ((186, .085, 0), (206, .078, 0), (230, .075, 0), (254, .078, 0), (278, .092, 0), (304, .118, 0), (330, .160, 0), (352, .205, .004)):                         # sisi belakang bakul: kanan -> belakang -> kiri
    r = np.radians(a); rr = .121 + .036 * np.sin(np.pi / 2 * min(h, .205) / .205) + .010 + e; KT.append((BC + np.array([rr * np.cos(r), h, rr * np.sin(r)]) * k, np.array([np.cos(r), 0, np.sin(r)])))
KT.append((P(.168, 1.300, -.150), np.array([.75, .30, -.6]))); KT.append((P(.142, 1.425, -.085), np.array([.25, .75, -.6])))
def sebar(A, n):                                                 # Catmull-Rom tertutup, jarak antar titik merata
    A = np.array(A); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([A, A[:1]])[:, :3], axis=0), axis=1))]); X_ = np.vstack([A, A[:1]])
    return np.array([[kunci(x, list(zip(t, X_[:, j])), t[-1]) for j in range(A.shape[1])] for x in np.linspace(0, t[-1], n, endpoint=False)])
S_ = sebar([np.concatenate(q) for q in KT], 96); T_, NR = S_[:, :3], S_[:, 3:]; NR /= np.linalg.norm(NR, axis=1, keepdims=True)
for i in range(len(T_)):                                         # jangan ada bagian pita yang masuk ke tubuh
    for _ in range(6):
        d_ = m.sdf(T_[i:i + 1])[0]
        if d_ < .0085 * k: T_[i] = T_[i] + m.normal(T_[i:i + 1])[0] * (.0085 * k - d_)
for _ in range(3): T_ = .5 * T_ + .25 * (np.roll(T_, 1, 0) + np.roll(T_, -1, 0))
sl = Pita(B); sl.a = (T_, NR, np.full(len(T_), .034 * k)); m.pasang(sl, 'badan')

# ---------------------------------------------------------------- botol (tangan kanan) dan gelas (tangan kiri)
I, J = GN['kanan'], GN['kiri']
HG = .078                                                        # tinggi genggaman dari dasar botol
bt = botol(I['C'] - I['zf'] * HG * k, 'kunyit', sumbu_=I['zf'], sisi=28); bt.profil = bt.profil[:-4] + [(.33 * RB, .2335 * k, 'botol'), (.30 * RB, .215 * k, 'kunyit'), (0, .212 * k, 'kunyit')]      # tanpa sumbat, siap dituang
m.pasang(bt, 'tangan_kanan'); UB = I['C'] + I['zf'] * (.235 - HG) * k + I['n'] * .36 * RB * 0          # mulut botol
G0 = J['C'] - J['zf'] * .036 * k; TG = .118                      # dasar gelas, tinggi gelas
gl = [(0, .000), (.0235, .0005), (.0262, .003), (.0278, .012), (.0290, .045), (.0312, .080), (.0330, .1155), (.0322, TG), (.0308, .1155), (.0292, .080), (.0268, .045), (.0252, .014), (.0230, .0095), (0, .009)]
m.pasang(Bubut(B, [(r * k, h * k, 'kaca') for r, h in gl], c=G0, sumbu=J['zf'], sisi=32), 'tangan_kiri')
DI = .0105; TI = .080                                            # dasar isi, tinggi isi penuh
m.tulang('isi', 'tangan_kiri', G0 + J['zf'] * DI * k)
m.pasang(Bubut(B, [(0, 0, 'kunyit'), (.0222 * k, .0002 * k, 'kunyit'), (.0238 * k, .004 * k, 'kunyit'), (.0255 * k, .035 * k, 'kunyit'), (.0274 * k, .072 * k, 'kunyit'), (.0278 * k, .0785 * k, 'kunyit'), (.0262 * k, TI * k, 'kunyit'), (0, TI * k, 'kunyit')], c=G0 + J['zf'] * DI * k, sumbu=J['zf'], sisi=28), 'isi')
m.tulang('aliran', 'akar', P(0, 1.15, 0))
m.pasang(Bubut(B, [(0, 0, 'kunyit'), (.0052 * k, -.002, 'kunyit'), (.0058 * k, -.012, 'kunyit'), (.0048 * k, -.035, 'kunyit'), (.0040 * k, -.070, 'kunyit'), (.0042 * k, -.096, 'kunyit'), (0, -.100, 'kunyit')][::-1], c=P(0, 1.15, 0), sisi=14), 'aliran')
ISI0 = .62; m.skala_awal = {'aliran': .001, 'isi': (1, ISI0, 1)}

# ---------------------------------------------------------------- pose (IK)
_, ik, W_dari = siapkan_ik(m, c); X = lambda *a: np.array(a, float)
def arah(v): v = np.array(v, float); return v / np.linalg.norm(v)
def tenang():
    p = {b: (0., 0., 0.) for b in m.names if b not in ('akar', 'isi', 'aliran')}
    for sn, s in SISI.items():
        for a, v in (('lengan_atas_', (0, 0, -s * .40)), ('lengan_bawah_', (-.16, 0, 0)), ('tangan_', (0, 0, -s * .04))): p[a + sn] = v
    return p
T0 = tenang(); T0['badan'] = (.04, 0, 0); UP = X(0, 1, 0)
def vec(p, sn): return [*p['lengan_atas_' + sn], *p['lengan_bawah_' + sn][:2], *p['tangan_' + sn]]
PH = dict(T0)
PH.update(ik('kiri', PH, [J['C']], [P(.165, 1.060, .285)], [(J['zf'], UP, 1.5), (J['d2'], arah((-.45, 0, .9)), .4)], [-.45, .1, -.45, -1.3, 0, 0, 0, 0]))
PH.update(ik('kanan', PH, [I['C']], [P(-.215, 1.010, .270)], [(I['zf'], arah((.05, 1, .05)), 1.5), (I['d2'], arah((.25, 0, .95)), .4)], [-.4, 0, .45, -1.4, 0, 0, 0, 0]))
PT = dict(T0); PT.update({'badan': (.07, .02, 0), 'kepala': (.30, .02, 0)})
GT = P(.028, 1.060, .330)                                        # titik genggam gelas saat menuang
PT.update(ik('kiri', PT, [J['C']], [GT], [(J['zf'], UP, 1.6), (J['d2'], arah((-.80, 0, .6)), .4)], [-.7, .2, -.45, -1.4, 0, 0, 0, 0]))
BIBIR = GT + UP * (TG - .036) * k                                # tengah bibir gelas
NT = 8; UT = np.linspace(0, 1, NT); JL = []; x0 = [-.8, .1, .4, -1.4, 0, 0, 0, 0]
for u in UT:                                                     # u: 0 = botol miring sedikit, 1 = menuang
    th = np.radians(28 + 80 * u); ax = np.array([np.sin(th), np.cos(th), 0.]); mulut = BIBIR + X(-.022, .078 + .030 * (1 - u), 0) * k
    p = ik('kanan', PT, [UB, I['C']], [mulut, mulut - ax * (.235 - HG) * k], [(I['zf'], ax, 1.2), (I['d2'], arah((.10, -.05 - .2 * u, 1)), .35)], x0); x0 = vec(p, 'kanan'); JL.append(x0)
JL = np.array(JL)
def miring(u):
    v = [kunci(u, list(zip(UT, JL[:, i]))) for i in range(8)]; return {'lengan_atas_kanan': tuple(v[:3]), 'lengan_bawah_kanan': (v[3], v[4], 0.), 'tangan_kanan': tuple(v[5:])}
PW = dict(PH); PW.update({'badan': (.13, .06, 0), 'kepala': (.02, .02, .05)})
PW.update(ik('kiri', PW, [J['C']], [P(.115, 1.215, .505)], [(J['zf'], UP, 1.6), (J['d2'], arah((-.25, .05, .95)), .4)], [-1.2, .1, -.3, -.7, 0, 0, 0, 0]))
PW.update(ik('kanan', PW, [I['C']], [P(-.215, 1.030, .285)], [(I['zf'], arah((.05, 1, .0)), 1.5), (I['d2'], arah((.25, 0, .95)), .4)], vec(PH, 'kanan')))
iU = np.linalg.inv(m.W0()['tangan_kanan'])

def selesai(pose, alir=0., isi=ISI0):
    """Sudut -> offset; aliran jamu diletakkan tegak dari mulut botol sampai permukaan jamu di gelas."""
    off = gabung(pose, kerangka=c['kerangka']); W = m.fk(off); W0 = m.W0(); M = np.eye(4); M[:3, 3] = W0['aliran'][:3, 3]; s_ = (.001, .001, .001)
    if alir > .002:
        q = W['tangan_kanan'] @ np.append((iU @ np.append(UB, 1))[:3], 1); g = W['tangan_kiri'] @ np.linalg.inv(W0['tangan_kiri']) @ np.append(G0 + J['zf'] * (DI + TI * isi) * k, 1); x = (q[:3] * 1.)
        ax = W['tangan_kanan'][:3, :3] @ I['zf']; tepi = X(0, -1, 0) - (X(0, -1, 0) @ ax) * ax; x = x + tepi / max(np.linalg.norm(tepi), .2) * .0065 * k - ax * .002
        pj = max(x[1] - g[1], .01) + .002; M[:3, 3] = x; s_ = (alir, pj / .100 * min(1., alir * 1.0), alir)
    off['aliran'] = np.linalg.inv(W0['aliran']) @ M; Mi = np.eye(4); off['isi'] = Mi
    Rz = np.stack([np.cross(J['zf'], J['n']) * -1, J['zf'], J['n']], 1); S4 = np.eye(4); S4[:3, :3] = Rz @ np.diag([1, isi, 1]) @ Rz.T; off['isi'] = S4
    off['aliran'][:3, :3] = off['aliran'][:3, :3] @ np.diag(s_); return off
LENGAN = ('lengan', 'tangan')
def pegang(d, t, D, h=1.):
    p = campur(d, PH, lambda b: 1. if b.startswith(LENGAN) else 0.); n = .012 * gel(t, D) * h
    for b in ('lengan_atas_kanan', 'lengan_atas_kiri'): v = p[b]; p[b] = (v[0] + n, v[1], v[2])
    v = p['badan']; p['badan'] = (v[0] + .04, v[1], v[2]); return p
def diam_p(t, D=4.0): return selesai(pegang(pose_diam(t, D), t, D))
def jalan_p(t, D=1.2):
    p = pose_jalan(t, D, A=.17)
    for sn in SISI:
        th, kn = p['paha_' + sn][0], .42 * p['betis_' + sn][0]; p['betis_' + sn] = (kn, 0, 0); p['kaki_' + sn] = (-(th + kn) * .92 + .35 * (p['kaki_' + sn][0] + (th + kn / .42) * .92), 0, 0)
    p['badan'] = (p['badan'][0], p['badan'][1] * .5, p['badan'][2] * .6); return selesai(pegang(p, t, D, .8))
def E_(t, a, b, c_, d_): return float(ss((t - a) / (b - a)) * ss((d_ - t) / (d_ - c_)))
def menuang(D=8.0):
    def fn(t):
        e = E_(t, .1, 1.5, 6.4, 7.9); tb = t * 4. / D; d = pegang(pose_diam(tb), tb, 4.); u = E_(t, 1.5, 2.6, 4.9, 6.0)
        T = dict(PT); T.update(miring(u)); p = campur(d, T, e); al = E_(t, 2.35, 2.75, 4.85, 5.2)
        isi = ISI0 + (1 - ISI0) * float(np.clip((t - 2.6) / 2.4, 0, 1)) * 1.0 if t < 5.4 else ISI0 + (1 - ISI0) * float(1 - ss((t - 6.2) / 1.7))
        v = p['kepala']; p['kepala'] = (v[0], v[1], v[2] + .03 * np.sin(2 * np.pi * (t - 2.5) / 2.4) * u); return selesai(p, al, isi)
    return ('Menuang Jamu', D, fn, False)
def menawarkan(D=5.0):
    def fn(t):
        e = E_(t, .1, 1.3, 3.5, 4.9); tb = t * 4. / D; p = campur(pegang(pose_diam(tb), tb, 4.), PW, e); g = np.sin(2 * np.pi * (t - 1.5) / .9) * E_(t, 1.4, 1.9, 2.7, 3.4)
        v = p['kepala']; p['kepala'] = (v[0] + .09 * g, v[1], v[2]); v = p['lengan_atas_kiri']; p['lengan_atas_kiri'] = (v[0] + .02 * g, v[1], v[2]); return selesai(p)
    return ('Menawarkan', D, fn, False)

if __name__ == '__main__':
    print(tulis_glb(os.path.join(sys.argv[1], 'penjual_jamu.glb'), m, [('Diam', 4.0, diam_p, True), ('Jalan', 1.2, jalan_p, True), menuang(), menawarkan()],
                    ground=(['kaki_kanan', 'kaki_kiri'], c['y_kaki']), res=.0052, segitiga=6500, info={'nama': 'Penjual Jamu', 'versi': '2.0', 'kategori': 'profesi'}))
