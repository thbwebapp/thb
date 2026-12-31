# gerak_alat.py - penyusun klip umum: satu atau dua tangan mengikuti titik sasaran (alat di tangan mana pun, atau ujung jari menyentuh sesuatu), pergelangan tetap wajar
# Pakai: from gerak_alat import *; ALAT["kiri"] = ("kipas", 75) bila alat punya tulang sendiri yang menempel di tangan (kemiringan gagang di telapak dalam derajat);
#        susun_alat("Nama", lama, [(t, pose)...], {"kiri": [G(t, letak, arah_ujung, arah_muka)...]}, ...). Letak dihitung dari tengah bahu, menghadap +Z, kanan tokoh = -X.
from alat import *; import gerak as GR, efek as EK; from scipy.optimize import least_squares; from scipy.interpolate import PchipInterpolator
ALAT = {}; GEN = (.88, .92, .90); BUKA = (.10, .16, .05); LEMAS = (.32, .42, .28); NOL = (A(0, 0, 0), np.eye(3), 0)
def rangka_lokal(n, miring):
    """rangka genggaman terhadap tulang tangan: kolom y = ujung alat, z = muka/mata alat; dan titik genggam"""
    d, pn, z = ARAH[n], JARI[n]["pn"], A(0, 0, 1); m = math.radians(miring); y = z * math.cos(m) + d * math.sin(m); f = d * math.cos(m) - z * math.sin(m); return np.stack([np.cross(y, f), y, f], 1), d * TG * .41 + pn * TG * .165
def rangka_jari(n, pjg=.92): d, pn = ARAH[n], JARI[n]["pn"]; return np.stack([np.cross(d, pn), d, pn], 1), d * TG * pjg          # y = arah jari, z = arah telapak; titik = ujung jari
_pose0 = GR.pose
def pose_alat(k):
    W = _pose0(k)
    for n, (t, m0) in ALAT.items(): m = k.get(f"miring_{n}", m0); W[t] = W[f"tangan_{n}"] @ M4(rangka_lokal(n, m)[0] @ rangka_lokal(n, m0)[0].T, POS[t] - POS[f"tangan_{n}"])
    return W
def fk_lengan(Wb, n, x):
    """matriks tangan dari 8 sudut (angkat, buka, putar, siku, puntir, tekuk, puntir tangan, miring); rumus sama dengan pose()"""
    sd = -1 if n == "kanan" else 1; a, b, c, s, pu, h0, h1, h2 = x[:8]; R0 = GR.R0[n]; rb = rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); P_ = POS
    M = Wb @ M4(rb, P_[f"bahu_{n}"] - P_["badan"]); M = M @ M4(rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0.T, P_[f"lengan_atas_{n}"] - P_[f"bahu_{n}"]); M = M @ M4(R0 @ rx(-s) @ ry(-sd * pu) @ R0.T, P_[f"lengan_bawah_{n}"] - P_[f"lengan_atas_{n}"]); return M @ M4(R0 @ rx(-h0) @ ry(-sd * h1) @ rz(sd * h2) @ R0.T, P_[f"tangan_{n}"] - P_[f"lengan_bawah_{n}"])
LO = np.array([-65, -48, -75, 4, -75, -16, -26, -16., -24]); HI = np.array([172, 115, 95, 140, 80, 16, 26, 16., 80]); NOM = np.array([50, 14, 12, 62, 0, 0, 0, 0.])
def titik_siku(Wb, n, x):
    """letak siku dunia untuk sudut lengan x"""
    sd = -1 if n == "kanan" else 1; a, b, c = x[:3]; R0 = GR.R0[n]; rb = rz(sd * max(0, max(a - 90, b - 80)) * .22) @ ry(sd * -np.clip(a, -40, 100) * .10); M = Wb @ M4(rb, POS[f"bahu_{n}"] - POS["badan"]) @ M4(rb.T @ rx(-a) @ rz(sd * b) @ ry(-sd * c) @ R0.T, POS[f"lengan_atas_{n}"] - POS[f"bahu_{n}"]); return (M @ np.append(POS[f"lengan_bawah_{n}"] - POS[f"lengan_atas_{n}"], 1))[:3]
