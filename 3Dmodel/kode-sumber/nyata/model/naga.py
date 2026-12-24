"""Naga (liong) rancangan sendiri: badan ular panjang bersisik giok, perut berpelat emas, surai dan sirip punggung jingga emas, tanduk bercabang, kumis panjang, empat kaki bercakar. Klip: Diam, Jalan, Terbang, Mengaum."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from reptil import *
from air import genting
h = Reptil('Naga'); h.sigma = .045
DP = [(.150, .800, 1.020), (.300, .500, .880), (.300, .125, 1.045)]; BL = [(.150, .780, -.740), (.312, .500, -.560), (.300, .130, -.800)]
PR = [(.930, -.450), (1.010, -.150), (1.020, .150), (.965, .450), (.895, .750)]; LE = [(.905, 1.330), (1.045, 1.560), (1.235, 1.750), (1.440, 1.890), (1.640, 2.020)]; EK = [(.770, -1.050), (.660, -1.350), (.540, -1.640), (.465, -1.940), (.475, -2.240), (.580, -2.520), (.755, -2.760), (.970, -2.940)]; TIP = (1.200, -3.080)
h.rangka_reptil((.830, -.750), PR, (.860, 1.050), LE, (1.795, 2.175), (1.700, 2.260), EK, DP, BL)
M = Medan(); jj = [((.800, -.950), .172, .160, .165), ((.830, -.750), .188, .176, .182), ((.930, -.450), .192, .180, .186), ((1.010, -.150), .196, .184, .190), ((1.020, .150), .197, .185, .192), ((.965, .450), .196, .184, .192), ((.895, .750), .194, .184, .190), ((.860, 1.050), .186, .180, .184), ((.905, 1.330), .162, .158, .160), ((1.045, 1.560), .144, .140, .142), ((1.235, 1.750), .132, .128, .130), ((1.440, 1.890), .125, .121, .124), ((1.640, 2.020), .122, .118, .122), ((1.770, 2.130), .122, .116, .116)]
bd = lorong(jj, (.06, .04), n=150); fb = h.ruas_bobot(h.tulang_badan + h.nl, (0, 1.795, 2.175), .5); M.tambah(bd, .02, fb)
je = [((.832, -.750), .186, .178, .174), ((.770, -1.050), .160, .152, .150), ((.660, -1.350), .134, .128, .126), ((.540, -1.640), .110, .106, .104), ((.465, -1.940), .088, .085, .083), ((.475, -2.240), .068, .066, .064), ((.580, -2.520), .050, .049, .048), ((.755, -2.760), .035, .034, .034), ((.970, -2.940), .022, .022, .022), ((1.130, -3.040), .012, .012, .012)]
et = lorong(je, (.06, .02), n=130); fe = h.ruas_bobot(['pinggul'] + h.ne, (0, *TIP), .5); M.tambah(et, .03, fe)
for kode, T, J in (('d', [(.110, .820, 1.010), (.225, .665, .955), (.300, .500, .885), (.303, .330, .955), (.301, .180, 1.025), (.302, .075, 1.080)], [.118, .094, .070, .056, .046, .046]), ('b', [(.110, .800, -.750), (.232, .660, -.660), (.310, .500, -.565), (.306, .330, -.670), (.301, .180, -.775), (.302, .075, -.735)], [.140, .114, .082, .062, .049, .048])):
    for q, sg in SISI.items(): M.tambah(urat([cr_x(b, sg) for b in T], J), .055, h.tag_sebar(kode, q, T[-1])); M.tambah(elips(cr_x(np.array(T[-1]) + (0, -.022, .030), sg), (.064, .040, .080)), .028, 'telapak_%s_%s' % ('depan' if kode == 'd' else 'belakang', q))
# kepala: moncong panjang, alis tebal, hidung menonjol, rahang membuka lebar
A = Moncong(h, M, [((1.800, 2.090), .132, .126, .110), ((1.838, 2.235), .170, .150, .080), ((1.826, 2.385), .156, .128, .050), ((1.790, 2.530), .118, .088, .038, 2.1), ((1.776, 2.670), .104, .070, .036, 2.2), ((1.788, 2.780), .122, .084, .044, 2.2), ((1.792, 2.830), .110, .076, .042, 2.2)], [((1.712, 2.200), .138, .040, .082), ((1.704, 2.370), .124, .026, .064), ((1.700, 2.530), .098, .022, .052), ((1.700, 2.670), .086, .020, .044, 2.2), ((1.703, 2.765), .080, .020, .038, 2.2)], .40, .06, bulat=(.05, .035), bulat_b=(.05, .034),
    bibir_a=[(.024, 1.7460, 2.862), (.078, 1.7440, 2.832), (.116, 1.7450, 2.765), (.104, 1.7490, 2.640), (.120, 1.7560, 2.510), (.146, 1.7680, 2.385)], ra=(.0170, .0175, .0175, .0165, .0160, .0140), bibir_b=[(.020, 1.7160, 2.790), (.060, 1.7150, 2.765), (.082, 1.7160, 2.680), (.092, 1.7200, 2.560), (.120, 1.7300, 2.430)], rb=.0140, rongga_a=((0, 1.7420, 2.640), (.086, .018, .180)), rongga_b=((0, 1.7380, 2.610), (.080, .018, .170)), rapat=.015, kr=.022)
A.s = .017
def _sisi(sg):
    M.tambah(elips((sg * .092, 1.945, 2.330), (.066, .032, .092), rotz(-sg * .38) @ rotx(.10)), .030, 'kepala'); M.tambah(elips((sg * .052, 1.856, 2.792), (.050, .042, .054)), .022, 'kepala'); M.tambah(elips((sg * .128, 1.772, 2.260), (.062, .085, .110)), .050, 'kepala')
    M.kurang(elips((sg * .1420, 1.8850, 2.3650), (.0520, .0500, .0560)), .012); M.kurang(elips((sg * .064, 1.862, 2.838), (.019, .016, .026), roty(sg * .5)), .010)
dua(_sisi); M.tambah(elips((0, 1.905, 2.560), (.030, .026, .120), rotx(.22)), .035, 'kepala')
gk, tl, tua, em, kr = lin('#1f9a63'), lin('#128073'), lin('#0c4a40'), lin('#e2ad3a'), lin('#f0cd84')
def koor(P):
    """Letak sepanjang badan (m dari kepala ke ekor) dan sudut keliling (0 = punggung, pi = perut)."""
    s1, x1, y1 = posisi_lorong(bd, P); s2, x2, y2 = posisi_lorong(et, P); L1, L2 = np.linalg.norm(np.diff(bd.pusat, axis=0), axis=1).sum(), np.linalg.norm(np.diff(et.pusat, axis=0), axis=1).sum(); m = P[:, 2] < -.75; s = np.where(m, L1 - .20 + s2 * L2, (1 - s1) * L1); th = np.where(m, np.arctan2(np.abs(x2), -y2), np.arctan2(np.abs(x1), y1)); r = np.where(m, np.interp(s2, et.s, et.jari[:, 0]), np.interp(s1, bd.s, bd.jari[:, 0])); d = np.where(m, np.hypot(x2, y2), np.hypot(x1, y1)); return s, th, r, d, np.where(P[:, 0] < 0, -1., 1.)
def sisik(P):
    s, th, r, d, sg = koor(P); n = np.maximum(np.round(TAU * r / .062), 6); return genting(s / .040, sg * th / TAU * n)
def kaki_(P): s, th, r, d, sg = koor(P); return ss((d / np.maximum(r, .02) - 1.12) / .12) * (P[:, 1] < .95) * ((P[:, 2] < 1.4) & (P[:, 2] > -1.2))
def perut(P): s, th, r, d, sg = koor(P); return ss((th - 2.18) / .10) * (1 - kaki_(P)) * ss((2.16 - P[:, 2]) / .04)
kep_ = lambda P: ss((P[:, 2] - 2.10) / .05) * ss((P[:, 1] - 1.60) / .05)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); s, th, r, d, sg = koor(P); e, ps, no = sisik(P); v = fbm(P / .35, 3, 3); w = campur(np.tile(gk, (n, 1)), tl, np.clip(.45 + .8 * v, 0, 1)); w = campur(w, tua, ss((1.05 - th) / .75) * .62); w = campur(w, lin('#4fc27a'), ss((th - 1.25) / .6) * .35); kk, kp = kaki_(P), kep_(P); ps = ps * (1 - kp) + .5 * kp; w = w * (1 - .55 * ss((.30 - e) / .30) * (1 - kp) * (1 - kk))[:, None]; w = campur(w, em, np.clip(ss((ps - .62) / .30) * ss((e - .02) / .10), 0, 1) * .55 * (1 - kp) * (1 - kk)); w = w * (1 + .22 * (no - .5) * (1 - kp))[:, None]
    a, b, c = voronoi(P / .030, 5, .55); ev = np.clip((b - a) / .16, 0, 1); q = np.maximum(kk, kp * .55); w = w * (1 - .40 * (1 - ev) * q)[:, None]; w = campur(w, em, ss((.17 - y) / .10) * kk * .55)
    if kp.max() > 0: mo = kp * ss((z - 2.60) / .12) * .74; w = campur(w, em, mo); w = campur(w, em, kp * ss((.030 - np.abs(y - 1.752)) / .012) * (z > 2.36) * .70); al = np.exp(-(((np.abs(x) - .095) / .07) ** 2 + ((y - 1.955) / .030) ** 2 + ((z - 2.335) / .11) ** 2)); w = campur(w, em, np.clip(al * 1.3, 0, 1) * .8); w = campur(w, lin('#160a08'), ss((.026 - np.linalg.norm(P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]) - (.063, 1.862, 2.842), axis=1)) / .010) * .92)
    return A.cat(P, N, dict(warna=w, kasar=np.clip(.40 + .10 * v, .2, .8), bulu=1.), dalam='#a83c3c', bibir='#8a5a1c', tebal_bibir=.35)
def relief(P): e, ps, no = sisik(P); kp, kk = kep_(P), kaki_(P); a, b, c = voronoi(P / .030, 5, .55); f = .0042 * np.clip((b - a) / .22, 0, 1) ** .6; g = .0095 * ps * ss(e / .14); return g * (1 - np.maximum(kp, kk)) + f * np.maximum(kk, kp * .45)
isi_ = (lambda P, N, px, info: dict(warna(P, N, px, info), logam=np.zeros(len(P))), relief)
def pelat(P): s, th, r, d, sg = koor(P); return s / .095
def cat_perut(P, N, px, info): f = pelat(P) % 1; e = np.clip(f / .12, 0, 1) * np.clip((1 - f) / .06, 0, 1); w = np.tile(kr, (len(P), 1)) * (1 + .10 * fbm(P / .1, 3, 7))[:, None]; w = campur(w, lin('#b8692a'), (1 - e) * .75); return dict(warna=np.clip(w, 0, 1), kasar=np.full(len(P), .42), logam=np.zeros(len(P)))
rel_perut = lambda P: (lambda f: .010 * f ** .7 * np.clip((1 - f) / .08, 0, 1))(pelat(P) % 1)
k_ = kat_campur(isi_, (cat_perut, rel_perut), perut); h.kulit(M, .0165, 21000, *k_, halus_bobot=9, fokus=[((0, 1.80, 2.50), .48, 2.0)], sisa=.003)
kj = kat_sisik(lambda P, N, px, info: campur(np.tile(gk, (len(P), 1)), em, .60), sk=.018, kasar=.45, relief=.0022, kontras=.40); ck = dict(warna_cakar='#f1e2bd')
h.jari('d', (.302, .046, 1.120), (-.50, -.02, .46, 2.75), (.125, .145, .125, .085), .0270, kj[0], (.092, .0165), kj[1], **ck); h.jari('b', (.302, .046, -.695), (-.46, .02, .50, 2.75), (.130, .150, .130, .088), .0280, kj[0], (.092, .0165), kj[1], **ck)
h.mata((.1340, 1.8840, 2.3640), .0470, (.74, .12, .62), iris='#d98f14', pupil='bulat', kelopak='#1b7a52', tutup=.24, bawah=.18, sklera='#f4ecd6', besar_iris=.98, tepi='#0d2b22')
za = np.linspace(2.45, 2.74, 8); xa = lambda z: np.interp(z, [2.385, 2.51, 2.64, 2.765], [.138, .112, .096, .106]); A.gigi(((.0930, 1.742, 2.800), .080, .0150), [((x, 1.742, 2.850), .026, .0080) for x in (.013, .040)], [((xa(z), 1.746, z), .026 + .008 * (i % 2), .0080) for i, z in enumerate(za)], ((.066, 1.716, 2.752), .060, .0125), [((x, 1.716, 2.785), .022, .0070) for x in (.012, .034)], [((np.interp(z, [2.43, 2.56, 2.68], [.112, .086, .076]), 1.718, z), .022, .0072) for z in np.linspace(2.44, 2.70, 7)], '#f7edd3')
A.lidah([((1.700, 2.36), .060, .014, .020), ((1.712, 2.50), .058, .012, .018), ((1.714, 2.63), .050, .011, .016), ((1.712, 2.72), .032, .009, .012)], '#d2484e', bulat=(.03, .03))
# tanduk rusa bercabang
T0 = np.array([(.066, 1.905, 2.225), (.095, 2.040, 2.130), (.140, 2.180, 2.020), (.182, 2.330, 1.945), (.206, 2.490, 1.915)]); G = Medan().tambah(urat(T0, [.034, .029, .024, .018, .007])); G.tambah(urat([T0[1] + (.004, .020, -.010), (.150, 2.130, 2.180), (.186, 2.235, 2.235)], [.022, .017, .006]), .018); G.tambah(urat([T0[2] + (.006, .030, -.012), (.120, 2.290, 1.905), (.098, 2.395, 1.820)], [.019, .015, .006]), .016); h.keras(dari_medan(G, .0085, 1500), cat_tanduk('#a9793a', '#f3e2b4', sk=.016, titik=T0[0], panjang=.62, kasar=.45), 'kepala', dua=True)
# telinga
pasang = telinga((.150, 1.880, 2.190), (.262, 1.945, 2.070), [(0, .050), (.35, .090), (.7, .062), (1, .010)], [(0, 2.4), (.5, 1.5), (1, .8)], (.35, .1, 1), .010, lentik=.06); h.keras(pasang[0], kj[0], 'kepala', dua=True, kepadatan=.7); h.keras(pasang[1], polos('#e9a24a', .6), 'kepala', dua=True, kepadatan=.7)
# kumis panjang lentur
KM = np.array([(.104, 1.800, 2.800), (.215, 1.835, 2.880), (.350, 1.800, 2.850), (.480, 1.735, 2.740), (.590, 1.720, 2.590), (.690, 1.780, 2.440)]); h.nk_ = {}
for q, sg in SISI.items():
    nm = []; par = 'kepala'
    for i in range(5): n = 'kumis%d_%s' % (i + 1, q); h.r.tulang(n, par, KM[i] * (sg, 1, 1)); par = n; nm.append(n)
    h.nk_[q] = nm; hp = haluskan_jalur(KM * (sg, 1, 1), 8); h.lentur(sapu(hp, lingkaran(1., 8), skala=.0155 * (1 - .86 * np.linspace(0, 1, len(hp)) ** .8), tajam=80), polos('#f2c65a', .40, 0, .05, .05), nm, KM[-1] * (sg, 1, 1), kepadatan=.6)
# sirip punggung berbentuk lidah api sepanjang tulang belakang
def sirip_api():
    J = []
    for jalan, s0, s1, n, H0, H1, balik_ in ((bd, .900, .078, 32, .165, .150, False), (et, .012, .955, 26, .150, .070, True)):
        for i in range(n):
            u = (i + .5) / n; s_ = lerp(s0, s1, u); k = np.interp(s_, jalan.s, np.arange(len(jalan.pusat))); a = min(int(k), len(jalan.pusat) - 2); f = k - a; c = lerp(jalan.pusat[a], jalan.pusat[a + 1], f); tg = satuan(jalan.pusat[a + 1] - jalan.pusat[a]); tg = tg if balik_ else -tg; up = satuan(-np.cross(tg, (1., 0, 0))); jr = lerp(jalan.jari[a], jalan.jari[a + 1], f); rr = jr[1] if not balik_ else jr[2]; H = lerp(H0, H1, u) * (1 + .16 * np.sin(i * 2.1)); W_ = H * .80; Q = np.array([(-W_ * .55, -.030), (W_ * .55, -.030), (W_ * .78, H * .30), (W_ * 1.18, H * 1.02), (W_ * .42, H * .74), (-W_ * .18, H * .42)]); J.append(ubah(ekstrusi(poli_bulat(Q, H * .07, 3), .020, .008), np.stack([tg, up, np.cross(tg, up)], 1), c + up * rr * .97))
    return gabung(J)
def cat_api(P, N, px, info): s, th, r, d, sg = koor(P); t = np.clip((d - r) / .16, 0, 1); w = campur(campur(np.tile(lin('#c23a12'), (len(P), 1)), lin('#ee7a1c'), ss(t / .45)), lin('#ffd35e'), ss((t - .45) / .5)); return dict(warna=np.clip(w * (1 + .10 * fbm(P / .03, 3, 4))[:, None], 0, 1), kasar=np.full(len(P), .50), logam=np.zeros(len(P)))
h.b.tambah(sirip_api(), cat_api, tulang=lambda V: np.where((V[:, 2] < -.80)[:, None], fe(V), fb(V)), kepadatan=.8); h.rakit(2048, 1536, q=84)
# surai: tengkuk, pipi, dagu, siku, ujung ekor
rg = np.random.default_rng(4); ap, ku = '#c8431a', '#ffc94f'; pf = ([0, .12, .45, .8, 1], [.55, 1., .85, .42, .06]); m = len(bd.pusat); T_, A_, L_ = [], [], []
for i in range(120): u = rg.uniform(.60, .985); k = u * (m - 1); a = min(int(k), m - 2); f = k - a; c, up, jr = lerp(bd.pusat[a], bd.pusat[a + 1], f), satuan(lerp(bd.ats[a], bd.ats[a + 1], f)), lerp(bd.jari[a], bd.jari[a + 1], f); th = rg.normal() * .62; p = c + np.array([1., 0, 0]) * np.sin(th) * jr[0] * .96 + up * np.cos(th) * jr[1] * .96; tg = satuan(bd.pusat[a] - bd.pusat[a + 1]); T_.append(p); A_.append(satuan(up * np.cos(th) * .50 + np.array([np.sin(th) * .85, 0, 0]) + tg * .85)); L_.append(lerp(.22, .40, (u - .60) / .385) * rg.uniform(.8, 1.15))
j = jumbai(T_, A_, L_, .058, ap, n=6, lengkung=.62, seed=5, acak=.22, jatuh=(0, -.55, -.8), warna2=ku, profil=pf); W = fb(np.repeat(np.array(T_), len(j.V) // len(T_), 0)); j.J, j.W = empat(W); h.jala.append(j)
T_, A_, L_ = [], [], []
for sg in (1, -1):
    for i in range(30): t = rg.uniform(0, 1); a = np.radians(lerp(150, -70, t)); p = np.array([sg * (.120 + .030 * np.sin(np.pi * t)), 1.800 + .130 * np.sin(a) * .9, 2.165 + .05 * np.cos(a) - .02]); T_.append(p); A_.append((sg * .85, .55 * np.sin(a), -.75)); L_.append(rg.uniform(.24, .38))
    for i in range(7): T_.append(np.array([sg * (.055 + .016 * i), 1.965 + .004 * i, 2.385 - .022 * i])); A_.append((sg * .5, .55, -.55)); L_.append(rg.uniform(.10, .15))
j = jumbai(T_, A_, L_, .052, ap, n=6, lengkung=.55, seed=6, acak=.25, jatuh=(0, -.45, -.8), warna2=ku, profil=pf); h.jala.append(j.kaku(h.r.idx['kepala']))
Jb = A.J; j = jumbai([Jb((rg.uniform(-.055, .055), 1.668, rg.uniform(2.56, 2.76))) for _ in range(34)], [(rg.normal() * .22, -1, -.25 + rg.normal() * .2) for _ in range(34)], .230, .034, ap, n=6, lengkung=.6, seed=7, acak=.25, warna2=ku, jatuh=(0, -1, -.45), profil=pf); h.jala.append(j.kaku(h.r.idx['rahang']))
for kode, nm, c0 in (('d', 'lengan_bawah_%s', (.312, .500, .835)), ('b', 'betis_%s', (.318, .180, -.830))):
    for q, sg in SISI.items(): j = jumbai([np.array(c0) * (sg, 1, 1) + rg.normal(size=3) * (.018, .050, .016) for _ in range(12)], [(sg * .35 + rg.normal() * .2, .25 + rg.normal() * .25, -1) for _ in range(12)], .20, .036, ap, n=5, lengkung=.35, seed=8, acak=.25, warna2=ku, jatuh=(0, .3, -1), profil=pf); h.jala.append(j.kaku(h.r.idx[nm % q]))
T_ = [lerp((0, .900, -2.885), (0, 1.140, -3.045), t) + rg.normal(size=3) * .008 for t in np.linspace(0, 1, 26)]; j = jumbai(T_, [(rg.normal() * .55, .45 + rg.normal() * .4, -.75) for _ in T_], np.linspace(.26, .46, 26), .070, ap, n=7, lengkung=.35, seed=9, acak=.25, warna2=ku, jatuh=(0, .5, -1), profil=pf); j.kaku(h.r.idx['ekor8']); h.jala.append(j)
# ---- gerak
def kum(t, D, R, amp=.10, k=1, dasar=0.):
    for q, sg in SISI.items(): R.update(gab({n: v for n, v in R.items() if n in h.nk_[q]}, {n: euler((amp * np.sin(TAU * k * t / D - .75 * i + (0 if sg > 0 else .5)), sg * (dasar + amp * .9 * np.sin(TAU * k * t / D - .75 * i + 1.3)), 0)) for i, n in enumerate(h.nk_[q])}))
h.klip_diam(4., napas=.007, ekor=.06, toleh=.22, kepala=.05, extra=lambda t, u, R, T: (kum(t, 4., R, .07), R.update(gab(R, {'rahang': h.mulut(.03 + .03 * np.sin(TAU * 2 * u))['rahang'] @ h.mulut(0)['rahang'].T}))))
h.klip_jalan(2., .62, .110, amp=.17, amp_e=.10, naik=.012, guling=.030, geleng=.40, lipat=.8, kepala=.9, extra=lambda t, u, R, T: (kum(t, 2., R, .09, 1), R.update(gab(R, {n: rotx(.022 * np.sin(TAU * 2 * u - .5 * i)) for i, n in enumerate(h.nl)}))))
# terbang: gelombang berjalan dari kepala ke ekor (naik-turun dan kiri-kanan), kaki terlipat sambil mengayuh pelan
RT = h.tulang_badan + h.nl + ['kepala']; PB = {n: h.r.pos[n] for n in h.r.nama}
def arah_ikat(a, b): d = PB[b] - PB[a]; return np.arctan2(d[1], d[2])
PHd = [arah_ikat(RT[i], RT[i + 1]) for i in range(len(RT) - 1)] + [0.]; EKn = ['pinggul'] + h.ne; PHe = [arah_ikat(EKn[i + 1], EKn[i]) for i in range(len(EKn) - 1)] + [np.arctan2(PB['ekor8'][1] - TIP[0], PB['ekor8'][2] - TIP[1])]
SD = np.concatenate([[0], np.cumsum([np.linalg.norm(PB[RT[i + 1]] - PB[RT[i]]) for i in range(len(RT) - 1)])]); SE = np.concatenate([[0], np.cumsum([np.linalg.norm(PB[EKn[i + 1]] - PB[EKn[i]]) for i in range(len(EKn) - 1)])]); LAM = 3.1
def terbang(t):
    D_ = 2.8; u = t / D_; R = {}; P = np.eye(3); gN = lambda s: np.sin(TAU * (u + s / LAM)); gS = lambda s: np.sin(TAU * (u + s / LAM) + 1.1)          # s bertambah ke arah kepala; gelombang berjalan ke ekor
    aN = np.interp(SD, [0, 1.6, 2.6, 3.4], [.50, .42, .26, .10]); aS = np.interp(SD, [0, 1.8, 3.4], [.30, .24, .08]); nk = np.interp(SD, [0, 1.9, 2.5, 3.05, 3.4], [0, .06, .34, .26, .0])
    for i, n in enumerate(RT): th = aN[i] * gN(SD[i]) + nk[i]; ya = aS[i] * gS(SD[i]); W = roty(ya) @ rotx(PHd[i] - th) if n != 'kepala' else roty(ya * .5) @ rotx(-(.02 + .05 * gN(SD[i]))); R[n] = P.T @ W; P = W if n != 'pinggul' else W
    P = R['pinggul']; aE, aT = np.interp(SE, [0, 1.2, 2.8], [.50, .62, .80]), np.interp(SE, [0, 1.2, 2.8], [.30, .42, .60])
    for i, n in enumerate(h.ne, 1): th = aE[i] * gN(-SE[i]); ya = aT[i] * gS(-SE[i]); W = roty(ya) @ rotx(PHe[i] - th); R[n] = P.T @ W; P = W
    for q, sg in SISI.items():
        g = np.sin(TAU * u + (0 if sg > 0 else np.pi)); R['lengan_atas_' + q] = euler((.95 + .16 * g, 0, -sg * .10)); R['lengan_bawah_' + q] = euler((-1.15 - .18 * g, 0, 0)); R['telapak_depan_' + q] = euler((.75 + .15 * g, 0, 0)); R['paha_' + q] = euler((.85 - .16 * g, 0, -sg * .10)); R['betis_' + q] = euler((.55 + .14 * g, 0, 0)); R['telapak_belakang_' + q] = euler((.70, 0, 0))
        for kd in ('d', 'b'): R.update(h.jari_lipat(kd, q, .42 + .06 * g))
    kum(t, D_, R, .13, 1, .35); R['rahang'] = h.mulut(.05)['rahang']; R.update(h.kedipan(t, D_)); W = h.fk(R, {}); c = np.mean([W[n][:3, 3] for n in RT[:7]], 0); return h.fk(R, {'pinggul': np.array([-c[0], .95 - c[1] + .03 * np.sin(TAU * u), 0.])})
h.tambah_klip('Terbang', 2.8, terbang)
def aum(t, u, R, T): kum(t, 4., R, .12, 3); e = jendela(t, 1.0, 3.0, .3); R['kepala'] = R['kepala'] @ euler((0, 0, .035 * e * np.sin(TAU * 7 * t))); R.update(gab(gelombang(h.ne, t, 4., .07, 1, 1, .5, 1.6)))
h.klip_kunci('Mengaum', 4., [(0, {}), (.75, {'leher1': .06, 'leher2': .08, 'leher3': .08, 'kepala': .16, 'T:pinggul': (0, -.02, -.04)}), (1.25, {'dada': -.05, 'leher1': -.10, 'leher2': -.09, 'leher3': -.05, 'kepala': -.24, 'T:pinggul': (0, .01, .05), 'mulut': 1.45}), (2.7, {'dada': -.05, 'leher1': (-.10, .06, 0), 'leher2': (-.09, .06, 0), 'leher3': -.05, 'kepala': (-.20, .10, 0), 'T:pinggul': (0, .01, .05), 'mulut': 1.35}), (3.3, {'leher1': .02, 'kepala': .05, 'mulut': .1}), (4., {})], extra=aum); h.simpan('naga')
