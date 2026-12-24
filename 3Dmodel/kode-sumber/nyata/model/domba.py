"""Kambing jantan: cokelat-putih, tanduk melengkung ke belakang, janggut. Klip: Diam, Jalan, Merumput, Mengembik."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from ungulata import *
h = Ungulata('Domba emas'); h.sigma = .018
D = [(.092, .510, .245), (.098, .400, .160), (.086, .215, .195), (.084, .082, .188), (.084, .004, .236)]; B = [(.072, .555, -.275), (.100, .410, -.185), (.082, .258, -.355), (.080, .082, -.338), (.080, .004, -.288)]
M = h.bangun((.565, -.30), (.575, -.09), (.565, .11), [(.590, .255), (.690, .345)], (.800, .410), (.750, .425), [(.665, -.385), (.690, -.435), (.722, -.460), (.755, -.462), (.782, -.450)], (.085, .640, .185), D=D, B=B, g=.0142, atas=1.02, telinga=(.043, .812, .405),
    badan=[((.555, -.31), .112, .125, .130, 2.1), ((.545, -.21), .128, .135, .165, 2.2), ((.530, -.08), .142, .142, .190, 2.2), ((.520, .05), .142, .150, .190, 2.1), ((.525, .16), .118, .162, .180), ((.535, .24), .092, .145, .160)], leher=[((.560, .19), .078, .130, .095), ((.640, .305), .056, .085, .098), ((.735, .375), .047, .062, .070), ((.785, .405), .046, .050, .056)], bulat=(.085, .070), k_leher=.10)
h.kepala_kuku((.812, .395), .72, .255, [(.02, 0, .135, .095, .150), (.14, .010, .165, .135, .200), (.32, .015, .165, .135, .200), (.52, .010, .118, .120, .140), (.72, .000, .088, .100, .105, 2.2), (.88, -.010, .080, .088, .088, 2.2)], bulat=(.07, .10), k=.09, pipi=(.095, .22, -.08, .055, .11, .13), mata=(.166, .335, .070, .052), hidung=(.066, .060, .055, .955, .010), lubang=(.046, 1.010, .030, .016, .015, .030), mulut=((.02, 1.03, -.065), (.055, .985, -.078), (.078, .88, -.070), (.085, .73, -.055)), dagu=(.056, .042, .10, .88, -.100))
ck, tua, pt, htm = lin('#e3a92e'), lin('#b57a14'), lin('#f6d77a'), lin('#4a3210')
rw = np.random.default_rng(11)
for i in range(420):
    z = rw.uniform(-.36, .26); an = rw.uniform(-2.2, 2.2); M.tambah(elips((.140*np.sin(an), .535+.165*np.cos(an), z), (.036, .036, .036)), .012, h.tb)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .05, 3, 4); w = campur(np.tile(ck, (n, 1)) * (1 + .18 * v)[:, None], pt, ss((v - .1) / .3) * .6); w = campur(w, tua, ss((.30 - y) / .05))
    X, U, V = h.uv_kepala(P); kp = (z > .36) & (y > .60); w = campur(w, lin('#f0cd86'), kp * ss((U - .35) / .2) * .8); mc = ss((U - .88) / .06) * kp; w = campur(w, lin('#6a4220'), mc * .8); w, m = h.cat_kepala(P, w); return dict(warna=w, kasar=np.where(mc > .5, .5, .6), bulu=1 - .5 * mc)
cat, tg = kat_bulu(warna, sk=.0028, kontras=.46, kaki=lambda P: ss((.36 - P[:, 1]) / .06), panjang=9, relief=.0014); h.kulit(M, .0062, 19000, cat, tg, halus_bobot=8, fokus=[(h.k3(0, .55, 0), .20, 2.0)], sisa=.003)
h.kuku(.029, .032, .028, .044, .008, '#2f2824'); pasang_telinga(h, (.040, .812, .392), (1, -.10, -.10), .118, [(0, .034), (.3, .052), (.62, .046), (.86, .026), (1, .004)], [(0, 3.0), (.35, 2.0), (1, .8)], (.10, -.10, 1), .0045, lambda P, N, px, info: np.tile(ck * .7, (len(P), 1)), '#b98d78', lentik=.05, sk=.0026)
c = h.k3(.066, .12, .10); tt = np.linspace(0, 1, 60); an = tt * 4.9; rr = .080 * (1 - .55 * tt)
hp = c + np.stack([.02 + .075 * tt, rr * np.cos(an) - .030, -rr * np.sin(an) - .01], 1); jt = .024 * (1 - tt) ** .6 * (1 + .09 * np.sin(tt * 110)) + .002
h.keras(sapu(hp, lingkaran(1., 14, (.9, 1.05)), skala=jt, tajam=80), cat_tanduk('#c9a25a', '#8a6a30', sk=.006, titik=c, panjang=.30, kasar=.45), 'kepala', dua=True)
e = lorong([((.655, -.345), .030, .028), ((.688, -.425), .021, .020), ((.735, -.462), .015, .015), ((.785, -.450), .008, .008)], (.01, .01)); h.lentur(dari_medan(Medan().tambah(e), .005, 500), cat_tanduk('#e3a92e', sk=.006, kasar=.85), h.ne, (0, .80, -.44))
h.mata_kuku(iris='#8a5a14', pupil='datar', kelopak='#3a2416', tutup=.42, bawah=.28, tepi_iris=.3); h.rakit(1536, 1024)
rg = np.random.default_rng(5)
T_, A_ = [], []
for i in range(60): u = rg.random(); a, b = np.array(h.r.pos['ekor1']), np.array(h.r.pos['ekor5']); p = lerp(a, b, u) + rg.normal(size=3) * .004; T_.append(p); A_.append(np.array([rg.normal() * .8, .5, -.9 + .4 * u]))
j = jumbai(T_, A_, .060, .016, '#e3a92e', n=3, lengkung=.4, seed=8, acak=.3, warna2='#f6d77a'); j.J, j.W = empat(h.ruas_bobot(h.ne, (0, .80, -.44), .5)(j.V)); h.jala.append(j)
h.klip_diam(4., ekor=.22, toleh=.16); h.klip_jalan(1.4, .46, .055, naik=.007, goyang=.04, angguk=.06, ekor=.20, depan=(.40, .95, .9), belakang=(.42, .6, .6)); h.merumput('Merumput', 6., arah=.70, bagi=(.62, .38), dasar={'dada': (.26, 0, 0), 'punggung': (.08, 0, 0), 'pinggul': (.09, 0, 0), 'T:pinggul': (0, -.020, 0), 'K:dk': (.11, 0, -.10, 0), 'K:dn': (.02, 0, 0, 0)}, ekor=.25)
def embik(t, u, R, T): e = jendela(t, .8, 2.9, .3); R['rahang'] = rotx(.10 * e * (1 + .35 * np.sin(TAU * 7 * t))); R['kepala'] = R.get('kepala', np.eye(3)) @ euler((0, 0, .02 * e * np.sin(TAU * 7 * t))); R.update(gab(gelombang(h.ne, t, 3.8, .3, 1, 4, .3, 1.3)))
h.klip_kunci('Mengembik', 3.8, [(0, {}), (.7, {'leher1': .06, 'kepala': .06}), (1.1, {'leher1': -.12, 'leher2': -.10, 'kepala': -.16}), (2.7, {'leher1': -.12, 'leher2': (-.10, .12, 0), 'kepala': -.14}), (3.8, {})], extra=embik); h.simpan('domba')
