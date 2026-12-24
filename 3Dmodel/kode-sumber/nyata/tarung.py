"""tarung.py v3.0 - dasar robot tarung mini Crush Bot (skala mobil kendali jarak jauh, desain asli tanpa merek): sasis, soket senjata,
suspensi berpegas, roda bergerigi, antena, lampu, klip baku, dan dudukan senjata.
Bahan yang diwarnai ulang di game tetap terpisah: cat (warna utama), cat2 (aksen), velg, lampu; pada senjata: aksen."""
from mesin import *
WARNA = dict(cat='#d8342c', cat2='#f2c230', velg='#e8ecf0', aksen='#f2c230')
R_RODA, RODA_X, SKT = .13, .355, .16
R_ZY = np.array([[0, 0, -1.], [0, 1., 0], [1., 0, 0]])                     # poligon (z, y) -> ditarik sepanjang x
R_XZ = np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]])                     # poligon (x, -z) -> ditarik sepanjang y
def kel(cat, nama): f = lambda P, N, px, info: cat(P, N, px, info); f.bahan = nama; return f
def cat_k(nama='cat', kasar=.32, motif=(), kotor=.35, relief=None): return kel(polos('#efefef', kasar, 0., .02, .03, motif, kotor, relief), nama)
def belang(sumbu=(1, 1, 0), lebar=.045, syarat=None):
    """Garis bahaya hitam miring (motif)."""
    a = np.asarray(sumbu, float); return (lambda P, info: np.maximum(np.abs(((P @ a) / lebar) % 1 - .5) * lebar - lebar * .25, 0 if syarat is None else np.where(syarat(P), -1., 1.)), '#141517')
def plat(poli, tebal, x=0., r=.0015, lubang=(), n=1): return ubah(ekstrusi(poli, tebal, r, lubang=lubang, n=n), R_ZY, (x, 0, 0))
def plat_datar(poli, tebal, y=0., r=.0015, lubang=(), n=1):
    """poli = titik (x, z) tampak atas."""
    return ubah(ekstrusi(np.asarray(poli, float) * (1, -1), tebal, r, lubang=[np.asarray(q, float) * (1, -1) for q in lubang], n=n), R_XZ, (0, y, 0))
def cakram_(c, r, n=20): return np.asarray(c, float) + lingkaran(r, n)
GELAP = lambda **k: polos('#2a2d34', .55, .15, .06, .012, kotor=.35, **k)
HITAM = lambda **k: karet('#1b1c1f', .8, **k)
BAJA = lambda kasar=.32, **k: logam('#aeb6bf', kasar, .10, **k)
KROM = lambda: logam('#d6dbe0', .14, .03)
ANODA = lambda: logam('#4a5059', .42, .06, kotor=.3)
TAJAM = lambda: logam('#dfe5ea', .20, .16)
KUNINGAN = lambda: logam('#c79a3a', .28, .06)
class Bot(Mesin):
    """Mesin dengan kelompok bahan berwarna (cat, cat2, velg, aksen) dan roda kembar."""
    fps = 60
    def __init__(s, nama): super().__init__(nama); s.kembar = {}; s._l = None; s._k = None; s._n = None
    def lampu(s, j, tulang='badan'): s._l = s._l or Bahan('lampu', '#7ff6ff', .25, 0., pancar='#3fd8ea'); return s._bening(j, tulang, s._l)
    def kaca_(s, j, tulang='badan', tembus=1.): s._k = s._k or {}; b = s._k.setdefault(tembus, Bahan('kaca', '#141c26', .05, .0, tembus=tembus)); return s._bening(j, tulang, b)
    def bara(s, j, tulang='badan'): s._n = s._n or Bahan('nyala', '#ffb340', .4, 0., pancar='#ff7a10'); return s._bening(j, tulang, s._n)
    def _bening(s, j, tulang, b):
        for x in (j if isinstance(j, (list, tuple)) else [j]): q = Jala(x.V, x.F, x.N, b); q.tulang = tulang; s.b.bening.append(q)
        return s
    def rakit(s, *a, **k):
        super().rakit(*a, **k); bh = s.b.bahan; B = {}; tb = []
        for j, b in zip(s.b.jala, s.b.L):
            n = getattr(b['cat'], 'bahan', None)
            if n: j.bahan = B.setdefault(n, Bahan(n, WARNA[n], bh.kasar, bh.logam, t_warna=bh.t_warna, t_normal=bh.t_normal, t_orm=bh.t_orm, normal_skala=bh.normal_skala))
            for ke, (R, c0, c1) in s.kembar.get(b['tulang'] if isinstance(b['tulang'], str) else None, {}).items(): q = Jala((j.V - c0) @ R.T + c1, j.F, j.N @ R.T, j.bahan, j.UV); tb.append(q.kaku(s.r.idx[ke]))
        bh.nama = 'mesin'; s.jala = s.jala + tb; return s
