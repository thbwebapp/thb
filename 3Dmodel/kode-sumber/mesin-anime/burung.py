# burung.py - burung pemburu (elang) sebagai efek padat: badan, kepala, kaki, sayap terbuka dua ruas yang mengepak, sayap terlipat saat hinggap
# Pakai di jurus.py: from burung import *; bangun_elang(EFEK_SENDIRI); lalu efek_sendiri={**gerak_elang(keadaan)}, keadaan(t, W) -> dict(p=letak badan, R=arah (+Z kepala, +Y punggung), buka=0..1, kepak=derajat, siku=derajat, kepala=matriks dunia atau None, s=ukuran) atau None.
from dasar import *; import efek as EK; from efek import lin
NOL = (A(0, 0, 0), np.eye(3), 0)
def padatkan(L_, garis=.0022, tinta="#1d1510", dari=A(.25, .9, .45), kuat_=.42):
    """gabungkan [(V, T, warna hex atau larik (n, 3) linear)] menjadi satu benda bercahaya sendiri dengan bayangan kartun dan garis tepi, untuk efek bernama efek_padat_..."""
    VV, TT, CC, k = [], [], [], 0; h = nrm(A(*dari))
    for V, T, w in L_:
        V = np.asarray(V, float); T = np.asarray(T); c = np.tile(lin(w), (len(V), 1)) if isinstance(w, str) else np.asarray(w, float); V1, T1, N, as_ = normal_halus(V, T); c = c[as_]; t = sst(N @ h, -.35, .25); c = c * (1 - kuat_ * (1 - t))[:, None]; VV.append(V1); TT.append(T1 + k); CC.append(np.column_stack([np.clip(c, 0, 1), np.ones(len(V1))])); k += len(V1)
        if garis: VV.append(V1 + N * garis); TT.append(T1[:, ::-1] + k); CC.append(np.tile(np.r_[lin(tinta), 1.0], (len(V1), 1))); k += len(V1)
    return np.concatenate(VV), np.concatenate(TT), np.concatenate(CC)
def campur_w(a, b, t): return lin(a) * (1 - np.asarray(t)[:, None]) + lin(b) * np.asarray(t)[:, None]
def _bulu(p, d, o, pj, lb, dasar_, ujung, pita=(), lengkung_=.0, n=8):
    d, o = nrm(A(*d)), nrm(A(*o)); s = nrm(np.cross(o, d)); V, T, uv = helai([p, p + d * pj * .35, p + d * pj * .72 + s * pj * lengkung_ * .5, p + d * pj + s * pj * lengkung_], [lb * .5, lb, lb * .95, .0008], [.0024, .0030, .0024, .0006], lambda _: o, n, 5, 1.0); v = uv[:, 1]; t = sst(v, .68, .86); 
    for y in pita: t = np.maximum(t, np.clip(1.7 - np.abs(v - y) / .045, 0, 1) * .85)
    return V, T, campur_w(dasar_, ujung, t)
