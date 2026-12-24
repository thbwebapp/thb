"""hewan.py v3.0 - hewan nyata: tubuh dari penampang sepanjang jalur dan otot (SDF), rangka lengkap, bobot kulit halus, bulu/sisik pada tekstur
dan relief, mata berkelopak, mulut berengsel, telinga, kuku, cakar, tanduk, surai, sayap berbulu, serta langkah kaki dengan IK.

Koordinat: menghadap +Z, atas +Y, kiri = +X, meter, berdiri di y = 0.
Alur satu model:
    h = Berkaki4('Kuda'); h.tulang(...)            # rangka
    M = Medan(); M.tambah(lorong([...]), k, tag)   # tubuh; tag = nama tulang atau h.ruas_bobot([...])
    h.kulit(M, res, segitiga, *kat_bulu(warna)); h.mata(...); h.rakit(1536)
    h.tambah_klip('Diam', 4, fn); h.simpan('kuda')"""
from benda import *
from scipy.interpolate import PchipInterpolator, CubicSpline
SISI = {'kanan': -1, 'kiri': 1}
TAU = 2 * np.pi
def euler(r): return rotx(r[0]) @ roty(r[1] if len(r) > 1 else 0) @ rotz(r[2] if len(r) > 2 else 0)
def sn(x): return np.sin(TAU * x)
def cs(x): return np.cos(TAU * x)
def jendela(t, a, b, r=.3):
    """0 -> 1 -> 0: naik mulai a, turun sampai b, lama peralihan r."""
    return float(ss((t - a) / r) * ss((b - t) / r))

# ---------------------------------------------------------------- lorong: tubuh dari penampang elips sepanjang jalur
@njit(cache=True, fastmath=True)
def _ruas_d(px, py, pz, i, C, G, X, Y, R, H, L, k0, k1):
    """Jarak ke satu ruas lorong (interpolasi Hermite: permukaan mulus tanpa gelang)."""
    l = L[i]; ex, ey, ez = C[i + 1, 0] - C[i, 0], C[i + 1, 1] - C[i, 1], C[i + 1, 2] - C[i, 2]; t = ((px - C[i, 0]) * ex + (py - C[i, 1]) * ey + (pz - C[i, 2]) * ez) / max(ex * ex + ey * ey + ez * ez, 1e-18); t = 0. if t < 0 else (1. if t > 1 else t)
    for _ in range(4):
        t2 = t * t; t3 = t2 * t; a0, a1, b0, b1 = 2 * t3 - 3 * t2 + 1, -2 * t3 + 3 * t2, (t3 - 2 * t2 + t) * l, (t3 - t2) * l; da, d0, d1 = 6 * t2 - 6 * t, (3 * t2 - 4 * t + 1) * l, (3 * t2 - 2 * t) * l
        dx = px - (a0 * C[i, 0] + a1 * C[i + 1, 0] + b0 * G[i, 0] + b1 * G[i + 1, 0]); dy = py - (a0 * C[i, 1] + a1 * C[i + 1, 1] + b0 * G[i, 1] + b1 * G[i + 1, 1]); dz = pz - (a0 * C[i, 2] + a1 * C[i + 1, 2] + b0 * G[i, 2] + b1 * G[i + 1, 2])
        zx, zy, zz = -da * ex + d0 * G[i, 0] + d1 * G[i + 1, 0], -da * ey + d0 * G[i, 1] + d1 * G[i + 1, 1], -da * ez + d0 * G[i, 2] + d1 * G[i + 1, 2]
        if _ == 3: break
        t += (dx * zx + dy * zy + dz * zz) / max(zx * zx + zy * zy + zz * zz, 1e-18); t = 0. if t < 0 else (1. if t > 1 else t)
    u = 1 - t; zl = np.sqrt(max(zx * zx + zy * zy + zz * zz, 1e-18)); a = dx * (X[i, 0] * u + X[i + 1, 0] * t) + dy * (X[i, 1] * u + X[i + 1, 1] * t) + dz * (X[i, 2] * u + X[i + 1, 2] * t); b = dx * (Y[i, 0] * u + Y[i + 1, 0] * t) + dy * (Y[i, 1] * u + Y[i + 1, 1] * t) + dz * (Y[i, 2] * u + Y[i + 1, 2] * t); e = (dx * zx + dy * zy + dz * zz) / zl
    rx = max(a0 * R[i, 0] + a1 * R[i + 1, 0] + b0 * H[i, 0] + b1 * H[i + 1, 0], 1e-5); k = 1 if b > 0 else 2; ry = max(a0 * R[i, k] + a1 * R[i + 1, k] + b0 * H[i, k] + b1 * H[i + 1, k], 1e-5); p = R[i, 3] * u + R[i + 1, 3] * t; a = abs(a) / rx; b = abs(b) / ry
    if p == 2.: r = np.sqrt(a * a + b * b)
    else: r = (a ** p + b ** p) ** (1. / p)
    gr = 0.
    if r < 1e-6: d = -min(rx, ry)
    else:
        if p == 2.: gr = np.sqrt((a / rx) ** 2 + (b / ry) ** 2) / r
        else: gr = np.sqrt((a ** (p - 1) / rx) ** 2 + (b ** (p - 1) / ry) ** 2) * r ** (1 - p)
        d = (r - 1) / max(gr, 1e-9)
    if (t <= 0. or t >= 1.) and abs(e) > 1e-7:
        kp = k0 if i == 0 and t <= 0. and e < 0 else (k1 if i == len(L) - 1 and t >= 1. and e > 0 else 0.)
        if kp > 0:                                                # tutup ujung = setengah elipsoid
            q = e / kp; Q = np.sqrt(r * r + q * q); g1 = gr * r if r > 1e-6 else 0.; return (Q - 1) * Q / max(np.sqrt(g1 * g1 + (q / kp) ** 2), 1e-9)
        d = np.sqrt(d * d + e * e) if d > 0 else (max(d, abs(e)) if (i == 0 and t <= 0.) or (i == len(L) - 1 and t >= 1.) else max(d, 4 * abs(e) - l))
    return d
@njit(cache=True, fastmath=True, parallel=True)
def _lorong(P, C, G, X, Y, R, H, L, rm, k0, k1):
    n = len(P); m = len(C) - 1; o = np.empty(n)
    for q in prange(n):
        px, py, pz = P[q, 0], P[q, 1], P[q, 2]; gm = 1e9; i0 = 0
        for i in range(m):
            mx, my, mz = px - .5 * (C[i, 0] + C[i + 1, 0]), py - .5 * (C[i, 1] + C[i + 1, 1]), pz - .5 * (C[i, 2] + C[i + 1, 2]); g = np.sqrt(mx * mx + my * my + mz * mz)
            if g < gm: gm = g; i0 = i
        best = _ruas_d(px, py, pz, i0, C, G, X, Y, R, H, L, k0, k1)
        for i in range(m):
            if i == i0: continue
            mx, my, mz = px - .5 * (C[i, 0] + C[i + 1, 0]), py - .5 * (C[i, 1] + C[i + 1, 1]), pz - .5 * (C[i, 2] + C[i + 1, 2]); g = np.sqrt(mx * mx + my * my + mz * mz) - .5 * L[i] - rm[i]
            if g < best:
                d = _ruas_d(px, py, pz, i, C, G, X, Y, R, H, L, k0, k1)
                if d < best: best = d
        o[q] = best
    return o
