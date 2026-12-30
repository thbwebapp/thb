# gerak.py - pose (IK kaki), kain/rambut/lentera berayun (pegas), klip gerakan, gerak efek
from dasar import *; import pickle; POS.update(pickle.load(open('rakit.pkl', 'rb'))['POS']); from scipy.interpolate import PchipInterpolator
import types, gerak3d as G3
R0 = {n: rz(sd * SP) for n, sd in SISI}; VPAHA = {n: POS[f"betis_{n}"] - POS[f"paha_{n}"] for n, _ in SISI}; VBETIS = {n: POS[f"kaki_{n}"] - POS[f"betis_{n}"] for n, _ in SISI}
nrm = lambda v: v / max(np.linalg.norm(v), 1e-12)
# ---- pose dasar: siaga santai
D0 = dict(geser=(0, -.016, 0), pinggul=(0, 6, 0), badan=(3, -4, 0), kepala=(-1, -2, 0), rahang=0, kedip=0)
for n, sd in SISI: D0.update({f"lengan_{n}": (4, 17, 6), f"siku_{n}": 20, f"puntir_{n}": 0, f"tangan_{n}": (4, 0, 0), f"jari_{n}": (.14, .20, .10), f"lutut_{n}": 10})
D0["tapak_kanan"] = (-.016, 0, -.045, -16, 0, 0, 0); D0["tapak_kiri"] = (.016, 0, .050, 10, 0, 0, 0)      # dx, dy, dz, toleh, jari naik, jinjit, gantung(0-1)
for n, sd in SISI: D0[f"ayun_{n}"] = (0, 0, 0, 0, 0)                      # buka samping, angkat depan, puntir paha, tekuk lutut, bobot 0-1 (kaki diayun dari pinggul, bukan dari lantai)
D0["pandang"] = (0, 0, 0)                                                # bobot 0-1, arah toleh dunia, tunduk: kepala tetap melihat sasaran saat badan berputar
def P(dasar=None, **x): return {**(dasar or D0), **x}
def pose(k):
    """sudut -> matriks dunia semua tulang"""
    W = {"akar": M4(None, (0, 0, 0))}; rel = lambda n: POS[n] - POS[INDUK[n]]
    def anak(n, R=None): W[n] = W[INDUK[n]] @ M4(R, rel(n))
    g = k["geser"]; W["pinggul"] = M4(rot3(k["pinggul"]), POS["pinggul"] + A(*g)); anak("badan", rot3(k["badan"])); Rk_ = rot3(k["kepala"]); pw = k["pandang"]
    if pw[0] > 0:
        Rt = W["badan"][:3, :3].T @ ry(pw[1]) @ rx(pw[2]); q_ = kuat(Rt); q_ = q_ if q_[3] >= 0 else -q_; an_ = 2 * math.degrees(math.acos(min(1, q_[3]))); Rt = campur_putar(np.eye(3), Rt, min(1, 66 / max(an_, 1e-6))); Rk_ = campur_putar(Rk_, Rt, pw[0])
    anak("kepala", Rk_); anak("rahang", rx(k["rahang"]))
    for n, sd in SISI:
        a, b, c = k[f"lengan_{n}"]; rb = ry(-sd * max(0, min(a, 100) - 40) * -.0) @ rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); anak(f"bahu_{n}", rb); anak(f"lengan_atas_{n}", rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0[n].T); anak(f"lengan_bawah_{n}", R0[n] @ rx(-k[f"siku_{n}"]) @ ry(-sd * k[f"puntir_{n}"]) @ R0[n].T); h = k[f"tangan_{n}"]; anak(f"tangan_{n}", R0[n] @ rx(-h[0]) @ ry(-sd * h[1]) @ rz(sd * h[2]) @ R0[n].T); j = k[f"jari_{n}"]
        for q, v in (("telunjuk", j[0]), ("manis", j[1])): anak(f"{q}1_{n}", rz(-sd * 84 * v)); anak(f"{q}2_{n}", rz(-sd * 98 * v))
        z_ = A(0, 0, 1); v0 = ARAH[n] * .41 + z_ * .22 + JARI[n]['pn'] * .11; v1 = ARAH[n] * .36 - z_ * .13 + JARI[n]['pn'] * .40; v0, v1 = nrm(v0), nrm(v1); K = nrm(np.cross(v0, v1)); th = math.acos(v0 @ v1) * j[2]; Kx = np.array([[0, -K[2], K[1]], [K[2], 0, -K[0]], [-K[1], K[0], 0]]); anak(f"ibu_jari_{n}", np.eye(3) + math.sin(th) * Kx + (1 - math.cos(th)) * Kx @ Kx)
        # kaki: IK dari pinggul ke mata kaki
        dx, dy, dz, yaw, jr, jj, gt = k[f"tapak_{n}"]; Ry = ry(yaw); bal = A(0, -YA, .112); tj = POS[f"kaki_{n}"] + A(dx, dy, dz) + Ry @ bal - Ry @ rx(jj) @ bal; Rk = Ry @ rx(jj - jr); hp = (W["pinggul"] @ np.append(POS[f"paha_{n}"] - POS["pinggul"], 1))[:3]; a, b = np.linalg.norm(VPAHA[n]), np.linalg.norm(VBETIS[n]); ay = k[f"ayun_{n}"]; aw = float(np.clip(ay[4], 0, 1)); gt = max(gt, aw)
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
def arah_lengan(n, sd): return nrm(A(sd * .250, .700, 0) - POS[f"lengan_baju_{n}"])
PEGAS = []                                                               # tulang, ekor istirahat (dunia), kaku, redam, gravitasi, sudut maks
for n, sd in SISI: PEGAS += [(f"rambut_{n}", A(0, -.11, .004), 95, 5.5, .55, 38), (f"rambut_blk_{n}", A(sd * .01, -.12, -.01), 105, 5.5, .5, 32), (f"pita_{n}", A(sd * .11, -.02, 0), 190, 6, .25, 26), (f"lengan_baju_{n}", arah_lengan(n, sd) * .22, 26, 4.2, 1.5, 100)]
PEGAS += [("jepit", A(.0, -.05, 0), 22, 2.6, 1.0, 75), ("rumbai", A(.0, -.10, .012), 26, 3.0, 1.0, 70), ("lentera_1", POS["lentera_2"] - POS["lentera_1"], 9, 2.6, 1.0, 48), ("lentera_2", A(0, -.12, 0), 14, 2.6, 1.0, 42)]
KAIN = [(f"kain_{d}_{n}", A(0, -.24, 0), 105, 7.0, .9, 70) for d in ("depan", "belakang") for n in ("kanan", "kiri")]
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
                if n.startswith("kain"):
                    sisi_ = n.split("_")[2]; s_ = 1 if "depan" in n else -1; a = min(i + 1, N - 1); tp = nrm(fr[i][f"paha_{sisi_}"][:3, :3] @ VPAHA[sisi_] * (1 - f) + fr[a][f"paha_{sisi_}"][:3, :3] @ VPAHA[sisi_] * f); B_ = Mp[:3, :3].T; l, t = B_ @ d, B_ @ tp; dl = s_ * (t[2] - l[2]) + .03
                    if dl > 0: w = float(sst(dl, 0, .16)); l = nrm(l * (1 - w) + nrm(t + A(0, 0, s_ * .035)) * w)
                    sd = -1 if sisi_ == "kanan" else 1; ls = sd * (t[0] - l[0])
                    if ls > 0: l = nrm(l + A(sd * ls * .85, 0, 0))
                    d = Mp[:3, :3] @ l
                x2 = o + d * L_; v = v - d * (v @ d); v = v if an <= mk else v * .5; st[n] = [x2, v]; ex[n] = M4(putar_ke(rd0, x2 - o) @ Mp[:3, :3], o)
            if q == 0 and c >= total - N: hasil[c - (total - N)].update(ex)
    if ulang: hasil[-1] = {**hasil[-1], **{n: hasil[0][n] for n, *_ in urut}}
    return hasil
