"""benda.py v3.0 - benda keras nyata: bubutan, sapuan pipa/lempeng, ekstrusi berbevel, balok membulat, dan SDF,
bahan prosedural (kayu, logam, plastik, karet, kulit, bambu, kertas, cat), semuanya dipanggang ke satu atlas tekstur.

    b = Benda('palu'); b.tambah(bubut([...]), kayu('#a8743c')); b.tambah(balok((.02,.02,.09),.003), logam('#8d949c'))
    b.rakit(512)  -> b.jala (daftar Jala bertekstur)      b.pasang(o, 'tulang', R, c)
"""
from panggang import *
import mapbox_earcut as _ec
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- operasi jala
def J_(V, F, N=None, bahan=None):
    V, F = np.asarray(V, float), np.asarray(F, np.int64); return Jala(V, F, normal_jala(V, F) if N is None else np.asarray(N, float), bahan)
def ubah(j, R=None, t=(0, 0, 0), s=1.):
    """Putar (R), skala (s angka/3), geser (t). Mengembalikan jala baru."""
    R = np.eye(3) if R is None else np.asarray(R, float); s3 = np.asarray(s if np.ndim(s) else [s] * 3, float); V = (j.V * s3) @ R.T + np.asarray(t, float); N = satuan_baris(j.N / s3) @ R.T; F = j.F if np.prod(s3) * np.linalg.det(R) > 0 else j.F[:, ::-1]; q = Jala(V, F, N, j.bahan, j.UV, j.J, j.W, j.C); q.medan = None; return q
def cermin(j, sumbu=0):
    s = np.ones(3); s[sumbu] = -1; return ubah(j, s=s)
def gabung(*js):
    js = [k for j in js for k in (j if isinstance(j, (list, tuple)) else [j])]; o = 0; V, F, N = [], [], []
    for j in js: V.append(j.V); N.append(j.N); F.append(j.F + o); o += len(j.V)
    return Jala(np.vstack(V), np.vstack(F), np.vstack(N), js[0].bahan)
def _arah(V, F, N):
    """Balikkan bila volume bertanda negatif, buang segitiga nol, samakan arah segitiga dengan normal."""
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ok = np.linalg.norm(fn, axis=1) > 1e-14; F, fn = F[ok], fn[ok]; m = (fn * N[F].sum(1)).sum(1) < 0
    if m.mean() > .5: F = F[:, ::-1].copy()
    if (V[F[:, 0]] * np.cross(V[F[:, 1]], V[F[:, 2]])).sum() < 0: F = F[:, ::-1].copy(); N = -N
    return Jala(V, F, N, None)

def _pecah(P, tajam, tutup=False):
    """Titik garis 2D -> (titik, normal 2D, pasangan ruas). Sudut tajam digandakan."""
    P = np.asarray(P, float); n = len(P); e = (np.roll(P, -1, 0) - P) if tutup else np.diff(P, axis=0); L = np.linalg.norm(e, axis=1, keepdims=True); e = e / np.maximum(L, 1e-12); nr = np.stack([e[:, 1], -e[:, 0]], 1); T, N, S = [], [], []; c = np.cos(np.radians(tajam)); idx_awal = [None] * n; idx_akhir = [None] * n
    for i in range(n):
        a = nr[i - 1] if (i > 0 or tutup) else nr[0]; b = nr[i] if i < len(nr) else nr[-1]
        if a @ b < c and (tutup or 0 < i < n - 1): idx_akhir[i] = len(T); T.append(P[i]); N.append(a); idx_awal[i] = len(T); T.append(P[i]); N.append(b)
        else: v = a + b; idx_akhir[i] = idx_awal[i] = len(T); T.append(P[i]); N.append(v / max(np.linalg.norm(v), 1e-9))
    for i in range(n if tutup else n - 1): S.append((idx_awal[i], idx_akhir[(i + 1) % n]))
    return np.array(T), np.array(N), S

