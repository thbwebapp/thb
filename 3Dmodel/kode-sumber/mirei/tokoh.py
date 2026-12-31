# Mirei - penari kipas berhaori daun musim gugur, dibuat dari gambar turnaround (depan, samping, belakang).
from perlengkapan import *; from muka import kulit_rata
NAMA = "Mirei"; VERSI = "1.0"
UKURAN = dict(tinggi=1.58, kepala=.90, kaki=1.06, badan=1.06, lengan=1.10, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#ff8a3c", terang="#ffe3b0", kedua="#e0482a", percik="#ffd45a", inti="#ffffff")
KULIT = "#fde6d6"

# ================================================================= haori (bentuk dulu, dipakai banyak bagian)
HAO = [(1.175, .052, .062, -.018), (1.14, .098, .088, -.016), (1.10, .128, .106, -.012), (1.04, .138, .120, -.010), (.97, .142, .126, -.010), (.90, .146, .130, -.010), (.80, .161, .146, -.009), (.70, .182, .169, -.007), (.60, .206, .192, -.006), (.47, .232, .216, -.006)]
hb = kerucut(HAO).atau(kapsul((-.105, 1.100, -.006), (.105, 1.100, -.006), .064), .05)
LGN = [(.050, 1.168), (.118, 1.166), (.161, 1.146), (.262, 1.020), (.384, .866), (.384, .866), (.276, .756), (.276, .756), (.222, .800), (.205, .850), (.192, .905), (.160, .957), (.100, .985), (.050, 1.03)]
KTG = [(.212, .880), (.250, .846), (.276, .806), (.297, .748), (.297, .748), (.287, .690), (.287, .690), (.238, .694), (.238, .694), (.222, .800)]
def lempeng_l(sd, poli, bag):
    g = poli2(halus2(poli, 2)); c0 = A(.118, 1.112); q_ = np.array(poli)
    def f(P):
        x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; s = (x - c0[0]) * ARAH["kiri"][0] + (y - c0[1]) * ARAH["kiri"][1]; t = .024 + .024 * sst(y, .71, .83) if bag else .060 - .006 * sst(s, 0, .22); rr = .014 if bag else .030; q = g(x, y) + rr; u = np.abs(z) - (t - rr); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0), q_.max(0); return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.075), (b[0] if sd > 0 else -a[0], b[1], .075))
kantong = {sd: lempeng_l(sd, KTG, True) for sd in (-1, 1)}
def lengan_h(sd): return lempeng_l(sd, LGN, False).atau(kantong[sd], .012)
def lipatan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; th = np.arctan2(x, z + .01); u = sst(-y, -.90, -.58); return u * (.0060 * np.sin(7 * th + .6) + .003 * np.sin(12 * th + 2.0)) * (np.abs(x) < .30)
hs = hb.atau(lengan_h(1), .012).atau(lengan_h(-1), .012); hsol = Bentuk(lambda P: hs(P) - lipatan(P), hs.lo - .01, hs.hi + .01)
def xk(y): return np.interp(y, [.48, .60, .75, .86, .97, 1.05, 1.12, 1.17], [.128, .118, .106, .098, .090, .080, .066, .058])
def d_buka(P): return mx(np.abs(P[..., 0]) - xk(P[..., 1]), -P[..., 2])
def bukaan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; return smin(d_buka(P), mx(np.hypot(x / 1.12, z + .012) - .066, 1.09 - y), .02)
def hem_haori(P): x, z = P[..., 0], P[..., 2]; return .506 + .010 * np.cos(6 * np.arctan2(x, z)) * .5 + .012 * sst(z, .0, .12)
CF = {}
def mulut_lengan(sd):
    a, b = A(.350, .904), A(.258, .789); c = (a + b) / 2; u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m @ ARAH["kiri"][:2] > 0 else -m; L_ = np.linalg.norm(a - b) / 2 - .0070
    def f(P): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; return mx(-(q + .002), -(p + L_ + .030), .20 - sd * P[..., 0], .0100 - kantong[sd](P))
    CF[sd] = (c, u, m, L_); return f
ml = {sd: mulut_lengan(sd) for sd in (-1, 1)}
def haori():
    luar_, dalam_ = kain_tipis("haori", hsol, [bukaan, lambda P: P[..., 1] - hem_haori(P), ml[1], ml[-1]], lambda V: w_jubah(V, lengan_h, hb, kantong=True, ketiak=.090), "haori", "dalam", rapat=2.0); buang_ketiak(dalam_)
def zp(x, y): P = np.array([[x, y, -.30]]); [P.__setitem__((0, 2), P[0, 2] + min(.02, float(hsol(P)[0])) * .8) for _ in range(60)]; return P[0, 2]
def zd(x, y):
    b = dada_(True, datar=True); P = np.array([[x, y, .30]])
    for _ in range(70): P[0, 2] -= max(-.01, min(.02, min(float(b(P)[0]) - .006, float(hsol(P)[0]) - .002 if abs(x) > xk(y) - .01 else 9))) * .8
    return P[0, 2]