def lorong(bagian, bulat=(0, 0), n=60, x=0., datar=False, acuan=(1., 0, 0)):
    """bagian = [(pusat, rx, r_atas[, r_bawah[, pangkat]]), ...]; pusat = (y, z) pada bidang tengah atau (x, y, z).
    'atas' penampang = arah kiri badan x garis singgung: untuk badan ke depan (+z) = +y, untuk kaki ke bawah = +z (depan).
    acuan = arah sumbu samping penampang (bukan sejajar jalur). bulat = panjang tutup setengah elipsoid di luar penampang pertama dan terakhir (kemiringan di sana dibuat nol). Bentuk punya .pusat (jalur padat) dan .S (0..1)."""
    C = np.array([(x, *b[0]) if len(b[0]) == 2 else b[0] for b in bagian], float); K = np.array([(b[1], b[2], b[3] if len(b) > 3 and b[3] is not None else b[2], b[4] if len(b) > 4 else 2.) for b in bagian], float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]); s = np.linspace(0, d[-1], n)
    c = (CubicSpline(d, C, bc_type='natural') if len(C) > 2 and not datar else PchipInterpolator(d, C) if len(C) > 2 else (lambda q: C[0] + (C[1] - C[0]) * (q / d[-1])[:, None]))(s); r = np.maximum(PchipInterpolator(d, K)(s), (1e-4, 1e-4, 1e-4, 1.3)); z = satuan_baris(np.gradient(c, axis=0))
    z = satuan_baris(np.gradient(c, axis=0)); ac = np.asarray(acuan, float); X = ac - z * (z @ ac)[:, None]; X = satuan_baris(X); Y = np.cross(z, X); rm = np.maximum(r[:, :3].max(1)[:-1], r[:, :3].max(1)[1:]) * 1.02; L = np.linalg.norm(np.diff(c, axis=0), axis=1); sl = np.concatenate([[0], np.cumsum(L)]); G = np.gradient(c, sl, axis=0); H = np.gradient(r, sl, axis=0); k0, k1 = float(bulat[0]), float(bulat[1]); H[0] = 0 if k0 else H[0]; H[-1] = 0 if k1 else H[-1]; rm[0] = max(rm[0], k0); rm[-1] = max(rm[-1], k1); A = [np.ascontiguousarray(q) for q in (c, G, X, Y, r, H, L, rm)] + [k0, k1]; e = np.abs(X) * r[:, :1] + np.abs(Y) * np.maximum(r[:, 1:2], r[:, 2:3])
    ku = np.array([c[0] - z[0] * k0, c[-1] + z[-1] * k1]); b = bebas(lambda P: _lorong(np.ascontiguousarray(P, float), *A), np.minimum((c - e).min(0), ku.min(0)) - 1e-3, np.maximum((c + e).max(0), ku.max(0)) + 1e-3); b.pusat = c; b.jari = r; b.ats = Y; b.s = sl / sl[-1]; return b
def posisi_lorong(b, P):
    """Letak titik P pada lorong b: (s 0..1, jarak samping x, jarak atas y) mulus."""
    c = b.pusat; d, i = cKDTree(c).query(P); i = np.clip(i, 1, len(c) - 2); best = np.full(len(P), 1e9); S = np.zeros(len(P)); X = np.zeros(len(P)); Y = np.zeros(len(P))
    for k in (-1, 0): a = i + k; e = c[a + 1] - c[a]; t = np.clip(((P - c[a]) * e).sum(1) / np.maximum((e * e).sum(1), 1e-15), 0, 1); q = P - c[a] - e * t[:, None]; r = (q * q).sum(1); m = r < best; best[m] = r[m]; S[m] = (b.s[a] * (1 - t) + b.s[a + 1] * t)[m]; y = b.ats[a] * (1 - t)[:, None] + b.ats[a + 1] * t[:, None]; X[m] = q[m, 0]; Y[m] = (q * y).sum(1)[m]
    return S, X, Y
def di_kulit(M, P, masuk=0.):
    """Proyeksikan titik ke permukaan medan M (lalu masukkan sedalam 'masuk')."""
    Q = tempel(np.atleast_2d(np.asarray(P, float)), M, 8, detail=False); return Q - M.normal(Q, detail=False) * masuk
def depan_kulit(M, x, y, z0, z1, n=200):
    """Letak z permukaan terdepan (arah +z) pada garis (x, y)."""
    z = np.linspace(z1, z0, n); d = M.nilai(np.stack([0 * z + x, 0 * z + y, z], 1), detail=False); i = np.flatnonzero(d < 0); return z[i[0]] if len(i) else z0
def urat(titik, jari, n=6):
    """Rantai kapsul halus lewat titik-titik (jari-jari ikut dihaluskan)."""
    T = np.asarray(titik, float); J = np.asarray(jari, float); m = len(T); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]); t = np.unique(np.concatenate([np.linspace(d[i], d[i + 1], n) for i in range(m - 1)])); P = (CubicSpline(d, T, bc_type='natural') if m > 2 else PchipInterpolator(d, T))(t); R = PchipInterpolator(d, J)(t); return rantai(P, np.maximum(R, 1e-4))
def cbentuk(b):
    """Cermin kiri-kanan sebuah Bentuk (atau daftar)."""
    if isinstance(b, (list, tuple)): return [cbentuk(q) for q in b]
    f = Medan().tambah(b); lo, hi = b.lo * (-1, 1, 1), b.hi * (-1, 1, 1); return bebas(lambda P: f.nilai(np.asarray(P, float) * (-1, 1, 1)), np.minimum(lo, hi), np.maximum(lo, hi))
def lerp(a, b, t): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t