def bubut(profil, sisi=32, c=(0, 0, 0), sumbu=(0, 1, 0), tajam=38, elips=(1, 1), acuan=None, tutup=False):
    """Benda putar dari profil [(r, h), ...] (r kanan, h naik; telusuri dinding luar ke atas). elips = skala (u, v) penampang."""
    T, N2, S = _pecah(profil, tajam, tutup); w = satuan(sumbu); u = np.cross(w, (1., 0, 0) if abs(w[0]) < .9 else (0, 0, 1.)) if acuan is None else np.asarray(acuan, float); u = satuan(u - (u @ w) * w); v = np.cross(w, u); a = 2 * np.pi * np.arange(sisi) / sisi; ea, eb = elips; cu = np.cos(a)[:, None] * u * ea + np.sin(a)[:, None] * v * eb; nu = np.cos(a)[:, None] * u / ea + np.sin(a)[:, None] * v / eb; nu /= np.linalg.norm(nu, axis=1, keepdims=True)
    V = (np.asarray(c, float) + T[:, 0][:, None, None] * cu[None] + T[:, 1][:, None, None] * w).reshape(-1, 3); N = satuan_baris((N2[:, 0][:, None, None] * nu[None] + N2[:, 1][:, None, None] * w).reshape(-1, 3)); k = np.arange(sisi); k2 = (k + 1) % sisi; F = []
    for p, q in S:
        A, B, C, D = p * sisi + k, p * sisi + k2, q * sisi + k2, q * sisi + k
        if T[p, 0] > 1e-7: F.append(np.stack([A, B, C], 1))
        if T[q, 0] > 1e-7: F.append(np.stack([A, C, D], 1))
    return _arah(V, np.vstack(F), N)

def lingkaran(r, n=10, elips=(1, 1)): a = 2 * np.pi * np.arange(n) / n; return np.stack([np.cos(a) * r * elips[0], np.sin(a) * r * elips[1]], 1)
def persegi(a, b, r=.0, n=3):
    """Penampang persegi panjang a x b bersudut bulat r (berlawanan jarum jam)."""
    if r <= 0: return np.array([[a, -b], [a, b], [-a, b], [-a, -b]]) / 2.
    P = []
    for (x, y), a0 in (((a / 2 - r, -b / 2 + r), -90), ((a / 2 - r, b / 2 - r), 0), ((-a / 2 + r, b / 2 - r), 90), ((-a / 2 + r, -b / 2 + r), 180)):
        for t in np.radians(a0 + np.linspace(0, 90, n + 1)): P.append((x + r * np.cos(t), y + r * np.sin(t)))
    return np.array(P)
def haluskan_jalur(P, n=8, tutup=False):
    """Catmull-Rom: n titik per ruas."""
    P = np.asarray(P, float); m = len(P); out = []
    for i in range(m if tutup else m - 1):
        a, b, c, d = (P[(i - 1) % m], P[i], P[(i + 1) % m], P[(i + 2) % m]) if tutup else (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, m - 1)])
        for t in np.linspace(0, 1, n, endpoint=False): out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out if tutup else out + [P[-1]])
