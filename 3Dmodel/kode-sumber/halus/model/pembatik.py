"""Pembatik v2.0 (halus): perajin batik tulis perempuan berkulit kuning langsat, rambut hitam disanggul dengan tusuk konde kayu, anting emas,
kebaya toska berlengan panjang dengan kerah V berenda, kain panjang cokelat bermotif garis miring dan titik ciptaan sendiri, selop cokelat
(semuanya cat di atas satu permukaan tubuh yang mulus). Tangan kanan memegang canting (gagang bambu, cawan tembaga, cucuk kecil),
tangan kiri memegang bilah kayu tempat kain mori menjuntai; motif bunga di kain itu baru sebagian selesai. Kain punya tulang sendiri sehingga
selalu menjuntai lurus ke bawah. Posisi tangan dihitung dengan IK supaya ujung canting benar-benar menyentuh kain.
Tulang: 18 tulang standar + kain. Klip: Diam, Jalan, Membatik (canting menggambar garis lilin di kain), Memamerkan Kain (kain diangkat ke depan).
python3 pembatik.py <folder_keluaran>"""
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


B = bahan({'kulit': '#d9a27a', 'rambut': '#1d1311', 'atas': '#1f9c91', 'bawah': '#6a3a20', 'sepatu': '#7a4a2c', 'renda': '#f2ead2', 'emas': '#e2b23e',
           'motif': '#efdcb0', 'mori': '#fbf4e2', 'cokelat': '#8a4a22', 'nila': '#2c4a8c', 'kayu': '#a9713f', 'bambu': '#d8b46a', 'tembaga': '#c9743a', 'lilin': '#8f5a1c', 'mulut': '#c2474d'},
          {'sepatu': .5, 'rambut': .6, 'atas': .55, 'emas': .35, 'tembaga': .35, 'lilin': .35, 'mori': .8, 'bawah': .7})
m = ModelHemat('Pembatik', B)
c = tubuh(m, dict(tinggi_total=1.60, lengan='panjang', bawah='rok', rok_bawah=.150, rok_lebar=.90, rambut='botak', bahu_lebar=.91, perut=.90, sudut_a=.62))
k = c['k']; HC = np.array([0, 1.645, .005]) * k; kh = k
def H(x, y, z): return HC + np.array([x, y, z]) * kh
def P(x, y, z): return np.array([x, y, z]) * k
yb = m.rok['y_bawah']
m.tambah(kerucut_elips(1.0 * k, yb, (.146 * k, .106 * k), (.196 * k, .158 * k), .012 * k), 'pinggul', 'bawah', k=.018, lentur=.06, prioritas=.014)      # kain panjang mulus dari pinggul
m.rok['prim'] = len(m.tambah_list) - 1; rokb = m.tambah_list[-1]['b']
m.tambah(elips(P(0, .985, 0), np.array([.156, .120, .114]) * k), 'pinggul', 'atas', k=.045, lentur=.08)      # pinggul mulus: tepi atas kain tidak berusuk
m.perhalus = 1; m.batas = 3.7; m.rata = [(lambda C: (C[:, 1] > .88 * k) & (C[:, 1] < 1.10 * k), .028), (lambda C: (C[:, 1] > yb - .02 * k) & (C[:, 1] < yb + .045 * k), .024), (lambda C: C[:, 1] < .10 * k, .026), (lambda C: C[:, 1] < .93 * k, .055), (lambda C: (np.abs(C[:, 0]) > .15 * k) & (C[:, 1] > .95 * k), .032)]
m.area = [(H(0, -.01, .09), .10 * k, .7), (P(0, 1.36, .10), .12 * k, 1.1), (P(0, 1.10, .10), .13 * k, .8)] + [(c['arah_lengan'][sn][2], .05 * k, 1.1) for sn in SISI]; m.bulat = [(HC, .17 * k, 3.4)]
# ---- rambut disanggul, telinga terlihat
m.tambah(elips(H(0, .055, -.022), np.array([.1235, .0965, .1235]) * kh), 'kepala', 'rambut', k=.012, lentur=.02)
m.tambah(elips(H(0, -.006, -.056), np.array([.1145, .108, .086]) * kh), 'kepala', 'rambut', k=.015, lentur=.02)
m.tambah(elips(H(0, .132, -.098), np.array([.068, .056, .058]) * kh), 'kepala', 'rambut', k=.014, lentur=.02)
for s_ in (-1, 1): m.cat(elips(H(s_ * .128, -.036, -.008), np.array([.016, .0085, .0085]) * kh), 'emas')                       # anting
# ---- wajah: alis tipis melengkung, bulu mata, bibir, dan bunga melati di sisi kiri rambut (semua cat)
for s_ in (-1, 1):
    m.cat(elips(H(s_ * .047, .042, .107), np.array([.030, .009, .045]) * kh), 'kulit')
    m.cat(daerah(lambda Q, s_=s_: np.maximum.reduce([np.abs((Q[:, 1] - HC[1]) / kh - .0475 + 7.5 * ((s_ * Q[:, 0]) / kh - .044) ** 2) - .0034 + .05 * np.abs((s_ * Q[:, 0]) / kh - .044),
                                                      np.abs((s_ * Q[:, 0]) / kh - .046) - .025, .05 - (Q[:, 2] - HC[2]) / kh]) * kh, H(-.1, .02, 0), H(.1, .07, .2)), 'rambut')
    m.cat(elips(H(s_ * .0585, .0165, .100), np.array([.0085, .0026, .04]) * kh, rotz(s_ * .55)), 'mata')