W_ELANG = dict(punggung="#5d4130", dada="#dccfb4", bercak="#7a5a40", kepala="#6a4a35", sayap="#5a3e2d", tutup="#74543c", bulu="#cdbd9f", ujung="#35251c", ekor="#a5835f", paruh="#3a3230", pangkal="#d9a534", kaki="#d9a534", mata="#f0b83a")
def bangun_elang(EF, nama="elang", **warna):
    """isi EF dengan bagian elang; ukuran: panjang ±.43, bentang ±.95 (satuan tubuh baku)"""
    w = {**W_ELANG, **warna}; O = A(0, 1, 0); f = f"efek_padat_{nama}"
    b = elips((0, 0, 0), (.046, .048, .098)).atau(elips((0, -.008, .040), (.045, .048, .060)), .03).atau(elips((0, .014, .078), (.031, .032, .036)), .03).atau(elips((0, .002, -.088), (.027, .017, .050)), .03); V, T, N = sdf(b, .0055, 1500); t = sst(N[:, 1] - .25 * (V[:, 2] < .0), -.30, .05); c = campur_w(w["dada"], w["punggung"], t); bk = (np.sin(V[:, 0] * 260) * np.sin(V[:, 2] * 210 + V[:, 1] * 160) > .35) & (t < .5); c[bk] = lin(w["bercak"]); L_ = [(V, T, c)]
    for i in range(7): a = (i - 3) * 6.5; L_.append(_bulu(A(0, .006 - .0012 * abs(i - 3), -.105), (math.sin(math.radians(a)), -.03, -math.cos(math.radians(a))), O, .170 - .006 * abs(i - 3), .0165, w["ekor"], w["ujung"], (.30, .52)))
    EF[f] = padatkan(L_)
    h = elips((0, .012, .018), (.032, .031, .036)).atau(elips((0, .000, -.004), (.027, .027, .030)), .02).atau(elips((0, .006, .042), (.015, .014, .018)), .012); V, T, N = sdf(h, .0045, 800); t = sst(V[:, 1] + .25 * V[:, 2], -.010, .012); c = campur_w(w["dada"], w["kepala"], t); L_ = [(V, T, c)]
    V, T, uv = helai([A(0, .010, .050), A(0, .010, .066), A(0, .000, .078), A(0, -.012, .077)], [.0105, .0095, .0058, .0008], [.0100, .0095, .0060, .0008], lambda _: A(0, 1, .3), 9, 8, 1.0); L_.append((V, T, campur_w(w["pangkal"], w["paruh"], sst(uv[:, 1], .22, .42))))
    for s in (-1, 1): L_ += [(*elip_jaring((s * .0265, .0165, .030), (.0062, .0080, .0080), None, 7, 10)[:2], w["mata"]), (*elip_jaring((s * .0310, .0165, .0325), (.0034, .0050, .0050), None, 6, 9)[:2], "#120d0b"), (*helai([A(s * .022, .0270, .042), A(s * .0305, .0265, .032), A(s * .0310, .0235, .018)], [.0030, .0042, .0010], [.0030, .0036, .0010], lambda _: A(s, .4, 0), 7, 6, 1.0)[:2], w["ujung"])]
    EF[f + "_kepala"] = padatkan(L_, .0018)
    L_ = []
    for s in (-1, 1):
        x = s * .023; L_.append((*helai([A(x, .010, -.004), A(x, -.012, 0), A(x, -.030, .002)], [.0150, .0130, .0060], [.0150, .0130, .0060], lambda _: A(0, 0, 1), 8, 8, 1.0)[:2], w["bercak"])); L_.append((*pipa([A(x, -.026, .002), A(x, -.044, .004)], .0044, 4, 6)[:2], w["kaki"]))
        for a, l in ((-28, .036), (0, .040), (28, .036), (180, .026)): d = A(math.sin(math.radians(a)), 0, math.cos(math.radians(a))); L_.append((*pipa(kurva([A(x, -.043, .004), A(x, -.046, .004) + d * l * .6, A(x, -.056, .004) + d * l], 7), [.0042, .0038, .0012], 7, 6, halus=False)[:2], w["kaki"]))
    EF[f + "_kaki"] = padatkan(L_, .0016)
    for n, s in (("kanan", -1), ("kiri", 1)):
        L_ = []
        for i in range(8): x = .012 + .0255 * i; L_.append(_bulu(A(s * x, -.0040, .012), (s * (.03 + .010 * i), -.02, -1), O, .150 - .002 * abs(i - 4), .0190, w["bulu"], w["ujung"], (.34, .56)))
        for i in range(8): x = .008 + .0255 * i; L_.append(_bulu(A(s * x, .0045, .020), (s * .06, -.02, -1), O, .082, .0170, w["tutup"], w["sayap"]))
        L_.append((*helai([A(0, .003, .012), A(s * .080, .010, .032), A(s * .160, .010, .040), A(s * .222, .004, .030)], [.026, .0290, .0245, .0170], [.0110, .0120, .0095, .0065], lambda _: O, 13, 8, .8)[:2], w["sayap"])); EF[f"{f}_sayap1_{n}"] = padatkan(L_)
        L_ = []
        for i in range(9): u = i / 8; a = math.radians(6 + 76 * u ** 1.15); L_.append(_bulu(A(s * (.004 + .100 * u), -.0030 + .0012 * (i % 2), .010 - .014 * u), (s * math.sin(a), 0, -math.cos(a)), O, .168 + .070 * math.sin(math.pi * min(1, .25 + .62 * u)), .0165, w["bulu"], w["ujung"], (.38, .58), s * -.05))
        for i in range(5): u = i / 4; a = math.radians(8 + 60 * u); L_.append(_bulu(A(s * (.004 + .080 * u), .0050, .014 - .010 * u), (s * math.sin(a), 0, -math.cos(a)), O, .090, .0155, w["tutup"], w["sayap"]))
        L_.append((*helai([A(0, .003, .018), A(s * .045, .006, .018), A(s * .105, .002, .000), A(s * .140, .000, -.026)], [.0180, .0165, .0110, .0030], [.0070, .0068, .0050, .0020], lambda _: O, 10, 8, .8)[:2], w["sayap"])); EF[f"{f}_sayap2_{n}"] = padatkan(L_)
    L_ = []
    for s in (-1, 1):                                                        # sayap terlipat di sisi badan
        o = nrm(A(s, .45, 0)); L_.append((*helai([A(s * .034, .022, .066), A(s * .052, .012, .020), A(s * .050, .006, -.050), A(s * .030, .006, -.120)], [.016, .036, .030, .004], [.010, .014, .011, .003], lambda _: o, 13, 8, .8)[:2], w["sayap"]))
        for i in range(4): L_.append(_bulu(A(s * (.050 - .004 * i), .000 + .008 * i, -.030 - .004 * i), (-s * (.12 + .02 * i), .03, -1), o, .150 + .012 * i, .0130, w["tutup"] if i % 2 else w["bulu"], w["ujung"], (.4,)))
        for i in range(4): L_.append(_bulu(A(s * .054, .016 - .012 * i, .034 - .010 * i), (-s * .05, 0, -1), o, .070, .0125, w["tutup"], w["sayap"]))
    EF[f + "_lipat"] = padatkan(L_); return EF
