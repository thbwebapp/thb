"""Bunglon (kameleon): badan pipih tegak berpunggung melengkung, jambul kepala, duri punggung dan dagu, mata menara yang bergerak sendiri-sendiri,
kaki penjepit (dua dan tiga jari menyatu), ekor pelilit bergelung, lidah lengket yang melesat menangkap lalat.
Klip: Diam, Jalan, Menjulurkan Lidah."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reptil import *
h = Reptil('Bunglon'); h.sigma = .045                                    # dimodelkan 10x, disimpan skala .1
# ---------------------------------------------------------------- rangka
DP = [(.12, .94, .52), (.40, .62, .40), (.335, .150, .60)]; BL = [(.11, .93, -.50), (.41, .64, -.30), (.335, .150, -.56)]
CE, PH, R0_, R1_ = np.array([.585, -1.60]), np.linspace(-.35, 11.6, 60), .365, .055                          # gelung ekor: pusat (y, z), sudut, jari-jari awal dan akhir
rr = lambda p: R0_ + (R1_ - R0_) * np.clip((p - .2) / 11.4, 0, 1) ** .85; gel_ = lambda p: (CE[0] + rr(p) * np.cos(p), CE[1] - rr(p) * np.sin(p))
ek = [(.975, -.82), (.985, -1.08), (.975, -1.34)] + [gel_(p) for p in np.linspace(.25, 10.9, 17)]
h.rangka_reptil((1.00, -.52), [(1.05, -.10), (1.06, .22)], (1.06, .50), [(1.12, .72)], (1.20, .88), (1.180, .915), ek, DP, BL)
# ---------------------------------------------------------------- tubuh
M = Medan(); bd = lorong([((.975, -.90), .100, .120, .115), ((.990, -.70), .145, .215, .190), ((1.03, -.40), .185, .320, .300), ((1.07, -.05), .200, .365, .365), ((1.065, .28), .190, .345, .345), ((1.065, .54), .160, .295, .265), ((1.11, .74), .132, .235, .195), ((1.18, .92), .120, .190, .130)], (.10, .06)); M.tambah(bd, .03, h.ruas_bobot(h.tulang_badan + h.nl, (0, 1.20, .88), .5))
TE = [((.975, -.72), .125), ((.985, -1.00), .105), ((.980, -1.25), .092)] + [(gel_(p), r) for p, r in zip(np.linspace(-.05, 11.6, 30), np.interp(np.linspace(0, 1, 30), [0, .3, .7, 1], [.084, .066, .040, .018]))]
et = lorong([(c, r * .92, r) for c, r in TE], (.06, .02), n=170); M.tambah(et, .05, h.ruas_bobot(['pinggul'] + h.ne, (0, *gel_(11.7)), .5))
for kode, B in (('d', [((.09, .97, .53), .115), ((.24, .80, .47), .078), ((.395, .625, .405), .056), ((.375, .42, .49), .056), ((.345, .22, .575), .041), ((.335, .140, .602), .045)]), ('b', [((.08, .96, -.52), .135), ((.24, .80, -.40), .090), ((.405, .645, -.305), .060), ((.38, .43, -.42), .058), ((.345, .23, -.53), .042), ((.335, .140, -.562), .046)])):
    for q, sg in SISI.items(): M.tambah(urat([cr_x(b[0], sg) for b in B], [b[1] for b in B]), .05, h.tag_sebar(kode, q, B[-1][0])); M.tambah(elips(cr_x((.335, .085, B[-1][0][2] + .012), sg), (.066, .055, .070)), .030, 'telapak_%s_%s' % ('depan' if kode == 'd' else 'belakang', q))
# kepala: moncong, jambul (kaska), rigi samping, dudukan mata menara
A = Moncong(h, M, [((1.235, .84), .150, .215, .050), ((1.230, 1.00), .182, .215, .036), ((1.215, 1.18), .176, .190, .030), ((1.200, 1.34), .146, .150, .028), ((1.188, 1.48), .106, .100, .026, 2.1), ((1.182, 1.56), .076, .070, .024, 2.2)], [((1.170, .90), .150, .038, .105), ((1.174, 1.06), .160, .022, .108), ((1.172, 1.24), .148, .020, .088), ((1.166, 1.40), .112, .018, .062), ((1.163, 1.515), .074, .017, .042)], .36, .05, bulat=(.08, .045), bulat_b=(.07, .040), rongga_a=((0, 1.186, 1.34), (.092, .013, .17)), rongga_b=((0, 1.188, 1.33), (.092, .013, .16)), rapat=.0); A.s = .032
M.tambah(prisma(poli_bulat([(1.34, 1.27), (1.10, 1.47), (.80, 1.70), (.62, 1.79), (.55, 1.74), (.58, 1.30), (.90, 1.18)], [.05, .10, .10, .05, .05, .10, .05], 4), -.040, .040, .030, 'x'), .085, 'kepala')
dua(lambda sg: M.tambah(urat([cr_x(p, sg) for p in ((.050, 1.228, 1.560), (.098, 1.296, 1.390), (.148, 1.420, 1.205), (.150, 1.482, 1.040), (.108, 1.580, .860), (.040, 1.725, .672))], [.014, .022, .028, .026, .024, .018]), .030, 'kepala'))
M.tambah(elips((0, 1.365, 1.180), (.150, .085, .170), rotx(.30)), .05, 'kepala'); M.tambah(lorong([((1.27, 1.04), .158, .19, .17), ((1.42, .94), .140, .17, .15), ((1.57, .815), .096, .125, .115), ((1.71, .690), .038, .06, .06)], (.05, .02), n=30), .05, 'kepala')
CM = np.array([.128, 1.318, 1.150]); RM = .118; AM = satuan((.93, .10, .36))
dua(lambda sg: M.tambah(torus(cr_x(CM + AM * .010, sg), RM * .96, .024, cr_x(AM, sg)), .030, 'kepala')); dua(lambda sg: M.kurang(elips(cr_x(CM, sg), (RM * 1.015,) * 3), .008)); dua(lambda sg: M.kurang(elips(cr_x((.062, 1.236, 1.572), sg), (.012, .010, .014)), .006))
# ---------------------------------------------------------------- warna dan sisik
hj, hj2, tos, kn, pth, or_, tua = lin('#4fa23a'), lin('#2f7a3c'), lin('#2aa39a'), lin('#c9d64a'), lin('#e9f0d8'), lin('#d9702a'), lin('#1f4a2c')
def pola(P):
    x, y, z = P.T; v = fbm(P / .30, 3, 4); sb, xb, yb = posisi_lorong(bd, P); st, xt, yt = posisi_lorong(et, P); ekr = ss((-z - .72) / .16); kep = ss((z - .80) / .12); return x, y, z, v, sb, yb, st, ekr, kep
def warna(P, N, px, info):
    x, y, z, v, sb, yb, st, ekr, kep = pola(P); n = len(P); f = fbm(P / .055, 3, 9); kaki_ = ss((np.abs(x) - .205) / .05) * (y < .90); bdn = (1 - ekr) * (1 - kep) * (1 - kaki_)
    w = campur(np.tile(hj, (n, 1)), hj2, np.clip(.35 + .8 * v, 0, 1)); g = (z + .10 * np.sin(yb * 7) + .05 * v) / .285; b = np.abs(g % 1 - .5) * 2; w = campur(w, tos, ss((b - .52 + .22 * f) / .22) * bdn * .92); w = campur(w, kn, ss((.30 - b + .22 * f) / .2) * bdn * ss((.30 - yb) / .14) * .80); w = campur(w, kn, ss((-yb - .20 + .05 * v) / .12) * bdn * .75)
    ls = np.exp(-((yb - .055 - .012 * np.sin(z * 16)) / .036) ** 2) * ss((z + .62) / .15) * ss((.80 - z) / .12) * (1 - kaki_); w = campur(w, pth, np.clip(ls * (1.05 + .5 * f), 0, 1) * .95)
    q1, q2, c = voronoi(P / .115, 7, .85); bt = ss((.30 - q1) / .10) * (c > .62) * bdn * ss((.26 - np.abs(yb)) / .1); w = campur(w, or_, bt * .85)
    be = np.abs((st * 15 + .1 * v) % 1 - .5) * 2; w = campur(w, campur(np.tile(tos, (n, 1)), hj2, np.clip(.5 + v, 0, 1)), ekr * .85 * ss((be - .42) / .15)); w = campur(w, kn, ekr * .70 * ss((.34 - be) / .15))
    bk = np.abs((y / .19 + .25 * v) % 1 - .5) * 2; w = campur(w, campur(np.tile(hj2, (n, 1)), tos, .45), kaki_ * ss((bk - .5) / .18) * .85); w = campur(w, kn, kaki_ * ss((.32 - bk) / .15) * .55)
    kk = kep * (1 - kaki_); w = campur(w, campur(np.tile(tos, (n, 1)), hj, np.clip(.5 + v * 1.2, 0, 1)), kk * .75); e = np.linalg.norm(P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]) - CM, axis=1); sud = np.arctan2(y - CM[1], z - CM[2]); jr = np.abs(np.sin(sud * 4)) ; w = campur(w, or_, kk * ss((.255 - e) / .05) * ss((jr - .72) / .15) * .75); w = campur(w, kn, kk * ss((y - 1.50 + .06 * f) / .10) * .55)
    bb = np.exp(-((y - 1.183 - .02 * (z - 1.3)) / .026) ** 2) * ss((z - .98) / .10); w = campur(w, pth, bb * .80); w = campur(w, kn, kk * ss((1.13 - y) / .05) * .6)
    r = A.cat(P, N, dict(warna=w * (1 + .10 * f)[:, None], kasar=np.full(n, .52), bulu=1.), dalam='#d78a86', bibir='#4a5a34', tebal_bibir=.30); return r
c1, t1 = kat_sisik(warna, sk=.030, kasar=.50, relief=.0060, kontras=.42, acak=.45, tepi=.16)
def benjol(P): q1, q2, c = voronoi(P / .085, 11, .9); return .010 * np.sqrt(np.clip(1 - (q1 / .30) ** 2, 0, 1)) * (c > .45) * (P[:, 1] > .55)
h.kulit(M, .0165, 13500, c1, lambda P: t1(P) + benjol(P), halus_bobot=8, fokus=[((0, 1.30, 1.15), .55, 1.7)], sisa=.004)
# ---------------------------------------------------------------- jari penjepit: dua kelompok berhadapan, kuku runcing
kj = kat_sisik(lambda P, N, px, info: campur(np.tile(hj2, (len(P), 1)), kn, np.clip(.45 + .9 * fbm(P / .08, 3, 2), 0, 1)), sk=.024, kasar=.5, relief=.0035, kontras=.4)
h.jari('d', (.337, .052, .610), (-.95, -.55, -.15, 1.05, 1.50), (.150, .170, .155, .165, .150), .0360, kj[0], (.056, .0120), kj[1], '#d9cfae', uj=.80); h.jari('b', (.337, .052, -.548), (-1.10, -.65, .45, .88, 1.30), (.150, .165, .155, .170, .155), .0360, kj[0], (.056, .0120), kj[1], '#d9cfae', uj=.80)
# ---------------------------------------------------------------- duri punggung, dagu, ekor
def duri_ikut(p, arah, L, r, bobot, cat, condong=(0, 0, -.35)):
    a = satuan(np.asarray(arah, float)); e = satuan(a + np.array(condong)); W = bobot(np.atleast_2d(p)); h.b.tambah(duri([p - a * r * .8, p + a * L * .45, p + e * L], r, r * .10, 7, 3), cat, tulang=(lambda V, W=W: np.tile(W, (len(V), 1))), kepadatan=.8)
cdr = lambda P, N, px, info: dict(warna=np.clip(campur(np.tile(kn, (len(P), 1)), pth, .5) * (1 + .12 * fbm(P / .03, 3, 3))[:, None], 0, 1), kasar=np.full(len(P), .5), logam=np.zeros(len(P)))
def puncak(jl, s_): k = np.interp(s_, jl.s, np.arange(len(jl.pusat))); a = min(int(k), len(jl.pusat) - 2); f = k - a; c = lerp(jl.pusat[a], jl.pusat[a + 1], f); Y = satuan(lerp(jl.ats[a], jl.ats[a + 1], f)); j = lerp(jl.jari[a], jl.jari[a + 1], f); return c, Y, j
bb_ = h.ruas_bobot(h.tulang_badan + h.nl, (0, 1.20, .88), .5); be_ = h.ruas_bobot(['pinggul'] + h.ne, (0, *gel_(11.7)), .5)
for i, s_ in enumerate(np.linspace(.06, .80, 27)): c, Y, j = puncak(bd, s_); p = tempel((c + Y * j[1])[None], M, 4, detail=False)[0]; duri_ikut(p, Y, .070 * np.interp(s_, [0, .15, .5, .85], [.45, .75, 1.05, .9]) * (1 if i % 2 else .80), .0190, bb_, cdr)
for i, s_ in enumerate(np.linspace(.075, .33, 12)): c, Y, j = puncak(et, s_); Y = -Y if (Y @ np.array([0, c[1] - CE[0], c[2] - CE[1]]) < 0 and s_ > .2) else (Y if Y[1] > 0 or s_ > .2 else -Y); duri_ikut(c + Y * j[1] * .98, Y, .034 * (1 - i / 16), .0125, be_, cdr, (0, 0, 0))
for i, z_ in enumerate(np.linspace(1.00, 1.46, 9)): p = tempel(np.array([[0, 1.02, z_]]), Medan().tambah(lorong([((1.170, .90), .150, .038, .105), ((1.174, 1.06), .160, .022, .108), ((1.172, 1.24), .148, .020, .088), ((1.166, 1.40), .112, .018, .062), ((1.163, 1.515), .074, .017, .042)], (.07, .040))), 5, detail=False)[0]; p = np.array(A.J(tuple(p))); W = lambda V: np.eye(len(h.r.nama))[[h.r.idx['rahang']] * len(V)]; duri_ikut(p, A.J.R @ np.array([0, -1., 0]), .052 * (1 - .05 * i), .0135, W, cdr, (0, 0, -.3))
# ---------------------------------------------------------------- mata menara
pm = [(0, -.110), (.060, -.100), (.100, -.062), (.117, -.012), (.1165, .022), (.106, .056), (.086, .086), (.064, .104), (.049, .112), (.042, .1125), (.037, .107), (.034, .098), (0, .092)]
def cat_menara(sg):
    c, a = cr_x(CM, sg), cr_x(AM, sg)
    def f(P, N, px, info):
        Q = P - c; u = Q @ a; r = np.linalg.norm(Q - u[:, None] * a, axis=1); e = np.cross((0, 1., 0), a); th = np.arctan2(Q @ np.cross(a, e), Q @ e); n = len(P); d1, d2, k = voronoi(P / .020, 4, .5); w = campur(np.tile(hj, (n, 1)), tos, ss((r - .05) / .05) * .6); w = campur(w, or_, ss((np.abs(np.sin(th * 5)) - .66) / .2) * ss((r - .040) / .02) * .75); w = campur(w, kn, np.exp(-((r - .050) / .010) ** 2) * .8); w = w * (.72 + .28 * np.clip((d2 - d1) / .14, 0, 1) + .2 * (k - .5))[:, None]; w = campur(w, lin('#0f0c08'), ss((.041 - r) / .003) * (u > 0)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .5), logam=np.zeros(n))
    return f
for q, sg in SISI.items():
    c, a = cr_x(CM, sg), cr_x(AM, sg); tl = 'mata_' + q; h.r.tulang(tl, 'kepala', c); tg_ = lambda P, c=c, a=a: (lambda Q: (lambda u, r: .0022 * np.cos(r / .0125 * TAU) * ss((.112 - r) / .02) * ss((r - .045) / .01) + .0020 * (lambda d: np.clip((d[1] - d[0]) / .2, 0, 1))(voronoi(P / .020, 4, .5)))(Q @ a, np.linalg.norm(Q - (Q @ a)[:, None] * a, axis=1)))(P - c)
    h.b.tambah(bubut(pm, 30, c, a, tajam=70), cat_menara(sg), tulang=tl, kepadatan=1.7, tinggi=tg_, bayang=False)
    def bola_m(P, N, px, info, c=c, a=a): Q = P - c; r = np.linalg.norm(Q - (Q @ a)[:, None] * a, axis=1); n = len(P); w = np.tile(lin('#c8902a'), (n, 1)) * (1 + .3 * derau(P / .004, 3))[:, None]; w = campur(w, lin('#070504'), ss((.0215 - r) / .002)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .05), logam=np.zeros(n))
    h.b.tambah(bola(.040, c + a * .078, 18, 11, ke := np.stack([np.cross(satuan(np.cross((0, 1., 0), a)), a) * -1, a, satuan(np.cross((0, 1., 0), a))], 1)), bola_m, tulang=tl, kepadatan=2.2, bayang=False)
# ---------------------------------------------------------------- lidah lengket: memanjang lewat baur bobot dua tulang
YL_, ZL0, ZL1 = 1.146, 1.06, 1.430; h.tulang('lidah', 'kepala', (0, YL_, ZL0)); h.tulang('lidah_ujung', 'lidah', (0, YL_, ZL1)); nl_ = 40; zz = np.concatenate([np.linspace(ZL0, ZL1 - .055, nl_), ZL1 - .055 + .085 * np.linspace(.12, 1, 9)]); tt = np.clip((zz - ZL0) / (ZL1 - .055 - ZL0), 0, 1); jr = np.concatenate([np.interp(np.linspace(0, 1, nl_), [0, .1, .85, 1], [.024, .024, .019, .021]), np.array([.027, .033, .036, .036, .034, .031, .026, .018, .006])])
jl = sapu([(0, YL_, z) for z in zz], lingkaran(1., 14), skala=jr, tajam=80, ujung=False)
def bobot_l(V): u = np.clip((V[:, 2] - ZL0) / (ZL1 - .055 - ZL0), 0, 1); W = np.zeros((len(V), len(h.r.nama))); W[:, h.r.idx['lidah']] = 1 - u; W[:, h.r.idx['lidah_ujung']] = u; return W
q = Jala(jl.V, jl.F, jl.N, Bahan('lidah', '#d9717c', .26, 0.)); q.tulang = bobot_l; h.b.bening.append(q)                 # tanpa bayangan celah karena tersimpan di dalam mulut
# ---------------------------------------------------------------- lalat (hanya tampak saat berburu)
PL = np.array([0, 1.12, 3.40]); h.tulang('lalat', 'pinggul', PL); h.pasang('sayap_%s', 'lalat', PL + (.030, .040, .010)); gl = polos('#1f2a30', .25, .35, .15, .02)
h.tambah_lalat = [h.b.tambah(j, c, tulang='lalat', kepadatan=.8, bayang=False) for j, c in ((bola((.048, .046, .060), PL + (0, 0, 0), 14, 9), gl), (bola((.045, .043, .075), PL + (0, -.008, .100), 14, 9), polos('#2f4a45', .22, .4, .2, .02, motif=[(lambda P, info: np.abs(((P[:, 2] - PL[2]) / .036) % 1 - .5) - .16, '#121a1a')])), (bola((.036, .034, .030), PL + (0, .006, -.075), 12, 7), gl))]
for s in (-1, 1): h.b.tambah(bola((.020, .024, .022), PL + (s * .024, .012, -.082), 12, 7), polos('#8c2015', .2), tulang='lalat', kepadatan=.8, bayang=False); [h.b.tambah(sapu([PL + (s * .025, -.030, z * .5), PL + (s * .080, -.030, z), PL + (s * .105, -.095, z * 1.35)], lingkaran(.0045, 5)), gl, tulang='lalat', kepadatan=.4, bayang=False) for z in (-.050, .005, .060)]
bs = Bahan('sayap', '#dfe9ee', .15, 0., tembus=.42, dua_sisi=True)
for q, sg in SISI.items():
    P2 = np.asarray(haluskan_jalur([(0, 0), (.045, -.030), (.120, -.020), (.165, .040), (.140, .090), (.070, .070), (.015, .030)], 4, True)); o = h.r.pos['sayap_' + q]; V = np.array([o + (sg * a, .004, b) for a, b in P2] + [o + (sg * .085, .012, .030)]); m = len(P2); F = np.array([(i, (i + 1) % m, m) for i in range(m)]); N = normal_jala(V, F); s_ = 1 if N[:, 1].mean() > 0 else -1; j = Jala(V, F[:, ::s_], N * s_, bs); j.tulang = 'sayap_' + q; h.b.bening.append(j)
h.rakit(1408, 1024, q=80)
# ---------------------------------------------------------------- gerak
OFF = {'lalat': np.eye(3) * .001}; SB = -(PL - h.r.pos['pinggul'])                                          # lalat disimpan mengecil di dalam badan
def mata_(k, dp, at): """k: 'kiri'/'kanan'; dp = putar ke depan (rad), at = ke atas."""; sg = SISI[k]; return roty(-sg * dp) @ putar(np.cross(cr_x(AM, sg), (0, 1., 0)), at)
def loncat(t, K):
    """Gerak mata menara: diam lalu berpindah cepat. K = [(t, depan, atas)]."""
    tk = [k[0] for k in K]; i = max(int(np.searchsorted(tk, t, side='right')) - 1, 0); a = K[i]; b = K[i - 1] if i else K[-1]; u = float(ss((t - a[0]) / .22)) if i else 1.; return tuple(b[j] + (a[j] - b[j]) * u for j in (1, 2))
KI = [(0, 0, 0), (.7, .55, .25), (1.7, -.35, -.20), (2.9, .20, .35), (3.8, -.10, -.30), (4.6, 0, 0)]; KA = [(0, .1, 0), (1.1, -.40, .30), (2.2, .60, -.15), (3.3, .10, -.35), (4.3, -.25, .15), (5.0, .1, 0)]
def ekor_(R, t, D, a=.012, k=1): 
    for i, n in enumerate(h.ne[2:]): R[n] = R.get(n, np.eye(3)) @ rotx(a * np.sin(TAU * k * t / D - .22 * i))
def ex_diam(t, u, R, T): R['mata_kiri'], R['mata_kanan'] = mata_('kiri', *loncat(t, KI)), mata_('kanan', *loncat(t, KA)); R.update(OFF); T['lalat'] = SB; ekor_(R, t, 6.); T['pinggul'] = T.get('pinggul', np.zeros(3)) + np.array([0, .006 * np.sin(TAU * 3 * u), .018 * np.sin(TAU * 2 * u)]); R['pinggul'] = rotz(.022 * np.sin(TAU * 2 * u + .6))
h.klip_diam(6., napas=.006, ekor=0., toleh=.10, kepala=.02, extra=ex_diam)
KJ = [(0, .30, 0), (.8, .55, -.2), (1.7, .1, .2), (2.4, .30, 0)]; KJ2 = [(0, .2, 0), (.5, -.2, .25), (1.3, .6, -.1), (2.2, .2, 0)]
def ex_jalan(t, u, R, T): R['mata_kiri'], R['mata_kanan'] = mata_('kiri', *loncat(t, KJ)), mata_('kanan', *loncat(t, KJ2)); R.update(OFF); T['lalat'] = SB; ekor_(R, t, 2.8, .020); T['pinggul'] = T['pinggul'] + np.array([.018 * np.sin(TAU * u), .010 * np.cos(TAU * 2 * u), .030 * np.sin(TAU * 4 * u)])
h.klip_jalan(2.8, .46, .15, amp=.055, amp_e=0., guling=.035, geleng=.30, lipat=.75, extra=ex_jalan)
JT = ZL1; jauh = PL[2] - ZL1 - .055
def lidah_(t):
    """Jarak julur lidah: melesat 0,09 detik, menempel, lalu tertarik."""
    if t < 1.55: return 0.
    if t < 1.64: return jauh * float(ss((t - 1.55) / .09)) 
    if t < 1.74: return jauh * (1 + .012 * np.sin((t - 1.64) * 60) * np.exp(-(t - 1.64) * 20))
    return jauh * (1 - float(ss((t - 1.74) / .42))) if t < 2.16 else 0.
def ex_lidah(t, u, R, T):
    D = 4.6; f = jendela(t, .55, 2.3, .28); g = lambda K, a: tuple((1 - f) * K[i] + f * a[i] for i in (0, 1)); R['mata_kiri'], R['mata_kanan'] = mata_('kiri', *g((0, 0), (1.02, -.10))), mata_('kanan', *g((.1, 0), (1.02, -.10))); ekor_(R, t, D, .015); L = lidah_(t); T['lidah_ujung'] = np.array([0, 0, L]); T['lidah'] = np.array([0, -.030 * jendela(t, 1.32, 2.12, .12), 0]); R['lidah'] = rotx(.0)
    W = h.r.fk(R, T); K = W['kepala']; uj = (K @ np.append(h.r.pos['lidah'] - h.r.pos['kepala'] + T['lidah'] + np.array([0, 0, ZL1 - ZL0 + L + .055]), 1))[:3]; Wp = W['pinggul']
    if t < 1.64: a = float(ss(t / 1.15)); p = PL + np.array([1.5 * (1 - a) + .05 * np.sin(6 * t) * (1 - f), .55 * (1 - a) + .035 * np.sin(9 * t), .3 * (1 - a)]); u_ = float(ss((t - 1.50) / .10)); p = p * (1 - u_) + (uj + (0, 0, .0)) * u_
    else: p = uj
    s = float(ss(t / .30)) * (1 - float(ss((t - 2.02) / .10))); T['lalat'] = Wp[:3, :3].T @ (p - Wp[:3, 3]) - (PL - h.r.pos['pinggul']); R['lalat'] = Wp[:3, :3].T * max(s, .001)
    if t > 2.3: T['lalat'] = np.zeros(3)
    k = np.sin(TAU * 9 * t) * (t < 1.62); R['sayap_kiri'], R['sayap_kanan'] = rotz(.30 * k + .2), rotz(-.30 * k - .2)
SP = {'T:pinggul': (0, -.02, -.10), 'dada': .03, 'leher1': (.02, 0, 0), 'kepala': (-.01, 0, 0)}
h.klip_kunci('Menjulurkan Lidah', 4.6, [(0, {}), (.9, SP), (1.28, {**SP, 'mulut': 0}), (1.48, {'T:pinggul': (0, 0, .03), 'leher1': (-.02, 0, 0), 'kepala': (-.05, 0, 0), 'mulut': 1.}), (1.60, {'T:pinggul': (0, .01, .09), 'leher1': (-.03, 0, 0), 'kepala': (-.05, 0, 0), 'mulut': 1.1}), (2.10, {'T:pinggul': (0, 0, .02), 'kepala': (-.04, 0, 0), 'mulut': .85}), (2.30, {'mulut': 0}), (2.55, {'mulut': .30, 'kepala': (-.05, 0, 0)}), (2.80, {'mulut': 0}), (3.05, {'mulut': .28, 'kepala': (-.04, 0, 0)}), (3.30, {'mulut': 0}), (3.55, {'mulut': .15, 'kepala': (-.06, 0, 0)}), (3.8, {'mulut': 0}), (4.6, {})], extra=ex_lidah)
print('segitiga', sum(len(j.F) for j in h.jala)); h.simpan('bunglon', 'Bunglon', skala=.1)
