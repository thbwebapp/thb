"""medan.py v3.0 - medan jarak (SDF) cepat dengan numba: bentuk dasar, medan kisi dari jala, leburan halus, marching cubes jarang,
pengurangan segitiga, pemotongan tepi (keliman), dan pemindahan bobot kulit."""
import numpy as np, numba as nb
from numba import njit, prange
from skimage import measure
import pyfqmr
from scipy.spatial import cKDTree
from inti import *

# ---------------------------------------------------------------- derau (noise)
@njit(cache=True, fastmath=True)
def _acak(i, j, k, s):
    h = (i * 374761393 + j * 668265263 + k * 2147483647 + s * 1274126177) & 0xffffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff
    return ((h ^ (h >> 16)) & 0xffffff) / 16777216.0
@njit(cache=True, fastmath=True, parallel=True)
def derau(P, seed=0):
    """Derau nilai halus 3D, keluaran -1..1. P sudah diskalakan (1 satuan = 1 sel)."""
    n = len(P); o = np.empty(n)
    for q in prange(n):
        x, y, z = P[q, 0], P[q, 1], P[q, 2]; i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); fx, fy, fz = x - i, y - j, z - k
        u, v, w = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10), fz * fz * fz * (fz * (fz * 6 - 15) + 10); s = 0.0
        for a in range(2):
            for b in range(2):
                for c in range(2): s += _acak(i + a, j + b, k + c, seed) * (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w)
        o[q] = 2 * s - 1
    return o
def fbm(P, okt=4, seed=0, lak=2.03, gain=.5):
    s = np.zeros(len(P)); a = 1.; t = 0.
    for i in range(okt): s += a * derau(P * lak ** i, seed + 17 * i); t += a; a *= gain
    return s / t
def bukit(P, okt=3, seed=0):
    """Derau berpunggung (garis-garis lipatan/serat), 0..1."""
    s = np.zeros(len(P)); a = 1.; t = 0.
    for i in range(okt): s += a * (1 - np.abs(derau(P * 2.1 ** i, seed + 31 * i))) ** 2; t += a; a *= .5
    return s / t

# ---------------------------------------------------------------- bentuk
KAPSUL, ELIPS, KOTAK, SILINDER, TORUS, KISI, PY = range(7)
class Bentuk:
    def __init__(s, jenis, par, lo, hi, fn=None, kisi=None): s.jenis, s.par, s.lo, s.hi, s.fn, s.kisi = jenis, np.asarray(par, float), np.asarray(lo, float), np.asarray(hi, float), fn, kisi
    def d(s, P): return Medan().tambah(s)(np.asarray(P, float))
