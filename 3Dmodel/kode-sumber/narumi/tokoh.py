# Narumi - pendekar petir berkatana, dibuat dari gambar turnaround (depan, samping, belakang).
from alat import *; from tokoh_ukuran import *
NAMA = "Narumi"; VERSI = "1.3"
UKURAN = dict(tinggi=1.68, kepala=.88, kaki=1.28, badan=1.06, lengan=1.12, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#a45cf0", terang="#e9c8ff", kedua="#6a7dff", percik="#ffd9ff", inti="#ffffff")
PX_Y = ([50, 72, 160, 195, 290, 385, 530, 660, 717], [1.575, 1.50, 1.20, 1.135, .87, .70, .385, .115, 0])     # tinggi piksel gambar -> tubuh baku
def GY(py): return float(np.interp(py, *PX_Y))
def GX(px): return (px - 268) * .0023
sin, cos, rad = math.sin, math.cos, math.radians

# ================================================================= kerucut pinggul: dipakai kimono bawah, rok luar, zirah pinggul
PK_ = [(.90, .116, .100, .009), (.84, .128, .112, .007), (.76, .148, .132, .004), (.70, .162, .147, .002), (.62, .178, .163, .001), (.54, .190, .176, .001), (.44, .202, .190, 0), (.30, .215, .205, 0)]
PL_ = [(.90, .121, .105, .006), (.84, .134, .119, .003), (.76, .159, .144, -.003), (.70, .176, .161, -.007), (.60, .203, .190, -.014), (.45, .240, .232, -.024), (.30, .274, .270, -.032), (.10, .312, .312, -.040)]
def pada(prof, th, y, g=0.0):
    """titik dan normal pada kerucut lonjong"""
    Y = [p[0] for p in prof][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in prof][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n

# ================================================================= rambut
def rambut_narumi():
    rambut_dasar((26, 18, -6, -30, -48, -54)); rng_ = np.random.default_rng(4)
    for i, az in enumerate(np.linspace(60, 300, 19)):                       # lapisan atas disisir ke sanggul
        j = rng_.uniform(-1, 1, 2); s = 1 if az < 180 else -1; rambut("rambut_ats", [bl(180, 62, .016), bl(180 - (180 - az) * .45, 66, .013), bl(180 - (180 - az) * .80, 52, .011), bl(az, 32 + 2 * j[0], .010), bl(az, 8, .007), bl(az, -16 + 7 * j[1], -.002)], [.006, .014, .023, .028, .028, .020], [.003, .006, .009, .011, .010, .002], 19, bobot_=kep)
    wb = lambda V: campur(kep(V), satu(len(V), "kepang_1"), sst(-V[:, 1], -1.21, -1.06))
    for i, az in enumerate(np.linspace(78, 282, 21)):                       # rambut belakang mengumpul ke pangkal kepang
        a = rad(az); j = rng_.uniform(-1, 1, 3); k = lambda w, y, z0, m: A(sin(a) * w, y, z0 + cos(a) * m); rambut("rambut_blk", [bl(az, 26, -.001), bl(az, 2, .003), k(.127, 1.290, -.012, .132), k(.124 + .006 * j[0], 1.225, -.030, .105), k(.092, 1.165, -.085, .055), k(.046, 1.118, -.138, .022), k(.022, 1.080, -.160, .012)], [.016, .026, .029, .029, .027, .022, .012], [.006, .011, .013, .014, .014, .012, .006], 22, bobot_=wb)
    for k, (a0, a1, x, y, w) in enumerate(((-40, -58, -.0905, 1.298, .0135), (-33, -47, -.0745, 1.326, .0145), (-20, -13, -.0215, 1.343, .0135), (-13, -4, -.0040, 1.331, .0160), (-3, 8, .0170, 1.329, .0165), (8, 21, .0390, 1.330, .0165), (19, 33, .0595, 1.332, .0160), (31, 45, .0775, 1.320, .0150))):        # poni terbelah di kanan, menyapu ke kiri
        z = -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .002; up = .0010 + .0028 * (k % 2); rambut("poni", [bl(-26 + (a0 + 26) * .30, 82, .0080), bl(-26 + (a0 + 26) * .55, 71, up + .0050), bl(-26 + (a0 + 26) * .80, 57, up + .0065), bl(a0, 39, up + .0070), bl((a0 + a1) / 2, 19, up + .0060), (x * 1.02, y + .020, z + .004), (x, y, z - .001)], [.004, w * .6, w * .95, w * 1.18, w * 1.12, w * .70, .0006], [.002, .006, .008, .009, .008, .006, .0006], 21, bobot_=kep)
    ws = lambda V: campur(kep(V), satu(len(V), "juntai"), sst(-V[:, 1], -1.24, -1.13))
    tulang("juntai", "kepala", (.092, 1.235, .066), (-.02, -.18, .05), 60, 5.0, .7, 30)
    rambut("rambut_smp", [bl(44, 70, .008), bl(57, 44, .015), bl(62, 16, .015), (.103, 1.318, .064), (.101, 1.250, .072), (.083, 1.180, .092), (.068, 1.120, .122), (.062, 1.070, .146), (.080, 1.030, .150)], [.005, .017, .021, .0185, .0170, .0150, .0125, .0090, .0006], [.003, .009, .011, .010, .009, .008, .007, .005, .0006], 32, bobot_=ws)          # helai panjang di dada kiri
    rambut("rambut_smp", [bl(-46, 70, .008), bl(-58, 44, .015), bl(-62, 16, .014), (-.103, 1.318, .064), (-.101, 1.270, .070), (-.090, 1.225, .074), (-.082, 1.195, .070)], [.005, .017, .021, .0180, .0150, .0090, .0006], [.003, .009, .011, .010, .009, .006, .0006], 17, bobot_=kep)
    for sd in (-1, 1):                                                      # helai longgar dari pelipis ke kepang
        rambut("rambut_smp", [bl(sd * 78, 40, .012), bl(sd * 84, 12, .013), (sd * .124, 1.310, .030), (sd * .146, 1.240, .020), (sd * .148, 1.180, -.010), (sd * .120, 1.135, -.070), (sd * .060, 1.105, -.140)], [.010, .014, .0115, .0085, .0085, .0080, .0040], [.005, .008, .008, .007, .007, .006, .003], 20, bobot_=wb)
    # sanggul
    c = A(0, 1.500, -.122); r = A(.056, .055, .050); ph = np.linspace(0, TAU, 20, endpoint=False); V, T, _ = elip_jaring(c, r * .93, None, 11, 18); Vn, Tn, N, _ = normal_halus(V, T); bagian("sanggul", Vn, Tn, N, kep(Vn), "rambut", uv=np.column_stack([np.full(len(Vn), .5), Vn[:, 1]]), tex="rambut", garis=.0013)
    for i in range(9):
        t = TAU * i / 9; q = [c + r * 1.05 * A(sin(t + b * .9) * sin(p), cos(p) * .98, cos(t + b * .9) * sin(p)) for p, b in ((.15, 0), (.65, .10), (1.25, .22), (1.85, .34), (2.45, .46), (2.95, .56))]; rambut("sanggul", q, [.004, .015, .021, .021, .014, .003], [.002, .005, .007, .007, .005, .001], 13, bobot_=kep, acuan=lambda p, c=c: nrm(p - c))
KEPANG = [(0, 1.110, -.158), (0, 1.030, -.196), (0, .940, -.236), (0, .850, -.262), (0, .765, -.268), (0, .690, -.262), (0, .610, -.250), (0, .530, -.244), (0, .455, -.262)]
def kepang_besar():
    P_ = kurva(KEPANG, 81); nm = []; ix = [0, 15, 30, 44, 58, 80]; induk = "kepala"
    for i in range(5): induk = tulang(f"kepang_{i + 1}", induk, P_[ix[i]], P_[ix[i + 1]] - P_[ix[i]], 46 - 5 * i, 4.6, .55, 26 if i < 4 else 34, batas=("badan", -.012, -1) if i < 4 else None); nm.append(induk); TK.KAKU.add(induk)
    s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]
    def w(V):
        k = np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1); W = satu(len(V), nm[0])
        for i in range(1, 5): W = campur(W, satu(len(V), nm[i]), sst(s_[k], s_[ix[i]] - .035, s_[ix[i]] + .035))
        return W
    at = lambda s: A(*[np.interp(s, s_, P_[:, q]) for q in range(3)]); J, L_, K = [], s_[62], 13
    for i in range(K):                                                      # tiga untai: gumpalan condong kiri-kanan bergantian
        t = i / (K - 1); s = L_ * (.02 + .95 * t); p = at(s); tg = nrm(at(s + .01) - at(max(0, s - .01))); f = 1.06 - .56 * t; k = 1 if i % 2 else -1; sm = A(1, 0, 0); o = nrm(np.cross(sm, tg)); o = o if o[2] < 0 else -o; ar = nrm(tg * .84 - sm * k * .54); s2 = nrm(np.cross(ar, o)); R = np.stack([s2, ar, np.cross(s2, ar)], 1); V, T, _ = elip_jaring(p + sm * k * .0265 * f + o * .004, (.0375 * f, .0720 * f, .0360 * f), R, 10, 13); Vn, Tn, N, _ = normal_halus(V, T); u = np.clip(.5 + ((Vn - p) @ s2) / (.085 * f), .05, .95); bagian("kepang_rambut", Vn, Tn, N, w(Vn), "rambut", uv=np.column_stack([u, Vn[:, 1]]), tex="rambut", garis=.0014)
    e = at(L_); J = [putar_jaring([(.004, .020), (.0165, .019), (.0185, .010), (.0170, 0), (.0185, -.010), (.0165, -.019), (.004, -.020)], e, 14)] + [elip_jaring(e + A(x, -.002, -.008), (.0150, .0140, .0145), None, 8, 12) for x in (-.032, .032)]; jaring("lonceng", gabung(*J), w, "emas", 50, garis=.0012)
    for i in range(9):                                                      # ujung kepang terurai
        a = TAU * i / 9; j = rng.uniform(-1, 1, 3); d = A(cos(a), 0, sin(a) * .8); rambut("kepang_ujung", [e + d * .006, e + d * .018 + A(0, -.035, 0), e + d * .030 + A(0, -.085, 0), e + d * (.024 + .008 * j[0]) + A(.008 * j[1], -.135, 0), e + d * (.030 + .020 * j[2]) + A(.022, -.185 - .025 * j[0], .006)], [.010, .016, .017, .012, .0006], [.006, .010, .010, .007, .0006], 14, bobot_=w, acuan=lambda p, d=d: d)
