# gerak_busur.py - busur panah: busur selalu di tangan kiri, tali benar-benar tertarik (tulang tali_busur), dahan busur melentur, anak panah diambil dari tempatnya lalu dipasang dan dilepas
# Pakai: bentuk memanggil busur_panah(...) -> tulang busur, busur_atas, busur_bawah, tali_busur, panah_tangan; di jurus.py: from gerak_busur import *; siap_busur(tempat=(titik ekor panah, arah keluar))
from gerak_alat import *; import gerak_alat as GA
RB, CB = rangka_lokal("kiri", 0); M_LEPAS = [34]; BUSUR = dict(sendi=.085, nok=(.452, -.112), tarik=.36, lentur=13.0); TEMPAT = [None, None]          # RB = rangka busur pada tangan kiri: +Y dahan atas (sisi ibu jari), +Z arah sasaran
PJG_PANAH = .56
def panah_jaring(p=PJG_PANAH, k=1.0):
    """satu anak panah: ekor di titik nol, ujung ke +Z -> [(nama, jaring)]"""
    Zs = lambda z, x=0, y=0: A(x, y, z); g = pipa([Zs(z) for z in np.linspace(0, p - .03, 8)], .0034 * k, 8, 7, halus=False, acuan=lambda _: A(0, 1, 0)); m = gabung(helai([Zs(p - .048), Zs(p - .036), Zs(p - .020), Zs(p)], [.0040, .0105 * k, .0080 * k, .0006], [.0036, .0044, .0034, .0006], lambda _: A(0, 1, 0), 10, 7, .9), pipa([Zs(0), Zs(.010)], .0046 * k, 3, 7, halus=False), pipa([Zs(.092), Zs(.098)], .0046 * k, 3, 7, halus=False)); b = []
    for a in (90, 210, 330): d = A(math.cos(math.radians(a)), math.sin(math.radians(a)), 0); n = nrm(np.cross(d, A(0, 0, 1))); b.append(helai([d * .006 + Zs(.014), d * .0125 * k + Zs(.026), d * .0110 * k + Zs(.060), d * .004 + Zs(.090)], [.0050, .0105 * k, .0088 * k, .0010], [.0012] * 4, lambda _, n=n: n, 9, 5, 1.0))
    return [("batang_panah", g), ("mata_panah", m), ("bulu_panah", gabung(*b))]
def busur_panah(rangka_=(), dahan=(), warna_tali="tali_busur", warna_panah=dict(batang_panah="batang_panah", mata_panah="mata_panah", bulu_panah="bulu_panah")):
    """rangka_ = [(nama, jaring lokal, warna)] bagian kaku (gagang); dahan = [(nama, jaring lokal, warna)] dahan yang melentur. Lokal: titik genggam = 0, +Y dahan atas, +Z sasaran; tali di z = BUSUR["nok"][1]"""
    c0 = SENDI["kiri"][2] + CB; s, (yn, zn) = BUSUR["sendi"], BUSUR["nok"]; Q = lambda y, z: c0 + RB @ A(0, y, z); tulang("busur", "akar", c0); tulang("busur_atas", "busur", Q(s, 0)); tulang("busur_bawah", "busur", Q(-s, 0)); tulang("tali_busur", "busur", Q(0, zn)); tulang("panah_tangan", "akar", Q(0, zn))
    for t in ("busur", "busur_atas", "busur_bawah", "tali_busur", "panah_tangan"): TK.KAKU.add(t)
    ps = lambda J, c=c0: (J[0] @ RB.T + c, J[1], J[2]); lk = lambda V: (V - c0) @ RB
    def wd(V): y = lk(V)[:, 1]; return campur(campur(satu(len(V), "busur"), satu(len(V), "busur_atas"), sst(y, s * .9, s * 2.4)), satu(len(V), "busur_bawah"), sst(-y, s * .9, s * 2.4))
    def wt(V): y = np.clip(lk(V)[:, 1] / yn, -1, 1); return campur(campur(satu(len(V), "tali_busur"), satu(len(V), "busur_atas"), np.clip(y, 0, 1)), satu(len(V), "busur_bawah"), np.clip(-y, 0, 1))
    for nm, J, w in rangka_: jaring(nm, ps(J), "busur", w, 50, garis=.0011, lokal=(RB, c0), rapat=2.0)
    for nm, J, w in dahan: jaring(nm, ps(J), wd, w, 50, garis=.0011, lokal=(RB, c0), rapat=2.0)
    jaring("tali_busur", ps(pipa([(0, y, zn) for y in np.linspace(-yn, yn, 33)], .0017, 33, 6, halus=False, acuan=lambda _: A(0, 0, 1))), wt, warna_tali, garis=.0005)
    for nm, J in panah_jaring(): jaring(nm, ps(J, Q(0, zn)), "panah_tangan", warna_panah[nm], 60, garis=.0008)
