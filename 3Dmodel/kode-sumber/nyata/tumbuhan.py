"""tumbuhan.py v3.0 - tumbuhan nyata: helai daun bertekstur urat, rumpun daun berlubang (alpha), kulit batang, tanah berkerikil, dan gerak angin/ombak yang berulang mulus."""
from mesin import *
from robot import trap, pindah_medan
from tarung import kunci_, sayap_, putar_cat
from PIL import Image, ImageDraw
def png_rgba(C, A): im = Image.fromarray((np.clip(np.dstack([C, A]), 0, 1) * 255 + .5).astype(np.uint8), 'RGBA'); f = io.BytesIO(); im.save(f, 'PNG', optimize=True); return f.getvalue()
def _normal_tinggi(H, k=1.): gx = np.gradient(H, axis=1) * k; gy = np.gradient(H, axis=0) * k; N = np.stack([-gx, gy, np.ones_like(H)], -1); return N / np.linalg.norm(N, axis=-1, keepdims=True)
def bahan_helai(nama='daun', urat_=9, tulang_=.05, kontras=.22, kasar=.55, W=96, H=384, miring=0., bintik=.10, seed=2, gelombang=0., tembus=1., tepi=.0):
    """Helai daun: u = melintang, v = pangkal ke ujung. Abu-abu terang, diwarnai warna titik. miring > 0: urat menyirip dari tulang daun."""
    y, x = np.mgrid[0:H, 0:W]; u, v = (x + .5) / W * 2 - 1, (y + .5) / H; a = np.abs(u); f = ((v * miring - a * .55) * urat_ if miring else a * urat_) % 1 - .5; r = np.exp(-(f / .16) ** 2) * ss((a - tulang_) / .04); m = np.exp(-(u / max(tulang_, .01)) ** 2) if tulang_ else 0 * u; g = fbm(np.stack([u.ravel() * 6, v.ravel() * 18, 0 * u.ravel()], 1), 4, seed).reshape(H, W); c = .80 + kontras * .5 * r + kontras * 1.1 * m + bintik * g; c = c * (1 - tepi * ss((a - .90) / .08)); hh = nd.gaussian_filter(-.55 * r * (1 if miring else .6) - 1.5 * m, .8) + gelombang * np.sin(v * 70) * a; b = Bahan(nama, '#ffffff', kasar, 0., t_warna=jpeg(ke_srgb(np.repeat(np.clip(c, 0, 1)[..., None], 3, -1)), 84, 0), t_normal=jpeg(_normal_tinggi(hh, 1.6) * .5 + .5, 84, 0), dua_sisi=True, tembus=tembus); return b
def helai(P, S, w, m=5, lekuk=.18, keriting=0., gel=9., fase=0.):
    """Pita daun sepanjang P dengan arah lebar S dan setengah lebar w. Hasil (V, F, N, UV, t)."""
    P, S = np.asarray(P, float), np.asarray(S, float); n = len(P); S = np.tile(S, (n, 1)) if S.ndim == 1 else S; T = satuan_baris(np.gradient(P, axis=0)); S = satuan_baris(S - T * (S * T).sum(1, keepdims=True)); Q = np.cross(T, S); x = np.linspace(-1, 1, m); w = np.asarray(w, float); t = np.linspace(0, 1, n); V = P[:, None] + S[:, None] * (w[:, None] * x)[..., None] + Q[:, None] * (np.abs(x) * lekuk * w[:, None] + keriting * w[:, None] * x ** 2 * np.sign(x) ** 0 * np.sin(gel * TAU * t[:, None] + fase + 1.4 * np.sign(x)))[..., None]; V = V.reshape(-1, 3); UV = np.stack(np.broadcast_arrays((x + 1) / 2, t[:, None]), -1).reshape(-1, 2) * (.98, .98) + .01; r = np.arange((n - 1) * m).reshape(n - 1, m)[:, :-1].ravel(); F = np.vstack([np.stack([r, r + 1, r + m + 1], 1), np.stack([r, r + m + 1, r + m], 1)]); L = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); F = F[L > 1e-12]; N = normal_jala(V, F); b = ~np.isfinite(N).all(1) | (np.linalg.norm(N, axis=1) < .5); N[b] = np.repeat(Q, m, 0)[b]; return V, F, N, UV, np.repeat(t, m)
