# pedang.py - mesin gerak pedang (ukuran pedang dibaca dari tokoh_ukuran.py di folder tokoh): lengan mengikuti pedang (IK dengan batas pergelangan), cabut dan sarungkan sepanjang sumbu sarung, dua tangan pada gagang
from alat import *; import gerak as GR; from scipy.optimize import least_squares; from scipy.interpolate import PchipInterpolator
import tokoh_ukuran as TU
GEN = (.88, .92, .90); BUKA = (.10, .16, .05)
def ry_(v, d): return ry(d) @ v
def bing(y, tepi): y = nrm(A(*y)); z = A(*tepi); z = nrm(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
GESER = getattr(TU, "GESER", TU.TSU - .042); KIRI_G = getattr(TU, "KIRI_G", -.078)      # telapak kanan tepat di bawah pelindung; telapak kiri di dekat ujung gagang (jarak dari titik nol pedang)
def rangka_lokal(n, miring=TU.MIRING): return rangka_genggam(n, miring, GESER if n == "kanan" else 0)
KIP = lambda m: rangka_lokal("kanan", m)[0] @ rangka_lokal("kanan")[0].T                                                    # genggaman longgar: gagang berputar di telapak
def fk_lengan(Wb, n, x):
    """matriks tangan dari 8 sudut (angkat, buka, putar, siku, puntir, tekuk, puntir tangan, miring); rumus sama dengan pose()"""
    sd = -1 if n == "kanan" else 1; a, b, c, s, pu, h0, h1, h2 = x[:8]; R0 = GR.R0[n]; rb = rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); P_ = POS
    M = Wb @ M4(rb, P_[f"bahu_{n}"] - P_["badan"]); M = M @ M4(rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0.T, P_[f"lengan_atas_{n}"] - P_[f"bahu_{n}"]); M = M @ M4(R0 @ rx(-s) @ ry(-sd * pu) @ R0.T, P_[f"lengan_bawah_{n}"] - P_[f"lengan_atas_{n}"]); return M @ M4(R0 @ rx(-h0) @ ry(-sd * h1) @ rz(sd * h2) @ R0.T, P_[f"tangan_{n}"] - P_[f"lengan_bawah_{n}"])
SIKU = [0.0, -.12]                                                       # [berat, tinggi]: siku dijaga lebih rendah dari bahu + tinggi (untuk mencabut dari belakang pinggang)
def siku_dunia(Wb, n, x):
    sd = -1 if n == "kanan" else 1; a, b, c = x[:3]; R0 = GR.R0[n]; rb = rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); M = Wb @ M4(rb, POS[f"bahu_{n}"] - POS["badan"]) @ M4(rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0.T, POS[f"lengan_atas_{n}"] - POS[f"bahu_{n}"]); return (M @ np.append(POS[f"lengan_bawah_{n}"] - POS[f"lengan_atas_{n}"], 1))[:3], M[:3, 3]
LO = np.array([-65, -48, -75, 4, -75, -22, -24, -11., 6]); HI = np.array([172, 115, 95, 140, 80, 10, 24, 11., 42]); NOM = np.array([50, 14, 12, 62, 0, -6, 0, 0., TU.MIRING])
LO[8], HI[8] = getattr(TU, "KIP", (6, 42))                                # batas kemiringan gagang di telapak; senjata dari belakang pinggang perlu lebih lebar
_a55 = rangka_lokal("kanan")
def Rl_x(n, x): return rangka_lokal(n, x[8])[0]
def cari(Wb, n, p, R, x0, wz=4.0, wy=10.0, reg=.02, nom=.006, awal=False, kip=.022):
    """sudut lengan supaya genggaman tepat di p dan pedang searah R (kolom y = ujung, z = mata); unsur ke-9 = kemiringan gagang di telapak"""
    def f(x): M = fk_lengan(Wb, n, x); Rl_, c = rangka_lokal(n, x[8]); Q = M[:3, :3] @ Rl_; return np.concatenate([(M[:3, :3] @ c + M[:3, 3] - p) * 100, (Q[:, 1] - R[:, 1]) * wy, (Q[:, 2] - R[:, 2]) * wz, (x - x0) * (reg if not awal else .001), (x - NOM)[:8] * nom, [(x[8] - TU.MIRING) * kip], x[5:8] * .03] + ([] if not SIKU[0] else [(lambda e, b: [SIKU[0] * max(0, e[1] - b[1] - SIKU[1])])(*siku_dunia(Wb, n, x))]))
    S = [x0] if not awal else [x0, NOM, A(95, 10, 10, 40, 0, 0, 0, 0, 40), A(40, -10, 40, 90, 0, 0, 0, 0, 40), A(120, 20, 0, 60, 0, 0, 0, 0, 40), A(-35, 14, 50, 75, 0, 0, 0, 0, 40), A(-45, 30, -30, 60, 0, 0, 0, 0, 40), A(-30, 50, 0, 80, 40, 0, 0, 0, 60), A(-30, 50, 60, 80, -40, 0, 0, 0, 60)]; r = min((least_squares(f, np.clip(s, LO + .01, HI - .01), bounds=(LO, HI), max_nfev=40, x_scale=30.0) for s in S), key=lambda r: r.cost); return r.x, np.linalg.norm(r.fun[:3])