TEGAK = {n for n, *_ in PEGAS + KAIN if not n.startswith("lengan_baju")}   # gravitasi dinetralkan pada sikap berdiri tegak
POS_EK = {n: nrm(e) for n, e, *_ in PEGAS + KAIN}
BATAS = {"lentera_1": ("badan", -.03, -1), "lentera_2": ("badan", -.10, -1), "rumbai": ("pinggul", -.02, 1)}

# ---------------------------------------------------------------- klip
KLIP = []                                                                 # nama, lama, fungsi, ulang, efek
def klip(nama, lama, f, ulang=False, efek=None): KLIP.append((nama, lama, f, ulang, efek or {}))
def kedipkan(t, T_): return max([max(0, 1 - abs(t - a) / .075) for a in T_] + [0])
def diam(t):
    b = math.sin(TAU * t / 4); c = math.sin(TAU * t / 4 + 1.1); k = dict(D0); k["geser"] = (.004 * c, -.016 - .003 * b, 0); k["badan"] = (3 + 1.3 * b, -4 + 1.2 * c, .5 * c); k["kepala"] = (-1 - 1.1 * b, -2 + 2.5 * math.sin(TAU * t / 4 + .5), 0); k["kedip"] = kedipkan(t, (1.4, 3.3))
    for n, sd in SISI: k[f"lengan_{n}"] = (4 + 1.4 * b, 17 + 1.2 * b, 6); k[f"siku_{n}"] = 20 + 2.5 * b; k[f"jari_{n}"] = (.14 + .03 * c, .20 + .04 * c, .10)
    return k
