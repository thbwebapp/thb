# perlengkapan.py - perlengkapan yang sering dipakai: gesper, sabuk pada bentuk apa pun, kantong kulit, tali silang, balutan, strip kain berayun, kepang, bulu sayap, jubah sebahu
# Pakai: from perlengkapan import *   (sudah termasuk isi alat.py)
from alat import *
sin, cos, rad = math.sin, math.cos, math.radians; Z_ = A(0, 0, 1)
def cin(c, r, R=np.eye(3), w=.0022, n=16): return pipa([A(*c) + R @ A(cos(a) * r, sin(a) * r, 0) for a in np.linspace(0, TAU, n, endpoint=False)], w, m=6, acuan=lambda _: R[:, 2], tutup=True)
def gesper_(p, R, a, b, r=.0030, m=6):
    """bingkai gesper persegi; a, b = setengah lebar dan tinggi"""
    return pipa([p + R @ A(*q, 0) for q in ((-a, -b), (0, -b), (a, -b), (a, 0), (a, b), (0, b), (-a, b), (-a, 0))], r, m=m, acuan=lambda _: R[:, 2], tutup=True, halus=False)
def titik_lilit(f, t, y, g=0.0, c=(0, 0)):
    """titik dan arah luar pada permukaan bentuk f, sudut t (0 = depan, + = kiri tokoh), tinggi y"""
    d = A(sin(t), 0, cos(t)); C = A(c[0], y, c[1]); return C + d * (cari_luar(f, C, d) + g), d
def lilit(nama, f, yf, lebar, g, tebal, warna, W, nt=64, c=(0, 0), garis=.0013, dari=None, **x):
    """sabuk / tali pipih mengelilingi bentuk f pada tinggi yf (angka atau fungsi sudut); g = jarak dari permukaan (angka atau fungsi sudut); b["uvp"] = (sudut / TAU, -1..1)"""
    Y = yf if callable(yf) else (lambda t: yf); G = g if callable(g) else (lambda t: g); th = np.linspace(0, TAU, nt, endpoint=False) if dari is None else np.linspace(*dari, nt); R0 = [cari_luar(f, A(c[0], Y(t), c[1]), A(sin(t), 0, cos(t))) for t in th]
    V = np.array([[A(c[0], Y(t) + dy, c[1]) + A(sin(t), 0, cos(t)) * (r + G(t) + o) for t, r in zip(th, R0)] for dy, o in ((lebar / 2, -.010), (lebar / 2, tebal * .7), (lebar / 2 - .003, tebal), (-lebar / 2 + .003, tebal), (-lebar / 2, tebal * .7), (-lebar / 2, -.010))]).reshape(-1, 3); T = kisi(6, nt, dari is None)
    if dari is not None: q = V[T]; f_ = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); T = T if (f_[nt * 4:nt * 6] * (q.mean(1) - A(c[0], q[..., 1].mean(), c[1]))[nt * 4:nt * 6]).sum() > 0 else T[:, ::-1]
    else: T = pal(V - V.mean(0), T)
    return jaring(nama, (V, T, np.zeros((len(V), 2))), W, warna, 60, garis=garis, uv2=np.stack([np.tile(th / TAU, 6), np.repeat([1, 1, .8, -.8, -1, -1], nt)], 1), **x)
def tempelkan(p, f, g, n=60):
    """seperti keluarkan(), tetapi titik yang terlalu jauh juga ditarik masuk: hasilnya tepat berjarak g dari permukaan f"""
    p = A(*p); E_ = np.eye(3) * 1e-3
    for _ in range(n):
        d = g - float(f(p[None])[0])
        if abs(d) <= 1e-4: break
        q = nrm(np.array([float(f((p + e)[None])[0] - f((p - e)[None])[0]) for e in E_])); p = p + q * max(-.012, min(.006, d * .9))
    return p