def kapsul(a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = np.asarray(a, float), np.asarray(b, float)
    if np.linalg.norm(b - a) < 1e-6: b = a + (0, 1e-5, 0)
    r = max(ra, rb); return Bentuk(KAPSUL, [*a, *b, ra, rb], np.minimum(a, b) - r, np.maximum(a, b) + r)
def elips(c, r, R=None):
    c = np.asarray(c, float); r = np.asarray(r if np.ndim(r) else [r] * 3, float); R = np.eye(3) if R is None else np.asarray(R, float); e = np.sqrt(((R * r) ** 2).sum(1)); return Bentuk(ELIPS, [*c, *r, *R.T.reshape(-1)], c - e, c + e)
def kotak(c, uk, rad=.01, R=None):
    c = np.asarray(c, float); h = np.asarray(uk, float) / 2; R = np.eye(3) if R is None else np.asarray(R, float); e = np.abs(R) @ h; return Bentuk(KOTAK, [*c, *h, *R.T.reshape(-1), min(rad, h.min())], c - e, c + e)
def silinder(a, b, r, rad=.003):
    a, b = np.asarray(a, float), np.asarray(b, float); u = satuan(b - a); e = r * np.sqrt(np.maximum(1 - u * u, 0)); return Bentuk(SILINDER, [*a, *b, r, min(rad, r, np.linalg.norm(b - a) / 2)], np.minimum(a, b) - e, np.maximum(a, b) + e)
def torus(c, Rb, rk, sumbu_=(0, 1, 0)):
    c = np.asarray(c, float); u = satuan(sumbu_); e = Rb * np.sqrt(np.maximum(1 - u * u, 0)) + rk; return Bentuk(TORUS, [*c, *u, Rb, rk], c - e, c + e)
def bebas(fn, lo, hi): return Bentuk(PY, [], lo, hi, fn=fn)
def rantai(titik, jari):
    """Daftar kapsul meruncing mengikuti jalur titik."""
    return [kapsul(titik[i], titik[i + 1], jari[i], jari[i + 1]) for i in range(len(titik) - 1)]

@njit(cache=True, fastmath=True)
def _satu(j, p, x, y, z):
    if j == 0:                                                   # kerucut bulat
        bax, bay, baz = p[3] - p[0], p[4] - p[1], p[5] - p[2]; r1, r2 = p[6], p[7]; l2 = bax * bax + bay * bay + baz * baz; rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1. / l2
        pax, pay, paz = x - p[0], y - p[1], z - p[2]; yy = pax * bax + pay * bay + paz * baz; zz = yy - l2
        qx, qy, qz = pax * l2 - bax * yy, pay * l2 - bay * yy, paz * l2 - baz * yy; x2 = qx * qx + qy * qy + qz * qz; y2 = yy * yy * l2; z2 = zz * zz * l2; sg = 1. if rr > 0 else (-1. if rr < 0 else 0.); k = sg * rr * rr * x2
        sz = 1. if zz > 0 else (-1. if zz < 0 else 0.); sy = 1. if yy > 0 else (-1. if yy < 0 else 0.)
        if sz * a2 * z2 > k: return np.sqrt(x2 + z2) * il2 - r2
        if sy * a2 * y2 < k: return np.sqrt(x2 + y2) * il2 - r1
        return (np.sqrt(max(x2 * a2 * il2, 0.)) + yy * rr) * il2 - r1
    if j == 1:                                                   # elipsoid
        dx, dy, dz = x - p[0], y - p[1], z - p[2]; qx = dx * p[6] + dy * p[7] + dz * p[8]; qy = dx * p[9] + dy * p[10] + dz * p[11]; qz = dx * p[12] + dy * p[13] + dz * p[14]
        a, b, c = qx / p[3], qy / p[4], qz / p[5]; k0 = np.sqrt(a * a + b * b + c * c); a /= p[3]; b /= p[4]; c /= p[5]; k1 = np.sqrt(a * a + b * b + c * c)
        return k0 * (k0 - 1.) / k1 if k1 > 1e-9 else -min(p[3], p[4], p[5])
    if j == 2:                                                   # balok membulat
        dx, dy, dz = x - p[0], y - p[1], z - p[2]; r = p[15]; qx = abs(dx * p[6] + dy * p[7] + dz * p[8]) - p[3] + r; qy = abs(dx * p[9] + dy * p[10] + dz * p[11]) - p[4] + r; qz = abs(dx * p[12] + dy * p[13] + dz * p[14]) - p[5] + r
        return np.sqrt(max(qx, 0.) ** 2 + max(qy, 0.) ** 2 + max(qz, 0.) ** 2) + min(max(qx, max(qy, qz)), 0.) - r
    if j == 3:                                                   # silinder bertepi bulat
        ux, uy, uz = p[3] - p[0], p[4] - p[1], p[5] - p[2]; L = np.sqrt(ux * ux + uy * uy + uz * uz); ux /= L; uy /= L; uz /= L; pax, pay, paz = x - p[0], y - p[1], z - p[2]; h = pax * ux + pay * uy + paz * uz
        a = np.sqrt(max((pax - h * ux) ** 2 + (pay - h * uy) ** 2 + (paz - h * uz) ** 2, 0.)) - (p[6] - p[7]); b = abs(h - L / 2) - (L / 2 - p[7]); return np.sqrt(max(a, 0.) ** 2 + max(b, 0.) ** 2) + min(max(a, b), 0.) - p[7]
    if j == 4:                                                   # torus
        dx, dy, dz = x - p[0], y - p[1], z - p[2]; h = dx * p[3] + dy * p[4] + dz * p[5]; q = np.sqrt(max(dx * dx + dy * dy + dz * dz - h * h, 0.)) - p[6]; return np.sqrt(q * q + h * h) - p[7]
    return 1e9
@njit(cache=True, fastmath=True)
def _tri(G, o, h, x, y, z):
    """Interpolasi trilinear kisi G (asal o, langkah h); di luar kisi = nilai tepi + jarak."""
    n0, n1, n2 = G.shape; fx, fy, fz = (x - o[0]) / h, (y - o[1]) / h, (z - o[2]) / h; e = 0.
    if fx < 0: e += fx * fx; fx = 0.
    elif fx > n0 - 1.001: e += (fx - n0 + 1.001) ** 2; fx = n0 - 1.001
    if fy < 0: e += fy * fy; fy = 0.
    elif fy > n1 - 1.001: e += (fy - n1 + 1.001) ** 2; fy = n1 - 1.001
    if fz < 0: e += fz * fz; fz = 0.
    elif fz > n2 - 1.001: e += (fz - n2 + 1.001) ** 2; fz = n2 - 1.001
    i, j, k = int(fx), int(fy), int(fz); u, v, w = fx - i, fy - j, fz - k
    c = ((G[i, j, k] * (1 - w) + G[i, j, k + 1] * w) * (1 - v) + (G[i, j + 1, k] * (1 - w) + G[i, j + 1, k + 1] * w) * v) * (1 - u) + ((G[i + 1, j, k] * (1 - w) + G[i + 1, j, k + 1] * w) * (1 - v) + (G[i + 1, j + 1, k] * (1 - w) + G[i + 1, j + 1, k + 1] * w) * v) * u
    return c + np.sqrt(e) * h
@njit(cache=True, fastmath=True, parallel=True)
def _nilai(P, jen, par, lo, hi, op, kk, ext, ie, pr, mau):
    """op: 0 gabung, 1 kurangi, 2 iris. Mengembalikan jarak dan indeks bentuk pemilik warna."""
    n = len(P); m = len(jen); out = np.empty(n); own = np.zeros(n, np.int32)
    for q in prange(n):
        x, y, z = P[q, 0], P[q, 1], P[q, 2]; u = 1e9; best = 1e9; bi = 0
        for i in range(m):
            a = max(lo[i, 0] - x, 0., x - hi[i, 0]); b = max(lo[i, 1] - y, 0., y - hi[i, 1]); c = max(lo[i, 2] - z, 0., z - hi[i, 2]); box2 = a * a + b * b + c * c; k = kk[i]
            if op[i] == 0:
                lim = u + k
                if mau: lim = max(lim, best + pr[i])
                if lim > 0 and box2 > lim * lim: continue
                if lim <= 0 and box2 > 0: continue
            elif op[i] == 1:
                t = k - u
                if t <= 0: 
                    if box2 > 0: continue
                elif box2 > t * t: continue
            d = ext[ie[i], q] if jen[i] >= 5 else _satu(jen[i], par[i], x, y, z)
            if op[i] == 0:
                if u > 1e8: u = d
                elif k <= 0: u = min(u, d)
                else:
                    h = .5 + .5 * (d - u) / k; h = 0. if h < 0 else (1. if h > 1 else h); u = d * (1 - h) + u * h - k * h * (1 - h)
                if d - pr[i] < best: best = d - pr[i]; bi = i
            else:
                if op[i] == 1: d = -d
                if k <= 0: u = max(u, d)
                else:
                    h = .5 - .5 * (d - u) / k; h = 0. if h < 0 else (1. if h > 1 else h); u = d * (1 - h) + u * h + k * h * (1 - h)
        out[q] = u; own[q] = bi
    return out, own
@njit(cache=True, fastmath=True, parallel=True)
def _kisi(P, G, o, h):
    out = np.empty(len(P))
    for q in prange(len(P)): out[q] = _tri(G, o, h, P[q, 0], P[q, 1], P[q, 2])
    return out

class Medan:
    """Gabungan bentuk berurutan. m(P) -> jarak. m.geser(fn) menambah perpindahan permukaan (lipatan, serat) dalam meter."""
    def __init__(s): s.L = []; s.geseran = []; s._c = None
    def _add(s, b, op, k, tag, pr): s.L.append((b, op, k, tag, pr)); s._c = None; return s
    def tambah(s, b, k=0., tag=None, pr=0.):
        for x in (b if isinstance(b, (list, tuple)) else [b]): s._add(x, 0, k, tag, pr)
        return s
    def kurang(s, b, k=0.):
        for x in (b if isinstance(b, (list, tuple)) else [b]): s._add(x, 1, k, None, 0.)
        return s
    def iris(s, b, k=0.): return s._add(b, 2, k, None, 0.)
    def geser(s, fn): s.geseran.append(fn); return s
    def _siap(s):
        if s._c is None:
            n = len(s.L); par = np.zeros((n, 16)); jen = np.zeros(n, np.int64); lo = np.zeros((n, 3)); hi = np.zeros((n, 3)); op = np.zeros(n, np.int64); kk = np.zeros(n); ie = np.zeros(n, np.int64); pr = np.zeros(n); ex = []
            for i, (b, o, k, _, p) in enumerate(s.L):
                jen[i] = b.jenis; par[i, :len(b.par)] = b.par; lo[i], hi[i], op[i], kk[i], pr[i] = b.lo, b.hi, o, k, p
                if b.jenis >= 5: ie[i] = len(ex); ex.append((b, k if o != 2 else 1e9))
            s._c = (jen, par, lo, hi, op, kk, ie, pr, ex)
        return s._c
    def nilai(s, P, pemilik=False, detail=True):
        P = np.ascontiguousarray(P, float); jen, par, lo, hi, op, kk, ie, pr, ex = s._siap(); E = np.full((max(1, len(ex)), len(P)), 1e6)
        for i, (b, k) in enumerate(ex):
            m = np.all((P > b.lo - max(k, .05) - .05) & (P < b.hi + max(k, .05) + .05), 1) if k < 1e8 else np.ones(len(P), bool)
            if m.any(): E[i, m] = _kisi(P[m], *b.kisi) if b.jenis == KISI else b.fn(P[m])
        d, w = _nilai(P, jen, par, lo, hi, op, kk, E, ie, pr, pemilik)
        if detail:
            for g in s.geseran: d = d - g(P)
        return (d, w) if pemilik else d
    def __call__(s, P): return s.nilai(P)
    def normal(s, P, h=5e-4, detail=True):
        """Normal medan; relief geseran dihitung sebagai kemiringan pada bidang singgung (hemat)."""
        k = np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1.]]); g = np.zeros_like(P, dtype=float)
        for e in k: g += e * s.nilai(P + e * h, detail=False)[:, None]
        N = g / np.maximum(np.linalg.norm(g, axis=1), 1e-12)[:, None]
        if not detail or not s.geseran: return N
        a = np.where(np.abs(N[:, :1]) < .8, [[1., 0, 0]], [[0., 1, 0]]); a = np.cross(N, a); a /= np.maximum(np.linalg.norm(a, axis=1), 1e-12)[:, None]; b = np.cross(N, a); f = lambda X: sum(q(X) for q in s.geseran); h0 = f(P); N = N - a * np.clip((f(P + a * h) - h0) / h, -2, 2)[:, None] - b * np.clip((f(P + b * h) - h0) / h, -2, 2)[:, None]
        return N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]
    def kotak(s):
        a = [b for b, o, *_ in s.L if o == 0]; return np.min([b.lo for b in a], 0), np.max([b.hi for b in a], 0)
    def tag(s, i): return s.L[i][3]

