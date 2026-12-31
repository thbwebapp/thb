# gerak.py - pose (IK + ayun kaki), kunci waktu, dan ayunan pegas rambut/kain
from dasar import *; from scipy.interpolate import PchipInterpolator
R0 = {n: rz(sd * SP) for n, sd in SISI}; VPAHA, VBETIS = {}, {}; SL = 1.0; PEGAS, KAIN, TEGAK, BATAS, POS_EK = [], [], set(), {}, {}
def siap(D):
    """pasang data tokoh (hasil rakit) ke mesin gerak"""
    global SL, PEGAS, KAIN, TEGAK, BATAS, POS_EK
    TK.GENGGAM = D.get("GENGGAM", {}); D0.update({f"jari_{n}": j for n, j in TK.GENGGAM.items()})
    TK.PUTAR = dict(D.get("PUTAR", {})); TL[:] = D["TL"]; INDUK.clear(); INDUK.update(D["INDUK"]); POS.clear(); POS.update(D["POS"]); IX.clear(); IX.update({n: i for i, n in enumerate(TL)}); PEGAS, KAIN, TEGAK, BATAS = D["PEGAS"], D["KAIN"], D["TEGAK"], D["BATAS"]; POS_EK = {n: nrm(e) for n, e, *_ in PEGAS + KAIN}; SL = (POS["paha_kanan"][1] - YA) / (L - YA)
    for n, _ in SISI: VPAHA[n] = POS[f"betis_{n}"] - POS[f"paha_{n}"]; VBETIS[n] = POS[f"kaki_{n}"] - POS[f"betis_{n}"]
# ---- pose dasar: siaga santai
D0 = dict(geser=(0, -.016, 0), pinggul=(0, 6, 0), badan=(3, -4, 0), kepala=(-1, -2, 0), rahang=0, kedip=0)
for n, sd in SISI: D0.update({f"lengan_{n}": (4, 17, 6), f"siku_{n}": 20, f"puntir_{n}": 0, f"tangan_{n}": (4, 0, 0), f"jari_{n}": (.14, .20, .10), f"lutut_{n}": 10})
D0["tapak_kanan"] = (-.016, 0, -.045, -16, 0, 0, 0); D0["tapak_kiri"] = (.016, 0, .050, 10, 0, 0, 0)      # dx, dy, dz, toleh, jari naik, jinjit, gantung(0-1)
for n, sd in SISI: D0[f"ayun_{n}"] = (0, 0, 0, 0, 0)                      # buka samping, angkat depan, puntir paha, tekuk lutut, bobot 0-1 (kaki diayun dari pinggul, bukan dari lantai)
D0["asli"] = 0                                                           # 1 = geser/tapak sudah dalam ukuran kaki tokoh (dipakai jalan dan lari)
D0["pandang"] = (0, 0, 0)                                                # bobot 0-1, arah toleh dunia, tunduk: kepala tetap melihat sasaran saat badan berputar
def P(dasar=None, **x): return {**(dasar or D0), **x}
# nilai jari 0-1: 0 = lurus, .9 = melingkari gagang, 1 = mengepal penuh; di antaranya bercampur
JR_ = dict(telunjuk=((58, 56, 55), (78, 100, 60)), manis=((80, 20, 70), (86, 98, 58)))
IB_ = dict(genggam=((-59.5, 11.3, -22.3), 67.5), kepal=((-67.9, -1.1, -25.9), 58.7))                   # ibu jari: (vektor putar pangkal (derajat; sepanjang d, z, telapak), tekuk ruas ujung)
def sudut_jari(P_, v): g, k = np.array(P_[0], float), np.array(P_[1], float); return g * v / .9 if v <= .9 else g + (k - g) * min(1.1, (v - .9) / .1)
def _rod(r): a = np.linalg.norm(r); u = np.asarray(r, float) / max(a, 1e-9); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); a = math.radians(a); return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
def putar_ibu(n, sd, v):
    g, k = IB_["genggam"], IB_["kepal"]; g0, k0 = np.array(g[0], float), np.array(k[0], float); r, t = (g0 * v / .9, g[1] * v / .9) if v <= .9 else (g0 + (k0 - g0) * (v - .9) / .1, g[1] + (k[1] - g[1]) * (v - .9) / .1); d, pn, z = ARAH[n], JARI[n]["pn"], A(0, 0, 1); s = -sd          # dicermin: putaran berlawanan tanda untuk tangan kiri
    v1 = d * (IBU_[1][0] - IBU_[0][0]) + z * (IBU_[1][1] - IBU_[0][1]) + pn * (IBU_[1][2] - IBU_[0][2]); sb = np.cross(nrm(v1), pn); return _rod(s * (d * r[0] + z * r[1] + pn * r[2])), _rod(nrm(sb) * t)
