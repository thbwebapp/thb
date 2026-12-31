# gerak_pedang.py - gerakan pedang siap pakai untuk tokoh yang pedangnya bersarung di pinggul kiri: cabut, siaga, tebas, tebasan cepat, sarungkan, jalan dan lari
# Pakai: di jurus.py tokoh tulis "from gerak_pedang import *", isi EFEK_SENDIRI dengan efek_percik_1..3 dan efek lain, lalu gerak() memanggil siap_pedang() dan klip yang diperlukan.
from pedang import *; import efek as EK
UJ, PK = TU.TSU + TU.BIL, .22; NOL = (A(0, 0, 0), np.eye(3), 0); WARNA_JEJAK = [EK.lin("#ffffff"), EK.lin("#b9c8ff"), EK.lin("#5a7be0")]
def jj(t0, t1): return dict(tangan="kanan", tulang="pedang_tangan", warna=tuple(WARNA_JEJAK), ujung=UJ, pangkal=PK, miring=TU.MIRING, t0=t0, t1=t1)
def B(t, p, y, z): return (t, "B", p, y, z)
def S(t, s): return (t, "S", s)
CH = ((-.02, -.27, .34), (.03, .40, .92), (0, -.92, .40))                   # arah pedang (dunia, menghadap +Z; kanan tokoh = -X): posisi genggaman terhadap tengah bahu, arah ujung, arah mata
JODAN = ((-.02, .17, .10), (.0, .58, -.82), (0, .82, .58))                  # pedang di atas kepala
TK_K = lambda dz, dx=-.016, y=0, toleh=-4, jin=0, naik=0, gt=0: (dx, y, dz, toleh, naik, jin, gt)
def T_(g=(0, 0, 0), pg=(0, 0, 0), bd=(0, 0, 0), kn=(-.016, 0, -.045, -16, 0, 0, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(1, 0, 2), **x): return P(geser=g, pinggul=pg, badan=bd, pandang=pd, tapak_kanan=kn, tapak_kiri=kr, **x)
D1 = P(lengan_kanan=(4, 25, 6), lengan_kiri=(2, 25, 4))                       # berdiri: lengan sedikit terbuka supaya lengan panjang dan sarung bebas
SG = dict(g=(0, -.060, .012), pg=(3, 6, 0), bd=(5, -3, 0), kn=TK_K(.150), kr=(.020, 0, -.165, 20, 0, 18, 0))           # siaga: kaki kanan di depan
def sg(**x): return T_(**{**SG, **x})
def diam_():
    Diam(); n, l, f, u, e = TK.KLIP.pop()
    def f2(t):
        k = f(t); b = math.sin(TAU * t / 4)
        for n_ in ("kanan", "kiri"): a = np.array(D1[f"lengan_{n_}"], float); k[f"lengan_{n_}"] = tuple(a + (1.2 * b, 1.0 * b, 0))
        return k
    klip("Diam", l, f2, True)
def acak_R(i): g = np.random.default_rng(int(i)); return ry(g.uniform(0, 360)) @ rx(g.uniform(0, 360))
def percik(di, waktu, s=1.0, tahan=.045):
    """percikan (efek_percik_1..3) berkedip di titik di(W): tiga bentuk bergantian. waktu = [(t0, t1, ukuran)]"""
    def f(i):
        def g(t, W):
            for a, b, z in waktu:
                if a <= t <= b: k = int((t - a) / tahan); return (di(W), acak_R(k * 7 + i), z * s * (1 - .5 * (t - a) / max(b - a, .01))) if k % 3 == i else NOL
            return NOL
        return g
    return {f"efek_percik_{i + 1}": f(i) for i in range(3)}
IAI = dict(g=(-.010, -.165, .010), pg=(10, 24, 0), bd=(14, 14, 0), kn=TK_K(.190, -.020, toleh=2), kr=(.030, 0, -.190, 34, 0, 20, 0), pd=(1, 0, 4))          # kuda-kuda cabut: tubuh menggulung ke arah sarung
mulut_sarung = lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU
def cabut(nama="Cabut_Pedang"):
    K = [(0, D1), (.22, T_((.010, -.030, 0), (2, 6, 0), (3, 4, 0), kr=(.018, .016, -.050, 14, 0, 10, 0), lengan_kanan=(30, 12, 20), siku_kanan=60)), (.40, T_((-.006, -.070, .0), (5, 16, 0), (8, 12, 0), kr=(.020, 0, -.150, 22, 0, 14, 0))), (.62, T_((-.004, -.090, .010), (6, 20, 0), (9, 16, 0), kn=(-.018, .020, .040, -6, 6, 0, 0), kr=(.020, 0, -.160, 24, 0, 16, 0))),
         (.84, T_((0, -.105, .050), (6, 16, 0), (9, 28, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 24, 0, 24, 0))), (1.00, T_((.004, -.110, .060), (5, -10, 0), (6, -16, 0), kn=TK_K(.190, -.018), kr=(.020, 0, -.165, 22, 0, 26, 0))), (1.22, T_((.004, -.100, .050), (4, -14, 0), (5, -20, 0), kn=TK_K(.185, -.018), kr=(.020, 0, -.165, 20, 0, 24, 0))), (1.60, sg(g=(0, -.070, .020), kn=TK_K(.165))), (2.1, sg())]
    p = [S(.40, 0), S(.56, .035), S(.66, .07), S(.86, .60), B(.92, (.02, -.10, .50), (.98, .02, -.05), (.05, 0, 1)), B(.98, (-.10, -.06, .50), (.35, .10, .95), (-1, 0, .3)), B(1.05, (-.30, .02, .36), (-.72, .30, .62), (-.6, 0, -.8)), B(1.20, (-.38, .05, .24), (-.80, .46, .30), (-.3, -.2, -.9)), B(1.50, (-.16, -.08, .32), (-.20, .80, .56), (-.2, -.6, .76)), B(1.82, *CH), B(2.1, *CH)]
    susun(nama, 2.1, K, p, [(.06, 0), (.36, 1), (2.1, 1)], [(.56, 2.1)], kiri_sarung=[(.02, 0), (.30, 1), (1.02, 1), (1.24, 0)], kiri_gagang=[(1.34, 0), (1.72, 1), (2.1, 1)], sarung=[(.16, (0, 0)), (.50, (.55, .02)), (.68, (.9, .05)), (.88, (1, .21)), (1.05, (.9, .10)), (1.45, (0, 0))], jejak=[jj(.885, 1.07)], efek_sendiri=percik(lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU, [(.55, .80, .35)]))
def siaga(nama="Siaga_Pedang"):
    def n(t): b = math.sin(TAU * t / 2.6); return sg(g=(.003 * math.cos(TAU * t / 2.6), -.060 - .006 * b, .012), bd=(5 + 1.2 * b, -3, 0))
    q = lambda b: ((CH[0][0], CH[0][1] - .008 * b, CH[0][2]), (.03, .40 + .02 * b, .92), CH[2]); T = [0, .65, 1.3, 1.95, 2.6]; s = [0, 1, 0, -1, 0]
    susun(nama, 2.6, [(t, n(t)) for t in T], [B(t, *q(b)) for t, b in zip(T, s)], [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1)], ulang=True, fps=30)