def hiasan_rambut():
    J, U = [], []
    for sd in (-1, 1):
        for k, (tip, bs) in enumerate((((.146, 1.578, -.080), (.045, 1.512, -.092)), ((.176, 1.462, -.082), (.055, 1.490, -.100)), ((.186, 1.398, -.080), (.080, 1.440, -.095)))):
            a, b = A(sd * bs[0], *bs[1:]), A(sd * tip[0], *tip[1:]); d = nrm(b - a); m = b - d * .040; J.append(pipa([a - d * .03, (a + m) / 2, m], .0034, 5, 7)); R = np.stack([nrm(np.cross(d, (0, 0, 1))), d, A(0, 0, 1)], 1)
            if sd > 0: J.append(putar_jaring([(0, -.006), (.0060, 0), (.0100, .012), (.0060, .026), (0, .044)], m, 4, R))
            elif k == 1: U.append(elip_jaring(m + d * .012, (.0095, .0095, .0095), None, 7, 9)); J.append(pipa([m + d * .018, m + d * .042], .0034, 3, 7, halus=False))
            else: J += [elip_jaring(m + d * .010, (.0115, .0115, .0070), None, 7, 10), elip_jaring(m + d * .010 + A(0, 0, .006), (.0055, .0055, .0040), None, 5, 8), putar_jaring([(0, .014), (.0055, .020), (.0070, .028), (0, .044)], m, 5, R)]
    jaring("tusuk_konde", gabung(*J), "kepala", "emas", 35, garis=.0011); jaring("tusuk_ungu", gabung(*U), "kepala", "manik_ungu", garis=.0010)
    p = A(-.176, 1.400, -.080); tulang("jepit", "kepala", p, (0, -.06, 0), 24, 2.8, 1.0, 70); jaring("rumbai_konde", gabung(pipa([p, p + A(0, -.012, 0), p + A(0, -.024, 0)], .0018, 4, 6), elip_jaring(p + A(0, -.026, 0), (.0045,) * 3, None, 6, 8), putar_jaring([(0, .002), (.0042, 0), (.0052, -.010), (.0082, -.046), (0, -.045)], p + A(0, -.030, 0), 10)), "jepit", "rumbai_emas", 60, garis=.0010)
    # tali ungu bersimpul di bawah sanggul
    c = A(0, 1.440, -.158); blk = lambda q: nrm(A(q[0] * .5, 0, -1)); J = [kepang_tali([(-.060, 1.470, -.118), (-.036, 1.452, -.150), tuple(c), (.036, 1.452, -.150), (.060, 1.470, -.118)], .0030, blk, 80, 4)]; tulang("tali_konde", "kepala", c, (0, -.12, -.01), 22, 3.0, .9, 50); tw = lambda V: campur(kep(V), satu(len(V), "tali_konde"), sst(-V[:, 1], -1.440, -1.415)); K2 = [elip_jaring(c, (.0085, .0085, .0060), None, 7, 9)]
    for sd in (-1, 1): J.append(kepang_tali(kurva([c, c + A(sd * .030, -.012, -.006), c + A(sd * .036, -.042, -.004), c + A(sd * .016, -.046, -.004), c + A(sd * .004, -.008, -.004)], 16), .0026, blk, 90, 4)); q = [c, c + A(sd * .012, -.050, -.010), c + A(sd * .020, -.110, -.012)]; J.append(kepang_tali(kurva(q, 12), .0024, blk, 90, 4)); jaring("rumbai_konde", putar_jaring([(0, .004), (.0045, .002), (.0056, -.008), (.0088, -.044), (0, -.043)], A(*q[-1]), 10), tw, "rumbai_emas", 60, garis=.0010)
    jaring("tali_konde", gabung(*J, *K2), tw, "tali_ungu", garis=.0009)

# ================================================================= badan: kulit bahu kiri, kerah, panel putih dan ungu
X_, Y_ = lambda P: P[..., 0], lambda P: P[..., 1]
def kain_dada(ofs, g, y0=.90, y1=1.20):                                     # lapisan setebal ofs di luar dada, hanya di daerah g(P) < 0
    f = lambda P: mx(luar_d(P) - ofs, -(luar_d(P) + .004), g(P), y0 - P[..., 1], P[..., 1] - y1); return medan(f, (-.24, y0, -.16), (.24, y1, .18)).kurang(leher_lubang)
_dk = dada_(True, datar=True); _lk = kapsul(SENDI["kiri"][0] - ARAH["kiri"] * .01, SENDI["kiri"][0] + ARAH["kiri"] * .085, .046, .043); luar_d = _dk.atau(_lk, .02)
GU = ([-.24, -.080, -.053, 0, .06, .15, .25], [.90, .925, .966, 1.050, 1.086, 1.116, 1.130]); GB = ([-.06, -.02, 0, .07, .19, .25], [.88, 1.00, 1.035, 1.072, 1.108, 1.120])
def d_ungu(P):                                                              # > 0 = di dalam kain ungu; jarak tegak ke tepi atasnya
    x, y, z = X_(P), Y_(P), P[..., 2]; t = sst(z, -.03, .03); return (np.interp(x, *GU) * t + np.interp(x, *GB) * (1 - t) - y) * .86