class Hewan:
    def __init__(s, nama): s.nama, s.r, s.b, s.klip = nama, Rangka(), Benda(nama), []; s.kulit_ = []; s.kedip_ = {}; s.jala = []; s.gantung = {}; s.sigma = .012; s.buka_mulut = 0.
    def tulang(s, n, p, pos): s.r.tulang(n, p, pos)
    def deret(s, nm, induk, titik):
        """Rantai tulang nm1..nmk pada titik-titik. Mengembalikan daftar nama."""
        out = []
        for i, q in enumerate(titik): s.r.tulang('%s%d' % (nm, i + 1), induk, q); induk = '%s%d' % (nm, i + 1); out.append(induk)
        return out
    def pasang(s, n, p, pos):
        """Tulang kanan dan kiri (cermin). n, p boleh memuat '%s'."""
        for q, sg in SISI.items(): s.r.tulang(n % q, p % q if '%s' in p else p, np.asarray(pos, float) * (sg, 1, 1))
    # ------------------------------------------------ bobot
    def ruas_bobot(s, nm, akhir=None, lebar=.38):
        """Tag bobot untuk rantai tulang: tiap ruas kaku, membaur di sekitar sendi. lebar = lebar baur (bagian ruas terpendek di sekitarnya) atau daftar per sendi (m)."""
        P = [s.r.pos[n] for n in nm]; akhir = P[-1] + (P[-1] - P[-2]) if akhir is None else np.asarray(akhir, float); Q = np.array(P + [akhir]); L = np.linalg.norm(np.diff(Q, axis=0), axis=1); d = np.concatenate([[0], np.cumsum(L)]); idx = [s.r.idx[n] for n in nm]; B = [lebar * min(L[i - 1], L[i]) if np.ndim(lebar) == 0 else lebar[i - 1] for i in range(1, len(nm))]
        def f(V):
            nb = len(s.r.nama); best = np.full(len(V), 1e9); t = np.zeros(len(V))
            for i in range(len(Q) - 1): e = Q[i + 1] - Q[i]; u = ((V - Q[i]) @ e) / max(e @ e, 1e-12); r = np.linalg.norm(V - Q[i] - np.clip(u, 0, 1)[:, None] * e, axis=1); m = r < best - 1e-9; best[m] = r[m]; t[m] = d[i] + np.clip(u[m], 0 if i else -9, 1 if i < len(Q) - 2 else 9) * L[i]
            c = [np.ones(len(V))] + [ss((t - d[i]) / (2 * B[i - 1]) + .5) for i in range(1, len(nm))] + [np.zeros(len(V))]; W = np.zeros((len(V), nb))
            for i, j in enumerate(idx): W[:, j] += np.clip(c[i] - c[i + 1], 0, 1)
            return W / np.maximum(W.sum(1, keepdims=True), 1e-9)
        return f
    def bobot_medan(s, M, V, sigma=None):
        """Bobot kulit dari tag tiap bentuk: nama tulang, atau fungsi(V) -> (n, tulang)."""
        nb = len(s.r.nama); D, T = [], []
        for b, op, k, tag, _ in M.L:
            if op != 0 or tag is None: continue
            D.append(Medan().tambah(b).nilai(V)); T.append(tag)
        D = np.array(D); D = D - D.min(0); g = np.exp(-np.clip(D / (sigma or s.sigma), 0, 40)); W = np.zeros((len(V), nb)); sudah = {}
        for w, t in zip(g, T):
            if callable(t):
                if id(t) not in sudah: sudah[id(t)] = t(V)
                W += w[:, None] * sudah[id(t)]
            else: W[:, s.r.idx[t]] += w
        return W / np.maximum(W.sum(1, keepdims=True), 1e-9)
    def kulit(s, M, res, segitiga, cat, tinggi=None, kepadatan=1., halus_bobot=6, sigma=None, detail_geo=False, lo=None, hi=None, bobot=None, sisa=.01, kunci_rahang=None, fokus=()):
        """Jala kulit dari medan M (bentuk ber-tag tulang), dengan bobot halus. Relief M.geser masuk ke peta normal (dan bentuk bila detail_geo)."""
        V, F = jala_medan(M, res, lo, hi, detail=detail_geo); V, F = kurangi(V, F, segitiga, fokus=fokus); V = tempel(V, M, 2, detail=detail_geo, maks=res); F = arah_luar(V, F, M); V, F = bersihkan(V, F, 1e-6); V, F = buang_serpihan(V, F, sisa); N = M.normal(V, h=res * .30, detail=detail_geo); G = normal_jala(V, F); q = (N * G).sum(1) < .2; N[q] = G[q]
        W = bobot(V) if bobot else s.bobot_medan(M, V, sigma)
        if kunci_rahang is not None: W0 = W.copy(); kr = kunci_rahang(V)
        W = haluskan_bobot(W, F, halus_bobot) if halus_bobot else W
        if kunci_rahang is not None: W = W * (1 - kr[:, None]) + W0 * kr[:, None]
        J, W4 = empat(W); j = Jala(V, F, N, None, None, J, W4); j.medan = M; s.kulit_.append(j); s.b.tambah(j, cat, tulang='*', kepadatan=kepadatan, tinggi=tinggi); return j
    def keras(s, j, cat, tulang, kepadatan=1., dua=False, tinggi=None, bayang=True):
        """Bagian kaku. dua = dibuat kanan dan kiri (j = sisi kiri; tulang memuat '%s' bila tulangnya berpasangan)."""
        for q, sg in (SISI.items() if dua else (('kiri', 1),)):
            for x in (j if isinstance(j, (list, tuple)) else [j]): s.b.tambah(x if sg > 0 else cermin(x), cat, tulang=(tulang % q) if isinstance(tulang, str) and '%s' in tulang else tulang, kepadatan=kepadatan, tinggi=tinggi, bayang=bayang)
    def lentur(s, j, cat, rantai_, akhir=None, kepadatan=1., tinggi=None, lebar=.5):
        """Bagian lentur mengikuti rantai tulang."""
        f = s.ruas_bobot(rantai_, akhir, lebar)
        for x in (j if isinstance(j, (list, tuple)) else [j]): s.b.tambah(x, cat, tulang=f, kepadatan=kepadatan, tinggi=tinggi)
    # ------------------------------------------------ mata
    def mata(s, c, r, arah, iris='#6b4a1f', pupil='bulat', kelopak='#8a6a45', induk='kepala', sklera='#2a1d14', besar_iris=.80, tutup=.34, bawah=.22, kasar=.05, miring=0., tepi='#15100c', cat_kelopak=None, tepi_iris=.55):
        """Sepasang bola mata + kelopak atas/bawah berengsel. c = pusat mata kiri; arah = arah pandang mata kiri; tutup/bawah = bagian mata yang tertutup kelopak saat terbuka; miring = kemiringan celah (rad)."""
        S = 96; y, x = (np.mgrid[0:S, 0:S] + .5) / S * 2 - 1; rr = np.hypot(x, y); th = np.arctan2(y, x); I, K_ = lin(iris), lin(sklera); ri = besar_iris * .62; P = np.stack([np.cos(th) * 5, np.sin(th) * 5, rr * 3], -1).reshape(-1, 3); sr = bukit(P, 3, 3).reshape(S, S); C = np.tile(K_, (S, S, 1)); m = np.clip((ri - rr) * S / 2.4 + .5, 0, 1)[..., None]; ic = I * (.55 + 1.0 * sr[..., None]) * (1 - tepi_iris * np.clip((rr - ri * .74) / (ri * .26), 0, 1))[..., None]; C = C * (1 - m) + ic * m
        if pupil == 'bulat': dp = rr - ri * .52
        elif pupil == 'kecil': dp = rr - ri * .40
        elif pupil == 'celah': dp = np.hypot(x / .24, y / .95) * ri - ri * .82
        elif pupil == 'datar': dp = (np.abs(x / 1.20) ** 3 + np.abs(y / .55) ** 3) ** (1 / 3.) * ri - ri * .62 * ri / ri
        else: dp = rr - ri * .97
        m = np.clip(-dp * S / 2.4 + .5, 0, 1)[..., None]; C = C * (1 - m) + .003 * m
        for px, py, pr, k_ in ((-.17, -.20, .085, 1.), (.15, .16, .04, .35)): m = np.clip((pr - np.hypot(x - px, y - py)) * S / 2.6 + .5, 0, 1)[..., None] * k_; C = C * (1 - m) + m
        bh = Bahan('mata', '#ffffff', kasar, 0., t_warna=jpeg(ke_srgb(C), 90, 0)); w0, wt = lin(kelopak), lin(tepi)
        for q, sg in SISI.items():
            cc = np.asarray(c, float) * (sg, 1, 1); d = satuan(np.asarray(arah, float) * (sg, 1, 1)); up = satuan(np.array([0, 1., 0]) - d * d[1]); up = putar(d, -miring * sg) @ up; sd = np.cross(up, d); R = np.stack([sd, up, d], 1); nm = 'mata_' + q
            if nm not in s.r.idx: s.r.tulang(nm, induk, cc); s.r.tulang('kelopak_atas_' + q, induk, cc); s.r.tulang('kelopak_bawah_' + q, induk, cc)
            nu, nv = 20, 10; V, U, F = [], [], []
            for i in range(nv):
                a = np.radians(100 * (i / (nv - 1)) ** .9)
                for j in range(nu): b = TAU * j / nu; e = np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)]); V.append(cc + R @ e * r * (1 + .04 * np.clip(1 - (a / .5) ** 2, 0, 1))); U.append((.5 + .5 * e[0], .5 - .5 * e[1]))
            for i in range(nv - 1):
                for j in range(nu): a_, b_, c_, d_ = i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j; F += [(a_, d_, c_)] + ([(a_, c_, b_)] if i else [])
            V, F = np.array(V), np.array(F); jj = Jala(V, F, normal_jala(V, F), bh, np.array(U)); jj.tulang = nm; s.b.bening.append(jj)
            for sisi_, tt, tk in ((1, tutup, 'kelopak_atas_'), (-1, bawah, 'kelopak_bawah_')):                          # kelopak = kulit bola berengsel pada sumbu samping mata
                e_awal = np.radians(90 * (1 - tt * 1.1)); V, F = [], []; na, nb_ = 15, 7; lebar = np.radians(np.linspace(-92, 92, na)); el = np.linspace(e_awal, np.radians(130), nb_); jr = [1.075, 1.095, 1.10, 1.10, 1.09, 1.08, 1.07]
                for lp in (0, 1):
                    for i in range(nb_):
                        for w in lebar: e0 = el[i] * max(np.cos(w), 0.) ** .55 if i == 0 else el[i]; e = np.array([np.sin(w), np.cos(w) * np.sin(e0) * sisi_, np.cos(w) * np.cos(e0)]); V.append(cc + R @ (e / np.linalg.norm(e)) * r * (jr[i] if lp == 0 else 1.015))
                n0 = na * nb_
                for i in range(nb_ - 1):
                    for w in range(na - 1): a_, b_, c_, d_ = i * na + w, i * na + w + 1, (i + 1) * na + w + 1, (i + 1) * na + w; F += [(a_, b_, c_), (a_, c_, d_), (n0 + a_, n0 + c_, n0 + b_), (n0 + a_, n0 + d_, n0 + c_)]
                for w in range(na - 1): F += [(w, n0 + w, n0 + w + 1), (w, n0 + w + 1, w + 1)]
                V, F = np.array(V), np.array(F); N = normal_jala(V, F); nn = V[2 * na + na // 2] - cc
                if N[2 * na + na // 2] @ nn < 0: F = F[:, ::-1].copy(); N = -N
                bts = V[:na].copy()
                def kl(P, N, px, info, bts=bts): d_ = cKDTree(np.array([lerp(bts[k], bts[k + 1], u) for k in range(na - 1) for u in (0, .25, .5, .75)])).query(P)[0]; v = fbm(P / (r * .22), 3, 4); a = np.clip(1 - (d_ - r * .06) / (r * .07), 0, 1); c_ = campur(np.tile(w0, (len(P), 1)) * (1 + .22 * v)[:, None], wt, a); return dict(warna=np.clip(c_, 0, 1), kasar=.72 - .35 * a, logam=np.zeros(len(P)))
                s.b.tambah(Jala(V, F, N, None), cat_kelopak or kl, tulang=tk + q, kepadatan=.8)
            s.kedip_[q] = sd
        s.sudut_kedip = (np.pi / 2 * (1 - tutup * 1.1) * .97, np.pi / 2 * (1 - bawah * 1.1) * .22); return s
    def rakit(s, ukuran=1536, ukuran_normal=1024, q=82, ukuran_orm=512, dua_sisi=False, ao_kuat=.55, alas=0.):
        s.b.rakit(ukuran, ukuran_normal, rangka=s.r, q=q, ukuran_orm=ukuran_orm, alas=alas, dua_sisi=dua_sisi, ao_kuat=ao_kuat); s.jala = s.b.jala + s.jala; return s
    # ------------------------------------------------ pose dan klip
    def fk(s, R, T=None):
        W = s.r.fk(R, T)
        for n, f in s.gantung.items(): R = dict(R); R[n] = W[s.r.induk[n]][:3, :3].T @ np.asarray(f(W)); W = s.r.fk(R, T)
        return W
    def kedip(s, b):
        """b 0..1 -> rotasi kelopak."""
        R = {}
        for q in s.kedip_: R['kelopak_atas_' + q] = putar(s.kedip_[q], s.sudut_kedip[0] * b); R['kelopak_bawah_' + q] = putar(s.kedip_[q], -s.sudut_kedip[1] * b)
        return R
    def kedipan(s, t, D, waktu=None):
        b = 0.
        for t0 in (waktu or ([D * .27, D * .74] if D > 3 else [D * .45])): b = max(b, ss((t - t0) / .10) * ss((t0 + .28 - t) / .15))
        return s.kedip(b)
    def lirik(s, x=0., y=0.): return {'mata_' + q: roty(x) @ rotx(-y) for q in s.kedip_}
    def mulut(s, b): return {'rahang': rotx(s.buka_mulut * (b - 1) - getattr(s, 'rapat', 0.) * (1 - min(b, 1)))}                      # b 0 = rapat, 1 = terbuka seperti pose ikat, > 1 lebih lebar
    def tambah_klip(s, nama, D, fn, loop=True): s.klip.append((nama, D, fn, loop)); return s
    def simpan(s, id_, nama=None, info=None, skala=1.):
        if skala != 1:
            for j in s.jala: j.V = j.V * skala
            import copy; rk = copy.copy(s.r); rk.pos = {n: p * skala for n, p in s.r.pos.items()}
            def kecil(f):
                def g(t):
                    W = {}
                    for n, w in f(t).items(): w = w.copy(); w[:3, 3] *= skala; W[n] = w
                    return W
                return g
            kl = [(n, D, kecil(f), l) for n, D, f, l in s.klip]
        else: rk, kl = s.r, s.klip
        d = os.environ.get('KELUAR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keluar')); os.makedirs(d, exist_ok=True); r = tulis_glb(os.path.join(d, id_ + '.glb'), rk, s.jala, kl, nama or s.nama, dict(nama=nama or s.nama, versi='3.0', **(info or {})), fps=getattr(s, 'fps', 30)); print(id_, r); return r
def jalur_pose(kunci_, loop=None):
    """[(t, {tulang: (rx, ry, rz), 'T:tulang': (x, y, z)})] -> fungsi(t) -> (R, T) halus."""
    ts = np.array([k[0] for k in kunci_], float); nm = sorted(set().union(*[set(k[1]) for k in kunci_])); f = {}
    for n in nm:
        X = np.array([np.pad(np.atleast_1d(np.asarray(k[1].get(n, 0.), float)), (0, 3))[:3] for k in kunci_])
        if loop: X[-1] = X[0]; f[n] = CubicSpline(ts, X, bc_type='periodic')
        else: f[n] = PchipInterpolator(ts, X)
    def g(t):
        t = min(max(t, ts[0]), ts[-1]); R, T = {}, {}
        for n, h in f.items():
            v = h(t)
            if n.startswith('T:'): T[n[2:]] = v
            else: R[n] = euler(v)
        return R, T
    return g
def gab(*Rs):
    """Gabungkan rotasi per tulang: hasil = R1 @ R2 ..."""
    out = {}
    for R in Rs:
        for n, v in (R or {}).items(): v = np.asarray(v, float); v = v if v.ndim == 2 else euler(np.atleast_1d(v)); out[n] = out[n] @ v if n in out else v
    return out

# ---------------------------------------------------------------- bulu, sisik, kulit
def helai_bulu(P, arah, sk=.0022, panjang=9., seed=1):
    """Serat bulu searah sumbu 'arah' (0 x, 1 y, 2 z)."""
    q = P / sk; q = q.copy(); q[:, arah] /= panjang; return bukit(q + .55 * np.stack([derau(P / (sk * 11), seed + 9 + i) for i in range(3)], 1) * np.where(np.arange(3) == arah, .1, 1.), 2, seed)
def kat_bulu(warna_fn, sk=.0022, kontras=.42, kasar=.88, kaki=None, panjang=9., relief=.0009, seed=1, badan=2, bercak=.10):
    """Bulu pendek: warna_fn(P, N, px, info) -> (n, 3) linear atau dict, diberi serat dan relief. kaki(P) -> 0..1 = arah serat tegak (kaki, dada)."""
    def serat(P):
        a = helai_bulu(P, badan, sk, panjang, seed)
        if kaki is None: return a
        w = np.clip(kaki(P), 0, 1); return a * (1 - w) + helai_bulu(P, 1, sk, panjang, seed + 3) * w
    def cat(P, N, px, info):
        h = serat(P); g = np.clip((h - .5) * 1.6, -1, 1); d = np.clip(sk * 1.6 / max(px, 1e-6), .35, 1); w = warna_fn(P, N, px, info); r = {}
        if isinstance(w, dict): r = w; w = r['warna']
        b = r.get('bulu', 1.); return dict(warna=np.clip(w * (1 + b * (kontras * g * d + bercak * fbm(P / (sk * 26), 3, seed + 5)))[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)) - .06 * g, .05, 1), logam=np.zeros(len(P)))
    return cat, (lambda P: relief * (serat(P) - .5))