def sapu(jalur, penampang, skala=None, tutup=False, atas=None, tajam=38, putar_=None, ujung=True, bulat_ujung=0.):
    """Sapuan penampang 2D (a, b) sepanjang jalur. penampang = larik (k, 2) atau jari-jari (lingkaran). atas = arah sumbu b (tetap) atau larik per titik; None = kerangka sejajar."""
    P = np.asarray(jalur, float); m = len(P); K = lingkaran(penampang, 10) if np.ndim(penampang) == 0 else np.asarray(penampang, float); T2, N2, S = _pecah(K, tajam, True); T = (np.roll(P, -1, 0) - np.roll(P, 1, 0)) if tutup else np.gradient(P, axis=0); T = satuan_baris(T); sk = np.ones((m, 2)) if skala is None else np.asarray(skala, float); sk = sk[:, None] * np.ones(2) if sk.ndim == 1 else sk
    if atas is not None: up = np.broadcast_to(np.asarray(atas, float), (m, 3)); B = satuan_baris(up - (up * T).sum(1, keepdims=True) * T); A = np.cross(B, T)
    else:
        a0 = np.cross(T[0], (0, 0, 1.) if abs(T[0][2]) < .9 else (1., 0, 0)); a0 /= np.linalg.norm(a0); A = [a0]
        for i in range(1, m): x = A[-1] - (A[-1] @ T[i]) * T[i]; A.append(x / np.linalg.norm(x))
        A = np.array(A); B = np.cross(T, A)
        if tutup: ue = A[-1] - (A[-1] @ T[0]) * T[0]; ue /= np.linalg.norm(ue); tw = np.arctan2(ue @ B[0], ue @ A[0]); ph = -tw * np.arange(m) / m; c, q = np.cos(ph)[:, None], np.sin(ph)[:, None]; A, B = A * c + B * q, B * c - A * q
    if putar_ is not None: ph = np.asarray(putar_, float) * np.ones(m); c, q = np.cos(ph)[:, None], np.sin(ph)[:, None]; A, B = A * c + B * q, B * c - A * q
    k = len(T2); V = P[:, None] + A[:, None] * (T2[None, :, :1] * sk[:, None, :1]) + B[:, None] * (T2[None, :, 1:] * sk[:, None, 1:]); N = satuan_baris((A[:, None] * (N2[None, :, :1] / np.maximum(sk[:, None, :1], 1e-6)) + B[:, None] * (N2[None, :, 1:] / np.maximum(sk[:, None, 1:], 1e-6))).reshape(-1, 3)); V = V.reshape(-1, 3); F = []
    for i in range(m if tutup else m - 1):
        i2 = (i + 1) % m; S_ = np.array(S); a, b, c, d = i * k + S_[:, 0], i * k + S_[:, 1], i2 * k + S_[:, 1], i2 * k + S_[:, 0]; F += [np.stack([a, b, c], 1), np.stack([a, c, d], 1)]
    F = np.vstack(F); Vs, Ns, Fs = [V], [N], [F]; o = len(V)
    if not tutup and ujung:
        tri = _ec.triangulate_float64(K, np.array([len(K)], np.uint32)).reshape(-1, 3).astype(np.int64)
        for e, sg in ((0, -1.), (m - 1, 1.)):
            W = P[e] + A[e] * (K[:, :1] * sk[e, 0]) + B[e] * (K[:, 1:] * sk[e, 1]); Vs.append(W); Ns.append(np.tile(T[e] * sg, (len(W), 1))); Fs.append(tri + o); o += len(W)
    V, N, F = np.vstack(Vs), np.vstack(Ns), np.vstack(Fs); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); bad = (fn * N[F[:, 0]]).sum(1) < 0; F[bad] = F[bad][:, ::-1]; return _arah(V, F, N)
def pipa(jalur, r, sisi=10, halus=0, tutup=False, skala=None):
    P = haluskan_jalur(jalur, halus, tutup) if halus else np.asarray(jalur, float); return sapu(P, lingkaran(r, sisi), skala=skala, tutup=tutup)