def tebas(nama="Tebas"):
    K = [(0, sg()), (.26, sg(g=(-.008, -.050, -.020), pg=(1, -14, 0), bd=(-2, -12, -2), kn=TK_K(.130, toleh=-8))), (.36, sg(g=(-.004, -.060, .020), pg=(3, -6, 0), bd=(3, -8, 0), kn=(-.016, .030, .210, -4, 8, 0, 0))), (.46, sg(g=(.006, -.115, .110), pg=(8, 18, 0), bd=(16, 14, 3), kn=TK_K(.270), kr=(.020, 0, -.165, 22, 0, 34, 0))), (.60, sg(g=(.008, -.122, .118), pg=(8, 24, 0), bd=(17, 18, 3), kn=TK_K(.270), kr=(.020, 0, -.165, 22, 0, 36, 0))),
         (.80, sg(g=(.006, -.110, .112), pg=(6, 6, 0), bd=(9, 4, 0), kn=TK_K(.270), kr=(.022, 0, -.160, 20, 0, 34, 0))), (.90, sg(g=(-.004, -.115, .115), pg=(6, -20, 0), bd=(8, -24, 0), kn=TK_K(.270, toleh=-8), kr=(.024, 0, -.150, 14, 0, 38, 0))), (1.06, sg(g=(-.004, -.100, .120), pg=(4, -22, 0), bd=(5, -24, 0), kn=TK_K(.270, toleh=-8), kr=(.024, .010, -.120, 12, 0, 40, .1))),
         (1.26, sg(g=(.004, -.050, .150), pg=(0, 4, 0), bd=(-4, 0, 0), kn=TK_K(.270, toleh=-6), kr=(.026, .045, .120, 8, 6, 6, .2))), (1.42, sg(g=(.004, -.150, .210), pg=(10, 10, 0), bd=(19, -2, 0), kn=(-.016, 0, .270, -6, 0, 30, 0), kr=(.026, 0, .360, 6, 0, 0, 0))), (1.66, sg(g=(.004, -.150, .212), pg=(10, 10, 0), bd=(18, -2, 0), kn=(-.016, 0, .270, -6, 0, 32, 0), kr=(.026, 0, .360, 6, 0, 0, 0))),
         (1.90, sg(g=(.002, -.090, .110), kn=(-.016, 0, .250, -6, 0, 16, 0), kr=(.024, .035, .120, 12, 4, 10, .1))), (2.10, sg(g=(0, -.066, .040), kn=(-.016, .018, .190, -5, 0, 4, 0), kr=(.020, 0, -.150, 20, 0, 16, 0))), (2.4, sg())]
    p = [B(0, *CH), B(.16, (-.10, -.02, .24), (-.06, .97, .22), (0, -.2, .97)), B(.30, (-.17, .08, .08), (-.22, .82, -.52), (.1, .5, .86)), B(.40, (-.08, .07, .34), (-.10, .72, .68), (.35, -.6, .7)), B(.455, (.02, -.12, .43), (.30, .02, .95), (.55, -.82, -.1)), B(.51, (.13, -.33, .32), (.72, -.52, .46), (.2, -.6, -.75)), B(.62, (.15, -.36, .27), (.78, -.55, .28), (.1, -.35, -.93)),
         B(.78, (.13, -.24, .26), (.97, -.10, .20), (-.15, .1, .98)), B(.845, (-.02, -.15, .46), (.25, .02, .97), (-.97, 0, .25)), B(.91, (-.28, -.10, .38), (-.78, .10, .60), (-.6, .05, -.8)), B(1.02, (-.37, -.05, .22), (-.92, .22, .30), (-.28, 0, -.95)), B(1.24, *JODAN), B(1.30, (-.02, .20, .16), (0, .85, -.52), (0, .5, .85)), B(1.36, (-.01, .06, .43), (0, .62, .78), (0, -.78, .62)), B(1.42, (0, -.26, .42), (.02, -.10, .99), (0, -.99, -.1)), B(1.52, (0, -.36, .37), (.02, -.22, .97), (0, -.97, -.22)), B(1.68, (0, -.36, .36), (.02, -.20, .97), (0, -.97, -.2)), B(2.05, *CH), B(2.4, *CH)]
    uj = lambda W: ujung_pedang(W, .55)
    susun(nama, 2.4, K, p, [(0, 1)], [(0, 9)], kiri_gagang=[(0, 1), (.70, 1), (.79, 0), (1.02, 0), (1.18, 1), (2.4, 1)], jejak=[jj(.33, .52), jj(.775, .93), jj(1.28, 1.44)], efek_sendiri=percik(uj, [(.44, .58, .55), (.86, .98, .55), (1.38, 1.60, .8)]))