# ---------------------------------------------------------------- medan kisi dari jala segitiga (jarak bertanda)
@njit(cache=True, fastmath=True)
def _titik_segitiga(px, py, pz, a, b, c):
    """Titik terdekat pada segitiga: (jarak2, u, v, w, bagian)."""
    ab0, ab1, ab2 = b[0] - a[0], b[1] - a[1], b[2] - a[2]; ac0, ac1, ac2 = c[0] - a[0], c[1] - a[1], c[2] - a[2]; ap0, ap1, ap2 = px - a[0], py - a[1], pz - a[2]
    d1 = ab0 * ap0 + ab1 * ap1 + ab2 * ap2; d2 = ac0 * ap0 + ac1 * ap1 + ac2 * ap2
    if d1 <= 0 and d2 <= 0: u, v, w = 1., 0., 0.
    else:
        bp0, bp1, bp2 = px - b[0], py - b[1], pz - b[2]; d3 = ab0 * bp0 + ab1 * bp1 + ab2 * bp2; d4 = ac0 * bp0 + ac1 * bp1 + ac2 * bp2
        if d3 >= 0 and d4 <= d3: u, v, w = 0., 1., 0.
        else:
            vc = d1 * d4 - d3 * d2
            if vc <= 0 and d1 >= 0 and d3 <= 0: t = d1 / (d1 - d3); u, v, w = 1 - t, t, 0.
            else:
                cp0, cp1, cp2 = px - c[0], py - c[1], pz - c[2]; d5 = ab0 * cp0 + ab1 * cp1 + ab2 * cp2; d6 = ac0 * cp0 + ac1 * cp1 + ac2 * cp2
                if d6 >= 0 and d5 <= d6: u, v, w = 0., 0., 1.
                else:
                    vb = d5 * d2 - d1 * d6
                    if vb <= 0 and d2 >= 0 and d6 <= 0: t = d2 / (d2 - d6); u, v, w = 1 - t, 0., t
                    else:
                        va = d3 * d6 - d5 * d4
                        if va <= 0 and (d4 - d3) >= 0 and (d5 - d6) >= 0: t = (d4 - d3) / ((d4 - d3) + (d5 - d6)); u, v, w = 0., 1 - t, t
                        else: den = 1. / (va + vb + vc); v = vb * den; w = vc * den; u = 1 - v - w
    qx = a[0] * u + b[0] * v + c[0] * w - px; qy = a[1] * u + b[1] * v + c[1] * w - py; qz = a[2] * u + b[2] * v + c[2] * w - pz; return qx * qx + qy * qy + qz * qz, u, v, w
