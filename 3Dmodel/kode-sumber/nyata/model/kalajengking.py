"""Kalajengking: cokelat tua kemerahan, dua capit, delapan kaki, ekor beruas melengkung ke atas. Klip: Diam, Jalan, Menyengat."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Kalajengking'); S_ = .55
mr, tr, kr, gl = lin('#8c3217'), lin('#c8641f'), lin('#e8b25a'), lin('#3a1208')
h.tulang('badan', None, (0, .30, 0))
def w_c(P, N, px, info):
    n = len(P); v = fbm(P / .12, 4, 4); w = campur(np.tile(mr, (n, 1)), tr, ss((v + .1) / .4) * .8); w = campur(w, gl, ss((fbm(P / .05, 3, 9) - .15) / .15) * .5 * ss(N[:, 1] / .3)); return campur(w, kr, ss((-N[:, 1] - .1) / .35) * .8)
kc = kat_kitin(w_c, .30, .08, .04)[0]; kt = kat_kitin(lambda P, N, px, info: campur(w_c(P, N, px, info), tr, .35), .34, .08, .04)[0]
M = Medan(); M.tambah(elips((0, .315, .24), (.215, .105, .220)))
for i, (z, rx) in enumerate(((.05, .205), (-.08, .215), (-.21, .200), (-.33, .170), (-.43, .130))): M.tambah(elips((0, .305, z), (rx, .095 - i * .004, .090)), .025)
h.ruas(M, .011, 3600, kc, 'badan')
h.keras(bola((.030, .030, .034), (.055, .405, .34), 14, 9), cat_majemuk('#0b0a0c', '#201a1c', .010, .08)[0], 'badan', dua=True, kepadatan=.8)
# ekor beruas
E_ = [(0, .31, -.46), (0, .34, -.66), (0, .46, -.83), (0, .66, -.90), (0, .87, -.84), (0, 1.03, -.68), (0, 1.07, -.48)]
induk = 'badan'
for i in range(6):
    n = 'ekor%d' % (i + 1); h.tulang(n, induk, E_[i]); induk = n; a, b = np.array(E_[i]), np.array(E_[i + 1]); r = .082 - i * .007
    M = Medan().tambah(urat([a, lerp(a, b, .55), lerp(a, b, .96)], [r * .72, r * 1.05, r * .66], 6)); h.ruas(M, .010, 520, kc, n)
h.tulang('sengat', 'ekor6', E_[6])
M = Medan().tambah(elips((0, 1.06, -.42), (.068, .068, .090))); h.ruas(M, .008, 500, kt, 'sengat')
h.keras(duri([(0, 1.06, -.35), (0, 1.02, -.25), (0, .92, -.215)], .030, .002, 12, 8), cat_tanduk('#3a1a0a', '#140804', sk=.006, kasar=.3), 'sengat', kepadatan=.8)
# capit
CP = [(.13, .30, .38), (.36, .34, .50), (.42, .33, .72), (.36, .32, .90)]
for i, p in enumerate(CP): h.pasang('capit%d_%%s' % (i + 1), 'badan' if i == 0 else 'capit%d_%%s' % i, p)
M = Medan().tambah(urat([CP[0], (.25, .35, .43), CP[1]], [.050, .060, .052])); h.ruas(M, .011, 500, kt, 'capit1_%s', dua=True)
M = Medan().tambah(urat([CP[1], (.43, .36, .61), CP[2]], [.056, .075, .060])); h.ruas(M, .011, 600, kt, 'capit2_%s', dua=True)
M = Medan().tambah(elips((.415, .325, .835), (.110, .078, .140), roty(-.25))); M.tambah(urat([(.45, .33, .90), (.46, .32, 1.04), (.40, .32, 1.14)], [.055, .032, .006]), .03); h.ruas(M, .010, 1100, kc, 'capit3_%s', dua=True)
M = Medan().tambah(urat([(.33, .32, .91), (.30, .32, 1.04), (.37, .32, 1.135)], [.040, .024, .005])); h.ruas(M, .009, 460, kc, 'capit4_%s', dua=True)
for no, P in ((1, [(.16, .28, .20), (.40, .46, .28), (.53, .22, .38), (.60, .012, .45)]), (2, [(.18, .28, .07), (.46, .48, .08), (.62, .23, .11), (.72, .012, .13)]), (3, [(.18, .28, -.08), (.46, .48, -.14), (.62, .23, -.22), (.72, .012, -.28)]), (4, [(.15, .28, -.21), (.39, .47, -.35), (.51, .23, -.50), (.57, .012, -.62)])):
    h.kaki(no, 'badan', P, [(.038, .046, .042, .032), (.030, .034, .030, .022), (.020, .017, .012, .004)], kt, pipih=1.3, segitiga=(280, 240, 180))
h.rakit(1280, 1024)
def ekor(a=0., b=0., s=0.): return dict({'ekor%d' % (i + 1): euler((a + .035 * np.sin(b - .5 * i), .04 * np.sin(b * .5 - .3 * i), 0)) for i in range(6)}, sengat=euler((s, 0, 0)))
def capit(buka=0., ayun=0.):
    R = {}
    for q, sg in SISI.items(): R['capit1_' + q] = euler((0, sg * ayun, 0)); R['capit2_' + q] = euler((-.06 * buka, sg * ayun * .6, 0)); R['capit4_' + q] = euler((0, -sg * .45 * buka, 0))
    return R
def diam(t): u = t / 3.; s = np.sin(TAU * u); return h.berdiri(gab(capit(.3 + .3 * s, .04 * s), ekor(0, TAU * u)), {'badan': np.array([0, .006 * s, 0])})
def jalan(t):
    u = t / 1.0; fs = {('k' if sg > 0 else 'n') + str(i): ((.0 if i % 2 else .5) + (0 if sg > 0 else .5)) % 1 for sg in (1, -1) for i in (1, 2, 3, 4)}
    return h.berdiri(gab(capit(.25, .05 * np.sin(TAU * u)), ekor(0, TAU * u), {'badan': roty(.04 * np.sin(TAU * u))}), {'badan': np.array([0, .012 + .008 * np.cos(TAU * 2 * u), 0])}, h.langkah6(u, .24, .09, fs, .55, (0, 0, 1)))
def sengat(t):
    g = float(jendela(t, .3, 3.2, .5)); k = float(jendela(t, 1.3, 2.0, .2))
    return h.berdiri(gab(capit(.9 * g, .14 * g), ekor(.02 * g + .13 * k, TAU * t / 4, .3 * k), {'badan': euler((-.08 * g, 0, 0))}), {'badan': np.array([0, .04 * g, 0])})
h.tambah_klip('Diam', 3., diam); h.tambah_klip('Jalan', 1.0, jalan); h.tambah_klip('Menyengat', 4., sengat)
# mesin video mengukur laju dari tulang tarsus_kiri/kanan
for q in SISI: a, b = 'kaki2_tarsus_' + q, 'tarsus_' + q; i = h.r.idx.pop(a); h.r.idx[b] = i; h.r.nama[i] = b; h.r.pos[b] = h.r.pos.pop(a); h.r.induk[b] = h.r.induk.pop(a); h.klip = [(n, D, (lambda f, a=a, b=b: lambda t: {(b if k == a else k): v for k, v in f(t).items()})(f), l) for n, D, f, l in h.klip]
 h.simpan('kalajengking', skala=S_)
