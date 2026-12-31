# efek_jurus.py - bahan efek jurus: bintang, cincin, sabit tebasan, gelombang, tiang, daun, kelopak, bulu cahaya, api; dan pengatur waktunya
# Pakai di jurus.py: from efek_jurus import *; isi EFEK_SENDIRI["efek_..."] = bentuk; lalu efek_sendiri={"efek_...": fungsi(t, W) -> (letak, putaran, skala)}. NOL = tersembunyi. Semua warna lewat lin("#hex"), jenuh supaya tidak kelabu di latar gelap.
from dasar import *; import efek as EK
lin = EK.lin; NOL = (A(0, 0, 0), np.eye(3), 0); _r = np.random.default_rng(31); PUTIH = lin("#ffffff"); _K3 = ((A(1, 0, 0), A(0, 1, 0)), (A(0, 0, 1), A(0, 1, 0)), (A(1, 0, 0), A(0, 0, 1)))
def benih(b): global _r; _r = np.random.default_rng(b)
def Racak(): return ry(_r.uniform(0, 360)) @ rx(_r.uniform(0, 360)) @ rz(_r.uniform(0, 360))
def arah_acak(): return nrm(_r.normal(size=3))
def bintang(c, r, w, a=1.0, kurus=.14, sudut=4, bidang=_K3):
    """bintang bersudut (4 atau 5), terlihat dari segala arah: inti putih, ujung berwarna"""
    L_ = []; n = sudut * 2
    for e1, e2 in bidang: q = [A(*c)] + [A(*c) + (e1 * math.sin(i * TAU / n) + e2 * math.cos(i * TAU / n)) * (r if i % 2 == 0 else r * kurus) for i in range(n)]; L_.append((np.array(q), np.array([(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]), np.array([np.r_[PUTIH, a]] + [np.r_[w, a * .15] if i % 2 == 0 else np.r_[PUTIH * .4 + w * .6, a * .9] for i in range(n)])))
    return EK.gab(L_)
def lingkaran(r, w, c, a, y=.012, n=73, garis=1): t = np.linspace(0, TAU, n); return EK.pita_efek(np.stack([np.cos(t) * r, 0 * t + y, np.sin(t) * r], 1), lambda p: A(0, 1, 0), np.full(n, w), c, c, np.full(n, a), garis)
def garis3(a, b, w, c, al, n=6): P_ = np.linspace(A(*a), A(*b), n); d = nrm(A(*b) - A(*a)); e1 = nrm(np.cross(d, A(0, 1, 0) if abs(d[1]) < .9 else A(1, 0, 0))); return EK.gab([EK.pita_efek(P_, lambda p, o=o: o, np.full(n, w), c, c, np.full(n, al), 1) for o in (e1, np.cross(d, e1))])
def lembaran(P, R, c, garis_luar, w0, w1, a=1.0, lengkung_=.12):
    """daun datar dari garis luar 2D (kipas segitiga dari pangkal); sedikit melengkung"""
    q = np.array(garis_luar, float) * P; ct = q.mean(0) * .6; V = np.vstack([[ct[0], ct[1], 0], np.column_stack([q, lengkung_ * P * ((np.abs(q[:, 0]) / P) ** 2 + .4 * (q[:, 1] / P) ** 2)])]); n = len(q); t = np.r_[.2, np.clip(np.linalg.norm(q - ct, axis=1) / P, 0, 1)]; C_ = np.column_stack([w0 * (1 - t)[:, None] + w1 * t[:, None], np.full(n + 1, a)]); return V @ np.asarray(R).T + A(*c), np.array([(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]), C_
def _maple():
    P = []
    for a, r in ((-90, .10), (-62, .62), (-40, .36), (-12, .80), (8, .34), (28, .92), (52, .40), (72, .62), (90, 1.05)): P.append((r * math.cos(math.radians(a)), r * math.sin(math.radians(a))))
    return [(x, y) for x, y in P] + [(-x, y) for x, y in P[::-1][1:-1]]
MAPLE = _maple(); GINKGO = [(0, -.55), (.10, -.10), (.62, .38), (.80, .62), (.48, .80), (.10, .74), (0, .50), (-.10, .74), (-.48, .80), (-.80, .62), (-.62, .38), (-.10, -.10)]
def daun(c, R=None, p=.06, jenis=None, w0=None, w1=None, a=1.0): j = jenis or ("maple" if _r.uniform() < .68 else "ginkgo"); return lembaran(p, Racak() if R is None else R, c, MAPLE if j == "maple" else GINKGO, w0 if w0 is not None else lin("#ff9a3a" if j == "maple" else "#ffd45a"), w1 if w1 is not None else lin("#e0491f" if j == "maple" else "#e8a020"), a)
def bulu(p, d, s, L_, w, c0, c1, a=.92, nv=11):
    """bulu cahaya pipih: pangkal p, arah d, sisi s (melengkung ke arah s)"""
    V, C_ = [], []
    for i in range(nv):
        v = i / (nv - 1); hw = w * min(1, .45 + 2.2 * v) * (1 - v ** 3.2) ** .6 + .0006; m = p + d * L_ * v + s * L_ * .22 * v * v
        for x, al in ((-1, .30), (0, 1.0), (1, .55)): V.append(m + s * x * hw); C_.append(np.r_[c0 * (1 - v) + c1 * v if x else PUTIH * (1 - .80 * v) + c1 * .80 * v, a * al * (1 - .55 * v)])
    return np.array(V), kisi(nv, 3), np.array(C_)
def lidah(c, h, w, c0, c1, a=.9, condong=(0, 0), n=9):
    """lidah api: dua pita bersilang meruncing ke atas"""
    u = np.linspace(0, 1, n); g = _r.uniform(0, TAU); P_ = np.stack([c[0] + condong[0] * u ** 2 + w * .5 * np.sin(5 * u + g) * u, c[1] + h * u, c[2] + condong[1] * u ** 2 + w * .5 * np.cos(4 * u + g) * u], 1); f = (1 - u) ** .7 * np.minimum(1, .45 + 3 * u); return EK.gab([EK.pita_efek(P_, lambda p, o=o: o, w * f + .001, c0, c1, a * (1 - u) ** .6, 1) for o in (A(1, 0, 0), A(0, 0, 1))])
def sabit(w0, w1, w2, hias=None, n=60, lebar=.150):
    """sabit tebasan mendatar (jari-jari 1,1; pusat di titik nol, terbuka ke belakang). hias(k) -> bentuk kecil di sepanjang busur"""
    a = np.radians(np.linspace(-88, 96, n)); u = np.linspace(0, 1, n); L_ = []
    for r, w, c0, c1, al, gr in ((1.10, lebar, w0, w1, .82, 4), (1.18, .028, PUTIH, w0, 1.0, 1), (.97, .020, w2, w0, .8, 1), (1.26, .010, w1, w0, .8, 1)): P_ = np.stack([-r * np.sin(a), .05 * np.sin(a * 1.5), r * np.cos(a)], 1); f = np.sin(np.pi * u) ** .8; L_.append(EK.pita_efek(P_, lambda p: nrm(A(p[0] * .25, 1, p[2] * .25)), w * f + .0008, c0, c1, al * f ** .6, gr, .15))
    if hias:
        for k in range(40): b = math.radians(_r.uniform(-80, 88)); r = _r.normal(1.12, .10); L_.append(hias((-r * math.sin(b), _r.normal(0, .055), r * math.cos(b))))
    return EK.gab(L_)
def gelombang(w0, w1, w2, hias=None, n=56):
    """sabit tegak yang melaju ke depan (jari-jari 1)"""
    a = np.radians(np.linspace(-86, 86, n)); u = np.linspace(0, 1, n); L_ = []
    for r, w, c0, c1, al, gr in ((1.0, .230, w0, w1, .78, 4), (1.13, .050, PUTIH, w0, 1.0, 1), (.82, .030, w2, w0, .8, 1), (1.24, .014, w0, w1, .85, 1)): P_ = np.stack([0 * a, r * np.sin(a), r * np.cos(a) - .55], 1); f = np.sin(np.pi * u) ** .75; L_ += [EK.pita_efek(P_, lambda p: A(1, 0, 0), w * f + .001, c0, c1, al * f ** .5, gr, .12), EK.pita_efek(P_, lambda p: nrm(A(0, p[1], p[2] + .55)), w * .45 * f + .001, c0, c1, al * .5 * f ** .5, 1)]
    if hias:
        for _ in range(18): b = math.radians(_r.uniform(-75, 75)); r = _r.uniform(.8, 1.15); L_.append(hias((_r.normal(0, .07), r * math.sin(b), r * math.cos(b) - .55)))
    return EK.gab(L_)
def tiang(w0, w1, w2, tinggi=3.4):
    t = np.linspace(0, 1, 9); L_ = []
    for r, c, al in ((.16, w0, .85), (.30, w1, .45), (.48, w2, .20)):
        for k in range(4): e = A(math.cos(k * math.pi / 4), 0, math.sin(k * math.pi / 4)); L_.append(EK.pita_efek(np.stack([0 * t, tinggi * t, 0 * t], 1), lambda p, e=e: nrm(np.cross(e, A(0, 1, 0))), np.full(9, r), c, c, al * (1 - t) ** .7, 1))
    return EK.gab(L_)
def kejut(w0, w1, hias=None, k=22):
    """cincin kejut di tanah, jari-jari 1"""
    L_ = [lingkaran(1.0, .052, w0, .58), lingkaran(1.0, .015, PUTIH, .95), lingkaran(.73, .021, w1, .6)]
    if hias: L_ += [hias((math.cos(b) * _r.uniform(.82, 1.10), _r.uniform(.03, .18), math.sin(b) * _r.uniform(.82, 1.10))) for b in np.arange(k) * TAU / k]
    return EK.gab(L_)
def pusaran(w, hias=None, putar=1.5, r0=.66, r1=.50, tinggi=1.68, n=90, per=20):
    """pita melilit naik; w = tiga warna"""
    u = np.linspace(0, 1, n); L_ = []
    for i in range(3):
        th = TAU * (i / 3 + putar * u); r = r0 + (r1 - r0) * u + .04 * np.sin(7 * u + i); P_ = np.stack([r * np.sin(th), .06 + (tinggi - .06) * u, r * np.cos(th)], 1); q = np.sin(np.pi * u) ** .7; L_ += [EK.pita_efek(P_, lambda p: nrm(A(p[0], 0, p[2])), .055 * q + .003, w[i], w[(i + 1) % 3], .75 * q, 3), EK.pita_efek(P_ * A(1.10, 1, 1.10) + A(0, .10, 0), lambda p: nrm(A(p[0], 0, p[2])), .008 * q + .001, PUTIH, w[i], .95 * q, 1)]
        if hias:
            for _ in range(per): j = int(_r.uniform(.05, .97) * (n - 1)); d = nrm(A(P_[j][0], 0, P_[j][2])); L_.append(hias(P_[j] + d * _r.normal(.03, .06) + A(0, _r.normal(0, .06), 0)))
    return EK.gab(L_)
def taburan(hias, n=34, x=1.0, y=(.1, 2.0), z=(-.7, 1.2)): return EK.gab([hias((_r.uniform(-x, x), _r.uniform(*y), _r.uniform(*z))) for _ in range(n)])
def percikan(hias, n=10, r=(.03, .22), cahaya=None, rc=.12): return EK.gab([hias(arah_acak() * _r.uniform(*r)) for _ in range(n)] + ([EK.halo(A(0, 0, 0), rc, cahaya, .5, 6, 12)] if cahaya is not None else []))

# ---------------------------------------------------------------- pengatur waktu
def percik_kilau(di, waktu, s=1.0, tahan=.07, nama="efek_percik_"):
    """tiga bentuk efek_percik_1..3 berkedip bergantian di titik di(W). waktu = [(t0, t1, ukuran)]"""
    def f(i):
        def g(t, W):
            for a, b, z in waktu:
                if a <= t <= b: k = int((t - a) / tahan); q = np.random.default_rng(k * 5 + i); return (di(W), ry(q.uniform(0, 360)) @ rx(q.uniform(0, 360)), z * s * (1.1 - .7 * (t - a) / max(b - a, .01))) if k % 3 == i else NOL
            return NOL
        return g
    return {f"{nama}{i + 1}": f(i) for i in range(3)}
def percik_sekali(di, waktu, s=1.0, tahan=None, nama="efek_percik_", jatuh=.10):
    """hamburan yang mengembang lalu jatuh (kelopak, daun, bara): satu bentuk tiap kejadian"""
    def f(i):
        simpan = {}
        def g(t, W):
            for q, (a, b, z) in enumerate(waktu):
                b2 = max(b, a + .55)
                if q % 3 == i and a <= t <= b2:
                    if q not in simpan: simpan[q] = di(W)
                    u = (t - a) / (b2 - a); return simpan[q] + A(0, -jatuh * u * u, .04 * u), ry(70 * u + 50 * q) @ rx(40 * u), z * s * 1.5 * (.30 + .90 * u ** .5) * (1 if u < .6 else (1 - u) / .4 + .001)
            return NOL
        return g
    return {f"{nama}{i + 1}": f(i) for i in range(3)}
def cincin(daftar, lama=.60):
    """[(t mulai, z atau (x, z), ukuran)]"""
    def f(t, W):
        for a, z, s in daftar:
            u = (t - a) / lama; x, z = z if np.ndim(z) else (0, z)
            if 0 <= u <= 1: return A(x, .02, z), ry(60 * u), A(.2 + s * u ** .6, .6 + .8 * u, .2 + s * u ** .6) * (1 if u < .65 else max(.001, (1 - u) / .35))
        return NOL
    return f
def hujan(t0, t1, z=0.0, nama="efek_hujan_", turun=.34):
    def f(k):
        def g(t, W): q = float(sst(t, t0, t0 + .5) * (1 - sst(t, t1 - .5, t1))); return (A(.05 * math.sin(2 * t + k), .25 - turun * (t - t0) - .10 * k, z), ry((26 if k else -20) * (t - t0) + 60 * k), .35 + .65 * q) if t0 < t < t1 and q > .01 else NOL
        return g
    return {f"{nama}{k + 1}": f(k) for k in range(2)}
def sabit_waktu(t0, lama=.45, y=1.06, z=.32, miring=-7, s=1.17):
    def f(t, W):
        u = (t - t0) / lama
        if not 0 <= u <= 1: return NOL
        q = (.40 + .60 * float(sst(u, 0, .28))) * s * (1 + .14 * u); return A(0, y - .05 * u, z), rx(4) @ rz(miring), A(q, q * max(.12, 1 - u ** 1.8), q) * (1 if u < .72 else max(.001, (1 - u) / .28))
    return f
def gelombang_maju(t0, lama=.75, z0=.55, z1=3.4, s=1.0, miring=-8):
    def f(t, W): u = (t - t0) / lama; return (A(0, .78 * s, z0 + (z1 - z0) * u ** .85), rz(miring), s * (.55 + .55 * min(1, u * 3)) * (1 if u < .7 else max(.001, (1 - u) / .3))) if 0 <= u <= 1 else NOL
    return f
def tahan(t0, t1, t2, t3, letak, putar=lambda t: np.eye(3), s=1.0, s0=.15):
    """tumbuh t0-t1, tetap, mengecil t2-t3; letak(W, t)"""
    def f(t, W): q = float(sst(t, t0, t1) * (1 - sst(t, t2, t3))); return (letak(W, t), putar(t), s * (s0 + (1 - s0) * q) * (q > .01)) if q > .01 else NOL
    return f