@njit(cache=True, fastmath=True)
def _sebar(V, F, VN, o, h, n0, n1, n2, pita):
    D = np.full((n0, n1, n2), np.float32(1e9)); S = np.ones((n0, n1, n2), np.int8)
    for t in range(len(F)):
        a, b, c = V[F[t, 0]], V[F[t, 1]], V[F[t, 2]]; na, nb_, nc = VN[F[t, 0]], VN[F[t, 1]], VN[F[t, 2]]
        i0 = max(0, int((min(a[0], b[0], c[0]) - pita - o[0]) / h)); i1 = min(n0 - 1, int((max(a[0], b[0], c[0]) + pita - o[0]) / h) + 1); j0 = max(0, int((min(a[1], b[1], c[1]) - pita - o[1]) / h)); j1 = min(n1 - 1, int((max(a[1], b[1], c[1]) + pita - o[1]) / h) + 1)
        k0 = max(0, int((min(a[2], b[2], c[2]) - pita - o[2]) / h)); k1 = min(n2 - 1, int((max(a[2], b[2], c[2]) + pita - o[2]) / h) + 1)
        for i in range(i0, i1 + 1):
            for j in range(j0, j1 + 1):
                for k in range(k0, k1 + 1):
                    x, y, z = o[0] + i * h, o[1] + j * h, o[2] + k * h; d2, u, v, w = _titik_segitiga(x, y, z, a, b, c)
                    if d2 < D[i, j, k]:
                        D[i, j, k] = d2; qx = a[0] * u + b[0] * v + c[0] * w; qy = a[1] * u + b[1] * v + c[1] * w; qz = a[2] * u + b[2] * v + c[2] * w
                        nx = na[0] * u + nb_[0] * v + nc[0] * w; ny = na[1] * u + nb_[1] * v + nc[1] * w; nz = na[2] * u + nb_[2] * v + nc[2] * w; S[i, j, k] = 1 if (x - qx) * nx + (y - qy) * ny + (z - qz) * nz >= 0 else -1
    return np.sqrt(D), S