def d_putih(P): x, y, z = X_(P), Y_(P), P[..., 2]; t = sst(z, -.03, .03); return mn((np.interp(x, [-.24, -.105, .005, .06], [1.30, 1.150, 1.042, .98]) * t + 1.3 * (1 - t) - y) * .76, .034 + .03 * t - x)
def badan():
    dk = dada_(True, -.0015, datar=True).atau(kapsul(SENDI["kiri"][0] - ARAH["kiri"] * .015, SENDI["kiri"][0] + ARAH["kiri"] * .05, .0405, .0385), .025); b = dk.dan(medan(lambda P: mx(.96 - P[..., 1], P[..., 1] - 1.160, -.03 - P[..., 0]), (-.03, .96, -1), (1, 1.16, 1))); V, T, N = sdf(b, .0040, 2600, .022); bagian("dada_kulit", V, T, N, rapikan(w_atasan(V), T, 5), "kulit_bahu", garis=.0011)
    for nm, ofs, d_, lb, y0, tk, ins, w in (("juban_kanan", .0014, d_bwh, .026, 1.086, 1.176, .0100, "juban"), ("juban_kiri", .0030, d_ats, .026, 1.086, 1.176, .0100, "juban"), ("kerah_kanan", .0052, d_bwh, .040, .99, 1.170, 0, "kerah"), ("kerah_kiri", .0085, d_ats, .040, .965, 1.170, 0, "kerah")):
        V, T, N = sdf(kerah(ofs, d_, lb, y0, tk, ins), .0023, 2600); W = campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.15, 1.23) * .30); bagian(nm, V, T, N, W, w, rapat=1.4, sisi=d_, ins=ins, garis=.0013)
    # panel putih (kanan) lalu panel ungu (kiri) di atasnya
    for nm, ofs, g in (("panel_putih", .0042, lambda P: mx(P[..., 0] - .045, P[..., 1] - 1.166)), ("panel_ungu", .0128, lambda P: mx(-d_ungu(P), -.105 - P[..., 0], (P - SENDI["kiri"][0]) @ ARAH["kiri"] - .060, (P[..., 2] < -.02) * (-.012 - P[..., 0]) - (P[..., 2] >= -.02) * 1.0))):
        V, T, N = sdf(kain_dada(ofs, g, .90), .0044, 4200, .021); bagian(nm, V, T, N, rapikan(w_atasan(V), T, 5), nm, rapat=1.3, garis=.0015)
    # selubung kain di lengan kiri atas
    b1, d, o = SENDI["kiri"][0], ARAH["kiri"], NORM["kiri"]
    def f(P):
        q = P - b1; s = q @ d; r = q - s[..., None] * d; a = np.arctan2(r[..., 2], r @ o); R = np.linalg.norm(r, axis=-1); fold = .0040 * np.sin(5 * a + 60 * s) + .0030 * np.sin(9 * a - 40 * s + 1); c0 = .054 + .010 * sst(s, .02, .12) + fold; m = s + .014 * np.cos(a - .6); return mx(np.abs(R - c0) - .0075, .036 - m, m - .148 - .016 * np.cos(a + 2.6))
    padat("selubung", medan(f, b1 - .16, b1 + .22), .0040, 4200, lambda V: w_lengan(V, 1), "selubung", maks=.020, rapat=1.0, garis=.0015)
    p = b1 + d * .040 + A(-.030, -.035, .060); jaring("bros", gabung(elip_jaring(p, (.0125, .0150, .0070), None, 7, 12), elip_jaring(p + A(0, 0, .006), (.0060, .0075, .0045), None, 6, 9)), lambda V: w_atasan(V), "emas", garis=.0010)

# ================================================================= lengan panjang
LGN = [(.088, 1.150), (.116, 1.160), (.160, 1.142), (.262, 1.012), (.388, .856), (.388, .856), (.330, .760), (.330, .760), (.250, .800), (.205, .845), (.186, .900), (.152, .955), (.110, .985), (.088, 1.03)]
KTG = [(.235, .905), (.330, .850), (.386, .862), (.392, .800), (.396, .640), (.388, .455), (.388, .455), (.250, .548), (.250, .548), (.205, .700), (.200, .820)]
GTG = [(.120, 1.040), (.185, 1.060), (.238, 1.000), (.268, .860), (.302, .660), (.318, .450), (.318, .450), (.200, .545), (.200, .545), (.160, .720), (.135, .880)]
def lempeng_l(sd, poli, t0, t1, z0=0.0):
    g = poli2(halus2(poli, 2)); q_ = np.array(poli)
    def f(P): x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] - (z0(sd * P[..., 0], P[..., 1]) if callable(z0) else z0); t = t0 + (t1 - t0) * sst(y, .72, .90); rr = min(t0, .012); q = g(x, y) + rr; u = np.abs(z) - t + rr + .0035 * np.sin(48 * x + 9 * y) * sst(-y, -.92, -.70); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0) - .01, q_.max(0) + .01; return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.12), (b[0] if sd > 0 else -a[0], b[1], .10))
def lengan_kanan():
    b1, d = SENDI["kanan"][0], ARAH["kanan"]; tulang("lengan_longgar", "lengan_atas_kanan", b1 + d * LA); tulang("lengan_jatuh_1", "lengan_longgar", (-.290, .815, 0), (-.012, -.16, 0), 26, 4.2, 1.9, 110, tegak=False); tulang("lengan_jatuh_2", "lengan_jatuh_1", (-.302, .655, 0), (-.014, -.17, 0), 22, 3.6, 1.5, 50, tegak=False)
    def w(V):
        nn = (V - b1) @ NORM["kanan"]; s = (V - b1) @ d; W = campur(w_batang(V, .815, .955), satu(len(V), "bahu_kanan"), sst(-V[:, 0], .03, .10) * sst(V[:, 1], 1.02, 1.12) * .7); W = campur(w_lengan(V, -1, W, (-.060, .075), .050, .02), w_lengan(V, -1, W, (-.060, .075), .120, .02), sst(V[:, 2], -.030, .040)); W[:, IX["lengan_longgar"]] = W[:, IX["tangan_kanan"]] + W[:, IX["lengan_bawah_kanan"]]; W[:, [IX["tangan_kanan"], IX["lengan_bawah_kanan"]]] = 0; yl = .805 + (.356 - np.clip(-V[:, 0], .1, .40)) * 1.28; W = campur(W, satu(len(V), "lengan_jatuh_1"), sst(yl - V[:, 1], .045, .125) * sst(s, .10, .20) * sst(-V[:, 1], -.915, -.795)); return campur(W, satu(len(V), "lengan_jatuh_2"), sst(-V[:, 1], -.715, -.595))
    b = lempeng_l(-1, LGN, .058, .058).atau(lempeng_l(-1, KTG, .0135, .046), .014).kurang(kapsul(b1 + d * .290, b1 + d * .46, .0385, .046)).kurang(medan(lambda P: mx(.346 - (P - b1) @ d, .800 - P[..., 1], .0), (-.6, .80, -.2), (0, 1.0, .2)) if 0 else medan(lambda P: .346 - (P - b1) @ d + 3 * np.clip(.735 - P[..., 1], 0, 1), (-.6, .55, -.2), (0, 1.0, .2))); V, T, N = sdf(b, .0052, 8200, .024); W = rapikan(w(V), T, 8); q = dict(nama="lengan_kanan", tanpa_garis=lambda V: (np.abs((V - b1) @ d - LA) < .075) & (V[:, 2] > .012) & (V[:, 1] > .80), V=V, T=T, N=N, W=W, warna="lengan_kanan", uv=None, tex="kain", garis=.0017, rapat=1.0); TK.B.append(q)
    rumbai_lengan("kanan", A(-.386, .462, 0), "lengan_jatuh_2")