def ambil_x(k, n): return np.r_[k[f"lengan_{n}"], k[f"siku_{n}"], k[f"puntir_{n}"], k[f"tangan_{n}"], k.get(f"miring_{n}", TU.MIRING)].astype(float)
def isi_x(k, n, x): k[f"lengan_{n}"] = x[:3]; k[f"siku_{n}"] = float(x[3]); k[f"puntir_{n}"] = float(x[4]); k[f"tangan_{n}"] = x[5:8]; k[f"miring_{n}"] = float(x[8])

# ---------------------------------------------------------------- sarung
T0 = TU.T_SARUNG; T1 = nrm(A(.42, -.16, -.89)); _ax = nrm(np.cross(T0, T1)); _an = math.degrees(math.acos(T0 @ T1))
def putar_sumbu(ax, der): t = math.radians(der); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def sarung_lokal(h, m): R = putar_sumbu(_ax, _an * h); return M4(R, POS["sarung"] - POS["pinggul"] + R @ T0 * m + A(0, .010 * h, 0))
_pose = GR.pose
def pose_narumi(k):
    W = _pose(k); h, m = k.get("sarung", (0, 0)); W["sarung"] = W["pinggul"] @ sarung_lokal(h, m); W["pedang_sarung"] = W["sarung"] @ M4(None, POS["pedang_sarung"] - POS["sarung"])
    if "sode" in IX: W["sode"] = M4(campur_putar(W["bahu_kanan"][:3, :3], W["lengan_atas_kanan"][:3, :3], .62), W["sode"][:3, 3])      # zirah bahu mengikuti lengan sebagian
    R0 = GR.R0["kanan"]
    if "lengan_longgar" in IX: W["lengan_longgar"] = W["lengan_atas_kanan"] @ M4(R0 @ rx(-k["siku_kanan"]) @ ry(.20 * k["puntir_kanan"]) @ R0.T, POS["lengan_longgar"] - POS["lengan_atas_kanan"])          # kain lengan ikut menekuk di siku tetapi tidak ikut terpuntir
    m_ = k.get("miring_kanan", TU.MIRING); W["pedang_tangan"] = W["tangan_kanan"] @ M4(KIP(m_), rangka_lokal("kanan", m_)[1]); return W
pose_pedang = pose_narumi; campur_putar = GR.campur_putar
RP = TU.rangka_pedang()
def pedang_di_sarung(W, s):
    """rangka pedang dunia saat tercabut sejauh s dari sarung"""
    M = W["sarung"]; R = M[:3, :3] @ RP; return M[:3, :3] @ (POS["pedang_sarung"] - POS["sarung"]) + M[:3, 3] - R[:, 1] * s, R

# ---------------------------------------------------------------- penyusun klip
def pch(K, dim=None):
    t = [k[0] for k in K]; v = np.array([np.atleast_1d(k[1]) for k in K], float); f = PchipInterpolator(t, v, axis=0) if len(t) > 1 else (lambda x: v[0]); return lambda x: f(min(max(x, t[0]), t[-1]))
