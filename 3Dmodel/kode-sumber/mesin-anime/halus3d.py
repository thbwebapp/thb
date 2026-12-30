# halus3d.py v2.0 - membuat model 3D mulus dari bentuk SDF yang dilebur menjadi satu permukaan, berulir warna tajam, bertulang (skin), lalu ditulis sebagai GLB.
# Satuan meter, Y ke atas, wajah menghadap +Z, telapak di y = 0. kanan = sisi kanan tokoh = -X. Sudut dalam derajat.
import json, math, struct
import numpy as np

inv = np.linalg.inv
A = lambda *v: np.array(v, float)
def rx(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def rot(r): return ry(r[1]) @ rx(r[0]) @ rz(r[2]) if r is not None and np.ndim(r) == 1 else (np.eye(3) if r is None else np.asarray(r, float))
def M4(R=None, t=(0, 0, 0)): M = np.eye(4); M[:3, :3] = np.eye(3) if R is None else R; M[:3, 3] = t; return M
def E(x=0, y=0, z=0, t=(0, 0, 0)): return M4(ry(y) @ rx(x) @ rz(z), t)
def arah(v, atas=(0, 1, 0)):
    """Matriks putar yang membawa sumbu Y ke arah v."""
    y = np.asarray(v, float); y = y / np.linalg.norm(y); x = np.cross(y, atas if abs(np.dot(y, atas)) < .98 else (0, 0, 1)); x /= np.linalg.norm(x); return np.stack([x, y, np.cross(x, y)], 1)


# ---------------------------------------------------------------- bentuk SDF: fungsi jarak bertanda + kotak batas
class Bentuk:
    def __init__(s, f, lo, hi): s.f, s.lo, s.hi = f, np.asarray(lo, float), np.asarray(hi, float)
    def __call__(s, P): return s.f(P)
    def geser(s, t): t = np.asarray(t, float); f = s.f; return Bentuk(lambda P: f(P - t), s.lo + t, s.hi + t)
    def cermin(s): f = s.f; return Bentuk(lambda P: f(P * [-1, 1, 1]), s.lo * [-1, 1, 1] - [(s.hi - s.lo)[0], 0, 0] if 0 else A(-s.hi[0], s.lo[1], s.lo[2]), A(-s.lo[0], s.hi[1], s.hi[2]))
    def tebal(s, r): f = s.f; return Bentuk(lambda P: f(P) - r, s.lo - r, s.hi + r)
    def kulit(s, r): f = s.f; return Bentuk(lambda P: np.abs(f(P)) - r, s.lo - r, s.hi + r)                      # cangkang setebal 2r
    def dan(s, o): f, g = s.f, o.f; return Bentuk(lambda P: np.maximum(f(P), g(P)), np.maximum(s.lo, o.lo), np.minimum(s.hi, o.hi))
    def kurang(s, o): f, g = s.f, o.f; return Bentuk(lambda P: np.maximum(f(P), -g(P)), s.lo, s.hi)
    def atau(s, o, k=0): f, g = s.f, o.f; return Bentuk(lambda P: smin(f(P), g(P), k), np.minimum(s.lo, o.lo), np.maximum(s.hi, o.hi))


def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def _kotak(c, R, h): e = np.abs(R) @ np.asarray(h, float); return c - e, c + e
def _lok(c, R): return lambda P: (P - c) @ R


def bola(c, r): c = A(*c); return Bentuk(lambda P: np.linalg.norm(P - c, axis=-1) - r, c - r, c + r)
def elips(c, r, putar=None):
    c, r, R = A(*c), A(*r), rot(putar); L = _lok(c, R)
    def f(P): q = L(P); a = np.linalg.norm(q / r, axis=-1); b = np.linalg.norm(q / r ** 2, axis=-1); return a * (a - 1) / np.maximum(b, 1e-9)
    return Bentuk(f, *_kotak(c, R, r))
def kapsul(a, b, r, r2=None, pipih=None):
    """Batang membulat dari a ke b; r -> r2 meruncing. pipih=(sumbu lokal x, z) untuk penampang lonjong."""
    a, b = A(*a), A(*b); r2 = r if r2 is None else r2; d = b - a; dd = max(float(d @ d), 1e-12); m = max(r, r2)
    if pipih: R = arah(d); S = A(1 / pipih[0], 1, 1 / pipih[1]); m = max(r, r2) * max(pipih); L = math.sqrt(dd)
    def f(P):
        if pipih: q = (P - a) @ R; t = np.clip(q[..., 1] / L, 0, 1); q = q.copy(); q[..., 1] -= t * L; return (np.linalg.norm(q * S, axis=-1) - (r + (r2 - r) * t)) * min(pipih)
        q = P - a; t = np.clip(q @ d / dd, 0, 1); return np.linalg.norm(q - t[..., None] * d, axis=-1) - (r + (r2 - r) * t)
    return Bentuk(f, np.minimum(a, b) - m, np.maximum(a, b) + m)
def kotak(c, h, tepi=.01, putar=None):
    """Balok bersudut bulat; h = setengah ukuran."""
    c, h, R = A(*c), A(*h), rot(putar); L = _lok(c, R); g = h - tepi
    def f(P): q = np.abs(L(P)) - g; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - tepi
    return Bentuk(f, *_kotak(c, R, h))
def silinder(a, b, r, r2=None, tepi=.005):
    a, b = A(*a), A(*b); r2 = r if r2 is None else r2; L = float(np.linalg.norm(b - a)); R = arah(b - a); m = max(r, r2)
    def f(P): q = (P - a) @ R; y = q[..., 1]; u = np.hypot(q[..., 0], q[..., 2]) - (r + (r2 - r) * np.clip(y / L, 0, 1)) + tepi; v = np.abs(y - L / 2) - L / 2 + tepi; return np.minimum(np.maximum(u, v), 0) + np.hypot(np.maximum(u, 0), np.maximum(v, 0)) - tepi
    c = (a + b) / 2; return Bentuk(f, *_kotak(c, R, (m, L / 2, m)))
def torus(c, R0, r, putar=None, pipih=1.0):
    c, R = A(*c), rot(putar); L = _lok(c, R)
    def f(P): q = L(P); return np.hypot(np.hypot(q[..., 0], q[..., 2]) - R0, q[..., 1] / pipih) - r
    return Bentuk(f, *_kotak(c, R, (R0 + r, r * max(1, pipih), R0 + r)))
def _poli2(V):
    V = np.asarray(V, float); Va = V; Ve = np.roll(V, 1, 0) - V; Vb = np.roll(V, 1, 0); L2 = np.maximum((Ve ** 2).sum(1), 1e-12)
    def f(x, y):
        if x.size * len(V) < 400000:                                                                                                 # sedikit titik: hitung semua sisi sekaligus (jauh lebih cepat)
            X, Y = x[..., None], y[..., None]; wx, wy = X - Va[:, 0], Y - Va[:, 1]; t = np.clip((wx * Ve[:, 0] + wy * Ve[:, 1]) / L2, 0, 1); d = ((wx - Ve[:, 0] * t) ** 2 + (wy - Ve[:, 1] * t) ** 2).min(-1); c1, c2, c3 = Y >= Va[:, 1], Y < Vb[:, 1], Ve[:, 0] * wy > Ve[:, 1] * wx; return np.where((((c1 & c2 & c3) | (~c1 & ~c2 & ~c3)).sum(-1) & 1) == 1, -1.0, 1.0) * np.sqrt(d)
        d = np.full(x.shape, 1e9); s = np.ones(x.shape); n = len(V)
        for i in range(n):
            a, b = V[i], V[i - 1]; e = b - a; wx, wy = x - a[0], y - a[1]; t = np.clip((wx * e[0] + wy * e[1]) / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, (wx - e[0] * t) ** 2 + (wy - e[1] * t) ** 2)
            c1, c2, c3 = y >= a[1], y < b[1], e[0] * wy > e[1] * wx; s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
        return s * np.sqrt(d)
    return f
def bubut(profil, c=(0, 0, 0), putar=None, tepi=.0, pipih=1.0):
    """Benda putar (vas, topi, lampu, rok): profil = [(jari2, tinggi), …] mengelilingi sumbu Y; pipih = skala sumbu Z."""
    c, R = A(*c), rot(putar); L = _lok(c, R); g = _poli2([(0, profil[0][1]), *profil, (0, profil[-1][1])]); m = max(p[0] for p in profil) + tepi; y0, y1 = min(p[1] for p in profil) - tepi, max(p[1] for p in profil) + tepi
    def f(P): q = L(P); return g(np.hypot(q[..., 0], q[..., 2] / pipih), q[..., 1]) - tepi
    lo, hi = _kotak(c + R @ A(0, (y0 + y1) / 2, 0), R, (m, (y1 - y0) / 2, m * max(1, pipih))); return Bentuk(f, lo, hi)
def pelat(poli, tebal, c=(0, 0, 0), putar=None, tepi=.004):
    """Lempeng dari poligon di bidang XY lokal (sayap, telinga, sirip, daun). tebal = setengah tebal."""
    c, R = A(*c), rot(putar); L = _lok(c, R); g = _poli2(poli); V = np.asarray(poli, float); a, b = V.min(0), V.max(0)
    def f(P): q = L(P); u = g(q[..., 0], q[..., 1]) + tepi; v = np.abs(q[..., 2]) - tebal + tepi; return np.minimum(np.maximum(u, v), 0) + np.hypot(np.maximum(u, 0), np.maximum(v, 0)) - tepi
    return Bentuk(f, *_kotak(c + R @ A(*(a + b) / 2, 0), R, (*(b - a) / 2, tebal)))
def halus2(V, n=4, tutup=True):
    """Poligon/garis dihaluskan (Chaikin)."""
    V = np.asarray(V, float)
    for _ in range(n):
        W = np.roll(V, -1, 0) if tutup else V[1:]; U = V if tutup else V[:-1]; Q = np.stack([U * .75 + W * .25, U * .25 + W * .75], 1).reshape(-1, V.shape[1]); V = Q if tutup else np.concatenate([V[:1], Q, V[-1:]])
    return V
def tabung(titik, r, k=None):
    """Tabung mengikuti jalur titik; r = angka atau daftar jari-jari."""
    T = [A(*t) for t in titik]; r = [r] * len(T) if np.isscalar(r) else list(r); B = [kapsul(T[i], T[i + 1], r[i], r[i + 1]) for i in range(len(T) - 1)]; k = min(min(r) * .8, .35 * float(np.mean([np.linalg.norm(b - a) for a, b in zip(T, T[1:])]))) if k is None else k
    def f(P):
        d = B[0](P)
        for b in B[1:]: d = smin(d, b(P), k)
        return d
    return Bentuk(f, np.min([b.lo for b in B], 0), np.max([b.hi for b in B], 0))
def cap(x, y, a, b, miring=0, depan=0.0):
    """Bidang lonjong dilihat dari depan (sumbu Z), untuk mengecat wajah/dada: hanya bagian dengan z > depan."""
    c, s_ = math.cos(math.radians(miring)), math.sin(math.radians(miring))
    def f(P): u, v = P[..., 0] - x, P[..., 1] - y; p, q = (u * c + v * s_), (-u * s_ + v * c); k = np.hypot(p / a, q / b); g = np.hypot(p / a ** 2, q / b ** 2); return np.maximum(k * (k - 1) / np.maximum(g, 1e-9), depan - P[..., 2])
    m = max(a, b); return Bentuk(f, (x - m, y - m, depan), (x + m, y + m, 9))
def garis_cat(titik, r, depan=0.0):
    """Garis lengkung dilihat dari depan; r = jari-jari (angka/daftar) sepanjang garis."""
    T = lengkung([(*t, 0) for t in titik], 9)[:, :2]; r = np.interp(np.linspace(0, 1, len(T)), np.linspace(0, 1, len(r)), r) if np.ndim(r) else np.full(len(T), r)
    def f(P):
        d = np.full(P.shape[:-1], 1e3); X = P[..., :2]
        for i in range(len(T) - 1): e = T[i + 1] - T[i]; w = X - T[i]; t = np.clip(w @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(w - t[..., None] * e, axis=-1) - (r[i] + (r[i + 1] - r[i]) * t))
        return np.maximum(d, depan - P[..., 2])
    return Bentuk(f, (*(T.min(0) - r.max()), depan), (*(T.max(0) + r.max()), 9))
def lengkung(titik, n=24):
    """Kurva Catmull-Rom melewati titik kendali."""
    T = np.asarray(titik, float); T = np.concatenate([[2 * T[0] - T[1]], T, [2 * T[-1] - T[-2]]]); O = []
    for u in np.linspace(0, len(T) - 3 - 1e-9, n): i = int(u); t = u - i; a, b, c, d = T[i:i + 4]; O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(O)


# ---------------------------------------------------------------- permukaan: gabungan bentuk -> jaring segitiga
class Permukaan:
    def __init__(s, h=.01, segitiga=12000, kaku=None, nama=""): s.h, s.nt, s.kaku, s.nama, s.B, s.C, s.ikut = h, segitiga, kaku, nama, [], [], None; s.salin = None
    def tambah(s, b, tulang, mat, k=.01, lunak=1.0): s.B.append(dict(b=b, t=tulang or s.kaku, m=mat, k=k, j="+", l=lunak)); return s
    def potong(s, b, k=.004): s.B.append(dict(b=b, k=k, j="-")); return s
    def cat(s, b, mat, hanya=None, halus=0): s.C.append(dict(b=b, m=mat, h=hanya, hl=halus)); return s                       # hl = tingkat penghalusan jaring di sekitar cat
    def medan(s, P):
        d = np.full(P.shape[:-1], 1e3)
        for q in s.B: d = smin(d, q["b"](P), q["k"]) if q["j"] == "+" else -smin(-d, q["b"](P), q["k"])
        return d
    def gradien(s, P, e=None):
        e = e or s.h * .15; G = np.stack([s.medan(P + A(*(np.eye(3)[i] * e))) - s.medan(P - A(*(np.eye(3)[i] * e))) for i in range(3)], -1); return G / np.maximum(np.linalg.norm(G, axis=-1, keepdims=True), 1e-9)
    def proyeksi(s, V, n=3):
        for _ in range(n): d = s.medan(V); G = s.gradien(V); V = V - G * np.clip(d, -s.h, s.h)[:, None] * .9
        return V
    def jaring(s):
        from skimage.measure import marching_cubes; import fast_simplification as FS
        P = [q for q in s.B if q["j"] == "+"]; h = s.h; lo = np.min([q["b"].lo for q in P], 0) - 3 * h; hi = np.max([q["b"].hi for q in P], 0) + 3 * h; n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * h for i in range(3)]; F = np.full(n, 1.0, np.float32)
        for q in s.B:                                                                                                # tiap bentuk hanya dihitung di sekitar kotaknya
            m = q["k"] + 3.5 * h; a = np.clip(((q["b"].lo - m - lo) / h).astype(int), 0, n - 1); b = np.clip(np.ceil((q["b"].hi + m - lo) / h).astype(int) + 1, 1, n); G = np.stack(np.meshgrid(*[ax[i][a[i]:b[i]] for i in range(3)], indexing="ij"), -1); sl = tuple(slice(a[i], b[i]) for i in range(3)); d = q["b"](G).astype(np.float32); F[sl] = smin(F[sl], d, q["k"]) if q["j"] == "+" else -smin(-F[sl], d, q["k"])
        if not (F.min() < 0 < F.max()):                                                                               # bentuk lebih tipis dari kisi: ulangi dengan kisi lebih rapat
            if getattr(s, "_ulang", 0) > 3: raise SystemExit(f"PERBAIKI: permukaan '{s.nama}' terlalu tipis atau kosong")
            s._ulang = getattr(s, "_ulang", 0) + 1; s.h = h * .5; return s.jaring()
        V, T, _, _ = marching_cubes(F, 0.0, spacing=(h, h, h)); V = V + lo; T = T[:, ::-1] if _volume(V, T) < 0 else T
        if len(T) > s.nt: V, T = FS.simplify(V.astype(np.float32), T.astype(np.int32), target_reduction=1 - s.nt / len(T), agg=4)
        V = s.proyeksi(V.astype(float), 3); return V, np.asarray(T, int)