def cari_tangan(Wb, n, p, R, x0, m0=55, jari=False, bebas=20, wy=12.0, wz=4.0, awal=False, siku=None):
    """sudut lengan (9 unsur; ke-9 = kemiringan alat) supaya titik genggam atau ujung jari di p dan searah R"""
    lo, hi = LO.copy(), HI.copy(); lo[8], hi[8] = (m0 - bebas, m0 + bebas) if not jari else (m0 - .01, m0 + .01); nom = np.r_[NOM, m0]; rl = (lambda x: rangka_jari(n)) if jari else (lambda x: rangka_lokal(n, x[8]))
    def f(x): M = fk_lengan(Wb, n, x); Rl, c = rl(x); Q = M[:3, :3] @ Rl; return np.concatenate([(M[:3, :3] @ c + M[:3, 3] - p) * 100, (Q[:, 1] - R[:, 1]) * wy, (Q[:, 2] - R[:, 2]) * wz, (x - x0) * (.02 if not awal else .001), (x - nom)[:8] * .006, [(x[8] - m0) * .022], x[5:8] * .03] + ([] if siku is None or siku[0] < 1e-3 else [(titik_siku(Wb, n, x) - siku[1]) * siku[0]]))          # siku = (berat, titik dunia): siku ditarik ke arah titik itu, misalnya ke samping atas saat meraih ke balik bahu
    S = [x0] if not awal else [x0, nom, np.r_[95, 10, 10, 40, 0, 0, 0, 0, m0], np.r_[40, -10, 40, 90, 0, 0, 0, 0, m0], np.r_[120, 20, 0, 60, 0, 0, 0, 0, m0], np.r_[-30, 20, 40, 60, 0, 0, 0, 0, m0], np.r_[70, 60, 0, 100, 0, 0, 0, 0, m0], np.r_[150, 60, 0, 125, 0, 0, 0, 0, m0], np.r_[140, 40, 40, 125, 0, 0, 0, 0, m0]]
    r = min((least_squares(f, np.clip(s, lo + .005, hi - .005), bounds=(lo, hi), max_nfev=45, x_scale=30.0) for s in S), key=lambda r: r.cost); return r.x, float(np.linalg.norm(r.fun[:3]))