# ================================================================= rambut cokelat: poni lurus, helai samping, dua kepang berpita tali
KP = {}
def jalur_kepang(sd): Q = [(.098, 1.232, -.046), (.122, 1.194, -.010), (.140, 1.150, .052), (.142, 1.090, 0), (.140, 1.030, 0), (.138, .970, 0), (.137, .910, 0), (.136, .850, 0)]; return kurva([(sd * x, y, z if z or y > 1.15 else zd(x, y) + .021) for x, y, z in Q], 61)
def tali_pilin(P, r=.0036, n=None, tutup=False): return pipa(P, r, n or len(P), 7, tutup=tutup, halus=False)
def pita_tali(p, o, atas, uk=1.0, ekor=((-.020, -.066), (.016, -.082)), r=.0036):
    """pita kupu-kupu dari tali pilin: dua lingkar, simpul, dua ekor"""
    o = nrm(o); s = nrm(np.cross(atas, o)); a = np.cross(o, s); f = lambda x, y, z=0: p + (s * x + a * y) * uk + o * z * uk; J = [elip_jaring(p + o * .004 * uk, (.0085 * uk, .0075 * uk, .0070 * uk), bingkai(o), 7, 10)]
    for q in (-1, 1): J.append(tali_pilin(kurva([f(0, 0, .003), f(q * .018, .016, .006), f(q * .040, .020, .004), f(q * .046, .004, .002), f(q * .030, -.007, .005), f(0, 0, .005)], 22), r * uk))
    for x, y in ekor: J.append(tali_pilin(kurva([f(0, 0, .002), f(x * .55, y * .45, .007), f(x, y, .003)], 11), r * uk)); J.append(elip_jaring(f(x, y, .003), (r * 1.35 * uk,) * 3, None, 5, 7))
    return gabung(*J)
def lonceng_(p, r=.0150):
    """lonceng emas: bola, pita tengah, celah"""
    return gabung(putar_jaring([(0, r), (r * .55, r * .84), (r * .93, r * .36), (r * 1.0, r * .10), (r * 1.10, r * .06), (r * 1.10, -r * .06), (r * 1.0, -r * .10), (r * .93, -r * .38), (r * .55, -r * .84), (0, -r)], p, 18), pipa(kurva([p + A(0, r * .9, 0), p + A(r * .28, r * 1.25, 0), p + A(0, r * 1.5, 0), p + A(-r * .28, r * 1.25, 0), p + A(0, r * .9, 0)], 12), r * .12, 12, 5, halus=False))
def kepang_mirei(sd):
    n = "kanan" if sd < 0 else "kiri"; P_ = jalur_kepang(sd); w = tulang_rantai(f"kepang_{n}", P_, [0, 18, 36, 60], "kepala", batas=("badan", .0, 1)); KP[sd] = w; lr = lambda p: nrm(A(sd * .30, .15, 1)); p, tg, sm, o = kepang("kepang_rambut", P_, 13, .80, .50, w, lr, akhir=43, inti=(.0205, .0115))
    jaring("tali_jingga", gabung(pita_tali(p + o * .012, o, A(0, 1, 0), .86, ((-sd * .010, -.060), (sd * .030, -.070))), putar_jaring([(.004, .010), (.0150, .009), (.0156, 0), (.0150, -.009), (.004, -.010)], p, 14, np.stack([sm, -tg, np.cross(sm, -tg)], 1))), w, "tali_jingga", garis=.0009); ujung_rambut(p, tg, sm, o, .115, w, 10, .95, int(9 + sd))
