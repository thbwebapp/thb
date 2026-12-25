"""pakaian.py v3.2.3 - pakaian nyata dari medan jarak tubuh: kaus, kemeja, jas, celana, rok, sepatu, dan pelengkap.
Setiap pakaian = permukaan sendiri dengan keliman (tepi bergulung), lipatan kain, jahitan, dan bobot kulit dari tubuh."""
from rambut import *
from medan import _kisi
from numba import njit, prange

@njit(cache=True, fastmath=True, parallel=True)
def _sumbu_lengan(P, A, B, C):
    """Koordinat lengan (u, r, sudut) untuk dua sisi: indeks 0 = kanan (x < 0), 1 = kiri."""
    n = len(P); U, R, T = np.empty(n), np.empty(n), np.empty(n)
    for q in prange(n):
        i = 1 if P[q, 0] > 0 else 0; a, b, c = A[i], B[i], C[i]; e1x, e1y, e1z = b[0] - a[0], b[1] - a[1], b[2] - a[2]; e2x, e2y, e2z = c[0] - b[0], c[1] - b[1], c[2] - b[2]; l1 = np.sqrt(e1x * e1x + e1y * e1y + e1z * e1z); l2 = np.sqrt(e2x * e2x + e2y * e2y + e2z * e2z)
        x, y, z = P[q, 0], P[q, 1], P[q, 2]; t1 = ((x - a[0]) * e1x + (y - a[1]) * e1y + (z - a[2]) * e1z) / (l1 * l1); t2 = ((x - b[0]) * e2x + (y - b[1]) * e2y + (z - b[2]) * e2z) / (l2 * l2); u1 = min(t1, 1.); u2 = max(t2, 0.)
        d1 = np.sqrt((x - a[0] - u1 * e1x) ** 2 + (y - a[1] - u1 * e1y) ** 2 + (z - a[2] - u1 * e1z) ** 2); d2 = np.sqrt((x - b[0] - u2 * e2x) ** 2 + (y - b[1] - u2 * e2y) ** 2 + (z - b[2] - u2 * e2z) ** 2)
        vx, vy, vz = e1y * e2z - e1z * e2y, e1z * e2x - e1x * e2z, e1x * e2y - e1y * e2x; vl = np.sqrt(vx * vx + vy * vy + vz * vz); vx /= vl; vy /= vl; vz /= vl; t = .5 + (d1 - d2) / .06; t = 0. if t < 0 else (1. if t > 1 else t); t = t * t * (3 - 2 * t)
        U[q] = u1 * (1 - t) + (1 + u2) * t; R[q] = min(d1, d2); ax, ay, az = e1x / l1, e1y / l1, e1z / l1; bx, by, bz = e2x / l2, e2y / l2, e2z / l2
        wx = (ay * vz - az * vy) * (1 - t) + (by * vz - bz * vy) * t; wy = (az * vx - ax * vz) * (1 - t) + (bz * vx - bx * vz) * t; wz = (ax * vy - ay * vx) * (1 - t) + (bx * vy - by * vx) * t; ox, oy, oz = x - b[0], y - b[1], z - b[2]; T[q] = np.arctan2(ox * wx + oy * wy + oz * wz, ox * vx + oy * vy + oz * vz)
    return U, R, T
@njit(cache=True, fastmath=True, parallel=True)
def _sumbu_kaki(P, A, B, C):
    n = len(P); U, R, T = np.empty(n), np.empty(n), np.empty(n)
    for q in prange(n):
        i = 1 if P[q, 0] > 0 else 0; a, b, c = A[i], B[i], C[i]; y = P[q, 1]; t1 = min(max((a[1] - y) / (a[1] - b[1]), 0.), 1.); t2 = min(max((b[1] - y) / (b[1] - c[1]), 0.), 1.4); dx = P[q, 0] - (a[0] + t1 * (b[0] - a[0]) + t2 * (c[0] - b[0])); dz = P[q, 2] - (a[2] + t1 * (b[2] - a[2]) + t2 * (c[2] - b[2]))
        U[q] = t1 + t2; R[q] = np.sqrt(dx * dx + dz * dz); T[q] = np.arctan2(dx * (1. if i else -1.), dz)
    return U, R, T

def kisi_garmen(o, g, h=.0060, detail=True):
    """Medan pakaian (sudah dipotong tepinya) disimpan sebagai kisi supaya pelacakan permukaan cepat."""
    if '_kisi' in g: return g['_kisi']
    k = o.mm * 1000; h = h * k; blok = 5; M, gf = g['medan'], g['g']; a, b = M.kotak(); lo, hi = a - 4 * h, b + 4 * h; n = (np.ceil((hi - lo) / (h * blok)).astype(int) + 1) * blok + 1; nc = (n - 1) // blok; H = h * blok; cx = [lo[i] + (np.arange(nc[i]) + .5) * H for i in range(3)]; C = np.stack(np.meshgrid(*cx, indexing='ij'), -1).reshape(-1, 3); d = np.maximum(M.nilai(C, detail=False), gf(C)).reshape(nc); aktif = np.abs(d) < H * 1.7
    vol = np.repeat(np.repeat(np.repeat(np.clip(d, -H, 2 * H), blok, 0), blok, 1), blok, 2); vol = np.pad(vol, ((0, 1),) * 3, mode='edge'); node = np.zeros(n, bool)
    for i, j, l in np.argwhere(aktif): node[i * blok:(i + 1) * blok + 1, j * blok:(j + 1) * blok + 1, l * blok:(l + 1) * blok + 1] = True
    P = lo + np.argwhere(node) * h; vol[node] = np.maximum(M.nilai(P, detail=detail), gf(P)); g['_kisi'] = (np.ascontiguousarray(vol), lo, h); return g['_kisi']