def poli_bulat(P, r, n=4):
    """Bulatkan sudut poligon (berlawanan jarum jam). r angka atau daftar per titik."""
    P = np.asarray(P, float); m = len(P); out = []
    for i in range(m):
        ri = r[i] if np.ndim(r) else r; a, b, c = P[i - 1], P[i], P[(i + 1) % m]; u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); u, v = u / lu, v / lv; ang = np.arccos(np.clip(u @ v, -1, 1)); d = min(ri / max(np.tan(ang / 2), 1e-6), lu * .49, lv * .49)
        if ri <= 0 or ang > 3.05: out.append(b); continue
        p, q = b + u * d, b + v * d
        for t in np.linspace(0, 1, n + 1): out.append((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q)
    return np.array(out)
def _luas(P): x, y = np.asarray(P, float).T; return .5 * (x * np.roll(y, -1) - np.roll(x, -1) * y).sum()
def ekstrusi(poli, tebal, r=.0, lubang=(), n=2, tajam=32, bawah=True):
    """Poligon (x, y) diekstrusi sepanjang z (-tebal/2..tebal/2) dengan bevel bulat r. lubang = daftar poligon."""
    h = tebal / 2; r = min(r, h); Vs, Ns, Fs, o = [], [], [], 0; dalam = []
    for hi, K in enumerate([poli] + list(lubang)):
        K = np.asarray(K, float); K = K if (_luas(K) > 0) == (hi == 0) else K[::-1]; T, N2, S = _pecah(K, tajam, True); S = np.array(S); e = np.roll(K, -1, 0) - K; nr = np.stack([e[:, 1], -e[:, 0]], 1); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-12); m1, m2 = np.roll(nr, 1, 0), nr; mt = (m1 + m2) / np.maximum(1 + (m1 * m2).sum(1), .35)[:, None]; dalam.append(K - mt * r)
        idx = np.array([np.argmin(((K - t) ** 2).sum(1)) for t in T]); mT = mt[idx]; baris = []
        if r > 0:
            for a in np.linspace(0, np.pi / 2, n + 1): baris.append((T - mT * r * (1 - np.sin(a)), -h + r * (1 - np.cos(a)), N2 * np.sin(a), -np.cos(a)))
            for a in np.linspace(np.pi / 2, 0, n + 1): baris.append((T - mT * r * (1 - np.sin(a)), h - r * (1 - np.cos(a)), N2 * np.sin(a), np.cos(a)))
        else: baris = [(T, -h, N2, 0.), (T, h, N2, 0.)]
        k = len(T)
        for xy, z, nn, nz in baris: Vs.append(np.column_stack([xy, np.full(k, z)])); Ns.append(np.column_stack([nn, np.full(k, nz)]))
        for i in range(len(baris) - 1): a, b, c, d = o + i * k + S[:, 0], o + i * k + S[:, 1], o + (i + 1) * k + S[:, 1], o + (i + 1) * k + S[:, 0]; Fs += [np.stack([a, b, c], 1), np.stack([a, c, d], 1)]
        o += k * len(baris)
    Q = np.vstack(dalam); tri = _ec.triangulate_float64(Q, np.cumsum([len(d) for d in dalam]).astype(np.uint32)).reshape(-1, 3).astype(np.int64)
    for z, sg in ((h, 1.), (-h, -1.)):
        if sg < 0 and not bawah: continue
        Vs.append(np.column_stack([Q, np.full(len(Q), z)])); Ns.append(np.tile((0, 0, sg), (len(Q), 1))); Fs.append(tri + o); o += len(Q)
    V, N, F = np.vstack(Vs), satuan_baris(np.vstack(Ns)), np.vstack(Fs); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); bad = (fn * N[F].sum(1)).sum(1) < 0; F[bad] = F[bad][:, ::-1]; ok = np.linalg.norm(fn, axis=1) > 1e-15; return Jala(V, F[ok], N, None)

def balok(uk, r=.002, n=2, c=(0, 0, 0), R=None):
    """Balok bersudut membulat (normal analitik)."""
    h = np.asarray(uk, float) / 2; r = min(r, h.min()); a = np.linspace(0, np.pi / 4, n + 1)[1:]; tt = np.tan(a); V, F, N, o = [], [], [], 0
    for ax in range(3):
        for sg in (-1, 1):
            b1, b2 = (ax + 1) % 3, (ax + 2) % 3; g = lambda H: np.concatenate([-(H - r) - r * tt[::-1], [-(H - r), (H - r)], (H - r) + r * tt]); A, B = np.meshgrid(g(h[b1]), g(h[b2]), indexing='ij'); X = np.zeros(A.shape + (3,)); X[..., ax] = sg * h[ax]; X[..., b1] = A; X[..., b2] = B; inti_ = np.clip(X, -(h - r), h - r); d = X - inti_; d /= np.maximum(np.linalg.norm(d, axis=-1, keepdims=True), 1e-12); P = inti_ + d * r; m = A.shape[0]; i, j = np.meshgrid(np.arange(m - 1), np.arange(m - 1), indexing='ij'); q = (i * m + j).ravel(); f = np.vstack([np.stack([q, q + m, q + m + 1], 1), np.stack([q, q + m + 1, q + 1], 1)]); f = f if sg > 0 else f[:, ::-1]; V.append(P.reshape(-1, 3)); N.append(d.reshape(-1, 3)); F.append(f + o); o += m * m
    j = Jala(np.vstack(V), np.vstack(F), np.vstack(N), None); fn = np.cross(j.V[j.F[:, 1]] - j.V[j.F[:, 0]], j.V[j.F[:, 2]] - j.V[j.F[:, 0]]); j.F = j.F[np.linalg.norm(fn, axis=1) > 1e-15]; return ubah(j, R, c)