AKAR_S, PRG_S = A(.034, .024, .034), A(.214, .004, .010)                     # pangkal sayap di badan; pergelangan sayap di ruas pertama
def gerak_elang(keadaan, nama="elang"):
    f = f"efek_padat_{nama}"
    def bg(k, g):
        def h(t, W):
            q = keadaan(t, W)
            if q is None: return NOL
            q = {**dict(buka=1.0, kepak=0.0, siku=0.0, kepala=None, s=1.0, sapu=0.0, kaki=0.0), **q}; return g(q)
        return {f + k: h}
    def badan(q): return q["p"], q["R"], q["s"]
    def kepala(q): return q["p"] + q["R"] @ A(0, .020, .092) * q["s"], q["R"] if q["kepala"] is None else q["kepala"], q["s"]
    def kaki(q): z = q["R"][:, 2] * A(1, 0, 1); z = nrm(z) if np.linalg.norm(z) > .05 else A(0, 0, 1); T_ = np.stack([np.cross(A(0, 1, 0), z), A(0, 1, 0), z], 1); k = q["kaki"]; Rt = q["R"] @ rx(78); from gerak import campur_putar as cp; return q["p"] + q["R"] @ A(0, -.030, -.042) * q["s"], cp(Rt, T_, k), q["s"]
    def lipat(q): return (q["p"], q["R"], q["s"]) if q["buka"] < .5 else NOL
    def sayap(s, r):
        def g(q):
            if q["buka"] < .5: return NOL
            m = A(s, 1, 1); R1 = q["R"] @ rz(s * q["kepak"]) @ ry(s * (q["sapu"])); p1 = q["p"] + q["R"] @ (AKAR_S * m) * q["s"]
            if r == 1: return p1, R1, q["s"]
            return p1 + R1 @ (PRG_S * m) * q["s"], R1 @ rz(s * q["siku"]) @ ry(s * q["sapu"] * .9), q["s"]
        return g
    E_ = {**bg("", badan), **bg("_kepala", kepala), **bg("_kaki", kaki), **bg("_lipat", lipat)}
    for n, s in (("kanan", -1), ("kiri", 1)): E_.update(bg(f"_sayap1_{n}", sayap(s, 1))); E_.update(bg(f"_sayap2_{n}", sayap(s, 2)))
    return E_