def kat_kulit(warna_fn, sk=.02, kasar=.78, relief=.0016, kontras=.22, seed=2, regang=(1, 1, 1)):
    """Kulit tebal berkerut (gajah, badak, kuda nil)."""
    g = np.asarray(regang, float)
    def ker(P): Q = P / g; w = .6 * np.stack([derau(Q / (sk * 2.2), seed), derau(Q / (sk * 2.2), seed + 1), derau(Q / (sk * 2.2), seed + 2)], 1); q = Q / sk + w; return .62 * np.minimum(np.abs(derau(q, seed + 4)) * 2.2, 1) ** .6 + .38 * np.minimum(np.abs(derau(q * 2.6, seed + 7)) * 2.2, 1) ** .6
    def cat(P, N, px, info):
        k = ker(P); w = warna_fn(P, N, px, info); r = {}
        if isinstance(w, dict): r = w; w = r['warna']
        return dict(warna=np.clip(w * (1 - kontras + 1.4 * kontras * k + .12 * fbm(P / (sk * 6), 3, seed + 9))[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)) + .10 * (1 - k), .05, 1), logam=np.zeros(len(P)))
    return cat, (lambda P: relief * ker(P))
@njit(cache=True, fastmath=True)
def _acak3(i, j, k, s):
    h = (i * 374761393 + j * 668265263 + k * 2147483647 + s * 1274126177) & 0xffffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff; return ((h ^ (h >> 16)) & 0xffffff) / 16777216.
