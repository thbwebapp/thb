"""Neraca v2.0 (halus): timbangan dua lengan dari kayu dan kuningan untuk belajar membandingkan berat dan persamaan matematika.
Alas kayu bertingkat, tiang kuningan berhias, papan skala putih dengan garis dan daerah hijau (seimbang), lengan yang berputar pada
poros di puncak tiang, jarum penunjuk panjang, dua piring yang digantung tiga batang, dua anak timbangan (piring kiri) dan sebuah apel (piring kanan).
Tulang: akar, lengan (sumbu Z di poros), gantungan_kanan, gantungan_kiri, beban_kanan (apel), beban_kiri (anak timbangan).
Klip: Diam (seimbang, bergoyang halus), Menimbang (apel diangkat, lengan miring, apel kembali, ayunan mereda sampai seimbang),
Miring Kiri Kanan (kiri turun, kanan turun, lalu seimbang lagi).
Untuk game: putar tulang 'lengan' pada sumbu Z, lalu putar kedua 'gantungan_*' dengan sudut kebalikannya; beban_* bisa disembunyikan (skala 0).
python3 neraca.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from halus import *
from bentuk_putar import Kawat, Bubut, Superelips

B = {'kayu': mat('#8a5630', .55), 'kayu2': mat('#a86d3f', .55), 'kuningan': mat('#e0ab45', .32, .35), 'kuningan2': mat('#c58f33', .38, .35),
     'papan': mat('#fbf8ee', .6), 'garis': mat('#2d3440', .55), 'hijau': mat('#43b06a', .6), 'merah': mat('#d8392f', .45),
     'piring': mat('#eec367', .3, .3), 'apel': mat('#d83a34', .35), 'apel2': mat('#e2b04a', .4), 'tangkai': mat('#6b4526', .7),
     'daun': mat('#4caf50', .55), 'lubang': mat('#7a4a28', .6)}
SISI = {'kanan': -1, 'kiri': 1}
PV = np.array([0, .405, 0.])                  # poros lengan
XE = .165                                      # jarak ujung lengan
UJ = {sn: np.array([s * XE, .405, 0.]) for sn, s in SISI.items()}
YP = .158                                      # bibir piring

def V(*a): return np.array(a, float)

class Balok(Bagian):
    """Balok bertepi bulat dibuat langsung sebagai mesh (normal analitik). c = pusat alas; rc = jari-jari sudut tegak; rt = tepi atas/bawah."""
    def __init__(s, mats, bahan, c, uk, rc, rt, nk=8, nt=5):
        super().__init__(mats); s.bahan, s.c, s.uk, s.rc, s.rt, s.nk, s.nt = bahan, np.asarray(c, float), uk, rc, rt, nk, nt
    def mesh(s, res=None, segitiga=None):
        hx, H, hz = s.uk[0] / 2, s.uk[1], s.uk[2] / 2; core, nrm = [], []
        for (sx, sz), a0 in zip(((1, 1), (-1, 1), (-1, -1), (1, -1)), (0, .5, 1, 1.5)):
            for t in np.linspace(0, .5, s.nk):
                a = np.pi * (a0 + t); core.append((sx * (hx - s.rc), sz * (hz - s.rc))); nrm.append((np.cos(a), np.sin(a)))
        core, nrm = np.array(core), np.array(nrm); n = len(core); V, N = [], []
        for f, y0 in [(f, s.rt) for f in np.linspace(-np.pi / 2, 0, s.nt)] + [(f, H - s.rt) for f in np.linspace(0, np.pi / 2, s.nt)]:
            xz = core + nrm * (s.rc - s.rt + s.rt * np.cos(f))
            V.append(np.column_stack([xz[:, 0], np.full(n, y0 + s.rt * np.sin(f)), xz[:, 1]])); N.append(np.column_stack([nrm[:, 0] * np.cos(f), np.full(n, np.sin(f)), nrm[:, 1] * np.cos(f)]))
        m = len(V); V += [np.array([[0, 0, 0.]]), np.array([[0, H, 0.]])]; N += [np.array([[0, -1., 0]]), np.array([[0, 1., 0]])]
        V = np.vstack(V) + s.c; N = np.vstack(N); F = []
        for k in range(n):
            k2 = (k + 1) % n
            for i in range(m - 1): F += [(i * n + k, i * n + k2, (i + 1) * n + k2), (i * n + k, (i + 1) * n + k2, (i + 1) * n + k)]
            F += [(m * n, k2, k), (m * n + 1, (m - 1) * n + k, (m - 1) * n + k2)]
        F = np.array(F, np.int64); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        bal = (fn * N[F].sum(1)).sum(1) < 0; F[bal] = F[bal][:, ::-1]
        return V, F, N, np.full(len(F), s.matidx[s.bahan])

def bola(r, c, bahan, ry=None, n=9, sisi=24, sumbu_=(0, 1, 0)):
    ry = ry or r
    return Bubut(B, [(r * np.sin(a) if 0 < i < n - 1 else 0., -ry * np.cos(a), bahan) for i, a in enumerate(np.linspace(0, np.pi, n))], c=c, sumbu=sumbu_, sisi=sisi)

def halus_profil(titik, bahan, n=6, tutup=True):
    """Profil bubut mulus: Catmull-Rom melalui titik (r, h) -> daftar (r, h, bahan)."""
    P = np.array(titik, float); m = len(P); T = np.gradient(P, axis=0); out = []
    for i in range(m - 1):
        for u in np.linspace(0, 1, n, endpoint=False):
            u2, u3 = u * u, u ** 3
            q = (2 * u3 - 3 * u2 + 1) * P[i] + (u3 - 2 * u2 + u) * T[i] + (-2 * u3 + 3 * u2) * P[i + 1] + (u3 - u2) * T[i + 1]
            out.append((max(q[0], 1e-5), q[1], bahan))
    out.append((P[-1][0], P[-1][1], bahan))
    if tutup: out[0] = (0., out[0][1], bahan); out[-1] = (0., out[-1][1], bahan)
    return out

def buat():
    m = Model('Neraca', B)
    m.tulang('akar', None, (0, 0, 0)); m.tulang('lengan', 'akar', PV)
    for sn in SISI:
        m.tulang('gantungan_' + sn, 'lengan', UJ[sn])
        m.tulang('beban_' + sn, 'gantungan_' + sn, (UJ[sn][0], YP - .016, 0))
    # alas kayu (balok membulat), undakan, pelat kuningan kecil
    for z in (-.0156, .0156): m.tambah(elips((0, .4085, z), .0072), 'akar', 'kuningan', k=.0005, lentur=.01)      # ujung garpu poros
    m.pasang(Balok(B, 'kuningan', (0, .00825, .0752), (.062, .0145, .0040), .0018, .0014), 'akar')
    m.pasang(Balok(B, 'kayu', (0, 0, 0), (.27, .031, .15), .018, .009), 'akar')
    m.pasang(Balok(B, 'kayu2', (0, .029, 0), (.172, .022, .1), .015, .008), 'akar')
    # tiang bubut kuningan
    m.pasang(Bubut(B, halus_profil([(.0, .047), (.033, .0475), (.0345, .051), (.030, .0555), (.017, .060), (.0112, .067), (.0125, .073), (.0185, .083), (.0195, .090),
                                    (.0165, .098), (.0098, .106), (.0092, .112), (.0098, .150), (.0102, .188), (.0110, .196), (.0158, .206), (.0172, .217), (.0158, .228), (.0104, .240),
                                    (.0098, .248), (.0094, .300), (.0092, .340), (.0100, .350), (.0148, .356), (.0156, .362), (.0132, .368), (.0070, .373), (0., .3745)], 'kuningan', n=3), sisi=28), 'akar')
    g = [V(0, .409, .0156)] + [V(0, .390 - .0156 * np.sin(a), .0156 * np.cos(a)) for a in np.linspace(0, np.pi, 15)] + [V(0, .409, -.0156)]
    gp = Kawat(B, 'kuningan', .0056, sisi=14); gp.tambah_jalur(g); m.pasang(gp, 'akar')      # garpu penyangga poros
    m.pasang(papan_skala(), 'akar'); m.pasang(GarisSkala(B), 'akar')
    for o in lengan(): m.pasang(o, 'lengan')
    for sn in SISI:
        for o in gantungan(sn): m.pasang(o, 'gantungan_' + sn)
    for o in anak_timbangan(): m.pasang(o, 'beban_kiri')
    m.pasang(apel(), 'beban_kanan')
    return m

def papan_skala():
    """Papan skala berbentuk busur (berpusat di poros) di depan tiang"""
    c = PV + V(0, 0, .0125); b = Bagian(B, res=.0011, segitiga=1600); b.perhalus = 0
    def papan(P):
        q = P - c; r = np.hypot(q[:, 0], q[:, 1]); a = np.abs(np.arctan2(q[:, 0], -q[:, 1]))
        d = np.maximum(np.abs(r - .118) - .021, (a - .50) * r)
        dz = np.abs(q[:, 2]) - .0034; rad = .0028
        q0, q1 = d + rad, dz + rad
        return np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - rad
    b.tambah(Bentuk(papan, c + V(-.075, -.145, -.004), c + V(.075, -.08, .004)), None, 'papan', k=.001)
    return b

class GarisSkala(Bagian):
    """Garis skala dan daerah hijau: sel busur rata tepat di muka papan (batas tajam, sangat ringan)."""
    def mesh(s, res=None, segitiga=None):
        c = PV + V(0, 0, .0125 + .0034 + .0003); V_, F, lab = [], [], []
        def sel(r0, r1, a0, a1, bahan, n=1):
            for a, b in zip(np.linspace(a0, a1, n + 1)[:-1], np.linspace(a0, a1, n + 1)[1:]):
                i = len(V_)
                V_.extend(c + V(r * np.sin(q), -r * np.cos(q), 0) for r, q in ((r1, a), (r1, b), (r0, b), (r0, a)))
                F.extend([(i, i + 1, i + 2), (i, i + 2, i + 3)]); lab.extend([s.matidx[bahan]] * 2)
        sel(.1010, .1128, -.085, .085, 'hijau', 8)
        for i in range(-6, 7):
            L, w = (.0145, .0068) if i % 3 else (.0195 if i else .0185, .0108)
            sel(.1345 - L, .1345, i * .07 - w, i * .07 + w, 'garis')
        P = np.array(V_); return P, np.array(F, np.int64), np.tile([0., 0, 1], (len(P), 1)), np.array(lab)

def lengan():
    x = XE; h = [(0., -x - .0075), (.0052, -x - .0058), (.0076, -x), (.0055, -x + .0065), (.0044, -x + .011), (.0052, -x + .03), (.0066, -.09), (.0078, -.045), (.0082, -.034),
                 (.0112, -.027), (.0118, -.022), (.0104, -.0165), (.0082, -.0115), (.0080, 0.)]
    prof = h + [(r, -y) for r, y in h[-2::-1]]
    out = [Bubut(B, halus_profil(prof, 'kuningan', n=3), c=PV, sumbu=(1, 0, 0), sisi=20)]
    def pasak(c, L, r, R):       # batang kecil sepanjang Z dengan kepala membulat di kedua ujung
        p = [(0., -L - .55 * R), (R * .7, -L - .4 * R), (R, -L), (R * .8, -L + .4 * R), (r, -L + .6 * R), (r, 0.), (r, L - .6 * R), (R * .8, L - .4 * R), (R, L), (R * .7, L + .4 * R), (0., L + .55 * R)]
        return Bubut(B, [(a, b, 'kuningan2') for a, b in p], c=c, sumbu=(0, 0, 1), sisi=20)
    out.append(pasak(PV, .0262, .0042, .0085))
    for s in (-1, 1): out.append(pasak(PV + V(s * XE, 0, 0), .0126, .0024, .0046))
    out.append(Bubut(B, halus_profil([(.0075, .003), (.0068, .009), (.0046, .0135), (.0044, .018), (.0066, .0235), (.0086, .0295), (.0076, .0360), (.0036, .0400), (0., .0410)], 'kuningan', n=4), c=PV, sisi=24))
    zj = .0275; ar = V(0, -.1235, -.0062); L = np.linalg.norm(ar)                                      # jarum penunjuk merah
    out.append(Bubut(B, [(0., 0., 'merah'), (.0030, .0004, 'merah'), (.0033, .012, 'merah'), (.0028, L * .5, 'merah'), (.0019, L * .8, 'merah'), (.0009, L * .985, 'merah'), (0., L, 'merah')],
                     c=PV + V(0, 0, zj), sumbu=ar, sisi=16))
    return out

def gantungan(sn):
    u = UJ[sn]; kn = u + V(0, -.036, 0); out = []
    zz = .0098; U = [u + V(0, .0005, zz)] + [u + V(0, -.012 - .021 * np.sin(a), zz * np.cos(a)) for a in np.linspace(0, np.pi, 17)] + [u + V(0, .0005, -zz)]
    k1 = Kawat(B, 'kuningan2', .0024, sisi=10); k1.tambah_jalur(np.array(U)); out.append(k1)                 # sanggurdi yang menjepit pasak
    for z in (-zz, zz): out.append(bola(.0036, u + V(0, 0, z), 'kuningan2', n=7, sisi=14))
    out.append(bola(.0066, kn, 'kuningan2', n=11, sisi=20))
    k2 = Kawat(B, 'kuningan2', .0017, sisi=10)
    for a in (np.pi / 6, 5 * np.pi / 6, 3 * np.pi / 2):      # dua batang depan, satu belakang -> bagian depan terbuka lebar
        ru = V(u[0] + .0725 * np.cos(a), YP, .0725 * np.sin(a))
        k2.tambah_jalur(np.array([kn + (ru - kn) * t for t in np.linspace(0, 1, 4)])); out.append(bola(.0042, ru, 'kuningan2', n=7, sisi=14))
    out.append(k2)
    # piring bubut: dinding luar naik, bibir membulat, cekungan dalam
    R = .0735; H = .0185; Rs = (R * R + H * H) / (2 * H); tb = .0021; am = np.arcsin(R / Rs); pr = []
    kaki = [(0., -H - .0052), (.0145, -H - .0052), (.0165, -H - .0044), (.0165, -H - .0025)]
    pr += [(r, y, 'kuningan2') for r, y in kaki]
    for a in np.linspace(np.arcsin(.019 / (Rs + tb)), am * .985, 12): pr.append(((Rs + tb) * np.sin(a), Rs - H - (Rs + tb) * np.cos(a), 'piring'))
    pr[-1] = pr[-1][:2] + ('kuningan2',)
    for a in np.linspace(-np.pi * .62, np.pi * .88, 12): pr.append((R + .0033 * np.cos(a), .0033 * np.sin(a), 'kuningan2'))
    pr[-1] = pr[-1][:2] + ('piring',)
    for a in np.linspace(am * .955, 0, 12): pr.append(((Rs - tb) * np.sin(a), Rs - H - (Rs - tb) * np.cos(a), 'piring'))
    out.append(Bubut(B, pr, c=(u[0], YP, 0), sisi=44))
    return out

def y_piring(r):                               # tinggi permukaan dalam piring pada jarak r dari pusat
    R = .0735; H = .0185; Rs = (R * R + H * H) / (2 * H); return YP + Rs - H - np.sqrt((Rs - .0021) ** 2 - r * r)

def anak_timbangan():
    u = UJ['kiri'][0]; out = []
    for (x, z, r, h) in ((-.017, -.006, .0215, .034), (.0275, .012, .0145, .023)):
        y0 = y_piring(max(0, np.hypot(x, z) + r * .75)) - .0008; e = .0022; p = [(0., 0., 'kuningan')]
        p += [(r - e + e * np.sin(a), e - e * np.cos(a), 'kuningan') for a in np.linspace(0, np.pi / 2, 5)]
        p[-1] = p[-1][:2] + ('kuningan',)
        p += [(r, h * .36, 'kuningan2'), (r, h * .62, 'kuningan')]                                       # pita gelap (warna saja)
        p += [(r - e + e * np.cos(a), h - e + e * np.sin(a), 'kuningan') for a in np.linspace(0, np.pi / 2, 5)]
        p += [(q[0], q[1], 'kuningan') for q in halus_profil([(r * .5, h), (r * .30, h + r * .10), (r * .27, h + r * .28), (r * .42, h + r * .46), (r * .50, h + r * .66), (r * .40, h + r * .86), (0., h + r * .96)], 'kuningan', n=4, tutup=False)]
        p[-1] = (0., p[-1][1], 'kuningan')
        out.append(Bubut(B, p, c=(u + x, y0, z), sisi=30))
    return out

def apel():
    u = UJ['kanan'][0]; b = Bagian(B, res=.0016, segitiga=2200); b.perhalus = 1
    r = .033; c = V(u, y_piring(.012) + r * .93, 0)
    def f(P):                                  # apel: bola dengan cekungan atas dan bawah
        q = (P - c) / r; rh = np.hypot(q[:, 0], q[:, 2]); y = q[:, 1] * 1.03
        th = np.arctan2(rh, y)                 # 0 = puncak
        R_ = .985 + .055 * np.sin(th) ** 2 - .26 * np.exp(-(th / .34) ** 2) - .13 * np.exp(-((np.pi - th) / .30) ** 2) + .05 * np.cos(th)
        return (np.hypot(rh, y) - R_) * r * .8
    b.tambah(Bentuk(f, c - r * 1.15, c + r * 1.15), None, 'apel', k=.002)
    t0 = c + V(0, r * .72, 0)
    b.tambah(kapsul(t0, t0 + V(.003, .017, .001), .0017, .0022), None, 'tangkai', k=.0015)
    Rd = rotz(-.35) @ rotx(.25)
    b.tambah(elips(t0 + V(.0165, .0165, .003), (.0145, .0022, .0068), Rd), None, 'daun', k=.0025)
    def pucuk(P):                              # kuning kehijauan di sekitar tangkai (tepi bergelombang)
        q = P - c; a = np.arctan2(q[:, 2], q[:, 0])
        rh = np.hypot(q[:, 0], q[:, 2])
        return np.maximum.reduce([rh - .0098 - .0016 * np.sin(5 * a) - .0009 * np.sin(8 * a + 1), .3 * r - q[:, 1], .0034 - rh, q[:, 1] - .0335])
    b.cat(Bentuk(pucuk, c - .1, c + .1), 'apel2')
    return b

# ---- gerak
def pose(th, lag, beban=None):
    """th = sudut lengan (rad, + = kanan turun... sumbu Z), lag = ayunan kecil gantungan."""
    o = {'lengan': (0, 0, th), 'gantungan_kanan': (.0, 0, -th + lag), 'gantungan_kiri': (.0, 0, -th + lag)}
    o.update(beban or {}); return gabung(o)

def f_diam(t, D=4.0): return .016 * gel(t, D)
def diam(t, D=4.0): return pose(f_diam(t, D), .012 * gel(t, D, 1, -.9))

def dari(fth, D, beban=None):
    def fn(t):
        e = amplop(t, D, .5, .5)
        th = fth(t); v = (fth(min(t + .03, D)) - fth(max(t - .03, 0))) / .06
        tb = t * 4.0 / D
        return pose(f_diam(tb) * (1 - .8 * e) + th, .012 * gel(tb, 4.0, 1, -.9) - .055 * v * e, beban(t) if beban else None)
    return fn

def menimbang(D=7.0):
    # apel keluar -> anak timbangan (kiri, +X) lebih berat: kiri turun = sudut negatif
    K = [(0, 0), (1.15, 0), (1.9, -.215), (2.4, -.165), (2.9, -.195), (3.4, -.19), (4.35, -.19), (5.0, .085), (5.55, -.045), (6.05, .018), (6.5, 0), (D, 0)]
    def beban(t):
        up = kunci(t, [(0, 0), (.6, .026), (1.2, .04), (2.2, .07), (3.3, .05), (3.8, .03), (4.35, 0), (D, 0)])
        zz = kunci(t, [(0, 0), (.45, .0), (1.25, .115), (2.2, .125), (3.2, .115), (3.95, 0), (D, 0)])
        return {'beban_kanan': (0, 1.2 * zz, 0, 0, up, zz)}
    return ('Menimbang', D, dari(lambda t: kunci(t, K), D, beban), False)

def miring(D=7.0):
    K = [(0, 0), (.3, 0), (1.2, -.21), (1.65, -.175), (2.1, -.19), (2.7, -.19), (3.6, .21), (4.05, .175), (4.5, .19), (5.0, .19), (5.6, -.07), (6.05, .03), (6.5, 0), (D, 0)]
    return ('Miring Kiri Kanan', D, dari(lambda t: kunci(t, K), D), False)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    m = buat()
    print(tulis_glb(os.path.join(out, 'neraca.glb'), m, [('Diam', 4.0, diam, True), menimbang(), miring()], res=.0009, segitiga=700,
                    info={'nama': 'Neraca Dua Lengan', 'versi': '2.0', 'kategori': 'benda'}))
