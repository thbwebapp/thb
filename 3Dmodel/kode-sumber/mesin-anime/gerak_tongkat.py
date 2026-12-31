# gerak_tongkat.py - tongkat panjang dua tangan: tongkat bergerak menurut kunci, kedua tangan menggenggam di titik mana pun sepanjang tongkat (boleh bergeser, melepas, dan menyambut lagi)
# Pakai: bentuk memanggil tongkat_kembar(...) -> tulang tongkat_punggung dan tongkat_tangan; di jurus.py: from gerak_tongkat import *; siap_tongkat(PUNGGUNG, SETENGAH)
from gerak_alat import *; import gerak_alat as GA
MT = 30                                                                  # kemiringan genggaman bawaan (derajat): 0 = tongkat tegak lurus lengan bawah
RT, CT = rangka_lokal("kanan", MT)                                        # bentuk tongkat_tangan dibuat dengan rangka ini di titik genggam tangan kanan
PUNGGUNG = [None]; SETENGAH = [.64]
def tongkat_kembar(J, warna_, pusat, arah_, hias=()):
    """J, hias = [(nama, jaring lokal: sumbu +Y, tengah di titik nol, warna)]; dipasang dua kali: di punggung (tulang badan) dan di tangan"""
    y = nrm(A(*arah_)); z = nrm(A(0, 0, 1) - y * y[2]); Rp = np.stack([np.cross(y, z), y, z], 1); c = A(*pusat); tulang("tongkat_punggung", "badan", c); tulang("tongkat_tangan", "akar", SENDI["kanan"][2] + CT); ct = SENDI["kanan"][2] + CT
    for t in ("tongkat_punggung", "tongkat_tangan"): TK.KAKU.add(t)
    for R, p, t in ((Rp, c, "tongkat_punggung"), (RT, ct, "tongkat_tangan")):
        for nm, Jj, w, x in [("tongkat", J, warna_, {})] + list(hias): jaring(nm, (Jj[0] @ R.T + p, Jj[1], Jj[2]), t, w, x.get("sudut", 60), garis=x.get("garis", .0011), lokal=(R, p), rapat=x.get("rapat", 1.6))
    return Rp, c
def siap_tongkat(arah_punggung, setengah=.64):
    """panggil di awal gerak(): arah_punggung = arah tongkat di punggung pada tubuh baku"""
    y = nrm(A(*arah_punggung)); z = nrm(A(0, 0, 1) - y * y[2]); PUNGGUNG[0] = np.stack([np.cross(y, z), y, z], 1); SETENGAH[0] = setengah; GR.pose = pose_tongkat; TK.SKALA.update(tongkat_punggung=lambda h: h < .5, tongkat_tangan=lambda h: h >= .5)
def pose_tongkat(k):
    W = pose_alat(k); M = k.get("tongkat_W"); W["tongkat_tangan"] = M4(W["tangan_kanan"][:3, :3], W["tangan_kanan"][:3, 3] + W["tangan_kanan"][:3, :3] @ CT) if M is None else M; return W
def di_punggung(W, geser=0.0):
    """pusat dan arah tongkat saat di punggung (ditarik sejauh geser ke arah ujung atas)"""
    M = W["tongkat_punggung"]; R = M[:3, :3] @ PUNGGUNG[0]; return M[:3, 3] + R[:, 1] * geser, R[:, 1]
def Kt(t, p, y, z=(0, 0, 1), putar=0.0, kn=(-.18, 1, 1), kr=(.18, 1, 1)):
    """kunci tongkat: pusat p (dari tengah bahu, atau fungsi(W) -> (pusat, arah) dunia), arah ujung atas y, putar = sudut tambahan mengelilingi sumbu z (untuk memutar tongkat), kn / kr = tangan kanan / kiri: (letak genggaman sepanjang tongkat, bobot 0-1, keselarasan 0-1; 0 = tongkat berputar bebas di telapak)"""
    return (t, p, y, z, putar, kn, kr)