klip("Diam", 4.0, diam, True)
m_ = types.SimpleNamespace(U=dict(H=H, s=1.0, L=L, yl=YL, ya=YA, zjari=.112, ztumit=-.062))
def langkah(T, S_, st, angkat, tum, jin, naik, tekuk, lengan, condong, pinggul=5):
    h0 = (L - YA) * tekuk + YA
    def f(t):
        u = (t / T) % 1; k = dict(D0); b = math.cos(2 * TAU * (u - (st - .5) / 2 - .02)); k["geser"] = (.010 * math.sin(TAU * u + .6), h0 - L - naik * b, 0); pt = pinggul * math.sin(TAU * u + 1.4); k["pinggul"] = (condong * .4, -pt, 1.2 * math.sin(TAU * u + .6)); k["badan"] = (condong * .6, pt * 2, -1.2 * math.sin(TAU * u + .6)); k["kepala"] = (-condong * .85, -pt, 0); k["kedip"] = 0
        for n, sd in SISI: v = (u + (0 if sd > 0 else .5)) % 1; z, y, q = G3._kaki(m_, v, S_, st, angkat, tum, jin, T); k[f"tapak_{n}"] = (-sd * .004, y - YA, z + .004, 0, -q, 0, 0); k[f"lutut_{n}"] = 4; lengan(k, n, sd, math.sin(TAU * v + 2.0), u)
        return k
    return f, 2 * S_ / (st * T)
def ay_jalan(k, n, sd, w, u): k[f"lengan_{n}"] = (-20 * w + 3, 17, 8); k[f"siku_{n}"] = 20 + 16 * max(0, .5 - .5 * w); k[f"jari_{n}"] = (.2, .26, .15)
def ay_lari(k, n, sd, w, u): k[f"lengan_{n}"] = (-52 + 5 * w, 24, 0); k[f"siku_{n}"] = 12 + 4 * w; k[f"jari_{n}"] = (.10, .16, .05); k[f"tangan_{n}"] = (-10, 0, 0)
fj, vj = langkah(1.0, .185, .60, .085, 14, 30, .011, .985, ay_jalan, 4); klip("Jalan", 1.0, fj, True)
fl, vl = langkah(.56, .250, .38, .19, 4, 42, .026, .925, ay_lari, 34, 7); klip("Lari", .56, fl, True)
KEC = {"Jalan": round(vj, 2), "Lari": round(vl, 2)}

KEPAL = (1.0, 1.02, 1.0)
def jaga(**x):                                                            # sikap tinju: dua kepalan menjaga dagu
    k = P(geser=(0, -.050, .005), pinggul=(4, -8, 0), badan=(9, -8, 0), kepala=(-6, 14, 0))
    k.update(lengan_kanan=(46, 20, 10), siku_kanan=112, tangan_kanan=(0, 0, 0), jari_kanan=KEPAL, lengan_kiri=(58, 16, 10), siku_kiri=96, tangan_kiri=(0, 0, 0), jari_kiri=KEPAL, tapak_kanan=(-.040, 0, -.120, -28, 0, 14, 0), tapak_kiri=(.030, 0, .105, 6, 0, 0, 0)); k.update(x); return k