def kisi_penuh(o, g):
    """Kisi pakaian tanpa potongan tepi (dasar untuk lapisan di atasnya)."""
    if '_penuh' not in g: q = dict(medan=g['medan'], g=lambda P: g['g'](P) - .014 * o.mm * 1000); g['_penuh'] = kisi_garmen(o, q, .0075, False)
    return g['_penuh']
def nilai_kisi(K, P): return _kisi(np.ascontiguousarray(P, float), *K)

class Busana:
    """Ukuran dan medan tubuh untuk membuat pakaian."""
    def __init__(s, o):
        s.o = o; d = o.d; r = o.r; J = o.J; k = s.k = o.mm * 1000; f = d['F'][o.grup('helper-tights')]; f = np.vstack([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); f = f[(f[:, 0] != f[:, 2]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 1])]; u, F = np.unique(f, return_inverse=True); F = F.reshape(-1, 3); V = o.V[u]; W = o.Wb[u]
        E = tepi_terbuka(F); lab = -np.ones(len(V), int); nx = dict(E.tolist()); nl = 0; Vt, Wt, Ft = [V], [W], [F]; n = len(V)
        for a in list(nx):
            if lab[a] >= 0: continue
            loop = [a]; b = nx.get(a)
            while b is not None and b != a and len(loop) < 5000: loop.append(b); b = nx.get(b)
            lab[loop] = nl; nl += 1; Vt.append(V[loop].mean(0)[None]); Wt.append(W[loop].mean(0)[None]); L = np.array(loop); Ft.append(np.stack([np.roll(L, -1), L, np.full(len(L), n)], 1)); n += 1
        V, W, F = np.vstack(Vt), np.vstack(Wt), np.vstack(Ft); s.V0, s.F0 = V, F; s.kisi = medan_jala(V, F, .006 * k, .05, .09, .0065 * k)
        m = (V[F[:, 1]] + V[F[:, 2]] + V[F[:, 0]]) / 3; s.SV = np.vstack([V, m] + [(V[F[:, i]] + V[F[:, (i + 1) % 3]]) / 2 for i in range(3)]); s.SW = np.vstack([W, (W[F[:, 0]] + W[F[:, 1]] + W[F[:, 2]]) / 3] + [(W[F[:, i]] + W[F[:, (i + 1) % 3]]) / 2 for i in range(3)]); s.pohon = cKDTree(s.SV)
        s.L = [i for i, b in enumerate(r.nama) if b.startswith(('lengan', 'tangan', 'ibu', 'telunjuk', 'jari_', 'keling'))]; s.awS = s.SW[:, s.L].sum(1); s.p = {q: (r.pos['lengan_atas_' + q], r.pos['lengan_bawah_' + q], r.pos['tangan_' + q]) for q in SISI}; s.pk = {q: (r.pos['paha_' + q], r.pos['betis_' + q], r.pos['kaki_' + q]) for q in SISI}
        aw = W[:, s.L].sum(1) < .3; P = s.SV[s.awS < .3]; Y = np.arange(.42 * o.tinggi, min(.90 * o.tinggi, P[:, 1].max() - .02 * k), .006 * o.tinggi); s.Y = Y; s.rx = np.zeros(len(Y)); s.zf = np.zeros(len(Y)); s.zb = np.zeros(len(Y))
        for i, y in enumerate(Y): q = P[np.abs(P[:, 1] - y) < .016 * k]; s.rx[i], s.zf[i], s.zb[i] = np.abs(q[:, 0]).max(), q[:, 2].max(), q[:, 2].min()
        from scipy.ndimage import gaussian_filter1d as g1
        for a in ('rx', 'zf', 'zb'): setattr(s, a, g1(getattr(s, a), 2.0))
        s.y_leher = J['joint-neck'][1]; s.y_bahu = J['joint-l-shoulder'][1]; s.y_pinggul = J['joint-l-upper-leg'][1]; i = (Y > s.y_pinggul + .10 * k) & (Y < s.y_pinggul + .30 * k); s.y_pinggang = Y[i][np.argmin(s.rx[i])]; j = (Y > s.y_pinggang + .06 * k) & (Y < s.y_bahu - .02 * k); s.y_dada = Y[j][np.argmax(s.zf[j] - s.zb[j])]; s.y_ketiak = s.y_bahu - .085 * k; s.y_sela = s.y_pinggul - .115 * k
    def aw(s, P):
        """Keanggotaan lengan 0..1 (dari kisi yang sudah dihitung)."""
        if not hasattr(s, '_gaw'):
            h = .010 * s.k; o = s.kisi.lo; n = np.ceil((s.kisi.hi - o) / h).astype(int) + 1; G = np.stack(np.meshgrid(*[o[i] + np.arange(n[i]) * h for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d, i = s.pohon.query(G, k=4, workers=-1); from scipy.ndimage import gaussian_filter; s._gaw = (np.ascontiguousarray(gaussian_filter(s.awS[i].mean(1).reshape(n), 1.3)), o, h)
        G, o, h = s._gaw; hi = o + (np.array(G.shape) - 1.01) * h; return _kisi(np.ascontiguousarray(np.clip(P, o, hi)), G, o, h)
    def lengan(s, P):
        """(u, r, sudut): u 0 bahu, 1 siku, 2 pergelangan (bisa lebih); r jarak ke sumbu; sudut keliling."""
        a, b, c = [np.array([s.p[q][i] for q in ('kanan', 'kiri')]) for i in range(3)]; return _sumbu_lengan(np.ascontiguousarray(P, float), a, b, c)
    def kaki(s, P):
        """(u, r, sudut): u 0 pangkal paha, 1 lutut, 2 mata kaki."""
        a, b, c = [np.array([s.pk[q][i] for q in ('kanan', 'kiri')]) for i in range(3)]; return _sumbu_kaki(np.ascontiguousarray(P, float), a, b, c)
    def bobot(s, P, k=6): d, i = s.pohon.query(P, k=k); w = 1 / np.maximum(d, 2e-3) ** 2; w /= w.sum(1, keepdims=True); return np.einsum('nk,nkb->nb', w, s.SW[i])
    def bobot_rok(s, P, lebar=.15, betis=1., mulai=.02):
        """Bobot kain yang menggantung dari pinggul: halus antara kedua paha, ikut betis di bawah lutut."""
        k = s.k; W = s.bobot(P); r = s.o.r.idx; t = ss(.5 + P[:, 0] / (2 * lebar * k)); f = ss((s.y_pinggul + .05 * k - P[:, 1]) / (.17 * k)); yk = s.pk['kiri'][1][1]; b = betis * ss((yk + .06 * k - P[:, 1]) / (.12 * k)); H = np.zeros_like(W); H[:, r['pinggul']] = 1 - f
        for q, w in (('kanan', 1 - t), ('kiri', t)): H[:, r['paha_' + q]] = f * w * (1 - b); H[:, r['betis_' + q]] = f * w * b
        m = ss((s.y_pinggul + (.07 + mulai) * k - P[:, 1]) / (.07 * k)) * (s.aw(P) < .4); return W * (1 - m)[:, None] + H * m[:, None]
    def leher(s, dalam=0., belakang=0., lebar=0.):
        """Bidang lubang leher bulat: > 0 di atas bidang (dibuang)."""
        k = s.k; a = np.array([0, s.o.J['joint-l-clavicle'][1] + .030 * k - dalam, s.o.J['joint-neck'][2] + .075 * k]); b = np.array([0, s.y_leher + .006 * k - belakang, s.o.J['joint-neck'][2] - .072 * k]); e = satuan(b - a); n = np.array([0, e[2], -e[1]]); n = n if n[1] > 0 else -n
        zc = s.o.J['joint-neck'][2] + .004 * k; r0 = .080 * k + lebar
        return lambda P: smin((P - a) @ n, r0 - np.hypot(P[:, 0] * .86, (P[:, 2] - zc) * .92), .012 * k)
    def selubung(s, y0, y1, longgar, ikut, p=2.35, kembang=0., belakang=1., pinggang=None):
        """Bentuk badan baju yang jatuh dari dada (y1) ke tepi bawah (y0). ikut 1 = mengikuti badan, 0 = lurus seperti tirai."""
        Y = s.Y; m = (Y >= y0 - .12) & (Y <= y1); y = Y[m]; X = s.rx[m]; A = s.zf[m]; B = -s.zb[m]; c = lambda a: np.maximum.accumulate(a[::-1])[::-1]
        rx = X * ikut + c(X) * (1 - ikut); a = A * ikut + c(A) * (1 - ikut); b = B * ikut + c(B) * (1 - ikut) * belakang + B * (1 - ikut) * (1 - belakang); q = np.clip((y1 - y) / max(y1 - y0, .01), 0, 1.3); e = (longgar + kembang * q) * ss(q / .55) - .040 * s.k * (1 - ss(q / .42))
        rx, a, b = rx + e, a + e, b + e * .8
        if pinggang is not None: t = ss((pinggang + .115 * s.k - y) / (.105 * s.k)); rx, a, b = rx * (1 - t) + (X - .020 * s.k) * t, a * (1 - t) + (A - .020 * s.k) * t, b * (1 - t) + (B - .020 * s.k) * t
        def fn(P):
            yy = P[:, 1]; Rx, a_, b_ = np.interp(yy, y, rx), np.interp(yy, y, a), np.interp(yy, y, b); zc = (a_ - b_) / 2; rz = (a_ + b_) / 2; u = np.abs(P[:, 0]) / Rx; w = np.abs(P[:, 2] - zc) / rz; rho = (u ** p + w ** p) ** (1 / p); g = np.sqrt((u ** (p - 1) / Rx) ** 2 + (w ** (p - 1) / rz) ** 2) * np.maximum(rho, 1e-6) ** (1 - p); return np.maximum((rho - 1) / np.maximum(g, 1e-6), np.maximum(yy - y1, y0 - .10 - yy))
        r = max(rx.max(), a.max(), b.max()) + .01; return bebas(fn, (-r, y0 - .11, -r), (r, y1 + .01, r))

# ---------------------------------------------------------------- bahan kain (warna)
def anyaman(P, N, px, k=1., skala=.0011):
    """Variasi halus benang."""
    return 1 + .045 * fbm(P / (.030 * k), 3, 77) + .05 * derau(P / (max(skala, px * 1.1) * k), 5)
def lipat_warna(rel, kuat=.10): return 1 + kuat * np.clip(rel, -1, 1)
def kain(warna, kasar=.88, motif=(), jahit=(), tenun=.05, k=1.):
    """Fungsi cat kain. motif = [(fn(P, info) -> jarak (m, < 0 = dicat), warna[, kasar[, logam]])]; jahit = [fn(P, info) -> jarak garis jahitan]."""
    w0 = lin(warna) if isinstance(warna, str) else np.asarray(warna)
    def cat(P, N, px, info):
        n = len(P); c = np.tile(w0, (n, 1)); ks = np.full(n, kasar); lg = np.zeros(n)
        for m in motif:
            a = topeng(m[0](P, info), px, 1.4); wm = m[1](P, info) if callable(m[1]) else (lin(m[1]) if isinstance(m[1], str) else m[1]); c = campur(c, wm, a)
            if len(m) > 2 and m[2] is not None: ks = campur(ks, m[2], a)
            if len(m) > 3: lg = campur(lg, m[3], a)
        c = c * (1 + .5 * tenun * fbm(P / (.028 * k), 3, 77) + tenun * derau(P / (max(.0012, px * 1.05) * k), 5))[:, None]
        for j in jahit:
            q = j(P, info); q = q if isinstance(q, tuple) else (q, None); a = np.exp(-(q[0] / (.0011 * k + px * .6)) ** 2); halus_ = px < .0011 * k; put = np.clip(np.sin(q[1] * 2 * np.pi / (.0052 * k)) * 2 + .6, 0, 1) if (halus_ and q[1] is not None) else .35; c = c * (1 - (.30 if halus_ else .20) * a * (1 - put * .75))[:, None] + (.05 * a * put)[:, None] * (c + .10)
        return dict(warna=c, kasar=ks, logam=lg)
    return cat

def lipatan_badan(B, kuat=1., ikat=None, seed=5):
    """Lipatan kain badan dan lengan. ikat = tinggi sabuk/karet (kerutan)."""
    k = B.k
    def h(P):
        y = P[:, 1]; ph = np.arctan2(P[:, 0], P[:, 2] - .02); a = B.aw(P); U, R, A = B.lengan(P); q = np.clip((B.y_dada - y) / max(B.y_dada - B.y_pinggul, .05), 0, 1.3); w = .35 * derau(P / (.10 * k), seed + 3)
        t = .0030 * q * (bukit(np.stack([ph * 2.3 + w, y / (.42 * k) + w, ph * 0], 1), 2, seed) - .55) + .0016 * (bukit(np.stack([ph * 1.6 + y / (.20 * k), y / (.085 * k) - .5 * ph + w, ph * 0], 1), 2, seed + 1) - .5) * np.clip(1.2 - np.abs(y - B.y_pinggang) / (.16 * k), .15, 1)
        if ikat is not None: t = t + .0034 * np.exp(-((y - ikat - .018 * k) / (.034 * k)) ** 2) * (bukit(np.stack([ph * 4.2 + w, y / (.10 * k), ph * 0], 1), 2, seed + 2) - .45)
        s = np.exp(-((U - 1) / .20) ** 2); g = np.exp(-((U - 1.88) / .13) ** 2); b = np.exp(-((U - .10) / .16) ** 2); l = (.0038 * s + .0026 * g + .0009) * (bukit(np.stack([A * .55 + .3 * w, U * 9.5 + .45 * np.sin(A + 1.2) + w, A * 0], 1), 2, seed + 4) - .52) + .0026 * b * (bukit(np.stack([A * 1.1, U * 4 + A * .6 + w, A * 0], 1), 2, seed + 5) - .5)
        return kuat * k * (t * (1 - a) + l * a)
    return h
def lipatan_kaki(B, y_hem, kuat=1., lutut=1., tumpuk=1., seed=11):
    k = B.k
    def h(P):
        U, R, A = B.kaki(P); y = P[:, 1]; w = .4 * derau(P / (.09 * k), seed + 3); l = lutut * .0042 * np.exp(-((U - 1.02) / .15) ** 2) * (.55 + .45 * np.cos(A - np.pi)); t = tumpuk * .0048 * np.exp(-np.clip(y - y_hem, 0, 9) / (.060 * k)); s = .0036 * np.exp(-((y - B.y_sela - .02 * k) / (.075 * k)) ** 2) * np.clip(np.cos(A), 0, 1)
        return kuat * k * ((l + t + .0008) * (bukit(np.stack([A * .6 + .4 * w, y / (.030 * k) + .8 * np.sin(A) + w, A * 0], 1), 2, seed) - .5) + s * (bukit(np.stack([A * 1.6 + y / (.07 * k), y / (.050 * k) - A + w, A * 0], 1), 2, seed + 1) - .5) + .0013 * (bukit(np.stack([A * 1.5 + w, y / (.45 * k), A * 0], 1), 2, seed + 2) - .5))
    return h

def pasang_kain(o, nama, M, g, segitiga, cat, B, res=.0056, tebal=.0032, dalam=.016, hilang=.034, kepadatan=1., tinggi=None, bobot=None, info=None, tepi=None, buka=None, lo=None, hi=None, sembunyi=None, N_asal=False, halus_bobot=2):
    """Bentuk jala dari medan M, potong dengan g(P) < 0, beri keliman, bobot, dan daftarkan sebagai pakaian."""
    k = B.k; V, F = jala_medan(M, res * k, lo, hi); V, F, = potong(V, F, lambda P: g(P) - .010 * k); V, F = bersihkan(V, F); V, F = kurangi(V, F, segitiga); V = tempel(V, M, 2, maks=.006); F = arah_luar(V, F, M); V, F = potong(V, F, g); V, F = bersihkan(V, F, 2e-5); V, F = buang_serpihan(V, F)
    N = M.normal(V, h=.0022 * k); Wb = (bobot or B.bobot)(V); Wb = haluskan_bobot(Wb, F, halus_bobot) if halus_bobot else Wb; m, f, uv = uv_buka(V, F, N, **(buka or {})); J, W = empat(Wb[m]); j = Jala(V[m], f, N[m], None, None, J, W); ekor = keliman_uv(V, F, N, m, f, tebal * k, dalam * k, pilih=tepi)
    if ekor: ekor['J'], ekor['W'] = J[ekor['asal']], W[ekor['asal']]
    def cat2(P, Nn, px, i): c = cat(P, Nn, px, i); return c
    def smb(X): d = M.nilai(X, detail=False); return (g(X) < -hilang * k) & (d < .004 * k)
    gm = dict(nama=nama, sembunyi=sembunyi or smb, jala=[dict(j=j, cat=cat2, medan=M, tinggi=tinggi, kepadatan=kepadatan, uv=uv, info=dict(info or {}), ekor=ekor)], medan=M, g=g, loop=(V, F, N)); o.garmen.append(gm); return gm

def atasan(o, warna='#3d74b8', lengan=.55, leher=('bulat', .0), y_hem=None, tebal=.006, longgar=.012, ikut=.35, kembang=.004, ujung_lengan=.0, motif=(), jahit=(), lipat=1., masuk=False, segitiga=3400, kasar=.9, nama='baju', tambah=None, relief=None, belah=None, tebal_lengan=None, kepadatan=1., ikat=None, tenun=.05, hem_fn=None, potong_lain=None, tinggi_leher=0., lapis=(), jarak_lapis=.0045, bobot=None, res=.0056, ketiak=.33, sel=None):
    """Baju: lengan 0..2 (0 tanpa lengan, 1 siku, 2 pergelangan); leher ('bulat', dalam), ('v', dalam, lebar), ('sabrina', ...); masuk = dimasukkan ke celana."""
    B = o.B if hasattr(o, 'B') else Busana(o); o.B = B; k = B.k; yh = y_hem if y_hem is not None else (B.y_pinggang - .035 * k if masuk else B.y_pinggul - .055 * k); M = Medan(); tl = tebal if tebal_lengan is None else tebal_lengan
    dl = [bebas(lambda P, K_=kisi_penuh(o, g): nilai_kisi(K_, P) - jarak_lapis * k, g['medan'].kotak()[0] - .02, g['medan'].kotak()[1] + .02) for g in lapis]
    def kulit(P): a = B.aw(P); return Medan().tambah(B.kisi).nilai(P) - (tebal * (1 - a) + tl * a) * k
    M.tambah(bebas(kulit, B.kisi.lo + .05, B.kisi.hi - .05)); M.tambah(sel or B.selubung(yh, B.y_ketiak - .01 * k, longgar * k, ikut, kembang=0. if masuk else kembang * k, pinggang=B.y_pinggang + .004 * k if masuk else None), .028 * k)
    for q in dl: M.tambah(q, .006 * k)
    if ujung_lengan and lengan > .3:                                # lengan longgar
        for q in SISI:
            a, b, c = B.p[q]; ul = min(lengan, 2.); ti = [a + (b - a) * .30, b] + ([b + (c - b) * (ul - 1)] if ul > 1 else []); 
            if ul <= 1: ti[1] = a + (b - a) * (ul + .05)
            r0 = .052 * k; jr = np.linspace(r0, (.046 if ul > 1.5 else .052) * k + ujung_lengan * k, len(ti)); M.tambah(rantai(ti, jr), .02 * k)
    if tambah: tambah(M, B)
    M.geser(lipatan_badan(B, lipat, ikat=B.y_pinggang + .004 * k if masuk else ikat))
    if relief: M.geser(lambda P: relief(P, B))
    lg = B.leher(leher[1] * k if len(leher) > 1 else 0., lebar=(leher[2] * k if leher[0] == 'bulat' and len(leher) > 2 else 0.))
    def g(P):
        a = B.aw(P); U, R, _ = B.lengan(P); L = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); y = P[:, 1]; hem = (hem_fn(P) if hem_fn else yh) - y; n = lg(P) - tinggi_leher * k
        if leher[0] == 'v': yv = B.o.J['joint-l-clavicle'][1] - leher[1] * k; n = np.maximum(n, np.where(P[:, 2] > 0, smin((y - yv - np.abs(P[:, 0]) * leher[2]) * .6, .072 * k - np.abs(P[:, 0]), .006 * k), -1.))
        n = np.where((np.abs(P[:, 0]) < .16 * k) & (y > B.y_ketiak - .12 * k), n, -1.); s = np.where((a > .45) & (U > .10), (U - lengan) * L, -1.) if lengan > .05 else np.where(np.abs(P[:, 0]) > .06 * k, (a - ketiak) * .12 * k, -1.); q = np.maximum(np.where(a > .55, -1., hem), np.maximum(n, s))
        if potong_lain: q = np.maximum(q, potong_lain(P, B))
        return q
    def jh(P, info):                                                # jahitan keliman
        U, _, A = B.lengan(P); L = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); a = B.aw(P); return np.where(a > .5, np.abs((U - lengan) * L + .018 * k), np.abs(yh - P[:, 1] + .020 * k) if not masuk else 1.), P[:, 0] + P[:, 2]
    gm = pasang_kain(o, nama, M, g, segitiga, kain(warna, kasar, motif, (jh,) + tuple(jahit), tenun, k), B, kepadatan=kepadatan, bobot=bobot, res=res, hilang=.058); gm['menutupi'] = list(lapis); gm['sembunyi'] = lambda X: (g(X) < -np.where(B.aw(X) > .45, .058, .028) * k) & (M.nilai(X, detail=False) < .004 * k); return gm

def celana(o, warna='#2f3e5c', y_hem=None, tebal=.0065, lurus=.5, ujung=.062, y_atas=None, motif=(), jahit=(), lipat=1., segitiga=2900, kasar=.88, nama='celana', tambah=None, relief=None, saku=True, tenun=.06, kepadatan=1., longgar=0., resleting=True, tumpuk=1.):
    """Celana panjang/pendek. lurus 0..1 = seberapa lurus jatuhnya di bawah lutut, ujung = jari-jari lubang kaki."""
    B = o.B if hasattr(o, 'B') else Busana(o); o.B = B; k = B.k; ya = y_atas if y_atas is not None else B.y_pinggang + .005 * k; pj = y_hem is None; yh = (.060 * k + o.sol * .4) if pj else y_hem; M = Medan(); M.tambah(bebas(lambda P: Medan().tambah(B.kisi).nilai(P) - (tebal + .0055 * np.clip((P[:, 1] - ya + .09 * k) / (.05 * k), 0, 1) + longgar * np.clip((B.y_sela - P[:, 1]) / (.25 * k), 0, 1)) * k, B.kisi.lo + .05, B.kisi.hi - .05))
    for q in SISI:
        a, b, c = B.pk[q]; yb = yh - .03 * k
        def tt(y): t1 = np.clip((a[1] - y) / (a[1] - b[1]), 0, 1); t2 = np.clip((b[1] - y) / (b[1] - c[1]), 0, 1.6); return a + t1 * (b - a) + t2 * (c - b)
        ys = [y for y in (b[1] + .10 * k, b[1], b[1] - .12 * k, b[1] - .26 * k) if y > yb + .03] + [yb]; rk = .056 * k; ti = [tt(y) + (0, 0, -.012 * k * np.clip((b[1] - y) / (.25 * k), 0, 1)) for y in ys]; jr = [(rk * (1 - lurus) + (ujung * k + .010 * k) * lurus) if y >= b[1] - .01 else ujung * k * (.35 + .65 * lurus) + .038 * k * (1 - lurus) * .6 for y in ys]
        if len(ti) > 1 and lurus > 0: M.tambah(rantai(ti, jr), .022 * k)
    if pj:
        for q, sg in SISI.items(): c = B.pk[q][2]; M.tambah(elips(c + (sg * .004 * k, .004 * k, .034 * k), np.array([.050, .058, .062]) * k), .03 * k)      # ruang untuk punggung sepatu
    if tambah: tambah(M, B)
    M.geser(lipatan_kaki(B, yh, lipat, tumpuk=tumpuk if pj else .35))
    def rel(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; h = np.zeros(len(P)); dp = z > .02
        if resleting: h += .0011 * k * np.clip(1 - np.abs(x - .012 * k) / (.017 * k), 0, 1) ** .4 * dp * np.clip((y - (B.y_sela + .035 * k)) / (.01 * k), 0, 1) * np.clip((ya - .02 * k - y) / (.01 * k), 0, 1)
        h += .0014 * k * np.clip((y - (ya - .036 * k)) / (.0025 * k), 0, 1)
        return h
    M.geser(rel)
    if relief: M.geser(lambda P: relief(P, B))
    def g(P): a = B.aw(P); return np.maximum(np.maximum(P[:, 1] - ya, yh - P[:, 1]), np.where(a > .5, .05, -1.))
    def j1(P, info): U, R, A = B.kaki(P); return np.where(P[:, 1] < B.y_sela + .10 * k, np.abs(np.sin(A - 1.571)) * .08 * k * (np.cos(A - 1.571) > 0) + 9 * (np.cos(A - 1.571) <= 0), 1.), P[:, 1]
    def j2(P, info): return np.abs(P[:, 1] - yh - .022 * k), P[:, 0] + P[:, 2]
    def j3(P, info): return np.where(P[:, 2] > 0, np.abs(np.hypot(np.abs(P[:, 0]) - .175 * k, P[:, 1] - (ya - .035 * k)) - .068 * k) + 9 * ((P[:, 1] > ya - .037 * k) | (np.abs(P[:, 0]) < .08 * k)), 1.), P[:, 1] * 1.4
    def j4(P, info): return np.abs(P[:, 1] - (ya - .037 * k)), P[:, 0] + P[:, 2]
    return pasang_kain(o, nama, M, g, segitiga, kain(warna, kasar, motif, ((j1, j2, j4) + ((j3,) if saku else ())) + tuple(jahit), tenun, k), B, kepadatan=kepadatan)

# ---------------------------------------------------------------- sepatu, kaus kaki
def telapak(o, B):
    """Medan kaki halus (tanpa jari) dari baju ketat bantu."""
    if hasattr(B, '_kaki'): return B._kaki
    V, F = B.V0, B.F0; m = (V[F][:, :, 1] < B.pk['kiri'][2][1] + .10 * B.k).all(1); u, r = np.unique(F[m], return_inverse=True); B._kaki = medan_jala(V[u], r.reshape(-1, 3), .0042 * B.k, .03, .05, .0062 * B.k); return B._kaki

def sepatu(o, jenis='kets', warna='#f0efe9', warna2='#3a63b0', sol='#f4f3ee', tali='#ffffff', tinggi=None, segitiga=1500, kasar=.6, nama='sepatu', kepadatan=1.25):
    """jenis: 'kets', 'pantofel', 'bot', 'datar' (selop/balet), 'sandal', 'karet' (bot karet)."""
    B = o.B if hasattr(o, 'B') else Busana(o); o.B = B; k = B.k; ks = telapak(o, B); sl = o.sol; a = B.pk['kiri'][2]; uj = o.r.pos['ujung_kaki_kiri']; tum = min(o.V[:, 2][o.V[:, 1] < .08 * k]) ; ujz = max(o.V[:, 2][o.V[:, 1] < .06 * k]); arah = satuan((uj - a) * (1, 0, 1)); th = np.arctan2(arah[0], arah[2]); tk = {'kets': .0065, 'pantofel': .0045, 'bot': .0075, 'datar': .0035, 'sandal': .004, 'karet': .009}[jenis] * k + .004 * k * any(g_['nama'] == 'kaus_kaki' for g_ in o.garmen); L = ujz - tum
    def lok(P):                                                   # koordinat kaki: x ke luar, z ke depan (0 tumit .. 1 ujung)
        sg = np.sign(P[:, 0]); X = np.abs(P[:, 0]) - a[0]; Z = P[:, 2] - a[2]; x = X * np.cos(th) - Z * np.sin(th); z = X * np.sin(th) + Z * np.cos(th); return x, (z - (tum - a[2])) / L, sg
    kf = Medan().tambah(ks); hak = {'pantofel': .012, 'bot': .012, 'datar': .004}.get(jenis, .0) * k
    def garis_tapak(P): Q = P.copy(); Q[:, 1] = sl + .020 * k; d1 = kf.nilai(Q); Q[:, 1] = sl + .036 * k; return smin(d1, kf.nilai(Q), .01 * k)
    lebar_sol = {'kets': .0070, 'pantofel': .0055, 'bot': .0085, 'datar': .0035, 'sandal': .006, 'karet': .010}[jenis] * k; ty = sl + {'kets': .007, 'pantofel': .001, 'bot': .004, 'datar': .001, 'sandal': .004, 'karet': .003}[jenis] * k
    yb = (tinggi * k + sl) if tinggi else sl + {'kets': .072, 'pantofel': .066, 'bot': .150, 'datar': .052, 'sandal': .02, 'karet': .30}[jenis] * k; U = Medan(); ruang = [kapsul((sg * (a[0] + np.sin(th) * (z0 * L + tum - a[2])), sl + y0 * k, a[2] + np.cos(th) * (z0 * L + tum - a[2])), (sg * (a[0] + np.sin(th) * (z1 * L + tum - a[2])), sl + y1 * k, a[2] + np.cos(th) * (z1 * L + tum - a[2])), r0 * k, r1 * k) for sg in (-1, 1) for z0, z1, y0, y1, r0, r1 in ((.80, .90, .024, .021, .030, .024),)]
    U.tambah(bebas(lambda P: kf.nilai(P) - tk, ks.lo + .04, ks.hi - .03)).tambah(ruang, .022 * k).tambah(bebas(lambda P: smax(garis_tapak(P) - tk, P[:, 1] - sl - .024 * k, .012 * k), ks.lo + .04, (ks.hi[0] - .03, sl + .03 * k, ks.hi[2] - .03)), .008 * k)
    if jenis in ('bot', 'karet'):                                 # batang bot
        for q, sg in SISI.items(): p0 = B.pk[q][2]; p1 = p0 + (B.pk[q][1] - p0) * min(1, (yb - p0[1] + .03) / (B.pk[q][1][1] - p0[1])); U.tambah(kapsul(p0 + (0, .02 * k, 0), p1, (.050 if yb > .12 * k else .044) * k, (.060 if jenis == 'karet' else (.054 if yb > .12 * k else .045)) * k), .03 * k)
    def sol_fn(P):
        d = garis_tapak(P) - lebar_sol; x, z, _ = lok(P); bawah = np.zeros(len(P)) + (hak * ss((z - .30) / .07) * (1 - ss((z - .62) / .16)) if hak else 0.) + .010 * k * ss((z - .86) / .16); d = smax(d, P[:, 1] - ty - .004 * k * (jenis == 'kets') * ss((.25 - z) / .2), .003 * k); return smax(d, bawah - P[:, 1], .0025 * k)
    lo, hi = np.array([-a[0] - .09 * k, -.01, tum - .03 * k]), np.array([a[0] + .09 * k, yb + .06, ujz + .04 * k]); S = Medan().tambah(bebas(sol_fn, lo, (hi[0], ty + .02, hi[2])), tag='sol')
    def leher_sp(P):                                              # garis bukaan atas
        x, z, _ = lok(P); y = P[:, 1]
        if jenis == 'kets': return y - (yb - .020 * k * np.exp(-((z - .30) / .10) ** 2) + .012 * k * np.exp(-((z - .02) / .06) ** 2) + .010 * k * ss((z - .38) / .08))
        if jenis == 'pantofel': return y - (yb - .014 * k * np.exp(-((z - .24) / .12) ** 2) + .006 * k * np.exp(-((z - .0) / .06) ** 2))
        if jenis == 'datar': return np.maximum(y - yb, (1 - np.sqrt(((z - .46) / .31) ** 2 + (x / (.040 * k)) ** 2)) * .036 * k + np.minimum(0, (y - sl - .028 * k)))
        if jenis == 'sandal': return y - yb
        return y - yb
    def bobot_kaki(P): W = B.bobot(P); return W
    x_ = lambda P: lok(P)
    def cat_atas(P, N, px, i):
        n = len(P); x, z, sg = lok(P); y = P[:, 1] - sl; c = np.tile(lin(warna), (n, 1)); ks_ = np.full(n, kasar); w2 = lin(warna2)
        if jenis == 'kets':
            m = np.maximum(np.abs((z - .43) + (y / k - .035) * 2.2) - .030, .012 * k - y); a1 = topeng(m * L, px, 2) * (y < .066 * k); c = campur(c, w2, a1); m2 = topeng((z - .115 + (y / k) * .25) * L, px, 2); c = campur(c, w2, m2 * (y > .012 * k)); td = topeng((.80 - z + .9 * (np.abs(x) / k) ** 1.0 * .5) * L, px, 2); c = c * (1 - .10 * td)[:, None]
            js = np.exp(-(((z - .79 + .45 * np.abs(x) / k) * L) / (.0012 * k)) ** 2) + np.exp(-(np.abs(np.abs(x) - .021 * k) / (.0011 * k)) ** 2) * (z > .40) * (z < .78); c = c * (1 - .28 * np.clip(js, 0, 1))[:, None]
        elif jenis in ('pantofel', 'bot'): js = np.exp(-(((z - .74 + .30 * (np.abs(x) / k * 10) ** 2 * .1) * L) / (.0013 * k)) ** 2); c = c * (1 - .35 * js)[:, None]; ks_ = ks_ + .10 * fbm(P / (.01 * k), 3, 4)
        elif jenis == 'karet': a1 = topeng(np.abs(P[:, 1] - yb + .012 * k) - .010 * k, px, 2); c = campur(c, w2, a1)
        c = c * (1 + .06 * fbm(P / (.012 * k), 3, 3))[:, None]; return dict(warna=c, kasar=np.clip(ks_, .15, 1), logam=np.zeros(n))
    def cat_sol(P, N, px, i): n = len(P); c = np.tile(lin(sol), (n, 1)); g = np.exp(-(np.abs(P[:, 1] - ty + .006 * k) / (.0011 * k)) ** 2) * (jenis in ('kets', 'bot')); c = c * (1 - .30 * g)[:, None] * (1 - .35 * np.clip(-N[:, 1], 0, 1))[:, None]; return dict(warna=c * (1 + .05 * fbm(P / (.01 * k), 2, 8))[:, None], kasar=np.full(n, .75), logam=np.zeros(n))
    def rel(P):
        h = .0010 * k * (bukit(P / (.020 * k), 2, 6) - .5)
        if jenis in ('pantofel', 'bot'): x, z, _ = lok(P); h = h * .8 + .0012 * k * np.exp(-((z - .66) / .045) ** 2) * (np.sin(z * 210 + 2 * derau(P / (.03 * k), 2)) * .5) * (P[:, 1] > sl + .02 * k)
        return h
    U.geser(rel); gs = []
    if jenis != 'sandal':
        gs.append(pasang_kain(o, nama, U, lambda P: np.maximum(leher_sp(P), ty - .006 * k - P[:, 1]), segitiga, cat_atas, B, res=.0040, tebal=.0035, dalam=.014, hilang=.012, kepadatan=kepadatan, lo=lo, hi=hi, halus_bobot=2, tepi=lambda C: C[:, 1] > ty + .012 * k))
    if jenis == 'karet' and any(g_['nama'] == 'celana' and (g_['g'](np.array([[a[0], yb + .012 * k, a[2]]])) < 0).all() for g_ in o.garmen): sm = gs[0]['sembunyi']; gs[0]['sembunyi'] = lambda V: sm(V) | (V[:, 1] < yb + .02 * k) # bot di bawah celana: kaki di dalamnya tidak digambar
    gs.append(pasang_kain(o, nama + '_sol', S, lambda P: np.full(len(P), -1.), 700, cat_sol, B, res=.0040, hilang=9., kepadatan=.8, lo=lo, hi=np.array([hi[0], ty + .02, hi[2]]), sembunyi=lambda V: (V[:, 1] < ty - .001) & (garis_tapak(V) < lebar_sol) if jenis != 'sandal' else np.zeros(len(V), bool)))
    if jenis in ('kets', 'bot') and tali:                         # tali sepatu: silang
        from bentuk_putar import Kawat
        T = [];
        for sg in (-1, 1):
            for i in range(4 if jenis == 'kets' else 5):
                z0 = .53 + i * .066; pts = []
                for u in np.linspace(-1, 1, 9):
                    x = u * .0215 * k; zz = z0 + .018 * u * (1 if i % 2 else -1); X = x * np.cos(th) + ((zz * L + tum - a[2])) * np.sin(th); Z = -x * np.sin(th) + (zz * L + tum - a[2]) * np.cos(th); pts.append([sg * (a[0] + X), sl + .11 * k, a[2] + Z])
                Q = np.array(pts)
                for _ in range(24): d = U.nilai(Q, detail=False); Q[:, 1] -= np.clip(d - .0016 * k, -.01, .01) * .8
                T.append(Q)
        K_ = Kawat({'x': 0}, 'x', .0021 * k, sisi=6); [K_.tambah_jalur(q) for q in T]; v, f, n, _ = K_.mesh(); J, W = empat(B.bobot(v)); o.jala.append(Jala(v, f, n, Bahan('tali_sepatu', tali, .85), None, J, W))
    return gs

def kaus_kaki(o, warna='#f2f2ee', tinggi=.20, garis=None, nama='kaus_kaki', segitiga=700):
    B = o.B if hasattr(o, 'B') else Busana(o); o.B = B; k = B.k; M = Medan().tambah(bebas(lambda P: Medan().tambah(B.kisi).nilai(P) - .0030 * k, B.kisi.lo + .05, B.kisi.hi - .05)); yt = tinggi * k + o.sol; M.geser(lambda P: .0006 * k * np.sin(np.arctan2(np.abs(P[:, 0]) - B.pk['kiri'][2][0], P[:, 2]) * 46) + .0016 * k * (bukit(np.stack([P[:, 0] * 0, P[:, 1] / (.035 * k), P[:, 2] * 0], 1) + derau(P / (.05 * k), 1)[:, None] * .4, 2, 3) - .5) * np.clip((B.pk['kiri'][2][1] + .06 * k - P[:, 1]) / (.06 * k), 0, 1))
    mt = [(lambda P, i, y=y, h=h: np.abs(P[:, 1] - y * k - o.sol) - h * k, w) for y, h, w in (garis or [])]
    gm = pasang_kain(o, nama, M, lambda P: np.maximum(P[:, 1] - yt, o.sol + .030 * k - P[:, 1]), segitiga, kain(warna, .95, mt, (), .05, k), B, res=.0046, tebal=.002, dalam=.008, kepadatan=.8, tepi=lambda C: C[:, 1] > yt - .02, lo=np.array([-.4, 0, -.3]), hi=np.array([.4, yt + .03, .4])); gm['jala'][0]['tutup'] = False; return gm