def lengkung(a, arah, L, jatuh=.6, n=12, pangkat=1.7, geser=(0, 0, 0)):
    """Garis daun yang keluar dari a searah 'arah' lalu melengkung jatuh oleh beratnya."""
    d = satuan(arah); t = np.linspace(0, 1, n); return np.asarray(a, float) + d * (t * L)[:, None] + np.array([0, -1., 0]) * (jatuh * L * t ** pangkat)[:, None] + np.asarray(geser, float) * (t ** 2)[:, None]
class Tumbuhan(Mesin):
    fps = 30
    def __init__(s, nama): super().__init__(nama); s.tampung = {}
    def W0(s, n): return np.zeros((n, len(s.r.nama)))
    def bobot_rantai(s, nm, t, batas):
        """t = letak sepanjang helai; batas = letak tulang (0..1) urut nm; membaur antar tulang."""
        W = s.W0(len(t)); b = np.asarray(batas, float); k = np.zeros((len(t), len(nm))); k[:, 0] = 1
        for i in range(1, len(nm)): lb = max(.5 * (b[i] - b[i - 1]), .06); x = ss((t - b[i] + lb) / (2 * lb)); k[:, i] = k[:, i - 1] * x; k[:, i - 1] = k[:, i - 1] * (1 - x)
        for i, n in enumerate(nm): W[:, s.r.idx[n]] += k[:, i]
        return W
    def daun(s, hasil, bahan, warna, W, warna2=None, ragam=0.):
        """hasil helai() -> jala daun bertekstur berwarna titik."""
        V, F, N, UV, t = hasil; a = lin(warna) if isinstance(warna, str) else np.asarray(warna); b = a if warna2 is None else lin(warna2) if isinstance(warna2, str) else np.asarray(warna2); C = (a * (1 - t[:, None]) + b * t[:, None]) * (1 + ragam); j = Jala(V, F, N, bahan, UV, C=np.clip(C, 0, 1)); j.Wb = W; s.jala.append(j); return j
    def warna_(s, j, bahan, warna, W, warna2=None, t=None):
        """Jala tanpa tekstur dengan warna titik."""
        for q in (j if isinstance(j, (list, tuple)) else [j]): a = lin(warna) if isinstance(warna, str) else np.asarray(warna); C = np.tile(a, (len(q.V), 1)) if t is None else a * (1 - t[:, None]) + (lin(warna2) if isinstance(warna2, str) else np.asarray(warna2)) * t[:, None]; k = Jala(q.V, q.F, q.N, bahan, C=np.clip(C, 0, 1)); k.Wb = W(q.V) if callable(W) else (lambda X: (X.__setitem__((slice(None), s.r.idx[W]), 1.), X)[1])(s.W0(len(q.V))) if isinstance(W, str) else W; s.jala.append(k)
        return s
    def simpan(s, *a, **k):
        for j in s.jala:
            if getattr(j, 'Wb', None) is not None and j.J is None:
                W = j.Wb
                if W.shape[1] < len(s.r.nama): W = np.hstack([W, np.zeros((len(W), len(s.r.nama) - W.shape[1]))])
                j.J, j.W = empat(W)
        return super().simpan(*a, **k)
    def tanah(s, rx, rz, tinggi=.03, warna='#5a4128', kerikil=10, seed=4, res=None, segitiga=1500, tulang='akar', warna_batu='#8d867a', basah=0., lumut=None):
        """Gundukan tanah kecil bertepi alami dengan kerikil."""
        rg = np.random.default_rng(seed); a = lin(warna); M = Medan().tambah(bebas(lambda P: (lambda r, k: np.maximum(P[:, 1] - tinggi * np.clip(1 - r ** 2.4, -.45, 1) - .10 * tinggi * k, -.0010 - P[:, 1]) * .7)(np.hypot(P[:, 0] / rx, P[:, 2] / rz) / (1 + .07 * fbm(np.stack([np.arctan2(P[:, 2], P[:, 0]) * 1.2, 0 * P[:, 0], 0 * P[:, 0] + seed], 1), 3, seed)), fbm(P / (rx * .16), 4, seed + 1)), np.array([-rx * 1.15, -.004, -rz * 1.15]), np.array([rx * 1.15, tinggi * 1.6 + .004, rz * 1.15]))); sk = rx * .05
        def cat(P, N, px, info):
            n = len(P); f = fbm(P / (sk * 3), 4, seed + 2); g = derau(P / (sk * .28), seed + 3); w = np.tile(a, (n, 1)) * (1 + .38 * f + .40 * (g - .5))[:, None]
            if lumut: w = campur(w, lin(lumut), ss((fbm(P / (sk * 4), 3, seed + 6) - .02) / .12) * .85)
            return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.95 - basah * .55 * ss((.45 - f) / .5), .1, 1), logam=np.zeros(n))
        s.sdf(M, res or rx * .045, segitiga, cat, tulang, tinggi=lambda P: rx * .010 * fbm(P / (sk * 1.1), 4, seed + 5), kepadatan=.7)
        for i in range(kerikil):
            t, r = rg.uniform(0, TAU), np.sqrt(rg.uniform(.05, .80)); p = np.array([rx * r * np.cos(t), 0, rz * r * np.sin(t)]); z = rg.uniform(.028, .075) * rx; p[1] = tinggi * (1 - r ** 2.4) + z * .12; s.tambah(ubah(bola((z, z * rg.uniform(.5, .75), z * rg.uniform(.7, 1.)), (0, 0, 0), 10, 7), putar(satuan(rg.normal(size=3)), rg.uniform(0, .5)) @ roty(rg.uniform(0, 6)), p), polos(warna_batu if rg.uniform() < .7 else '#6f675b', .85, 0, .25, z * .5), tulang, kepadatan=.5)
        return s
    def angin(s, nama, D, f, loop=True): klip(s, nama, D, f, loop); return s