m.cat(elips(H(0, -.0632, .12), np.array([.0135, .0052, .05]) * kh), 'mulut')
_bn = np.array([.80, .46, .38]); _bn /= np.linalg.norm(_bn); _bp = H(0, .058, -.022) + _bn * .114 * kh; _bu = np.cross(_bn, (0, 1, 0)); _bu /= np.linalg.norm(_bu); _bv = np.cross(_bn, _bu)
for q in range(5):
    a = 2 * np.pi * q / 5; r_ = _bu * np.cos(a) + _bv * np.sin(a); m.cat(elips(_bp + r_ * .0145 * kh, np.array([.0118, .0085, .03]) * kh, np.stack([r_, np.cross(_bn, r_), _bn], 1)), 'renda')
m.cat(elips(_bp, .0062 * kh), 'emas'); m.area.append((_bp, .04 * k, .65))
# ---- kebaya: menutup pinggul, tepi bawah melengkung berenda, kerah V berenda, belahan depan
def tepi_kebaya(Q): return .925 * k - .035 * k * np.cos(np.clip(np.arctan2(Q[:, 0], Q[:, 2]), -1.6, 1.6)) - Q[:, 1]
m.cat(daerah(lambda Q: np.maximum.reduce([tepi_kebaya(Q), Q[:, 1] - 1.10 * k, np.abs(Q[:, 0]) - .205 * k]), P(-.3, .8, -.3), P(.3, 1.2, .3)), 'atas')
m.cat(daerah(lambda Q: np.maximum(np.abs(tepi_kebaya(Q) + .006 * k) - .009 * k, np.abs(Q[:, 0]) - .205 * k), P(-.3, .8, -.3), P(.3, 1.0, .3)), 'renda')
def vk(y0, lebar): return lambda Q: np.maximum.reduce([np.abs(Q[:, 0]) - (Q[:, 1] - y0 * k) * lebar, y0 * k - Q[:, 1], Q[:, 1] - 1.47 * k, .015 * k - Q[:, 2]]) * .85
m.cat(daerah(vk(1.300, .60), P(-.2, 1.1, 0), P(.2, 1.5, .3)), 'renda'); m.cat(daerah(vk(1.332, .60), P(-.2, 1.1, 0), P(.2, 1.5, .3)), 'kulit')
m.cat(elips(P(0, 1.478, .008), np.array([.080, .066, .098]) * k), 'kulit')
for y in (1.235, 1.165, 1.095, 1.025): m.cat(elips(P(0, y, .13), np.array([.0135, .0135, .08]) * k), 'emas')                    # bros kancing
for sn in SISI:
    wr, d2 = c['arah_lengan'][sn][2], c['arah_lengan'][sn][4]
    m.cat(daerah(lambda Q, wr=wr, d2=d2: np.maximum(np.abs((Q - wr) @ d2 + .012 * k) - .0085 * k, np.linalg.norm(Q - wr, axis=1) - .07 * k), wr - .08, wr + .08), 'renda')