def terbang(K, kepak=2.6, besar=34, melayang=()):
    """keadaan terbang dari jalur K = [(t, (x, y, z)), ...]: kepala searah laju, badan miring ke arah belokan, sayap mengepak. melayang = [(t0, t1, sapu)]: sayap ditahan (menukik: sapu 40-60, melayang: 0). Mengembalikan fungsi t -> dict"""
    from scipy.interpolate import PchipInterpolator as Pc; T = [k[0] for k in K]; fp = Pc(T, np.array([k[1] for k in K], float)); fv = fp.derivative()
    def f(t):
        t = min(max(t, T[0]), T[-1]); h = .05; v = (fp(min(t + h, T[-1])) - fp(max(t - h, T[0]))); d = nrm(v + 1e-9); a = fv(min(t + .08, T[-1])) - fv(max(t - .08, T[0])); up = nrm(A(0, 1, 0) + (a - d * (a @ d)) * .05); x = nrm(np.cross(up, d)); R = np.stack([x, np.cross(d, x), d], 1); w = 0; sp = 0
        for t0, t1, s in melayang: q = float(sst(t, t0, t0 + .15) * (1 - sst(t, t1 - .15, t1))); w = max(w, q); sp += s * q
        th = TAU * kepak * t; return dict(p=fp(t), R=R, buka=1.0, kepak=(besar * math.sin(th) + 6) * (1 - w) + 7 * w, siku=(-besar * .75 * math.sin(th - 1.0)) * (1 - w) - 3 * w, sapu=sp)
    f.p, f.akhir = fp, T; return f
def hinggap(p, toleh=0.0, tegak=56, s=1.0):
    """keadaan bertengger: p = titik pijakan (dunia), toleh = arah hadap; kepala tegak ke depan"""
    R = ry(toleh) @ rx(-tegak); return dict(p=A(*p) + (A(0, .056, 0) - R @ A(0, -.030, -.042)) * s, R=R, buka=0.0, kaki=1.0, s=s)
def campur_burung(a, b, w):
    """peralihan antara dua keadaan (mendarat, lepas landas)"""
    from gerak import campur_putar as cp; q = {**a}; q["p"] = a["p"] * (1 - w) + b["p"] * w; q["R"] = cp(a["R"], b["R"], w)
    for n in ("kepak", "siku", "sapu", "kaki", "buka", "s"): x, y = a.get(n, dict(kaki=0, s=1).get(n, 0)), b.get(n, dict(kaki=0, s=1).get(n, 0)); q[n] = x * (1 - w) + y * w
    q["kepala"] = None if a.get("kepala") is None and b.get("kepala") is None else cp(a["R"] if a.get("kepala") is None else a["kepala"], b["R"] if b.get("kepala") is None else b["kepala"], w); return q