def _volume(V, T): a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def belah(V, T, tanda, titik):
    """Belah segitiga pada sisi yang ditandai. tanda(sisi Nx2) -> bool; titik(sisi) -> titik baru. Tanpa celah: sisi bersama dibelah sekali."""
    S = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); U, bl = np.unique(S, axis=0, return_inverse=True); m = tanda(U)
    if not m.any(): return V, T, np.arange(len(T))
    id_ = np.full(len(U), -1); id_[m] = len(V) + np.arange(m.sum()); V2 = np.concatenate([V, titik(U[m])]); e = id_[bl.reshape(3, -1)].T; n = (e >= 0).sum(1); O, A_ = [T[n == 0]], [np.flatnonzero(n == 0)]
    i = np.flatnonzero(n == 3); t, q = T[i], e[i]; O += [np.stack([t[:, 0], q[:, 0], q[:, 2]], 1), np.stack([q[:, 0], t[:, 1], q[:, 1]], 1), np.stack([q[:, 2], q[:, 1], t[:, 2]], 1), q]; A_ += [i] * 4
    for k in range(3):
        i = np.flatnonzero((n == 1) & (e[:, k] >= 0)); a, b, c, p = T[i, k], T[i, (k + 1) % 3], T[i, (k + 2) % 3], e[i, k]; O += [np.stack([a, p, c], 1), np.stack([p, b, c], 1)]; A_ += [i] * 2
        i = np.flatnonzero((n == 2) & (e[:, k] < 0)); a, b, c, p, r = T[i, k], T[i, (k + 1) % 3], T[i, (k + 2) % 3], e[i, (k + 1) % 3], e[i, (k + 2) % 3]; O += [np.stack([p, c, r], 1), np.stack([a, b, p], 1), np.stack([a, p, r], 1)]; A_ += [i] * 3
    return V2, np.concatenate(O), np.concatenate(A_)