# ---- kain panjang: garis miring bergelombang dan titik (motif ciptaan sendiri)
NM = 4; TM = .250 * k
m.cat(daerah(lambda Q: np.maximum.reduce([.003 * k - tepi_kebaya(Q), yb + .014 * k - Q[:, 1], np.abs(Q[:, 0]) - .23 * k]), P(-.3, .1, -.3), P(.3, .95, .3)), 'bawah')      # paha di balik kain ikut warna kain
def uv(Q): a = np.arctan2(Q[:, 0], Q[:, 2]); return a, Q[:, 1] + .014 * k * np.sin(3 * NM * a)
def miring(Q):
    a, y = uv(Q); f = (y / TM + NM * a / (2 * np.pi)) % 1.
    return np.maximum.reduce([np.abs(f - .5) * TM - .0145 * k, yb + .026 * k - Q[:, 1], tepi_kebaya(Q) * -1 + .012 * k, np.abs(Q[:, 0]) - .23 * k]) * .8
m.cat(daerah(miring, P(-.3, .1, -.3), P(.3, .95, .3)), 'motif')
def titik(Q):
    a, y = uv(Q); f = y / TM + NM * a / (2 * np.pi); nj = 8; ia = np.round(a / (2 * np.pi) * nj); a0 = ia * 2 * np.pi / nj
    yc = (np.round(y / TM + NM * a0 / (2 * np.pi)) - NM * a0 / (2 * np.pi)) * TM
    r = np.hypot(Q[:, 0], Q[:, 2]); return np.maximum.reduce([np.hypot((a - a0) * r, y - yc) - .0240 * k, Q[:, 1] - .845 * k, .170 * k - Q[:, 1]])
m.cat(daerah(titik, P(-.3, .1, -.3), P(.3, .95, .3)), 'motif')
spt = [t['b'] for t in m.tambah_list if t['tulang'].startswith('kaki')]
m.cat(daerah(lambda Q: np.maximum(np.abs(Q[:, 1] - yb - .022 * k) - .009 * k, rokb.d(Q) - np.min([b.d(Q) for b in spt], 0) + .004), P(-.3, .05, -.3), P(.3, .2, .3)), 'motif')
# ---- tusuk konde
tk = Kawat(B, 'kayu', .0042 * k, sisi=8); q0, q1 = H(-.092, .172, -.096), H(.088, .096, -.106); tk.tambah_jalur(np.array([q0 + (q1 - q0) * t for t in np.linspace(0, 1, 5)])); m.pasang(tk, 'kepala')
def bola(r, p, bh, n=9, sisi=16): return Bubut(B, [(r * np.sin(a) if 0 < i < n - 1 else 0., -r * np.cos(a), bh) for i, a in enumerate(np.linspace(0, np.pi, n))], c=p, sisi=sisi)
m.pasang(bola(.0105 * k, q0, 'emas'), 'kepala')

# ---------------------------------------------------------------- kain mori pada bilah kayu (tulang 'kain')
INFO, ik, W_dari = siapkan_ik(m, c)
for sn in SISI: m.bulat.append((INFO[sn]['pc'], .075 * k, 3.0))
J = INFO['kiri']; I = INFO['kanan']
RB = .0095 * k; PG = J['pc'] + J['n'] * (.0215 * k + RB) + J['d2'] * .004 * k          # titik genggam = sumbu bilah
m.tulang('kain', 'tangan_kiri', PG)
LX, LY = .37 * k, .43 * k                                       # lebar dan panjang kain
bl = Kawat(B, 'kayu', RB, sisi=14); bl.tambah_jalur(np.array([PG + V_ for V_ in np.linspace((-LX / 2 - .035 * k, 0, 0), (LX / 2 + .035 * k, 0, 0), 5)])); m.pasang(bl, 'kain')
for s_ in (-1, 1): m.pasang(bola(.0145 * k, PG + np.array([s_ * (LX / 2 + .035 * k), 0, 0]), 'kayu'), 'kain')