def rambut_mirei():
    rambut_dasar((26, 20, 0, -22, -46, -52)); g = np.random.default_rng(16)
    for sd in (-1, 1):
        w1 = lambda V, b=KP[sd].tulang[0]: campur(kep(V), satu(len(V), b), sst(-V[:, 1], -1.275, -1.215)); ak0 = A(sd * .098, 1.232, -.046)
        for i, az in enumerate(np.linspace(62, 177, 15)):                   # dari belahan ubun-ubun, terkumpul ke pangkal kepang
            ak = ak0 + A(*g.uniform(-.010, .010, 3)) * (1, .6, 1); q = g.uniform(-1, 1, 2); e0 = -8 if az < 150 else 6; p = bl(sd * az, e0, .008); r = p * .42 + ak * .58 + luar(p) * (.018 if az < 150 else .010); up = .0025 * (i % 2); rambut("rambut_ats", [bl(sd * (az * .35 + 8), 86, .009 + up), bl(sd * (az * .72 + 10), 70, .011 + up), bl(sd * (az * .95 + 2), 50, .011 + up), bl(sd * az, 28 + 2 * q[0], .0105 + up), p + luar(p) * up, r, ak + A(0, -.012, 0)], [.005, .015, .022, .0265, .0265, .0215, .0130], [.003, .007, .009, .011, .012, .012, .010], 22, bobot_=w1)
        for az in (112, 128, 146, 160, 174): p = bl(sd * az, 0, .001); rambut("rambut_blk", [bl(sd * az, 30, -.002), p, p * .45 + ak0 * .55 + luar(p) * .006, ak0 + A(0, -.010, .010)], [.018, .026, .024, .012], [.006, .011, .012, .008], 13, bobot_=w1)
        for (a0, a1, x, y, z, w, up) in ((36, 50, .0880, 1.236, .066, .0155, .004), (46, 60, .0985, 1.190, .054, .0165, .001), (58, 72, .1080, 1.225, .028, .0150, .003)): rambut("poni", [bl(sd * a0 * .5, 85, .0095), bl(sd * a0 * .8, 72, up + .0065), bl(sd * a0, 54, up + .0085), bl(sd * (a0 + a1) / 2, 32, up + .0100), bl(sd * a1, 10, up + .0085), (sd * (x + .008), (1.330 + y) / 2, z + .006), (sd * x, y, z)], [.004, w * .6, w * .95, w * 1.15, w * 1.12, w * .80, .0006], [.002, .006, .008, .010, .009, .007, .0006], 22, bobot_=kep)
    for a0, a1, x, y, w, up, tw in ((-30, -40, -.0660, 1.338, .0170, .004, -.006), (-19, -26, -.0440, 1.337, .0185, .001, -.004), (-8, -12, -.0190, 1.330, .0190, .004, -.003), (3, 3, .0080, 1.318, .0190, .002, .002), (14, 17, .0320, 1.334, .0185, .004, .004), (28, 38, .0620, 1.339, .0175, .001, .006)):
        zf = lambda x, y: -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .003; rambut("poni", [bl(a0 * .35, 84, .0085), bl(a0 * .65, 72, up + .0060), bl(a0 * .9, 57, up + .0085), bl(a0, 39, up + .0095), (x * .95 - tw * .5, y + .046, zf(x, y + .046) + .004 + up * .5), (x, y + .020, zf(x, y + .020) + .002), (x + tw * .5, y, zf(x, y))], [.004, w * .62, w, w * 1.18, w * 1.08, w * .58, .0005], [.002, .006, .009, .0105, .0090, .0055, .0005], 22, bobot_=kep)
    for sd in (-1, 1):                                                      # pita tali dan lonceng di sisi kepala
        c = bl(sd * 104, 14, .020); o = luar(c); jaring("tali_jingga", pita_tali(c, o, A(0, 1, 0), 1.0, (), .0040), "kepala", "tali_jingga", garis=.0009)
        for q, (dz, pj) in enumerate(((.012, .074), (-.024, .062))): t = tulang(f"lonceng_{'kanan' if sd < 0 else 'kiri'}_{q + 1}", "kepala", c + o * .006, (0, -.075, 0), 16, 2.6, 1.1, 60, tegak=False); TK.KAKU.add(t); e = c + o * .012 + A(sd * .010, -pj, dz); jaring("tali_jingga", tali_pilin(kurva([c + o * .004, c + o * .012 + A(0, -pj * .45, dz * .6), e + A(0, .014, 0)], 10), .0038), t, "tali_jingga", garis=.0009); jaring("lonceng", lonceng_(e, .0165), t, "lonceng", garis=.0010, pusat=e, jari_=.0165)