def pose(k):
    """sudut -> matriks dunia semua tulang"""
    W = {"akar": M4(None, (0, 0, 0))}; rel = lambda n: POS[n] - POS[INDUK[n]]
    def anak(n, R=None): W[n] = W[INDUK[n]] @ M4(R, rel(n))
    sk_ = SL + (1 - SL) * k["asli"]; g = A(*k["geser"]) * sk_; W["pinggul"] = M4(rot3(k["pinggul"]), POS["pinggul"] + A(*g)); anak("badan", rot3(k["badan"])); Rk_ = rot3(k["kepala"]); pw = k["pandang"]
    if pw[0] > 0:
        Rt = W["badan"][:3, :3].T @ ry(pw[1]) @ rx(pw[2]); q_ = kuat(Rt); q_ = q_ if q_[3] >= 0 else -q_; an_ = 2 * math.degrees(math.acos(min(1, q_[3]))); Rt = campur_putar(np.eye(3), Rt, min(1, 66 / max(an_, 1e-6))); Rk_ = campur_putar(Rk_, Rt, pw[0])
    anak("kepala", Rk_); anak("rahang", rx(k["rahang"]))
    for n, sd in SISI:
        a, b, c = k[f"lengan_{n}"]; rb = ry(-sd * max(0, min(a, 100) - 40) * -.0) @ rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); anak(f"bahu_{n}", rb); anak(f"lengan_atas_{n}", rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0[n].T); anak(f"lengan_bawah_{n}", R0[n] @ rx(-k[f"siku_{n}"]) @ ry(-sd * k[f"puntir_{n}"]) @ R0[n].T); h = k[f"tangan_{n}"]; anak(f"tangan_{n}", R0[n] @ rx(-h[0]) @ ry(-sd * h[1]) @ rz(sd * h[2]) @ R0[n].T); j = k[f"jari_{n}"]
        for q, v in (("telunjuk", j[0]), ("manis", j[1])):
            for i_, a_ in enumerate(sudut_jari(JR_[q], v)): anak(f"{q}{i_ + 1}_{n}", rz(-sd * a_))
        a_, b_ = putar_ibu(n, sd, j[2]); anak(f"ibu_jari_{n}", a_); anak(f"ibu_jari2_{n}", b_)
        # kaki: IK dari pinggul ke mata kaki
        dx, dy, dz, yaw, jr, jj, gt = k[f"tapak_{n}"]; dx, dy, dz = dx * sk_, dy * sk_, dz * sk_; Ry = ry(yaw); bal = A(0, -YA, .112); tj = POS[f"kaki_{n}"] + A(dx, dy, dz) + Ry @ bal - Ry @ rx(jj) @ bal; Rk = Ry @ rx(jj - jr); hp = (W["pinggul"] @ np.append(POS[f"paha_{n}"] - POS["pinggul"], 1))[:3]; a, b = np.linalg.norm(VPAHA[n]), np.linalg.norm(VBETIS[n]); ay = k[f"ayun_{n}"]; aw = float(np.clip(ay[4], 0, 1)); gt = max(gt, aw)
        if aw > 0: Rf = W["pinggul"][:3, :3] @ rx(-ay[1]) @ rz(sd * ay[0]) @ ry(-sd * ay[2]); hf = Rf[:, 0]; kf = hp + Rf @ A(0, -a, 0); af = kf + Rf @ rx(ay[3]) @ A(0, -b, 0); tj = tj * (1 - aw) + af * aw
        v = tj - hp; d = np.linalg.norm(v); d2 = min(d, (a + b) * .9992); u = v / max(d, 1e-9); lo = k[f"lutut_{n}"]; Rp = ry(W_yaw(W["pinggul"]) * .5 + yaw * .5 + sd * lo); pol = Rp @ A(0, 0, 1); pol = nrm(pol - u * (pol @ u) + (0 if abs(pol @ u) < .97 else W["pinggul"][:3, 1] * .8)); hx = nrm(np.cross(pol, u)); hx = nrm(nrm(hx) * (1 - aw) + (lambda h: nrm(h - u * (h @ u)))(hf) * aw) if aw > 0 else hx; pol = nrm(np.cross(u, hx)) if aw > 0 else pol; ca = np.clip((a * a + d2 * d2 - b * b) / (2 * a * d2), -1, 1); t1 = u * ca + nrm(np.cross(u, hx) * -1 if (np.cross(u, hx) @ pol) < 0 else np.cross(u, hx)) * math.sqrt(1 - ca * ca); kn = hp + t1 * a; an = hp + u * d2; t2 = nrm(an - kn)
        F = lambda x, y: np.stack([x, y, np.cross(x, y)], 1)
        def putar(v0, y): v0 = nrm(v0); x0 = nrm(A(1, 0, 0) - v0 * v0[0]); x1 = nrm(hx - y * (hx @ y)); return F(x1, y) @ F(x0, v0).T
        W[f"paha_{n}"] = M4(putar(VPAHA[n], t1), hp); W[f"betis_{n}"] = M4(putar(VBETIS[n], t2), kn); Rb = W[f"betis_{n}"][:3, :3] @ rx(34); Rk = campur_putar(Rk, Rb, gt); W[f"kaki_{n}"] = M4(Rk, an)
    for n in TL:
        if n not in W: anak(n)
    return W