def tali_jalur(nama, f, Q, lebar, tebal, warna, W, g=.0010, n=40, garis=.0012, tutup=False, tempel=False, **x):
    """tali kulit pipih yang menempel pada bentuk f menurut jalur titik Q (tali silang dada, tali bahu). tempel=True: titik yang melayang di luar ditarik ke permukaan (titik punggung cukup kira-kira)"""
    P = kurva(Q, n) if not tutup else np.asarray(Q, float); P = np.array([(tempelkan if tempel else keluarkan)(p, f, g) for p in P]); e = 1e-3; N = np.array([nrm(np.array([float(f((p + d)[None])[0] - f((p - d)[None])[0]) for d in np.eye(3) * e])) for p in P])
    for _ in range(3): P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
    t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; s = np.cross(t, N); s /= np.linalg.norm(s, axis=1)[:, None]; pr = ((1, -.006), (1, tebal * .75), (.82, tebal), (-.82, tebal), (-1, tebal * .75), (-1, -.006)); V = np.concatenate([P + s * lebar / 2 * a + N * b for a, b in pr]); T = kisi(6, n); q = V[T]; f_ = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); k = slice(2 * (n - 1) * 2, 3 * (n - 1) * 2); T = T if (f_[k] * N[T[k][:, 0] % n]).sum() > 0 else T[:, ::-1]
    return jaring(nama, (V, T, np.zeros((len(V), 2))), W, warna, 60, garis=garis, uv2=np.stack([np.tile(np.linspace(0, 1, n), 6), np.repeat([p[0] for p in pr], n)], 1), **x)
def kantong_kulit(p, n, uk, W, warna="kulit", tutup=None, kancing="logam", nama="kantong", tepi=.007):
    """kantong berpenutup di permukaan: p = tengah sisi belakang, n = arah luar, uk = (setengah lebar, setengah tinggi, setengah tebal)"""
    n = nrm(A(*n)); a, h, d = uk; pt = (0, math.degrees(math.atan2(n[0], n[2])), 0); c = p + n * d; padat(nama, kotak(c, (a, h, d), tepi, pt), .0032, 700, W, warna, garis=.0013, rapat=1.2); padat(nama, kotak(c + A(0, h * .44, 0) + n * .0022, (a * 1.07, h * .62, d * 1.06), tepi, pt), .0032, 600, W, tutup or warna, garis=.0012, rapat=1.2)
    if kancing: jaring("kancing", elip_jaring(c + A(0, -h * .05, 0) + n * (d * 1.06 + .0028), (.0050, .0050, .0026), bingkai(n), 5, 9), W, kancing, garis=.0007)