def pukul_kanan(m=1.0): return jaga(geser=(.012, -.074, .085), pinggul=(5, 24, 0), badan=(11, 26, 0), kepala=(-10, -44, 0), lengan_kanan=(93, 44, 0), siku_kanan=4, puntir_kanan=42, tangan_kanan=(0, 30, 0), lengan_kiri=(40, 24, 10), siku_kiri=118, tapak_kanan=(-.030, 0, -.110, 8, 0, 34, 0), tapak_kiri=(.030, 0, .175, 8, 0, 0, 0))
def pukul_kiri(): return jaga(geser=(-.010, -.070, .105), pinggul=(5, -24, 0), badan=(11, -30, 0), kepala=(-10, 48, 0), lengan_kiri=(93, 48, 0), siku_kiri=4, puntir_kiri=42, tangan_kiri=(0, 30, 0), lengan_kanan=(40, 24, 10), siku_kanan=118, tapak_kanan=(-.040, 0, -.110, -24, 0, 22, 0), tapak_kiri=(.030, 0, .175, 4, 0, 0, 0))
K = [(0, D0), (.24, jaga(geser=(-.012, -.066, -.030), pinggul=(2, -22, 0), badan=(6, -24, 0), kepala=(-4, 38, 0), lengan_kanan=(24, 26, 10), siku_kanan=124)), (.36, pukul_kanan()), (.47, {**pukul_kanan(), "geser": (.012, -.078, .092)}), (.62, jaga(geser=(.006, -.066, .070), pinggul=(3, 20, 0), badan=(8, 20, 0), kepala=(-6, -30, 0), lengan_kiri=(28, 26, 10), siku_kiri=122, tapak_kiri=(.030, 0, .175, 8, 0, 0, 0))), (.75, pukul_kiri()), (.90, {**pukul_kiri(), "geser": (-.010, -.074, .112)}), (1.10, jaga(tapak_kiri=(.026, 0, .140, 6, 0, 0, 0))), (1.50, D0)]
klip("Pukul", 1.5, Kurva(K, 1.5), False, dict(efek_hantam=[(.33, .36, .52, "tangan_kanan"), (.72, .75, .92, "tangan_kiri")]))

def udara(dy, **x): return P(**x)
jk = dict(badan=(24, -2, 0), pinggul=(14, 2, 0), kepala=(-22, 0, 0))
def kaki2(dy, dz=(0, 0), jj=0, jr=0, gt=0, dx=.016): return dict(tapak_kanan=(-dx, dy, dz[0], -8, jr, jj, gt), tapak_kiri=(dx, dy, dz[1], 8, jr, jj, gt))
def lg(a, b, c, e, **x): return dict(lengan_kanan=(a, b, c), lengan_kiri=(a, b, c), siku_kanan=e, siku_kiri=e, **x)
TJ = .40
K = [(0, D0), (.30, P(geser=(0, -.190, -.030), **jk, **kaki2(0, (-.03, .03)), **lg(-48, 24, 0, 22))), (.42, P(geser=(0, -.010, .010), badan=(-2, 0, 0), pinggul=(2, 0, 0), kepala=(-8, 0, 0), **kaki2(0, (-.03, .03), 46), **lg(60, 34, 0, 30))), (.50, P(geser=(0, .13, .010), badan=(-6, 0, 0), pinggul=(-2, 0, 0), kepala=(-6, 0, 0), **kaki2(.125, (-.05, .00), 40, 0, .5), **lg(140, 30, 0, 22, jari_kanan=(0, .05, 0), jari_kiri=(0, .05, 0)))),
     (.70, P(geser=(0, TJ, 0), badan=(10, 0, 0), pinggul=(6, 0, 0), kepala=(-6, 0, 0), tapak_kanan=(-.02, TJ + .20, .02, -6, 0, 0, 1), tapak_kiri=(.02, TJ + .10, -.10, 6, 0, 0, 1), lutut_kanan=14, lutut_kiri=12, **lg(112, 52, 0, 34))), (.90, P(geser=(0, .13, 0), badan=(6, 0, 0), pinggul=(2, 0, 0), kepala=(4, 0, 0), **kaki2(.125, (-.02, .03), 18, 0, .2), **lg(80, 62, 0, 26))), (.985, P(geser=(0, -.055, 0), badan=(14, 0, 0), pinggul=(6, 0, 0), kepala=(-6, 0, 0), **kaki2(0, (-.035, .04), 0), **lg(52, 48, 0, 30))), (1.10, P(geser=(0, -.170, -.015), **jk, **kaki2(0, (-.035, .04)), **lg(30, 38, 0, 34))), (1.55, D0)]
klip("Lompat", 1.55, Kurva(K, 1.55))

