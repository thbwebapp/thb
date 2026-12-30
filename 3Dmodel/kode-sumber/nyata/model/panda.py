"""Panda raksasa: tubuh gempal putih gading, kaki dan sabuk bahu hitam, kepala lebar berpipi bulat, bercak mata miring, telinga bundar, cakar.
Klip: Diam, Jalan, Makan Bambu (duduk memegang batang bambu berdaun; bambu hanya tampak pada klip ini)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reptil import *
h = Mamalia('Panda'); h.sigma = .024
D = [(.140, .500, .275), (.170, .345, .190), (.158, .105, .240), (.155, .034, .312), (.155, .015, .368)]; B = [(.115, .490, -.365), (.180, .325, -.245), (.162, .098, -.395), (.158, .034, -.290), (.158, .015, -.225)]
h.rangka_std((.500, -.37), (.535, -.12), (.540, .13), [(.575, .285), (.625, .395)], (.665, .495), (.625, .575), [(.520, -.590), (.475, -.625), (.435, -.632)], (.125, .620, .225), D, B, (.112, .800, .540))
h.tulang('bambu', None, (0, 1.6, 0))
M = Medan(); h.tubuh(M, [((.490, -.42), .190, .195, .195), ((.495, -.28), .232, .232, .235, 2.1), ((.496, -.06), .252, .240, .258, 2.1), ((.512, .12), .232, .246, .240), ((.545, .25), .188, .222, .202)], [((.565, .22), .165, .175, .175), ((.620, .37), .148, .152, .158), ((.655, .48), .140, .130, .135), ((.665, .53), .130, .120, .118)],
    [((.128, .530, .250), .088, .140, .130), ((.158, .440, .218), .094, .104, .112), ((.170, .345, .194), .084, .088, .094), ((.165, .240, .205), .074, .074, .074), ((.160, .155, .228), .068, .066, .062), ((.157, .100, .254), .067, .058, .053), ((.155, .062, .288), .067, .045, .043), ((.155, .046, .312), .066, .039, .037)],
    [((.110, .490, -.385), .105, .170, .160), ((.158, .405, -.330), .108, .138, .132), ((.178, .315, -.295), .094, .106, .102), ((.170, .225, -.335), .078, .082, .080), ((.163, .148, -.375), .068, .068, .068), ((.160, .090, -.370), .066, .055, .058), ((.158, .058, -.332), .066, .043, .042), ((.158, .046, -.296), .065, .037, .036)],
    k_badan=.035, k_leher=.07, k_kaki=.055, bulat=(.150, .120), otot=[((.120, .585, .225), (.075, .130, .100), (.30, 0, .10), .07, 'bahu_%s')], lebar_sendi=.40); M.tambah(elips((0, .490, -.385), (.226, .222, .212)), .06, h.tb)
h.tapak(M, 'd', .138, .078, tinggi=.062, k=.013, n=5, cakar=(.030, .0066), warna_cakar='#4a4038'); h.tapak(M, 'b', .130, .074, tinggi=.060, k=.013, n=5, cakar=(.023, .0058), warna_cakar='#4a4038')
Z = -.030
A = Moncong(h, M, [((.676, .490), .122, .112, .108), ((.690, .555), .152, .130, .122), ((.684, .620), .146, .116, .104), ((.660, .690 + Z * .3), .104, .078, .064, 2.2), ((.640, .765 + Z), .066, .048, .041, 2.3), ((.632, .815 + Z), .056, .040, .034, 2.3)], [((.608, .590), .078, .034, .052), ((.590, .690 + Z * .5), .058, .021, .038), ((.582, .760 + Z), .045, .016, .029), ((.580, .804 + Z), .036, .013, .024)], .34, .038, bulat=(.05, .022), bulat_b=(.030, .018),
    bibir_a=[(.027, .604, .812 + Z), (.039, .597, .780 + Z), (.046, .596, .740 + Z), (.054, .601, .700 + Z), (.062, .612, .668 + Z)], ra=(.0165, .0170, .0160, .0145, .012), bibir_b=[(.020, .587, .780 + Z), (.031, .587, .745 + Z), (.042, .592, .705 + Z), (.052, .602, .672 + Z)], rb=.0100, rongga_a=((0, .599, .745 + Z), (.032, .014, .066)), rongga_b=((0, .598, .728 + Z), (.028, .012, .062)), rapat=.14)
dua(lambda sg: (M.tambah(elips((sg * .100, .640, .580), (.062, .078, .078)), .035, 'kepala'), M.tambah(elips((sg * .052, .735, .660), (.030, .020, .030), rotx(.35)), .024, 'kepala')))
A.hidung(M, (0, .648, .826 + Z), (.027, .018, .019), (.0118, .643, .842 + Z), (.0064, .0044, .0066)); XE, YE = .0600, .6900; ZE = depan_kulit(M, XE, YE, .5, .95) - .0085; print('mata z', round(ZE, 4)); A.soket(M, (XE + .003, YE, ZE + .0075), (.0125, .0100, .0120), roty(.45), .005); M.kurang(kapsul((0, .627, .848 + Z), (0, .602, .840 + Z), .0016), .003)
putih, htm = lin('#ece5d6'), lin('#161413')
def ruas(P, a, b, r0, r1): a, b = np.asarray(a, float), np.asarray(b, float); e = b - a; t = np.clip((P - a) @ e / (e @ e), 0, 1); return np.linalg.norm(P - a - t[:, None] * e, axis=1) - (r0 + (r1 - r0) * t)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v, f = fbm(P / .09, 3, 4), fbm(P / .022, 3, 9); Q = np.column_stack([np.abs(x), y, z]); w = np.tile(putih, (n, 1)) * (1 + .05 * v)[:, None]; ktr = np.clip(.40 + .8 * v, 0, 1) * ss((.46 - y) / .16) * (np.abs(z) < .5); w = campur(w, lin('#c7b08a'), .45 * ktr); g = .010 * f + .012 * v
    sb = np.abs(z - (.245 - .10 * np.clip(y - .45, 0, .4))) - (.098 - .085 * np.clip(y - .52, 0, .3)); sb = np.maximum(sb, .22 - y)                                          # sabuk hitam lewat bahu
    dp = np.minimum(ruas(Q, (.150, .46, .235), (.172, .33, .195), .125, .115), ruas(Q, (.172, .33, .195), (.155, 0, .30), .115, .14)); dp = np.maximum(dp, y - .56); bl = np.minimum(ruas(Q, (.170, .380, -.330), (.178, .30, -.295), .120, .125), ruas(Q, (.178, .30, -.295), (.158, 0, -.31), .125, .17)); bl = np.maximum(bl, .045 - Q[:, 0])
    d = np.minimum(np.minimum(np.minimum(sb, dp), bl), y - .215) + g; m = ss(.5 - d / .016)
    pt = (z > .56) & (y > .55); s, c = np.sin(.62), np.cos(.62); a, b = Q[:, 0] - .0700, y - .6800; u_, v_ = a * c + b * s * 1., -a * s + b * c; u_, v_ = a * s - b * c, a * c + b * s; e = np.hypot(u_ / (.0480 + .006 * np.sign(u_)), v_ / (.0300 + .0055 * np.clip(u_ / .04, -1, 1))) - 1 + .10 * f; m = np.maximum(m, np.where(pt, ss(.5 - e / .20), 0))
    w = campur(w, htm * (1 + .20 * v)[:, None], m); mc = ss((z - (.735 + Z)) / .05) * (y > .5) * (1 - m); w = campur(w, lin('#d8ccb8'), mc * .5)
    bt = ss((-N[:, 1] - .72) / .15) * (y < .022); w = campur(w, lin('#4a3c36'), bt); return A.cat(P, N, dict(warna=w, kasar=np.full(n, .86), bulu=(1 - bt) * (.40 + .60 * m)), hidung='#151211', dalam='#8a4346', bibir='#2a1c18')
cat, tg = kat_bulu(warna, sk=.0026, kontras=.42, kaki=lambda P: ss((.42 - P[:, 1]) / .08), panjang=17, relief=.0009, bercak=.06); h.kulit(M, .0068, 16500, cat, tg, halus_bobot=10, fokus=[((0, .65, .68), .27, 2.0)], sisa=.004)
pasang_telinga(h, (.098, .782, .535), (.62, 1, -.10), .076, [(0, .062), (.3, .088), (.62, .087), (.86, .060), (1, .020)], [(0, 3.2), (.35, 2.2), (1, 1.2)], (.28, .0, 1), .013, '#171514', '#2b2523', lentik=.05, sk=.0032)
h.mata((XE, YE, ZE), .0135, (.42, .04, .91), iris='#3a2212', kelopak='#151312', tutup=.40, bawah=.28, sklera='#1d130d', besar_iris=1.2)
BG = Bahan('gigi', '#efe8d8', .28, 0.)
def gigi_terang(letak, tulang, warna):
    """Gigi memakai bahan sendiri supaya tidak ikut menggelap oleh bayangan rongga mulut yang tertutup."""
    for p, d, r in letak:
        p, d = np.asarray(p, float), np.asarray(d, float); j = duri([p - d * .25, p + d * .45, p + d + np.array([0, 0, -.10 * np.linalg.norm(d)])], r, r * .10, 8, 3, elips=(.8, 1))
        for x in ([j, cermin(j)] if p[0] > 1e-6 else [j]): q = Jala(x.V, x.F, x.N, BG); q.tulang = tulang; h.b.bening.append(q)
h.gigi = gigi_terang
A.gigi(((.0240, .603, .792 + Z), .022, .0050), [((x, .608, .798 + Z), .006, .0030) for x in (.004, .012)], [((.038, .600, z + Z), .010, .0058) for z in (.765, .742, .718)], ((.0180, .586, .778 + Z), .018, .0045), [((x, .585, .788 + Z), .008, .0030) for x in (.004, .011)], [((.032, .589, z + Z), .009, .0054) for z in (.755, .732, .708)])
A.lidah([((.590, .650), .022, .007, .008), ((.594, .710), .025, .007, .008), ((.592, .752), .020, .006, .007)], bulat=(.008, .010))
e = lorong([((.530, -.560), .066, .050), ((.488, -.612), .056, .042), ((.444, -.628), .040, .030)], (.02, .026)); ec, eg = kat_bulu(lambda P, N, px, info: np.tile(putih, (len(P), 1)), sk=.0032, badan=1, kontras=.3); h.lentur(dari_medan(Medan().tambah(e), .010, 420), ec, h.ne, (0, .395, -.635), tinggi=eg)
# ---------------------------------------------------------------- bambu berdaun (batang sepanjang +y lokal, titik gigit di y = 1.6)
Y0 = 1.6; yb = np.linspace(-.055, .500, 40); RB = lambda y: (.0130 - .0085 * np.clip((y + .05) / .55, 0, 1)) * (1 + .13 * np.exp(-(((y + .03) % .105 - .0525) / .006) ** 2)); hj = lambda P, N, px, info: (lambda k, v: dict(warna=np.clip(np.tile(lin('#7f9f3a'), (len(P), 1)) * (1 + .14 * v)[:, None] * (1 - .45 * np.exp(-(k / .0022) ** 2))[:, None] + .10 * np.exp(-((k - .006) / .004) ** 2)[:, None], 0, 1), kasar=np.full(len(P), .42), logam=np.zeros(len(P))))((P[:, 1] - Y0 + .03) % .105 - .0525, fbm(P / np.array([.004, .05, .004]), 3, 3))
h.keras(sapu(np.stack([0 * yb, Y0 + yb, 0 * yb], 1), lingkaran(1., 14), skala=RB(yb), tajam=60), hj, 'bambu', kepadatan=1.2, bayang=False); h.keras([sapu([(0, Y0 - .054, 0), (0, Y0 - .0575, 0)], lingkaran(.0112, 14))], polos('#e6e2b0', .8), 'bambu', kepadatan=.8, bayang=False)
rg = np.random.default_rng(5); T_, Ar, Lp, Lw = [], [], [], []
for i, y in enumerate((.1275, .2325, .2325, .3375, .3375, .4425, .4425, .50)):
    a = i * 2.35 + .4; o = np.array([np.cos(a), 0, np.sin(a)]); L = .105 if y < .48 else .02; p0 = np.array([0, Y0 + y, 0]); p1 = p0 + (o * .85 + (0, .55, 0)) * L; h.keras(sapu(haluskan_jalur([p0, lerp(p0, p1, .5) + o * .006, p1], 4), lingkaran(1., 7), skala=np.linspace(.0032, .0016, 9)), hj, 'bambu', kepadatan=.7, bayang=False)
    for k in range(5): q = lerp(p0, p1, .45 + .55 * k / 4.); b = a + (-1) ** k * (.95 - .16 * k); d = np.array([np.cos(b), .25 + .10 * k, np.sin(b)]); T_.append(q); Ar.append(d); Lp.append(.115 + .02 * rg.uniform(-1, 1)); Lw.append(.0190)
j = jumbai(T_, Ar, np.array(Lp), np.array(Lw), '#5f9a35', tebal=.05, n=6, lengkung=.42, seed=4, acak=.22, ujung=.05, warna2='#8cbf4a', bahan=bahan_serat('daun', 9, 6, .55, .35), atas=np.tile((0, 1., .2), (len(T_), 1)), profil=([0, .10, .35, .70, 1], [.25, .75, 1., .70, .05]), gelap_pangkal=.85); j.tulang = 'bambu'; h.b.bening.append(j)
h.rakit(1536, 1024)
# ---------------------------------------------------------------- gerak
def tanpa(f): return lambda t: (lambda W: {**W, 'bambu': np.diag([1e-3, 1e-3, 1e-3, 1.]) + np.array([[0, 0, 0, 0], [0, 0, 0, .5], [0, 0, 0, 0], [0, 0, 0, 0.]])})(f(t))
h.klip_diam(4., napas=.007, ekor=.08, toleh=.20, kepala=(.05, .05), telinga=.30); h.klip_jalan(1.7, .46, .060, naik=.012, goyang=.07, angguk=.08, ekor=.08, depan=(0, .75, .55), belakang=(0, .50, .45), tapak=True, tumit=.75, guling=.05)
LG = {('d', q): KakiSebar([n % q for n in h.nd[:3]], np.array(D[:3]) * (sg, 1, 1)) for q, sg in SISI.items()}; LG.update({('b', q): KakiSebar([n % q for n in h.nb[:3]], np.array(B[:3]) * (sg, 1, 1)) for q, sg in SISI.items()}); REF = {}
def kaki3(R, T, kd, q, A_, R3, kutub):
    """IK tiga dimensi: pergelangan/tumit ke A_ dengan arah telapak R3."""
    W0 = h.r.fk(R, T); n = [x % q for x in (h.nd if kd == 'd' else h.nb)]; K = LG[kd, q]; H = W0[n[0]][:3, 3]; Rp = W0[h.r.induk[n[0]]][:3, :3]; R1, R2 = K.ik(H, np.asarray(A_, float), satuan(np.asarray(kutub, float))); d = satuan(K.d2); k = q_dari(R2.T @ R3); tw = 2 * np.arctan2(k[:3] @ d, k[3]); a0 = REF.setdefault((kd, q), (tw + np.pi) % TAU - np.pi); tw = a0 + (tw - a0 + np.pi) % TAU - np.pi; R2 = R2 @ putar(d, tw * .60); R1 = R1 @ putar(satuan(K.d1), tw * .20); R[n[0]] = Rp.T @ R1; R[n[1]] = R1.T @ R2; R[n[2]] = R2.T @ R3
MG = np.array([-.046, .598, .735 + Z])                                          # sudut mulut tempat bambu digigit (pose ikat)
def makan(t):
    D_ = 5.; u = t / D_; n = np.sin(TAU * 2 * u); m = np.sin(TAU * u); gg = jendela(t, .25, 1.25, .30); ky = (1 - gg) * (.5 - .5 * np.cos(TAU * 8 * u)) * float(ss((t - 1.0) / .3) * ss((5. - t) / .3))          # gigit lalu kunyah
    R = {'pinggul': rotx(-1.02), 'punggung': rotx(.16 + .008 * n), 'dada': euler((.22, .04 * m, 0)), 'leher1': euler((.26, .05 * m, 0)), 'leher2': euler((.24, .05 * m, 0)), 'kepala': euler((.26 + .05 * gg - .03 * m, .07 * m - .10 * gg, .05 * m - .06 * gg))}; T = {'pinggul': np.array([0, -.292 + .003 * n, .10])}
    R['rahang'] = rotx(h.buka_mulut * (-1 + .24 + .60 * gg + .24 * ky)); R = gab(R, h.kedipan(t, D_, [1.9, 4.1]), {'ekor1': (.95, 0, 0), 'ekor2': (.55, 0, 0)})
    for q, sg in SISI.items(): kaki3(R, T, 'b', q, (sg * .285, .078, .205), roty(sg * .42) @ rotx(-1.22 + .05 * np.sin(TAU * u + sg)), (sg * .75, .75, .15)); R[h.nb[3] % q] = rotx(-.10 - .10 * np.sin(TAU * u + 1.5 * sg))
    W = h.r.fk(R, T); g = (W['kepala'] @ np.append(MG - h.r.pos['kepala'], 1))[:3]; a = satuan(np.array([-.80, .16 + .05 * gg + .015 * np.sin(TAU * 8 * u) * (1 - gg), .56])); masuk = .035 * gg; Gb = np.eye(4); f0 = satuan(np.array([.30, .85, .25])); f0 = satuan(f0 - a * (f0 @ a)); Gb[:3, :3] = np.stack([np.cross(a, f0), a, f0], 1); Gb[:3, 3] = g + a * (.036 - masuk); W_b = Gb
    pg = g + a * (.165 - masuk); sg = -1; f = satuan(np.array([.42, .72, .10])); f = satuan(f - a * (f @ a)); x = -a; y = np.cross(f, x); R3 = np.stack([x, y, f], 1); kaki3(R, T, 'd', 'kanan', pg - f * .060 + y * .046, R3, (-.8, -.7, -.1)); R[h.nd[3] % 'kanan'] = rotx(.75)
    kaki3(R, T, 'd', 'kiri', (.205, .330, .165 + .006 * m), roty(.25) @ rotx(.35), (.8, -.1, -.5)); R[h.nd[3] % 'kiri'] = rotx(.25)
    W = h.fk(R, T); W['bambu'] = W_b; return W
h.klip = [(n, d, tanpa(f), l) for n, d, f, l in h.klip]; h.tambah_klip('Makan Bambu', 5., makan); h.simpan('panda')
