"""Badak jawa: bercula satu, kulit berlipat seperti perisai, bibir atas runcing. Klip: Diam, Jalan, Merumput, Mengendus."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from ungulata import *
h = Ungulata('Badak'); h.sigma = .05
D = [(.24, .98, .72), (.27, .74, .52), (.25, .34, .64), (.25, .11, .64), (.25, .012, .775)]; B = [(.20, 1.04, -.72), (.28, .70, -.54), (.25, .32, -.80), (.25, .11, -.76), (.25, .012, -.625)]
h.rangka_std((1.12, -.78), (1.18, -.24), (1.12, .30), [(1.10, .76), (1.08, 1.02)], (1.10, 1.22), (.96, 1.28), [(1.24, -1.08), (1.10, -1.155), (.94, -1.175), (.80, -1.175)], (.21, 1.26, .56), D, B, (.115, 1.205, 1.185))
h.u = .9; M = h.M = Medan(); sc = [((.17, 1.08, .66), .14, .25, .24), ((.255, .90, .60), .155, .19, .20), ((.275, .70, .575), .135, .150, .165), ((.265, .50, .61), .112, .118, .120), ((.255, .34, .640), .108, .112, .108), ((.25, .20, .64), .102, .104, .108), ((.25, .10, .655), .122, .130, .118), ((.25, .035, .665), .130, .142, .122)]
sb = [((.17, 1.06, -.76), .15, .31, .30), ((.25, .86, -.74), .165, .25, .235), ((.28, .67, -.70), .145, .190, .180), ((.268, .49, -.745), .112, .125, .130), ((.255, .33, -.795), .100, .102, .118), ((.25, .20, -.78), .098, .098, .108), ((.25, .10, -.755), .116, .122, .112), ((.25, .035, -.745), .124, .134, .116)]
h.tubuh(M, [((1.10, -.78), .33, .30, .36), ((1.08, -.52), .43, .38, .46, 2.1), ((1.04, -.16), .49, .40, .52, 2.1), ((1.04, .20), .47, .42, .52, 2.1), ((1.07, .50), .39, .44, .47), ((1.08, .66), .32, .38, .40)], [((1.09, .56), .33, .35, .38), ((1.07, .84), .275, .29, .35), ((1.09, 1.06), .220, .21, .27)], sc, sb, k_badan=.05, k_leher=.09, k_kaki=.08, bulat=(.26, .18), bulat_kaki=(.06, .022), otot=[((.20, 1.18, .58), (.12, .30, .20), (.25, 0, .1), .08, 'bahu_%s'), ((.20, 1.16, -.70), (.16, .20, .30), None, .08, 'pinggul')], lebar_sendi=.42)
h.kepala_kuku((1.13, 1.10), .46, .70, [(.02, 0, .262, .185, .270), (.14, .02, .272, .195, .285), (.30, .01, .242, .150, .262), (.48, -.03, .188, .112, .215), (.66, -.03, .164, .125, .190, 2.2), (.84, -.04, .150, .122, .160, 2.2)], bulat=(.08, .10), k=.11, pipi=(.150, .20, -.10, .08, .12, .15), mata=(.196, .455, .015, .027), hidung=(.100, .070, .065, .93, -.010), lubang=(.100, .930, .005, .018, .024, .036), mulut=((.02, 1.04, -.135), (.08, .98, -.160), (.120, .84, -.150), (.135, .68, -.125)), dagu=(.095, .052, .12, .82, -.200), tebal_bibir=.005)
h.E(0, .985, -.075, .055, .060, .050, .03)                                                 # bibir atas runcing
# lipatan kulit seperti perisai: alur + tepi menonjol, dari jarak ke bidang lengkung
def lipatan(P):
    x, y, z = P.T; f = lambda d, w, a: -a * np.exp(-(d / w) ** 2) + .45 * a * np.exp(-((d - 2.1 * w) / (1.3 * w)) ** 2); b = 0.
    b = b + f(-(z - (.375 - .10 * np.clip((1.05 - y) / .45, -1, 1) ** 2 + .05 * np.clip((.70 - y) / .2, 0, 1))), .017, .026) * ss((y - .50) / .10); b = b + f(z + .43 - .10 * np.clip((1.10 - y) / .4, 0, 1), .017, .026) * ss((y - .66) / .10); b = b + f(-(z - .745 - .10 * np.clip((1.15 - y) / .4, -.3, 1)), .015, .020) * ss((y - .82) / .08) * (z < 1.05); b = b + f((y - .80 - .10 * np.clip((z + .95) / .35, 0, 1)), .014, .018) * ss((-.56 - z) / .08) * ss((np.abs(x) - .10) / .08); return b
M.geser(lipatan)
ab, gl = lin('#8a817a'), lin('#524b46')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .35, 3, 3); w = np.tile(ab, (n, 1)) * (1 + .14 * v)[:, None]; w = campur(w, gl, ss((.6 - y) / .6) * .4 + np.clip(-N[:, 1], 0, 1) * .25); w = campur(w, lin('#a98e80'), ss((-N[:, 1] - .3) / .4) * (y > .5) * .35); Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = np.linalg.norm(Q - h.k3(.196, .455, .015), axis=1); w = campur(w, gl * .7, np.clip(1 - (d - .022) / .014, 0, 1) * .8); w, m = h.cat_kepala(P, w); return w
def benjol(P): a, b, c = voronoi(P / .034, 5, .9); return .0042 * ss((.46 - a) / .22) * ss((P[:, 1] - .30) / .2)
cat, tg0 = kat_kulit(warna, sk=.040, relief=.0030, kontras=.26); h.kulit(M, .0125, 18000, cat, lambda P: tg0(P) + benjol(P), halus_bobot=12, fokus=[(h.k3(0, .55, 0), .50, 1.8)], sisa=.002, detail_geo=True)
for P0, tl, q in ((D, 'jari_depan_%s', 1.), (B, 'jari_belakang_%s', .95)):
    c = np.array([P0[4][0], 0, P0[3][2] + .025]); J = []
    for a, k in ((-52, .85), (0, 1.15), (52, .85)): t = np.radians(a); d = np.array([np.sin(t), 0, np.cos(t)]); J.append(ubah(bola((.046 * k, .050, .024), sisi=16, baris=9), roty(t), c + d * np.array([.122, 0, .136]) * q + (0, .046, 0)))
    h.keras(J, cat_tanduk('#5b524a', '#3a332e', sk=.02, kasar=.6), tl, dua=True, kepadatan=.7)
c = h.k3(0, .80, .075); u_ = h.RK @ np.array([0, 1., 0]); f_ = h.RK @ np.array([0, 0, 1.]); h.keras(duri([c - u_ * .02, c + u_ * .075 + f_ * .010, c + u_ * .150 + f_ * .002, c + u_ * .215 - f_ * .030], .070, .0022, 20, 8, elips=(.80, 1.12)), cat_tanduk('#6b6058', '#2f2925', sk=.012, titik=c, panjang=.23, kasar=.55), 'kepala')
pasang_telinga(h, (.110, 1.195, 1.180), (.45, 1, -.10), .165, [(0, .085), (.3, .112), (.62, .098), (.86, .058), (1, .010)], [(0, 4.2), (.35, 3.0), (1, 1.4)], (.35, .0, 1), .012, '#7d746d', '#a08577', lentik=.04, sk=.008)
e = lorong([((1.27, -.98), .060, .055), ((1.21, -1.10), .044, .042), ((1.02, -1.17), .030, .030), ((.80, -1.175), .021, .021)], (.02, .02)); h.lentur(dari_medan(Medan().tambah(e), .010, 500), cat, h.ne, (0, .66, -1.17), tinggi=tg0)
h.mata_kuku(iris='#3a2314', pupil='bulat', kelopak='#6d645d', arah=(.88, .22, .42), tutup=.50, bawah=.36, masuk=.75); h.rakit(1536, 1024)
rg = np.random.default_rng(5); T_ = [np.array([rg.normal() * .008, rg.uniform(.78, .90), -1.175]) for _ in range(18)]; j = jumbai(T_, [(rg.normal() * .12, -1, rg.normal() * .2) for _ in range(18)], .14, .016, '#1d1917', n=3, lengkung=.6, seed=7, acak=.2); h.jala.append(j.kaku(h.r.idx['ekor4']))
h.klip_diam(4., napas=.007, ekor=.12, toleh=.08, kepala=(.03, .05), telinga=.7); h.klip_jalan(2., .80, .09, naik=.012, goyang=.03, angguk=.07, ekor=.12, depan=(0, .45, .4), belakang=(0, .32, .35), tapak=True, tumit=.4, guling=.022)
h.merumput('Merumput', 6., moncong=(1.0, -.13), y=.02, arah=.52, bagi=(.55, .45), dasar={'dada': (.12, 0, 0), 'T:pinggul': (0, -.02, 0), 'K:dk': (.06, 0, 0, 0), 'K:dn': (-.06, 0, 0, 0)}, ekor=.12, belok=.14, y2=.04)
def endus(t, u, R, T): e = jendela(t, .8, 3.9, .3); R['rahang'] = rotx(.02 * e * np.sin(TAU * 3 * t)); R['kepala'] = R.get('kepala', np.eye(3)) @ rotx(.018 * e * np.sin(TAU * 3 * t)); R.update(gab(gelombang(h.ne, t, 4.6, .14, 1, 2, .4, 1.4)))
tl = {'telinga_kiri': (0, -.5, 0), 'telinga_kanan': (0, .5, 0)}
h.klip_kunci('Mengendus', 4.6, [(0, {}), (.9, {'leher1': -.12, 'leher2': -.10, 'kepala': -.30, **tl}), (1.8, {'leher1': (-.10, .14, 0), 'leher2': (-.10, .12, 0), 'kepala': (-.26, .12, 0), **tl}), (2.9, {'leher1': (-.12, -.14, 0), 'leher2': (-.10, -.12, 0), 'kepala': (-.32, -.12, 0), **tl}), (3.7, {'leher1': -.08, 'leher2': -.06, 'kepala': -.18}), (4.6, {})], extra=endus); h.simpan('badak')
