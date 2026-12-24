"""Ikan mas: sisik tersusun genting, tutup insang bergerak, sirip berjari-jari yang tembus cahaya, mulut membuka. Klip: Berenang, Diam."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from air import *
h = HewanAir('Ikan mas'); h.sigma = .035
h.rangka_air((.75, .35), [(.75, .75)], (.745, 1.02), (.690, 1.33), [(.75, -.02), (.745, -.35), (.742, -.64), (.740, -.88)]); tb = h.tag_badan((.74, -1.1)); h.deret('sirip_ekor', 'ekor4', [(0, .74, -1.00), (0, .74, -1.30)]); h.deret('sirip_punggung', 'badan', [(0, 1.15, .10), (0, 1.33, -.02)]); h.tulang('sirip_dubur', 'ekor2', (0, .50, -.45)); h.pasang('sirip_dada1_%s', 'dada1', (.215, .60, .82)); h.pasang('sirip_dada2_%s', 'sirip_dada1_%s', (.36, .50, .66)); h.pasang('sirip_perut_%s', 'badan', (.09, .355, .38)); h.pasang('insang_%s', 'kepala', (.150, .72, 1.12))
M = Medan(); bd = lorong([((.740, -.98), .036, .125, .125), ((.742, -.78), .062, .150, .145), ((.745, -.42), .125, .270, .235), ((.750, -.02), .190, .395, .345), ((.752, .40), .232, .445, .400), ((.750, .78), .232, .395, .375), ((.742, 1.06), .205, .305, .300)], (.05, .10), n=70); M.tambah(bd, .02, tb)
A = Moncong(h, M, [((.742, 1.00), .185, .285, .15), ((.735, 1.15), .177, .250, .06), ((.722, 1.28), .150, .190, .035), ((.712, 1.37), .110, .124, .028), ((.706, 1.43), .072, .068, .024)], [((.640, 1.02), .180, .06, .185), ((.660, 1.16), .162, .035, .150), ((.676, 1.29), .122, .022, .096), ((.682, 1.39), .078, .020, .056)], .42, .055, bulat=(.08, .034), bulat_b=(.08, .038), rongga_a=((0, .692, 1.345), (.065, .022, .110)), rongga_b=((0, .692, 1.335), (.065, .020, .105)), bibir_a=[(.080, .694, 1.345), (.055, .697, 1.430), (0, .700, 1.468)], ra=.022, bibir_b=[(.075, .676, 1.350), (.051, .676, 1.420), (0, .676, 1.452)], rb=.020, rapat=.0)
A.s = .022
for q, sg in SISI.items():                                                                # tutup insang: pelat cembung berengsel di depan
    c = np.array([sg * .150, .735, .985]); M.tambah(elips(tuple(c), (.088, .235, .205), roty(sg * .10)), .012, 'insang_' + q); M.kurang(elips((sg * .172, .800, 1.225), (.048, .068, .070)), .015); M.kurang(elips((sg * .070, .812, 1.372), (.012, .010, .016)), .008)
org, ems, kr, mr = lin('#ef7a1c'), lin('#f9b43a'), lin('#fbe7bd'), lin('#c9480e')
PU, PV = .118, .150
def koor(P): s_, xb, yb = posisi_lorong(bd, P); th = np.arctan2(np.abs(xb) * 1.55, yb); return (1.05 - P[:, 2]) / PU, th * .42 / PV
def mask(P): x, y, z = P.T; return ss((.80 + .045 * np.cos((y - .74) * 6) - z) / .03) * ss((z + .96) / .05)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .25, 3, 4); u, w_ = koor(P); e, p, no = genting(u, w_); m = mask(P); w = campur(np.tile(org, (n, 1)), ems, ss((.80 - y + .10 * v) / .30)); w = campur(w, mr, ss((y - .92 + .1 * v) / .22) * .55); w = campur(w, kr, ss((.50 - y + .06 * v) / .16) * .85); w = w * (1 + m * (.30 * (p - .55) + .10 * (no - .5)))[:, None]; w = campur(w, mr * .7, m * np.exp(-(e / .055) ** 2) * .62); w = campur(w, kr, m * ss((p - .45) / .3) * ss((.90 - p) / .1) * .22); gl = np.abs(np.abs((np.abs(x) * 0 + y) - .765 + .02 * np.sin(z * 2.5))); w = campur(w, mr * .45, m * ss((.012 - gl) / .006) * (np.abs(x) > .02) * ss((np.cos(TAU * u) - .1) / .3) * .6)
    oc = np.linalg.norm((P[:, [1, 2]] - (.735, .985)) / (.250, .215), axis=1); w = campur(w, mr * .55, np.exp(-((oc - 1.03) / .045) ** 2) * (z < .98) * ss((np.abs(x) - .08) / .04) * .75); w = campur(w, ems, ss((.95 - oc) / .4) * .35 * (np.abs(x) > .1)); r = A.cat(P, N, dict(warna=w, kasar=np.full(n, .30) + .06 * np.exp(-(e / .06) ** 2) * m, bulu=1.), dalam='#c25a48', bibir='#d9641c', tebal_bibir=.3); return r
def tg(P): u, w_ = koor(P); e, p, no = genting(u, w_); return mask(P) * (.0125 * p * ss(e / .05) + .0010 * np.sin(p * 40) * ss(e / .1))
M.h_normal = .012; h.kulit(M, .0165, 11500, kat_licin(warna, .30, .03, .05)[0], tg, halus_bobot=5, fokus=[((0, .72, 1.30), .34, 1.6)], sisa=.004)
h.mata((.1520, .8010, 1.2330), .0610, (.96, .04, .20), iris='#e6b23c', pupil='bulat', kelopak='#e07a22', tutup=.06, bawah=.05, sklera='#f3dfae', besar_iris=1.32, tepi='#8a3a10', tepi_iris=.35)
bs = bahan_sirip(tembus=.93); W1, W2 = lin('#f08a26'), lin('#fbc766')
sirip_tipis(h, [(0, 1.150, .52), (0, 1.185, .30), (0, 1.150, .02), (0, 1.055, -.28), (0, .985, -.46)], [(0, 1.47, .34), (0, 1.55, .06), (0, 1.40, -.22), (0, 1.25, -.46), (0, 1.13, -.66)], bs, W1, W2, [(0, 'badan'), (.35, 'sirip_punggung1'), (1, 'sirip_punggung2')], jari=16, ombak=.022, tepi=.05)
sirip_tipis(h, [(0, .855, -.95), (0, .74, -1.01), (0, .625, -.95)], [(0, 1.40, -1.62), (0, 1.26, -1.78), (0, .99, -1.62), (0, .74, -1.47), (0, .49, -1.62), (0, .22, -1.78), (0, .08, -1.62)], bs, W1, W2, [(0, 'ekor4'), (.25, 'sirip_ekor1'), (1, 'sirip_ekor2')], n=9, jari=20, ombak=.030, tepi=.04, m=41)
sirip_tipis(h, [(0, .455, -.30), (0, .520, -.48), (0, .585, -.62)], [(0, .200, -.52), (0, .270, -.72), (0, .420, -.84)], bs, W1, W2, [(0, 'ekor2'), (.3, 'sirip_dubur')], jari=8, ombak=.014, tepi=.05)
for q, sg in SISI.items():
    c = lambda L: [cr_x(p, sg) for p in L]; sirip_tipis(h, c([(.205, .665, .865), (.222, .600, .835), (.215, .540, .800)]), c([(.40, .665, .55), (.52, .52, .49), (.44, .39, .47), (.33, .34, .56)]), bs, W1, W2, [(0, 'dada1'), (.15, 'sirip_dada1_' + q), (.7, 'sirip_dada2_' + q)], jari=10, ombak=.012 * sg, tepi=.05); sirip_tipis(h, c([(.110, .365, .46), (.105, .358, .38), (.085, .362, .30)]), c([(.215, .165, .18), (.200, .140, .06), (.125, .200, .02)]), bs, W1, W2, [(0, 'badan'), (.2, 'sirip_perut_' + q)], jari=7, ombak=.010, tepi=.05)
h.rakit(1280, 1024)
def pose(t, D, k, e, kib, dayung, mul):
    u = t / D; R = h.renang(u, k, e, 3.0, 1, 1.5, .25); R['sirip_ekor1'] = roty(kib * np.sin(TAU * u - 3.3)); R['sirip_ekor2'] = roty(kib * 1.3 * np.sin(TAU * u - 4.0)); R['sirip_punggung1'] = rotz(.10 * np.sin(TAU * u - 1.)); R['sirip_punggung2'] = rotz(.16 * np.sin(TAU * u - 1.7)); R['sirip_dubur'] = roty(.5 * kib * np.sin(TAU * u - 2.6))
    for q, sg in SISI.items(): f = TAU * (2 if D > 1.5 else 1) * u + (0 if sg > 0 else .9); R['sirip_dada1_' + q] = roty(sg * dayung * np.sin(f)) @ rotz(sg * dayung * .7 * np.cos(f)); R['sirip_dada2_' + q] = roty(sg * dayung * np.sin(f - .8)); R['sirip_perut_' + q] = rotz(sg * .16 * np.sin(TAU * u - .8)); R['insang_' + q] = roty(-sg * .10 * mul(u))
    return gab(R, h.mulut(.75 * mul(u)))
def berenang(t): u = t / .8; return h.fk(pose(t, .8, .07, .50, .34, .14, lambda u: 0.), {'badan': np.array([.018 * np.sin(TAU * u + 1.), 0, 0])})
def diam(t): u = t / 2.; return h.fk(pose(t, 2., .02, .13, .20, .42, lambda u: (.5 - .5 * np.cos(TAU * 2 * u)) ** 1.6), {'badan': np.array([0, .022 * np.sin(TAU * u), 0])})
h.tambah_klip('Diam', 2., diam); h.tambah_klip('Berenang', .8, berenang); h.simpan('ikan', skala=.1)