def tekstur_rumpun(nama='daun', n=9, S=512, L=(.30, .37), lebar=.205, sudut=(38, 74), warna=('#3f6a24', '#6f9a37'), urat_='#a9c46a', ranting='#5a4a2c', seed=1, ujung=.85, lancip=.25, kasar=.55, dua=True):
    """Tekstur rumpun daun (berlubang alpha) pada satu ranting: warna, alpha, dan peta normal tiap daun."""
    rg = np.random.default_rng(seed); y, x = np.mgrid[0:S, 0:S]; x, y = (x + .5) / S, 1 - (y + .5) / S; C = np.tile(lin(warna[0]) * .8, (S, S, 1)); A = np.zeros((S, S)); Nn = np.zeros((S, S, 3)); Nn[..., 2] = 1; tw = np.abs(x - .5 - .012 * np.sin(y * 9)) < .0085 * (1.15 - y); tw &= y < .80; C[tw] = lin(ranting); A[tw] = 1; c1, c2, cu = lin(warna[0]), lin(warna[1]), lin(urat_); D = [(.5, .80, 90. + rg.uniform(-12, 12), 1.)] + [(.5, .10 + .68 * (k / max(n - 2, 1)), 90. + (1 if k % 2 else -1) * rg.uniform(*sudut), rg.uniform(.86, 1.08)) for k in range(n - 1)]
    for bx, by, a, sk in sorted(D, key=lambda q: rg.uniform()):
        l = rg.uniform(*L) * sk; a = np.radians(a); d = np.array([np.cos(a), np.sin(a)]); bx, by = bx + d[0] * .012, by + d[1] * .012; u, v = ((x - bx) * d[0] + (y - by) * d[1]) / l, (-(x - bx) * d[1] + (y - by) * d[0]) / l; v = v - .10 * rg.uniform(-1, 1) * u * u; w = lebar * np.sin(np.pi * np.clip(u, 0, 1) ** ujung) ** .92 * (1 - lancip * np.clip(u, 0, 1)); m = (np.abs(v) < w) & (u > 0) & (u < 1); tk = (np.abs(v) < .012) & (u > -.10) & (u <= .05); g = rg.uniform(.80, 1.18); f = fbm(np.stack([u[m] * 5, v[m] * 9, 0 * u[m] + rg.uniform(0, 9)], 1), 3, 2); q = np.clip(.45 + .35 * u[m] + .5 * f, 0, 1)[:, None]; w0 = (c1 * (1 - q) + c2 * q) * g; ur = np.exp(-(((u[m] - np.abs(v[m]) * .75) * 11 % 1 - .5) / .11) ** 2) * .30; mb = np.exp(-(v[m] / .0085) ** 2) * .8; w0 = w0 * (1 - np.maximum(ur, mb)[:, None]) + cu * np.maximum(ur, mb)[:, None] * g; ti = np.exp(-((w[m] - np.abs(v[m])) / .012)); w0 = w0 * (1 - .25 * ti)[:, None]; C[m] = w0; A[m] = 1; C[tk] = lin('#7d8a45'); A[tk] = 1; t1 = rg.normal(size=2) * .22; nx = t1[0] + np.sign(v[m]) * (.30 + .6 * np.abs(v[m])) * -d[1] * 1. ; ny = t1[1] + np.sign(v[m]) * (.30 + .6 * np.abs(v[m])) * d[0]; N = np.stack([nx, ny, np.ones(m.sum())], 1); Nn[m] = N / np.linalg.norm(N, axis=1, keepdims=True)
    i = nd.distance_transform_edt(A < .5, return_distances=False, return_indices=True); C = C[tuple(i)]; Al = nd.gaussian_filter(A, .6); return Bahan(nama, '#ffffff', kasar, 0., t_warna=png_rgba(ke_srgb(np.clip(C, 0, 1)), Al), t_normal=jpeg(Nn * .5 + .5, 84, 0), dua_sisi=True, potong=.45)
