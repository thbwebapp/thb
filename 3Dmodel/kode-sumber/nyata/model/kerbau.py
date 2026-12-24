"""Kerbau rawa: kulit kelabu gelap berbulu jarang, kalung putih di leher, tanduk sabit besar, kaki bawah pucat, mulut bisa membuka. Klip: Diam, Jalan, Merumput, Melenguh."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from ungulata import *
h = Ungulata('Kerbau'); h.sigma = .035
D = [(.195, .90, .52), (.212, .70, .36), (.188, .378, .425), (.182, .150, .408), (.182, .005, .505)]; B = [(.165, .99, -.56), (.222, .72, -.39), (.182, .458, -.72), (.176, .150, -.685), (.176, .005, -.580)]
TH, L = .52, .545; O = np.array([0, 1.165, .955]); d_, up_ = np.array([0, -np.sin(TH), np.cos(TH)]), np.array([0, np.cos(TH), np.sin(TH)])
K = lambda x, u, v: O + L * (np.array([x, 0, 0]) + v * up_ + u * d_); k2 = lambda u, v: tuple(K(0, u, v)[1:]); RH = np.stack([[1., 0, 0], up_, d_], 1)
M = h.bangun((1.03, -.60), (1.06, -.18), (1.02, .24), [(1.04, .54), (1.09, .78)], (1.155, .960), k2(.10, -.13), [(1.215, -.835), (1.115, -.915), (.93, -.94), (.72, -.945), (.53, -.94)], (.18, 1.15, .40), D=D, B=B, g=.0365, gb=.0345, atas=.84, atas_b=.74, telinga=tuple(K(.165, .07, .015)), belikat=.95,
    badan=[((.985, -.66), .245, .262, .285, 2.2), ((.965, -.47), .318, .290, .365, 2.3), ((.930, -.18), .368, .318, .425, 2.2), ((.915, .10), .366, .338, .425, 2.15), ((.925, .34), .305, .360, .405, 2.0), ((.945, .52), .235, .318, .360)], leher=[((.955, .44), .185, .30, .32), ((1.000, .68), .140, .215, .265), ((1.075, .86), .115, .160, .190), ((1.130, .955), .108, .120, .140)], bulat=(.19, .14), k_leher=.10,
    otot=[((.200, 1.190, -.49), (.060, .036, .085), None, .07), ((.145, 1.115, -.775), (.045, .045, .05), None, .07), ((0, .74, .66), (.030, .15, .15), (.5, 0, 0), .07), ((0, .66, .50), (.13, .11, .14), None, .10), ((.0, 1.262, .22), (.075, .045, .24), None, .07)])
# kepala: rahang atas dan bawah terpisah supaya mulut benar-benar membuka
S_ = lambda q: [(k2(u, v), rx * L, ra * L, rb * L, *p) for u, v, rx, ra, rb, *p in q]
A = Moncong(h, M, S_([(.00, .000, .165, .095, .140), (.13, .012, .190, .120, .170), (.30, .010, .184, .126, .140), (.48, .004, .158, .118, .090), (.66, .000, .146, .110, .070, 2.2), (.82, -.006, .158, .106, .062, 2.3), (.925, -.010, .162, .098, .056, 2.3)]),
    S_([(.17, -.140, .124, .050, .110), (.34, -.146, .120, .050, .092), (.52, -.134, .106, .044, .076), (.70, -.120, .098, .030, .064, 2.2), (.84, -.112, .106, .024, .056, 2.3), (.905, -.110, .100, .022, .048, 2.3)]), .20, .055, bulat=(.05 * L, .080 * L), bulat_b=(.05 * L, .070 * L),
    bibir_a=[tuple(K(x, u, v)) for x, u, v in ((.022, 1.000, -.064), (.088, .975, -.068), (.134, .895, -.073), (.140, .770, -.080), (.130, .640, -.090))], ra=np.array([.020, .021, .020, .018, .015]) * L, bibir_b=[tuple(K(x, u, v)) for x, u, v in ((.020, .968, -.098), (.080, .942, -.100), (.118, .860, -.102), (.124, .740, -.106), (.120, .640, -.110))], rb=np.array([.017, .018, .016, .015, .013]) * L, rapat=.03, kr=.020)
for (u, v, rx, ry, rz), R in (((.830, -.080, .096, .024, .128), np.eye(3)), ((.815, -.094, .090, .022, .124), A.J.R)):                                                                # rongga mulut searah kepala
    c = K(0, u, v); c = c if R is not A.J.R else np.asarray(A.J(c)); e = elips(c, (rx * L, ry * L, rz * L), R @ RH); M.kurang(e, A.s * .3); A.rongga.tambah(e)
A.ada = True
E = lambda x, u, v, rx, rv, ru, k_=.03, tg='kepala', Rx=None: M.tambah(elips(K(x, u, v), (rx * L, rv * L, ru * L), RH if Rx is None else RH @ Rx), k_ * L, tg)
MX, MU, MV, MR = .186, .345, .054, .042
def _sisi(sg):
    E(sg * .118, .20, -.095, .062, .115, .135, .05); E(sg * .098, .44, -.112, .052, .078, .205, .045); E(sg * (MX - MR * 1.05), MU, MV, MR * 1.30, MR * 1.35, MR * 1.8, .035); E(sg * (MX - MR * .70), MU + MR * .1, MV + MR * 1.10, MR * 1.0, MR * .5, MR * 1.4, .022); E(sg * .082, .955, .020, .055, .054, .050, .03)
    M.kurang(elips(K(sg * (MX + MR * .12), MU, MV), (MR * 1.02 * L, MR * .92 * L, MR * 1.15 * L), RH), .010 * L); M.kurang(elips(K(sg * .094, 1.000, .030), (.027 * L, .019 * L, .034 * L), RH @ rotz(sg * .5)), .012 * L)
dua(_sisi); dua(lambda sg: E(sg * .100, .015, .060, .080, .075, .095, .05)); E(0, .975, .012, .118, .062, .048, .03); E(0, -.005, .075, .115, .060, .075, .05)                                                      # cuping hidung dan ubun-ubun
h.mt = (MX, MU, MV, MR); h.L, h.RK, h.OK, h.k3 = L, RH, O, K; h.lubang_, h.hidung_ = (.094, 1.000, .030, .027, .019, .034), (.124, .075, .050, .955, .010)
ab, gl, pc, mr = lin('#4a433e'), lin('#26211e'), lin('#a3968a'), lin('#7b6a62')
lipat = lambda P: -.0045 * np.exp(-(derau(P * (1, .35, 1) / .085, 6) / .15) ** 2) * ss((P[:, 2] - .46) / .10) * ss((.86 - P[:, 2]) / .08) * ss((P[:, 1] - .62) / .1) - .004 * np.exp(-(derau(P * (.4, 1, .4) / .06, 9) / .10) ** 2) * ss((.62 - P[:, 1]) / .1) * ss((P[:, 1] - .22) / .08)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .30, 3, 3); g = fbm(P / .06, 3, 8); w = campur(np.tile(ab, (n, 1)) * (1 + .16 * v)[:, None], gl, np.clip(ss((N[:, 1] - .1) / .9) * .45 + .25 * g, 0, .7)); w = campur(w, mr, np.clip(ss((-N[:, 1] - .2 + .1 * v) / .5) * .55 * (y > .45), 0, .6)); w = campur(w, pc, ss((.40 + .05 * v - y) / .12) * ss((y - .10) / .05) * .80); w = campur(w, gl, ss((.115 - y) / .03) * .6)
    dp = ss((N[:, 2] * .55 - N[:, 1] * .85 - .20) / .25) * (z < .96); sb = lambda a, b, l: np.exp(-(((z * .80 + (1.00 - y) * .62) - a - .05 * np.abs(x)) / b) ** 2) * l; w = campur(w, lin('#cdc2b4'), np.clip((sb(.640, .024, 1.) + sb(.800, .017, .8)) * dp * ss((y - .60) / .10), 0, 1) * (.80 + .2 * g))                              # kalung putih khas kerbau rawa
    X, U, V = h.uv_kepala(P); kp = (z > .90) & (y > .55); w = campur(w, pc, ss((.055 - np.abs(U - .845)) / .03) * kp * ss((V + .10) / .06) * .35); w = campur(w, pc, np.exp(-(((np.abs(X) - MX) / .05) ** 2 + ((U - MU - .015) / .075) ** 2 + ((V - MV + .055) / .030) ** 2)) * kp * .5); w, m = h.cat_kepala(P, w, '#151010'); mc = ss((U - .90) / .05) * kp; w = campur(w, gl * .8, mc * (1 - m) * .75)
    r = A.cat(P, N, dict(warna=w, kasar=np.where(m > .5, .46 + .10 * derau(P / .004, 5), .66 - .06 * g), bulu=1 - np.maximum(m, mc * .7)), dalam='#8f4f50', bibir='#1c1514', tebal_bibir=.55); return r
cat, tg = kat_bulu(warna, sk=.0042, kontras=.24, kaki=lambda P: ss((.72 - P[:, 1]) / .15), panjang=8, relief=.0012, bercak=.12); h.kulit(M, .0100, 17000, cat, lambda P: tg(P) + lipat(P), halus_bobot=10, fokus=[(K(0, .6, 0), .42, 2.0)], sisa=.003)
h.kuku(.066, .070, .062, .088, .016, '#2c2623'); pasang_telinga(h, tuple(K(.150, .050, .010)), (1, -.16, -.30), .215, [(0, .060), (.3, .118), (.62, .110), (.86, .060), (1, .008)], [(0, 3.0), (.35, 1.9), (1, .8)], (.10, -.30, 1), .0075, '#3a332f', '#574740', lentik=.06, sk=.0040)
# tanduk sabit: penampang pipih bergelang, menyapu ke samping lalu ke belakang-atas
c = K(.030, .020, .072); T = np.array([c, c + (.075, .012, -.006), c + (.170, .034, -.030), c + (.275, .054, -.100), c + (.365, .086, -.210), c + (.412, .146, -.330), c + (.402, .232, -.432), c + (.350, .308, -.490)]); hp = haluskan_jalur(T, 12); tt = np.linspace(0, 1, len(hp)); jt = .0545 * (1 - tt) ** .60 * (1 + .040 * np.sin(tt * 120) * (tt < .72) * ss((tt - .12) / .08)) + .0014
h.keras(sapu(hp, lingkaran(1., 18, (1.22, .74)), skala=jt, tajam=80), cat_tanduk('#5a4f45', '#1f1a17', sk=.012, titik=c, panjang=.62, kasar=.52), 'kepala', dua=True)
e = lorong([((1.165, -.76), .056, .052), ((1.135, -.86), .040, .038), ((1.02, -.925), .024, .024), ((.86, -.940), .017, .017), ((.70, -.945), .013, .013), ((.58, -.942), .011, .011)], (.02, .02)); h.lentur(dari_medan(Medan().tambah(e), .008, 700), kat_bulu(lambda P, N, px, info: np.tile(ab * .9, (len(P), 1)), sk=.004, kaki=lambda P: np.ones(len(P)))[0], h.ne, (0, .40, -.94))
h.mata_kuku(iris='#2e1a0e', kelopak='#2b2421', tutup=.46, bawah=.32); A.gigi(None, (), (), None, [(K(x, u, -.112), .018, .0078) for x, u in ((.013, .945), (.040, .940), (.066, .926))], (), '#e2d6b8')
A.lidah([(k2(.72, -.112), .036, .008, .012), (k2(.82, -.106), .042, .009, .012), (k2(.89, -.104), .034, .008, .010)], '#8d5a5e', bulat=(.02, .02)); h.rakit(1536, 1024)
rg = np.random.default_rng(5); T_ = [lerp((0, .66, -.945), (0, .52, -.940), rg.random()) + rg.normal(size=3) * .005 for _ in range(28)]; j = jumbai(T_, [(rg.normal() * .15, -1, rg.normal() * .15) for _ in range(28)], .17, .028, '#1a1615', n=4, lengkung=.6, seed=7, acak=.2, warna2='#2f2825', profil=([0, .2, .6, 1], [.6, 1, .9, .15])); j.kaku(h.r.idx['ekor5']); h.jala.append(j)
j = jumbai([K(rg.uniform(-.085, .085), rg.uniform(-.03, .05), .128) for _ in range(20)], [(rg.uniform(-.45, .45), .15, 1) for _ in range(20)], .085, .018, '#2a2321', n=3, lengkung=.6, seed=9, jatuh=(0, -1, .8), warna2='#4a3f38'); h.jala.append(j.kaku(h.r.idx['kepala']))
# bulu tengkuk jarang
cr = h.lr; m_ = len(cr.pusat); T_, A_ = [], []
for i in range(46): k = (.05 + .85 * i / 45) * (m_ - 1); a = min(int(k), m_ - 2); p = lerp(cr.pusat[a], cr.pusat[a + 1], k - a) + cr.ats[a] * cr.jari[a, 1] * .97; T_.append(p + (rg.uniform(-.022, .022), 0, 0)); A_.append(satuan(cr.ats[a] * .7 + np.array([rg.uniform(-.7, .7), 0, -.5])))
j = jumbai(T_, A_, .060, .016, '#1f1a18', n=3, lengkung=.7, seed=11, acak=.3, warna2='#3b332e'); j.J, j.W = empat(h.tl_(j.V)); h.jala.append(j)
h.klip_diam(4., ekor=.16, toleh=.10, kepala=(.05, .05)); h.klip_jalan(2., .90, .085, naik=.010, goyang=.03, angguk=.07, ekor=.14, depan=(.38, .85, .8), belakang=(.38, .55, .6), guling=.024)
h.merumput('Merumput', 6., moncong=(1.0, -.11), arah=.42, bagi=(.55, .45), dasar={'dada': (.16, 0, 0), 'punggung': (.03, 0, 0), 'T:pinggul': (0, -.025, 0), 'leher1': 0}, y=.03, kunyah=.06)
n_, D_, f_, l_ = h.klip[-1]                                                      # mengunyah dihitung dari mulut tertutup, bukan dari pose ikat yang menganga
def merumput_(t):
    W = f_(t); p = h.r.induk['rahang']; e = jendela(t, 1.3, D_ - 1.2, .3); k = .5 - .5 * np.cos(TAU * 1.6 * t); Lk = np.eye(4); Lk[:3, 3] = h.r.pos['rahang'] - h.r.pos[p]; Lk[:3, :3] = h.mulut(.42 * e * k)['rahang'] @ euler((0, .05 * e * np.sin(TAU * 1.6 * t), 0)); return {**W, 'rahang': W[p] @ Lk}
h.klip[-1] = (n_, D_, merumput_, l_)
def lenguh(t, u, R, T): e = jendela(t, .8, 3.0, .35); R['rahang'] = rotx(h.buka_mulut * (-1 + 1.55 * e * (1 + .10 * np.sin(TAU * 3 * t))) - h.rapat * (1 - e)); R.update(gab(gelombang(h.ne, t, 3.8, .15, 1, 2, .4, 1.5)))
h.klip_kunci('Melenguh', 3.8, [(0, {}), (.7, {'leher1': .05, 'kepala': .08}), (1.2, {'leher1': -.14, 'leher2': -.12, 'kepala': -.34}), (2.7, {'leher1': -.12, 'leher2': -.12, 'kepala': (-.30, .05, 0)}), (3.8, {})], extra=lenguh); h.simpan('kerbau')