def kunci_noto(t0, dari, t1=.9):
    """kunci pedang untuk menyarungkan mulai t0: kibas, ujung dibawa ke mulut sarung, masuk perlahan"""
    return [B(t0 + .20 * t1, (-.24, -.04, .28), (-.50, .78, .38), (-.4, -.5, .76)), B(t0 + .34 * t1, (-.33, -.32, .27), (-.52, -.46, .72), (-.3, -.8, -.5)), B(t0 + .62 * t1, (-.31, -.31, .28), (-.48, -.44, .76), (-.3, -.8, -.5)), B(t0 + .92 * t1, (-.10, -.10, .50), (.60, .12, .79), (-.2, .95, -.1)), B(t0 + 1.04 * t1, (.0, -.10, .50), (.99, .02, .10), (-.1, .95, .3)), S(t0 + 1.20 * t1, .605), S(t0 + 1.62 * t1, .10), S(t0 + 1.78 * t1, .055), S(t0 + 1.86 * t1, 0)]
def sarungkan(nama="Sarungkan"):
    d = 1.0; K = [(0, sg()), (.30, sg(g=(0, -.055, 0), pg=(2, -4, 0), bd=(3, -10, 0))), (.62, sg(g=(0, -.060, 0), pg=(3, -4, 0), bd=(5, -10, 0))), (1.0, sg(g=(-.004, -.072, .008), pg=(5, 14, 0), bd=(7, 14, 0))), (1.20, sg(g=(-.004, -.078, .012), pg=(5, 20, 0), bd=(8, 30, 0), pd=(1, 10, 10))), (1.62, sg(g=(-.004, -.072, .006), pg=(4, 14, 0), bd=(6, 10, 0), pd=(1, 8, 10))), (1.86, sg(g=(0, -.060, 0), pg=(3, 10, 0), bd=(4, 6, 0), pd=(1, 2, 5))), (2.12, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.120, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (2.34, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (2.6, D1)]
    p = [B(0, *CH)] + kunci_noto(0, CH, d)
    susun(nama, 2.6, K, p, [(0, 1), (1.96, 1), (2.45, 0)], [(0, 1.86)], kiri_gagang=[(0, 1), (.10, 1), (.26, 0)], kiri_sarung=[(.42, 0), (.80, 1), (1.98, 1), (2.45, 0)], sarung=[(.50, (0, 0)), (.95, (.95, .12)), (1.20, (1, .21)), (1.62, (.85, .05)), (1.86, (.45, 0)), (2.3, (0, 0))], efek_sendiri=percik(lambda W: pedang_di_sarung(W, 0)[0] + pedang_di_sarung(W, 0)[1][:, 1] * TU.TSU, [(1.85, 2.0, .30)]))
def tebasan_cepat(nama, buat_efek=None):
    """tebasan kilat dari sarung sambil melangkah jauh, lalu menyarungkan. buat_efek(tk) -> efek_sendiri; tebasan terjadi pada t 1.22-1.39, tk = saat pedang masuk sarung"""
    ia = T_(**IAI); L1 = dict(g=(.010, -.215, .330), pg=(9, -20, 0), bd=(15, -32, 0), kn=TK_K(.640, -.020, toleh=-6), kr=(.040, 0, -.190, 22, 0, 52, 0), pd=(1, 0, 2))
    def getar(t, k):
        if .75 < t < 1.17: g = np.array(k["geser"], float); a = (t - .75) / .42; g[0] += .0022 * a * math.sin(t * 95); g[1] += .0016 * a * math.sin(t * 121); k["geser"] = g
        if .98 < t < 1.12: k["kedip"] = 1 - abs(t - 1.05) / .07
    K = [(0, D1), (.20, T_((.012, -.030, -.004), (3, 8, 0), (4, 4, 0), kr=(.022, .020, -.060, 16, 0, 12, 0))), (.36, T_((.0, -.090, -.010), (6, 16, 0), (9, 10, 0), kn=(-.018, .022, .060, -6, 6, 0, 0), kr=(.030, 0, -.185, 32, 0, 14, 0))), (.56, ia), (1.02, T_(**{**IAI, "g": (-.012, -.190, -.002), "bd": (17, 18, 0), "pg": (12, 27, 0)})), (1.14, T_(**{**IAI, "g": (-.008, -.200, .050), "bd": (17, 18, 0), "pg": (12, 26, 0), "kn": (-.020, .040, .300, 0, 10, 0, 0), "kr": (.032, 0, -.190, 32, 0, 34, 0)})),
         (1.215, T_((.0, -.215, .250), (10, 14, 0), (16, 20, 0), kn=(-.020, .015, .600, -2, 4, 0, 0), kr=(.036, 0, -.190, 28, 0, 48, 0), pd=(1, 0, 2))), (1.30, T_(**L1)), (1.42, T_(**{**L1, "g": (.012, -.222, .345), "pg": (9, -24, 0), "bd": (14, -36, 0)})), (1.95, T_(**{**L1, "g": (.012, -.218, .345), "pg": (9, -24, 0), "bd": (13, -34, 0)})), (2.28, T_((.004, -.120, .200), (5, -8, 0), (7, -12, 0), kn=(-.018, .030, .400, -4, 4, 6, 0), kr=(.034, 0, -.180, 20, 0, 30, 0))), (2.46, T_((0, -.085, .080), (4, 4, 0), (6, 4, 0), kn=TK_K(.190), kr=(.028, 0, -.165, 20, 0, 18, 0)))]
    n0 = 2.22; K += [(n0 + .92 * .8 + .02, T_((-.004, -.080, .030), (5, 14, 0), (7, 16, 0), kn=TK_K(.170), kr=(.024, 0, -.165, 20, 0, 16, 0))), (3.20, T_((-.004, -.082, .024), (5, 20, 0), (8, 30, 0), kn=TK_K(.165), kr=(.022, 0, -.165, 20, 0, 16, 0), pd=(1, 6, 8))), (3.52, T_((-.004, -.074, .012), (4, 14, 0), (6, 10, 0), kn=TK_K(.160), kr=(.020, 0, -.165, 20, 0, 14, 0), pd=(1, 6, 8))), (3.72, T_((0, -.060, .004), (3, 10, 0), (4, 5, 0), kn=TK_K(.150), kr=(.020, 0, -.160, 18, 0, 14, 0), pd=(1, 0, 3))), (3.98, T_((0, -.040, 0), (2, 8, 0), (3, 0, 0), kn=TK_K(.110, toleh=-8), kr=(.018, .022, -.050, 14, 0, 12, 0), pd=(.6, 0, 2))), (4.20, T_((0, -.026, 0), (1, 7, 0), (3, -3, 0), kn=(-.016, .016, .020, -14, 0, 6, 0), kr=(.016, 0, .050, 10, 0, 0, 0), pd=(.3, 0, 1))), (4.5, D1)]
    p = [S(.40, 0), S(1.08, 0), S(1.13, .04), S(1.215, .605), B(1.24, (.10, -.12, .46), (.98, 0, .12), (-.1, 0, 1)), B(1.27, (-.05, -.09, .50), (.30, .04, .95), (-.95, 0, .3)), B(1.31, (-.30, -.03, .40), (-.78, .10, .62), (-.6, 0, -.8)), B(1.38, (-.44, .02, .16), (-.90, .18, -.36), (.35, 0, -.93)), B(1.95, (-.43, .0, .17), (-.90, .10, -.34), (.35, 0, -.93))] + kunci_noto(n0, None, .8)
    tk = 2.22 + .8 * 1.86; ef = buat_efek(tk) if buat_efek else {}
    susun(nama, 4.5, K, p, [(.08, 0), (.44, 1), (tk + .10, 1), (tk + .55, 0)], [(1.10, tk)], kiri_sarung=[(.02, 0), (.34, 1), (1.24, 1), (1.42, 0), (n0 + .34, 0), (n0 + .66, 1), (tk + .12, 1), (tk + .55, 0)], sarung=[(.16, (0, 0)), (.56, (.75, .02)), (1.05, (.9, .04)), (1.215, (1, .21)), (1.34, (.9, .10)), (1.8, (.1, 0)), (n0 + .40, (.1, 0)), (n0 + .75, (.95, .12)), (n0 + .97, (1, .21)), (n0 + 1.30, (.85, .05)), (tk, (.45, 0)), (tk + .4, (0, 0))], tambah=getar, jejak=[jj(1.225, 1.39)], efek_sendiri=ef)
def jalan_lari():
    klip_siap("Jalan", "Lari")
    for n in ("Jalan", "Lari"):                                             # tangan kiri memegang sarung supaya katana tidak berguncang
        i = next(i for i, k in enumerate(TK.KLIP) if k[0] == n); _, l, f, u, e = TK.KLIP.pop(i); N = round(l * 30) + 1; X = []; x = None
        for t in np.linspace(0, l, N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 9, 0)); W = pose_narumi({**k, "sarung": (.25, 0)}); S_ = W["sarung"]; R = S_[:3, :3] @ RP; x, _ = cari(W["badan"], "kiri", S_[:3, 3] + R[:, 1] * .055, np.stack([R[:, 0], -R[:, 1], -R[:, 2]], 1), x if x is not None else NOM, wz=.4, wy=7, awal=x is None); X.append(x)
        X[-1] = X[0]; X = np.array(X)
        def f2(t, f=f, X=X, l=l, N=N): k = f(t); k["lengan_kanan"] = tuple(np.array(k["lengan_kanan"]) + (0, 9, 0)); u = min(t / l * (N - 1), N - 1.0001); i = int(u); isi_x(k, "kiri", X[i] * (1 - u + i) + X[i + 1] * (u - i)); k["jari_kiri"] = GEN; k["sarung"] = (.25, 0); return k
        klip(n, l, f2, u, **e)
def siap_pedang(kerucut=None, luar={}, kaki=1.0, badan=1.0):
    """panggil di awal gerak(). kerucut = daftar (y, a, b, z) rok supaya kain dan lengan panjang tetap di luarnya; luar = {tulang: jarak}; kaki, badan = pengali UKURAN"""
    GR.pose = pose_pedang; TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    if kerucut:
        Y = [p[0] for p in kerucut][::-1]; TK.LUAR.update({n: v for n, v in luar.items() if n in IX})
        def k_(dy): y = .72 + dy / (kaki if dy < 0 else badan); return tuple(float(np.interp(y, Y, [p[i] for p in kerucut][::-1])) + (.012 if i < 3 else 0) for i in (1, 2, 3))
        TK.KERUCUT = k_
