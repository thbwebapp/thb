"""Kuda laut: badan tegak beruas cincin tulang dengan tonjolan, moncong tabung, mahkota, sirip punggung bergetar, ekor yang bisa menggulung. Klip: Diam, Berenang, Menggulung Ekor."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from air import *
h = HewanAir('Kuda laut'); h.sigma = .04
JL = [((2.70, .205), .135, .15), ((2.50, .115), .150, .165), ((2.28, .140), .195, .235), ((2.02, .215), .245, .335), ((1.74, .235), .262, .365), ((1.48, .160), .225, .275), ((1.26, .055), .168, .185), ((1.02, -.020), .140, .150), ((.78, -.050), .118, .124), ((.55, -.020), .098, .102), ((.35, .075), .080, .083), ((.215, .225), .064, .066), ((.155, .410), .050, .051), ((.185, .595), .036, .037), ((.290, .740), .022, .022), ((.390, .800), .012, .012)]          # dari leher turun ke ujung ekor
T0 = np.array([p for p, _, _ in JL]); dd = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T0, axis=0), axis=1))]); tt = lambda s: np.array([0, *CubicSpline(dd, T0, bc_type='natural')(s)])
h.tulang('badan', None, tt(dd[4])); h.nd = h.deret('dada', 'badan', [tt(dd[3]), tt(dd[2])]); h.tulang('leher', 'dada2', tt(dd[1])); h.tulang('kepala', 'leher', (0, 2.735, .235)); NE = 11; sE = np.linspace(dd[5] + .05, dd[-1] - .12, NE); h.ne = h.deret('ekor', 'badan', [tt(s) for s in sE]); h.nl = []; h.kk = {}
fa, fb = h.ruas_bobot(['badan'] + h.nd + ['leher'], (0, 2.735, .235), .5), h.ruas_bobot(['badan'] + h.ne, tt(dd[-1]), .5); ya = tt(dd[4])[1]; tb = lambda V: np.where(V[:, 1:2] > ya, fa(V), fb(V))
M = Medan(); bd = lorong([(p, rx, rz, rz, 2.15) for p, rx, rz in JL], (.05, .012), n=150); M.tambah(bd, .02, tb)
def rk(p): return np.array([0, 2.735, .235]) + rotx(.20) @ (np.asarray(p, float))                      # kepala: rangka lokal, moncong ke +z lalu condong turun
KP = [((0, .015, -.10), .125, .150, .150), ((0, .035, .06), .158, .165, .150), ((0, .015, .20), .138, .135, .118), ((0, -.020, .33), .086, .080, .076), ((0, -.030, .48), .064, .058, .058), ((0, -.030, .68), .058, .052, .053), ((0, -.026, .84), .066, .058, .060), ((0, -.022, .91), .058, .050, .052)]
M.tambah(lorong([(rk(p), rx, a, b) for p, rx, a, b in KP], (.05, .025)), .05, 'kepala'); M.kurang(elips(tuple(rk((0, -.018, .955))), (.030, .016, .034), rotx(.20)), .010)
M.tambah(urat([rk((0, .12, -.03)), rk((0, .27, -.07)), rk((0, .345, -.085))], [.075, .050, .058]), .035, 'kepala')
for a in np.linspace(0, TAU, 6)[:-1]: M.tambah(urat([rk((0, .335, -.085)), rk((.055 * np.sin(a), .385, -.085 + .055 * np.cos(a))), rk((.080 * np.sin(a), .440, -.085 + .080 * np.cos(a)))], [.032, .020, .008]), .014, 'kepala')
dua(lambda sg: (M.tambah(elips(tuple(rk((sg * .115, .060, .125))), (.060, .072, .078)), .030, 'kepala'), M.kurang(elips(tuple(rk((sg * .160, .062, .135))), (.040, .052, .054)), .010), M.tambah(urat([rk((sg * .085, .150, .10)), rk((sg * .100, .215, .10))], [.026, .010]), .016, 'kepala'), M.tambah(urat([rk((sg * .110, -.110, .02)), rk((sg * .150, -.150, .02))], [.026, .010]), .016, 'kepala')))
NC = 11 + 27; sr = np.concatenate([np.linspace(dd[1] + .06, dd[6], 12)[:-1], dd[6] + (dd[-1] - .10 - dd[6]) * np.linspace(0, 1, 27) ** .88]) / dd[-1]; idx = np.arange(len(sr))
def cincin(P):
    """(jarak ke cincin terdekat dalam satuan jarak antarcincin, sudut penampang, letak s)."""
    s, x, y = posisi_lorong(bd, P); k = np.interp(s, sr, idx, -9, 99); return np.abs(k - np.round(k)), np.arctan2(np.abs(x), y), s, k
SDT = np.radians([22, 78, 128, 180])
def kulit_badan(P): s, x, y = posisi_lorong(bd, P); return ss((s - sr[0] + .012) / .012) * ss((sr[-1] + .02 - s) / .02) * (P[:, 1] < 2.66)
def relief(P):
    c, th, s, k = cincin(P); m = kulit_badan(P); r = np.interp(s, bd.s, bd.jari[:, 0]) / .26; g = np.exp(-(c / .13) ** 2); sd = np.max([np.exp(-((th - a) / .16) ** 2) for a in SDT], 0); return m * r ** .7 * (.016 * g + .012 * sd + .034 * g * sd - .010 * np.exp(-((c - .5) / .16) ** 2) * (1 - sd))
M.geser(relief)
kn, or_, kr, tb_ = lin('#e8a92c'), lin('#c9761a'), lin('#f8dfa0'), lin('#7a3f10')
def warna(P, N, px, info):
    c, th, s, k = cincin(P); m = kulit_badan(P); n = len(P); v = fbm(P / .16, 4, 4); w = campur(np.tile(kn, (n, 1)), or_, ss((v + .15) / .5) * .7); w = campur(w, kr, ss((1.0 - th) / .5) * .55 * m); g = np.exp(-(c / .12) ** 2); w = campur(w, tb_, m * np.exp(-((c - .32) / .10) ** 2) * .28); w = campur(w, kr, m * g * .40); q = P - np.array([0, 2.735, .235]); q = q @ rotx(.20); w = campur(w, tb_, (1 - m) * ss((np.sin(q[:, 2] * 34 + 6 * v) - .35) / .3) * ss((q[:, 2] - .30) / .06) * .45); e = np.linalg.norm(np.abs(q) * (1, 1, 1) - (.130, .062, .130), axis=1); at = np.arctan2(q[:, 1] - .062, q[:, 2] - .130); w = campur(w, tb_, ss((np.cos(at * 8) - .3) / .3) * ss((e - .07) / .02) * ss((.19 - e) / .05) * ss((np.abs(q[:, 0]) - .05) / .03) * .55); w = campur(w, kr, ss((fbm(P / .035, 2, 8) - .33) / .06) * .55); return dict(warna=np.clip(w * (1 + .10 * v)[:, None], 0, 1), kasar=np.full(n, .48))
h.kulit(M, .0175, 14500, kat_licin(warna, .48, .04, .03)[0], None, halus_bobot=6, detail_geo=True, fokus=[(tuple(rk((0, 0, .25))), .55, 1.7), ((0, .35, .35), .5, 1.5)], sisa=.004)
em = rk((.1520, .0640, .1360)); h.mata(tuple(em), .0480, tuple(rotx(.20) @ np.array([.93, .12, .34])), iris='#d9b04a', pupil='bulat', kelopak='#d98f26', tutup=.14, bawah=.12, sklera='#5a2c0c', besar_iris=1.15, tepi='#5a2c0c')
h.deret('sirip_punggung', 'badan', [tt(dd[5]) + (0, .06, -.24), tt(dd[5]) + (0, .06, -.40)]); h.pasang('sirip_telinga_%s', 'kepala', tuple(rk((.120, -.03, -.09)))); bs = bahan_sirip(tembus=.90, jari=10); W1, W2 = lin('#e8a63a'), lin('#fbe3a8')
pk = [tt(s) + (0, 0, -np.interp(s, dd, [z for _, _, z in JL]) + .03) for s in np.linspace(dd[4] + .10, dd[6] - .02, 6)]; uj_ = [p + (0, .02 - .02 * i, -.24 - .10 * np.sin(np.pi * (i + .6) / 6.2)) for i, p in enumerate(pk)]; sirip_tipis(h, pk, uj_, bs, W1, W2, [(0, 'badan'), (.25, 'sirip_punggung1'), (1, 'sirip_punggung2')], jari=16, ombak=.020, tepi=.08, m=33)
for q, sg in SISI.items(): c = lambda L: [cr_x(rk(p), sg) for p in L]; sirip_tipis(h, c([(.125, .05, -.115), (.130, -.02, -.115), (.120, -.09, -.105)]), c([(.175, .08, -.255), (.205, -.03, -.285), (.170, -.14, -.245)]), bs, W1, W2, [(0, 'kepala'), (.3, 'sirip_telinga_' + q)], jari=8, ombak=.008, tepi=.08)
h.rakit(1280, 1024)
GUL = np.array([0, 0, 0, .02, .05, .10, .20, .34, .48, .56, .60])                                        # gulungan ekor saat diam
def ekor(b, t=0., D=1., g=0.): return {n: rotx(-(GUL[i] * b) + g * np.sin(TAU * t / D - .45 * i)) for i, n in enumerate(h.ne)}
def getar(t, n_, a=.34):
    s = np.sin(TAU * n_ * t); c = np.sin(TAU * n_ * t - 1.0); R = {'sirip_punggung1': roty(a * s), 'sirip_punggung2': roty(a * 1.3 * c)}
    for q, sg in SISI.items(): R['sirip_telinga_' + q] = roty(sg * .45 * np.sin(TAU * n_ * t + .6))
    return R
OF = -dasar_y(h, h.fk(gab(ekor(1.), {})))
def diam(t): u = t / 3.; s = np.sin(TAU * u); return h.fk(gab(ekor(1. + .05 * np.sin(TAU * u - .5), t, 3., .012), getar(t, 14 / 3, .22), {'badan': euler((.015 * s, .05 * np.sin(TAU * u), 0)), 'leher': rotx(.03 * np.sin(TAU * u + .5)), 'kepala': euler((.04 * np.sin(TAU * u + 1), .12 * np.sin(TAU * u + .7), 0))}, h.kedipan(t, 3.)), {'badan': np.array([0, OF + .03 + .030 * s, 0])})
def berenang(t): u = t / 1.6; s = np.sin(TAU * u); return h.fk(gab(ekor(.75 + .18 * np.sin(TAU * u - .7), t, 1.6, .03), getar(t, 10 / 1.6, .40), {'badan': euler((.20 + .05 * s, 0, 0)), 'dada1': rotx(-.05 * s), 'leher': rotx(-.08), 'kepala': rotx(-.14 + .04 * np.sin(TAU * u + 1))}, h.kedipan(t, 1.6)), {'badan': np.array([0, OF + .16 + .075 * np.sin(TAU * u - .6), 0])})
EK = PchipInterpolator([0, .9, 2.1, 2.9, 4.1, 5.], [1., .10, -.28, .55, 1.28, 1.])
def gulung(t): u = t / 5.; b = float(EK(t)); x = float(jendela(t, .2, 4.4, .9)); return h.fk(gab(ekor(b, t, 5., .02), getar(t, 22 / 5, .24), {'badan': euler((-.06 * x, .10 * np.sin(TAU * u), 0)), 'dada1': rotx(.03 * x), 'kepala': euler((.16 * x, .10 * np.sin(TAU * u + .4), 0))}, h.kedipan(t, 5.)), {'badan': np.array([0, OF + .03 + .20 * x + .02 * np.sin(TAU * 2 * u), 0])})
h.tambah_klip('Diam', 3., diam); h.tambah_klip('Berenang', 1.6, berenang); h.tambah_klip('Menggulung Ekor', 5., gulung); h.simpan('kuda_laut', skala=.1)