def permukaan(x, y):
    """Titik tengah kain: x (-LX/2..LX/2), y (0 di bilah .. LY di bawah); berombak lembut ke bawah."""
    return .010 * k * np.sin(x / LX * 2 * np.pi * 1.5 + .6) * ss(np.asarray(y) / LY * 1.1)
class KainMori(Bagian):
    """Lembar kain dua sisi (depan dan belakang) + motif sebagai lembar warna yang menempel rata di permukaan kain."""
    def mesh(s, res=None, segitiga=None):
        VV, NN, FF, LL = [], [], [], []; T_ = .0013 * k
        def tempel(x, y, sg, naik):                             # (x, y) -> titik dan normal di sisi sg
            z = permukaan(x, y); h = 1e-4; gx = (permukaan(x + h, y) - permukaan(x - h, y)) / (2 * h); gy = (permukaan(x, y + h) - permukaan(x, y - h)) / (2 * h)
            n = np.stack([-gx, gy, np.ones_like(z)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True)
            atas = RB * ss(1 - y / (.03 * k))                   # bagian atas membungkus bilah
            p = np.stack([x, -y, z], 1) + n * (sg * (T_ + naik + atas))[:, None] if np.ndim(atas) else None
            return PG + p, n * sg
        def tambah(P_, N_, F_, bh):
            b = sum(len(q) for q in VV); VV.append(P_); NN.append(N_); FF.append(np.array(F_, np.int64) + b); LL.append(np.full(len(F_), s.matidx[bh]))
        nx, ny = 25, 21; X, Y = np.meshgrid(np.linspace(-LX / 2, LX / 2, nx), np.concatenate([[0, .008 * k, .016 * k, .024 * k], np.linspace(.034 * k, LY, ny - 4)]))
        G = [(i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j) for i in range(ny - 1) for j in range(nx - 1)]
        for sg in (1, -1):
            p, n = tempel(X.ravel(), Y.ravel(), sg, 0.); tambah(p, n, [t for q in G for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3]))], 'mori')
        # tepi kain (sisi kiri, kanan, bawah) supaya rapat
        for x, y, nr in ((np.full(ny, -LX / 2), Y[:, 0], (-1, 0, 0)), (np.full(ny, LX / 2), Y[:, 0], (1, 0, 0)), (X[0], np.full(nx, LY), (0, -1, 0))):
            a, _ = tempel(x, y, 1, 0.); b, _ = tempel(x, y, -1, 0.); q = len(a)
            tambah(np.vstack([a, b]), np.tile(np.array(nr, float), (2 * q, 1)), [t for i in range(q - 1) for t in ((i, i + 1, q + i + 1), (i, q + i + 1, q + i))], 'mori')
        def bentuk(px, py, bh, naik=.0005):                      # poligon cembung (kipas dari pusat, dua cincin supaya ikut lengkung)
            cx, cy = px.mean(), py.mean(); m_ = len(px); x = np.concatenate([[cx], cx + (px - cx) * .55, px]); y = np.concatenate([[cy], cy + (py - cy) * .55, py])
            F_ = []
            for i in range(m_):
                j = (i + 1) % m_; F_ += [(0, 1 + i, 1 + j), (1 + i, 1 + m_ + i, 1 + m_ + j), (1 + i, 1 + m_ + j, 1 + j)]
            for sg in (1, -1):
                p, n = tempel(x, y, sg, naik * k); tambah(p, n, F_, bh)
        th = np.linspace(0, 2 * np.pi, 12, endpoint=False)
        def lonjong(cx, cy, a, b, r, bh, naik=.0005):
            u, v = a * np.cos(th), b * np.sin(th); bentuk(cx + u * np.cos(r) - v * np.sin(r), cy + u * np.sin(r) + v * np.cos(r), bh, naik)
        def pita(y0, y1, bh):
            x = np.linspace(-LX / 2, LX / 2, 25); xx = np.concatenate([x, x]); yy = np.concatenate([np.full(25, y0), np.full(25, y1)])
            for sg in (1, -1):
                p, n = tempel(xx, yy, sg, .0004 * k); tambah(p, n, [t for i in range(24) for t in ((i, i + 1, 26 + i), (i, 26 + i, 25 + i))], bh)
        pita(.040 * k, .052 * k, 'cokelat'); pita(LY - .034 * k, LY - .016 * k, 'cokelat')
        dx, dy = .088 * k, .088 * k
        for j in range(4):                                       # bunga empat kelopak; baris bawah belum selesai (tinggal titik panduan)
            for i in range(4):
                cx, cy = (i - 1.5) * dx, .100 * k + j * dy
                selesai = j < 2 or (j == 2 and i in (0, 1))
                if selesai:
                    for q in range(4):
                        r = np.pi / 4 + q * np.pi / 2; lonjong(cx + .0205 * k * np.cos(r), cy + .0205 * k * np.sin(r), .0185 * k, .0098 * k, r, 'cokelat' if (i + j) % 2 else 'nila')
                    lonjong(cx, cy, .0062 * k, .0062 * k, 0, 'emas', .0009)
                else: lonjong(cx, cy, .0050 * k, .0050 * k, 0, 'cokelat')
                if i < 3 and j < 3: lonjong(cx + dx / 2, cy + dy / 2, .0062 * k, .0062 * k, 0, 'cokelat')
        V_, N_, F_, lb = np.vstack(VV), np.vstack(NN), np.vstack(FF), np.concatenate(LL)
        fn = np.cross(V_[F_[:, 1]] - V_[F_[:, 0]], V_[F_[:, 2]] - V_[F_[:, 0]]); bal = (fn * N_[F_].sum(1)).sum(1) < 0; F_[bal] = F_[bal][:, ::-1]
        return V_, F_, N_, lb