def potong_di(V, T, f):
    """Belah jaring tepat pada f(titik) = 0 agar batas warna tajam."""
    d = f(V); skala = np.abs(d).max() + 1e-12; d = np.where(np.abs(d) < 1e-6 * max(1, skala), 1e-6 * max(1, skala), d)
    def titik(E):
        a, b = V[E[:, 0]], V[E[:, 1]]; u, v = d[E[:, 0]], d[E[:, 1]]; t0, t1 = np.zeros(len(E)), np.ones(len(E)); t = u / (u - v)
        for _ in range(3): x = f(a + (b - a) * t[:, None]); s = np.sign(x) == np.sign(u); t0, u = np.where(s, t, t0), np.where(s, x, u); t1, v = np.where(s, t1, t), np.where(s, v, x); t = t0 + (t1 - t0) * np.clip(u / np.where(np.abs(u - v) < 1e-12, 1e-12, u - v), .02, .98)
        return a + (b - a) * np.clip(t, .03, .97)[:, None]
    # titik yang sangat dekat batas digeser ke batas (menghindari segitiga tipis)
    return belah(V, T, lambda E: (d[E[:, 0]] > 0) != (d[E[:, 1]] > 0), titik)[:2]


# ---------------------------------------------------------------- model: tulang + permukaan + bahan
MUTU = dict(ringan=(1.35, .55), normal=(1.0, 1.0), tinggi=(.8, 1.6))
class Model:
    def __init__(s, nama, lentur=.035): s.nama, s.lentur, s.tl, s.induk, s.W0, s.P, s.bahan, s.klip, s.info = nama, lentur, [], {}, {}, [], {}, [], {}; s.mutu = MUTU["normal"]; s.wajah, s.mimik, s.F = None, {}, []
    def tulang(s, n, induk, p, R=None): s.tl.append(n); s.induk[n] = induk; s.W0[n] = M4(R, p); return n
    def warna(s, n, w, kasar=.75, logam=0.0, pijar=None): s.bahan[n] = dict(w=w, kasar=kasar, logam=logam, pijar=pijar); return n
    def permukaan(s, h=.01, segitiga=12000, kaku=None, nama=""): p = Permukaan(h * s.mutu[0], int(segitiga * s.mutu[1]), kaku, nama); s.P.append(p); return p
    def fk(s, off=None, kunci=None):
        """Matriks dunia tiap tulang dari putaran/geseran lokal off = {tulang: M4}."""
        W, off = {}, off or {}
        for n in s.tl: p = s.induk[n]; w = s.W0[n] if p is None else W[p] @ s._r[n]; W[n] = w @ off[n] if n in off else w
        return W
    def siap(s): s._r = {n: s.W0[n] if s.induk[n] is None else inv(s.W0[s.induk[n]]) @ s.W0[n] for n in s.tl}; s.ix = {n: i for i, n in enumerate(s.tl)}; return s

    # ---- jaring + bobot
    def bangun(s, cetak=False):
        s.siap(); s.G = []; s.lap = []
        for p in s.P:
            if getattr(p, "langsung", None): V, T, N, W, J = p.langsung; s.G.append(dict(V=V, T=T, m=np.full(len(T), p.B[0]["m"], object), N=N, W=W, J=J, nama=p.nama)); s.lap.append((p.nama, len(T), 1)); continue
            V, T = p.jaring(); TB = [q for q in p.B if q["j"] == "+"]; mats = list(dict.fromkeys(q["m"] for q in TB)); jarak = lambda P, m: np.min([q["b"](P) for q in TB if q["m"] == m], 0)
            for c in p.C:                                                                                              # jaring lebih rapat di sekitar cat kecil
                pj = p.h * {0: 9, .3: 2.3, .5: 1.7, 1: 1.0, 2: .66}[c["hl"]]                                                              # panjang sisi yang dituju di dekat batas cat
                fV = c["b"](V) if c["hl"] else None
                for lv in range(7 if c["hl"] else 0):                                                                  # hanya sisi yang batas catnya melengkung yang dibelah (jaring tetap ringan)
                    pn = np.linalg.norm(V[T] - V[T[:, [1, 2, 0]]], axis=2).max(1); D = np.abs(fV[T]).min(1); mk = (D < pn) & (pn > pj); t = T[mk]
                    if not len(t): break
                    D = np.minimum(np.abs(c["b"](V[t].mean(1))), np.abs(fV[t]).min(1)); t = t[D < np.maximum(pn[mk] * .60, pj * 1.1)]; e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); e = np.unique(np.sort(e, 1), axis=0); L = np.linalg.norm(V[e[:, 0]] - V[e[:, 1]], axis=1); e = e[L > pj]
                    if not len(e): break
                    m_ = (V[e[:, 0]] + V[e[:, 1]]) / 2; fm = c["b"](m_); a, b = fV[e[:, 0]], fV[e[:, 1]]; bengkok = np.abs(fm - (a + b) / 2) > pj * .10; ganti = ((a > 0) == (b > 0)) & ((fm > 0) != (a > 0)); e = e[bengkok | ganti]
                    if not len(e): break
                    kd = np.sort(e[:, 0] * 10 ** 7 + e[:, 1]); n0 = len(V); V, T, _ = belah(V, T, lambda E: np.isin(E[:, 0] * 10 ** 7 + E[:, 1], kd), lambda E: (V[E[:, 0]] + V[E[:, 1]]) / 2); V[n0:] = p.proyeksi(V[n0:], 2); fV = np.concatenate([fV, c["b"](V[n0:])])
            if len(mats) > 1:
                for m in mats[:-1] if len(mats) == 2 else mats: V, T = potong_di(V, T, lambda P: jarak(P, m) - np.min([jarak(P, o) for o in mats if o != m], 0))
            for c in p.C: V, T = potong_di(V, T, c["b"])
            C = V[T].mean(1); mi = np.argmin([jarak(C, m) for m in mats], 0) if len(mats) > 1 else np.zeros(len(T), int); mt = np.array(mats, object)[mi]
            for c in p.C: q = c["b"](C) < 0; q = q & np.isin(mt.astype(str), c["h"]) if c["h"] else q; mt[q] = c["m"]
            ar = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); ok = ar > 1e-12; T, mt = T[ok], mt[ok]; N = p.gradien(V); bd = np.linalg.norm(N, axis=1) < .5
            if bd.any(): fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); vn = np.zeros_like(V); [np.add.at(vn, T[:, i], fn) for i in range(3)]; vn[np.linalg.norm(vn, axis=1) < 1e-12] = (0, 1, 0); N[bd] = (vn / np.linalg.norm(vn, axis=1, keepdims=True))[bd]                    # gradien nol: pakai normal jaring
            W, J = s._bobot(p, V, T, TB); W, J = s.rok_bobot(p, V, W, J) if getattr(s, "rok", None) and (s.rok["P"] is p or p.ikut is s.rok["P"]) else (W, J); s.G.append(dict(V=V, T=T, m=mt, N=N, W=W, J=J, nama=p.nama)); [s.G.append((lambda V2, N2: dict(V=V2 * ([-1, 1, 1] if c else 1), N=N2 * ([-1, 1, 1] if c else 1), T=T[:, ::-1] if c else T, m=mt, W=W, J=J, nama=p.nama))(V @ M.T + tt, N @ M.T)) for M, tt, c in p.salin or []]; s.lap.append((p.nama or (p.kaku or "tubuh"), len(T), _komponen(len(V), T)))
        if s.wajah: from wajah3d import pasang_wajah; s.F = pasang_wajah(s, s.wajah["P"], s.wajah)
        s.tg = sum(len(g["T"]) for g in s.G + s.F); return s

    def _bobot(s, p, V, T, TB):
        n = len(s.tl)
        if p.ikut: TB = [q for q in p.ikut.B if q["j"] == "+"]
        if p.kaku or len({q["t"] for q in TB}) == 1: b = s.ix[p.kaku or TB[0]["t"]]; J = np.zeros((len(V), 4), int); W = np.zeros((len(V), 4)); J[:, 0] = b; W[:, 0] = 1; return W, J
        D = np.full((len(V), n), 1e3)
        for q in TB: i = s.ix[q["t"]]; D[:, i] = np.minimum(D[:, i], q["b"](V) / q["l"])
        u = D.argmin(1); tt = np.eye(n, dtype=bool)
        for a, b in s.induk.items():
            if b is not None: tt[s.ix[a], s.ix[b]] = tt[s.ix[b], s.ix[a]] = True
        W = np.clip(1 - (D - D.min(1, keepdims=True)) / s.lentur, 0, 1) ** 2 * tt[u]; W /= W.sum(1, keepdims=True); import scipy.sparse as sp
        E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); G = sp.coo_matrix((np.ones(2 * len(E)), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(len(V),) * 2).tocsr(); G.data[:] = 1; dg = np.asarray(G.sum(1)).ravel(); G = sp.diags(1 / np.maximum(dg, 1)) @ G; sn = (dg == 0)[:, None]
        for _ in range(6): W = np.where(sn, W, .5 * W + .5 * (G @ W))
        W = np.pad(W, ((0, 0), (0, max(0, 4 - n))))                                                                    # kerangka kurang dari 4 tulang
        J = np.argsort(-W, 1)[:, :4]; W = np.take_along_axis(W, J, 1); W[W < .01] = 0; W /= W.sum(1, keepdims=True); J[W == 0] = 0; return W, J

    def rok_bobot(s, p, V, W, J):
        """Ujung rok/jas mengikuti paha (dan betis bila panjang) sehingga tidak ditembus kaki."""
        r = s.rok; n = len(s.tl); D = np.zeros((len(V), n)); np.put_along_axis(D, J, W, 1); u = np.clip((r["y0"] - V[:, 1]) / (r["y0"] - r["y1"]), 0, 1); i = V[:, 1] < r["y0"]; k = np.clip(V[:, 0] / (r["lp"] * 1.8) * .5 + .5, 0, 1); k = k * k * (3 - 2 * k); a = .97 * u ** (.62 - .46 * np.clip(V[:, 2] / .06 * .5 + .5, 0, 1)); yl = s.W0["betis_kiri"][1, 3]; b = np.clip((yl + .03 - V[:, 1]) / (yl * .42), 0, 1); b = b * b * (3 - 2 * b) * .94; Q = np.zeros_like(D); Q[:, s.ix["pinggul"]] = 1 - a
        for t, w in (("kiri", k), ("kanan", 1 - k)): Q[:, s.ix[f"paha_{t}"]] = a * w * (1 - b); Q[:, s.ix[f"betis_{t}"]] = a * w * b
        D[i] = Q[i]; J = np.argsort(-D, 1)[:, :4]; W = np.take_along_axis(D, J, 1); W /= W.sum(1, keepdims=True); J[W == 0] = 0; return W, J

    # ---- animasi: fn(t) -> off atau (off, dasar) ; dasar = tulang/titik yang ditahan di lantai
    def gerak(s, nama, lama, fn, ulang=True, mimik=None):
        s.klip.append((nama, lama, fn, ulang))
        if mimik: s.mimik[nama] = mimik                                                                      # mimik(t) -> {target wajah: bobot 0..1}
        return s

    def tulis(s, path, fps=30):
        bin_, bv, ac, prim = bytearray(), [], [], {}
        def taruh(a, tgt=None):
            while len(bin_) % 4: bin_.append(0)
            bv.append(dict(buffer=0, byteOffset=len(bin_), byteLength=a.nbytes, **({"target": tgt} if tgt else {}))); bin_.extend(a.tobytes()); return len(bv) - 1
        def aks(a, tipe, ct, tgt=None, batas=False, nor=False, langkah=None):
            o = dict(**({"normalized": True} if nor else {}), bufferView=taruh(a, tgt), componentType=ct, count=len(a), type=tipe)
            if batas: b = a.reshape(len(a), -1); o["min"], o["max"] = [float(x) for x in b.min(0)], [float(x) for x in b.max(0)]
            if langkah: bv[-1]["byteStride"] = langkah
            ac.append(o); return len(ac) - 1
        padat = s.tg > 42000
        mats = [m for m in s.bahan if any((g["m"] == m).any() for g in s.G)]; PR = []; tot = 0
        for m in mats:
            vs, ns, ws, js, ts, o = [], [], [], [], [], 0
            for g in s.G:
                t = g["T"][g["m"] == m]
                if not len(t): continue
                u, b = np.unique(t, return_inverse=True); vs.append(g["V"][u]); ns.append(g["N"][u]); ws.append(g["W"][u]); js.append(g["J"][u]); ts.append(b.reshape(-1, 3) + o); o += len(u)
            V, N, W, J, T = (np.concatenate(x) for x in (vs, ns, ws, js, ts)); tot += len(V); W = np.round(W * 255).astype(int); W[np.arange(len(W)), W.argmax(1)] += 255 - W.sum(1); J = np.where(W > 0, J, 0); W = W.astype(np.uint8); ti = np.uint16 if len(V) < 65535 else np.uint32
            PR.append(dict(attributes=dict(POSITION=aks(V.astype(np.float32), "VEC3", 5126, 34962, True), NORMAL=(aks(N.astype(np.float32), "VEC3", 5126, 34962) if not padat else aks(np.pad(np.round(np.clip(N, -1, 1) * 127).astype(np.int8), ((0, 0), (0, 1))), "VEC3", 5120, 34962, False, True, 4)), JOINTS_0=aks(J.astype(np.uint8), "VEC4", 5121, 34962), WEIGHTS_0=aks(W, "VEC4", 5121, 34962, False, True)), indices=aks(T.astype(ti).ravel(), "SCALAR", 5123 if ti == np.uint16 else 5125, 34963), material=len(PR)))
        nodes = []
        for n in s.tl: L = s._r[n]; q = kuat(L[:3, :3]); nodes.append(dict(name=n, translation=[float(x) for x in L[:3, 3]], rotation=[float(x) for x in q], children=[s.ix[c] for c in s.tl if s.induk[c] == n])); nodes[-1]["children"] or nodes[-1].pop("children")
        PF = []
        if s.F:                                                                                              # wajah hidup: jaring kedua dengan morph target
            from wajah3d import TARGET
            for g in s.F:
                n = len(g["V"]); g["bahan"] in mats or mats.append(g["bahan"]); J = np.zeros((n, 4), np.uint8); J[:, 0] = s.ix[s.wajah.get("tulang", "kepala")]; W = np.zeros((n, 4), np.uint8); W[:, 0] = 255; nol = None; tg = []
                for k in TARGET:
                    if k in g["D"]: tg.append(dict(POSITION=aks(g["D"][k].astype(np.float32), "VEC3", 5126, 34962, True)))
                    else:
                        if nol is None: ac.append(dict(componentType=5126, count=n, type="VEC3", min=[0.0] * 3, max=[0.0] * 3)); nol = len(ac) - 1
                        tg.append(dict(POSITION=nol))
                PF.append(dict(attributes=dict(POSITION=aks(g["V"].astype(np.float32), "VEC3", 5126, 34962, True), NORMAL=aks(g["N"].astype(np.float32), "VEC3", 5126, 34962), JOINTS_0=aks(J, "VEC4", 5121, 34962), WEIGHTS_0=aks(W, "VEC4", 5121, 34962, False, True)), indices=aks(g["T"].astype(np.uint16).ravel(), "SCALAR", 5123, 34963), material=mats.index(g["bahan"]), targets=tg))
        akar = [s.ix[n] for n in s.tl if s.induk[n] is None]; IB = np.stack([inv(s.W0[n]).T for n in s.tl]).astype(np.float32); IB[:, :, 3] = [0, 0, 0, 1]; jm = [len(nodes)]; nodes.append(dict(name=s.nama, mesh=0, skin=0)); PF and (jm.append(len(nodes)), nodes.append(dict(name="wajah", mesh=1, skin=0))); an = []; s.jejak = {}
        for nm, lama, fn, ul in s.klip:
            K = max(2, int(round(lama * fps)) + 1); tm = np.linspace(0, lama, K); TT, QQ = {n: [] for n in s.tl}, {n: [] for n in s.tl}; WW = []
            for t in tm:
                W = s.pose(fn, t); WW.append(W)
                for n in s.tl: p = s.induk[n]; L = W[n] if p is None else inv(W[p]) @ W[n]; TT[n].append(L[:3, 3]); QQ[n].append(kuat(L[:3, :3]))
            s.jejak[nm] = (tm, WW); ch, sm = [], []; wk = {}; ti = lambda: wk.setdefault(0, None) or wk.__setitem__(0, aks(tm.astype(np.float32), "SCALAR", 5126, None, True)) or wk[0]
            for n in s.tl:
                q = np.array(QQ[n]); r = np.array(TT[n])
                for i in range(1, K):
                    if q[i] @ q[i - 1] < 0: q[i] = -q[i]
                L = s._r[n]
                for jl, D, d0, eps in (("rotation", q, kuat(L[:3, :3]), 2e-5), ("translation", r, L[:3, 3], 2e-5)):
                    if np.abs(D - D[0]).max() < eps:
                        if min(np.abs(D[0] - d0).max(), np.abs(D[0] + d0).max() if jl == "rotation" else 9) < eps: continue
                        k = np.array([0, K - 1])
                    else: k = _jarang(tm, D, 4e-4 if jl == "rotation" else 1.5e-4)
                    inp = ti() if len(k) == K else aks(tm[k].astype(np.float32), "SCALAR", 5126, None, True); sm.append(dict(input=inp, output=aks(D[k].astype(np.float32), "VEC4" if jl == "rotation" else "VEC3", 5126), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=s.ix[n], path=jl)))
            if PF and nm in s.mimik: Q = np.array([[min(1, max(0, s.mimik[nm](t).get(k, 0))) for k in TARGET] for t in tm]); sm.append(dict(input=ti(), output=aks(np.round(Q * 255).astype(np.uint8).ravel(), "SCALAR", 5121, None, False, True), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=jm[1], path="weights")))
            if not ch: sm.append(dict(input=aks(np.array([0, lama], np.float32), "SCALAR", 5126, None, True), output=aks(np.array([s._r[s.tl[0]][:3, 3]] * 2, np.float32), "VEC3", 5126), interpolation="LINEAR")); ch.append(dict(sampler=0, target=dict(node=0, path="translation")))                  # klip diam tetap sah
            an.append(dict(name=nm, channels=ch, samplers=sm))
        def bhn(m): b = s.bahan[m]; c = linear(b["w"]); o = dict(name=m, pbrMetallicRoughness=dict(baseColorFactor=[*c, 1.0], metallicFactor=b["logam"], roughnessFactor=b["kasar"])); b["pijar"] and o.update(emissiveFactor=linear(b["pijar"])); return o
        J = dict(asset=dict(version="2.0", generator="halus3d 2.0", extras=dict(nama=s.nama, **s.info)), scene=0, scenes=[dict(name=s.nama, nodes=akar + jm)], nodes=nodes, meshes=[dict(name=s.nama, primitives=PR)] + ([dict(name="wajah", primitives=PF, weights=[0.0] * len(TARGET), extras=dict(targetNames=TARGET))] if PF else []), materials=[bhn(m) for m in mats], skins=[dict(joints=list(range(len(s.tl))), inverseBindMatrices=aks(IB, "MAT4", 5126), skeleton=akar[0])], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=0)])
        if an: J["animations"] = an
        if padat: J["extensionsUsed"] = J["extensionsRequired"] = ["KHR_mesh_quantization"]
        while len(bin_) % 4: bin_.append(0)
        J["buffers"][0]["byteLength"] = len(bin_); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
        with open(path, "wb") as f: f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(bin_))); f.write(struct.pack("<II", len(j), 0x4E4F534A)); f.write(j); f.write(struct.pack("<II", len(bin_), 0x004E4942)); f.write(bin_)
        return dict(byte=28 + len(j) + len(bin_), segitiga=s.tg, titik=tot, bahan=len(mats), tulang=len(s.tl), klip=[k[0] for k in s.klip])

    def pose(s, fn, t):
        r = fn(t); off, dasar = r if isinstance(r, tuple) else (r, None); W = s.fk(off)
        if dasar:                                                                                              # tahan titik pijak terendah di lantai (perpindahan kaki halus)
            y = np.array([(W[b] @ A(*p, 1))[1] for b, p in dasar]); k = .004 * max(1, s.info.get("tinggi", 1)); m = y.min(); e = np.exp(-(y - m) / k); dy = -float((y * e).sum() / e.sum())
            for n in W: W[n] = W[n].copy(); W[n][1, 3] += dy
        return W


