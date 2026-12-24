"""Paus bungkuk: kerongkongan beralur, bintil di kepala dan sirip, sirip dada sangat panjang, ekor kipas, semburan air dari lubang napas. Klip: Diam, Berenang, Menyemburkan Air."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from air import *
h = HewanAir('Paus'); h.sigma = .075
h.rangka_air((.84, .25), [(.85, .80)], (.88, 1.30), (.78, 1.32), [(.845, -.40), (.855, -1.0), (.865, -1.55), (.875, -2.0), (.88, -2.34)]); tb = h.tag_badan((.88, -2.6)); h.pasang('kipas_ekor1_%s', 'ekor5', (.16, .88, -2.46)); h.pasang('kipas_ekor2_%s', 'kipas_ekor1_%s', (.55, .88, -2.64)); PD = [(.50, .60, 1.08), (.92, .435, .86), (1.28, .345, .50)]
for i, p in enumerate(PD): h.pasang('sirip_dada%d_%%s' % (i + 1), 'dada1' if i == 0 else 'sirip_dada%d_%%s' % i, p)
NG = 7; LN = np.array([0, 1.330, 1.520]); [h.tulang('semburan%d' % i, 'kepala', tuple(LN)) for i in range(NG)]
M = Medan(); bd = lorong([((.880, -2.48), .070, .095, .090), ((.875, -2.14), .115, .190, .175), ((.865, -1.65), .225, .325, .300), ((.850, -1.0), .410, .490, .470), ((.835, -.30), .590, .610, .610), ((.825, .40), .690, .650, .690), ((.825, 1.00), .705, .585, .690), ((.840, 1.42), .640, .470, .600)], (.10, .16), n=80); M.tambah(bd, .03, tb)
M.tambah(sirip([((0, 1.34, -.72), .240, .075), ((0, 1.46, -.83), .150, .048), ((0, 1.545, -.94), .070, .022)], bulat=(.05, .03)), .10, 'ekor1')
KL = [((0, .880, -2.40), .235, .070), ((.22, .880, -2.46), .245, .052), ((.48, .880, -2.56), .205, .036), ((.72, .880, -2.72), .130, .024), ((.90, .880, -2.90), .060, .015), ((.97, .880, -3.00), .024, .010)]; SPD = [((.36, .650, 1.10), .235, .120), ((.62, .545, 1.03), .215, .088), ((.90, .445, .865), .190, .062), ((1.16, .375, .640), .160, .044), ((1.40, .320, .335), .112, .029), ((1.56, .285, .075), .058, .018), ((1.605, .275, -.02), .028, .012)]; rg = np.random.default_rng(6)
for q, sg in SISI.items():
    M.tambah(sirip([(cr_x(p, sg), w, t) for p, w, t in KL]), .05, h.ruas_bobot(['ekor5', 'kipas_ekor1_' + q, 'kipas_ekor2_' + q], (sg * .97, .88, -3.0), .4)); fd = h.ruas_bobot(['dada1'] + ['sirip_dada%d_%s' % (i, q) for i in (1, 2, 3)], (sg * 1.61, .275, -.03), .4); M.tambah(sirip([(cr_x(p, sg), w, t) for p, w, t in SPD]), .09, fd)
    X = np.array([p for p, _, _ in SPD]); ww = np.array([w for _, w, _ in SPD]); tg_ = satuan_baris(np.gradient(X, axis=0)); ac = np.array([0, 0, 1.]) - tg_ * tg_[:, 2:]; ac = satuan_baris(ac)
    for u in np.linspace(.8, 5.4, 9): f = lambda Y: np.array([np.interp(u, np.arange(len(Y)), Y[:, k]) for k in range(3)]); p = f(X) + f(ac) * np.interp(u, np.arange(len(ww)), ww) * .93; M.tambah(elips(cr_x(p, sg), (.046, .026, .040)), .030, fd)
M.kurang(elips((0, .88, -2.735), (.055, .15, .10)), .03)
A = Moncong(h, M, [((.905, 1.26), .600, .440, .10), ((.905, 1.70), .575, .375, .045), ((.905, 2.15), .455, .270, .035), ((.900, 2.58), .315, .170, .030), ((.890, 2.88), .190, .100, .028), ((.884, 3.00), .115, .060, .026)], [((.845, 1.32), .655, .08, .620), ((.860, 1.80), .625, .035, .570), ((.866, 2.25), .505, .030, .430), ((.866, 2.68), .355, .028, .270), ((.860, 2.96), .215, .026, .150), ((.857, 3.07), .135, .024, .095)], .24, .10, bulat=(.16, .055), bulat_b=(.14, .055), rongga_a=((0, .884, 2.25), (.36, .026, .72)), rongga_b=((0, .888, 2.22), (.36, .022, .70)), rapat=.014)
A.s = .05; bt = []
for i, (z, x) in enumerate([(2.86, 0), (2.62, .0), (2.36, 0), (2.10, 0), (1.86, 0)] + [(z, sg * f) for sg in (1, -1) for z, f in ((2.80, .115), (2.55, .185), (2.30, .245), (2.02, .30), (1.76, .35))]): y = np.interp(z, [1.26, 1.70, 2.15, 2.58, 2.88, 3.0], [1.345, 1.280, 1.175, 1.070, .990, .944]); rx = np.interp(z, [1.26, 1.70, 2.15, 2.58, 2.88, 3.0], [.60, .575, .455, .315, .19, .115]); y = .90 + (y - .90) * np.sqrt(max(1 - (x / rx) ** 2, 0)); bt.append((x, y, z)); M.tambah(elips((x, y - .004, z), (.032, .026, .036)), .022, 'kepala')
for z in np.linspace(1.95, 2.92, 7): x = np.interp(z, [1.80, 2.25, 2.68, 2.96, 3.07], [.625, .505, .355, .215, .135]); dua(lambda sg: M.tambah(elips(cr_x(A.J((x * .955, .800, z)), sg), (.024, .024, .030)), .020, 'rahang')); bt += [cr_x(A.J((x * .955, .80, z)), s) for s in (1, -1)]
M.tambah(elips((0, 1.300, 1.70), (.105, .055, .15)), .08, 'kepala'); dua(lambda sg: (M.kurang(elips((sg * .042, 1.335, 1.515), (.016, .060, .080), roty(-sg * .28)), .020), M.kurang(elips((sg * .600, .985, 1.500), (.050, .045, .060)), .020)))
at, tp, bw, bt = lin('#3d5262'), lin('#24323e'), lin('#e6e9e8'), cKDTree(np.array(bt))
def alur(P):
    x, y, z = P.T; Q = P.copy(); m = (z > 1.32); return Q
JI = np.linalg.inv(A.J.R); oj = h.r.pos['rahang']
def tutup(P): K = P.copy(); m = (P[:, 2] > 1.36) & (((P - oj) @ JI.T)[:, 1] + oj[1] < .885); K[m] = (P[m] - oj) @ JI.T + oj; return K, m                                # titik rahang bawah dikembalikan ke posisi mulut tertutup
def lipit(P):
    K, m = tutup(P); x, y, z = K.T; yb = np.interp(z, [-.6, .2, 1.3, 2.2, 3.1], [.40, .55, .74, .80, .82]); yc = np.interp(z, [0, 1.3, 2.2, 2.7, 3.1], [.90, .92, .90, .885, .87]); th = np.arctan2(x, yc - y); rx = np.interp(z, [0, 1.3, 1.8, 2.25, 2.68, 2.96, 3.07], [.69, .66, .625, .505, .355, .215, .135]); return np.sin(th * 15.) , ss((yb - y) / .05) * ss((z + .35) / .5) * ss((3.10 - z) / .08) * ss((1.32 - np.abs(th)) / .10)
M.geser(lambda P: (lambda a, m: .017 * m * (np.abs(a) ** .55 - 1))(*lipit(P)))
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); K, mj = tutup(P); v = fbm(P / .42, 4, 4); g = fbm(P / .11, 4, 8); w = np.tile(at, (n, 1)) * (1 + .14 * v)[:, None]; w = campur(w, tp, ss((y - 1.05 + .15 * v) / .3) * .55); a, m = lipit(P); sd = np.abs(x) > .72; ek = z < -2.30; by = np.interp(z, [-2.4, -1.2, .2, 1.3, 2.4, 3.1], [.76, .52, .46, .62, .70, .74]) + .10 * v + .05 * g; w = campur(w, bw, ss((by - K[:, 1]) / .05) * (1 - sd) * (1 - ek)); w = campur(w, lin('#5c5052'), m * ss((.34 - np.abs(a)) / .22) * .62); w = campur(w, bw, (sd | ek) * ss((-N[:, 1] - .05 + .35 * g) / .25) * .96); w = campur(w, bw, sd * ss((g - .10 + .35 * (np.abs(x) - 1.0)) / .10) * .55); d, _ = bt.query(P); w = campur(w, at * 1.45, ss((.034 - d) / .012) * .5); w = campur(w, bw, ss((fbm(P / .060, 2, 5) - .36) / .05) * ss((z - 1.9) / .8) * .35); w = campur(w, lin('#0c1014'), ss((1.05 - np.linalg.norm((np.abs(P) * (1, 1, 1) - (.042, 1.335, 1.515)) / (.022, .055, .082), axis=1)) / .3) * .9); return A.cat(P, N, dict(warna=w, kasar=np.full(n, .40), bulu=1.), dalam='#5a4448', bibir='#2a3742', tebal_bibir=.45)
M.h_normal = .014; h.kulit(M, .0250, 14500, *kat_licin(warna, .40, .05, .05), halus_bobot=7, fokus=[((0, .9, 2.1), 1.0, 1.3)], sisa=.004)
h.mata((.5750, .9860, 1.5000), .0500, (.96, -.06, .26), iris='#3a2a20', pupil='bulat', kelopak='#34475a', tutup=.32, bawah=.24, sklera='#120f0e', besar_iris=1.45, tepi='#141c24')
ba = Bahan('air', '#eef8fc', .08, 0., tembus=.80); bk = Bahan('kabut', '#f4fafc', .9, 0., tembus=.26); ARAH = []
for i in range(NG):
    r2 = np.random.default_rng(20 + i); J = tetes(r2, 24, .017, .075, .66); J = Jala(J.V + LN, J.F, J.N, ba); J.tulang = 'semburan%d' % i; h.b.bening.append(J); K = gabung([bola(tuple(np.array([.115, .17, .115]) * r2.uniform(.7, 1.2)), (r2.normal() * .05, (e_ - 1.5) * .17, r2.normal() * .05), 12, 8) for e_ in range(4)]); K = Jala(K.V + LN, K.F, K.N, bk); K.tulang = 'semburan%d' % i; h.b.bening.append(K); a = r2.uniform(0, TAU); ARAH.append(np.array([np.cos(a) * .22, 1., np.sin(a) * .20 - .10]) * r2.uniform(.9, 1.1))
h.rakit(1536, 1024)
def sir(u, a, R):
    for q, sg in SISI.items(): R['sirip_dada1_' + q] = rotz(sg * (.04 + a * np.sin(TAU * u + .3))) @ rotx(.5 * a * np.cos(TAU * u)); R['sirip_dada2_' + q] = rotz(sg * a * .8 * np.sin(TAU * u - .4)); R['sirip_dada3_' + q] = rotz(sg * a * .9 * np.sin(TAU * u - 1.1))
    return R
def sembur(t=None):
    """t = waktu sejak semburan mulai; None = tersembunyi di dalam kepala."""
    R, T = {}, {}
    for i in range(NG):
        a = -1 if t is None else (t - .16 * i) / 1.45
        if not 0 < a < 1: R['semburan%d' % i] = np.eye(3) * .001; T['semburan%d' % i] = np.array([0, -.18, 0]); continue
        s = max(ss(a / .22) * ss((1 - a) / .35), .001) * (.62 + .75 * a); R['semburan%d' % i] = roty(1.2 * a) * s; T['semburan%d' % i] = ARAH[i] * (1.75 * a - 1.02 * a * a) * 1.55 + np.array([0, -.18 * (1 - ss(a / .10)), 0])
    return R, T
def renang(u, k, e, kp): R = h.renang(u, k, e, 2.5, 0, 1.4, .35); [R.update({'kipas_ekor1_' + q: rotx(kp * np.sin(TAU * u - 3.1)), 'kipas_ekor2_' + q: rotx(kp * .6 * np.sin(TAU * u - 3.8))}) for q in SISI]; return R
def klip(D, f):
    def g(t): R, T, s = f(t, t / D); a, b = sembur(s); return h.fk(gab(R, h.mulut(0), h.kedipan(t, D), a), {**T, **b})
    return g
h.tambah_klip('Diam', 3., klip(3., lambda t, u: (sir(u, .06, renang(u, .02, .12, .16)), {'badan': np.array([0, .035 * np.sin(TAU * u), 0])}, None)))
h.tambah_klip('Berenang', 2.4, klip(2.4, lambda t, u: (sir(u, .12, renang(u, .06, .36, .34)), {'badan': np.array([0, .075 * np.sin(TAU * u - .8), 0])}, None)))
def sm(t, u): g = float(jendela(t, .15, 4.5, .9)); return gab(sir(u, .07, renang(u, .02, .14, .18)), {'badan': rotx(-.10 * g), 'kepala': rotx(-.06 * g)}), {'badan': np.array([0, .035 * np.sin(TAU * u) + .22 * g, 0])}, t - 1.25
h.tambah_klip('Menyemburkan Air', 5., klip(5., sm)); h.simpan('paus')