m.pasang(KainMori(B), 'kain')

# ---------------------------------------------------------------- canting (tangan kanan)
ax = I['zf'] * .80 + I['d2'] * .55 + I['n'] * .12; ax /= np.linalg.norm(ax); CG = I['pc'] + I['zf'] * .040 * k + I['n'] * .012 * k + I['d2'] * .006 * k
up = -I['n'] - (-I['n'] @ ax) * ax; up /= np.linalg.norm(up)                    # "atas" canting (bukaan cawan)
kc = 1.25 * k                                                   # canting sedikit diperbesar agar terlihat jelas
def Cn(a, b): return CG + ax * a * kc + up * b * kc
gg = Bubut(B, [(0., -.034 * kc, 'bambu'), (.0062 * kc, -.033 * kc, 'bambu'), (.0072 * kc, -.025 * kc, 'bambu'), (.0066 * kc, .02 * kc, 'bambu'), (.0074 * kc, .034 * kc, 'cokelat'), (.0074 * kc, .040 * kc, 'bambu'), (.0062 * kc, .070 * kc, 'bambu'), (.0050 * kc, .080 * kc, 'tembaga'), (.0042 * kc, .092 * kc, 'tembaga'), (0., .094 * kc, 'tembaga')], c=CG, sumbu=ax, sisi=16)
m.pasang(gg, 'tangan_kanan')
cw = [(0., -.0135), (.0070, -.0128), (.0125, -.0080), (.0150, .0000), (.0140, .0080), (.0122, .0122), (.0112, .0126), (.0106, .0118), (.0118, .0060), (0., .0050)]
m.pasang(Bubut(B, [(r * kc, h * kc, 'tembaga' if i < 8 else 'lilin') for i, (r, h) in enumerate(cw)], c=Cn(.103, .0), sumbu=up, sisi=22), 'tangan_kanan')          # cawan berisi lilin malam
cc = Kawat(B, 'tembaga', .0021 * kc, sisi=8); cc.tambah_jalur(np.array([Cn(.114, -.002), Cn(.121, .0005), Cn(.127, .0010), Cn(.132, -.0010), Cn(.136, -.0050)])); m.pasang(cc, 'tangan_kanan')
UJ = Cn(.1365, -.0058)                                           # ujung cucuk