def putar_cat(cat, R, c=(0, 0, 0)):
    """Pakai pewarna di ruang setempat (serat kayu mengikuti batang miring)."""
    c = np.asarray(c, float); return lambda P, N, px, info: cat((P - c) @ R, N @ R, px, info)
def bidik(p, q, acuan):
    """Rotasi yang membawa arah acuan (pose ikat) ke arah p->q."""
    a, b = satuan(acuan), satuan(np.asarray(q, float) - p); v = np.cross(a, b); c = a @ b; n = np.linalg.norm(v); return np.eye(3) if n < 1e-9 else putar(v / n, np.arctan2(n, c))
def peredam(h, a, b, tulang='badan', r=.013, m=6, cat_pegas=None):
    """Peredam kejut berpegas ulir antara a dan b."""
    a, b = np.asarray(a, float), np.asarray(b, float); d = satuan(b - a); L = np.linalg.norm(b - a); q = satuan(np.cross(d, (0, 0, 1)) + 1e-6); h.tambah([silin(a + d * .008, a + d * L * .55, r * .60, bevel=.001, sisi=12), silin(a + d * L * .5, b - d * .006, r * .30, bevel=.0005, sisi=8)] + [silin(p - d * .002, p + d * .002, r * 1.15, bevel=.0008, sisi=16) for p in (a + d * .016, b - d * .016)] + [silin(p - q * r * .8, p + q * r * .8, r * .62, bevel=.001, sisi=12) for p in (a, b)], KROM(), tulang, kepadatan=.45); h.tambah(lilitan(a + d * .018, b - d * .018, r * .82, r * .17, m, 5, 11), cat_pegas or cat_k('cat2', .35), tulang, kepadatan=.45)
def sayap_(LE, TE, t=.020, t1=None, lengkung=.0, n=28, m=16, tutup=True, atas=(0, 1, 0)):
    """Sayap/sirip padat halus dari tepi depan LE dan tepi belakang TE (daftar titik 3D), penampang airfoil. t, t1 = tebal di pangkal dan ujung. Hasil Jala."""
    t1 = t * .35 if t1 is None else t1; fl, ft = [PchipInterpolator(np.linspace(0, 1, len(q)), np.asarray(q, float)) if len(q) < 9 else (lambda u, q=np.asarray(q, float): np.stack([np.interp(u, np.linspace(0, 1, len(q)), q[:, i]) for i in range(3)], -1)) for q in (LE, TE)]; U = np.linspace(0, 1, n); A, B = fl(U), ft(U); k = np.linspace(0, TAU, 2 * m + 1)[:-1]; c = (1 + np.cos(k)) / 2; u = 1 - c; y = 5 * (.2969 * np.sqrt(u) - .126 * u - .3516 * u ** 2 + .2843 * u ** 3 - .1036 * u ** 4) * np.where(k <= np.pi, 1, -1); V = []
    S = satuan_baris(np.gradient((A + B) / 2, axis=0))
    for i in range(n): ch = B[i] - A[i]; nn = satuan(np.cross(S[i], ch)); nn = nn if nn @ np.asarray(atas, float) >= 0 else -nn; tt = t + (t1 - t) * U[i]; f = np.sqrt(np.clip(1 - ((U[i] - .94) / .06) ** 2, 0, 1)) if U[i] > .94 and tutup else 1.; V.append(A[i] + ch * u[:, None] + nn * (y * tt * f + lengkung * 4 * u * (1 - u))[:, None])
    V = np.array(V).reshape(-1, 3); q = 2 * m; a = (np.arange(n - 1)[:, None] * q + np.arange(q)[None]).ravel(); b = (np.arange(n - 1)[:, None] * q + (np.arange(q)[None] + 1) % q).ravel(); F = np.vstack([np.stack([a, b, b + q], 1), np.stack([a, b + q, a + q], 1)]); V = np.vstack([V, V[:q].mean(0), V[-q:].mean(0)]); e = (n - 1) * q; j = np.arange(q); F = np.vstack([F, np.stack([(j + 1) % q, j, np.full(q, len(V) - 2)], 1), np.stack([e + j, e + (j + 1) % q, np.full(q, len(V) - 1)], 1)]); F = F if (V[F[:, 0]] * np.cross(V[F[:, 1]], V[F[:, 2]])).sum() > 0 else F[:, ::-1]; return Jala(V, F, normal_jala(V, F), None)