@njit(cache=True, fastmath=True, parallel=True)
def _voronoi(P, seed, acak):
    n = len(P); D1, D2, I = np.empty(n), np.empty(n), np.empty(n); o = .5 - acak / 2
    for q in prange(n):
        x, y, z = P[q]; i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z)); a, b, c = 1e9, 1e9, 0.
        for u in range(-1, 2):
            for v in range(-1, 2):
                for w in range(-1, 2):
                    p, r, s = i + u, j + v, k + w; dx, dy, dz = p + o + acak * _acak3(p, r, s, seed) - x, r + o + acak * _acak3(p, r, s, seed + 7) - y, s + o + acak * _acak3(p, r, s, seed + 13) - z; d = np.sqrt(dx * dx + dy * dy + dz * dz)
                    if d < a: b = a; a = d; c = _acak3(p, r, s, seed + 21)
                    elif d < b: b = d
        D1[q], D2[q], I[q] = a, b, c
    return D1, D2, I
def voronoi(P, seed=0, acak=.7): return _voronoi(np.ascontiguousarray(P, float), seed, float(acak))
def kat_sisik(warna_fn, sk=.012, kasar=.55, relief=.0012, kontras=.35, regang=(1, 1, 1), seed=3, tepi=.10, acak=.6):
    """Sisik/keping: sel voronoi dengan alur di antaranya."""
    g = np.asarray(regang, float)
    def cat(P, N, px, info):
        a, b, c = voronoi(P / (sk * g), seed, acak); e = np.clip((b - a) / tepi, 0, 1); w = warna_fn(P, N, px, info); r = {}
        if isinstance(w, dict): r = w; w = r['warna']
        return dict(warna=np.clip(w * ((1 - kontras * .7) + kontras * .7 * e + kontras * .5 * (c - .5))[:, None], 0, 1), kasar=np.clip(r.get('kasar', np.full(len(P), kasar)) + .15 * (1 - e), .05, 1), logam=np.zeros(len(P)))
    def tg(P): a, b, c = voronoi(P / (sk * g), seed, acak); return relief * np.clip((b - a) / (tepi * 1.8), 0, 1) ** .6
    return cat, tg