def halus(K): return lambda x: float(pch(K)(x)[0])
def susun(nama, lama, badan, pedang, w_kanan, hunus, kiri_sarung=None, kiri_gagang=None, sarung=None, arah=None, ulang=False, fps=60, tambah=None, mundur=False, **efek):
    """badan = [(t, pose)...]; pedang = [(t, "S", tercabut) | (t, "B", posisi terhadap tengah bahu, arah ujung, arah mata)...]; w_kanan, kiri_sarung, kiri_gagang = bobot 0-1; hunus = [(t0, t1)...] pedang di tangan; sarung = [(t, (mendatar, tarik))]; arah = putaran seluruh tubuh; mundur = lengan dipecahkan dari akhir ke awal (untuk menyarungkan ke tempat yang sulit dijangkau)"""
    KB = Kurva(badan, lama); wk = halus(w_kanan); ws = halus(kiri_sarung or [(0, 0)]); wg = halus(kiri_gagang or [(0, 0)]); fs = pch(sarung or [(0, (0, 0))]); fa = halus(arah or [(0, 0)]); N = round(lama * fps) + 1; T = np.linspace(0, lama, N); TK.FPS[nama] = fps
    def dasar_(t):
        k = KB(t); ps = fa(t); k["sarung"] = tuple(fs(t))
        if abs(ps) > 1e-6:                                                 # seluruh tubuh berputar: kaki, pinggul, pandangan
            sk = GR.SL + (1 - GR.SL) * k["asli"]; g = A(*k["geser"]); p = np.array(k["pinggul"], float); p[1] += ps; k["pinggul"] = p; yw = ((p[1] + 180) % 360) - 180; q = np.array(k["pandang"], float); q[1] += ps; k["pandang"] = q
            for n, sd in SISI: f = np.array(k[f"tapak_{n}"], float); x0 = POS[f"kaki_{n}"][0]; v = ry(ps) @ A(x0 + f[0] * sk - g[0] * sk, 0, f[2] * sk - g[2] * sk); f[0], f[2] = (v[0] + g[0] * sk - x0) / sk, (v[2] + g[2] * sk) / sk; d = (f[3] + ps - p[1] + 180) % 360 - 180; f[3] = yw + d; k[f"tapak_{n}"] = f
        if tambah: tambah(t, k)
        return k
    KD = [dasar_(t) for t in T]; WD = [pose_narumi(k) for k in KD]; tengah = lambda W: (W["badan"] @ np.append((POS["lengan_atas_kanan"] + POS["lengan_atas_kiri"]) / 2 - POS["badan"], 1))[:3]
    # kunci bebas -> kurva; kunci sarung dibaca pada saatnya
    ke = lambda t: min(N - 1, int(round(t * fps))); F = []
    for q in pedang:
        i = ke(q[0]); W = WD[i]; C = tengah(W); Ra = ry(fa(q[0]))
        if q[1] == "S": p, R = pedang_di_sarung(W, q[2]); F.append((q[0], Ra.T @ (p - C), kuat(Ra.T @ R)))
        else: Rb = bing(q[3], q[4]); F.append((q[0], A(*q[2]) - Rb[:, 1] * GESER, kuat(Rb)))          # kunci "B" menyebut letak telapak kanan
    Q = [F[0][2]]
    for f in F[1:]: Q.append(f[2] if f[2] @ Q[-1] >= 0 else -f[2])
    fp = pch([(f[0], f[1]) for f in F]); fq = pch([(f[0], q) for f, q in zip(F, Q)]); seg = [(a[0], b[0]) for a, b in zip(pedang[:-1], pedang[1:]) if a[1] == "S" and b[1] == "S"]; fsl = pch([(q[0], q[2] if q[1] == "S" else 0) for q in pedang if q[1] == "S"]) if any(q[1] == "S" for q in pedang) else None
    def sasaran(t, W):
        if fsl and (any(a - 1e-9 <= t <= b + 1e-9 for a, b in seg) or (pedang[0][1] == "S" and t <= pedang[0][0]) or (pedang[-1][1] == "S" and t >= pedang[-1][0])): return pedang_di_sarung(W, float(fsl(t)[0]))
        Ra = ry(fa(t)); q = fq(t); return tengah(W) + Ra @ fp(t), Ra @ GR.dari_kuat(q / np.linalg.norm(q))
    Rlk, ck = rangka_lokal("kanan"); XK, XS, XG = None, None, None; X = {"kanan": [], "kiri": []}; JR = {"kanan": [], "kiri": []}; gal = 0; CAT = []; XA = {}
    def pecah(urut):
        H, x0 = {}, None
        for i in urut:
            if wk(T[i]) > 1e-3: p, R = sasaran(T[i], WD[i]); x0, e = cari(WD[i]["badan"], "kanan", p, R, x0 if x0 is not None else NOM, awal=x0 is None); H[i] = (x0, e, p, R)
        return H
    def salah(h, i): Q_ = fk_lengan(WD[i]["badan"], "kanan", h[0])[:3, :3] @ Rl_x("kanan", h[0]); return h[1] + 6 * max(0, 1 - Q_[:, 1] @ h[3][:, 1])
    XA = pecah(range(N - 1, -1, -1) if mundur else range(N)); I_ = sorted(XA)
    if len(I_) > 20 and max(salah(XA[i], i) for i in I_) > 3:             # lengan tersesat di tengah gerakan: pecahkan dari kedua ujung, lalu sambungkan di tempat yang paling dekat
        XB = pecah(range(N) if mundur else range(N - 1, -1, -1)); a_, b_ = (XB, XA) if mundur else (XA, XB); ea, eb = np.array([salah(a_[i], i) for i in I_]), np.array([salah(b_[i], i) for i in I_]); lm = np.array([np.abs(a_[i][0][:5] - b_[i][0][:5]).max() for i in I_]); biaya = np.r_[0, np.cumsum(ea)] + np.r_[np.cumsum(eb[::-1])[::-1], 0] + np.r_[lm, 0] * .35 + np.r_[0, lm] * .35; c_ = int(np.argmin(biaya)); lb = max(5, round(.11 * fps)); XA = {}
        for j, i in enumerate(I_): w_ = float(sst(j, c_ - lb, c_ + lb)) if 0 < c_ < len(I_) else float(c_ == 0); XA[i] = ((1 - w_) * a_[i][0] + w_ * b_[i][0], (1 - w_) * a_[i][1] + w_ * b_[i][1], *a_[i][2:])
    for i_, (t, k, W) in enumerate(zip(T, KD, WD)):
        a = wk(t); x = ambil_x(k, "kanan")
        if a > 1e-3: XK, e, p, R = XA[i_]; gal = max(gal, e if a > .98 else 0); Q_ = fk_lengan(W['badan'], 'kanan', XK)[:3, :3] @ Rl_x('kanan', XK); CAT.append((t, e, math.degrees(math.acos(np.clip(Q_[:, 1] @ R[:, 1], -1, 1))))); x = x * (1 - a) + XK * a
        X["kanan"].append(x); M = fk_lengan(W["badan"], "kanan", x); jk = np.array(k["jari_kanan"], float) * (1 - a) + np.array(GEN) * a; JR["kanan"].append(jk)
        b, c = ws(t), wg(t); y = ambil_x(k, "kiri"); z = y * (1 - max(0, min(1, b + c)))
        if b > 1e-3: S_ = W["sarung"]; R = S_[:3, :3] @ RP; p = S_[:3, 3] + R[:, 1] * .052; XS, _ = cari(W["badan"], "kiri", p, np.stack([R[:, 0], -R[:, 1], -R[:, 2]], 1), XS if XS is not None else NOM, wz=.4, wy=7, awal=XS is None); z = z + XS * b
        if c > 1e-3: Rs = M[:3, :3] @ Rl_x('kanan', x); p = M[:3, :3] @ rangka_lokal("kanan", x[8])[1] + M[:3, 3] + Rs[:, 1] * KIRI_G; XG, _ = cari(W["badan"], "kiri", p, Rs, XG if XG is not None else NOM, wz=.6, wy=8, awal=XG is None); z = z + XG * c
        X["kiri"].append(z); q = max(0, min(1, b + c)); JR["kiri"].append(np.array(k["jari_kiri"], float) * (1 - q) + np.array(GEN) * q)
    X = {n: np.array(v) for n, v in X.items()}; JR = {n: np.array(v) for n, v in JR.items()}
    if ulang: [v.__setitem__(-1, v[0]) for v in X.values()]
    hn = lambda t: 1.0 if any(a - 1e-6 <= t < b - 1e-6 or (b >= lama and t >= a - 1e-6) for a, b in hunus) else 0.0
    def f(t):
        k = dict(KD[ke(t)]) if abs(ke(t) / fps - t) < 1e-6 else dasar_(t); u = min(t * fps, N - 1); i = min(int(u), N - 2); w = u - i
        for n in ("kanan", "kiri"): isi_x(k, n, X[n][i] * (1 - w) + X[n][i + 1] * w); k[f"jari_{n}"] = JR[n][i] * (1 - w) + JR[n][i + 1] * w
        k["hunus"] = hn(t); return k
    klip(nama, lama, f, ulang, **efek); print(f"  {nama}: selisih genggaman terbesar {gal:.1f} cm |", " ".join(f"{t:.2f}:{e:.0f}cm/{d:.0f}°/{XX[int(round(t * fps))][8]:.0f}" for XX in [X["kanan"]] for t, e, d in CAT[::3] if e > 2 or d > 9), flush=True); return f
def ujung_pedang(W, r=TU.TSU + TU.BIL): M = W["pedang_tangan"]; return M[:3, 3] + M[:3, :3] @ rangka_lokal("kanan")[0][:, 1] * r