# ================================================================= obi, tali, lonceng, kartu jimat, pita punggung
OB = [(1.00, .121, .108, .013), (.955, .1235, .1115, .012), (.905, .1225, .1120, .010), (.862, .1270, .1130, .008), (.82, .134, .119, .006)]
def permukaan_obi(th, y, g=0.0): a, b, z = (interp(np.array([y]), [q[0] for q in OB], [q[i] for q in OB])[0] for i in (1, 2, 3)); return A((a + g) * sin(th), y, z + (b + g) * cos(th))
def cincin_obi(ys, gs, nt=60): th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan_obi(t, y, g) for t in th] for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); return V, pal(V - A(0, .9, 0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
WB = lambda V: w_batang(V, .84, .905)
def obi():
    jaring("obi", cincin_obi([.957, .9565, .953, .93, .908, .885, .866, .8635, .863], [-.010, .000, .003, .0035, .004, .0035, .003, .000, -.010]), WB, "obi", 60, rapat=1.7); yg = lambda t: .968 - .010 * math.exp(-(t / .20) ** 2)
    th = np.linspace(-.92, .92, 41); V = np.array([[permukaan_obi(t, yg(t) + dy, g) for t in th] for dy, g in ((.014, -.012), (.013, -.002), (.008, .0058), (-.002, .0070), (-.010, .0050), (-.013, -.006))]).reshape(-1, 3); T = kisi(6, 41); jaring("obiage", (V, pal(V - A(0, .9, 0), T), np.zeros((len(V), 2))), WB, "obiage", garis=.0013)
    y0 = .9080; ts = np.linspace(-.86, .86, 33); jaring("tali_jingga", tali_pilin(np.array([permukaan_obi(t, y0 + .004 * sin(t * 30) * 0, .0085) for t in ts]), .0052), WB, "tali_jingga", garis=.0010); c = permukaan_obi(.42, y0 + .002, .0130); o = nrm(A(sin(.42), 0, cos(.42))); jaring("tali_jingga", pita_tali(c, o, A(0, 1, 0), .82, ((-.014, -.050), (.022, -.046)), .0044), WB, "tali_jingga", garis=.0009)
    t = tulang("gantungan_obi", "pinggul", c, (0, -.12, .01), 20, 3.0, 1.1, 60, batas=("pinggul", .0, 1), tegak=False); TK.KAKU.add(t)                         # lonceng dan kartu jimat bergantung dari tali obi
    for dx, dy, r in ((-.010, -.056, .0170), (.024, -.046, .0170)): e = c + A(dx, dy, .012); jaring("tali_jingga", tali_pilin(kurva([c + o * .003, e + A(0, .018, 0)], 6), .0034), t, "tali_jingga", garis=.0008); jaring("lonceng", lonceng_(e, r), t, "lonceng", garis=.0010, pusat=e, jari_=r)
    q = c + A(.006, -.080, .014); jaring("tali_jingga", tali_pilin(kurva([c + o * .004, c + A(.004, -.040, .012), q], 9), .0030), t, "tali_jingga", garis=.0008)
    for i, (dx, dz, h, py) in enumerate(((-.010, -.002, .118, -6), (.006, .004, .104, 5))): R = rz(py) @ rx(-8); u0 = q + A(dx, -.002, dz); G = np.array([[u0 + R @ A(.0145 * u, -h * v, .0015 * sin(3 * v)) for u in (-1, 0, 1)] for v in np.linspace(0, 1, 7)]); lembar("kartu", G, .0026, t, "kartu_" + str(i), garis=.0011)
    y1 = .862; J = [elip_jaring(permukaan_obi(0, y1, .010), (.0120, .0110, .0085), None, 8, 12)]; f = lambda x, y, z=0: permukaan_obi(0, y1, .010) + A(x, y, z)                 # ikat pinggang hakama: pita cokelat di tengah
    for q in (-1, 1): J.append(helai([f(0, 0), f(q * .020, .008, .004), f(q * .044, .008, .000), f(q * .054, -.002, -.004)], [.0060, .0125, .0165, .0120], [.0060, .0085, .0075, .0030], lambda p: Z_, 10, 7, 1.0)); J.append(helai([f(0, 0, -.002), f(q * .010, -.045, .006), f(q * .020, -.090, .013), f(q * .026 - .004, -.140, .020)], [.0060, .0110, .0140, .0165], [.0040, .0042, .0036, .0028], lambda p: Z_, 13, 7, 1.0))
    jaring("ikat_hakama", gabung(*J), lambda V: w_kain(V, .81, .62, .8), "ikat_hakama", garis=.0012); th = np.linspace(0, TAU, 60, endpoint=False); jaring("ikat_hakama", pipa([permukaan_obi(a, y1, .0035) for a in th], .0105, m=8, acuan=keluar, tutup=True, halus=False, pipih=.40), WB, "ikat_hakama", garis=.0011)
    # obi di punggung melingkar di luar haori
    ts = np.linspace(-1.20, 1.20, 33)
    def titik(t, y, g): d = A(sin(t), 0, -cos(t)); c = A(0, y, -.008); lo, hi = .06, .22; [None for _ in range(0)]; f = lambda r: float(hsol((c + d * r)[None])[0]);
    def tt(t, y, g):
        d = A(sin(t), 0, -cos(t)); c = A(0, y, -.008); lo, hi = .05, .24
        for _ in range(22): md = (lo + hi) / 2; lo, hi = (md, hi) if f_blk((c + d * md)[None])[0] < 0 else (lo, md)
        return c + d * (lo + g)
    f_blk = Bentuk(lambda P: hb(P) - lipatan(P), hb.lo, hb.hi); V = np.array([[tt(t, y, g - .012 * float(sst(abs(t), 1.02, 1.20))) for t in ts] for y, g in ((.957, -.006), (.955, .0035), (.930, .0050), (.908, .0054), (.886, .0050), (.866, .0035), (.864, -.006))]).reshape(-1, 3); T = kisi(7, 33); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if (f * V[T[:, 0]] * [1, 0, 1]).sum() > 0 else T[:, ::-1]; jaring("obi_belakang", (V, T, np.zeros((len(V), 2))), WB, "obi_belakang", rapat=1.6)
    # pita obi besar di punggung
    o = tt(0, .912, .010); jaring("simpul_obi", padat_kotak(o + A(0, .0, -.012), (.030, .034, .014)), WB, "obi_pita", garis=.0014)
    for q in (-1, 1):
        a = lambda x, y, z: o + A(q * x, y, -z); jaring("pita_obi", helai([a(.010, .004, .012), a(.046, .014, .030), a(.094, .022, .030), a(.134, .020, .008)], [.020, .040, .056, .060], [.012, .022, .018, .006], lambda p: A(0, .1, -1), 14, 11, .9), WB, "obi_pita", garis=.0018); jaring("pita_obi", helai([a(.010, -.014, .008), a(.036, -.050, .022), a(.066, -.092, .022)], [.016, .028, .038], [.008, .010, .006], lambda p: A(0, 0, -1), 9, 9, 1.0), WB, "obi_pita", garis=.0018)
def padat_kotak(c, u): V, T, N = sdf(kotak(c, u, .010), .0045, 500); return V, T, np.zeros((len(V), 2))
def tali_haori():
    """tali emas penyatu haori: simpul semanggi dan rumbai di tiap sisi"""
    e = {}; W = BADAN_
    for sd in (-1, 1):
        y = 1.072; x = xk(y) + .017; p = A(sd * x, y, zd(x, y) + .010); e[sd] = p; J = [elip_jaring(p, (.0060, .0060, .0050), None, 6, 9)]
        for i in range(4): b = i * TAU / 4 + TAU / 8; d = A(cos(b), sin(b), 0); s_ = A(-sin(b), cos(b), 0); J.append(tali_pilin(kurva([p, p + d * .012 + s_ * .009, p + d * .0225, p + d * .012 - s_ * .009, p], 14), .0030))
        jaring("tali_emas", gabung(*J), W, "tali_emas", garis=.0009); t = tulang(f"rumbai_haori_{'kanan' if sd < 0 else 'kiri'}", "badan", p, (0, -.10, .004), 22, 3.0, 1.0, 50, batas=("badan", .0, 1), tegak=False); k = p + A(0, -.036, .004); jaring("tali_emas", tali_pilin(kurva([p, p + A(0, -.018, .004), k], 7), .0034), t, "tali_emas", garis=.0008); jaring("rumbai", putar_jaring([(0, .002), (.0072, .000), (.0088, -.010), (.0070, -.018), (.0095, -.030), (.0135, -.078), (0, -.076)], k, 14), t, "rumbai", 55, garis=.0010, atas=k[1])
    m = (e[-1] + e[1]) / 2; m = A(0, m[1] - .030, 0); f = lambda x: 0; zt = float(cari_luar(dada_(True, datar=True), A(0, m[1], 0), Z_)) + .010; P_ = kurva([e[-1], A(-.045, 1.050, zt + .001), A(0, 1.042, zt + .004), A(.045, 1.050, zt + .001), e[1]], 32); jaring("tali_emas", tali_pilin(P_, .0046), W, "tali_emas", garis=.0010)
BADAN_ = lambda V: satu(len(V), "badan")

# ================================================================= hakama panjang, kaki, geta
PR_ = [(.90, .118, .102, .009), (.84, .129, .113, .007), (.76, .148, .132, .004), (.68, .163, .147, .002), (.60, .176, .160, .001), (.50, .188, .172, 0), (.35, .212, .194, 0), (.18, .240, .220, 0)]; PB_ = PR_; NL = 14; HEM = .196
def hakama():
    def lp(th, y, v): u = (th / TAU * NL + .5) % 1; return .0135 * (.20 + .80 * v) * np.where(u < .86, u / .86 - .5, .5 - (u - .86) / .14)
    V, T, N, U = tabung_kain(.872, lambda t: HEM - .006 * cos(t), PR_, .0042, NL * 8, 17, lp, 50); bagian("hakama", V, T, N, w_kain_panjang(V, .80, .60), "hakama", uv2=U, rapat=1.25)
def kaki_mirei():
    kaki("kaus_putih", y_bawah=.11, warna_pinggul="hakama_dalam"); telapak("tabi"); sandal("geta", "tali_jingga")
    for n, sd in SISI:
        x = sd * LP; f = bentuk_kaki(sd).tebal(.0015); pus = lambda p, x=x: nrm(A(p[0] - x, 0, p[2])); w = lambda V, sd=sd: w_kaki(V, sd); q0 = A(x + sd * cari_luar(f, A(x, .120, -.003), A(sd, 0, 0)), .120, -.003) + A(sd * .006, 0, 0); jaring("tali_jingga", gabung(pipa(keliling(f, .120, .0028, 24, (x, -.004)), .0040, m=7, acuan=pus, tutup=True), pita_tali(q0, A(sd, 0, .25), A(0, 1, 0), .48, ((-.018, -.046), (.024, -.052)), .0050)), w, "tali_jingga", garis=.0009)

def lengan_bawah():
    for n, sd in SISI:
        b, d, o, z = SENDI[n][0], ARAH[n], NORM[n], A(0, 0, 1); w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.08, .18, .24, .30, .37, .385], [.0420, .0385, .0380, .0340, .0280, .0282])); jaring("lengan_dalam", putar_jaring([(pr(s) - (.008 if k in (0, 7) else 0), s) for k, s in enumerate((.085, .10, .16, .21, .26, .32, .383, .384))], b, 22, arah(d)), w, "pelindung_dalam", 40, garis=.0012)
        def f(u, v, b=b, d=d, o=o): s = .232 + .136 * v; a = u * (1.18 - .10 * v); q = o * cos(a) + z * sin(a); return b + d * s + q * (pr(s) + .0040 + .0040 * (1 - v) ** 3), q
        papan("pelindung", f, 13, 8, .0040, w, "pelindung", uk=(.045, .136))
        def g(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (-.004 + .046 * v); a = u * (1.05 - .55 * v ** 2); q = o * cos(a) + z * sin(a); return p + o * -.004 + q * (.0268 - .004 * v) + z * .010 * sin(a), q
        papan("pelindung_tangan", g, 13, 7, .0034, f"tangan_{n}", "pelindung", uk=(.028, .046), garis=.0011)
        c = b + d * .352 + (o * .92 + z * .38) * (pr(.352) + .0110); jaring("tali_jingga", gabung(pita_tali(c, o * .92 + z * .38, nrm(-d * .4 + o * .3 + A(0, 1, 0)), .46, ((-.030, -.030), (.030, -.030)), .0052), *[pipa([b + d * s + (o * cos(t) + z * sin(t)) * (pr(s) + .0072) for t in np.linspace(0, TAU, 24, endpoint=False)], .0036, m=7, acuan=lambda p, d=d: d, tutup=True) for s in (.350, .356)]), w, "tali_jingga", garis=.0009)
        for s in ():  jaring("gelang", pipa([b + d * s + (o * cos(t) + z * sin(t)) * (pr(s) + .0072) for t in np.linspace(0, TAU, 24, endpoint=False)], .0044, m=7, acuan=lambda p, d=d: d, tutup=True), w, "tali_kaki", garis=.0010)

# ================================================================= kipas lipat hitam di tangan kiri
R_KP, BUKA_KP, MIR = .205, 66, 78                                         # jari-jari, setengah bukaan, kemiringan di telapak
def kipas():
    """sumbu +Y = tengah kipas, bidang XY, muka ke +Z; pangkal sedikit di belakang genggaman"""
    from gerak_alat import rangka_lokal; Rt, ct = rangka_lokal("kiri", MIR); ct = ct + SENDI["kiri"][2]; t = tulang("kipas", "tangan_kiri", ct); TK.KAKU.add(t); po = A(0, -.022, 0); D = lambda V: V @ Rt.T + ct; n = 24; a = np.radians(np.linspace(-BUKA_KP, BUKA_KP, n * 2 + 1)); G = []
    for r in np.linspace(R_KP * .42, R_KP, 7): G.append([D(po + A(sin(b) * r, cos(b) * r, (.0030 if i % 2 else -.0030) * r / R_KP)) for i, b in enumerate(a)])
    G = np.array(G); nk = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ Rt[:, 2]; lembar("kipas_kertas", G if nk > 0 else G[:, ::-1], .0016, t, "kipas_kertas", 40, garis=.0012, balik=nk <= 0)
    J = [helai([D(po), D(po + A(sin(b), cos(b), 0) * R_KP * .45 + Z_ * 0), D(po + A(sin(b), cos(b), 0) * R_KP * k)], [.0032, .0042, .0034], [.0014] * 3, lambda p: Rt[:, 2], 7, 5, 1.0) for i, b in enumerate(np.radians(np.linspace(-BUKA_KP, BUKA_KP, 11))) for k in (.62,)]; jaring("rusuk", gabung(*J), t, "rusuk", garis=.0007)
    J = [helai([D(po + Rt.T @ Rt @ A(0, 0, z)), D(po + A(sin(b), cos(b), 0) * R_KP * .5 + A(0, 0, z)), D(po + A(sin(b), cos(b), 0) * (R_KP + .002) + A(0, 0, z))], [.0046, .0062, .0070], [.0022] * 3, lambda p: Rt[:, 2], 9, 5, 1.0) for b, z in ((math.radians(-BUKA_KP), .0034), (math.radians(BUKA_KP), -.0034))]; jaring("rusuk", gabung(*J, elip_jaring(D(po), (.0052, .0052, .0062), Rt, 6, 9)), t, "rusuk", garis=.0009)
    p = D(po + A(0, -.004, 0)); u = tulang("rumbai_kipas", t, p, (0, -.09, 0), 18, 2.8, 1.1, 100, tegak=False); k = p + A(0, -.032, 0); jaring("tali_jingga", tali_pilin(kurva([p, p + A(.004, -.016, .002), k], 7), .0026), u, "tali_jingga", garis=.0007); jaring("rumbai_jingga", putar_jaring([(0, .003), (.0062, .001), (.0078, -.008), (.0060, -.014), (.0105, -.054), (0, -.052)], k, 13), u, "rumbai_jingga", 55, garis=.0009, atas=k[1])
def tutupi():
    """baju dalam di bawah haori: segitiga yang tertutup dibuang, sisanya sedikit masuk"""
    for b in TK.B:
        if b["nama"] in ("kimono_atas", "obi", "kerah_kanan", "kerah_kiri"):
            c = b["V"][b["T"]].mean(1); bk = bukaan(c); mg = np.where(c[:, 2] > .0, .010 + (.030 if b["nama"] == "kimono_atas" else .020) * sst(c[:, 2], .030, .070), .002); buang(b, (hsol(c) < .004) & (bk > mg) & (c[:, 1] > .84)); d = hsol(b["V"]); t = np.clip(d + .022, 0, .020) * sst(bukaan(b["V"]), -.006, .008) * (b["V"][:, 1] > .84); b["V"] = b["V"] - b["N"] * t[:, None]
        if b["nama"] in ("kulit", "kulit_blk"): c = b["V"][b["T"]].mean(1); buang(b, (c[:, 1] < 1.140) & ((np.abs(c[:, 0]) > .050) | (c[:, 2] < .0)))                    # kulit bahu di bawah baju
        if b["nama"] == "kimono_atas": c = b["V"][b["T"]].mean(1); buang(b, ((c[:, 2] < .0) & (c[:, 1] < 1.140) & (c[:, 1] > .84)) | (np.abs(c[:, 0]) > xk(c[:, 1]) + .045))                    # punggung kimono tidak pernah terlihat
        if b["nama"] == "haori_dalam": c = b["V"][b["T"]].mean(1); buang(b, (c[:, 2] < .030) & (np.abs(c[:, 0]) < .215) & (c[:, 1] > .88) & (c[:, 1] < 1.140))                    # lapisan dalam punggung atas: bisa menembus saat lengan diangkat
        if b["nama"] == "hakama": c = b["V"][b["T"]].mean(1); buang(b, (hsol(c) < -.012) & (bukaan(c) > .035) & (c[:, 1] > .64))

# ================================================================= warna
def warna():
    import lukisan as L
    lukis.acak(53); wajah(kulit=KULIT, iris="#b9812c", iris_bawah="#f3d27e", mata="lebar", bentuk="bulat", pola="cincin", sorot="ganda", alis="#5b3a30", alis_gaya="lembut", alis_miring=-.06, hidung="bulat", mulut="senyum", rona_pipi=.42, rona_gaya="lembut", garis_mata="#3a221c")
    warna_rambut("#6b4336", ujung="#59352b", y_ujung=1.05, lembut=.10, kilau="#b98a72", y_bawah=.80, sorot="#80543f")
    cat_polos(juban="#f8f2ea", dalam="#e9dfcf", obiage="#c09546", tali_emas="#bd9c58", rusuk="#2b2523", ikat_hakama="#5a3a32", hakama_dalam="#3a2420", kaus_putih="#e6e0e4", geta="#8d6f52", pelindung_dalam="#3a332a")
    bahan("kilap", "lonceng"); rona_tegak("dalam", .50, .92, 1.1, 1.05); rona_tegak("kaus_putih", .12, .95, .30, .92)
    g = garis_tipis; HB, HD, HS, KM, KR, HK, KI = L.haori_belakang(), L.haori_depan(), L.haori_samping(), L.kimono(), L.kerah(), L.hakama(), L.kipas(); CK = rgb("#4e2014")
    def haori_(P, N, b): x, y, z = P.T; dp = sst(N[:, 2], -.30, .30); c = lerp(HB.contoh(-x, y), HD.contoh(x, y), dp); c = lerp(HS.contoh(z, y), c, sst(np.abs(N[:, 2]), .34, .50)); d = d_buka(P); m = (z > 0) & (np.abs(x) < .24) & (y < 1.13); c = lerp(c, ramp(np.clip((y - .5) / .65, 0, 1), [(0, "#a8432a"), (.5, "#c8672f"), (1, "#d98f49")]), .55 * (d < .030) * m); c = lerp(c, CK, .75 * g(d - .030, .0011) * m); h = y - hem_haori(P); c = lerp(c, CK, .45 * g(h - .012, .0010) * (np.abs(x) < .25)); lk = np.hypot(x / 1.12, z + .012) - .066; return lerp(c, CK, .6 * g(lk - .024, .0010) * (y > 1.10) * (z < .03))
    def kimono_(P, N, b): x, y, z = P.T; c = KM.contoh(x, y) * np.where(z > 0, 1, .93)[:, None]; return lerp(c, rgb("#a0785c"), .7 * g((y - .97) - (x + .010) * 1.75, .0011) * (z > .02) * (y < 1.12))
    def kerah_(P, N, b): x, y, z = P.T; d = b["sisi"](P) + b["ins"]; c = KR.contoh(x, y); m = ((d < .0085) & (z > -.03)) | ((z <= -.03) & (y > tinggi_kerah(P, 1.170) - .010)); c = np.where(m[:, None], rgb("#b9502c"), c); c = lerp(c, rgb("#7a3a22"), .85 * g(d - .0085, .0009) * (z > -.03)); return lerp(c, rgb("#b9502c"), .9 * np.clip(1.5 - np.abs(d - .0335) / .0012, 0, 1) * (z > .0))
    CC, CT = rgb("#50372a"), rgb("#86683f")
    def catur(u, v, P): k = (np.floor(u) + np.floor(v)) % 2; c = np.where((k < .5)[:, None], CC, CT); r = np.sin(P[:, 0] * 900 + 3 * np.sin(P[:, 1] * 700)) * np.sin(P[:, 1] * 1100 + 2 * np.sin(P[:, 0] * 500)); c = c * (1 + .06 * np.sign(r) * (np.abs(r) > .55))[:, None]; e = np.minimum(np.abs(u - np.round(u)), np.abs(v - np.round(v))) * .0125; return lerp(c, rgb("#33221a"), .5 * g(e, .0007))
    def obi_(P, N, b, blk=False): x, y, z = P.T; th = np.arctan2(x, z - .010) if not blk else np.arctan2(x, -z); return lerp(catur(th * .124 / .0125, (y - .8630) / .0125, P), rgb("#3a261c"), .8 * g(np.minimum(np.abs(y - .8655), np.abs(y - .9545)), .0011))
    def pita_(P, N, b): x, y, z = P.T; q = np.abs(x); return catur((q * .97 + (y - .91) * .12 * np.sign(x)) / .0135 + .5, (y - .912 - .10 * q * (y - .912) / .05) / .0135 + .5, P) * (1 - .18 * np.clip(np.sin((y - .912) * 150 / (1 + 12 * q)), 0, 1) * sst(-q, -.05, -.02))[:, None]
    def hakama_(P, N, b):
        v = b["uvp"][:, 1]; Y = [p[0] for p in PR_][::-1]; ra, rb_, zc = (np.interp(P[:, 1], Y, [p[i] for p in PR_][::-1]) for i in (1, 2, 3)); a = np.arctan2(P[:, 0] / ra, (P[:, 2] - zc) / rb_); l = (a / TAU % 1 * NL + .5) % 1; c = HK.contoh(a * .20, P[:, 1]); c = c * (1.04 - .36 * (l > .86) + .10 * sst(l, .45, .80) * (l <= .86) - .16 * (1 - sst(l, .0, .22)) * (l <= .86))[:, None]; c = np.where((v > 1.5)[:, None], rgb("#33201b"), c); return lerp(c, rgb("#2c1a15"), .7 * g((v - .982) * .67, .0012) * (v < 1.5))
    def pel_(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); q = np.sin(X_ * 520 + 2.2 * np.sin(Y_ * 260)) * np.sin(Y_ * 430 + 2.0 * np.sin(X_ * 330)); c = lerp(np.tile(rgb("#4a4232"), (len(P), 1)), rgb("#8a7548"), .75 * sst(np.abs(q), .30, .55)); t = hh < .1; ed = np.where(t, np.minimum((1 - np.abs(u)) * hw, (1 - v) * hh), d); c = np.where((ed < .0036)[:, None], rgb("#a98a4c"), c); return lerp(c, rgb("#2c251b"), .8 * g(ed - .0036, .0008))
    def pilin(P, N, b): k = np.sin((P[:, 0] * 1.1 + P[:, 1] * 1.7 + P[:, 2] * .9) * 620); return lerp(np.tile(rgb("#cd6a2c"), (len(P), 1)), rgb("#8e3f19"), .75 * sst(k, .35, .80)) * (1 + .10 * N[:, 1])[:, None]
    def lonc(P, N, b): q = (P - b["pusat"]) / b["jari_"]; c = ramp(np.clip(.5 + .5 * (N @ nrm(A(-.35, .75, .55))), 0, 1), [(0, "#5f4a1c"), (.35, "#8f7430"), (.62, "#b89a48"), (.84, "#dcc87a"), (1, "#f0e3a6")]); c = lerp(c, rgb("#4a3812"), .85 * g(np.abs(np.abs(q[:, 1]) - .12), .035)); m = (q[:, 1] < -.18) & (np.abs(q[:, 0]) < .10) & (q[:, 1] > -.95); m2 = np.hypot(q[:, 0], q[:, 1] + .36) < .20; return np.where(((m | m2) & (np.abs(q[:, 2]) > .1))[:, None], rgb("#2c2009"), c)
    def rum(P, N, b, D=("#d9c08a", "#c6a869", "#a98a4c")): t = np.clip((b["atas"] - P[:, 1]) / .074, 0, 1); a = np.arctan2(N[:, 0], N[:, 2]); return ramp(t, [(0, D[0]), (.45, D[1]), (1, D[2])]) * (.90 + .16 * np.cos(11 * a))[:, None]
    def kartu(benih):
        def f(P, N, b): u, v = b["uvp"].T; v = v % 2; x, y = (u - .5), v; c = np.tile(rgb("#efe4d0"), (len(P), 1)); k = np.sin(x * 34 + benih) * np.sin(y * 46 + 2 * np.sin(x * 15 + benih)); t = sst(np.abs(k), .62, .74) * (np.abs(x) < .34) * (y > .16) * (y < .92); c = lerp(c, rgb("#b0503a"), .85 * t); c = lerp(c, rgb("#8a6a4a"), .8 * g(np.hypot(x * .029, (y - .06) * .11) - .0035, .0008)); return lerp(c, rgb("#b0503a"), .7 * g(np.minimum(.5 - np.abs(x), np.minimum(y, 1 - y) * 3.6) - .07, .018))
        return f
    def kipas_(P, N, b): u, v = b["uvp"].T; blk = v > 1.5; v = v % 2; u = 1 - u if b["balik"] else u; a = (u - .5) * 2 * math.radians(BUKA_KP); r = R_KP * (.42 + .58 * v); c = KI.contoh(r * np.sin(a) * np.where(blk, -1, 1), r * np.cos(a) * 1.10); f = (u * 48) % 2; c = c * np.where(f < 1, 1.10, .82)[:, None]; return lerp(c, rgb("#b08d45"), .9 * np.clip(g(v - .035, .014) + g(v - .965, .014), 0, 1))
    def tabi_(P, N, b): y, z = P[:, 1], P[:, 2]; x = (np.abs(P[:, 0]) - LP); return lerp(np.tile(rgb("#ece7ea"), (len(P), 1)), rgb("#a8a0a8"), .8 * g(x + .0125, .0011) * (z > .066) * (y < .056))
    def geta_(P, N, b): c = np.tile(rgb("#947557"), (len(P), 1)) * (1 + .10 * np.sin(P[:, 0] * 420 + 3 * np.sin(P[:, 2] * 24)))[:, None]; return lerp(c, rgb("#5e4530"), .7 * sst(-P[:, 1], -.018, -.010))
    TK.POLOS.pop("geta")
    for n, f in dict(haori=haori_, kimono_atas=kimono_, kerah=kerah_, obi=obi_, obi_belakang=lambda P, N, b: obi_(P, N, b, True) * .72, obi_pita=pita_, hakama=hakama_, pelindung=pel_, tali_jingga=pilin, lonceng=lonc, rumbai=rum, rumbai_jingga=lambda P, N, b: rum(P, N, b, ("#d9863f", "#c4662c", "#a04a22")), kartu_0=kartu(1.0), kartu_1=kartu(2.6), kipas_kertas=kipas_, tabi=tabi_, geta=geta_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); [kepang_mirei(sd) for sd in (-1, 1)]; rambut_mirei(); kimono("kimono_atas", "kerah", "juban", lengan=(.03, .03)); lengan_bawah(); hakama(); haori(); obi(); tali_haori(); kaki_mirei(); tangan(); kipas(); tutupi()

from jurus import gerak, EFEK_SENDIRI