CAKAR = (.30, .34, .30)
def cakar(k, a, b, e, c=0): k.update(lengan_kanan=(a, b, c), lengan_kiri=(a, b, c), siku_kanan=e, siku_kiri=e, puntir_kanan=30, puntir_kiri=30, tangan_kanan=(-14, 10, 0), tangan_kiri=(-14, 10, 0), jari_kanan=CAKAR, jari_kiri=CAKAR); return k
tb = dict(tapak_kanan=(-.045, 0, -.130, -22, 0, 0, 0), tapak_kiri=(.030, 0, .080, 6, 0, 0, 0)); tm = dict(tapak_kanan=(-.045, 0, -.140, -12, 0, 32, 0), tapak_kiri=(.030, 0, .220, 6, 0, 0, 0))
g1 = cakar(P(geser=(0, -.085, -.065), pinggul=(-4, -4, 0), badan=(-10, -4, 0), kepala=(-14, 6, 0), rahang=16, **tb), 30, 56, 92); g2 = cakar(P(geser=(0, -.115, .165), pinggul=(16, 0, 0), badan=(26, 0, 0), kepala=(-42, 0, 0), rahang=38, **tm), 66, 44, 52); g3 = cakar(P(geser=(0, -.125, .190), pinggul=(18, 0, 0), badan=(30, 0, 0), kepala=(-36, 0, 0), rahang=0, **tm), 72, 22, 64)
K = [(0, D0), (.28, g1), (.36, {**g1, "rahang": 26, "badan": (-12, -4, 0)}), (.50, g2), (.575, g3), (.66, {**g3, "kepala": (-38, 12, 7)}), (.75, {**g3, "kepala": (-38, -12, -7)}), (.84, {**g3, "kepala": (-37, 7, 4)}), (.98, cakar(P(geser=(0, -.090, .080), pinggul=(4, 0, 0), badan=(4, 0, 0), kepala=(-12, 0, 0), rahang=12, tapak_kanan=(-.045, 0, -.140, -18, 0, 10, 0), tapak_kiri=(.030, 0, .180, 6, 0, 0, 0)), 40, 46, 70)), (1.45, D0)]
klip("Gigit", 1.45, Kurva(K, 1.45), False, dict(taring=(.34, .50, .575, .86)))

class Jalur:
    """kunci terpisah tiap saluran: pinggul memimpin, lutut menyusul, telapak terakhir (gerak berurutan = natural)"""
    def __init__(s, lama, **J): s.f = {n: PchipInterpolator([k[0] for k in v], np.array([np.atleast_1d(k[1]) for k in v], float), axis=0) for n, v in J.items()}
    def __call__(s, t, **tetap): k = dict(D0); k.update({n: (lambda v: float(v[0]) if len(v) == 1 else v)(f(t)) for n, f in s.f.items()}); k.update(tetap); return k
def poros(n, toleh, jinjit, naik=0.0, dz=.112):
    """telapak tumpu berputar pada ujung sandal: ujungnya diam di tempat seperti pada D0"""
    d0 = D0[f"tapak_{n}"]; u = A(d0[0], 0, d0[2]) + ry(d0[3]) @ A(0, 0, dz) - ry(toleh) @ A(0, 0, dz); return (u[0], 0, u[2], toleh, naik, jinjit, 0)