def medan_jala(V, F, h=.005, pita=.03, tepi=.05, halus=0.):
    """Jala segitiga (menghadap keluar) -> Bentuk kisi jarak bertanda. halus = sigma pelembutan (m)."""
    from scipy import ndimage as nd
    V = np.asarray(V, float); F = np.asarray(F, np.int64); o = V.min(0) - tepi; n = np.ceil((V.max(0) + tepi - o) / h).astype(int) + 1; D, S = _sebar(V, F, normal_jala(V, F), o, h, *n, pita)
    # tanda: di dekat permukaan dari normal, selebihnya dari keterhubungan dengan tepi kisi (tahan terhadap sudut tajam)
    rapat = D < 1.9 * h; lab, nl = nd.label(~rapat); luar = np.unique(np.concatenate([lab[0].ravel(), lab[-1].ravel(), lab[:, 0].ravel(), lab[:, -1].ravel(), lab[:, :, 0].ravel(), lab[:, :, -1].ravel()])); luar = luar[luar > 0]
    S = np.where(rapat, S, np.where(np.isin(lab, luar), 1, -1)); G = np.minimum(D, pita) * S
    G = G.astype(np.float64)
    if halus > 0: G = nd.gaussian_filter(G, halus / h)
    return Bentuk(KISI, [], o, o + (n - 1) * h, kisi=(np.ascontiguousarray(G), o, h))

# ---------------------------------------------------------------- jala dari medan
def jala_medan(m, res=.005, lo=None, hi=None, blok=6, luas=1.6, detail=True):
    """Marching cubes jarang: medan hanya dihitung rapat di sekitar permukaan."""
    a, b = m.kotak(); lo = (a if lo is None else np.maximum(a, lo)) - 3 * res; hi = (b if hi is None else np.minimum(b, hi)) + 3 * res
    n = (np.ceil((hi - lo) / (res * blok)).astype(int) + 1) * blok + 1; nc = (n - 1) // blok; H = res * blok
    cx = [lo[i] + (np.arange(nc[i]) + .5) * H for i in range(3)]; C = np.stack(np.meshgrid(*cx, indexing='ij'), -1).reshape(-1, 3); d = m.nilai(C, detail=False).reshape(nc)
    aktif = np.abs(d) < H * .87 * luas; vol = np.repeat(np.repeat(np.repeat(np.where(d > 0, H, -H).astype(np.float32), blok, 0), blok, 1), blok, 2); vol = np.pad(vol, ((0, 1),) * 3, mode='edge')
    node = np.zeros(n, bool); A = np.argwhere(aktif)
    for i, j, k in A: node[i * blok:(i + 1) * blok + 1, j * blok:(j + 1) * blok + 1, k * blok:(k + 1) * blok + 1] = True
    I = np.argwhere(node); vol[node] = m.nilai(lo + I * res, detail=detail)
    V, F, _, _ = measure.marching_cubes(vol, 0., spacing=(res,) * 3, mask=None); return V + lo, F[:, ::-1].astype(np.int64)

def arah_luar(V, F, m):
    """Pastikan segitiga menghadap keluar (searah gradien medan)."""
    if len(F) == 0: return F
    i = np.random.default_rng(0).choice(len(F), min(400, len(F)), replace=False); f = F[i]; fn = np.cross(V[f[:, 1]] - V[f[:, 0]], V[f[:, 2]] - V[f[:, 0]]); N = m.normal(V[f].mean(1), detail=False)
    return F if ((fn * N).sum(1) > 0).mean() > .5 else F[:, ::-1].copy()