def rot3(r): return ry(r[1]) @ rx(r[0]) @ rz(r[2])
def W_yaw(M): f = M[:3, 2]; return math.degrees(math.atan2(f[0], f[2]))
def campur_putar(Ra, Rb, t):
    if t <= 0: return Ra
    if t >= 1: return Rb
    a, b = kuat(Ra), kuat(Rb); b = b if a @ b >= 0 else -b; q = a * (1 - t) + b * t; q /= np.linalg.norm(q); return dari_kuat(q)
def dari_kuat(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
class Kurva:
    """kunci pose -> fungsi waktu (PCHIP: tegas, tanpa kelebihan ayun)"""
    def __init__(s, K, lama): 
        if K[-1][0] < lama: K = K + [(lama, K[-1][1])]
        t = [k[0] for k in K]; s.f = {n: PchipInterpolator(t, np.array([np.atleast_1d(k[1][n]) for k in K], float), axis=0) for n in D0}
    def __call__(s, t): return {n: (lambda v: float(v[0]) if len(v) == 1 else v)(f(t)) for n, f in s.f.items()}

# ---------------------------------------------------------------- pegas
def putar_ke(a, b):
    a, b = nrm(a), nrm(b); v = np.cross(a, b); c = a @ b
    if c < -.9999: return rx(180)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def pegas(fr, dt, ulang, sub=6):
    """fr = daftar pose dunia per bingkai; menambah putaran pegas"""
    S_ = [p for p in PEGAS + KAIN]; urut = sorted(S_, key=lambda p: TL.index(p[0])); N = len(fr); st = {}; h = dt / sub; putaran = (3 if ulang else 1); hasil = [dict(w) for w in fr]
    def induk(i, f, n, extra):                                            # matriks induk pada waktu antara
        p = INDUK[n]; j = min(i + 1, N - 1) if not ulang else (i + 1) % (N - 1); a, b = extra.get(p, fr[i][p]), extra.get(p, fr[j][p]); 
        if p in extra: return extra[p]
        R = campur_putar(a[:3, :3], b[:3, :3], f); return M4(R, a[:3, 3] * (1 - f) + b[:3, 3] * f)
    total = (N - 1) * putaran + 1; diamlah = 40 if not ulang else 0
    for c in range(-diamlah, total):
        i = max(0, c) % (N - 1) if ulang else min(max(0, c), N - 1); 
        for q in range(sub):
            f = 0 if c < 0 else q / sub; ex = {}
            for n, ek, kk, rd, gv, mk in urut:
                Mp = induk(i, f, n, ex); o = Mp[:3, :3] @ (POS[n] - POS[INDUK[n]]) + Mp[:3, 3]; L_ = np.linalg.norm(ek); rd0 = Mp[:3, :3] @ ek; 
                if n not in st: st[n] = [o + rd0, np.zeros(3)]
                x, v = st[n]; acc = (o + rd0 - x) * kk + A(0, -9.8 * gv, 0) + (Mp[:3, :3] @ A(0, 9.8 * gv, 0) if n in TEGAK else 0) - v * rd * 2; v = v + acc * h; x = x + v * h; d = nrm(x - o); r0 = rd0 / L_; an = math.degrees(math.acos(np.clip(d @ r0, -1, 1)))
                if an > mk: ax = np.cross(r0, d); ax = nrm(ax); t = math.radians(mk); d = r0 * math.cos(t) + np.cross(ax, r0) * math.sin(t)
                if n in BATAS:                                            # tidak menembus badan
                    Q, lim, s_ = BATAS[n]; Bm = fr[i][Q][:3, :3]; l = Bm.T @ d; l0 = Bm.T @ r0 if 0 else (POS_EK[n]); 
                    if s_ * l[2] < s_ * l0[2] + lim: l[2] = l0[2] + s_ * lim; l = nrm(l); d = Bm @ l
                if n.startswith("kain2"):                                 # bagian bawah kain panjang: di depan / di belakang betis dan telapak
                    sisi_ = n.split("_")[2]; s_ = 1 if "depan" in n else -1; a = min(i + 1, N - 1); H0 = Mp[:3, :3].T; ak = lambda j: fr[j][f"kaki_{sisi_}"][:3, 3] + fr[j][f"kaki_{sisi_}"][:3, :3] @ A(0, -.035, .075 if s_ > 0 else -.050); q_ = ak(i) * (1 - f) + ak(a) * f - o; Pg = fr[i]["pinggul"][:3, :3]; l, t = Pg.T @ d, Pg.T @ q_; Lt = np.linalg.norm(t); t = t / max(Lt, 1e-6); th = math.atan2(s_ * l[2], -l[1]); tt = math.atan2(s_ * t[2], -t[1]) + .12; dl = tt - th + .10
                    if dl > 0 and Lt > .03: w = float(sst(dl, 0, .35)); th = th * (1 - w) + max(th, min(tt, 1.75)) * w; m_ = math.hypot(l[1], l[2]); l = nrm(A(l[0], -math.cos(th) * m_, s_ * math.sin(th) * m_))
                    sd = -1 if sisi_ == "kanan" else 1; ls = sd * (t[0] - l[0])
                    if ls > 0: l = nrm(l + A(sd * ls * .7, 0, 0))
                    d = Pg @ l
                elif n.startswith("kain"):
                    sisi_ = n.split("_")[2]; s_ = 1 if "depan" in n else -1; a = min(i + 1, N - 1); tp = nrm(fr[i][f"paha_{sisi_}"][:3, :3] @ VPAHA[sisi_] * (1 - f) + fr[a][f"paha_{sisi_}"][:3, :3] @ VPAHA[sisi_] * f); B_ = Mp[:3, :3].T; l, t = B_ @ d, B_ @ tp; dl = s_ * (t[2] - l[2]) + .03
                    if dl > 0: w = float(sst(dl, 0, .16)); l = nrm(l * (1 - w) + nrm(t + A(0, 0, s_ * .035)) * w)
                    sd = -1 if sisi_ == "kanan" else 1; ls = sd * (t[0] - l[0])
                    if ls > 0: l = nrm(l + A(sd * ls * .85, 0, 0))
                    d = Mp[:3, :3] @ l
                if n in TK.LUAR:                                          # ujung lengan panjang, selendang, sarung lengan: tetap di luar kerucut rok
                    H0 = fr[i]["pinggul"]; q_ = H0[:3, :3].T @ (o + d * L_ - H0[:3, 3]); ra, rb, rz = TK.KERUCUT(q_[1]); mg = TK.LUAR[n]; e_ = math.hypot(q_[0] / (ra + mg), (q_[2] - rz) / (rb + mg))
                    if 1e-6 < e_ < 1: q_ = A(q_[0] / e_, q_[1], rz + (q_[2] - rz) / e_); d = nrm(H0[:3, :3] @ q_ + H0[:3, 3] - o)
                x2 = o + d * L_; v = v - d * (v @ d); v = v if an <= mk else v * .5; st[n] = [x2, v]; ex[n] = M4(putar_ke(rd0, x2 - o) @ Mp[:3, :3], o)
            if q == 0 and c >= total - N: hasil[c - (total - N)].update(ex)
    if ulang: hasil[-1] = {**hasil[-1], **{n: hasil[0][n] for n, *_ in urut}}
    return hasil
# ---------------------------------------------------------------- kunci terpisah tiap saluran
class Jalur:
    """kunci terpisah tiap saluran: pinggul memimpin, lutut menyusul, telapak terakhir (gerak berurutan = natural)"""
    def __init__(s, lama, **J): s.f = {n: PchipInterpolator([k[0] for k in v], np.array([np.atleast_1d(k[1]) for k in v], float), axis=0) for n, v in J.items()}
    def __call__(s, t, **tetap): k = dict(D0); k.update({n: (lambda v: float(v[0]) if len(v) == 1 else v)(f(t)) for n, f in s.f.items()}); k.update(tetap); return k
def poros(n, toleh, jinjit, naik=0.0, dz=.112):
    """telapak tumpu berputar pada ujung sandal: ujungnya diam di tempat seperti pada D0"""
    d0 = D0[f"tapak_{n}"]; u = A(d0[0], 0, d0[2]) + (ry(d0[3]) @ A(0, 0, dz) - ry(toleh) @ A(0, 0, dz)) / SL; return (u[0], 0, u[2], toleh, naik, jinjit, 0)

# ---------------------------------------------------------------- klip
def klip(nama, lama, f, ulang=False, **efek):
    """daftarkan gerakan. f(t) -> pose, atau Kurva([(t, pose), ...], lama). efek = tebasan / efek_hantam / taring / jurus / efek_sendiri (lihat efek.py)"""
    TK.KLIP[:] = [k for k in TK.KLIP if k[0] != nama]; TK.KLIP.append((nama, lama, f, ulang, efek))
def kedipkan(t, T_): return max([max(0, 1 - abs(t - a) / .075) for a in T_] + [0])
def ss(x): x = min(1, max(0, x)); return x * x * x * (x * (6 * x - 15) + 10)
def _kaki(m, u, S, st, angkat, tum, jin, lama):
    """Jejak mata kaki pada fase u (0..1): menapak lurus dengan kecepatan tetap, lalu mengayun. Hasil (z, y, tekuk telapak; + = tumit naik)."""
    U = m.U; ya, zj, zt = U["ya"], U["zjari"], U["ztumit"]
    def tapak(v):                                                                                       # v = 0..1 selama menapak
        zc = S * (1 - 2 * v); f = -tum * (1 - ss(v / .22)) if v < .22 else jin * ss((v - .55) / .45) ** 1.3 if v > .55 else 0.0; q = zt if f < 0 else zj; R = rx(f); p = R @ A(0, -ya, q); return zc + q - p[2], -p[1], f
    if u < st: return tapak(u / st)
    v = (u - st) / (1 - st); a, b = tapak(1.0), tapak(0.0); w = v - math.sin(TAU * v) / TAU * .55; h = math.sin(math.pi * v) ** 1.2; return a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * ss(v) + angkat * h, a[2] + (b[2] - a[2]) * ss(v * 1.05)
def langkah(T, S_, st, angkat, tum, jin, naik, tekuk, lengan, condong, pinggul=5):
    """jalan / lari di tempat: T lama satu putaran, S_ setengah panjang langkah, st bagian waktu menapak, angkat tinggi kaki, tum/jin sudut tumit mendarat / jari menolak, lengan(k, n, sd, w, u) mengisi ayunan tangan. Hasil (fungsi pose, kecepatan m/s pada tubuh 1,5 m)"""
    U = dict(H=H, s=1.0, L=POS["paha_kanan"][1], yl=POS["betis_kanan"][1], ya=YA, zjari=.112, ztumit=-.062); S_ = S_ * SL; m_ = types.SimpleNamespace(U=U); h0 = (U["L"] - YA) * tekuk + YA
    def f(t):
        u = (t / T) % 1; k = dict(D0); k["asli"] = 1; b = math.cos(2 * TAU * (u - (st - .5) / 2 - .02)); k["geser"] = (.010 * math.sin(TAU * u + .6), h0 - U["L"] - naik * b, 0); pt = pinggul * math.sin(TAU * u + 1.4); k["pinggul"] = (condong * .4, -pt, 1.2 * math.sin(TAU * u + .6)); k["badan"] = (condong * .6, pt * 2, -1.2 * math.sin(TAU * u + .6)); k["kepala"] = (-condong * .85, -pt, 0); k["kedip"] = 0
        for n, sd in SISI: v = (u + (0 if sd > 0 else .5)) % 1; z, y, q = _kaki(m_, v, S_, st, angkat, tum, jin, T); k[f"tapak_{n}"] = (-sd * .004, y - YA, z + .004, 0, -q, 0, 0); k[f"lutut_{n}"] = 4; lengan(k, n, sd, math.sin(TAU * v + 2.0), u)
        return k
    return f, 2 * S_ / (st * T)
def ujung_tangan(W, n, s=.07, telapak=0.0): return W[f"tangan_{n}"][:3, 3] + W[f"tangan_{n}"][:3, :3] @ (ARAH[n] * s + JARI[n]["pn"] * telapak)
def satukan(p, jarak=.028, saluran=2, lo=-45, hi=70, s=.07):
    """sesuaikan putaran kedua lengan supaya telapak tepat berjarak `jarak` meter pada proporsi tokoh ini (berdoa, membentuk segel, memegang bola)"""
    def d(c):
        q = dict(p)
        for n, _ in SISI: l = list(q[f"lengan_{n}"]); l[saluran] = c; q[f"lengan_{n}"] = tuple(l)
        W = pose(q); return ujung_tangan(W, "kiri", s)[0] - ujung_tangan(W, "kanan", s)[0], q
    c = min(np.linspace(lo, hi, 47), key=lambda c: abs(d(c)[0] - jarak))
    for r in (1.0, .3, .1): c = min(np.linspace(c - 2.5 * r, c + 2.5 * r, 7), key=lambda c: abs(d(c)[0] - jarak))
    return d(c)[1]

def hitung(fps=30, hanya=None):
    H_ = {}
    for nama, lama, f, ul, ef in TK.KLIP:
        if hanya and nama not in hanya: continue
        N = max(2, round(lama * TK.FPS.get(nama, fps)) + 1); t = np.linspace(0, lama, N); K_ = [{**f(x), **{f"jari_{n}": j for n, j in TK.GENGGAM.items()}} for x in t]; fr = [pose(k) for k in K_]; 
        if ul: fr[-1] = fr[0]
        fr = pegas(fr, lama / (N - 1), ul)
        if not ul and max(np.abs(np.asarray(K_[0][q], float) - np.asarray(K_[-1][q], float)).max() / (.01 if q == "geser" else 1.5) for q in ("geser", "lengan_kanan", "badan")) < 1:                                                         # awal dan akhir menyatu dengan sikap Diam
            for i in range(N):
                w = float(sst(t[i], lama - .30, lama)); 
                if w > 0:
                    for n, *_ in sorted(PEGAS + KAIN, key=lambda p: TL.index(p[0])): Pm = fr[i][INDUK[n]]; Rn = campur_putar(Pm[:3, :3].T @ fr[i][n][:3, :3], fr[0][INDUK[n]][:3, :3].T @ fr[0][n][:3, :3], w); fr[i][n] = Pm @ M4(Rn, POS[n] - POS[INDUK[n]])
        if TK.PUTAR:                                                                                        # benda yang berputar sendiri (bilah turbin, roda): TK.PUTAR[tulang] = (sumbu, fungsi(klip, detik, lama) -> derajat)
            fr = [dict(W) for W in fr]
            for n, (sb, fn) in TK.PUTAR.items():
                sb = np.asarray(sb, float) / np.linalg.norm(sb); Kx = np.array([[0, -sb[2], sb[1]], [sb[2], 0, -sb[0]], [-sb[1], sb[0], 0]])
                for i in range(N): q = math.radians(fn(nama, t[i], lama)); fr[i][n] = fr[i][n] @ M4(np.eye(3) + math.sin(q) * Kx + (1 - math.cos(q)) * Kx @ Kx, (0, 0, 0))
        H_[nama] = dict(hunus=[float(k.get("hunus", 0)) for k in K_], t=t, W=fr, kedip=[float(k["kedip"]) for k in K_], mulut=[float(np.clip(k["rahang"] / 34, 0, 1)) for k in K_], ulang=ul, efek=ef, lama=lama)
    return H_