def lengan_kiri():
    z = lambda x, y: -.030 - .040 * sst(-y, -1.02, -.80); ps = [(.195, .985), (.215, .820), (.236, .650)]; ek = [(.020, -.165), (.021, -.170), (.022, -.17)]; ib = "lengan_atas_kiri"
    for i, ((x, y), e) in enumerate(zip(ps, ek)): ib = tulang(f"gantung_{i + 1}", ib, (x, y, z(x, y)), (e[0], e[1], -.01), (24, 22, 20)[i], (4.4, 3.6, 3.2)[i], (1.3, 1.0, .9)[i], (120, 45, 45)[i], tegak=False, batas=("badan", -.02, -1) if i < 1 else None); TK.KAKU.add(ib)
    def w(V): W = w_lengan(V, 1); W[:, IX["lengan_atas_kiri"]] = 1; W = satu(len(V), "lengan_atas_kiri"); W = campur(W, satu(len(V), "gantung_1"), sst(-V[:, 1], -1.015, -.955)); W = campur(W, satu(len(V), "gantung_2"), sst(-V[:, 1], -.875, -.765)); return campur(W, satu(len(V), "gantung_3"), sst(-V[:, 1], -.705, -.595))
    b = lempeng_l(1, GTG, .0095, .0120, z); V, T, N = sdf(b, .0046, 5200, .024); bagian("lengan_kiri", V, T, N, rapikan(w(V), T, 4), "lengan_kiri", rapat=1.0, garis=.0016); rumbai_lengan("kiri", A(.316, .458, -.070), "gantung_3")
    # selendang lavender melayang
    q = [(.182, 1.010, .020), (.236, .960, -.006), (.268, .860, -.050), (.326, .752, -.082), (.392, .672, -.080), (.440, .575, -.060), (.468, .470, -.066)]; P_ = kurva(q, 25); ib = "lengan_atas_kiri"
    for i, (a, c) in enumerate(((4, 11), (11, 18), (18, 24))): ib = tulang(f"selendang_{i + 1}", ib, P_[a], P_[c] - P_[a], 24 - 3 * i, 3.4, .55, 62 - 8 * i); TK.KAKU.add(ib)
    ws = lambda V: (lambda k: campur(campur(campur(satu(len(V), "lengan_atas_kiri"), satu(len(V), "selendang_1"), sst(k, 2, 7)), satu(len(V), "selendang_2"), sst(k, 9, 13)), satu(len(V), "selendang_3"), sst(k, 16, 20)))(np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1).astype(float))
    e = helai(q, [.020, .034, .040, .044, .050, .046, .012], [.0052, .0056, .0050, .0046, .0042, .0036, .0012], lambda p: nrm(A(.55, .35, .60)), 26, 9, 1.0); jaring("selendang", e, ws, "selendang", 70, garis=.0014)
def rumbai_lengan(n, p, induk):
    t = tulang(f"rumbai_{n}", induk, p, (0, -.09, 0), 20, 2.8, 1.0, 70, tegak=False); TK.KAKU.add(t); J = [elip_jaring(p, (.0085, .0085, .0065), None, 7, 9), pipa([p, p + A(0, -.022, 0), p + A(0, -.044, 0)], .0036, 5, 7)]
    for s in (-1, 1): J.append(pipa(kurva([p + A(0, -.026, .003), p + A(s * .018, -.018, .003), p + A(s * .024, -.030, .003), p + A(s * .012, -.036, .003), p + A(0, -.030, .003)], 12), .0021, 12, 5, halus=False))
    J.append(putar_jaring([(0, -.040), (.0075, -.042), (.0090, -.054), (.0160, -.112), (0, -.110)], p, 12)); jaring("rumbai_lengan", gabung(*J), t, "rumbai_emas", 55, garis=.0012)

# ================================================================= zirah
def zirah():
    b1, d, o, z = SENDI["kanan"][0], ARAH["kanan"], NORM["kanan"], A(0, 0, 1); t = tulang("sode", "bahu_kanan", b1); TK.KAKU.add("sode"); L_ = nrm(d * .97 - o * .10 + A(-.02, 0, 0)); O = nrm(o - L_ * (o @ L_)); y0 = -.052
    def plat(s0, s1, r0, r1, lb, k=0):
        def f(u, v): s = s0 + (s1 - s0) * v; r = r0 + (r1 - r0) * v; a = u * lb; n = O * cos(a) + z * sin(a); return b1 + L_ * s + n * r - O * .004, n
        return f
    for i in range(4): s0 = -.018 + i * .050; papan("sode", plat(s0, s0 + .060, .0685 + i * .0035, .0765 + i * .0035, .98 - .03 * i), 15, 5, .0050, t, "zirah", uk=(.075, .060))
    def cap(u, v): a = u * 1.05; n = O * cos(a) + z * sin(a); s = -.012 - .046 * v - .012 * (1 - abs(u)) * v; r = .0700 + .020 * v ** 1.6; return b1 + L_ * s + n * r - O * .004, nrm(n + L_ * .5 * v)
    papan("sode_atas", cap, 15, 6, .0060, t, "emas_tua", garis=.0014)
    def bawah(u, v): a = u * .90; n = O * cos(a) + z * sin(a); s = .186 + .024 * v - .010 * (1 - abs(u)) * (1 - v); return b1 + L_ * s + n * (.0885 + .002 * v) - O * .004, n
    papan("sode_bawah", bawah, 15, 3, .0050, t, "emas_tua", garis=.0012); n = O; jaring("sode_lencana", elip_jaring(b1 + L_ * .006 + O * .070, (.0125, .0125, .0050), bingkai(O), 7, 12), t, "emas", garis=.0010)
    for sd in (-1, 1):                                                      # zirah pinggul: empat baris bertumpuk
        for i in range(4):
            y0 = .815 - i * .052; lb = .40 + .035 * i; f = lambda u, v, y0=y0, lb=lb, i=i: pada(PL_, sd * (1.06 + .02 * i) + u * lb, y0 - .062 * v, .0125 + .0035 * i + .0060 * v); papan("kusazuri", f, 11, 5, .0050, lambda V: w_kain(V), "zirah", uk=(.055, .062))
        f = lambda u, v: pada(PL_, sd * 1.12 + u * .505, .613 - .020 * v + .012 * abs(u) ** 2 * (1 - v), .0325 + .0015 * v); papan("kusazuri_emas", f, 13, 3, .0052, lambda V: w_kain(V), "emas_tua", garis=.0012)
    for n, sd in SISI:                                                      # kote (lengan bawah) + pelindung punggung tangan
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.18, .24, .30, .375, .40], [.0375, .0385, .0345, .0285, .0290])); jaring("kote_dalam", putar_jaring([(pr(s) - (.008 if k in (0, 6) else 0), s) for k, s in enumerate((.205, .205, .24, .28, .33, .385, .385))], b, 22, arah(d)), w, "kote_dalam", 40, garis=.0012)
        def f(u, v, b=b, d=d, o=o, pr=pr): s = .168 + .020 * abs(u) ** 1.5 * (1 - v) * 1.6 + (.350 - .168) * v; a = u * (1.30 - .15 * v); q = o * cos(a) + A(0, 0, 1) * sin(a); return b + d * s + q * (pr(s) + .0040 + .006 * (1 - v) ** 3), q
        papan("kote", f, 13, 9, .0040, w, "kote", uk=(.045, .182))
        def g(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (.004 + .046 * v); a = u * (.95 - .75 * v ** 2); q = o * cos(a) + A(0, 0, 1) * sin(a); return p + o * -.004 + q * A(1, 1, 1) * (.0255 - .004 * v) + A(0, 0, 1) * .010 * sin(a), q
        papan("kote_tangan", g, 11, 6, .0032, f"tangan_{n}", "kote", uk=(.026, .046), garis=.0011)
        for s in (.346, .358): jaring("pita_kote", pipa([b + d * s + (o * cos(t) + A(0, 0, 1) * sin(t)) * (pr(s) + .0065) for t in np.linspace(0, TAU, 22, endpoint=False)], .0044, m=6, acuan=lambda p, d=d: d, tutup=True), w, "pita_ungu", garis=.0010)
    for n, sd in SISI:                                                      # pelindung tulang kering, lutut, pita
        X = titik_kaki(sd); g = kapsul(X(0, .40, 0), X(.002, .29, -.009), .0485, .0490).atau(kapsul(X(.002, .29, -.009), X(0, .08, -.003), .0480, .0310), .02).tebal(.001); w = lambda V, sd=sd: w_kaki(V, sd); padat("suneate", medan(lambda P, g=g: mx(np.abs(g(P) + .003) - .003, P[..., 1] - .372, .118 - P[..., 1]), g.lo, g.hi), .0034, 2200, w, "suneate", rapat=1.0, sd=sd)
        padat("kaki_bawah", bentuk_kaki(sd).tebal(.0015).dan(medan(lambda P: mx(P[..., 1] - .22, .055 - P[..., 1]), (-1, .055, -1), (1, .22, 1))), .0044, 900, w, "ketat", rapat=.6)
        def f(u, v, sd=sd): hw = float(np.interp(v, [0, .10, .30, .55, .80, 1.0], [.02, .30, .82, 1.0, .72, .10])); y = .486 - .150 * v; a = u * hw * 1.12; r = .0600 + .0075 * cos((v - .5) * math.pi) - .004 * (v > .8); n_ = nrm(A(sin(a), .10 * (.5 - v), cos(a))); return A(sd * LP + sin(a) * r, y, .010 + cos(a) * r * 1.02), n_
        papan("lutut", f, 13, 13, .0062, lambda V, n=n: campur(satu(len(V), f"betis_{n}"), satu(len(V), f"paha_{n}"), sst(V[:, 1], .37, .50) * .45), "lutut", uk=(.06, .15), garis=.0014)
        for y, r in ((.334, .0010), (.128, .0010)):
            jaring("pita_kaki", pipa(keliling(g, y, .0045, 26, (sd * LP, -.005)), .0062, m=7, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2])), tutup=True, pipih=1.35), w, "pita_ungu", garis=.0011); c = A(sd * LP, y - .002, cari_luar(g, A(sd * LP, y, 0), A(0, 0, 1)) + .010); J = [elip_jaring(c, (.0075, .0075, .0060), None, 6, 8)]
            for s in (-1, 1): J += [helai([c, c + A(s * .014, .008, .004), c + A(s * .027, .003, .001), c + A(s * .029, -.005, 0)], [.004, .0075, .0085, .003], [.003, .004, .004, .002], lambda p: A(0, .1, 1), 8, 6, 1.0), helai([c, c + A(s * .009, -.016, .003), c + A(s * .017, -.040, .002)], [.004, .0060, .0072], [.003, .003, .002], lambda p: A(0, 0, 1), 7, 6, 1.0)]
            jaring("pita_kaki", gabung(*J), w, "pita_ungu", garis=.0010)