def bola(r, c=(0, 0, 0), sisi=24, baris=13, R=None):
    """Bola/elipsoid (r angka atau 3 jari-jari)."""
    a = np.linspace(-np.pi / 2, np.pi / 2, baris); j = bubut([(np.cos(x) if abs(x) < 1.5707 else 0., np.sin(x)) for x in a], sisi, tajam=80); return ubah(j, R, c, np.asarray(r if np.ndim(r) else [r] * 3, float))
def silin(a, b, r, r2=None, bevel=.001, sisi=24, n=2):
    """Silinder/kerucut dari a ke b dengan tepi bevel."""
    a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a); r2 = r if r2 is None else r2; e = min(bevel, L / 2, max(r, 1e-6), max(r2, 1e-6)); t = np.linspace(0, np.pi / 2, n + 1); pr = [(0, 0)] + [(r - e + e * np.sin(x), e - e * np.cos(x)) for x in t] + [(r2 - e + e * np.cos(x), L - e + e * np.sin(x)) for x in t] + [(0, L)]; return bubut(pr, sisi, a, b - a, tajam=60 if n > 1 else 30)
def dari_medan(M, res, segitiga, lo=None, hi=None, rapikan=2, h=None, detail=False, tajam=None):
    V, F = jala_medan(M, res, lo, hi, detail=detail); V, F = kurangi(V, F, segitiga); V = tempel(V, M, rapikan, detail=detail, maks=res) if rapikan else V; F = arah_luar(V, F, M); j = Jala(V, F, M.normal(V, h or res * .35, detail=detail), None); j.medan = M; return j

# ---------------------------------------------------------------- bentuk SDF tambahan
@njit(cache=True, fastmath=True, parallel=True)
def _poli_d(X, Y, P):
    n = len(X); m = len(P); o = np.empty(n)
    for q in prange(n):
        x, y = X[q], Y[q]; d = 1e18; s = 1.; j = m - 1
        for i in range(m):
            ex, ey = P[j, 0] - P[i, 0], P[j, 1] - P[i, 1]; wx, wy = x - P[i, 0], y - P[i, 1]; t = (wx * ex + wy * ey) / max(ex * ex + ey * ey, 1e-18); t = 0. if t < 0 else (1. if t > 1 else t); bx, by = wx - ex * t, wy - ey * t; d = min(d, bx * bx + by * by); c1, c2, c3 = y >= P[i, 1], y < P[j, 1], ex * wy > ey * wx
            if (c1 and c2 and c3) or (not c1 and not c2 and not c3): s = -s
            j = i
        o[q] = s * np.sqrt(d)
    return o
def d_poli(X, Y, P): return _poli_d(np.ascontiguousarray(X, float), np.ascontiguousarray(Y, float), np.ascontiguousarray(P, float))
def prisma(P, a, b, r=.0, sumbu='z', R=None, c=(0, 0, 0)):
    """SDF ekstrusi poligon P (u, v) dari a ke b sepanjang sumbu: 'z' (u=x, v=y), 'x' (u=z, v=y), 'y' (u=x, v=z). r = bulatan tepi."""
    P = np.asarray(P, float); iu, iv, iw = {'z': (0, 1, 2), 'x': (2, 1, 0), 'y': (0, 2, 1)}[sumbu]; c = np.asarray(c, float); R = np.eye(3) if R is None else np.asarray(R, float); lo, hi = np.zeros(3), np.zeros(3); lo[iu], hi[iu] = P[:, 0].min(), P[:, 0].max(); lo[iv], hi[iv] = P[:, 1].min(), P[:, 1].max(); lo[iw], hi[iw] = min(a, b), max(a, b); m, h = (a + b) / 2, abs(b - a) / 2
    def fn(X): Q = (X - c) @ R; d = d_poli(Q[:, iu], Q[:, iv], P) + r; w = np.abs(Q[:, iw] - m) - h + r; return np.minimum(np.maximum(d, w), 0) + np.hypot(np.maximum(d, 0), np.maximum(w, 0)) - r
    e = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ R.T + c; return bebas(fn, e.min(0) - .002, e.max(0) + .002)