# ---------------------------------------------------------------- badan
class Bodi(Bot):
    def __init__(s, nama, zd, zr=(.3, -.3), antena=None, tambahan=()):
        super().__init__(nama); s.zd, s.zr, s.ant = zd, zr, antena; s.tulang('akar', None, (0, 0, 0)); s.tulang('badan', 'akar', (0, .17, 0)); s.tulang('soket_senjata', 'badan', (0, SKT, zd))
        if antena is not None: s.tulang('antena', 'badan', antena)
        for q, sg in (('kanan', -1), ('kiri', 1)): s.tulang('roda_depan_' + q, 'akar', (sg * RODA_X, R_RODA, zr[0])); s.tulang('roda_belakang_' + q, 'akar', (sg * RODA_X, R_RODA, zr[1]))
        for n, p, c in tambahan: s.tulang(n, p, c)
    def roda_(s, palang=5, m=22, kasar=.38, r_dalam=.62, dalam=.0062, alur=0):
        """Empat roda: satu dipanggang, tiga memakai tekstur yang sama."""
        c0 = np.array([RODA_X, R_RODA, s.zr[0]]); vg = kel(polos('#e9ecef', kasar, .55, .02, .03, kotor=.35), 'velg'); n0 = len(s.b.L); roda(s, 'roda_depan_kiri', c0, R_RODA, .090, vg, r_dalam, palang, 1, alur, m, BAJA(.25), True, dalam, .5); s.tambah(silin(c0 + (.030, 0, 0), c0 + (.0520, 0, 0), .020, bevel=.003, sisi=6), BAJA(.2), 'roda_depan_kiri', kepadatan=.8)
        for b in s.b.L[n0:]: b['bayang'] = False
        Rp = roty(np.pi); s.kembar['roda_depan_kiri'] = {'roda_belakang_kiri': (np.eye(3), c0, c0 * (1, 1, 0) + (0, 0, s.zr[1])), 'roda_depan_kanan': (Rp, c0, c0 * (-1, 1, 1)), 'roda_belakang_kanan': (Rp, c0, c0 * (-1, 1, 0) + (0, 0, s.zr[1]))}; return s
    def sasis(s, lebar=.46, z0=-.42, z1=None, y0=.062, y1=.150, gandar=True, pegas=None, lengan=.275):
        """Bak sasis komposit + rel aluminium berbaut + gardan, lengan ayun, dan peredam kejut."""
        z1 = s.zd - .035 if z1 is None else z1; L = z1 - z0; zc = (z0 + z1) / 2; s.tambah([balok((lebar - .016, y1 - y0, L), .012, 2, c=(0, (y0 + y1) / 2, zc))] + [balok((.012, (y1 - y0) * .80, .011), .002, 1, c=(sg * (lebar / 2 - .006), (y0 + y1) / 2 + .004, z)) for sg in (-1, 1) for z in np.linspace(z0 + .03, z1 - .03, 9)], GELAP(), 'badan', kepadatan=.6); X = lebar / 2
        s.tambah([balok((.010, .020, L * .94), .002, 1, c=(sg * (X + .003), y0 + .014, zc)) for sg in (-1, 1)], BAJA(.38), 'badan', kepadatan=.5); s.tambah([baut((sg * (X + .008), y0 + .014, z), (sg, 0, 0), .0050) for sg in (-1, 1) for z in np.linspace(z0 + .05, z1 - .05, 7)], BAJA(.25), 'badan', kepadatan=.35)
        s.tambah(balok((lebar * .9, .006, L * .9), .002, 1, c=(0, y0 - .001, zc)), BAJA(.4), 'badan', kepadatan=.35)
        if gandar:
            for sg in (-1, 1):
                for z in s.zr:
                    e = np.sign(z); H = np.array([sg * lengan, .130, z]); s.tambah([silin((sg * X * .8, .130, z), (sg * .318, .130, z), .0125, bevel=.002, sisi=14), silin((sg * (lengan - .012), .130, z), (sg * (lengan + .012), .130, z), .026, bevel=.003, sisi=18)], BAJA(.28), 'badan', kepadatan=.5); s.tambah([sapu([(sg * (X - .004), .092, z + d), (sg * (lengan - .004), .104, z + d * .18)], lingkaran(.0062, 8)) for d in (-.060, .060)] + [sapu([(sg * (X - .010), .150, z + d), (sg * (lengan - .006), .156, z + d * .16)], lingkaran(.0052, 8)) for d in (-.048, .048)] + [balok((.018, .070, .030), .005, 1, c=(sg * (lengan - .004), .130, z))], ANODA(), 'badan', kepadatan=.5)
                    if pegas: peredam(s, (sg * (lengan - .022), .112, z - e * .034), (sg * (X - .03), pegas, z - e * .060), r=.0125)
        return s
    def soket(s, lebar=.20):
        """Kunci cepat senjata: blok baja, baut tanam, lubang pusat, tuas pengunci."""
        z = s.zd; M = Medan().tambah(kotak((0, SKT, z - .035), (lebar, .110, .070), .007)); M.kurang(silinder((0, SKT, z - .022), (0, SKT, z + .02), .017, .001)); [M.kurang(silinder((x, SKT + y, z - .008), (x, SKT + y, z + .02), .0115, .001)) for x in (-.06, .06) for y in (-.03, .03)]; M.kurang(kotak((0, SKT + .055, z - .035), (lebar * .55, .012, .030), .003), .002); s.sdf(M, .0055, 1300, ANODA(), 'badan', kepadatan=.9); s.tambah([ubah(ekstrusi(lingkaran(.0088, 18), .008, .001, lubang=[lingkaran(.0042, 6)], n=1), None, (x, SKT + y, z - .0065)) for x in (-.06, .06) for y in (-.03, .03)] + [ring((0, SKT, z - .001), (0, 0, 1), .0175, .0014, 24, 6)], BAJA(.2), 'badan', kepadatan=.8); s.tambah([balok((.010, .064, .020), .003, 1, c=(sg * (lebar / 2 + .005), SKT + .004, z - .034), R=rotx(.35)) for sg in (-1, 1)] + [silin((sg * (lebar / 2 - .002), SKT - .020, z - .044), (sg * (lebar / 2 + .012), SKT - .020, z - .044), .009, bevel=.0015, sisi=14) for sg in (-1, 1)], cat_k('cat2', .4), 'badan', kepadatan=.6); return s
    def antena_(s, L=.16, miring=-.03):
        a = np.asarray(s.ant, float); s.tambah([bubut([(.020, -.020), (.020, .0), (.015, .006), (.010, .008), (0, .008)], 18, a, tajam=40)], HITAM(), 'antena', kepadatan=.6, bayang=False); s.tambah(lilitan(a + (0, .008, 0), a + (0, .040, miring * .2), .0048, .0014, 8, 5, 10), BAJA(.25), 'antena', kepadatan=.4, bayang=False); s.tambah(sapu([a + (0, .006, 0), a + (0, L * .5, miring * .45), a + (0, L, miring)], lingkaran(1., 8), skala=[.0040, .0030, .0022]), polos('#22242a', .5), 'antena', kepadatan=.5, bayang=False); s.lampu(bola(.012, a + (0, L + .008, miring), 16, 10), 'antena'); return s
    def lampu_bulat(s, c, arah=(0, 0, 1), r=.030, tulang='badan', rumah=None):
        """Lampu bulat: rumah, cincin krom, pemantul, lensa menyala cembung."""
        c = np.asarray(c, float); Q = ke_sumbu(arah) @ rotx(np.pi / 2); s.tambah(ubah(bubut([(r * .55, -r * .95), (r * 1.0, -r * .55), (r * 1.10, -r * .05), (r * 1.06, r * .10), (r * .92, r * .06), (r * .90, -r * .20)], 24, tajam=35), Q, c), rumah or KROM(), tulang, kepadatan=.7); s.lampu(ubah(bubut([(r * .93, -.12 * r), (r * .82, r * .10), (r * .55, r * .24), (r * .25, r * .30), (0, r * .315)], 22, tajam=80), Q, c), tulang); return s
    def lubang_(s, M, R=.1435, x0=.300, k=.004):
        """Rongga roda yang benar-benar terpotong di bodi."""
        for z in s.zr:
            for sg in (-1, 1): M.kurang(silinder((sg * x0, R_RODA, z), (sg * .60, R_RODA, z), R, .003), k)
        return M
    def sepatbor_bulat(s, M, sg, z, R=.162, rad=.030, k=.026, x0=.282, x1=.4125, bawah=.104):
        """Spatbor menggembung di atas roda, terpotong datar di bawah."""
        q = Medan().tambah(silinder((sg * x0, R_RODA + .002, z), (sg * x1, R_RODA + .002, z), R, rad)); q.iris(kotak((sg * (x0 + x1) / 2, bawah + .30, z), (.4, .60, .6), .008), .010); a, b = sorted((sg * (x0 - .01), sg * (x1 + .01))); M.tambah(bebas(lambda P: q.nilai(P), np.array([a, bawah - .01, z - R - .01]), np.array([b, R_RODA + R + .012, z + R + .01])), k); return M
    def spatbor(s, M, R=.158, t=.0095, x0=.285, x1=.412, bawah=.135, k=.010, depan=.0, zs=None):
        """Lengkung spatbor di atas tiap roda (menyatu dengan bodi)."""
        for z in (zs or s.zr):
            for sg in (-1, 1):
                f = lambda P, z=z, sg=sg: np.maximum(np.maximum(np.abs(np.hypot(P[:, 1] - R_RODA, P[:, 2] - z) - R) - t, np.abs(sg * P[:, 0] - (x0 + x1) / 2) - (x1 - x0) / 2), bawah - P[:, 1]) - .003; a, b = sorted((sg * (x0 - .01), sg * (x1 + .01))); M.tambah(bebas(f, np.array([a, bawah - .01, z - R - t - .01]), np.array([b, R_RODA + R + t + .01, z + R + t + .01])), k)
        return M
    def cat_bodi(s, nama='cat', kasar=.20, motif=(), garis=(), y0=.066, R=.1445, kotor=.3, x0=.296, celah=.0034):
        """Cat utama: rongga roda dan sisi bawah hitam, celah panel digelapkan. garis = daftar hasil garis_poli. Hasil (pewarna, relief)."""
        p = cat_k(nama, kasar, motif, kotor)
        def f(P, N, px, info):
            r = p(P, N, px, info); y, z = P[:, 1], P[:, 2]; d = np.min([np.hypot(y - R_RODA, z - q) for q in s.zr], 0); g = np.maximum(ss((R - d) / .003) * ss((np.abs(P[:, 0]) - x0) / .003) if R else 0 * y, ss((y0 - y) / .004)); c = ss((celah - np.min([q[0](P) for q in garis], 0)) / .0022) * .88 if garis else 0 * y; r['warna'] = campur(r['warna'], np.array([.012, .012, .013]), np.maximum(g, c)); r['kasar'] = campur(r['kasar'], .85, g); return r
        f.bahan = nama; return f, ((lambda P: np.min([q[1](P) for q in garis], 0)) if garis else None)
    def stiker(s, K, f, cat, tulang='badan', naik=.0010, kepadatan=1.): j = K.ambil(f, -naik, .012); s.tambah(j, cat, tulang, kepadatan=kepadatan, bayang=False); return j
    def kaca_kulit(s, K, f, tulang='badan', naik=.0012, tembus=1.): j = K.ambil(f, -naik, .012); s.kaca_(j, tulang, tembus); return j
    def tapak_(s, lebar=.112, n=27, r=.1115, langkah=10):
        """Roda rantai (tapak baja) yang benar-benar berjalan: tiap keping punya tulang sendiri, roda gigi, roda jalan, dan rangka samping."""
        z0, z1 = s.zr; D = z0 - z1; L = 2 * D + TAU * r; s.tp = (n, langkah); T10 = 10
        def jalur(u):
            q = (u % 1.) * L
            if q < D: return z1 + q, R_RODA + r, 0.
            if q < D + np.pi * r: a = (q - D) / r; return z0 + r * np.sin(a), R_RODA + r * np.cos(a), a
            if q < 2 * D + np.pi * r: return z0 - (q - D - np.pi * r), R_RODA - r, np.pi
            a = (q - 2 * D - np.pi * r) / r; return z1 - r * np.sin(a), R_RODA - r * np.cos(a), np.pi + a
        s.jl = jalur; p0 = {}; cc = polos('#33363c', .52, .75, .10, .012, kotor=.8); hp = GELAP(); vg = kel(polos('#e9ecef', .42, .45, .02, .03, kotor=.5), 'velg')
        for q, sg in SISI.items():
            for i in range(n): z, y, a = jalur(i / n); nm = 'tapak_%s_%02d' % (q, i); s.tulang(nm, 'akar', (sg * RODA_X, y, z)); p0[nm] = (np.array([sg * RODA_X, y, z]), a)
        c = np.array([RODA_X, R_RODA + r, 0.]); pt = L / n; w = pt * .5; J = [plat([(-w * .97, -.0036), (w * .90, -.0036), (w * .90, .0030), (w * .46, .0036), (w * .42, .0150), (w * .24, .0150), (w * .20, .0036), (-w * .30, .0036), (-w * .34, .0150), (-w * .52, .0150), (-w * .56, .0036), (-w * .97, .0036)][::-1], lebar, 0, 0), balok((.0300, .0130, pt * 1.02), 0, 1, c=(0, -.0098, 0)), balok((.0110, .0140, .0200), 0, 1, c=(0, -.0225, 0))]
        c0, a0 = p0['tapak_kiri_00']; s.tambah([ubah(x, rotx(a0), c0) for x in J], cc, 'tapak_kiri_00', kepadatan=1.3, bayang=False); s.kembar['tapak_kiri_00'] = {nm: (rotx(a - a0), c0, p) for nm, (p, a) in p0.items() if nm != 'tapak_kiri_00'}
        # roda gigi penggerak dan roda pemandu (warna velg)
        cw = np.array([RODA_X, R_RODA, z0]); rs = r - .0065; a = np.linspace(0, TAU, 81)[:-1]; g = rs - .0100 * (.5 - .5 * np.cos(a * 10)) ** 1.5; hl = [poli_bulat([(np.cos(TAU * i / 5 + b) * q, np.sin(TAU * i / 5 + b) * q) for q, b in ((rs * .34, -.34), (rs * .70, -.46), (rs * .70, .46), (rs * .34, .34))], rs * .07, 2) for i in range(5)]; Q = np.array([[0, 0, 1.], [0, 1., 0], [-1., 0, 0]]); s.tambah([ubah(ekstrusi(np.stack([np.cos(a) * g, np.sin(a) * g], 1), .0190, .0020, lubang=hl, n=1), Q, cw), silin(cw - (.020, 0, 0), cw + (.036, 0, 0), .0300, .0260, bevel=.003, sisi=24)], vg, 'roda_depan_kiri', kepadatan=.9, bayang=False); s.tambah([baut(cw + (.0350, np.cos(b) * .0175, np.sin(b) * .0175), (1, 0, 0), .0042, cincin=False) for b in np.arange(5) * TAU / 5] + [silin(cw + (.034, 0, 0), cw + (.0400, 0, 0), .0090, bevel=.002, sisi=16)], BAJA(.22), 'roda_depan_kiri', kepadatan=.5, bayang=False)
        Rp = roty(np.pi); s.kembar['roda_depan_kiri'] = {'roda_belakang_kiri': (np.eye(3), cw, cw * (1, 1, 0) + (0, 0, z1)), 'roda_depan_kanan': (Rp, cw, cw * (-1, 1, 1)), 'roda_belakang_kanan': (Rp, cw, cw * (-1, 1, 0) + (0, 0, z1))}
        # rangka samping, roda jalan, roda penopang
        zs = np.linspace(z1 + .125, z0 - .125, 4); rr = .0330; yr = R_RODA - r + .0065 + rr
        for sg in (-1, 1):
            x = sg * RODA_X; s.tambah([balok((.050, .046, D - .02), .008, 1, c=(x - sg * .004, .130, (z0 + z1) / 2)), balok((.050, .026, D - .14), .005, 1, c=(x, .092, (z0 + z1) / 2))] + [balok((.060, .030, .050), .006, 1, c=(x - sg * .058, .125, z)) for z in (z1 + .16, z0 - .16)] + [balok((.010, .050, .036), .004, 1, c=(x + d, yr + .024, z)) for z in zs for d in (-.030, .030)], hp, 'akar', kepadatan=.5); s.tambah([bubut([(.010, -.040), (rr, -.038), (rr, -.014), (rr * .72, -.011), (rr * .72, .011), (rr, .014), (rr, .038), (.010, .040)], 22, (x, yr, z), (1, 0, 0), tajam=30) for z in zs], cc, 'akar', kepadatan=.5); s.tambah([silin((x + sg * .032, yr, z), (x + sg * .043, yr, z), .0100, bevel=.0015, sisi=12) for z in zs] + [silin((x - .024, R_RODA + r - .0065 - .020, z), (x + .024, R_RODA + r - .0065 - .020, z), .0200, bevel=.003, sisi=18) for z in (z1 + .20, z0 - .20)], BAJA(.35), 'akar', kepadatan=.4); s.tambah([baut((x + sg * .0205, .130, z), (sg, 0, 0), .0058) for z in np.linspace(z1 + .16, z0 - .16, 6)], BAJA(.25), 'akar', kepadatan=.35)
        return s
    def tapak_maju(s, R, T, ki, ka, k):
        """ki, ka = arah sisi kiri dan kanan (1, 0, -1); k = jumlah keping yang sudah lewat. Keping hanya bergeser satu jarak lalu melompat balik (tak terlihat)."""
        n = s.tp[0]; f = k - np.floor(k + 1e-6)
        for q, a_ in (('kiri', ki), ('kanan', ka)):
            for i in range(n):
                nm = 'tapak_%s_%02d' % (q, i); z, y, a = s.jl((i + a_ * f) / n); z0, y0, a0 = s.jl(i / n); a = a + TAU if a - a0 < -3.5 else a - TAU if a - a0 > 3.5 else a; R[nm] = rotx(a - a0); T[nm] = np.array([0, y - y0, z - z0])
            for d in ('roda_depan_', 'roda_belakang_'): R[d + q] = rotx(TAU * a_ * k / 10)
        return R, T
    def kabin_(s, x0, x1, z0, z1, y0, ya, y1, tulang='badan', cat=None, tiang=.018, t=.010, miring=0., jok=True, kaca=True, warna_kaca='#9fb9c4'):
        """Kabin operator: dinding bawah, tiang sudut, rangka atas, kaca tembus pandang, jok, tuas. miring = condong kaca depan (m)."""
        c = cat or cat_k('cat', .22); xc, zc = (x0 + x1) / 2, (z0 + z1) / 2; W = x1 - x0; m = tiang; J = [balok((W, ya - y0, t), .003, 1, c=(xc, (y0 + ya) / 2, z)) for z in (z0 + t / 2, z1 - t / 2)] + [balok((t, ya - y0, z1 - z0), .003, 1, c=(x, (y0 + ya) / 2, zc)) for x in (x0 + t / 2, x1 - t / 2)]
        for x in (x0 + m / 2, x1 - m / 2): J += [sapu([(x, ya - .004, z0 + m / 2), (x, y1, z0 + m / 2)], persegi(m, m, .003, 1), atas=(0, 0, 1)), sapu([(x, ya - .004, z1 - m / 2), (x, y1, z1 - m / 2 - miring)], persegi(m, m, .003, 1), atas=(0, 0, 1)), balok((m, m, z1 - z0 - miring), .003, 1, c=(x, y1 - m / 2, zc - miring / 2))]
        J += [balok((W, m, m), .003, 1, c=(xc, y1 - m / 2, z0 + m / 2)), balok((W, m, m), .003, 1, c=(xc, y1 - m / 2, z1 - m / 2 - miring))]; s.tambah(J, c, tulang, kepadatan=.7)
        if kaca:
            g = [balok((.0028, y1 - ya - m, z1 - z0 - 2 * m - miring), .0006, 1, c=(x, (y1 - m + ya) / 2, zc - miring / 2)) for x in (x0 + m / 2, x1 - m / 2)] + [balok((W - 2 * m, y1 - ya - m, .0028), .0006, 1, c=(xc, (y1 - m + ya) / 2, z0 + m / 2))]; dz = np.array([0, y1 - m - ya, -miring * (y1 - m - ya) / (y1 - ya)]); u = satuan(dz); g += [ubah(balok((W - 2 * m, np.linalg.norm(dz), .0028), .0006, 1), np.stack([(1., 0, 0), u, np.cross((1., 0, 0), u)], 1), np.array([xc, ya, z1 - m / 2]) + dz / 2)]; s.kaca(g, tulang, warna_kaca, .30, .03, nama='kaca'); hp = polos('#17181c', .5); s.tambah([sapu([(x, ya, z0 + m), (x, ya, z1 - m)], persegi(.004, .004, .001, 1), atas=(0, 1, 0)) for x in (x0 + m / 2, x1 - m / 2)], hp, tulang, kepadatan=.3)
        if jok: jk = cat_jok('#33373e'); w = min(W * .46, .11); s.tambah([balok((w, .030, w), .008, 1, c=(xc, y0 + .062, zc - .02)), balok((w, .100, .022), .008, 1, c=(xc, y0 + .118, zc - .02 - w * .5), R=rotx(-.12)), balok((w * .55, .040, w * .55), .004, 1, c=(xc, y0 + .030, zc - .02))], jk, tulang, kepadatan=.5); s.tambah([balok((W * .7, .060, .030), .006, 1, c=(xc, y0 + .070, z1 - .034))] + [sapu([(xc + d, y0 + .02, zc + .045), (xc + d, y0 + .100, zc + .035)], lingkaran(.0034, 7)) for d in (-w * .62, w * .62)] + [bola(.0075, (xc + d, y0 + .103, zc + .034), 10, 7) for d in (-w * .62, w * .62)], polos('#24272d', .6), tulang, kepadatan=.4)
        return s
    # ------------------------------------------------ klip baku
    def klip_baku(s, ekstra=None, akar=None):
        """Diam, Maju, Mundur, Belok_Kiri, Belok_Kanan, Kena, Menang. ekstra(nama, t, u, D, X) -> (R, T) untuk tulang tambahan."""
        RD = [d + q for d in ('roda_depan_', 'roda_belakang_') for q in ('kanan', 'kiri')]; KN = PchipInterpolator([0, .08, .25, .45, .62, .8], [0, 1, -.45, .18, -.05, 0]); LC = PchipInterpolator([0, .18, .28, .46, .64, .72, .82, 1.0, 1.18, 1.26, 1.6], [0, -.012, 0, .13, 0, -.014, 0, .08, 0, -.010, 0]); g = lambda u, k, f=0.: np.sin(TAU * k * u + f)
        def pose(nm, t, u, D):
            R, T, X = {}, {}, {}; an = lambda a: euler((a * g(u, 1, .4), 0, a * .6 * g(u, 1, 1.9)))
            if nm == 'Diam': R['badan'] = euler((.0016 * g(u, 3, .7), 0, .0020 * g(u, 2, 1.3))); T['badan'] = np.array([0, .0022 * g(u, 4) + .0008 * g(u, 14), 0]); R['antena'] = an(.07)
            elif nm in ('Maju', 'Mundur'):
                a = 1 if nm == 'Maju' else -1; R.update({n: rotx(a * TAU * 2 * u) for n in RD}); R['badan'] = euler((-a * .026 + .008 * g(u, 2), 0, .006 * g(u, 1, .5))); T['badan'] = np.array([0, .0045 * g(u, 4) + .0015 * g(u, 9, 1), 0]); R['antena'] = euler((-a * .10 + .10 * g(u, 2, .4), 0, .06 * g(u, 1, 1.9)))
            elif nm.startswith('Belok'):
                a = 1 if nm.endswith('Kiri') else -1; R.update({n: rotx(a * (-1 if n.endswith('kiri') else 1) * TAU * 2 * u) for n in RD}); R['badan'] = euler((.004 * g(u, 3), 0, a * .036 + .005 * g(u, 2))); T['badan'] = np.array([0, .004 * g(u, 4), 0]); R['antena'] = euler((.08 * g(u, 1, .4), 0, a * .12 + .06 * g(u, 2, 1.9)))
            elif nm == 'Kena': a = float(KN(t)); R['badan'] = euler((-.20 * a, .09 * a, .08 * a)); T['badan'] = np.array([0, .020 * max(a, 0), -.045 * a]); R['antena'] = euler((.55 * a, 0, .1 * g(u, 3) * (1 - u)))
            else:
                y = float(LC(t)); p = TAU * float(ss((t - .24) / .98)); R['akar'] = roty(p); T['akar'] = np.array([0, max(y, 0), 0]); R['badan'] = euler((-.10 * max(y, 0) / .12, 0, 0)); T['badan'] = np.array([0, min(y, 0), 0]); R.update({n: rotx(-(1 if n.endswith('kiri') else -1) * p * 1.6 * 0 + TAU * float(ss((t - .24) / .98))) for n in RD}); R['antena'] = euler((.22 * g(u, 3) * (1 - u) * min(1, u * 6), 0, .16 * g(u, 2) * (1 - u)))
            if hasattr(s, 'tp'):
                ki, ka = {'Maju': (1, 1), 'Mundur': (-1, -1), 'Belok_Kiri': (-1, 1), 'Belok_Kanan': (1, -1)}.get(nm, (0, 0)); s.tapak_maju(R, T, ki, ka, s.tp[1] * u)
            if s.ant is None: R.pop('antena', None)
            if ekstra: r, q = ekstra(nm, t, u, D); R.update(r); T.update(q)
            return R, T
        for nm, D, lp in (('Diam', 2., True), ('Maju', 1., True), ('Mundur', 1., True), ('Belok_Kiri', 1., True), ('Belok_Kanan', 1., True), ('Kena', .8, False), ('Menang', 1.6, False)): klip(s, nm, D, lambda t, u, nm=nm, D=D: pose(nm, t, u, D), lp); s.klip[-1][2].lompat = s.tp[1] if hasattr(s, 'tp') and nm in ('Maju', 'Mundur', 'Belok_Kiri', 'Belok_Kanan') else 0
        return s