# ================================================================= pinggang ke bawah
def hem_depan(x): return np.interp(x, [-.20, -.150, -.089, -.0865, -.0545, -.050, -.012, -.002, .055, .142, .20], [.545, .531, .524, .530, .672, .672, .490, .473, .491, .537, .560])
def bawahan():
    hem = lambda t: float(hem_depan(.178 * sin(t)) * sst(cos(t), -.1, .3) + .545 * (1 - sst(cos(t), -.1, .3))); V, T, N, U = tabung_kain(.862, hem, PK_, .0042, 132, 12, lambda th, y, v: .0022 * v * np.sin(9 * th + .8)); b = bagian("kimono_depan", V, T, N, w_kain(V), "kimono_depan", rapat=1.15); c = V[T].mean(1); buang(b, np.abs(np.degrees(np.arctan2(c[:, 0], c[:, 2]))) > 104)
    th = np.linspace(0, TAU, 1); f0 = kerucut(PL_); lp = lambda P: sst(-P[..., 1], -.80, -.35) * .0130 * (lambda u: np.where(u < .80, u / .80 - .5, .5 - (u - .80) / .20))((np.arctan2(P[..., 0], P[..., 2]) / TAU * 18 + .5) % 1.0); f = Bentuk(lambda P: f0(P) - lp(P), f0.lo - .012, f0.hi + .012)
    xb = lambda y: np.interp(y, [.12, .30, .62, .80, .90], [.232, .196, .150, .118, .095]); potong = [lambda P: mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2] - .02), lambda P: P[..., 1] - (.168 - .028 * sst(P[..., 2], .02, .20) + .010 * np.abs(np.sin(np.arctan2(P[..., 0], P[..., 2]) * 4.5))), lambda P: .862 - P[..., 1]]
    kain_tipis("rok_luar", f, potong, lambda V: w_kain(V, .80, .56, .97, .8), "rok_luar", "rok_dalam", h=.0125, rapat=.95); TK.xb = xb
def celana_kembung():
    b = kerucut([(.70, .112, .098, .002), (.76, .118, .102, .003), (.84, .108, .094, .006)])
    for n, sd in SISI: X = titik_kaki(sd); b = b.atau(kapsul(X(-.006, .72, 0), X(0, .54, .003), .060, .0660).atau(kapsul(X(0, .54, .003), X(0, .455, .004), .0660, .0640), .03).atau(kapsul(X(0, .455, .004), X(0, .405, .004), .0600, .0480), .025), .006)
    b = b.dan(medan(lambda P: mx(.392 - P[..., 1], P[..., 1] - .84), (-1, .392, -1), (1, .84, 1))); V, T, N = sdf(b, .0050, 4600, .024); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); bagian("celana", V, T, N, rapikan(W, T, 6), "celana", rapat=.8)