TT = 1.60; dk, dl = D0["tapak_kanan"], D0["tapak_kiri"]
jt = Jalur(TT,
    geser=[(0, D0["geser"]), (.17, (.016, -.066, -.020)), (.31, (.060, -.040, .050)), (.42, (.054, .008, .108)), (.53, (.032, .060, .146)), (.63, (.030, .056, .150)), (.80, (.050, -.004, .100)), (.98, (.030, -.050, .040)), (1.10, (.012, -.064, .012)), (1.30, (.004, -.040, .004)), (TT, D0["geser"])],
    pinggul=[(0, D0["pinggul"]), (.17, (5, -16, 0)), (.29, (5, 2, -2)), (.40, (0, 38, -12)), (.51, (-4, 78, -27)), (.62, (-4, 88, -30)), (.76, (0, 64, -16)), (.92, (4, 24, -4)), (1.08, (6, 4, 0)), (TT, D0["pinggul"])],
    badan=[(0, D0["badan"]), (.18, (9, -16, 0)), (.33, (8, -20, 2)), (.45, (3, -30, 1)), (.56, (0, -32, 0)), (.66, (1, -22, 1)), (.84, (8, 4, 3)), (1.06, (13, 4, 0)), (1.28, (6, -2, 0)), (TT, D0["badan"])],
    pandang=[(0, (0, 0, 0)), (.16, (.9, 0, 4)), (.60, (1, 0, 2)), (1.05, (.9, 0, 4)), (TT, (0, 0, 0))],
    ayun_kanan=[(0, (6, -14, 0, 30, 0)), (.24, (8, -20, 0, 50, 0)), (.33, (26, 22, 18, 96, .75)), (.41, (56, 46, 26, 122, 1)), (.47, (70, 34, 16, 98, 1)), (.535, (79, 16, 4, 8, 1)), (.60, (81, 13, 2, 5, 1)), (.70, (76, 28, 12, 74, 1)), (.80, (50, 40, 16, 104, 1)), (.91, (20, 28, 8, 82, .8)), (1.02, (8, 6, 0, 40, 0)), (TT, (6, -14, 0, 30, 0))],
    tapak_kanan=[(0, dk), (.12, (dk[0], 0, dk[2], -18, 0, 10, 0)), (.27, (dk[0], .004, dk[2] + .010, -6, 0, 50, .1)), (.40, (dk[0], .05, dk[2] + .06, 0, 0, 40, 1)), (.88, (dk[0], .06, dk[2] + .06, -4, 0, 12, .7)), (.96, (dk[0], .030, dk[2] + .02, -8, 0, 12, .3)), (1.04, (dk[0], .002, dk[2], -12, 0, 8, 0)), (1.12, (dk[0], 0, dk[2], -16, 0, 0, 0)), (TT, dk)],
    toleh_tumpu=[(0, (dl[3], 0)), (.24, (14, 0)), (.36, (34, 8)), (.44, (64, 17)), (.54, (98, 22)), (.63, (102, 18)), (.78, (72, 12)), (.94, (28, 5)), (1.08, (10, 0)), (TT, (dl[3], 0))],
    lutut_kiri=[(0, 10), (.5, 2), (.7, 2), (1.1, 12), (TT, 10)],
    lengan_kiri=[(0, D0["lengan_kiri"]), (.18, (56, 14, 12)), (.42, (52, 16, 16)), (.56, (50, 20, 18)), (.80, (54, 16, 14)), (1.08, (52, 14, 12)), (TT, D0["lengan_kiri"])], siku_kiri=[(0, 20), (.18, 104), (.54, 118), (.80, 108), (1.10, 100), (TT, 20)],
    lengan_kanan=[(0, D0["lengan_kanan"]), (.18, (46, 18, 10)), (.32, (34, 24, 6)), (.44, (0, 26, 0)), (.55, (-44, 20, 0)), (.64, (-50, 18, 0)), (.84, (2, 26, 4)), (1.06, (44, 20, 10)), (TT, D0["lengan_kanan"])], siku_kanan=[(0, 20), (.18, 108), (.34, 92), (.48, 48), (.58, 26), (.68, 30), (.86, 74), (1.08, 102), (TT, 20)],
    jari_kanan=[(0, D0["jari_kanan"]), (.18, (1, 1, 1)), (1.12, (1, 1, 1)), (TT, D0["jari_kanan"])], jari_kiri=[(0, D0["jari_kiri"]), (.18, (1, 1, 1)), (1.12, (1, 1, 1)), (TT, D0["jari_kiri"])])
def tendang(t): k = jt(t); tl = k.pop("toleh_tumpu"); k["tapak_kiri"] = poros("kiri", tl[0], tl[1]); return k
klip("Tendang", TT, tendang, False, dict(tebasan=(.44, .56, .76)))