def putar_sb(ax, der): t = math.radians(der); a = nrm(A(*ax)); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def susun_tongkat(nama, lama, badan, tongkat, hunus=None, arah=None, ulang=False, fps=60, tambah=None, balik=(1, 1), siku={}, wy=11.0, **efek):
    """badan = [(t, pose)]; tongkat = [Kt(...)]; hunus = [(t0, t1)] tongkat di tangan; balik = (kanan, kiri) 1: ibu jari ke ujung atas, -1: ke ujung bawah; siku = {sisi: [(t, berat, letak dari tengah bahu)]} mengarahkan siku (meraih ke balik bahu: berat 20-40, siku di samping atas)"""
    KB = badan if callable(badan) else Kurva(badan, lama); fa = halus(arah or [(0, 0)]); N = round(lama * fps) + 1; T = np.linspace(0, lama, N); TK.FPS[nama] = fps; ke = lambda t: min(N - 1, int(round(t * fps))); hn = lambda t: 1.0 if hunus is None or any(a - 1e-6 <= t < b - 1e-6 or (b >= lama and t >= a - 1e-6) for a, b in hunus) else 0.0
    def dasar_(t): k = dict(KB(t)); k = putar_tubuh(k, fa(t)); tambah and tambah(t, k); k["hunus"] = hn(t); return k
    KD = [dasar_(t) for t in T]; WD = [GR.pose(k) for k in KD]; F = []
    for q in tongkat:
        W = WD[ke(q[0])]; Ra = ry(fa(q[0])); C = tengah(W)
        if callable(q[1]): c, y = q[1](W); p, y = Ra.T @ (c - C), Ra.T @ y
        else: p, y = A(*q[1]), A(*q[2])
        z = A(*q[3]); y = nrm(y); z = nrm(z - y * (z @ y)); F.append((q[0], p, kuat(np.stack([np.cross(y, z), y, z], 1)), q[4], q[5], q[6]))
    Q = [F[0][2]]; [Q.append(f[2] if f[2] @ Q[-1] >= 0 else -f[2]) for f in F[1:]]; tt = [f[0] for f in F]; fp = pch([(f[0], f[1]) for f in F]); fq = pch([(f[0], q) for f, q in zip(F, Q)]); fs = halus([(f[0], f[3]) for f in F]); fh = {"kanan": pch([(f[0], f[4]) for f in F]), "kiri": pch([(f[0], f[5]) for f in F])}
    fk = {n: (pch([(q[0], (q[1], *q[2])) for q in v])) for n, v in siku.items()}; sk_ = lambda n, t, W: None if n not in fk else (lambda q: (float(q[0]), tengah(W) + ry(fa(t)) @ q[1:4]))(fk[n](t))
    MW, X, JR, cat = [], {"kanan": [], "kiri": []}, {"kanan": [], "kiri": []}, []; x0 = {"kanan": None, "kiri": None}; gal = {"kanan": 0, "kiri": 0}; tg = {"kanan": 0, "kiri": 0}
    for t, k, W in zip(T, KD, WD):
        Ra = ry(fa(t)); q = fq(t); R = Ra @ GR.dari_kuat(q / np.linalg.norm(q)); R = putar_sb(R[:, 2], fs(t)) @ R; c = tengah(W) + Ra @ fp(t); MW.append(M4(R @ RT.T, c))
        for n, bl_ in zip(("kanan", "kiri"), balik):
            r_, w, al = fh[n](t); w = min(1, max(0, w)); y = ambil_x(k, n, MT); jr = np.array(k[f"jari_{n}"], float)
            if w > 1e-3:
                Rh = R * A(bl_, bl_, 1); x0[n], e = cari_tangan(W["badan"], n, c + R[:, 1] * r_, Rh, x0[n] if x0[n] is not None else np.r_[NOM, MT], MT, False, bebas=42, wy=.02 + wy * al, wz=.05, awal=x0[n] is None, siku=sk_(n, t, W)); y = y * (1 - w) + x0[n] * w; jr = jr * (1 - w) + (np.array(GEN) * (.55 + .45 * al)) * w
                if w > .98 and e > gal[n]: gal[n], tg[n] = e, t
            X[n].append(y); JR[n].append(jr)
    for n, bl_ in zip(("kanan", "kiri"), balik):                            # sikap akhir memakai penyelesaian yang sama dengan awal klip lain, supaya semua klip menyambung
        X[n], JR[n] = np.array(X[n]), np.array(JR[n]); r_, w, al = fh[n](lama)
        if w > .99 and not ulang:
            R = MW[-1][:3, :3] @ RT; xe, _ = cari_tangan(WD[-1]["badan"], n, MW[-1][:3, 3] + R[:, 1] * r_, R * A(bl_, bl_, 1), np.r_[NOM, MT], MT, False, bebas=42, wy=.02 + wy * al, wz=.05, awal=True); d = xe - X[n][-1]; X[n] = X[n] + sst(T, lama - .45, lama)[:, None] * d
        if ulang: X[n][-1] = X[n][0]
    if ulang: MW[-1] = MW[0]
    def f(t):
        k = dict(KD[ke(t)]) if abs(ke(t) / fps - t) < 1e-6 else dasar_(t); u = min(t * fps, N - 1); i = min(int(u), N - 2); w = u - i
        for n in X: isi_x(k, n, X[n][i] * (1 - w) + X[n][i + 1] * w); k[f"jari_{n}"] = JR[n][i] * (1 - w) + JR[n][i + 1] * w
        k["tongkat_W"] = M4(GR.campur_putar(MW[i][:3, :3], MW[i + 1][:3, :3], w), MW[i][:3, 3] * (1 - w) + MW[i + 1][:3, 3] * w); k["hunus"] = hn(t); return k
    klip(nama, lama, f, ulang, **efek); print(f"  {nama}: selisih genggaman kanan {gal['kanan']:.1f} cm ({tg['kanan']:.2f}), kiri {gal['kiri']:.1f} cm ({tg['kiri']:.2f})", flush=True); return f
def ujung_tongkat(W, r=None): M = W["tongkat_tangan"]; return M[:3, 3] + M[:3, :3] @ RT[:, 1] * (SETENGAH[0] if r is None else r)          # r negatif = ujung bawah
def jt(t0, t1, warna, ujung=None, pangkal=None):
    """jejak cahaya ujung tongkat; ujung dan pangkal = jarak dari tengah (negatif = ujung bawah)"""
    s = SETENGAH[0]; return dict(tangan="kanan", tulang="tongkat_tangan", warna=tuple(warna), ujung=s if ujung is None else ujung, pangkal=s * .55 if pangkal is None else pangkal, miring=MT, t0=t0, t1=t1)