# ---------------------------------------------------------------- pose
def tenang():
    p = {b: (0., 0., 0.) for b in m.names if b not in ('akar', 'kain')}
    for sn, s in SISI.items():
        for a, v in (('lengan_atas_', (0, 0, -s * .40)), ('lengan_bawah_', (-.16, 0, 0)), ('tangan_', (0, 0, -s * .04))): p[a + sn] = v
    return p
T0 = tenang(); X = lambda *a: np.array(a, float)
def arah(v): v = np.array(v, float); return v / np.linalg.norm(v)
# pegang: bilah mendatar di depan kiri badan, telapak kiri di atas bilah; canting siap di depan dada
PH = dict(T0)
PH.update(ik('kiri', PH, [PG], [P(.225, 1.045, .315)], [(J['n'], X(0, -1, 0), 1.2), (J['zf'], X(-1, 0, 0), 1.)], [-.45, .1, -.45, -1.2, 0, 0, 0, 0]))
PH.update(ik('kanan', PH, [CG], [P(-.150, 1.075, .300)], [(ax, arah((.62, .42, .66)), 1.), (up, arah((-.25, .90, -.35)), .8)], [-.4, 0, .45, -1.6, 0, 0, 0, 0]))
# membatik: kain diputar menghadap kanan depan, ujung canting menyentuh kain
YAW = -.95; RK = roty(YAW); NK = RK @ X(0, 0, 1); UK = RK @ X(1, 0, 0)
PM = dict(T0); PM.update({'badan': (.06, .05, 0), 'kepala': (.24, .10, 0)})
BT = P(.150, 1.215, .315)
PM.update(ik('kiri', PM, [PG], [BT], [(J['n'], X(0, -1, 0), 1.2), (J['zf'], -UK, 1.)], [-.7, .2, -.45, -1.4, 0, 0, 0, 0]))
def titik_kain(x, y): return BT + UK * x * k - X(0, 1, 0) * y * k + NK * (permukaan(x * k, y * k) + .0024 * k)
def lengan_gambar(x, y, x0, jauh=0.):
    return ik('kanan', PM, [UJ], [titik_kain(x, y) + NK * jauh * k], [(ax, arah(-NK * .80 + X(0, -.25, 0) + UK * .45), 1.), (up, arah((0, 1, 0)), .7)], x0)
def vec(p): return [*p['lengan_atas_kanan'], *p['lengan_bawah_kanan'][:2], *p['tangan_kanan']]
JALUR = []; x0 = [-.7, .3, .3, -1.4, .2, 0, 0, 0]
TM_ = np.linspace(0, 1, 15)
for u in TM_:
    p = lengan_gambar(.010 + .120 * u, .262 + .018 * np.sin(2 * np.pi * 2.0 * u), x0); x0 = vec(p); JALUR.append(x0)
JALUR = np.array(JALUR)
def gambar(u):                                                    # u 0..1 sepanjang garis -> sudut lengan kanan
    v = [kunci(u, list(zip(TM_, JALUR[:, i]))) for i in range(8)]
    return {'lengan_atas_kanan': tuple(v[:3]), 'lengan_bawah_kanan': (v[3], v[4], 0.), 'tangan_kanan': tuple(v[5:])}
PJ = dict(PM); PJ.update(lengan_gambar(.010, .262, JALUR[0], .07))                                    # canting siap, 7 cm dari kain
# memamerkan: bilah diangkat ke depan bahu, kain menghadap depan
PP = dict(PH); PP.update({'badan': (-.05, -.06, .02), 'kepala': (-.02, .20, .05)})
PP.update(ik('kiri', PP, [PG], [P(.205, 1.390, .390)], [(J['n'], X(0, -.94, .2), 1.), (J['zf'], X(-1, 0, 0), 1.)], [-1.2, .1, -.3, -.9, 0, 0, 0, 0]))
PP.update(ik('kanan', PP, [CG], [P(-.235, 1.190, .270)], [(ax, arah((.55, .60, .58)), 1.), (up, arah((-.3, .80, -.50)), .8)], vec(PH)))