# ---------------------------------------------------------------- senjata
class Senjata(Bot):
    """Pangkal (0,0,0) = tulang soket_senjata bodi. Di koleksi, tulang akar dinaikkan .16 m supaya senjata berdiri di lantai."""
    def __init__(s, nama, *tl):
        super().__init__(nama); s.tulang('akar', None, (0, 0, 0))
        for n, p, c in tl: s.tulang(n, p, c)
    def dudukan(s, lebar=.18, tinggi=.10):
        M = Medan().tambah(kotak((0, 0, .020), (lebar, tinggi, .050), .006)); [M.kurang(kotak((sg * lebar * .5, 0, .024), (.026, tinggi * .56, .020), .004), .002) for sg in (-1, 1)]; [M.kurang(kotak((0, sg * tinggi * .5, .024), (lebar * .55, .020, .020), .004), .002) for sg in (-1, 1)]; s.sdf(M, .005, 1100, ANODA(), 'akar', kepadatan=.9); xb = max(.06, lebar / 2 - .026); s.tambah([baut((sg * x, y, .0448), (0, 0, 1), .0078) for sg in (-1, 1) for x in sorted({xb} if xb - .06 < .03 else {.06, xb}) for y in (-.034, .034)], BAJA(.22), 'akar', kepadatan=.7); return s
    def klip2(s, D, diam, serang, loop=False):
        nk = lambda f: (lambda t, u: (lambda r: (r[0], {**r[1], 'akar': np.array([0, SKT, 0.])}))(f(t, u))); klip(s, 'Diam', 2., nk(diam)); klip(s, 'Serang', D, nk(serang), loop); return s
def kunci_(*tv): P = PchipInterpolator([a for a, b in tv], [b for a, b in tv]); return lambda t: float(P(min(max(t, tv[0][0]), tv[-1][0])))