def siap_busur(tempat, lepas=34, kepala=1.0):
    """panggil di awal gerak(). tempat = (titik ekor panah terhadap tulang tempat_panah, arah keluar tabung) pada tubuh baku; lepas = kemiringan busur saat dijinjing"""
    TEMPAT[:] = [A(*tempat[0]), nrm(A(*tempat[1]))]; M_LEPAS[0] = lepas; GR.pose = pose_busur; KEPALA[0] = kepala; TK.SKALA.update(panah_tangan=lambda h: h >= .5)
def di_tangan(W):
    """letak dan rangka busur bila hanya dijinjing tangan kiri"""
    Rl, c = rangka_lokal("kiri", M_LEPAS[0]); H = W["tangan_kiri"]; return H[:3, 3] + H[:3, :3] @ c, H[:3, :3] @ Rl
def titik_tali(c, R, a): return c + R @ A(0, 0, BUSUR["nok"][1] - BUSUR["tarik"] * a)
def pose_busur(k):
    W = pose_alat(k); q = k.get("busur_W"); c, R = di_tangan(W) if q is None else q; a = float(k.get("tarik", 0)); s = BUSUR["sendi"]; th = BUSUR["lentur"] * a; M = lambda R_, p: M4(R_ @ RB.T, p)
    W["busur"] = M(R, c); W["busur_atas"] = M(R @ rx(-th), c + R @ A(0, s, 0)); W["busur_bawah"] = M(R @ rx(th), c + R @ A(0, -s, 0)); W["tali_busur"] = M(R, titik_tali(c, R, a)); p = k.get("panah_W"); W["panah_tangan"] = M(R, titik_tali(c, R, a)) if p is None else M(p[1], p[0]); return W
def di_tempat(cabut=0.0):
    """kunci tangan kanan: memegang ekor panah di tempat panah, ditarik keluar sejauh cabut"""
    def f(W): M = W["tempat_panah"]; n = M[:3, :3] @ TEMPAT[1]; y = nrm(A(0, .55, .85) - n * (A(0, .55, .85) @ n)); return M[:3, 3] + M[:3, :3] @ TEMPAT[0] + n * cabut, np.stack([np.cross(y, -n), y, -n], 1)
    return f