def selesai(pose, Rk, akhir=None):
    """Pose sudut -> offset tulang; tulang kain diarahkan ke orientasi dunia Rk (kain selalu menjuntai)."""
    off = gabung(pose, kerangka=c['kerangka']); W = m.fk(off); M = np.eye(4); M[:3, :3] = W['tangan_kiri'][:3, :3].T @ Rk; off['kain'] = M; return off
LENGAN = ('lengan', 'tangan')
def pegang(dasar, t, D, h=1.):
    p = campur(dasar, PH, lambda b: 1. if b.startswith(LENGAN) else 0.); n = .012 * gel(t, D) * h
    for b in ('lengan_atas_kanan', 'lengan_atas_kiri'): v = p[b]; p[b] = (v[0] + n, v[1], v[2])
    return p
def diam_p(t, D=4.0): return selesai(pegang(pose_diam(t, D), t, D), rotx(.020 * gel(t, D, 1, -.8)) @ roty(.03 * gel(t, D, 1, .3)))
def jalan_p(t, D=1.2):
    p = pose_jalan(t, D, A=.17)                                  # langkah pendek anggun: lutut sedikit menekuk supaya kaki tidak menembus kain
    for sn in SISI:
        th, kn = p['paha_' + sn][0], .42 * p['betis_' + sn][0]; p['betis_' + sn] = (kn, 0, 0); p['kaki_' + sn] = (-(th + kn) * .92 + .35 * (p['kaki_' + sn][0] + (th + kn / .42) * .92), 0, 0)
    p['badan'] = (p['badan'][0], p['badan'][1] * .5, p['badan'][2] * .6)
    return selesai(pegang(p, t, D, .8), rotx(-.10 + .045 * gel(t, D, 2, -.9)) @ roty(.05 * gel(t, D, 1, .4)))
def E_(t, a, b, c_, d_): return float(ss((t - a) / (b - a)) * ss((d_ - t) / (d_ - c_)))
def membatik(D=8.0):
    t0, t1 = 2.0, 6.0
    def fn(t):
        e = E_(t, .1, 1.4, 6.6, 7.9); tb = t * 4. / D; d = pegang(pose_diam(tb), tb, 4.)
        p = campur(d, PJ, e)                                      # ke pose siap (canting dekat kain)
        s = E_(t, 1.4, t0, t1, 6.6); u = float(np.clip((t - t0) / (t1 - t0), 0, 1)); u = u * .7 + ss(u) * .3
        p = campur(p, gambar(u), lambda b: s if b.endswith('kanan') and b.startswith(LENGAN) else 0.)
        p['kepala'] = (p['kepala'][0], p['kepala'][1] + .05 * e * (u - .5), p['kepala'][2])
        return selesai(p, roty(YAW * e) @ rotx(.020 * gel(tb, 4., 1, -.8) * (1 - e)) @ roty(.03 * gel(tb, 4., 1, .3) * (1 - e)))
    return ('Membatik', D, fn, False)
def memamerkan(D=5.0):
    def fn(t):
        e = E_(t, .1, 1.4, 3.5, 4.9); tb = t * 4. / D; p = campur(pegang(pose_diam(tb), tb, 4.), PP, e); g = np.sin(2 * np.pi * .8 * (t - 1.3)) * E_(t, 1.2, 1.8, 3.1, 3.7)
        p['badan'] = (p['badan'][0], p['badan'][1] + .05 * g, p['badan'][2])
        dv = (E_(t + .05, .1, 1.4, 3.5, 4.9) - E_(t - .05, .1, 1.4, 3.5, 4.9)) / .1
        return selesai(p, rotx(.020 * gel(tb, 4., 1, -.8) + .10 * dv) @ roty(.03 * gel(tb, 4., 1, .3) + .16 * g))
    return ('Memamerkan Kain', D, fn, False)

if __name__ == '__main__':
    print(tulis_glb(os.path.join(sys.argv[1], 'pembatik.glb'), m, [('Diam', 4.0, diam_p, True), ('Jalan', 1.2, jalan_p, True), membatik(), memamerkan()],
                    ground=(['kaki_kanan', 'kaki_kiri'], c['y_kaki']), res=.0056, segitiga=6000, info={'nama': 'Pembatik', 'versi': '2.0', 'kategori': 'profesi'}))