# ---------------------------------------------------------------- bahan prosedural: cat(P, N, px, info)
def _hias(c, k, l, P, N, px, info, motif):
    for m in motif:
        d = m[0](P, info) if m[0].__code__.co_argcount - len(m[0].__defaults__ or ()) < 3 else m[0](P, info, N); a = d if len(m) > 4 and m[4] == 'alfa' else topeng(d, px, 1.5); w = m[1](P, info) if callable(m[1]) else (lin(m[1]) if isinstance(m[1], str) else m[1]); c = campur(c, w, a)
        if len(m) > 2 and m[2] is not None: k = campur(k, m[2], a)
        if len(m) > 3 and m[3] is not None: l = campur(l, m[3], a)
    return c, k, l
def polos(warna, kasar=.5, logam_=0., bintik=.04, skala=.02, motif=(), kotor=0., relief=None):
    """Permukaan bercat/plastik: warna rata dengan sedikit variasi. kotor = debu di celah (dari AO)."""
    w = lin(warna) if isinstance(warna, str) else np.asarray(warna)
    def f(P, N, px, info):
        n = len(P); v = fbm(P / skala, 3, 3); c = np.tile(w, (n, 1)) * (1 + bintik * v)[:, None]; k = np.full(n, kasar) + .06 * v; l = np.full(n, float(logam_)); c, k, l = _hias(c, k, l, P, N, px, info, motif)
        if kotor: a = kotor * np.clip((.92 - info['ao']) * 1.6 + .25 * fbm(P / (skala * .6), 3, 8), 0, 1); c = campur(c, lin('#5b4c3c') * .8, a * .8); k = campur(k, .9, a)
        r = dict(warna=c, kasar=np.clip(k, .05, 1), logam=l)
        if relief: r['tinggi'] = relief
        return r
    return f
def logam(warna='#9aa1a8', kasar=.32, gores=.10, arah=None, motif=(), kotor=.0):
    """Logam: goresan searah (arah = indeks sumbu goresan) dan bercak halus."""
    w = lin(warna) if isinstance(warna, str) else np.asarray(warna)
    def f(P, N, px, info):
        n = len(P); v = fbm(P / .03, 3, 5); g = np.zeros(n)
        if arah is not None: s = np.full(3, .0016); s[arah] = .09; g = derau(P / s, 9)
        c = np.tile(w, (n, 1)) * (1 + .05 * v + .06 * g)[:, None]; k = kasar + .08 * v + gores * g; l = np.ones(n); c, k, l = _hias(c, k, l, P, N, px, info, motif)
        if kotor: a = kotor * np.clip((.9 - info['ao']) * 1.8 + .3 * v, 0, 1); c = campur(c, lin('#3a2c22'), a); k = campur(k, .85, a); l = l * (1 - .8 * a)
        return dict(warna=c, kasar=np.clip(k, .08, 1), logam=np.clip(l, 0, 1))
    return f
def kayu(warna='#a8743c', gelap=None, arah=1, skala=1., kasar=.55, pusat=(.0, .35), relief=1., motif=(), urat=1.):
    """Kayu: cincin tahun memanjang + pori. arah = sumbu serat. pusat = letak inti kayu (m) pada dua sumbu lain."""
    w = lin(warna); g = lin(gelap) if gelap else w * (.48, .40, .34); a, b = [i for i in range(3) if i != arah]
    def urat_(P): Q = P / skala; q = np.stack([Q[:, a], Q[:, b]], 1); r = np.hypot(q[:, 0] + pusat[0] + .010 * derau(np.stack([Q[:, a] * 9, Q[:, b] * 9, Q[:, arah] * 1.6], 1), 2), q[:, 1] + pusat[1] + .012 * derau(np.stack([Q[:, a] * 7, Q[:, b] * 7, Q[:, arah] * 1.2], 1), 7)); return r
    def f(P, N, px, info):
        n = len(P); r = urat_(P); t = (r / .0075) % 1.; lg = np.clip(t * 1.25, 0, 1) ** 2.2 * np.clip((1 - t) * 7, 0, 1); s = np.zeros((n, 3)); s[:, 0] = P[:, a] / (.0010 * skala); s[:, 1] = P[:, b] / (.0010 * skala); s[:, 2] = P[:, arah] / (.022 * skala); p = np.clip(derau(s, 13) * 1.6 - .55, 0, 1); v = fbm(P / (.08 * skala), 3, 4); c = campur(np.tile(w, (n, 1)) * (1 + .10 * v)[:, None], g, np.clip(.62 * lg * urat + .45 * p, 0, .9)); k = np.full(n, kasar) + .10 * p + .05 * v; l = np.zeros(n); c, k, l = _hias(c, k, l, P, N, px, info, motif); return dict(warna=c, kasar=np.clip(k, .15, 1), logam=l, tinggi=tg if relief else None)
    def tg(P): s = np.zeros((len(P), 3)); s[:, 0] = P[:, a] / (.0010 * skala); s[:, 1] = P[:, b] / (.0010 * skala); s[:, 2] = P[:, arah] / (.022 * skala); return -.00012 * relief * skala * np.clip(derau(s, 13) * 1.6 - .55, 0, 1)
    return f