# ---------------------------------------------------------------- jumbai: helai pipih meruncing (surai, ekor, janggut, kumis) dengan bahan serat
_SR = {}
def bahan_serat(nama='serat', n=18, seed=3, kasar=.62, kontras=.8):
    """Bahan helai rambut/bulu: tekstur serat abu-abu x warna titik."""
    k = (nama, n, seed, kasar)
    if k in _SR: return _SR[k]
    H, W = 256, 64; y, x = np.mgrid[0:H, 0:W].astype(float); P = np.stack([x.ravel() / W * n, y.ravel() / H * 2.2, np.zeros(H * W)], 1); h = bukit(P, 3, seed).reshape(H, W); h = (h - h.min()) / np.ptp(h); c = np.clip(1 - kontras * (1 - h) ** 1.3, 0, 1); gx = np.gradient(nd.gaussian_filter(h, .7), axis=1) * 5.; N = np.stack([-gx, 0 * gx, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); _SR[k] = Bahan(nama, '#ffffff', kasar, 0., t_warna=jpeg(ke_srgb(np.repeat(c[..., None], 3, -1)), 82), t_normal=jpeg(N * .5 + .5, 85, 0), dua_sisi=True); return _SR[k]
def jumbai(titik, arah, panjang, lebar, warna, tebal=.14, n=5, lengkung=.5, jatuh=(0, -1, 0), seed=0, acak=.25, ujung=.06, warna2=None, bahan=None, atas=None, profil=None, gelap_pangkal=.75):
    """Banyak helai pipih bertekstur serat: titik (m x 3), arah tumbuh (m x 3), panjang/lebar/warna angka atau per helai. warna2 = warna ujung. atas = arah sisi lebar (normal helai) per helai."""
    rg = np.random.default_rng(seed); titik = np.atleast_2d(np.asarray(titik, float)); m = len(titik); arah = np.broadcast_to(np.asarray(arah, float), (m, 3)); L = np.broadcast_to(panjang, m).astype(float); w = np.broadcast_to(lebar, m).astype(float); jt = np.asarray(jatuh, float); lg = np.broadcast_to(lengkung, m); W1 = np.broadcast_to(lin(warna) if isinstance(warna, str) else np.asarray(warna, float), (m, 3)); W2 = W1 if warna2 is None else np.broadcast_to(lin(warna2) if isinstance(warna2, str) else np.asarray(warna2, float), (m, 3)); V, N, U, C, F = [], [], [], [], []; o = 0; t = np.linspace(0, 1, n + 1); sk = np.interp(t, *(profil or ([0, .18, .55, 1], [.6, 1., .82, ujung]))); at = None if atas is None else np.broadcast_to(np.asarray(atas, float), (m, 3))
    for i in range(m):
        d = satuan(arah[i] + rg.normal(size=3) * acak * .5); l = L[i] * (1 + rg.uniform(-acak, acak) * .8); P = [titik[i]]
        for k in range(n): q = lg[i] * (k + 1) / n; v = satuan(d * (1 - q) + jt * q * 1.3 + 1e-9); P.append(P[-1] + v * l / n)
        P = np.array(P); T = satuan_baris(np.gradient(P, axis=0)); up = at[i] if at is not None else np.cross(np.cross(d, jt) + 1e-6, d); up = satuan(up + rg.normal(size=3) * acak * .6); A = np.cross(T, up); A = satuan_baris(A); B = np.cross(A, T); hw = (w[i] / 2 * sk)[:, None]; f_ = 1 + rg.uniform(-.16, .16); u0 = rg.uniform(0, .5)
        for sg in (1., -1.):                                                    # dua sisi (depan, belakang) agar tetap padat
            e = B * sg * hw * tebal * 2
            for a_, uu in ((-1, 0.), (0, .25), (1, .5)): V.append(P + A * hw * a_ + (e if a_ == 0 else 0)); N.append(satuan_baris(B * sg + A * a_ * .55)); U.append(np.column_stack([np.full(n + 1, u0 + uu), t])); C.append((W1[i] * (1 - t[:, None]) + W2[i] * t[:, None]) * f_ * (gelap_pangkal + (1 - gelap_pangkal) * np.clip(t * 3, 0, 1))[:, None])
            r = np.arange(n)
            for a_ in range(2): p, q = o + a_ * (n + 1) + r, o + (a_ + 1) * (n + 1) + r; f = np.vstack([np.stack([p, q, q + 1], 1), np.stack([p, q + 1, p + 1], 1)]); F.append(f if sg > 0 else f[:, ::-1])
            o += 3 * (n + 1)
    V, N, U, C, F = np.vstack(V), np.vstack(N), np.vstack(U), np.vstack(C), np.vstack(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); b = (fn * N[F].sum(1)).sum(1) < 0; F[b] = F[b][:, ::-1]; return Jala(V, F, N, bahan or bahan_serat(), U, C=np.clip(C, 0, 1))

# ---------------------------------------------------------------- telinga, kuku, cakar, tanduk
def telinga(pangkal, ujung, lebar, cekung, hadap, tebal=.004, lentik=0., nt=14, nf=13, miring_ujung=0.):
    """Daun telinga kiri: dari pangkal ke ujung; lebar, cekung (rad busur) = profil [(t, nilai)]; hadap = arah bukaan. Hasil (luar, dalam) dua Jala."""
    A, B = np.asarray(pangkal, float), np.asarray(ujung, float); w = satuan(B - A); f = np.asarray(hadap, float); f = satuan(f - (f @ w) * w); s = np.cross(w, f); L = np.linalg.norm(B - A); t = np.linspace(0, 1, nt); wd = PchipInterpolator(*np.array(lebar, float).T)(t); ck = PchipInterpolator(*np.array(cekung, float).T)(t); ph = np.linspace(-.5, .5, nf); O_, I_ = np.zeros((nt, nf, 3)), np.zeros((nt, nf, 3))
    for i in range(nt):
        c = A + w * L * t[i] + f * lentik * np.sin(np.pi * t[i] * .5) ** 2 * L + s * miring_ujung * t[i] ** 2 * L; a = max(ck[i], .05); R = wd[i] / a
        for j, p in enumerate(ph): q = p * a; n = s * np.sin(q) - f * np.cos(q); P = c + s * R * np.sin(q) - f * (R * np.cos(q) - R * np.cos(a / 2)); th = tebal * (.35 + .65 * np.sqrt(max(1 - (2 * p) ** 4, 0))) * (1 - .55 * t[i]); O_[i, j] = P + n * th / 2; I_[i, j] = P - n * th / 2
    r = np.arange((nt - 1) * nf).reshape(nt - 1, nf)[:, :-1].ravel(); Fg = np.vstack([np.stack([r, r + 1, r + nf + 1], 1), np.stack([r, r + nf + 1, r + nf], 1)]); out = []
    for G, H, sg in ((O_, I_, 1), (I_, O_, -1)):
        V = G.reshape(-1, 3); F = Fg; n = normal_jala(V, F); 
        if (n * (V - H.reshape(-1, 3))).sum() < 0: F = F[:, ::-1]; n = -n
        # bibir: sambung setengah tebal ke sisi lain
        e = np.concatenate([np.arange(nt) * nf, (nt - 1) * nf + np.arange(nf), (np.arange(nt) * nf + nf - 1)[::-1]]); M_ = (V[e] + H.reshape(-1, 3)[e]) / 2; b = len(V); k = np.arange(len(e) - 1); F2 = np.vstack([np.stack([e[k], e[k + 1], b + k + 1], 1), np.stack([e[k], b + k + 1, b + k], 1)]); V2 = np.vstack([V, M_]); n2 = np.vstack([n, satuan_baris(M_ - V[e] + n[e] * 1e-4) * .8 + n[e] * .2]); fn = np.cross(V2[F2[:, 1]] - V2[F2[:, 0]], V2[F2[:, 2]] - V2[F2[:, 0]]); bad = (fn * n2[F2].sum(1)).sum(1) < 0; F2[bad] = F2[bad][:, ::-1]; out.append(Jala(V2, np.vstack([F, F2]), satuan_baris(n2), None))
    return out
def duri(jalur, r0, r1=.0005, sisi=12, n=5, elips=(1, 1), profil=None, atas=None):
    """Cakar/tanduk/taring: kerucut melengkung lewat titik-titik jalur."""
    P = haluskan_jalur(jalur, n) if len(jalur) > 2 else np.array([lerp(jalur[0], jalur[1], u) for u in np.linspace(0, 1, n * 2)]); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = d / d[-1]; sk = (r0 + (r1 - r0) * t) if profil is None else np.interp(t, *profil) * r0; return sapu(P, lingkaran(1., sisi, elips), skala=np.maximum(sk, 1e-5), tajam=80, atas=atas)
def cat_tanduk(warna='#6d6252', ujung=None, cincin=0., arah=1, sk=.01, kasar=.5, titik=None, panjang=1.):
    """Tanduk/kuku/cakar: serat memanjang; ujung lebih gelap/terang menurut jarak dari 'titik' pangkal."""
    a, b = lin(warna), lin(ujung or warna)
    def f(P, N, px, info): n = len(P); s = np.full(3, sk * .12); s[arah] = sk * 3; g = derau(P / s, 3); v = fbm(P / (sk * 2), 3, 7); t = np.zeros(n) if titik is None else np.clip(np.linalg.norm(P - np.asarray(titik, float) * np.where(np.sign(P[:, :1]) < 0, [[-1, 1, 1]], [[1, 1, 1]]), axis=1) / panjang, 0, 1); return dict(warna=np.clip(campur(np.tile(a, (n, 1)), b, t ** 1.5) * (1 + .16 * g + .16 * v)[:, None], 0, 1), kasar=np.clip(kasar + .1 * g, .1, 1), logam=np.zeros(n))
    return f
def kuku_kaki(c, w, depan, belakang, tinggi, belah=0., mancung=.25, segitiga=420, x_atas=.86):
    """Kuku (hoof) kiri: c = tengah telapak di tanah (x, 0, z); w = setengah lebar; belah = lebar celah (0 = kuku kuda). Hasil Jala."""
    c = np.asarray(c, float); H = tinggi; M = Medan(); m = mancung * H
    if belah <= 0: M.tambah(lorong([(c + (0, H * 1.0, -m), w * x_atas, depan * .80, belakang * .86, 2.3), (c + (0, H * .5, -m * .5), w * .94, depan * .92, belakang * .95, 2.3), (c + (0, 0, 0), w, depan, belakang, 2.4)], n=12))
    else:
        for sg in (-1, 1): M.tambah(lorong([(c + (sg * w * .47, H, -m), w * .43, depan * .74, belakang * .9, 2.2), (c + (sg * w * .50, H * .5, -m * .5), w * .47, depan * .9, belakang * .97, 2.2), (c + (sg * w * .50, 0, 0), w * .48 - belah * .25, depan, belakang, 2.2)], n=12), .001)
        M.kurang(kotak(c + (0, H * .3, depan * .6), (belah, H * 1.8, depan * 2.2), belah * .3), belah * .5)
    return dari_medan(M, max(w, depan) / 11, segitiga)
def kumis(titik, arah, panjang, warna='#f4f0e8', lebar=.0009, seed=1, lengkung=.18, tulang=None): return jumbai(titik, arah, panjang, lebar, warna, tebal=.5, n=5, lengkung=lengkung, seed=seed, acak=.12, ujung=.25, bahan=bahan_serat('kumis', 3, 5, .5, .2), gelap_pangkal=1.)

# ---------------------------------------------------------------- langkah berkaki empat
class Kaki:
    """Satu kaki pada bidang YZ: titik [H pangkal, K siku/lutut, A pergelangan/tumit, T bola kaki, U ujung] pada pose ikat. tekuk = arah tekuk K (+1 lutut ke depan, -1 siku ke belakang)."""
    def __init__(s, tulang, titik, tekuk): s.tl, s.P, s.tekuk = tulang, np.asarray(titik, float), tekuk; d = np.diff(s.P[:, 1:], axis=0); s.L = np.linalg.norm(d, axis=1); s.a0 = np.arctan2(d[:, 1], d[:, 0])
    def ik(s, H, U, a3, a4):
        """H = pangkal, U = sasaran ujung kaki (y, z). a3, a4 = simpangan sudut dunia ruas telapak dan jari. Hasil simpangan rotx dunia tiap ruas."""
        d4 = s.a0[3] + a4; d3 = s.a0[2] + a3; T = np.asarray(U) - s.L[3] * np.array([np.cos(d4), np.sin(d4)]); A = T - s.L[2] * np.array([np.cos(d3), np.sin(d3)]); e = A - H; L = np.hypot(*e); L1, L2 = s.L[0], s.L[1]; ds = (L1 + L2) * .045; m0 = L1 + L2 - ds
        if L > m0: q = m0 + ds * .985 * (1 - np.exp(-(L - m0) / ds)); e = e * q / L; L = q
        L = max(L, abs(L1 - L2) * 1.03); c = np.clip((L1 * L1 + L * L - L2 * L2) / (2 * L1 * L), -1, 1); b = np.arctan2(e[1], e[0]); a1 = b - s.tekuk * np.arccos(c); K = H + L1 * np.array([np.cos(a1), np.sin(a1)]); A2 = H + e; a2 = np.arctan2(A2[1] - K[1], A2[0] - K[0]); w = lambda q: (q + np.pi) % TAU - np.pi; return [w(a1 - s.a0[0]), w(a2 - s.a0[1]), a3, a4]
def jejak(u, duty, S, h):
    """Lintasan ujung kaki: (z, y, ayun 0..1, bagian tapak 0..1). Fase 0 = menapak di depan."""
    u = u % 1.
    if u < duty: return S * (.5 - u / duty), 0., 0., u / duty
    v = (u - duty) / (1 - duty); q = v * v * v * (v * (v * 6 - 15) + 10); a = S / duty * (1 - duty); z = -S / 2 + S * q + (-a * v * (1 - v) ** 3 + a * v ** 3 * (1 - v)) * .6; return z, h * np.sin(np.pi * v ** .8) ** 1.3, v, 1.
GAIT = {'jalan': (dict(bk=0., dk=.25, bn=.5, dn=.75), .64), 'trot': (dict(bk=0., dn=0., bn=.5, dk=.5), .46), 'derap': (dict(bk=0., bn=.11, dk=.44, dn=.55), .33), 'lompat': (dict(bk=0., bn=.06, dk=.46, dn=.54), .30), 'pace': (dict(bk=0., dk=.12, bn=.5, dn=.62), .62)}   # b belakang, d depan; k kiri, n kanan
class Berkaki4(Hewan):
    """Hewan berkaki empat: kerangka standar + mesin langkah."""
    def kaki4(s, depan, belakang, nama_depan=('lengan_atas_%s', 'lengan_bawah_%s', 'telapak_depan_%s', 'jari_depan_%s'), nama_belakang=('paha_%s', 'betis_%s', 'telapak_belakang_%s', 'jari_belakang_%s'), induk_depan='bahu_%s', induk_belakang='pinggul'):
        """depan/belakang = 5 titik kaki kiri [pangkal, siku/lutut, pergelangan/tumit, bola kaki, ujung jari]."""
        s.kk = {}; s.nd, s.nb = nama_depan, nama_belakang; s.pd, s.pb = (None if depan is None else np.asarray(depan, float)), (None if belakang is None else np.asarray(belakang, float))
        for kode, P, nm, ind, tk in (('d', depan, nama_depan, induk_depan, -1), ('b', belakang, nama_belakang, induk_belakang, 1)):
            if P is None: continue
            for q, sg in SISI.items():
                X = np.asarray(P, float) * (sg, 1, 1); par = ind % q if '%s' in ind else ind
                for i, n in enumerate(nm): s.r.tulang(n % q, par, X[i]); par = n % q
                s.kk[kode + ('n' if q == 'kanan' else 'k')] = Kaki([n % q for n in nm], X, tk)
        return s
    def tag_kaki(s, kode, q, lebar=.38): nm = [n % q for n in (s.nd if kode == 'd' else s.nb)]; P = s.pd if kode == 'd' else s.pb; return s.ruas_bobot(nm, P[4] * (SISI[q], 1, 1), lebar)
    def pose_kaki(s, R, T, sasaran):
        """Isi rotasi kaki dari sasaran {kode: (dz, dy, a3, a4)} (ujung kaki relatif pose ikat)."""
        W0 = s.r.fk(R, T)
        for kd, sas in sasaran.items():
            K = s.kk[kd]; p = s.r.induk[K.tl[0]]; H = (W0[p] @ np.append(K.P[0] - s.r.pos[p], 1))[:3]; dz, dy, a3, a4 = sas[:4]; a = K.ik(H[1:], K.P[4][1:] + (dy, dz), a3, a4); prev = W0[p][:3, :3]; lx = sas[4] if len(sas) > 4 else 0.
            for i, (n, w) in enumerate(zip(K.tl, a)): Rw = rotz(lx) @ rotx(w); R[n] = prev.T @ Rw; prev = Rw
        return R
    def langkah(s, u, gait='jalan', S=.4, h=.08, depan=(.30, .95, .9), belakang=(.30, .55, .6), Sd=None, hd=None, tapak=False, tumit=.5, rentang=(0., 0.)):
        """Sasaran kaki pada fase u. S = panjang langkah, h = angkatan; depan/belakang = (condong telapak saat menapak, lipatan saat mengayun, lipatan jari). tapak = berjalan dengan telapak penuh (beruang)."""
        fase, duty = GAIT[gait]; out = {}
        for kd, f in fase.items():
            if kd not in s.kk: continue
            dp = kd[0] == 'd'; S_ = (Sd or S) if dp else S; z, y, v, st = jejak(u + 1 - f, duty, S_, (hd or h) if dp else h); c, l, j = depan if dp else belakang; ay = 0 < v < 1; b = np.sin(np.pi * v ** .82) if ay else 0.; ak = ss((st - .70) / .30) if not ay else (1 - ss(v / .55)); cd = (-c * z / max(S_, 1e-6) if not tapak else 0.); a3 = cd + l * b * (1 - .55 * v) + (tumit * ak if tapak else 0.); a4 = j * b * (1 - .6 * v) + (.55 * ak if not tapak else 0.); out[kd] = (z + rentang[0 if dp else 1], y, a3, a4)
        return out
    def berdiri(s, R, T=None, geser=None, tambahan=None, lepas=()):
        """Pose berdiri: telapak diam di tanah; geser = {kode: (dz, dy, a3, a4)}; tambahan = rotasi sesudah IK (digabung); lepas = kode kaki yang tidak diatur IK."""
        R = dict(R); T = T or {}; s.pose_kaki(R, T, {k: (geser or {}).get(k, (0., 0., 0., 0.)) for k in s.kk if k not in lepas}); R = gab(R, tambahan) if tambahan else R; return s.fk(R, T)
def gelombang(nm, t, D, amp, sumbu_=1, k=1, fase=.5, naik=1.):
    """Ayunan berombak pada rantai tulang (ekor, leher): amp rad pangkal, bertambah 'naik' kali di ujung."""
    R = {}
    for i, n in enumerate(nm): a = amp * (1 + (naik - 1) * i / max(len(nm) - 1, 1)) * np.sin(TAU * (k * t / D) - fase * i); v = [0, 0, 0]; v[sumbu_] = a; R[n] = euler(v)
    return R