def rangka_z(z, y=(0, 1, 0)): z = nrm(A(*z)); y = A(*y); y = nrm(y - z * (y @ z)); return np.stack([np.cross(y, z), y, z], 1)
def Kb(t, p=None, z=None, y=(0, 1, 0)): return (t, p, z, y)                 # kunci busur: letak genggaman dari tengah bahu, z = arah sasaran, y = arah dahan atas; p None = dijinjing
def Kn(t, p, z=None, y=(0, 1, 0), w=1.0): return (t, p, z, y, w)            # kunci tangan kanan: titik jepit, z = arah panah, y = arah ibu jari; p boleh fungsi(W) -> (titik, rangka)
def susun_busur(nama, lama, badan, busur, kanan, tarik=((0, 0),), sambut=None, lepas=None, ambil=None, arah=None, ulang=False, fps=60, tambah=None, siku={}, jari=(.80, .96, .62), **efek):
    """badan = [(t, pose)]; busur = [Kb(...)]; kanan = [Kn(...)]; tarik = [(t, 0-1)]; sambut = saat ekor panah masuk tali, lepas = saat tali dilepas (di antaranya tangan kanan menempel di tali); ambil = saat panah mulai tampak di tangan; siku = {"kanan": [(t, berat, letak dari tengah bahu)]}"""
    KB = badan if callable(badan) else Kurva(badan, lama); fa = halus(arah or [(0, 0)]); N = round(lama * fps) + 1; T = np.linspace(0, lama, N); TK.FPS[nama] = fps; ke = lambda t: min(N - 1, int(round(t * fps))); ft = halus(list(tarik)); hn = lambda t: 1.0 if ambil is not None and ambil - 1e-6 <= t < lepas - 1e-6 else 0.0
    def dasar_(t): k = dict(KB(t)); k = putar_tubuh(k, fa(t)); tambah and tambah(t, k); k["hunus"] = hn(t); k["tarik"] = ft(t); return k
    KD = [dasar_(t) for t in T]; WD = [GR.pose(k) for k in KD]
    def kurva_rangka(F):
        Q = [kuat(F[0][2])]; [Q.append(q if q @ Q[-1] >= 0 else -q) for q in (kuat(f[2]) for f in F[1:])]; fp = pch([(f[0], f[1]) for f in F]); fq = pch([(f[0], q) for f, q in zip(F, Q)])
        def g(t, W): q = fq(t); Ra = ry(fa(t)); return tengah(W) + Ra @ fp(t), Ra @ GR.dari_kuat(q / np.linalg.norm(q))
        return g
    def lokal(t, c, R): W = WD[ke(t)]; Ra = ry(fa(t)); return (t, Ra.T @ (c - tengah(W)), Ra.T @ R)
    FB = kurva_rangka([lokal(q[0], *di_tangan(WD[ke(q[0])])) if q[1] is None else (q[0], A(*q[1]), rangka_z(q[2], q[3])) for q in busur]); BM = [FB(t, W) for t, W in zip(T, WD)]
    def kn_(q): return lokal(q[0], *q[1](WD[ke(q[0])])) if callable(q[1]) else (q[0], A(*q[1]), rangka_z(q[2], q[3]))
    F1, F2 = [kn_(q) for q in kanan if sambut is None or q[0] < sambut - 1e-6], [kn_(q) for q in kanan if lepas is not None and q[0] > lepas + 1e-6]
    if sambut is not None: i, j = ke(sambut), ke(lepas); F1.append(lokal(sambut, titik_tali(*BM[i], ft(sambut)), BM[i][1])); F2.insert(0, lokal(lepas, titik_tali(*BM[j], ft(lepas - 1 / fps)), BM[j][1]))
    G1 = kurva_rangka(F1); G2 = kurva_rangka(F2) if F2 else None; fw = halus([(q[0], q[4]) for q in kanan]); fk = {n: pch([(q[0], (q[1], *q[2])) for q in v]) for n, v in siku.items()}; sk = lambda n, t, W: None if n not in fk else (lambda q: (float(q[0]), tengah(W) + ry(fa(t)) @ q[1:4]))(fk[n](t))
    X, JR, PW = {"kanan": [], "kiri": []}, {"kanan": [], "kiri": []}, []; xk = ambil_x(KD[0], "kiri", M_LEPAS[0]); xk[8] = M_LEPAS[0]; xn = None; gal = dict(kanan=(0, 0), kiri=(0, 0))
    for i, (t, k, W) in enumerate(zip(T, KD, WD)):
        c, R = BM[i]; xk, e = cari_tangan(W["badan"], "kiri", c, R, xk, 8, False, bebas=46, wy=11, wz=7, awal=False, siku=sk("kiri", t, W)); X["kiri"].append(xk.copy()); JR["kiri"].append(np.array(GEN, float)); gal["kiri"] = max(gal["kiri"], (e, t))
        c2, R2 = (titik_tali(c, R, ft(t)), R) if sambut is not None and sambut <= t <= lepas - .5 / fps else G2(t, W) if lepas is not None and t >= lepas - .5 / fps and G2 else G1(t, W); w = min(1, max(0, fw(t))); y = ambil_x(k, "kanan", 0); jr = np.array(k["jari_kanan"], float); PW.append((c2, R2))
        if w > 1e-3:
            xn, e = cari_tangan(W["badan"], "kanan", c2, R2, xn if xn is not None else np.r_[y[:8], 0], 0, False, bebas=38, wy=6, wz=5, awal=xn is None, siku=sk("kanan", t, W))
            if e > 3 and w > .9: x9, e9 = cari_tangan(W["badan"], "kanan", c2, R2, xn, 0, False, bebas=38, wy=6, wz=5, awal=True, siku=sk("kanan", t, W)); xn, e = (x9, e9) if e9 < e - 1 else (xn, e)
            y = y * (1 - w) + xn * w; jr = jr * (1 - w) + np.array(jari) * w
            if w > .98: gal["kanan"] = max(gal["kanan"], (e, t))
        X["kanan"].append(y); JR["kanan"].append(jr)
    for n in X: X[n], JR[n] = np.array(X[n]), np.array(JR[n])
    if busur[-1][1] is None and not ulang: x1 = ambil_x(KD[-1], "kiri", M_LEPAS[0]); x1[8] = M_LEPAS[0]; X["kiri"] = X["kiri"] + sst(T, lama - .45, lama)[:, None] * (x1 - X["kiri"][-1])          # sikap akhir sama persis dengan sikap jinjing
    if ulang: X["kiri"][-1], X["kanan"][-1] = X["kiri"][0], X["kanan"][0]
    cp = lambda a, b, w: (a[0] * (1 - w) + b[0] * w, GR.campur_putar(a[1], b[1], w))
    def f(t):
        k = dict(KD[ke(t)]) if abs(ke(t) / fps - t) < 1e-6 else dasar_(t); u = min(t * fps, N - 1); i = min(int(u), N - 2); w = u - i
        for n in X: isi_x(k, n, X[n][i] * (1 - w) + X[n][i + 1] * w); k[f"jari_{n}"] = JR[n][i] * (1 - w) + JR[n][i + 1] * w
        k["busur_W"] = cp(BM[i], BM[i + 1], w); k["panah_W"] = cp(PW[i], PW[i + 1], w); k["hunus"] = hn(t); k["tarik"] = ft(t); return k
    klip(nama, lama, f, ulang, **efek); print(f"  {nama}: selisih genggaman kiri {gal['kiri'][0]:.1f} cm ({gal['kiri'][1]:.2f}), kanan {gal['kanan'][0]:.1f} cm ({gal['kanan'][1]:.2f})", flush=True); return f
def getar_tali(t, k=1.0): return [(t - .017, k), (t + .025, -.05), (t + .060, .05), (t + .095, -.03), (t + .130, .015), (t + .17, 0)]          # tali bergetar sesudah dilepas
def jinjing(*nama, angkat=6, buka=25, putar=4, siku_=20, ayun=.25, puntir=0):
    """klip siap pakai (Diam, Jalan, Lari, Lompat) dengan busur dijinjing di tangan kiri; ayunan lengan kiri diperkecil"""
    for nm in nama:
        i = next(i for i, k in enumerate(TK.KLIP) if k[0] == nm); n, l, f, u, e = TK.KLIP.pop(i); a0 = np.array(f(0)["lengan_kiri"], float)
        def f2(t, f=f): k = f(t); d = np.array(k["lengan_kiri"], float) - a0; k["lengan_kiri"] = tuple(A(angkat, buka, putar) + d * ayun); k["siku_kiri"] = siku_ + (k["siku_kiri"] - f(0)["siku_kiri"]) * ayun; k["puntir_kiri"] = puntir; k["tangan_kiri"] = (0, 0, 0); k["jari_kiri"] = GEN; return k
        klip(n, l, f2, u, **e)