def kartu(c, atas, n, ukuran, lengkung_=.16, nk=None, m=3):
    """Kartu daun melengkung: c = pangkal, atas = arah ranting, n = arah hadap, nk = arah normal bersama (tajuk)."""
    a = satuan(atas); n = satuan(np.asarray(n, float) - a * (np.asarray(n, float) @ a)); s = np.cross(a, n); g = np.linspace(0, 1, m); V, U = [], []
    for v in g:
        for u in g: V.append(c + (s * (u - .5) + a * v) * ukuran - n * ukuran * lengkung_ * ((u - .5) ** 2 * 2.2 + (v - .3) ** 2 * 1.1)); U.append((u, 1 - v))
    V, U = np.array(V), np.array(U); r = np.arange((m - 1) * m).reshape(m - 1, m)[:, :-1].ravel(); F = np.vstack([np.stack([r, r + 1, r + m + 1], 1), np.stack([r, r + m + 1, r + m], 1)]); fn = np.cross(V[F[0, 1]] - V[F[0, 0]], V[F[0, 2]] - V[F[0, 0]]); F = F if fn @ n > 0 else F[:, ::-1]; N = np.tile(n, (len(V), 1)) if nk is None else satuan_baris(np.tile(n, (len(V), 1)) * .45 + satuan(nk) * 1.); return V, F, N, U
_nt = _normal_tinggi
def gab(u, *kaf):
    """Jumlah gelombang (putaran, besar, fase): berulang mulus."""
    return sum(a * np.sin(TAU * k * u + f) for k, a, f in kaf)
def kulit_kayu(warna='#6b5540', retak='#2f241a', sk=.05, regang=3.2, dalam=.012, seed=3, lumut=0., arah=1):
    """Kulit batang pohon berlekuk memanjang."""
    a, b = lin(warna), lin(retak); d = np.ones(3); d[arah] = regang
    def al(P): Q = P / (sk * d); w = fbm(Q * .8, 3, seed) * .55; d1, d2, c = voronoi(Q + w[:, None] * .6, seed, .85); return np.clip((d2 - d1) / .32, 0, 1), c
    def cat(P, N, px, info): e, c = al(P); f = fbm(P / (sk * .35), 4, seed + 2); g = fbm(P / (sk * 5), 3, seed + 4); w = campur(np.tile(b, (len(P), 1)), np.tile(a, (len(P), 1)) * (1 + .30 * (c - .5) + .35 * f + .25 * g)[:, None], ss(e * 1.4)); w = campur(w, lin('#6f7d3e'), lumut * ss((g + .05) / .2) * ss((N[:, 1] + .6) / 1.2)) if lumut else w; return dict(warna=np.clip(w, 0, 1), kasar=np.full(len(P), .93), logam=np.zeros(len(P)))
    return cat, (lambda P: (lambda q: dalam * (q[0] ** .7 - 1) + dalam * .30 * fbm(P / (sk * .35), 3, seed + 2))(al(P)))