def _warp(V, fokus, balik=False):
    """Besarkan ruang di sekitar titik fokus [(pusat, radius, kali)] agar daerah itu mendapat lebih banyak segitiga; balik = kembalikan."""
    for c, r, g in (fokus[::-1] if balik else fokus):
        c = np.asarray(c, float); x = np.linspace(0, 1, 400); w = np.clip((1 - x) / .55, 0, 1); w = w * w * (3 - 2 * w); d = np.cumsum(1 + (g - 1) * w) ; d = np.concatenate([[0], (d[1:] + d[:-1]) / 2 * (x[1] - x[0])]) - (1 + (g - 1)) * 0; d = d - d[0]; q = V - c; a = np.linalg.norm(q, axis=1); e = d[-1] - 1
        if balik: b = np.where(a / r < d[-1], np.interp(a / r, d, x), a / r - e)
        else: b = np.where(a / r < 1, np.interp(a / r, x, d), a / r + e)
        V = c + q * (b * r / np.maximum(a, 1e-12))[:, None]
    return V
def kurangi(V, F, target, tepi=False, agg=5, fokus=()):
    """Pengurangan segitiga (quadric error). fokus = [(pusat, radius, kali)] daerah yang dipertahankan lebih rinci."""
    if len(F) <= target: return np.asarray(V, float), np.asarray(F, np.int64)
    V = np.asarray(V, float); V = _warp(V, list(fokus)) if len(fokus) else V
    s = pyfqmr.Simplify(); s.setMesh(V, np.asarray(F, np.int32)); s.simplify_mesh(target_count=int(target), aggressiveness=agg, preserve_border=tepi, verbose=False); v, f, _ = s.getMesh(); v = np.asarray(v, float); v = _warp(v, list(fokus), True) if len(fokus) else v; return v, np.asarray(f, np.int64)

def tempel(V, m, n=3, detail=True, maks=None):
    """Tarik titik ke permukaan medan."""
    for _ in range(n):
        d = m.nilai(V, detail=detail)
        if maks: d = np.clip(d, -maks, maks)
        V = V - m.normal(V, detail=detail) * d[:, None]
    return V