# ================================================================= obi, tali emas, pita punggung
OB = [(1.00, .124, .111, .013), (.968, .1275, .1150, .012), (.905, .1265, .1160, .010), (.842, .1295, .1150, .008), (.80, .136, .121, .006)]
def permukaan_obi(th, y, g=0.0): a, b, z = (interp(np.array([y]), [q[0] for q in OB], [q[i] for q in OB])[0] for i in (1, 2, 3)); return A((a + g) * sin(th), y, z + (b + g) * cos(th))
def cincin_obi(ys, gs, nt=56): th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan_obi(t, y, g) for t in th] for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); return V, pal(V - A(0, .9, 0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
def obi():
    wb = lambda V: w_batang(V, .84, .905)
    jaring("obi", cincin_obi([.962, .9615, .958, .93, .89, .85, .824, .8205, .820], [-.010, .000, .003, .0035, .004, .0035, .003, .000, -.010]), wb, "obi", 60, rapat=1.5); jaring("obiage", cincin_obi([.986, .985, .978, .968, .959, .9575], [-.012, -.003, .0060, .0072, .002, -.008]), wb, "obiage", garis=.0013); jaring("obi_bawah", cincin_obi([.830, .829, .824, .816, .810, .809], [-.010, .001, .0050, .0055, .001, -.008]), wb, "kerah_polos", garis=.0012)
    th = np.linspace(0, TAU, 90, endpoint=False); xs, ys = .066, .892; J = [kepang_tali([permukaan_obi(t, ys + dy, .0075) for t in th], .0042, keluar, 46, 5, True) for dy in (-.0062, .0062)]; ths = math.asin(xs / .130); ct = permukaan_obi(ths, ys, .0115); os_ = keluar(ct); ss_ = np.cross((0, 1, 0), os_)
    def lok(a, b, g=0.0): p = ct + ss_ * a + A(0, b, 0); r = np.hypot(p[0] / .131, (p[2] - .010) / .118); return A(p[0] / r, p[1], .010 + (p[2] - .010) / r) + os_ * (.0070 + g)
    for a0, l_ in ((95, .046), (188, .042), (-28, .036)): a = np.linspace(-1, 1, 17); J.append(kepang_tali([lok((l_ * (1 - t * t) ** .55 if abs(t) < 1 else 0) * cos(rad(a0 + 34 * t)), (l_ * (1 - t * t) ** .55 if abs(t) < 1 else 0) * sin(rad(a0 + 34 * t)), .003) for t in a], .0040, keluar, 70, 4))
    jaring("tali_obi", gabung(*J), wb, "tali_emas", garis=.0010, rapat=.8); jaring("simpul", gabung(elip_jaring(lok(0, 0, .004), (.0185, .0185, .0100), bingkai(os_), 9, 14), *[elip_jaring(lok(.0085 * cos(t), .0085 * sin(t), .012), (.0062, .0062, .0050), bingkai(os_), 6, 8) for t in (.5, 2.6, 4.7)]), wb, "emas", garis=.0010)
    p0 = lok(0, -.012, .004); tulang("rumbai", "badan", p0, (0, -.18, .012), 26, 3.0, 1.0, 60, batas=("pinggul", -.02, 1)); TK.KAKU.add("rumbai"); wr = lambda V: campur(wb(V), satu(len(V), "rumbai"), sst(-V[:, 1], -.880, -.850))
    for a_, y1 in ((-.013, .735), (.016, .728)):
        q = [lok(a_ * .4, -.012, .006), lok(a_ * .8, -.060, .012), A(*(lok(a_, -.09, .022)[[0]]), y1, lok(a_, -.09, .040)[2])]; jaring("tali_obi", kepang_tali(kurva(q, 14), .0032, keluar, 80, 4), wr, "tali_emas", garis=.0010, rapat=.8); e = A(*q[-1]); J = []
        for k, (y, r) in enumerate(((-.012, .0095), (-.036, .0135))): c = e + A(0, y, 0); J.append(pipa([c + A(cos(t) * r, sin(t) * r * 1.15, 0) for t in np.arange(4) * TAU / 4], .0024, m=5, acuan=lambda p: A(0, 0, 1), tutup=True)); J.append(putar_jaring([(0, -.005), (.0045, 0), (0, .005)], c, 4))
        J += [elip_jaring(e + A(0, -.054, 0), (.0048,) * 3, None, 6, 8), putar_jaring([(0, -.054), (.0062, -.056), (.0074, -.066), (.0108, -.112), (0, -.110)], e, 11)]; jaring("rumbai", gabung(*J), wr, "rumbai_emas", 50, garis=.0010)
def pita_punggung():
    ZB = -.112; simpul = kotak((0, .905, ZB - .022), (.034, .044, .022), .016); wt = {}
    for n, sd in SISI: tulang(f"pita_{n}", "badan", (sd * .030, .905, ZB - .020), (sd * .11, -.02, 0), 190, 6, .25, 22)
    def sayap(sd):
        g = poli2(halus2([(.014, .930), (.055, .955), (.125, .972), (.172, .966), (.168, .935), (.146, .815), (.136, .800), (.080, .838), (.014, .880)], 2))
        def f(P): x, y = sd * P[..., 0], P[..., 1]; zc = ZB - .018 + .030 * sst(x, .06, .17); t = .0100 + .013 * sst(x, .02, .10); q = g(x, y) + .012; u = np.abs(P[..., 2] - zc) - (t - .010) + .0028 * np.sin(150 * (y - .90) / (.55 + 6 * np.abs(x))) * sst(x, .02, .05); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - .012
        return Bentuk(f, (0 if sd > 0 else -.19, .78, ZB - .07), (.19 if sd > 0 else 0, .99, ZB + .06))
    for n, sd in SISI: padat("pita_sayap", sayap(sd), .0036, 2000, lambda V, n=n, sd=sd: campur(satu(len(V), "badan"), satu(len(V), f"pita_{n}"), sst(sd * V[:, 0], .02, .08)), "pita", rapat=1.2)
    padat("pita_simpul", simpul, .0036, 900, "badan", "pita", rapat=1.2); blk = lambda p: A(0, 0, -1); c = A(0, .900, ZB - .046); J = [elip_jaring(c, (.0100, .0100, .0080), None, 6, 9)]; t = tulang("tali_punggung", "badan", c + A(0, -.01, 0), (0, -.20, -.01), 24, 3.0, 1.0, 50, batas=("pinggul", -.02, -1)); TK.KAKU.add(t); wt = lambda V: campur(satu(len(V), "badan"), satu(len(V), t), sst(-V[:, 1], -.880, -.845))
    for s in (-1, 1): J.append(kepang_tali(kurva([c, c + A(s * .040, .026, -.004), c + A(s * .078, .018, .004), c + A(s * .070, -.010, .004), c + A(s * .030, -.008, -.002), c], 22), .0052, blk, 50, 5)); q = [c, c + A(s * .030, -.050, -.004), c + A(s * .058, -.125, -.012), c + A(s * .062, -.195, -.018)]; J.append(kepang_tali(kurva(q, 18), .0036, blk, 60, 4)); e = A(*q[-1]); jaring("rumbai_punggung", gabung(elip_jaring(e, (.0062,) * 3, None, 6, 8), putar_jaring([(0, .002), (.0080, 0), (.0095, -.012), (.0150, -.066), (0, -.064)], e, 12)), wt, "rumbai_emas", 55, garis=.0011)
    jaring("tali_punggung", gabung(*J), wt, "tali_emas", garis=.0011, rapat=.8)

# ================================================================= katana: satu di sarung, satu di tangan (bergantian tampil)
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_pedang():
    """jaring lokal: titik genggam = 0"""
    k = 20; t = np.linspace(0, 1, k); y = TSU + .010 + BIL * t; zc = lengkung_z(y); L_ = .0165; w = L_ * np.where(t < .92, 1, np.sqrt(np.clip((1 - t) / .08, 0, 1))) + .0004; V = []
    for i in range(k): V += [(0, y[i], zc[i] + w[i]), (.0030, y[i], zc[i] + w[i] * .15), (.0024, y[i], zc[i] - w[i]), (-.0024, y[i], zc[i] - w[i]), (-.0030, y[i], zc[i] + w[i] * .15)]
    V = np.array(V); T = np.concatenate([kisi(k, 5, True), [(0, 2, 1), (0, 3, 2), (0, 4, 3)], [((k - 1) * 5 + a, (k - 1) * 5 + b, (k - 1) * 5 + c) for a, b, c in ((0, 1, 2), (0, 2, 3), (0, 3, 4))]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg: (lambda J: (J[0] * A(.86, 1, 1.12), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.128), (.0135, -.127), (.0132, -.08), (.0122, -.02), (.0130, .04), (.0140, .078), (0, .079)], 14); em = [E_([(0, -.146), (.0110, -.145), (.0155, -.138), (.0160, -.124), (.0140, -.121), (0, -.120)], 12), E_([(.0100, .070), (.0165, .071), (.0165, .082), (.0100, .083)], 14), E_([(.006, TSU + .004), (.0135, TSU + .004), (.0125, TSU + .016), (.004, TSU + .017)], 10)]
    a = np.linspace(0, TAU, 28, endpoint=False); r = .0360 + .0030 * np.cos(4 * a); q = np.concatenate([np.stack([np.sin(a) * r * s * .92, np.full(28, h), np.cos(a) * r * s], 1) for s, h in ((.30, TSU - .0035), (.92, TSU - .0035), (1.0, TSU - .0018), (1.0, TSU + .0018), (.92, TSU + .0035), (.30, TSU + .0035))]); T = kisi(6, 28, True); em.append((q, pal(q - q.mean(0), T), np.zeros((len(q), 2)))); em += [elip_jaring((s * .0118, y_, 0), (.0018, .0060, .0050), None, 5, 6) for s in (-1, 1) for y_ in np.linspace(-.105, .058, 8)]
    return bil, gag, gabung(*em)
def katana():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    bil, gag, em = bagian_pedang(); gag, em = ramping_(gag, TSU), ramping_(em, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for nm, Rr, c, t in (("sarung", R, g0, "pedang_sarung"), ("tangan", Rt, ct, "pedang_tangan")):
        if nm == "tangan": jaring("bilah", ps(bil, Rr, c), t, "bilah", 25, garis=.0011)
        jaring("gagang", ps(gag, Rr, c), t, "gagang", garis=.0011); jaring("emas_pedang", ps(em, Rr, c), t, "emas", 38, garis=.0009)
    y = np.linspace(TSU + .006, TSU + .710, 18); P_ = np.stack([0 * y, y, lengkung_z(y)], 1); rr = np.interp(y, [y[0], y[-1] - .02, y[-1]], [.0200, .0185, .0150]); S_ = lambda a, b, k=1.0, n=10: pipa(np.stack([0 * (q := np.linspace(a, b, n)), q, lengkung_z(q)], 1), np.interp(q, y, rr) * k, n, 12, acuan=lambda p: A(0, 0, 1), halus=False); f = lambda J: (J[0] * A(.80, 1, 1), J[1], J[2]); g = lambda J: ps(f(J), R, g0)
    jaring("sarung_pedang", g(S_(y[0], y[-1], 1, 18)), "sarung", "sarung_hitam", 60, garis=.0013); jaring("sarung_emas", gabung(*[g(S_(a, b, 1.13, 5)) for a, b in ((y[0] - .001, y[0] + .022), (y[-1] - .045, y[-1] + .003))]), "sarung", "emas_tua", 50, garis=.0010); jaring("sarung_tali", gabung(*[g(S_(a, a + .013, 1.22, 4)) for a in np.arange(TSU + .055, TSU + .155, .0165)]), "sarung", "pita_ungu", 60, garis=.0009)

# ================================================================= warna
def warna():
    import lukisan as L
    lukis.acak(17); wajah(kulit="#fdeee6", iris="#8f62dc", mata="anggun", bentuk="oval", iris_bawah="#d9b8ff", pola="kilat", sorot="lonjong", alis="#2a2454", alis_gaya="lurus", mulut="datar", hidung="mancung", rona_pipi=.26, garis_mata="#241a44", tinggi_mata=1.04, lebar_mata=1.02); warna_rambut("#403e82", ujung="#bb93ea", y_ujung=.800, lembut=.055, kilau="#8f97e0", y_bawah=.44)
    cat_polos(juban="#f4f2fa", kerah_polos="#6d2c4e", dalam="#4a3a86", rok_dalam="#7a66b0", ketat="#2c2238", celana="#43344f", obiage="#8f51a8", emas="#cfa75e", emas_tua="#ad8748", tali_emas="#c7a05c", rumbai_emas="#c39c5c", tali_ungu="#8a5aa0", manik_ungu="#7a4fae", pita_ungu="#6c469c", kote_dalam="#2a2032", tabi="#f3f1f8", sandal="#8c6a4c", bilah="#e6ecfb", gagang="#57305f", sarung_hitam="#262031", selendang="#a98be0", pijar_ungu="#c88cff")
    bahan("kilap", "emas", "emas_tua", "bilah", "manik_ungu"); bahan("licin", "zirah", "kote", "lutut", "suneate", "sarung_hitam"); pijar(bilah=("#8a6cff", .12)); rona_tegak("celana", .39, (.86, .84, .92), .60, 1.12); rona_tegak("selendang", .45, (1.06, .92, 1.10), 1.0, (.80, .78, .92)); rona_tegak("rok_dalam", .15, 1.15, .75, .72)
    for n in ("rumbai_emas",): rona(n, lambda V, N: np.tile((.90 + .16 * np.cos(9 * np.arctan2(N[:, 0], N[:, 2])))[:, None], (1, 3)))
    LG, GT, RK, KD, OK_, PT, KB = L.lengan(), L.gantung(), L.rok_luar(), L.kimono_depan(), L.obi_kain(), L.pita_kain(), L.kulit_bahu(); g = garis_tipis; EM, TU = rgb("#c9a566"), rgb("#1e1638")
    def trim(c, d, w=.0062, col=EM): c = np.where(((d >= 0) & (d < w))[:, None], col, c); return lerp(c, TU, .8 * g(d - w, .0008))
    def kanan(P, N, b): x, y = np.abs(P[:, 0]), P[:, 1]; c, e = LG.contoh(x, y), LG.contoh(x, y, 1); s = (P - SENDI["kanan"][0]) @ ARAH["kanan"]; tp = np.minimum(.346 - s + 3 * np.clip(.735 - y, 0, 1), np.where(y < .84, .389 - x, 9)); m = (tp < -.0045) * 1.0; c = lerp(c, rgb("#efeaf8"), m); return trim(c, tp + .0045, .0107), e * (1 - m)[:, None]
    def kiri(P, N, b): x, y = P[:, 0], P[:, 1]; c, e = GT.contoh(x, y), GT.contoh(x, y, 1); d = np.interp(y, [.45, .66, .86, 1.0], [.316, .302, .268, .238]) - x; c = np.where((d < .010)[:, None], rgb("#cbbdea"), c); return trim(c, d - .010, .0102), e
    def putih(P, N, b):
        d = d_putih(P); y = P[:, 1]; c = ramp(sst(y, .90, 1.12), [(0, "#d9cfee"), (.5, "#f2eef9"), (1, "#faf8fd")]); s = (P[:, 0] + P[:, 1]) * 95; m = (d < .036) & (P[:, 2] > 0); c = lerp(c, rgb("#c9c2d8"), .8 * g(d - .021 + .0050 * np.sin(s), .0010) * m); c = lerp(c, rgb("#c9c2d8"), .7 * g(d - .030 + .0045 * np.sin(s * .8 + 1), .0009) * m); f = P[:, 2] > -.02; return trim(np.where(((d < .0375) & (d > .036) & f)[:, None], rgb("#a99cc8"), c), np.where(f & (P[:, 0] > -.115), d, 9))
    def ungu(P, N, b):
        d = d_ungu(P); x, y, z = P.T; c = np.where((d < .040)[:, None], ramp(sst(x, -.05, .18), [(0, "#6f56ae"), (1, "#8a70c4")]), ramp(sst(y, .90, 1.05), [(0, "#4a2f6e"), (1, "#66397c")])); q = x * 60 + 3 * np.sin(z * 40); zz = d - .021 - .0085 * (2 * np.abs((q / 2.2) % 1 - .5) - .5) - .003 * np.sin(q * 3.1); k = g(zz, .0014) * (d < .040); e = rgb("#d9a0ff") * (k * .75)[:, None]; c = lerp(c, rgb("#f3dcff"), k); return trim(lerp(c, TU, .7 * g(d - .040, .0009)), np.where((P - SENDI["kiri"][0]) @ ARAH["kiri"] > .036, 9, d)), e
    def selubung(P, N, b): q = P - SENDI["kiri"][0]; s = q @ ARAH["kiri"]; a = np.arctan2(P[:, 2], q @ NORM["kiri"]); c = ramp(sst(s, .03, .15), [(0, "#7a4f94"), (.35, "#7657b4"), (1, "#a487dc")]); f = np.sin(5 * a + 60 * s) * .5 + .5; c = c * (.86 + .20 * f)[:, None]; zz = a * .05 - .012 * (2 * np.abs((s * 26) % 1 - .5) - .5) - .012; k = g(zz, .0016) * (s > .05); return lerp(c, rgb("#f6e0ff"), k), rgb("#d9a0ff") * (k * .6)[:, None]
    def rok(P, N, b):
        x, y, z = P.T; u = np.abs(np.arctan2(x, z)) * .25; c, e = RK.contoh(u, y), RK.contoh(u, y, 1); th = np.abs(np.arctan2(x, z)); l = (th / TAU * 18 + .5) % 1; bl_ = sst(th, 1.3, 1.6); c = c * (1 - .30 * bl_ * np.exp(-((l - .90) / .09) ** 2) + .10 * bl_ * np.exp(-((l - .74) / .10) ** 2))[:, None]; d = np.where(z > -.02, np.abs(x) - TK.xb(y), 9); c = np.where((d < .024)[:, None], rgb("#8d70c6"), c); return lerp(c, TU, .8 * g(d - .024, .0010)), e
    def depan_(P, N, b):
        x, y, z = P.T; c, e = KD.contoh(x, y), KD.contoh(x, y, 1); luar_ = (N[:, 0] * x + N[:, 2] * z > 0)[:, None]; h = y - hem_depan(x); l1 = np.interp(y, [.473, .672, .86], [-.004, -.052, -.052]); l2 = np.interp(y, [.48, .80, .86], [.054, -.026, -.030]); w = (x > l1 - .001) & (x < l2) & (y < .84); gd = .0055
        k = np.tile(rgb("#efeaf8"), (len(P), 1)); s = ((x + y) * 80) % 1; s2 = ((x - y) * 80) % 1; k = lerp(k, rgb("#c5b6e2"), .55 * np.clip(g(s - .5, .10) + g(s2 - .5, .10), 0, 1)); c = np.where(w[:, None], k, c); c = np.where((((x - l1 < gd) & (x > l1 - .001)) | ((l2 - x < gd) & (x < l2)))[:, None] & (y < .84)[:, None], EM, c); lk = np.interp(y, [.531, .672], [-.0865, -.0545]); c = np.where(((x < lk) & (lk - x < gd) & (y < .672))[:, None], EM, c)
        tp = .800 - .10 * np.abs(x + .012) * -1.0 - .030 * (1 - np.clip(np.abs(x + .012) / .10, 0, 1)); m = y > tp; c = np.where(m[:, None], rgb("#7a63b4"), c); c = lerp(c, EM, (np.abs(y - tp - .003) < .0032)); return np.where(luar_, c, rgb("#8c7ac0")), e * 0
    def zirah_(P, N, b):
        u, v = b["uvp"].T; hw, hh = b["uk"]; dx, dy = (1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh; d = np.minimum(dx, dy + (v < .5) * .004); c = ramp(np.clip(v, 0, 1), [(0, "#2c1b30"), (.4, "#45304c"), (1, "#382541")]); gl = np.exp(-((u + .18) / .20) ** 2) * .55 + np.exp(-((u - .55) / .10) ** 2) * .22; c = lerp(c, rgb("#7d6796"), gl); c = np.where((d < .0042)[:, None], EM, c); c = lerp(c, rgb("#150d1c"), .85 * g(d - .0042, .0008))
        for cx in (-.72, .72): r = np.hypot((u - cx) * hw, (v - .42) * hh); c = np.where((r < .0036)[:, None], rgb("#d9b87a"), c); c = lerp(c, rgb("#150d1c"), .8 * g(r - .0036, .0007))
        return c
    def kote_(P, N, b):
        u, v = b["uvp"].T; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = lerp(np.tile(rgb("#2b2136"), (len(P), 1)), rgb("#5d4c72"), np.exp(-((u + .2) / .28) ** 2) * .5); c = np.where((d < .0040)[:, None], EM, c); c = lerp(c, rgb("#120c18"), .8 * g(d - .0040, .0008)); r = np.abs(u * hw) + np.abs(v - (.24 if hh > .1 else .5)) * hh * .75; c = np.where((r < .0075)[:, None], EM, c); c = np.where((r < .0038)[:, None], rgb("#3a2748"), c)
        if hh > .1: c = lerp(c, EM, .95 * g((np.abs(u) - .34 - .30 * np.abs(v - .55)) * hw, .0014) * (v > .34))
        return c
    def lutut_(P, N, b):
        u, v = b["uvp"].T; hw = np.interp(v, [0, .10, .30, .55, .80, 1.0], [.02, .30, .82, 1.0, .72, .10]) * .068; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * .15 * .8); c = ramp(v, [(0, "#3a2b46"), (.5, "#4a385a"), (.56, "#221a2c"), (1, "#1e1726")]); c = lerp(c, rgb("#6e5a86"), np.exp(-((u + .25) / .25) ** 2) * .4 * (v < .55)); c = np.where((d < .0058)[:, None], EM, c); c = lerp(c, rgb("#120c18"), .85 * g(d - .0058, .0009)); return lerp(c, rgb("#b78af0"), .9 * g(u * hw, .0020) * (v > .16) * (v < .46))
    def kering(P, N, b):
        a = np.arctan2((P[:, 0] - b["sd"] * LP) * b["sd"], P[:, 2] + .005); y = P[:, 1]; c = lerp(np.tile(rgb("#2f2539"), (len(P), 1)), rgb("#5a4a6e"), np.exp(-((a + .45) / .22) ** 2) * .5); r = .043
        for a0 in (-1.02, 1.02): c = lerp(c, EM, g((a - a0) * r, .0032) > .30); 
        c = lerp(c, EM, .9 * g(a * r, .0014) * (y < .285) * sst(y, .14, .17)); q = np.abs(a * r) * 1.5 + np.abs(y - .292); c = np.where((q < .0125)[:, None], EM, c); c = np.where((q < .0060)[:, None], rgb("#3a2b46"), c); return np.where(((y > .366) | (y < .123))[:, None], EM, c)
    def kerah_(P, N, b): x, y, z = P.T; d = b["sisi"](P) + b["ins"]; c = np.tile(rgb("#6a2b4e"), (len(P), 1)) * (1 - .25 * sst(d, .026, .040))[:, None]; s = (x * 1.2 + y) * 110; c = lerp(c, rgb("#8a4a70"), .7 * g(np.sin(s) * .004 + (d - .018) * .6 - .004 * np.sin(s * .37), .0012)); return lerp(c, rgb("#2a0f22"), .9 * g(d - .0035, .0009) * (z > -.03))
    def tabi_(P, N, b): y, z = P[:, 1], P[:, 2]; x = np.abs(P[:, 0]) - LP; t = .062 - .30 * np.clip(z - .012, 0, .05) ** 1.0 + .10 * np.clip(-z - .02, 0, .03); m = y > t; c = np.where(m[:, None], rgb("#2c2238"), rgb("#f3f1f8")); return lerp(c, EM, np.abs(y - t) < .0030)
    for n, f in dict(lengan_kanan=kanan, lengan_kiri=kiri, panel_putih=putih, panel_ungu=ungu, selubung=selubung, rok_luar=rok, kimono_depan=depan_, zirah=zirah_, kote=kote_, lutut=lutut_, suneate=kering, kerah=kerah_, tabi=tabi_).items(): cat_fungsi(n, f)
    cat_fungsi("kulit_bahu", lambda P, N, b: (lambda d, e: (d, np.clip(e + KB.contoh(P[:, 0], P[:, 1], 1) * (P[:, 2] > -.02)[:, None], 0, 1)))(*kulit_rata(KB.contoh(P[:, 0], P[:, 1])))); cat_fungsi("obi", lambda P, N, b: OK_.contoh(np.where(P[:, 2] > 0, P[:, 0], -P[:, 0]), P[:, 1])); cat_fungsi("pita", lambda P, N, b: PT.contoh(-P[:, 0], P[:, 1]))

def bentuk():
    warna(); kulit(); kepang_besar(); rambut_narumi(); hiasan_rambut(); badan(); lengan_kulit(.02, ("kiri",)); lengan_kanan(); lengan_kiri(); bawahan(); celana_kembung(); obi(); pita_punggung(); zirah(); telapak("tabi"); sandal("sandal", "pita_ungu"); tangan(); katana()

from jurus import gerak, EFEK_SENDIRI
