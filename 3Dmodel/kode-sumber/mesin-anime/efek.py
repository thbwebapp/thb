# efek.py - efek gerakan: pusaran, butir cahaya, bola, semburan, jejak tendangan, hantaman pukulan, taring roh, dan efek sendiri
from dasar import *; from gerak import ujung_tangan; from scipy.interpolate import PchipInterpolator
EF = {}
def lin(h): return A(*linear(h))
def pita_efek(P, acuan, w, w0, w1, a, garis=3, celah=.25):
    """pita air: beberapa jalur sejajar; w = lebar(t), a = alfa(t)"""
    P = np.asarray(P, float); n = len(P); t, s, o = rangka(P, acuan); u = np.linspace(0, 1, n); VV, TT, CC, k = [], [], [], 0
    for g in range(garis):
        c0 = (g + .5) / garis * 2 - 1; hw = (1 - celah) / garis * (1 if g != garis // 2 else 1.15); 
        for q in range(3): e = (q - 1) * hw; V = P + s * (w * (c0 + e))[:, None] + o * (w * .16 * (1 - (c0 + e) ** 2))[:, None]; al = a * (1.0 if q == 1 else .0 if garis == 1 else .25); c = (w0 * (1 - u)[:, None] + w1 * u[:, None]) * (1.15 if g == garis // 2 else .9); VV.append(V); CC.append(np.column_stack([np.clip(c, 0, 1), np.clip(al, 0, 1)]))
        b = k; 
        for q in range(2):
            for i in range(n - 1): x, y = b + q * n + i, b + (q + 1) * n + i; TT += [(x, x + 1, y + 1), (x, y + 1, y)]
        k += 3 * n
    return np.concatenate(VV), np.array(TT), np.concatenate(CC)
def gab(L_): o = np.cumsum([0] + [len(l[0]) for l in L_]); return np.concatenate([l[0] for l in L_]), np.concatenate([l[1] + i for l, i in zip(L_, o)]), np.concatenate([l[2] for l in L_])
def bola_(c, r, w, a, n=7, m=10): V, T, _ = elip_jaring(c, (r,) * 3, None, n, m); return V, T, np.tile(np.r_[w, a], (len(V), 1))
def halo(c, r, w, a, n=8, m=14):                                          # cahaya lembut: pusat pekat, tepi habis (cakram menghadap depan + silang)
    L_ = []
    for ax in (A(1, 0, 0), A(0, 1, 0), A(0, 0, 1)):
        x = nrm_(np.cross(ax, A(.3, .9, .2))); y = np.cross(ax, x); th = np.linspace(0, TAU, m, endpoint=False); V = np.concatenate([[c], c + r * .45 * (np.cos(th)[:, None] * x + np.sin(th)[:, None] * y), c + r * (np.cos(th)[:, None] * x + np.sin(th)[:, None] * y)]); T = []
        for i in range(m): j = (i + 1) % m; T += [(0, 1 + i, 1 + j), (1 + i, 1 + m + i, 1 + m + j), (1 + i, 1 + m + j, 1 + j)]
        L_.append((V, np.array(T), np.column_stack([np.tile(w, (len(V), 1)), np.r_[a, np.full(m, a * .35), np.zeros(m)]])))
    return gab(L_)
nrm_ = lambda v: v / np.linalg.norm(v)
def bangun(pakai, warna, H_=None):
    """buat jaring efek yang dipakai saja. warna: utama, terang, kedua, percik, inti (hex)"""
    w = {**dict(utama="#2fd0c8", terang="#8ff5ea", kedua="#4aa8f0", percik="#f4ff8a", inti="#fbffe0"), **warna}; TM, TT_, BR_, KN, PT_ = (lin(w[k]) for k in ("utama", "terang", "kedua", "percik", "inti")); EF.clear()
    n = 54; u = np.linspace(0, 1, n); L_ = []
    for i in range(3):                                                        # pusaran mengelilingi badan
        th = TAU * (i / 3 + 1.15 * u); r = .50 - .14 * u + .03 * np.sin(6 * u + i); P = np.stack([r * np.sin(th), .04 + 1.42 * u + .03 * np.sin(9 * u + i), r * np.cos(th)], 1); L_.append(pita_efek(P, lambda p: nrm_(A(p[0], 0, p[2])), .060 * np.sin(np.pi * u) ** .7 + .004, TM, TT_, .80 * np.sin(np.pi * u) ** .6)); th2 = th + .55; P2 = np.stack([(r + .05) * np.sin(th2), P[:, 1] + .05, (r + .05) * np.cos(th2)], 1); L_.append(pita_efek(P2, lambda p: nrm_(A(p[0], 0, p[2])), .016 * np.sin(np.pi * u) + .002, BR_, TT_, .75 * np.sin(np.pi * u), 1))
    EF["efek_pusaran"] = gab(L_)
    rg = np.random.default_rng(5); L_ = []
    for i in range(30): a, r, y = rg.uniform(0, TAU), rg.uniform(.34, .74), rg.uniform(.10, 1.60); c = A(r * math.sin(a), y, r * math.cos(a)); s = rg.uniform(.7, 1.3); L_ += [bola_(c, .0070 * s, PT_, 1, 5, 6), halo(c, .034 * s, KN, .60, 8, 8)]
    EF["efek_kunang"] = gab(L_)
    L_ = [bola_(A(0, 0, 0), .040, PT_, 1, 9, 14), halo(A(0, 0, 0), .16, KN, .60, 8, 18), halo(A(0, 0, 0), .11, TT_, .55, 8, 18)]
    for j in range(3): t = np.linspace(0, TAU * .82, 30); R_ = ry(60 * j) @ rx(70 * j + 20); L_.append(pita_efek((np.stack([np.cos(t), 0 * t, np.sin(t)], 1) * .082) @ R_.T, lambda p: nrm_(p), .010 * np.sin(np.linspace(0, np.pi, 30)) + .001, TM, TT_, .95 * np.sin(np.linspace(0, np.pi, 30)) ** .5, 1))
    EF["efek_bola"] = gab(L_)
    L_ = []; n = 48; u = np.linspace(0, 1, n)
    for i in range(5):                                                        # semburan spiral ke depan (+Z)
        th = TAU * (i / 5 + 1.35 * u); r = .045 + .25 * u ** 1.25; P = np.stack([r * np.cos(th), r * np.sin(th), 1.55 * u], 1); L_.append(pita_efek(P, lambda p: nrm_(A(p[0], p[1], 0)), .012 + .055 * np.sin(np.pi * np.clip(u * 1.05, 0, 1)) ** .8, PT_ * .5 + TT_ * .5, TM, .92 * (1 - u ** 3) * np.clip(u * 10, 0, 1), 3))
    for i in range(4): th = -TAU * (i / 4 + .8 * u); r = .02 + .13 * u; P = np.stack([r * np.cos(th), r * np.sin(th), 1.70 * u], 1); L_.append(pita_efek(P, lambda p: nrm_(A(p[0], p[1], 1e-6)), .006 + .022 * np.sin(np.pi * u), KN, PT_, .85 * np.sin(np.pi * u) ** .6, 1))
    th = np.linspace(0, TAU, 16, endpoint=False); V, C, T = [], [], []
    for i, z in enumerate(np.linspace(0, 1.5, 8)): r = .020 + .055 * math.sin(math.pi * min(1, z / 1.5 * .9 + .08)); V.append(np.stack([r * np.cos(th), r * np.sin(th), np.full(16, z)], 1)); C.append(np.tile(np.r_[PT_, .55 * (1 - z / 1.5)], (16, 1)))
    L_.append((np.concatenate(V), kisi(8, 16, True), np.concatenate(C)))
    for i in range(22): z = rg.uniform(.15, 1.6); a = rg.uniform(0, TAU); r = .08 + .26 * z / 1.6 * rg.uniform(.7, 1.3); c = A(r * math.cos(a), r * math.sin(a), z); L_ += [bola_(c, .0075, PT_, 1, 5, 6), halo(c, .034, KN, .6, 8, 8)]
    EF["efek_semburan"] = gab(L_)
    n = 40; u = np.linspace(0, 1, n); az = np.radians(-112 * (1 - u)); L_ = []                    # jejak kaki: kepala jejak di sudut 0, ekor tertinggal di belakang dan lebih rendah
    for r, w, al, g, c0, c1 in ((1.0, .050, .95, 3, BR_, TT_), (1.075, .011, .9, 1, TM, PT_), (.90, .010, .7, 1, TM, TT_)): P = np.stack([r * .60 * np.sin(az), -.30 * (1 - u) ** 1.4, r * .60 * np.cos(az)], 1); L_.append(pita_efek(P, lambda p: nrm_(A(p[0], .25, p[2])), w * np.sin(np.pi * np.clip(.04 + .96 * u, 0, 1) ** 1.9) ** .75 + .001, c0, c1, al * u ** 1.1, g))
    for i in range(9): q = rg.uniform(.35, 1); b = math.radians(-112 * (1 - q)); r = rg.uniform(.52, .68); c = A(r * math.sin(b), -.30 * (1 - q) ** 1.4 + rg.uniform(-.06, .06), r * math.cos(b)); L_ += [bola_(c, .006, PT_, 1, 5, 6), halo(c, .028, KN, .6, 8, 8)]
    EF["efek_tebasan"] = gab(L_)
    L_ = [halo(A(0, 0, 0), .13, TT_, .75, 8, 18), halo(A(0, 0, 0), .06, PT_, .95, 8, 14)]; t = np.linspace(0, TAU, 41)       # hantaman: cincin + sinar di bidang XY
    L_.append(pita_efek(np.stack([np.cos(t), np.sin(t), 0 * t], 1) * .115, lambda p: A(0, 0, 1), np.full(41, .010), TM, TM, np.full(41, .9), 1))
    for i in range(10): b = TAU * i / 10 + .2; r1 = .20 if i % 2 else .155; q = np.linspace(.05, r1, 8); L_.append(pita_efek(np.stack([q * math.cos(b), q * math.sin(b), .03 * np.linspace(0, 1, 8)], 1), lambda p: A(0, 0, 1), .009 * (1 - np.linspace(0, 1, 8)) + .0005, PT_, TT_, np.full(8, .95), 1))
    EF["efek_hantam_kanan"] = gab(L_); EF["efek_hantam_kiri"] = EF["efek_hantam_kanan"]
    def taring(atas):
        J, s = [], 1 if atas else -1
        for i, x in enumerate(np.linspace(-1, 1, 8)):
            az = math.radians(62 * x); pj = (.105 if i in (1, 6) else .070 if i in (0, 7) else .078) * (1 if atas else .92); r = .165; c = A(r * math.sin(az), 0, r * math.cos(az)); o = nrm_(A(c[0], 0, c[2])); V, T, uv = helai([c + A(0, s * .012, 0), c + o * .010 + A(0, -s * pj * .5, 0), c + o * .002 + A(0, -s * pj, 0)], [.017, .015, .0006], [.012, .011, .0006], np.tile(o, (7, 1)), 7, 6, 1.0); v = uv[:, 1:]; J.append((V, T, np.column_stack([TM * (1 - v) + PT_ * v, .30 + .65 * v])))
        a = np.radians(np.linspace(-72, 72, 26)); P = np.stack([.165 * np.sin(a), np.full(26, s * .014), .165 * np.cos(a)], 1); J.append(pita_efek(P, lambda p: nrm_(A(p[0], 0, p[2])), np.full(26, .012), TM, TM, .85 * np.sin(np.linspace(.15, np.pi - .15, 26)), 1)); return gab(J)
    EF["efek_taring_atas"], EF["efek_taring_bawah"] = taring(True), taring(False)
    for k in list(EF):
        if k not in pakai: del EF[k]
    for nama, v in (H_ or {}).items():                                    # jejak senjata: potongan pita di sepanjang lintasan ujung yang sebenarnya, muncul berurutan lalu menyusut
      js = v["efek"].get("jejak") or []; js = [js] if isinstance(js, dict) else js
      for jk, j in enumerate(js):
        n = j["tangan"]; m = math.radians(j["miring"]); d = ARAH[n]; y = A(0, 0, 1) * math.cos(m) + d * math.sin(m); c = d * TG * .41 + JARI[n]["pn"] * TG * .165; tt = np.linspace(j["t0"], j["t1"], 57); W = v["W"]; P = []; tl = j.get("tulang") or f"tangan_{n}"; c = c * 0 if j.get("tulang") else c                    # tulang = tulang senjata sendiri (titik genggam di pangkalnya)
        for r in (j["ujung"], j["pangkal"]): X = np.array([(w[tl] @ np.append(c + y * r, 1))[:3] for w in W]); P.append(PchipInterpolator(v["t"], X, axis=0)(tt))
        g = 7; j["bagian"] = []
        for i in range(g):
            q = slice(i * 8, i * 8 + 9); U, B_ = P[0][q], P[1][q]; o = (U + B_).mean(0) / 2; u = np.linspace(i / g, (i + 1) / g, 9); al = .25 + .65 * u; M_ = U * .55 + B_ * .45; V = np.concatenate([U, M_, B_]) - o; C_ = np.concatenate([np.column_stack([np.tile(w_, (9, 1)), a_]) for w_, a_ in zip(j.get("warna") or (PT_, TT_, TM), (al, al * .60, al * 0))]); nm = f"efek_jejak_{nama.lower()}_{jk + 1}_{i + 1}"; EF[nm] = (V, kisi(3, 9), C_); j["bagian"].append((nm, o, tt[i * 8]))
    return EF
PERLU = dict(jurus=("efek_pusaran", "efek_kunang", "efek_bola", "efek_semburan"), tebasan=("efek_tebasan",), efek_hantam=("efek_hantam_kanan", "efek_hantam_kiri"), taring=("efek_taring_atas", "efek_taring_bawah"))
def perlu(H_): return {x for v in H_.values() for e in v["efek"] if e in PERLU for x in PERLU[e]}
KECIL = 1e-4
def gerak_efek(nama, v):
    """-> {efek: (T, R(kuaternion), S)} per bingkai untuk klip ini; efek yang tidak dipakai = None"""
    t, W, e = v["t"], v["W"], v["efek"]; N = len(t); O = {}
    def isi(k, f):
        T, R, S_ = [], [], []
        for i, x in enumerate(t): p, r, s = f(i, x); T.append(p); R.append(kuat(r)); S_.append(np.maximum(np.broadcast_to(s, 3), KECIL))
        O[k] = (np.array(T), np.array(R), np.array(S_))
    pop = lambda x, a, b, c: float(sst(x, a, b) * (1 - sst(x, (b + c) / 2, c)))
    for a, b, c, tl in e.get("efek_hantam", []):
        j = np.argmin(np.abs(t - b)); ujung = W[j][tl][:3, 3] + W[j][tl][:3, :3] @ ARAH[tl[7:]] * .105; isi("efek_hantam_" + tl[7:], lambda i, x, a=a, b=b, c=c, u_=ujung: (u_ + A(0, 0, .03 + .05 * (x - a)), rz(120 * (x - a)), 0 if x < a or x > c else (.25 + 1.05 * float(sst(x, a, b + .05))) * (1 - float(sst(x, b + .05, c)))))
    if "taring" in e:
        a, m, c, d = e["taring"]
        for k, s in (("efek_taring_atas", 1), ("efek_taring_bawah", -1)):
            def f(i, x, s=s): M = W[i]["kepala"]; R = M[:3, :3]; buka = .125 * float(sst(x, a, m)) * (1 - float(sst(x, m, c) ** 1.5)) + .030; z = 0 if x < a - .02 or x > d else (.35 + .65 * float(sst(x, a, m))) * (1 - float(sst(x, d - .16, d))); return M[:3, 3] + R @ A(0, .070 + s * buka, .035), R @ rx(-s * 160 * (buka - .030)), z
            isi(k, f)
    if "tebasan" in e:
        a, m, c = e["tebasan"]; jm = int(np.argmin(np.abs(t - m))); kk = np.array([(w["kaki_kanan"] @ np.array([0, -.03, .06, 1]))[:3] for w in W]); pv = W[jm]["paha_kanan"][:3, 3]; az = np.unwrap(np.arctan2(kk[:, 0] - pv[0], kk[:, 2] - pv[2])); rd = np.hypot(kk[:, 0] - pv[0], kk[:, 2] - pv[2])
        def tb_(i, x): j = min(i, jm); s = rd[j] / .60; h = float(1 - sst(x, m + .05, c)); return A(pv[0], kk[j][1], pv[2]), ry(math.degrees(az[j]) + 10 * max(0, x - m)), (0 if x < a or x > c else np.array([s, max(.02, h), s]) * float(sst(x, a - .03, a + .05)))
        isi("efek_tebasan", tb_)
    if e.get("jurus"):
        tz = POS["kepala"][1] / 1.175
        tg = lambda i: (W[i]["tangan_kanan"][:3, 3] + W[i]["tangan_kanan"][:3, :3] @ ARAH["kanan"] * .07 + W[i]["tangan_kiri"][:3, 3] + W[i]["tangan_kiri"][:3, :3] @ ARAH["kiri"] * .07) / 2
        def ps(i, x): q = float(sst(x, .30, 1.10)); h = float(1 - sst(x, 1.62, 1.90)); return A(0, .0, 0), ry(-360 * (x * .9 + .25 * x * x)), (np.array([.55 + .50 * q, max(.02, q) * tz, .55 + .50 * q]) * (.4 + .6 * h) if .30 < x < 1.90 and h > .01 else 0)
        isi("efek_pusaran", ps); isi("efek_kunang", lambda i, x: (A(0, -.25 + .25 * float(sst(x, .2, 1.2)) + .05 * math.sin(3 * x), 0), ry(95 * x), 0 if x < .2 or x > 3.1 else (.5 + .5 * float(sst(x, .2, 1.1))) * (1 - float(sst(x, 2.5, 3.1)))))
        def bl_(i, x): p = tg(i) + A(0, 0, .035); bk = float(sst(x, .98, 1.15) * (1 - sst(x, 1.36, 1.54))); p = p * (1 - bk) + A(0, 1.02 * tz, .34) * bk + A(0, .03, .05) * float(sst(x, 1.1, 1.5)); s = (.25 + .45 * float(sst(x, .45, .9)) + .60 * float(sst(x, 1.15, 1.7))) * (1 + .07 * math.sin(38 * x)); return p, ry(420 * x) @ rx(200 * x), (0 if x < .45 else s * (1 - float(sst(x, 2.30, 2.55))) * (1 - .35 * float(sst(x, 1.80, 1.95))))
        isi("efek_bola", bl_)
        def sb(i, x): p = tg(i) + A(0, 0, .09); q = float(sst(x, 1.74, 2.00)); h = float(1 - sst(x, 2.28, 2.58)); return p, rx(2) @ rz(-900 * (x - 1.7)), (0 if x < 1.74 or h < .01 else np.array([(.35 + .65 * q) * h, (.35 + .65 * q) * h, max(.02, q)]))
        isi("efek_semburan", sb)
    for nm, o, ta in [q for j in ([e["jejak"]] if isinstance(e.get("jejak"), dict) else e.get("jejak") or []) for q in j.get("bagian", [])]: isi(nm, lambda i, x, o=o, ta=ta: (o, np.eye(3), 0 if x < ta or x > ta + .20 else float(1 - .6 * sst(x, ta + .10, ta + .20))))
    for nm, f in e.get("efek_sendiri", {}).items(): isi(nm, lambda i, x, f=f: f(x, W[i]))        # f(t, W) -> (posisi, matriks putar, skala)
    return O