def G(t, p, y, z, w=1.0): return (t, p, y, z, w)                          # kunci tangan: waktu, letak, arah ujung, arah muka, bobot 0-1
def bing(y, tepi): y = nrm(A(*y)); z = A(*tepi); z = nrm(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
def pch(K):
    t = [k[0] for k in K]; v = np.array([np.atleast_1d(k[1]) for k in K], float); f = PchipInterpolator(t, v, axis=0) if len(t) > 1 else (lambda x: v[0]); return lambda x: f(min(max(x, t[0]), t[-1]))
halus = lambda K: (lambda x: float(pch(K)(x)[0]))
def ambil_x(k, n, m=55): return np.r_[k[f"lengan_{n}"], k[f"siku_{n}"], k[f"puntir_{n}"], k[f"tangan_{n}"], k.get(f"miring_{n}", m)].astype(float)
def isi_x(k, n, x): k[f"lengan_{n}"] = x[:3]; k[f"siku_{n}"] = float(x[3]); k[f"puntir_{n}"] = float(x[4]); k[f"tangan_{n}"] = x[5:8]; k[f"miring_{n}"] = float(x[8])
tengah = lambda W: (W["badan"] @ np.append((POS["lengan_atas_kanan"] + POS["lengan_atas_kiri"]) / 2 - POS["badan"], 1))[:3]
KEPALA = [1.0]                                                            # isi dengan UKURAN["kepala"] supaya di_kepala tepat
def di_kepala(W, p): return W["kepala"][:3, 3] + W["kepala"][:3, :3] @ ((A(*p) - A(0, 1.175, -.008)) * KEPALA[0])                 # titik pada tubuh baku yang menempel di kepala -> dunia
def putar_tubuh(k, ps):
    """seluruh tubuh berputar ps derajat: kaki, pinggul, pandangan"""
    if abs(ps) < 1e-6: return k
    sk = GR.SL + (1 - GR.SL) * k["asli"]; g = A(*k["geser"]); p = np.array(k["pinggul"], float); p[1] += ps; k["pinggul"] = p; yw = ((p[1] + 180) % 360) - 180; q = np.array(k["pandang"], float); q[1] += ps; k["pandang"] = q
    for n, sd in SISI: f = np.array(k[f"tapak_{n}"], float); x0 = POS[f"kaki_{n}"][0]; v = ry(ps) @ A(x0 + f[0] * sk - g[0] * sk, 0, f[2] * sk - g[2] * sk); f[0], f[2] = (v[0] + g[0] * sk - x0) / sk, (v[2] + g[2] * sk) / sk; d = (f[3] + ps - p[1] + 180) % 360 - 180; f[3] = yw + d; k[f"tapak_{n}"] = f
    return k
def susun_alat(nama, lama, badan, tangan, arah=None, ulang=False, fps=60, tambah=None, jari=(), jari_kunci={}, tampak=None, **efek):
    """badan = [(t, pose)]; tangan = {"kiri"/"kanan": [G(...)]}, letak boleh fungsi(W) -> titik dunia; jari = sisi yang memakai ujung jari, bukan genggaman;
    jari_kunci = {sisi: [(t, (telunjuk, manis, ibu))]}; tampak = {"hunus": [(t0, t1)]} menukar benda di sarung/pinggul dengan kembarannya di tangan (TK.SKALA membaca kunci "hunus")"""
    KB = badan if callable(badan) else Kurva(badan, lama); fa = halus(arah or [(0, 0)]); N = round(lama * fps) + 1; T = np.linspace(0, lama, N); TK.FPS[nama] = fps; ke = lambda t: min(N - 1, int(round(t * fps)))
    def dasar_(t):
        k = dict(KB(t)); k = putar_tubuh(k, fa(t)); tambah and tambah(t, k)
        for q, r in (tampak or {}).items(): k[q] = 1.0 if any(a - 1e-6 <= t < b - 1e-6 or (b >= lama and t >= a - 1e-6) for a, b in r) else 0.0
        return k
    KD = [dasar_(t) for t in T]; WD = [GR.pose(k) for k in KD]; X, JR, cat = {}, {}, []
    for n, kunci in tangan.items():
        m0 = ALAT[n][1] if n in ALAT else 55; F = []
        for q in kunci: W = WD[ke(q[0])]; Ra = ry(fa(q[0])); C = tengah(W); p = Ra.T @ (q[1](W) - C) if callable(q[1]) else A(*q[1]); F.append((q[0], p, kuat(bing(q[2], q[3])), q[4]))
        Q = [F[0][2]]; [Q.append(f[2] if f[2] @ Q[-1] >= 0 else -f[2]) for f in F[1:]]; fp, fq, fw = pch([(f[0], f[1]) for f in F]), pch([(f[0], q) for f, q in zip(F, Q)]), halus([(f[0], f[3]) for f in F]); fj = pch(jari_kunci[n]) if n in jari_kunci else None; x0 = None; X[n], JR[n] = [], []; gal = 0
        for t, k, W in zip(T, KD, WD):
            w = fw(t); y = ambil_x(k, n, m0)
            if w > 1e-3: Ra = ry(fa(t)); q = fq(t); x0, e = cari_tangan(W["badan"], n, tengah(W) + Ra @ fp(t), Ra @ GR.dari_kuat(q / np.linalg.norm(q)), x0 if x0 is not None else np.r_[NOM, m0], m0, n in jari, awal=x0 is None); y = y * (1 - w) + x0 * w; gal = max(gal, e if w > .98 else 0)
            X[n].append(y); JR[n].append(np.array(fj(t) if fj else (GEN if n not in jari and (n in ALAT or w > .5) else k[f"jari_{n}"]), float))
        X[n], JR[n] = np.array(X[n]), np.array(JR[n]); cat.append(f"{n} {gal:.1f} cm")
        if ulang: X[n][-1] = X[n][0]
    def f(t):
        k = dict(KD[ke(t)]) if abs(ke(t) / fps - t) < 1e-6 else dasar_(t); u = min(t * fps, N - 1); i = min(int(u), N - 2); w = u - i
        for n in X: isi_x(k, n, X[n][i] * (1 - w) + X[n][i + 1] * w); k[f"jari_{n}"] = JR[n][i] * (1 - w) + JR[n][i + 1] * w
        return k
    klip(nama, lama, f, ulang, **efek); print(f"  {nama}: selisih tangan terbesar", ", ".join(cat), flush=True); return f
def genggam_terus(nama_klip, sisi, sudut=(0, 0, 0)):
    """klip siap pakai (Diam, Jalan, Lari, ...) diubah: tangan 'sisi' tetap menggenggam alat, lengan ditambah sudut"""
    i = next(i for i, k in enumerate(TK.KLIP) if k[0] == nama_klip); n, l, f, u, e = TK.KLIP.pop(i)
    def f2(t):
        k = f(t); k[f"lengan_{sisi}"] = tuple(np.array(k[f"lengan_{sisi}"], float) + sudut); k[f"jari_{sisi}"] = GEN; return k
    klip(n, l, f2, u, **e)
def titik_alat(n, r):
    """fungsi(W) -> titik dunia sejauh r di sepanjang sumbu alat"""
    t, m0 = ALAT[n]; y = rangka_lokal(n, m0)[0][:, 1]; return lambda W: W[t][:3, 3] + W[t][:3, :3] @ y * r
def jejak_alat(n, t0, t1, ujung, pangkal, warna): t, m0 = ALAT[n]; return dict(tangan=n, tulang=t, warna=tuple(warna), ujung=ujung, pangkal=pangkal, miring=m0, t0=t0, t1=t1)
def T_(g=(0, 0, 0), pg=(0, 0, 0), bd=(0, 0, 0), kn=(-.016, 0, -.045, -16, 0, 0, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(1, 0, 2), **x):
    """pose ringkas: g geser badan, pg putar pinggul, bd putar badan (tunduk, toleh, miring), kn / kr tapak (dx, dy, dz, toleh, naik, jinjit, gantung), pd pandangan"""
    return P(geser=g, pinggul=pg, badan=bd, pandang=pd, tapak_kanan=kn, tapak_kiri=kr, **x)
KN = lambda dz, dx=-.018, y=0, toleh=-8, jin=0, naik=0, gt=0: (dx, y, dz, toleh, naik, jin, gt); KR = lambda dz, dx=.020, y=0, toleh=10, jin=0, naik=0, gt=0: (dx, y, dz, toleh, naik, jin, gt)
def ubah_klip(nama, g):
    """ubah klip yang sudah ada: g(t, k, lama) mengubah pose k di tempat"""
    i = next(i for i, k in enumerate(TK.KLIP) if k[0] == nama); n, l, f, u, e = TK.KLIP.pop(i)
    def f2(t): k = dict(f(t)); g(t, k, l); return k
    klip(n, l, f2, u, **e)
def lari_biasa(ayun=36, siku=72, buka=18, angkat=8, kecuali=(), badan=.75):
    """lengan berayun menekuk di sisi badan, berlawanan dengan kaki (lari sehari-hari, bukan lari lengan ke belakang)"""
    f0 = next(k for k in TK.KLIP if k[0] == "Lari"); dz = [f0[2](t)["tapak_kiri"][2] - f0[2](t)["tapak_kanan"][2] for t in np.linspace(0, f0[1], 61)]; mk = max(map(abs, dz))
    def g(t, k, l):
        w = (k["tapak_kiri"][2] - k["tapak_kanan"][2]) / mk; k["badan"] = tuple(np.array(k["badan"], float) * (badan, 1, 1))
        for n, s in (("kanan", 1), ("kiri", -1)):
            if n not in kecuali: k[f"lengan_{n}"] = (angkat + s * ayun * w, buka, 10); k[f"siku_{n}"] = siku + 16 * s * w; k[f"tangan_{n}"] = (0, 0, 0); k[f"puntir_{n}"] = 0
    ubah_klip("Lari", g)
def luar_rok(prof, kaki=1.0, badan=1.0, **luar):
    """benda dan kain yang bergantung tetap di luar rok atau mantel. prof = [(y, a, b, z)] kerucut rok; luar = {nama tulang: jarak}; kaki, badan = pengali UKURAN"""
    Y = [p[0] for p in prof][::-1]; TK.LUAR.update({n: v for n, v in luar.items() if n in IX})
    def k_(dy): y = .72 + dy / (kaki if dy < 0 else badan); return tuple(float(np.interp(y, Y, [p[i] for p in prof][::-1])) + (.012 if i < 3 else 0) for i in (1, 2, 3))
    TK.KERUCUT = k_