def strip_kain(nama, Q, lb, tebal, ac, W0, warna, tl=None, ujung="lekuk", n=28, m=9, garis=.0014, gel=.0055, batas=("badan", -.015, -1), gantung=True, **x):
    """kain panjang berayun (ekor syal, selempang, pita). Q = jalur, lb = setengah lebar sepanjang jalur, ac = arah luar; W0 = tulang induk; tl = (nama tulang, indeks titik sendi, kekakuan) ; ujung: lekuk | lurus | runcing | sobek"""
    P_ = kurva(Q, n); g = np.random.default_rng(len(nama) * 7 + int(abs(P_[0][0]) * 1000)); wj = None
    if tl:
        nt_, ix, ks = tl; ib = W0; sb = []
        for i in range(len(ix) - 1): ib = tulang(f"{nt_}_{i + 1}", ib, P_[ix[i]], P_[ix[i + 1]] - P_[ix[i]], ks[i], 3.2, .55, 58 - 6 * i, batas=batas if i == 0 else None); TK.KAKU.add(ib); sb.append(ib)
        def wj(V):
            k = np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1).astype(float); W = satu(len(V), W0)
            for i, b in enumerate(sb): W = campur(W, satu(len(V), b), sst(k, ix[i] - 2.5, ix[i] + 2.5))
            return W
    u = np.linspace(-1, 1, m); W_ = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(lb)), lb); tg, sm, o = rangka(P_, nrm(A(*ac)) if np.ndim(ac) == 1 else ac); V, UV = [], []; sbk = g.uniform(-1, 1, m)
    def aj(x, j): return .030 * (abs(x) - .35) + .012 * x if ujung == "lekuk" else -.045 * abs(x) if ujung == "runcing" else .030 * sbk[j] + .018 * (j % 2) if ujung == "sobek" else 0.0
    for sg in (1, -1):
        for i in range(n):
            for j, x_ in enumerate(u): q = max(0, i - (n - 5)) / 4; V.append(P_[i] + sm[i] * x_ * W_[i] + tg[i] * q * aj(x_, j) + o[i] * (sg * tebal / 2 * (1 - .75 * abs(x_) ** 4) + gel * sin(x_ * 2.4 + i * .45))); UV.append((x_, i / (n - 1)))
    V = np.array(V); T = kisi(n, m); N0 = n * m; f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if (f * o[np.minimum(T[:, 0] // m, n - 1)]).sum() > 0 else T[:, ::-1]; E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q_ = np.sort(E1, 1); _, iv, ct = np.unique(q_, axis=0, return_inverse=True, return_counts=True); e = E1[ct[iv.ravel()] == 1]
    T = np.concatenate([T, T[:, ::-1] + N0, np.stack([e[:, 1], e[:, 0], e[:, 0] + N0], 1), np.stack([e[:, 1], e[:, 0] + N0, e[:, 1] + N0], 1)]); return jaring(nama, (V, T, np.zeros((len(V), 2))), wj or W0, warna, 70, garis=garis, uv2=np.array(UV), gantung=gantung, **x)
def kepang(nama, P_, K, f0, f1, w, lr, akhir=None, inti=(.0215, .0125), **x):
    """rambut kepang tiga untai sepanjang jalur P_ (n, 3). K = jumlah gumpalan, f0 -> f1 = besar pangkal -> ujung, w = bobot, lr(p) = arah luar, akhir = indeks titik tempat kepang berakhir. Mengembalikan (titik akhir, arah, sisi)"""
    s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; ke = akhir or len(P_) - 1; L_ = s_[ke]; at = lambda s: A(*[np.interp(s, s_, P_[:, q]) for q in range(3)])
    J = pipa(P_[1:ke], np.interp(np.linspace(0, 1, 8), [0, 1], inti), 24, 9); Vn, Tn, N, _ = normal_halus(J[0], J[1]); bagian(nama, Vn, Tn, N, w(Vn), "rambut", uv=np.column_stack([np.full(len(Vn), .08), Vn[:, 1]]), tex="rambut", garis=0, gantung=True, **x)
    def rk(s): p = at(s); tg = nrm(at(s + .008) - at(max(0, s - .008))); o = lr(p); sm = nrm(np.cross(tg, o)); o = np.cross(sm, tg); return p, tg, sm, (o if o @ lr(p) > 0 else -o)
    for i in range(K):
        t = i / (K - 1); p, tg, sm, o = rk(L_ * (.03 + .93 * t)); f = f0 + (f1 - f0) * t ** 1.1; k = 1 if i % 2 else -1; ar = nrm(tg * .87 - sm * k * .50); s2 = nrm(np.cross(ar, o)); R = np.stack([s2, ar, np.cross(s2, ar)], 1); V, T, _ = elip_jaring(p + sm * k * .0215 * f + o * .002, (.0345 * f, .0700 * f, .0350 * f), R, 11, 13); Vn, Tn, N, _ = normal_halus(V, T); u = np.clip(.5 + ((Vn - p) @ s2) / (.080 * f), .05, .95); bagian(nama, Vn, Tn, N, w(Vn), "rambut", uv=np.column_stack([u, Vn[:, 1]]), tex="rambut", garis=.0013, gantung=True, **x)
    p, tg, sm, o = rk(L_); return p, tg, sm, o
def ujung_rambut(p, tg, sm, o, pj, w, n=9, lebar=1.0, benih=7, **x):
    """rambut terurai di bawah ikatan kepang / kuncir"""
    g = np.random.default_rng(benih)
    for i in range(n): a = TAU * i / n; r_ = g.uniform(-1, 1, 3); d = sm * cos(a) + np.cross(sm, tg) * sin(a) * .8; q = pj * (1 + .15 * r_[0]); k = lebar; rambut("kepang_ujung", [p + d * .004, p + d * .013 * k + tg * q * .22, p + d * .021 * k + tg * q * .52, p + d * (.017 + .005 * r_[1]) * k + tg * q * .80, p + d * (.022 + .014 * abs(r_[2])) * k + tg * q + sm * .006 * r_[1]], [.007, .0115 * k, .0125 * k, .0090 * k, .0006], [.005, .0075, .0075, .0055, .0006], 13, bobot_=w, acuan=lambda _, d=d: d, gantung=True, **x)
def tulang_rantai(nama, P_, ix, induk, kaku=(52, 44, 34), redam=4.6, berat=.55, maks=(22, 26, 36), batas=None):
    """rantai tulang berayun sepanjang jalur P_; mengembalikan fungsi bobot (titik sebelum sendi pertama ikut induk)"""
    s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; ib = induk; nm = []
    for i in range(len(ix) - 1): ib = tulang(f"{nama}_{i + 1}", ib, P_[ix[i]], P_[ix[i + 1]] - P_[ix[i]], kaku[min(i, len(kaku) - 1)], redam, berat, maks[min(i, len(maks) - 1)], batas=batas); nm.append(ib); TK.KAKU.add(ib)
    def w(V):
        k = np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1); W = satu(len(V), nm[0]) if ix[0] == 0 else campur(satu(len(V), induk), satu(len(V), nm[0]), sst(s_[k], s_[ix[0]] - .02, s_[ix[0]] + .02))
        for i in range(1, len(nm)): W = campur(W, satu(len(V), nm[i]), sst(s_[k], s_[ix[i]] - .030, s_[ix[i]] + .030))
        return W
    w.tulang = nm; return w
def sayap(nama, p0, d0, d1, n_, pj, lb, W, warna, tebal=.0060, mulai=.18, garis=.0011, lengkung_=.16, m=13, luar_=None):
    """kipas bulu: dari arah d0 (bulu terpanjang) ke d1 (terpendek); pj = (panjang awal, akhir), lb = setengah lebar"""
    d0, d1 = nrm(A(*d0)), nrm(A(*d1)); nn = nrm(np.cross(d1, d0)); nn = nn if nn[2] + .3 * abs(nn[0]) > 0 else -nn
    for i in range(n_):
        t = i / max(1, n_ - 1); d = nrm(d0 * (1 - t) + d1 * t); s = nrm(np.cross(nn, d)); s = s if s @ d0 > 0 else -s; L_ = pj[0] + (pj[1] - pj[0]) * t; a = p0 + d * L_ * mulai * (.4 + .6 * t) + nn * (.0030 * (n_ - i) / n_); P_ = [a, a + d * L_ * .30 + s * L_ * -.02, a + d * L_ * .62 + s * L_ * lengkung_ * .30, a + d * L_ + s * L_ * lengkung_]; w = lb * (1 - .22 * t); P_ = P_ if luar_ is None else [keluarkan(p, luar_, .0075 + .0030 * (n_ - i) / n_) for p in P_]; jaring(nama, helai(P_, [w * .50, w * .95, w * 1.08, w * 1.10, w * 1.0, w * .72, .0010], [tebal * .6, tebal, tebal, tebal * .9, tebal * .7, tebal * .5, .0008], lambda p: nn, m, 7, .8), W, warna, garis=garis)
    return nn
def jubah_bahu(nama, at, bw, warna, nu=29, nv=33, tebal=.0052, lipat=2.6, dalam=(.0085, .0165), punggung=.030, kaku=(27, 25, 24), batas=("badan", -.03, -1), tepi=None, geser=None, garis=.0017, baris=None, atas=None, mulai=((.02, .16), (.26, .44), (.58, .76)), **x):
    """jubah berayun dengan enam tulang. at(u), bw(u) = tepi atas dan bawah, u 0-1 dari sisi dalam ke luar; tepi(u) menambah panjang ujung bawah (sobekan); geser(u, v, p) = perubahan bebas; baris = [(v, f(u)), ...] titik antara (misalnya kain yang melewati bahu dulu); atas(V) = bobot bagian atas (bawaan: badan)"""
    from scipy.interpolate import PchipInterpolator as Pc; br = [(0, at)] + list(baris or []) + [(1, bw)]
    G = np.zeros((nv, nu, 3))
    for j in range(nv):
        v = j / (nv - 1)
        for i in range(nu): u = i / (nu - 1); q = bw(u) + (A(0, tepi(u), 0) if tepi else 0); p = (at(u) * (1 - v) + q * v if not baris else Pc([b[0] for b in br], np.array([(b[1](u) if b[0] < 1 else q) for b in br]))(v)) + A(0, 0, -punggung * sin(math.pi * v ** .8)); lp = sin(u * TAU * lipat + .6 + .7 * v) * (dalam[0] + dalam[1] * v) + .006 * sin(u * TAU * 5.1 + 2 * v) * v; p = p + nrm(A(.1, .1, -1)) * lp; G[j, i] = geser(u, v, p) if geser else p
    B1 = [G[int(k * (nv - 1)), nu // 4] for k in (0, .34, .67, 1)]; B2 = [G[int(k * (nv - 1)), nu * 3 // 4] for k in (0, .34, .67, 1)]; ib = ["badan", "badan"]
    for k in range(3):
        for q, B_ in enumerate((B1, B2)): ib[q] = tulang(f"{nama}_{'dalam' if q == 0 else 'luar'}_{k + 1}", ib[q], B_[k] if k else B_[0] + A(0, -.03, 0), B_[k + 1] - B_[k], kaku[k], 3.6, .55, (42, 44, 46)[k], batas=batas if k < 2 else None); TK.KAKU.add(ib[q])
    def w(V):
        q = np.array([np.unravel_index(np.argmin(((G - p) ** 2).sum(2)), (nv, nu)) for p in V], float) / [nv - 1, nu - 1]; v, u = q[:, 0], q[:, 1]; s = sst(u, .20, .80); W = atas(V) if atas else satu(len(V), "badan")
        for k in range(3): W = campur(W, campur(satu(len(V), f"{nama}_dalam_{k + 1}"), satu(len(V), f"{nama}_luar_{k + 1}"), s), sst(v, *mulai[k]))
        return W
    nk = np.cross(G[1:, :-1] - G[:-1, :-1], G[:-1, 1:] - G[:-1, :-1]).sum((0, 1)); lembar(nama, G if nk[2] < 0 else G[:, ::-1], tebal, w, warna, garis=garis, **x); return G
def balutan(P, c, y, jarak=.024, miring=.55, w=("#d9cdb8", "#8f8068"), g_=garis_tipis):
    """cat perban melilit: garis miring sejajar yang bersilang samar; c = (x, z) sumbu"""
    a = np.arctan2(P[:, 0] - c[0], P[:, 2] - c[1]); q = (y + miring * jarak * a / math.pi * 1.0) / jarak; f = q % 1; k = np.tile(rgb(w[0]), (len(P), 1)) * (1.04 - .16 * f)[:, None]; k = lerp(k, rgb(w[1]), .85 * g_(np.minimum(f, 1 - f) * jarak, .0011)); q2 = (y - miring * 1.6 * jarak * a / math.pi + .4 * jarak) / (jarak * 2.7); f2 = q2 % 1; return lerp(k, rgb(w[1]), .55 * g_(np.minimum(f2, 1 - f2) * jarak * 2.7, .0010))