def _komponen(n, T):
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]]]); c, l = cc(sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(n, n)), False); b = np.bincount(l); return int((b > 3).sum())
def _jarang(t, D, eps):
    """Buang kunci yang bisa diganti garis lurus (hasil sama, file jauh lebih kecil)."""
    K = [0]; i = 0; n = len(t)
    while i < n - 1:
        j = i + 2
        while j < n and np.abs(D[i + 1:j] - (D[i] + (D[j] - D[i]) * ((t[i + 1:j] - t[i]) / (t[j] - t[i]))[:, None])).max() < eps: j += 1
        i = j - 1; K.append(i)
    return np.array(K)
def kuat(R):
    """Matriks putar -> kuaternion x, y, z, w."""
    t = np.trace(R)
    if t > 0: S = math.sqrt(t + 1) * 2; q = [(R[2, 1] - R[1, 2]) / S, (R[0, 2] - R[2, 0]) / S, (R[1, 0] - R[0, 1]) / S, .25 * S]
    else:
        i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; S = math.sqrt(max(1 + R[i, i] - R[j, j] - R[k, k], 1e-12)) * 2; q = [0, 0, 0, (R[k, j] - R[j, k]) / S]; q[i], q[j], q[k] = .25 * S, (R[j, i] + R[i, j]) / S, (R[k, i] + R[i, k]) / S
    q = np.array(q); return q / np.linalg.norm(q)
