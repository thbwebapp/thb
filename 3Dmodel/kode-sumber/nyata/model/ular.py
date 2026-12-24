"""Ular hijau berbelang: 24 ruas badan, sisik punggung memanjang, pelat perut, lidah bercabang, taring. Klip: Diam, Melata, Menyerang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from reptil import *
h = Reptil('Ular'); h.sigma = .05; ND, NB, LR = 11, 12, .385
h.tulang('badan', None, (0, .19, 0)); h.nf = h.deret('depan', 'badan', [(0, .19, LR * (i + 1)) for i in range(ND)]); h.nk = h.deret('belakang', 'badan', [(0, np.interp(LR * (i + 1), [0, 2.5, 5.], [.19, .13, .03]), -LR * (i + 1)) for i in range(NB)]); ZK = LR * (ND + 1) - .02; h.tulang('kepala', h.nf[-1], (0, .205, ZK)); h.tulang('rahang', 'kepala', (0, .165, ZK + .06)); h.nl = []; h.ne = []
fd, fb = h.ruas_bobot(['badan'] + h.nf, (0, .205, ZK), .5), h.ruas_bobot(['badan'] + h.nk, (0, .015, -5.15), .5); tg_ = lambda V: np.where(V[:, 2:] > 0, fd(V), fb(V))
rj = [(-5.12, .012), (-4.6, .055), (-3.9, .100), (-3.0, .150), (-2.0, .188), (-1.0, .208), (.2, .212), (1.6, .200), (2.8, .176), (3.7, .146), (4.3, .128), (4.66, .134)]
M = Medan(); bd = lorong([((r * .92, z), r * 1.02, r * 1.0, r * .92, 2.25) for z, r in rj], (.03, .05), n=170); M.tambah(bd, .02, tg_); z0 = ZK
A = Moncong(h, M, [((.196, z0 - .02), .150, .120, .050), ((.186, z0 + .14), .188, .130, .022), ((.183, z0 + .30), .168, .118, .017), ((.183, z0 + .44), .122, .092, .015, 2.1), ((.184, z0 + .54), .082, .070, .015, 2.2)], [((.152, z0 + .02), .150, .035, .070), ((.158, z0 + .16), .182, .016, .078), ((.163, z0 + .30), .162, .012, .062), ((.165, z0 + .43), .116, .011, .045), ((.167, z0 + .52), .076, .011, .032)], .55, .045, bulat=(.08, .055), bulat_b=(.06, .050), rongga_a=((0, .170, z0 + .33), (.115, .014, .20)), rongga_b=((0, .172, z0 + .32), (.115, .014, .19)), rapat=.0)
A.s = .022; dua(lambda sg: (M.tambah(elips((sg * .118, .272, z0 + .255), (.050, .030, .085)), .03, 'kepala'), M.kurang(elips((sg * .160, .243, z0 + .285), (.036, .040, .046)), .010), M.kurang(elips((sg * .058, .232, z0 + .575), (.013, .010, .015)), .005)))
hj, tb, kn, kr = lin('#5c9a34'), lin('#1c3416'), lin('#d8c84e'), lin('#efeac6')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); s_, xb, yb = posisi_lorong(bd, P); th = np.arctan2(np.abs(xb), yb); r = np.interp(z, *np.array(rj).T); v = fbm(P / .3, 3, 4); w = np.tile(hj, (n, 1)) * (1 + .16 * v)[:, None]; u = (z / .46) % 1 - .5; bd_ = z < z0 - .05
    d = np.abs(u) * 1.9 + th / 1.75; pt = ss((.80 - d) / .06) * bd_; tp = np.exp(-((d - .84) / .055) ** 2) * bd_; w = campur(w, tb, pt * .92); w = campur(w, kn, tp * .75); w = campur(w, hj * 1.35, ss((.26 - d) / .05) * bd_ * .8); u2 = ((z / .46) + .5) % 1 - .5; d2 = np.hypot(u2 * 2.6, (th - 1.45) / .42); w = campur(w, tb, ss((.62 - d2) / .10) * bd_ * .85)
    kp = ss((z - z0 + .10) / .06); xa = np.abs(x); w = campur(w, tb, kp * ss((.040 - np.abs(xa - .045 - .30 * np.clip(z0 + .34 - z, 0, .5))) / .014) * ss((y - .24) / .03) * .85); w = campur(w, tb, kp * ss((.022 - np.abs(y - .222 - .10 * (z - z0 - .28))) / .010) * ss((.30 - (z - z0)) / .04) * .85); w = campur(w, kn, kp * ss((.022 - np.abs(y - .192)) / .010) * .55); return A.cat(P, N, dict(warna=w, kasar=np.full(n, .40), bulu=1.), dalam='#e0a09a', bibir='#c9c088', tebal_bibir=.25)
perut = lambda P: (lambda q: ss((np.arctan2(np.abs(q[1]), q[2]) - 2.12) / .10))(posisi_lorong(bd, P)) * ss((z0 + .10 - P[:, 2]) / .1)
wp = lambda P, N, px, info: np.tile(kr, (len(P), 1)) * (1 + .1 * fbm(P / .1, 3, 7))[:, None]
k_ = kat_campur(kat_sisik(warna, sk=.052, kasar=.40, relief=.0060, kontras=.42, regang=(1, 1, 1.75), acak=.30, tepi=.16), kat_pelat(wp, .115, .42, .006, .38), perut); h.kulit(M, .0165, 13500, *k_, halus_bobot=8, fokus=[((0, .20, z0 + .28), .46, 2.2)], sisa=.004)
h.mata((.150, .2440, z0 + .286), .0370, (.90, .20, .32), iris='#e0b23a', pupil='bulat', kelopak='#3a5a24', tutup=.26, bawah=.22, sklera='#2a240e', besar_iris=1.35)
A.gigi(((.046, .176, z0 + .455), .050, .0075), (), [((x, .176, z), .022, .0045) for x, z in ((.078, z0 + .39), (.092, z0 + .33), (.100, z0 + .26))], None, (), [((x, .164, z), .020, .0042) for x, z in ((.046, z0 + .45), (.074, z0 + .38), (.090, z0 + .30))], '#f2ead6')
LZ = [z0 + .34, z0 + .47, z0 + .60, z0 + .73]; h.nd_ = h.deret('lidah', 'kepala', [(0, .168, z) for z in LZ]); L = Medan().tambah(lorong([((.168, z0 + .22), .018, .009, .009), ((.168, z0 + .50), .017, .008, .008), ((.168, z0 + .68), .013, .007, .007)], (.01, .01))); dua(lambda sg: L.tambah(urat([(0, .168, z0 + .665), (sg * .014, .168, z0 + .73), (sg * .032, .170, z0 + .80), (sg * .052, .173, z0 + .86)], [.0095, .0072, .0052, .0026]), .006)); h.lentur(dari_medan(L, .0042, 700), polos('#7c1f2a', .34, 0, .14, .03), h.nd_, (0, .168, z0 + .87), kepadatan=.8); h.rakit(1280, 1024)
# ---- pose badan: sudut arah tiap ruas (th = kiri-kanan, ph = naik) dihitung di ruang dunia
SF = LR * (np.arange(ND + 1)); SB_ = -LR * (np.arange(1, NB + 1)); LAM = 3.3; SEM = np.array([0, 0, -.47])
def pose(thf, phf, thb, kep=(0, 0, 0), T0=(0, 0, 0)):
    R = {}; P = np.eye(3); nm = ['badan'] + h.nf; x = 0.; X = [0.]
    for n, a, b in zip(nm, thf, phf): W = roty(a) @ rotx(-b); R[n] = P.T @ W; P = W; x += np.sin(a) * np.cos(b) * LR; X.append(x)
    R['kepala'] = P.T @ roty(kep[1]) @ rotx(-kep[0]) @ rotz(kep[2]); W0 = roty(thf[0]) @ rotx(-phf[0]); P = W0; x = 0.
    for n, a in zip(h.nk, thb): W = roty(a); R[n] = P.T @ W; P = W; x -= np.sin(a) * LR; X.append(x)
    return R, {'badan': np.array([-np.mean(X), 0, 0.]) + T0}
gel = lambda s, t, A, D: A * np.cos(TAU * (s / LAM + t / D))
def lid(b, t, R, T):
    T['lidah1'] = SEM * (1 - b)
    for i, n in enumerate(h.nd_): R[n] = euler(((.03 + .13 * i * np.sin(TAU * 3.5 * t - .6 * i)) * b, 0, 0))
AF = .80 * np.interp(np.arange(ND + 1), [0, 7, ND], [1, .9, .28]); AB = .80 * np.interp(np.arange(1, NB + 1), [1, 9, NB], [1, 1.05, .8]); PH = np.array([0, 0, 0, 0, 0, 0, 0, 0, .05, .16, .20, .10])
def diam(t):
    D = 3.; u = t / D; w = np.sin(TAU * u); f = gel(SF, 0, 1, 1) * AF + np.linspace(0, 1, ND + 1) ** 3 * .16 * w; b = gel(SB_, 0, 1, 1) * AB; b = b + np.linspace(0, 1, NB) ** 3 * .10 * np.sin(TAU * u - .8); R, T = pose(f, PH * (1 + .08 * np.sin(TAU * u + 1)), b, (.02 * w, .10 * w, 0)); j = max(jendela(t, .7, 1.25, .16), jendela(t, 1.6, 2.15, .16)); lid(j, t, R, T); return h.fk(gab(R, h.mulut(.10 * j)), T)
def melata(t):
    D = 3.; f = gel(SF, t, 1, D / 2) * AF; b = gel(SB_, t, 1, D / 2) * AB; R, T = pose(f, PH * .8, b, (0, -.0 * f[-1], 0)); R['kepala'] = R['kepala'] @ roty(-f[-1] * .7); j = max(jendela(t, .3, .85, .16), jendela(t, 1.8, 2.35, .16)); lid(j, t, R, T); return h.fk(gab(R, h.mulut(.10 * j)), T)
F0 = gel(SF, 0, 1, 1) * AF; B0 = gel(SB_, 0, 1, 1) * AB; F1 = np.array([.9, 1.15, .5, -.7, -1.45, -1.30, -.2, 1.0, 1.35, .7, .15, 0]); P1 = np.array([0, 0, 0, 0, .10, .38, .62, .66, .55, .40, .22, .05]); F2 = np.array([.45, .32, .10, -.10, -.20, -.16, -.05, .05, .06, .02, 0, 0]); P2 = np.array([0, 0, 0, .10, .26, .36, .36, .28, .18, .08, .0, -.08])
K = [(0, F0, PH, 0., (0, 0)), (.75, F1, P1, 0., (-.35, .15)), (1.12, F1 * 1.04, P1 * 1.03, .12, (-.36, .16)), (1.28, F2, P2, 1.75, (.38, .10)), (1.42, F2 * .9, P2 * .95, .5, (.10, .10)), (1.85, F1 * .55 + F0 * .45, P1 * .7, 0., (-.18, .05)), (2.4, F0, PH, 0., (0, 0))]; tk = [k[0] for k in K]; gF, gP, gM, gK = (PchipInterpolator(tk, np.array([k[i] for k in K])) for i in (1, 2, 3, 4))
def serang(t):
    kp = gK(t); R, T = pose(gF(t), gP(t), B0, (kp[0], 0, 0)); th = float(gF(t)[-1]); R['kepala'] = R['kepala'] @ roty(-th * .9 * np.exp(-((t - 1.28) / .5) ** 2)); j = jendela(t, .62, 1.10, .14); lid(j, t, R, T); return h.fk(gab(R, h.mulut(max(float(gM(t)), .10 * j))), T)
h.tambah_klip('Diam', 3., diam); h.tambah_klip('Melata', 3., melata); h.tambah_klip('Menyerang', 2.4, serang); h.simpan('ular', skala=.1)