# ---------------------------------------------------------------- kertas: lembaran lipat (origami bangau, jimat) sebagai efek padat
def lipat_kertas(poli, tebal=.0016):
    """bidang datar atau sedikit terlipat dari titik 3D berurutan -> benda tipis tertutup (V, T)"""
    P = np.array(poli, float); n = len(P); N = nrm(np.cross(P[1] - P[0], P[2] - P[0])); V = np.concatenate([P + N * tebal / 2, P - N * tebal / 2]); T = [(0, i, i + 1) for i in range(1, n - 1)] + [(n, n + i + 1, n + i) for i in range(1, n - 1)]
    for i in range(n): j = (i + 1) % n; T += [(i, n + i, n + j), (i, n + j, j)]
    T = np.array(T); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); return V, T if (f[0] @ N) > 0 else T[:, ::-1]
def _pecah(J, w): V, T = J; return V[T].reshape(-1, 3), np.arange(len(T) * 3).reshape(-1, 3), w                  # tiap segitiga berdiri sendiri: lipatan kertas tajam
def bangun_bangau(EF, nama="bangau", kertas="#e9e2d8", hias="#c4473a", sisi="#d6ccc4"):
    """origami bangau: badan, sayap kanan, sayap kiri (mengepak pada pangkalnya)"""
    f = f"efek_padat_{nama}"; L_ = []
    for s in (-1, 1): L_ += [_pecah(lipat_kertas([(0, -.034, .004), (s * .020, .012, .030), (0, .010, .058)]), kertas), _pecah(lipat_kertas([(0, -.034, .004), (s * .020, .012, -.030), (s * .020, .012, .030)]), sisi), _pecah(lipat_kertas([(0, -.034, .004), (0, .012, -.058), (s * .020, .012, -.030)]), kertas), _pecah(lipat_kertas([(s * .005, .004, .046), (s * .001, .078, .098), (0, .004, .064)]), kertas), _pecah(lipat_kertas([(s * .005, .004, -.044), (0, .004, -.064), (s * .001, .080, -.118)]), hias)]
    L_ += [_pecah(lipat_kertas([(.004, .078, .096), (0, .062, .128), (-.004, .078, .096)]), hias), _pecah(lipat_kertas([(-.020, .012, .030), (.020, .012, .030), (0, .030, 0)]), kertas), _pecah(lipat_kertas([(-.020, .012, -.030), (0, .030, 0), (.020, .012, -.030)]), sisi)]; EF[f] = padatkan(L_, .0016, "#5a2a26")
    for n, s in (("kanan", -1), ("kiri", 1)): EF[f"{f}_{n}"] = padatkan([_pecah(lipat_kertas([(0, 0, .036), (s * .060, .010, .020), (s * .150, .002, -.010), (s * .058, .002, -.004), (0, 0, 0)]), kertas), _pecah(lipat_kertas([(0, 0, 0), (s * .058, .002, -.004), (s * .150, .002, -.010), (0, 0, -.036)]), hias)], .0016, "#5a2a26")
def gerak_bangau(keadaan, sumber="bangau", i=0):
    """satu ekor origami; keadaan(t, W) -> dict(p, R, kepak, s) atau None. Untuk banyak ekor: salin bagian ke nama lain dengan salin_bangau()"""
    f = f"efek_padat_{sumber}_{i}" if i else f"efek_padat_{sumber}"
    def g(s):
        def h(t, W):
            q = keadaan(t, W)
            if q is None: return NOL
            if s == 0: return q["p"], q["R"], q["s"]
            return q["p"] + q["R"] @ A(s * .012, .016, 0) * q["s"], q["R"] @ rz(s * q["kepak"]), q["s"]
        return h
    return {f: g(0), f + "_kanan": g(-1), f + "_kiri": g(1)}
def salin_bangau(EF, n, nama="bangau", lain=None):
    """n ekor yang berbagi jaring yang sama (hemat ukuran); lain = nama sumber kedua untuk warna selang-seling"""
    for i in range(1, n + 1):
        q = lain if lain and i % 2 == 0 else nama
        for k in ("", "_kanan", "_kiri"): EF[f"efek_padat_{nama}_{i}{k}"] = EF[f"efek_padat_{q}{k}"]