def bersihkan(V, F, eps=1e-6):
    """Satukan titik berimpit, buang segitiga rusak dan titik tak terpakai."""
    q = np.round(V / eps).astype(np.int64); _, i, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); V = V[i]; F = inv[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
    u, r = np.unique(F, return_inverse=True); return V[u], r.reshape(-1, 3)

def potong(V, F, g, extra=(), n=10, fn=None):
    """Potong jala pada g(P) = 0, sisakan g < 0. Titik baru dicari dengan bagi dua. extra = larik per titik yang ikut diinterpolasi."""
    gv = g(V); ins = gv < 0; k = ins[F].sum(1); keep = F[k == 3]; mix = F[(k == 1) | (k == 2)]
    if len(mix) == 0: u, r = np.unique(keep, return_inverse=True); return (V[u], r.reshape(-1, 3)) + tuple(e[u] for e in extra)
    lone1 = ins[mix].sum(1) == 1; a = np.where(lone1, np.argmax(ins[mix], 1), np.argmin(ins[mix], 1)); R = np.stack([a, (a + 1) % 3, (a + 2) % 3], 1); M = np.take_along_axis(mix, R, 1)
    E = np.vstack([M[:, [0, 1]], M[:, [0, 2]]]); Es = np.sort(E, 1); U, inv = np.unique(Es, axis=0, return_inverse=True); inv = inv.reshape(-1); A, B = V[U[:, 0]], V[U[:, 1]]; la, lb = np.zeros(len(U)), np.ones(len(U)); ia = ins[U[:, 0]]
    for _ in range(n):
        t = (la + lb) / 2; s = (g(A + (B - A) * t[:, None]) < 0) == ia; la = np.where(s, t, la); lb = np.where(s, lb, t)
    t = ((la + lb) / 2)[:, None]; P = A + (B - A) * t; base = len(V); e1 = base + inv[:len(M)]; e2 = base + inv[len(M):]; T = []
    T.append(np.stack([M[lone1, 0], e1[lone1], e2[lone1]], 1)); q = ~lone1; T.append(np.stack([e1[q], M[q, 1], M[q, 2]], 1)); T.append(np.stack([e1[q], M[q, 2], e2[q]], 1))
    F2 = np.vstack([keep] + T); V2 = np.vstack([V, P]); ex = [np.concatenate([e, e[U[:, 0]] * (1 - t if e.ndim > 1 else 1 - t[:, 0]) + e[U[:, 1]] * (t if e.ndim > 1 else t[:, 0])]) for e in extra]
    u, r = np.unique(F2, return_inverse=True); return (V2[u], r.reshape(-1, 3)) + tuple(e[u] for e in ex)

def belah(V, F, tanda, proyek=None, putaran=8):
    """Belah sisi TERPANJANG segitiga yang panjang sisinya melebihi tanda(titik_tengah) - segitiga tetap gemuk."""
    for _ in range(putaran):
        L = np.stack([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 1); j = np.argmax(L, 1); r = np.arange(len(F)); mk = L[r, j] > tanda(V, F)
        if not mk.any(): break
        E = np.unique(np.sort(np.stack([F[r, j], F[r, (j + 1) % 3]], 1)[mk], 1), axis=0); M = (V[E[:, 0]] + V[E[:, 1]]) / 2; M = proyek(M) if proyek else M; base = len(V); V = np.vstack([V, M])
        K = E[:, 0] * base + E[:, 1]; od = np.argsort(K); K = K[od]
        def mid(a, b):
            q = np.minimum(a, b) * base + np.maximum(a, b); i = np.clip(np.searchsorted(K, q), 0, len(K) - 1); return np.where(K[i] == q, base + od[i], -1)
        m = np.stack([mid(F[:, i], F[:, (i + 1) % 3]) for i in range(3)], 1); c = (m >= 0).sum(1); out = [F[c == 0]]
        f, q = F[c == 3], m[c == 3]; out += [np.stack([f[:, 0], q[:, 0], q[:, 2]], 1), np.stack([q[:, 0], f[:, 1], q[:, 1]], 1), np.stack([q[:, 2], q[:, 1], f[:, 2]], 1), q]
        s = c == 1; a = np.argmax(m[s] >= 0, 1); R = (a[:, None] + np.arange(3)) % 3; f = np.take_along_axis(F[s], R, 1); q = np.take_along_axis(m[s], R, 1)[:, 0]; out += [np.stack([f[:, 0], q, f[:, 2]], 1), np.stack([q, f[:, 1], f[:, 2]], 1)]
        s = c == 2; a = (np.argmin(m[s] >= 0, 1) + 1) % 3; R = (a[:, None] + np.arange(3)) % 3; f = np.take_along_axis(F[s], R, 1); q = np.take_along_axis(m[s], R, 1); out += [np.stack([q[:, 0], f[:, 1], q[:, 1]], 1), np.stack([f[:, 0], q[:, 0], q[:, 1]], 1), np.stack([f[:, 0], q[:, 1], f[:, 2]], 1)]
        F = np.vstack(out)
    return V, F

def tepi_terbuka(F):
    """Sisi berarah yang hanya dipakai satu segitiga."""
    E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); s = np.sort(E, 1); _, inv, c = np.unique(s, axis=0, return_inverse=True, return_counts=True); return E[c[inv.reshape(-1)] == 1]

def keliman(V, F, N, tebal=.003, dalam=.014, bulat=.45, pilih=None):
    """Tepi kain bergulung: di sepanjang tepi terbuka ditambah bibir membulat dan sisi dalam sedalam 'dalam'.
    Mengembalikan V, F, N dan indeks titik asal (untuk menyalin UV dan bobot)."""
    E = tepi_terbuka(F)
    if pilih is not None and len(E): E = E[pilih(V[E].mean(1))]
    if len(E) == 0: return V, F, N, np.arange(len(V))
    u = np.unique(E); r = -np.ones(len(V), int); r[u] = np.arange(len(u)); keluar = np.zeros((len(u), 3)); e = V[E[:, 1]] - V[E[:, 0]]
    out = np.cross(e, N[E[:, 0]] + N[E[:, 1]]); out /= np.maximum(np.linalg.norm(out, axis=1), 1e-12)[:, None]; np.add.at(keluar, r[E[:, 0]], out); np.add.at(keluar, r[E[:, 1]], out)
    keluar -= N[u] * (keluar * N[u]).sum(1, keepdims=True); keluar /= np.maximum(np.linalg.norm(keluar, axis=1), 1e-9)[:, None]; p, n = V[u], N[u]; m = len(u); b = len(V)
    baris = [(p + keluar * tebal * bulat * .7 - n * tebal * .18, satuan_baris(keluar * .7 + n * .7)), (p + keluar * tebal * bulat - n * tebal * .5, keluar), (p - n * tebal, satuan_baris(-n * .8 + keluar * .6)), (p - n * tebal * 1.1 - keluar * dalam, -n)]
    V2 = np.vstack([V] + [q[0] for q in baris]); N2 = np.vstack([N] + [q[1] for q in baris]); asal = np.concatenate([np.arange(b)] + [u] * len(baris)); F2 = [F]; a0, a1 = E[:, 0], E[:, 1]; i0, i1 = r[a0], r[a1]
    for k in range(len(baris)):
        c0, c1 = b + k * m + i0, b + k * m + i1; F2 += [np.stack([a1, a0, c0], 1), np.stack([a1, c0, c1], 1)]; a0, a1 = c0, c1
    return V2, np.vstack(F2), N2, asal
def buang_serpihan(V, F, batas=.02):
    """Buang potongan lepas yang luasnya < batas x potongan terbesar."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    if len(F) == 0: return V, F
    n = len(V); e = np.vstack([F[:, [0, 1]], F[:, [1, 2]]]); _, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False); A = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); L = np.bincount(lab[F[:, 0]], A); ok = L[lab[F[:, 0]]] > batas * L.max(); F = F[ok]; u, r = np.unique(F, return_inverse=True); return V[u], r.reshape(-1, 3)

def tutup_lubang(V, F):
    """Tutup semua tepi terbuka dengan kipas ke titik tengahnya. Mengembalikan (V, F, daftar lingkar)."""
    E = tepi_terbuka(F); nx = {}
    for a, b in E.tolist(): nx.setdefault(a, []).append(b)
    Vt, Ft, L_, n = [V], [F], [], len(V)
    while nx:
        a = next(iter(nx)); loop = [a]; b = nx[a].pop(); 
        if not nx[a]: del nx[a]
        while b != a and b in nx and len(loop) < 20000:
            loop.append(b); c = nx[b].pop()
            if not nx[b]: del nx[b]
            b = c
        if len(loop) < 3: continue
        L = np.array(loop); Vt.append(V[L].mean(0)[None]); Ft.append(np.stack([np.roll(L, -1), L, np.full(len(L), n)], 1)); L_.append(L); n += 1
    return np.vstack(Vt), np.vstack(Ft), L_

def keliman_uv(V, F, N, m, f, tebal=.003, dalam=.014, bulat=.45, pilih=None):
    """Seperti keliman, tetapi untuk jala yang sudah dibuka UV-nya (m: titik asal, f: segitiga baru, urutan segitiga sama).
    Mengembalikan dict(V, N, F, asal) dengan indeks: < len(m) = titik jala baru, >= len(m) = titik keliman; asal = titik jala baru."""
    V2, F2, N2, asal = keliman(V, F, N, tebal, dalam, bulat, pilih); n0 = len(V)
    if len(V2) == n0: return None
    # sisi terbuka pada segitiga asal -> sudut segitiga baru
    E = tepi_terbuka(F)
    if pilih is not None: E = E[pilih(V[E].mean(1))]
    nb = len(np.unique(E)); nr = (len(V2) - n0) // nb; u = asal[n0:n0 + nb]; r = -np.ones(n0, int); r[u] = np.arange(nb); K = {}
    for a in range(3):
        for t, (p, q) in enumerate(zip(F[:, a], F[:, (a + 1) % 3])): K[(int(p), int(q))] = (t, a)
    es = np.array([(f[K[(int(p), int(q))][0], K[(int(p), int(q))][1]], f[K[(int(p), int(q))][0], (K[(int(p), int(q))][1] + 1) % 3]) for p, q in E]); s = np.unique(es); w = -np.ones(len(m), int); w[s] = np.arange(len(s)); b = len(m); ns = len(s); a0, a1 = es[:, 0], es[:, 1]; i0, i1 = w[a0], w[a1]; Fk = []; Vk = []; Nk = []
    for k in range(nr):
        c0, c1 = b + k * ns + i0, b + k * ns + i1; Fk += [np.stack([a1, a0, c0], 1), np.stack([a1, c0, c1], 1)]; a0, a1 = c0, c1; g = n0 + k * nb + r[m[s]]; Vk.append(V2[g]); Nk.append(N2[g])
    return dict(V=np.vstack(Vk), N=np.vstack(Nk), F=np.vstack(Fk), asal=np.tile(s, nr))
def satuan_baris(X): return X / np.maximum(np.linalg.norm(X, axis=1), 1e-12)[:, None]

def bobot_dari(P, SV, SJ, k=6, pangkat=2.):
    """Pindahkan bobot kulit dari titik sumber (SV, SJ rapat n x tulang) ke P (rata-rata tetangga terdekat)."""
    d, i = cKDTree(SV).query(P, k=k); w = 1 / np.maximum(d, 1e-4) ** pangkat; w /= w.sum(1, keepdims=True); return np.einsum('nk,nkb->nb', w, SJ[i])
def empat(Wb):
    """Bobot rapat -> 4 terbesar (J, W)."""
    J = np.argsort(-Wb, 1)[:, :4]; W = np.take_along_axis(Wb, J, 1); W[W < .012] = 0; return J.astype(np.uint8), W / np.maximum(W.sum(1, keepdims=True), 1e-12)
def haluskan_bobot(Wb, F, n=4, lam=.5):
    from scipy import sparse
    e = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); A = sparse.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(Wb),) * 2); A = ((A + A.T) > 0).astype(float); d = np.asarray(A.sum(1)).ravel(); d[d == 0] = 1; A = sparse.diags(1 / d) @ A
    for _ in range(n): Wb = (1 - lam) * Wb + lam * (A @ Wb)
    return Wb