SEGEL = (0.0, 1.0, .75); kd = dict(tapak_kanan=(-.075, 0, -.050, -22, 0, 0, 0), tapak_kiri=(.075, 0, .050, 22, 0, 0, 0))
def segel(**x): return P(**{**dict(geser=(0, -.050, 0), pinggul=(2, 0, 0), badan=(6, 0, 0), kepala=(10, 0, 0), lengan_kanan=(48, -4, 23), siku_kanan=108, lengan_kiri=(48, -4, 23), siku_kiri=108, tangan_kanan=(8, 0, 0), tangan_kiri=(8, 0, 0), jari_kanan=SEGEL, jari_kiri=SEGEL, **kd), **x})
def tolak(**x): return P(**{**dict(geser=(0, -.115, .085), pinggul=(8, 0, 0), badan=(14, 0, 0), kepala=(-18, 0, 0), lengan_kanan=(106, -3, 0), siku_kanan=8, lengan_kiri=(106, -3, 0), siku_kiri=8, puntir_kanan=50, puntir_kiri=50, tangan_kanan=(-26, 34, 0), tangan_kiri=(-26, 34, 0), jari_kanan=(.05, .08, 0), jari_kiri=(.05, .08, 0), tapak_kanan=(-.060, 0, -.170, -24, 0, 18, 0), tapak_kiri=(.050, 0, .185, 10, 0, 0, 0)), **x})
buka = P(geser=(0, -.070, -.010), pinggul=(-2, 0, 0), badan=(-6, 0, 0), kepala=(-4, 0, 0), lengan_kanan=(28, 96, 0), siku_kanan=26, lengan_kiri=(28, 96, 0), siku_kiri=26, puntir_kanan=-20, puntir_kiri=-20, tangan_kanan=(-10, 0, 0), tangan_kiri=(-10, 0, 0), jari_kanan=(.08, .1, 0), jari_kiri=(.08, .1, 0), **kd)
tarik = P(geser=(0, -.125, -.060), pinggul=(0, -10, 0), badan=(4, -12, 0), kepala=(-6, 20, 0), lengan_kanan=(18, 20, 20), siku_kanan=96, lengan_kiri=(40, 4, 40), siku_kiri=92, puntir_kanan=20, puntir_kiri=20, tangan_kanan=(-8, 0, 0), tangan_kiri=(-8, 0, 0), jari_kanan=(.2, .25, .1), jari_kiri=(.2, .25, .1), tapak_kanan=(-.060, 0, -.150, -26, 0, 0, 0), tapak_kiri=(.050, 0, .110, 12, 0, 0, 0))
K = [(0, D0), (.36, segel()), (.90, segel(geser=(0, -.062, 0), kepala=(13, 0, 0))), (1.18, buka), (1.32, {**buka, "geser": (0, -.066, -.012)}), (1.56, tarik), (1.68, {**tarik, "geser": (0, -.132, -.070)}), (1.80, tolak()), (1.90, tolak(geser=(0, -.120, .092))), (2.02, tolak(geser=(0, -.114, .082))), (2.14, tolak(geser=(0, -.120, .090))), (2.26, tolak(geser=(0, -.114, .083))), (2.38, tolak(geser=(0, -.119, .088))), (2.62, tolak(geser=(0, -.112, .080))), (3.30, D0)]
kj = Kurva(K, 3.3)
def jurus(t): k = kj(t); k["kedip"] = float(sst(t, .36, .46) * (1 - sst(t, 1.00, 1.08))); return k
klip("Jurus", 3.3, jurus, False, dict(jurus=True))
URUT = ["Diam", "Jalan", "Lari", "Pukul", "Tendang", "Lompat", "Gigit", "Jurus"]; KLIP.sort(key=lambda k: URUT.index(k[0]))

def hitung(fps=30, hanya=None):
    H_ = {}
    for nama, lama, f, ul, ef in KLIP:
        if hanya and nama not in hanya: continue
        N = max(2, round(lama * fps) + 1); t = np.linspace(0, lama, N); K_ = [f(x) for x in t]; fr = [pose(k) for k in K_]; 
        if ul: fr[-1] = fr[0]
        fr = pegas(fr, lama / (N - 1), ul)
        if not ul:                                                         # awal dan akhir menyatu dengan sikap Diam
            for i in range(N):
                w = float(sst(t[i], lama - .30, lama)); 
                if w > 0:
                    for n, *_ in sorted(PEGAS + KAIN, key=lambda p: TL.index(p[0])): Pm = fr[i][INDUK[n]]; Rn = campur_putar(Pm[:3, :3].T @ fr[i][n][:3, :3], fr[0][INDUK[n]][:3, :3].T @ fr[0][n][:3, :3], w); fr[i][n] = Pm @ M4(Rn, POS[n] - POS[INDUK[n]])
        H_[nama] = dict(t=t, W=fr, kedip=[float(k["kedip"]) for k in K_], ulang=ul, efek=ef, lama=lama)
    return H_
if __name__ == "__main__":
    import time; t0 = time.time(); H_ = hitung(); print({k: len(v["t"]) for k, v in H_.items()}, round(time.time() - t0, 1), "dtk", KEC)