def linear(h): h = h.lstrip("#"); return [round(((v / 255 + .055) / 1.055) ** 2.4 if v > 10 else v / 255 / 12.92, 5) for v in (int(h[i:i + 2], 16) for i in (0, 2, 4))]


# ---------------------------------------------------------------- kurva gerak
TAU = 2 * math.pi
def ss(x): x = min(1, max(0, x)); return x * x * x * (x * (6 * x - 15) + 10)
def gel(t, T, fase=0): return math.sin(TAU * (t / T + fase))
def kunci(t, K):
    """Kurva mulus lewat [(waktu, nilai), …]; nilai boleh angka atau tuple."""
    t = min(max(t, K[0][0]), K[-1][0]); i = max(0, min(len(K) - 2, next((i for i in range(len(K) - 1) if t <= K[i + 1][0]), len(K) - 2))); v = lambda j: np.asarray(K[min(max(j, 0), len(K) - 1)][1], float); w = lambda j: K[min(max(j, 0), len(K) - 1)][0]
    a, b = v(i), v(i + 1); h = w(i + 1) - w(i); m0 = (v(i + 1) - v(i - 1)) / max(w(i + 1) - w(i - 1), 1e-6) * h if 0 < i else 0 * a; m1 = (v(i + 2) - v(i)) / max(w(i + 2) - w(i), 1e-6) * h if i < len(K) - 2 else 0 * a; u = (t - w(i)) / max(h, 1e-6)
    r = (2 * u ** 3 - 3 * u * u + 1) * a + (u ** 3 - 2 * u * u + u) * m0 + (3 * u * u - 2 * u ** 3) * b + (u ** 3 - u * u) * m1; return float(r) if r.ndim == 0 else r
