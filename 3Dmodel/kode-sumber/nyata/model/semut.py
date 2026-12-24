"""Semut merah: kepala berahang pencapit, sungut siku beruas, pinggang ramping, perut bergelang, enam kaki beruas. Klip: Diam, Jalan, Meraba."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Semut'); S_ = .25
mr, gl, mu_ = lin('#8a2c10'), lin('#34100a'), lin('#bf5f28')
h.tulang('dada', None, (0, .60, .12)); h.tulang('leher', 'dada', (0, .64, .42)); h.tulang('kepala', 'leher', (0, .655, .50)); h.tulang('pinggang', 'dada', (0, .53, -.18)); h.ne = h.deret('perut', 'pinggang', [(0, .53, -.33), (0, .56, -.52), (0, .57, -.70), (0, .55, -.86)]); h.pasang('rahang_%s', 'kepala', (.105, .565, .775))
def w_k(P, N, px, info): n = len(P); v = fbm(P / .15, 3, 4); return campur(np.tile(mr, (n, 1)) * (1 + .18 * v)[:, None], mu_, ss((N[:, 1] - .3) / .6) * .20)
kk_ = kat_kitin(w_k, .27, .10, .03, .0014)
# dada (mesosoma) tiga tonjolan dan pinggang
M = Medan(); M.tambah(elips((0, .615, .285), (.148, .140, .165))); M.tambah(elips((0, .620, .085), (.118, .118, .150)), .05); M.tambah(elips((0, .570, -.095), (.108, .112, .135)), .05); M.tambah(urat([(0, .600, .36), (0, .640, .46)], [.075, .060]), .04); M.kurang(torus((0, .600, .175), .150, .010, (0, .15, 1)), .02); M.kurang(torus((0, .585, -.010), .135, .010, (0, .15, 1)), .02); dua(lambda sg: [M.tambah(elips((sg * .085, y, z), (.062, .072, .058)), .03) for y, z in ((.515, .295), (.500, .095), (.485, -.095))]); dua(lambda sg: M.tambah(urat([(sg * .055, .635, -.170), (sg * .062, .690, -.215)], [.020, .006]), .015)); jd = h.ruas(M, .016, 2600, kk_, 'dada')
M = Medan().tambah(urat([(0, .540, -.180), (0, .530, -.255), (0, .535, -.345)], [.046, .040, .050])); M.tambah(elips((0, .600, -.262), (.052, .070, .036)), .03); h.ruas(M, .012, 700, kk_, 'pinggang')
# kepala berbentuk hati
M = Medan(); M.tambah(elips((0, .655, .640), (.200, .165, .205))); dua(lambda sg: M.tambah(elips((sg * .095, .690, .525), (.125, .125, .120)), .05)); M.tambah(elips((0, .600, .760), (.150, .092, .090)), .06); M.kurang(elips((0, .800, .505), (.030, .050, .16)), .05); dua(lambda sg: M.kurang(elips((sg * .085, .720, .800), (.034, .034, .026)), .015)); jk = h.ruas(M, .016, 2600, kk_, 'kepala')
M = Medan().tambah(bola_ := elips((.188, .690, .660), (.030, .050, .058), rotz(-.25))); h.ruas(M, .008, 420, cat_majemuk('#120d0c', '#3a2620', .011), 'kepala', dua=True)
# rahang pencapit bergerigi
J = Medan().tambah(urat([(.105, .565, .765), (.165, .558, .870), (.150, .552, .975), (.070, .548, 1.045), (.012, .546, 1.060)], [.046, .044, .036, .024, .010])); [J.tambah(elips((x, .548, z), (.018, .014, .014)), .010) for x, z in ((.118, .930), (.095, .965), (.066, .995))]; h.ruas(J, .009, 760, kat_kitin(lambda P, N, px, info: campur(np.tile(mr * .8, (len(P), 1)), gl * .5, ss((P[:, 2] - .92) / .12)), .24, .08, .03), 'rahang_%s', dua=True)
M = Medan().tambah(urat([(.035, .520, .800), (.045, .500, .880), (.040, .512, .945)], [.012, .012, .008])); h.ruas(M, .006, 160, kat_kitin('#b4552a', .35), 'kepala', dua=True)
# perut bergelang
def rs(z): return np.interp(z, [-1.02, -.95, -.80, -.62, -.45, -.34], [.02, .10, .195, .235, .175, .075])
def gelang(P): z = P[:, 2] + .16 * (P[:, 1] - .56) * .3; k = np.array([-.86, -.72, -.565]); d = np.min([np.abs(z - q) for q in k], 0); return d, z
M = Medan().tambah(lorong([((.530, -.345), .060, .060, .060), ((.548, -.450), .160, .150, .140), ((.560, -.620), .232, .215, .205), ((.562, -.790), .205, .190, .185), ((.550, -.930), .110, .105, .105), ((.542, -1.000), .035, .035, .035)], (.03, .03))); M.geser(lambda P: (lambda d, z: -.014 * np.exp(-(d / .010) ** 2) + .010 * np.max([ss((q + .10 - z) / .10) * (z > q) for q in (-.86, -.72, -.565)], 0) * 0)(*gelang(P)))
fp = h.ruas_bobot(h.ne, (0, .54, -1.03), .45); jp = dari_medan(M, .018, 3000, detail=True); jp.medan = M
def w_p(P, N, px, info): d, z = gelang(P); n = len(P); w = campur(np.tile(gl, (n, 1)), mr, ss((z + .52) / .14) * .8); w = campur(w, mu_, np.exp(-((d - .016) / .010) ** 2) * .30); return w * (1 + .15 * fbm(P / .12, 3, 4))[:, None]
kp_ = kat_kitin(w_p, .20, .08, .04); h.b.tambah(jp, kp_[0], tulang=fp)
P_, N_ = titik_acak(jp, 90, 3, lambda V, N: (N[:, 1] > -.2) * 1.); bl = bulu_halus(None, P_, N_ * .5 + np.array([0, .1, -.8]), .075, .0042, '#e2a86a', 3); bl.J, bl.W = empat(fp(bl.V)); h.jala.append(bl); P_, N_ = titik_acak(jk, 40, 4, lambda V, N: (N[:, 1] > .1) * (V[:, 2] < .72) * 1.); bl = bulu_halus(None, P_, N_, .055, .0036, '#e2a86a', 4); bl.kaku(h.r.idx['kepala']); h.jala.append(bl); P_, N_ = titik_acak(jd, 40, 5, lambda V, N: (N[:, 1] > .3) * 1.); bl = bulu_halus(None, P_, N_, .060, .0036, '#e2a86a', 5); bl.kaku(h.r.idx['dada']); h.jala.append(bl)
# sungut siku dan kaki
kt = kat_kitin(lambda P, N, px, info: np.tile(mr * .92, (len(P), 1)), .30, .08, .03); h.pasang('sungut_pangkal_%s', 'kepala', (.082, .715, .800)); M = Medan().tambah(urat([(.082, .715, .800), (.155, .850, .850), (.225, .960, .890)], [.024, .020, .023])); h.ruas(M, .008, 260, kt, 'sungut_pangkal_%s', dua=True); sg_ = h.sungut('sungut', 'sungut_pangkal_%s', [(.225, .960, .890), (.265, .925, 1.050), (.290, .850, 1.200), (.300, .770, 1.330)], (.0175, .0195), kt, gada=1.25, ruas_=10)
for no, P in ((1, [(.115, .490, .300), (.345, .720, .470), (.470, .220, .740), (.540, .018, .930)]), (2, [(.115, .475, .100), (.410, .735, .090), (.580, .235, .060), (.680, .018, .030)]), (3, [(.110, .460, -.095), (.375, .790, -.330), (.530, .275, -.740), (.610, .018, -.960)])): h.kaki(no, 'dada', P, [(.034, .046, .040, .026), (.026, .031, .029, .021), (.020, .017, .0145, .013)], kt, cakar=(.045, .010), duri_=[(1, 5, .030)])
h.rakit(1024, 1024)
def sgt(t, D, a=.10, n_=2, f=0.):
    R = {}
    for q, sg in SISI.items():
        p = f * sg; R['sungut_pangkal_' + q] = euler((a * .7 * np.sin(TAU * n_ * t / D + p), sg * a * np.sin(TAU * n_ * t / D + .9 + p), 0))
        for i, n in enumerate(sg_): R[n % q] = euler((a * .55 * np.sin(TAU * n_ * t / D - .6 * i + p), 0, 0))
    return R
def rah(b): return {'rahang_' + q: roty(sg * b) for q, sg in SISI.items()}
prt = lambda t, D, a, k=1: {n: rotx(a * np.sin(TAU * k * t / D - .5 * i)) for i, n in enumerate(h.ne)}
def diam(t): u = t / 3.; return h.berdiri(gab(sgt(t, 3., .12, 2, .5), prt(t, 3., .018, 1), rah(.05 + .05 * np.sin(TAU * u)), {'leher': roty(.07 * np.sin(TAU * u)), 'kepala': euler((.03 * np.sin(TAU * u + 1), .05 * np.sin(TAU * u), 0))}), {'dada': np.array([0, .006 * np.sin(TAU * u), 0])})
def jalan(t): u = t / 1.1 * 2; return h.berdiri(gab(sgt(t, 1.1, .16, 2, 1.2), prt(t, 1.1, .03, 2), rah(.04), {'dada': euler((0, .035 * np.sin(TAU * u), .015 * np.sin(TAU * u))), 'kepala': roty(-.035 * np.sin(TAU * u))}), {'dada': np.array([0, .010 * np.cos(TAU * 2 * u), 0])}, h.langkah6(u, .30, .085))
G = jalur_pose([(0, {}), (.8, {'dada': (.06, .05, 0), 'leher': (.10, .20, 0), 'kepala': (.16, .14, .05), 'T:dada': (0, -.02, .05)}), (1.7, {'dada': (.08, -.04, 0), 'leher': (.12, -.18, 0), 'kepala': (.18, -.14, -.05), 'T:dada': (0, -.02, .08)}), (2.7, {'dada': (-.05, 0, 0), 'leher': (-.10, .05, 0), 'kepala': (-.16, .06, 0), 'T:dada': (0, .02, .02)}), (4., {})])
def raba(t): R, T = G(t); g = float(jendela(t, .1, 3.8, .6)); b = max(jendela(t, 1.0, 1.7, .22), jendela(t, 2.2, 3.0, .25)); return h.berdiri(gab(R, sgt(t, 4., .12 + .20 * g, 6, 1.4), prt(t, 4., .03, 1), rah(.05 + .42 * b)), T)
h.tambah_klip('Diam', 3., diam); h.tambah_klip('Jalan', 1.1, jalan); h.tambah_klip('Meraba', 4., raba); h.simpan('semut', skala=S_)