def bambu(warna='#c9a65c', ruas=.11, arah=1, geser=0., kasar=.42):
    w = lin(warna)
    def f(P, N, px, info): n = len(P); u = (P[:, arah] + geser) / ruas; d = np.abs(u - np.round(u)) * ruas; s = P / .0011; s[:, arah] = P[:, arah] / .05; g = derau(s, 4); c = np.tile(w, (n, 1)) * (1 + .10 * g + .12 * fbm(P / .05, 3, 6))[:, None]; c = campur(c, w * (.45, .38, .30), .75 * np.exp(-(d / .0016) ** 2)); c = campur(c, lin('#e9d9a6'), .35 * np.exp(-((d - .004) / .003) ** 2)); return dict(warna=c, kasar=np.full(n, kasar) + .08 * g, logam=np.zeros(n))
    return f
def karet(warna='#1c1c1e', kasar=.86, motif=(), relief=None): return polos(warna, kasar, 0., .10, .012, motif, relief=relief)
def kulit(warna='#6b3f22', kasar=.5, motif=(), jahit=()):
    """Kulit samak: pori dan kerut halus."""
    w = lin(warna)
    def f(P, N, px, info):
        n = len(P); v = fbm(P / .02, 4, 2); c = np.tile(w, (n, 1)) * (1 + .22 * v)[:, None]; k = np.full(n, kasar) + .12 * v; l = np.zeros(n); c, k, l = _hias(c, k, l, P, N, px, info, motif)
        for q in jahit: d = q(P, info); d, t = d if isinstance(d, tuple) else (d, P.sum(1)); a = np.exp(-(d / (.0008 + px * .5)) ** 2) * np.clip(np.sin(t * 2 * np.pi / .0055) * 2 + .7, 0, 1); c = campur(c, np.clip(w * 2.6 + .12, 0, 1), .8 * a)
        return dict(warna=c, kasar=np.clip(k, .2, 1), logam=l, tinggi=lambda P: .00022 * (bukit(P / .0035, 2, 6) - .5))
    return f
def kertas(warna='#f4f0e4', kasar=.9, motif=(), garis=None):
    w = lin(warna)
    def f(P, N, px, info): n = len(P); c = np.tile(w, (n, 1)) * (1 + .04 * fbm(P / .01, 3, 5))[:, None]; k = np.full(n, kasar); l = np.zeros(n); c, k, l = _hias(c, k, l, P, N, px, info, motif); return dict(warna=c, kasar=k, logam=l)
    return f
def halaman(warna='#efe8d6', arah=1, jarak=.0009):
    """Sisi tumpukan kertas (garis halaman)."""
    w = lin(warna)
    def f(P, N, px, info): n = len(P); g = derau(np.stack([P[:, arah] / jarak, P[:, arah] * 0, P[:, (arah + 1) % 3] / .05], 1), 3); return dict(warna=np.tile(w, (n, 1)) * (1 + .16 * g - .08)[:, None], kasar=np.full(n, .92), logam=np.zeros(n))
    return f

def cap(gambar, u, v, bawah_kiri, ukuran, dua=False):
    """Pola gambar PIL ('L') ditempel pada bidang (sumbu u, v) -> fungsi alfa untuk motif 'alfa'."""
    A = np.asarray(gambar, float) / 255.; h, w = A.shape[:2]; u, v, o = np.asarray(u, float), np.asarray(v, float), np.asarray(bawah_kiri, float)
    def f(P, info): Q = P - o; x = (Q @ u) / ukuran[0] * w - .5; y = (1 - (Q @ v) / ukuran[1]) * h - .5; m = (x >= 0) & (x < w - 1.001) & (y >= 0) & (y < h - 1.001); x, y = np.clip(x, 0, w - 1.01), np.clip(y, 0, h - 1.01); i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; return m * ((A[j, i] * (1 - a) + A[j, i + 1] * a) * (1 - b) + (A[j + 1, i] * (1 - a) + A[j + 1, i + 1] * a) * b)
    return f
def tulisan(teks, tinggi=64, tebal=True, font=None):
    f = ImageFont.truetype(font or '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if tebal else ''), tinggi); x0, y0, x1, y1 = f.getbbox(teks); im = Image.new('L', (x1 - x0 + 8, y1 - y0 + 8), 0); ImageDraw.Draw(im).text((4 - x0, 4 - y0), teks, fill=255, font=f); return im

# ---------------------------------------------------------------- rakitan
class Benda:
    def __init__(s, nama='benda'): s.nama, s.L, s.jala, s.bening = nama, [], [], []; s.kol = []
    def tambah(s, j, cat, tulang=None, kepadatan=1., tinggi=None, uv=None, buka=None, bayang=True):
        """j = Jala atau daftar Jala. bayang=False = bagian bergerak yang tidak menggelapkan (AO) bagian lain. tulang = nama tulang (untuk benda berangka) atau fungsi bobot(V) -> (n, tulang)."""
        for q in (j if isinstance(j, (list, tuple)) else [j]): s.L.append(dict(j=q, cat=cat, tulang=tulang, kp=kepadatan, tinggi=tinggi, uv=uv, medan=getattr(q, 'medan', None), buka=buka, bayang=bayang))
        return s
    def kaca(s, j, warna='#dfeef5', tembus=.22, kasar=.05, tulang=None, nama='kaca', dua_sisi=True, logam=0.):
        b = Bahan(nama, warna, kasar, logam, tembus=tembus, dua_sisi=dua_sisi)
        for q in (j if isinstance(j, (list, tuple)) else [j]): k = Jala(q.V, q.F, q.N, b); k.tulang = tulang; s.bening.append(k)
        return s
    def nyala(s, j, warna, pancar, tulang=None, kasar=.4):
        b = Bahan('nyala_%d' % len(s.bening), warna, kasar, 0., pancar=pancar); k = Jala(j.V, j.F, j.N, b); k.tulang = tulang; s.bening.append(k); return s
    def rakit(s, ukuran=512, ukuran_normal=None, rangka=None, q=84, ukuran_orm=None, alas=None, tambahan_ao=(), dua_sisi=False, jarak=4, ao_kuat=.55):
        """Panggang semua bagian ke satu atlas. rangka: Rangka bila bagian punya tulang."""
        A = Atlas(ukuran, jarak); grup = {}
        for b in s.L: A.bagian(b['j'], b['cat'], medan=b['medan'], tinggi=b['tinggi'], kepadatan=b['kp'], uv=b['uv'], buka=b['buka'], info=dict(tulang=b['tulang']), tutup=b.get('bayang', True))
        A.kemas(); js, bh = A.panggang(s.nama, q=q, ukuran_normal=ukuran_normal or ukuran, ukuran_orm=ukuran_orm or max(256, ukuran // 2), alas=alas, tambahan_ao=tambahan_ao, ao_kuat=ao_kuat, ao_teksel=min(512, ukuran // 2)); bh.dua_sisi = dua_sisi; s.atlas, s.bahan = A, bh
        if rangka is not None:
            for j, b in zip(js + s.bening, [x['tulang'] for x in s.L] + [x.tulang for x in s.bening]):
                if isinstance(b, str) and b == '*': continue
                if callable(b): j.J, j.W = empat(b(j.V))
                else: j.kaku(rangka.idx[b or rangka.nama[0]])
        s.jala = js + s.bening; return s
    def pasang(s, o, tulang, R=None, c=(0, 0, 0), k=None):
        """Tempelkan hasil rakitan ke orang o pada tulang (R, c = letak pada pose ikat)."""
        R = np.eye(3) if R is None else R; k = o.mm * 1000 if k is None else k
        for j in s.jala: o.jala.append(Jala(np.asarray(c) + (j.V * k) @ R.T, j.F, j.N @ R.T, j.bahan, j.UV, C=j.C).kaku(o.r.idx[tulang]))
        return s
