"""Gerobak bakso dorong: badan papan bercat biru, lemari kaca berisi bakso, mi, tahu, sawi, dan mangkuk, panci kuah bertutup engsel di atas meja kayu,
meja lipat samping dengan mangkuk dan botol saus, atap lengkung dengan lis bergelombang, kaleng kerupuk, tabung gas di rak belakang, kentongan bambu, dua roda berjari-jari, dan gagang dorong.
Klip: Diam, Melaju, Meracik Bakso, Memanggil Pembeli."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Gerobak Bakso'); rg = np.random.default_rng(12)
XB, YA, YM, ZA0, ZA1 = .340, .440, .900, -.700, .740                      # setengah lebar badan, dasar badan, muka meja, ujung belakang dan depan
RR, ZR_, XR = .335, .160, .400; PC, RP, YP = np.array([-.045, 0, -.405]), .205, 1.045     # roda; panci (tengah, jari-jari, bibir)
ZL, YL = -.050, 1.500; YT = 1.800                                          # sisi belakang lemari kaca, atap lemari, tinggi tiang
h.tulang('akar', None, (0, 0, 0)); h.tulang('gerobak', 'akar', (0, RR, ZR_)); h.pasang('roda_%s', 'gerobak', (XR, RR, ZR_))
EN = np.array([PC[0] - RP - .022, YP + .010, PC[2]]); h.tulang('tutup_panci', 'gerobak', EN)
S0 = np.array([.130, 1.125, ZL - .062]); h.tulang('sendok', 'gerobak', S0); MK = np.array([.490, YM, -.300]); h.tulang('bakso_racik', 'gerobak', S0); h.tulang('kuah_mangkuk', 'gerobak', MK + (0, .046, 0))
LP = np.array([0, YT + .012, -.360]); h.tulang('lampu', 'gerobak', LP); KT = np.array([-.300, YT - .020, -.640]); h.tulang('kentongan', 'gerobak', KT); h.tulang('pemukul', 'gerobak', KT + (.105, .0, -.004)); h.tulang('handuk', 'gerobak', (-.170, .925, -1.135))
[h.tulang('uap%d' % (i + 1), 'gerobak', PC + (0, YP + .03, 0)) for i in range(4)]
# ---------------------------------------------------------------- bahan
biru, krem, merah, kuning = '#2a7fc0', '#f2ecdb', '#c9281e', '#ffd13b'
ck, cb, cm, cj = polos(krem, .42, 0, .05, .05, kotor=.45), polos(biru, .38, 0, .05, .05, kotor=.45), polos(merah, .36, 0, .05, .05, kotor=.4), kayu('#a56e3a', '#5b3418', 2, 1.1, .46)
alm, alm2, besi, hitam = logam('#cfd3d5', .26, .07, kotor=.3), logam('#a7adb1', .36, .08, kotor=.4), logam('#6c7277', .42, .08, kotor=.45), polos('#22262a', .55, .0, .06, .02, kotor=.4)
def T_(teks, zc, y0, t, sg, n=130):
    """Tulisan cat pada sisi samping gerobak (sg = +1 kiri, -1 kanan), terbaca dari luar."""
    im = tulisan(teks, n); w = t * im.width / im.height; f = cap(im, (0, 0, -sg), (0, 1, 0), (0, y0, zc + sg * w / 2), (w, t)); return lambda P, i: f(P, i) * (P[:, 0] * sg > 0)
def Tz(teks, xc, y0, t, sg, n=130): im = tulisan(teks, n); w = t * im.width / im.height; f = cap(im, (sg, 0, 0), (0, 1, 0), (xc - sg * w / 2, y0, 0), (w, t)); return lambda P, i: f(P, i)
geser_t = lambda f, d: (lambda P, i: f(P - np.asarray(d, float), i))
# ---------------------------------------------------------------- badan: rangka kayu bercat, panel papan bersambung, meja
papan = .0905
def alur(P): u = (P[:, 2] - ZA0) / papan; return np.abs(u - np.round(u)) * papan
def cat_panel(samping):
    B1 = [(T_('BAKSO', .335, .705, .145, s), s) for s in (1, -1)]; K1 = [T_('urat  ·  telur  ·  tahu', -.420, .600, .040, s, 90) for s in (1, -1)]
    def f(P, N, px, info):
        r = cb(P, N, px, info); w = r['warna']; n = len(P); g = alur(P) if samping else np.abs((P[:, 0] + XB) / papan - np.round((P[:, 0] + XB) / papan)) * papan; k = np.floor(((P[:, 2] - ZA0) if samping else (P[:, 0] + XB)) / papan); w = w * (1 + .07 * np.sin(k * 7.3 + 1.))[:, None]
        if samping:
            for q, s in B1: w = campur(w, lin('#7e1410'), geser_t(q, (0, -.010, -s * .010))(P, info)); w = campur(w, lin(kuning), q(P, info))
            d = np.maximum(np.abs(P[:, 2] - .02) - .690, np.abs(P[:, 1] - .672) - .200); w = campur(w, lin(krem), topeng(np.abs(d + .012) - .0035, px, 1.4))
        us = ss((fbm(P / .05, 4, 31) - .36) / .12) * ss((.62 - P[:, 1]) / .15 + .25); w = campur(w, lin('#8d6a48'), .75 * us); w = campur(w, lin('#5a4a3c'), .45 * ss((YA + .10 - P[:, 1]) / .10) * (.6 + .5 * fbm(P / .04, 3, 9))); w = w * (1 - .5 * np.exp(-(g / .0024) ** 2))[:, None]; r['warna'] = np.clip(w, 0, 1); r['kasar'] = np.clip(r['kasar'] + .3 * us, 0, 1); return r
    return f
tg_s = lambda P: -.0030 * np.exp(-(alur(P) / .0030) ** 2); tg_d = lambda P: -.0030 * np.exp(-((np.abs((P[:, 0] + XB) / papan - np.round((P[:, 0] + XB) / papan)) * papan) / .0030) ** 2)
ZC, LZ = (ZA0 + ZA1) / 2, ZA1 - ZA0
for sg in (-1, 1): h.tambah(balok((.016, YM - YA - .03, LZ - .03), .003, 1, (sg * (XB - .012), (YA + YM) / 2, ZC)), cat_panel(True), 'gerobak', tinggi=tg_s, kepadatan=1.15)
for z in (ZA0 + .012, ZA1 - .012): h.tambah(balok((2 * XB - .03, YM - YA - .03, .016), .003, 1, (0, (YA + YM) / 2, z)), cat_panel(False), 'gerobak', tinggi=tg_d, kepadatan=.9)
h.tambah(balok((2 * XB - .02, .016, LZ - .02), .003, 1, (0, YA + .012, ZC)), cj, 'gerobak', kepadatan=.4); tk = .044
for sx in (-1, 1):
    for z in (ZA0, ZA1): h.tambah(balok((tk, YM - YA - .010, tk), .006, 1, (sx * (XB - .006), (YA + YM) / 2 - .008, z)), ck, 'gerobak', kepadatan=.8)
    h.tambah([balok((.034, .046, LZ + tk), .006, 1, (sx * XB, YA + .010, ZC)), balok((.030, .036, LZ + tk - .01), .006, 1, (sx * XB, YM - .032, ZC))], ck, 'gerobak', kepadatan=.8)
for z in (ZA0, ZA1): h.tambah([balok((2 * XB, .046, .034), .006, 1, (0, YA + .010, z)), balok((2 * XB, .036, .030), .006, 1, (0, YM - .032, z))], ck, 'gerobak', kepadatan=.7)
mj = poli_bulat([(-.372, ZA0 - .045), (.372, ZA0 - .045), (.372, ZA1 + .045), (-.372, ZA1 + .045)], .022, 3); lb = np.stack([PC[0] + np.cos(np.linspace(0, TAU, 41)[:-1]) * (RP + .003), PC[2] + np.sin(np.linspace(0, TAU, 41)[:-1]) * (RP + .003)], 1); h.tambah(ubah(ekstrusi(mj, .028, .006, lubang=[lb]), rotx(np.pi / 2), (0, YM - .014, 0)), cj, 'gerobak', kepadatan=1.)
# pintu belakang dengan lubang angin dan pegangan
h.tambah(balok((.46, .30, .014), .004, 2, (0, .655, ZA0 - .008)), ck, 'gerobak', kepadatan=.7); h.tambah([balok((.30, .012, .010), .004, 1, (0, .705 + i * .026, ZA0 - .016), rotx(.5)) for i in range(3)], besi, 'gerobak', kepadatan=.5); h.tambah([sapu(haluskan_jalur([(.185, .60, ZA0 - .014), (.185, .605, ZA0 - .036), (.185, .665, ZA0 - .036), (.185, .670, ZA0 - .014)], 4), lingkaran(.0055, 8))] + [silin((-.232, y - .024, ZA0 - .016), (-.232, y + .024, ZA0 - .016), .0070, bevel=.001, sisi=12) for y in (.57, .74)], alm2, 'gerobak', kepadatan=.5)
# ---------------------------------------------------------------- roda, poros, kaki, gagang dorong
for q, sg in SISI.items(): roda_jari(h, 'roda_' + q, (sg * XR, RR, ZR_), RR, .044, 24, r_pusat=.022, w_pusat=.066, kawat=.0019, kembang_=(56, .0016))
h.tambah([silin((-XR - .045, RR, ZR_), (XR + .045, RR, ZR_), .0115, bevel=.002, sisi=14)] + [baut((sg * (XR + .043), RR, ZR_), (sg, 0, 0), .0145) for sg in (-1, 1)], besi, 'gerobak', kepadatan=.5); h.tambah([balok((.040, YA - RR + .020, .080), .006, 1, (sg * (XB - .030), (YA + RR) / 2 - .010, ZR_)) for sg in (-1, 1)] + [silin((-XB + .02, RR, ZR_), (XB - .02, RR, ZR_), .0200, bevel=.003, sisi=16)], besi, 'gerobak', kepadatan=.5)
for sg in (-1, 1): h.tambah([balok((.044, YA - .012, .044), .006, 1, (sg * (XB - .012), YA / 2 + .010, ZA0 + .060)), sapu([(sg * (XB - .012), .150, ZA0 + .066), (sg * (XB - .012), YA + .005, ZA0 + .285)], persegi(.026, .030, .005, 2), atas=(1, 0, 0))], ck, 'gerobak', kepadatan=.7); h.tambah(balok((.052, .022, .052), .006, 1, (sg * (XB - .012), .011, ZA0 + .060)), hitam, 'gerobak', kepadatan=.5)
h.tambah(balok((2 * XB - .04, .030, .026), .005, 1, (0, .165, ZA0 + .060)), ck, 'gerobak', kepadatan=.6)
G_ = lambda sg: haluskan_jalur([(sg * .300, .800, ZA0 + .10), (sg * .300, .803, ZA0 - .02), (sg * .300, .830, ZA0 - .20), (sg * .300, .905, ZA0 - .36), (sg * .300, .925, ZA0 - .47)], 5)
h.tambah([sapu(G_(sg), persegi(.036, .044, .010, 3), atas=(1, 0, 0)) for sg in (-1, 1)], kayu('#8f5d30', '#4c2b14', 2, 1., .45), 'gerobak', kepadatan=.8); h.tambah(silin((-.345, .925, -1.135), (.345, .925, -1.135), .0190, bevel=.005, sisi=20), kayu('#8f5d30', '#4c2b14', 0, 1., .40), 'gerobak', kepadatan=.9); h.tambah([silin((sg * .255, .925, -1.135), (sg * .150, .925, -1.135), .0215, bevel=.004, sisi=20) for sg in (-1, 1)], karet('#1d1e20', .8), 'gerobak', kepadatan=.8)
# rak dan tabung gas di belakang
RT_ = np.array([.115, .395, -.865]); h.tambah([balok((.34, .018, .26), .004, 1, (.095, .385, -.850))], besi, 'gerobak', kepadatan=.5); h.tambah([sapu(haluskan_jalur([(x, YA + .01, ZA0 - .01), (x, .455, ZA0 - .15), (x, .455, ZA0 - .27), (x, .385, ZA0 - .28)], 4), lingkaran(.0085, 8)) for x in (-.070, .260)], besi, 'gerobak', kepadatan=.4)
def cat_gas(P, N, px, info): r = polos('#4f9e3a', .40, 0, .06, .03, kotor=.4)(P, N, px, info); y = P[:, 1] - RT_[1]; r['warna'] = campur(r['warna'], lin('#8a5a3a'), .5 * ss((fbm(P / .02, 3, 6) - .30) / .1) * ss((np.abs(y - .13) - .07) / .03)); return r
h.tambah(bubut([(.0, .012), (.080, .012), (.086, .0), (.092, .0), (.094, .012)] + [tuple(q) for q in haluskan_jalur([(.098, .024), (.113, .050), (.121, .090), (.122, .140), (.117, .185), (.098, .222), (.064, .244), (.030, .254)], 3)] + [(.024, .268), (0, .268)], 36, RT_, tajam=50), cat_gas, 'gerobak', kepadatan=.9); a = np.linspace(.55, TAU - .55, 21); h.tambah(sapu([RT_ + (np.sin(q) * .075, .275, np.cos(q) * .075) for q in a], persegi(.005, .064, .002, 1), atas=(0, 1, 0)), cat_gas, 'gerobak', kepadatan=.8)
h.tambah([silin(RT_ + (0, .262, 0), RT_ + (0, .300, 0), .017, bevel=.003, sisi=16), silin(RT_ + (0, .292, 0), RT_ + (0, .316, 0), .025, bevel=.005, sisi=18), silin(RT_ + (0, .284, 0), RT_ + (0, .284, .046), .0085, bevel=.002, sisi=10)], logam('#c0933c', .3, .05), 'gerobak', kepadatan=.5); h.tambah(pipa([RT_ + (0, .284, .044), RT_ + (.0, .288, .095), RT_ + (-.01, .24, .135), (.10, .600, ZA0 - .012), (.10, .600, ZA0 + .02)], .0075, 8, 6), polos('#d9761f', .5), 'gerobak', kepadatan=.4)
# ---------------------------------------------------------------- lemari kaca, tiang, atap
for sx in (-1, 1):
    for z in (ZA0 + .010, ZL, ZA1): y1 = YT + .02; h.tambah(balok((.034, y1 - YM, .034), .005, 1, (sx * XB, (YM + y1) / 2, z)), ck, 'gerobak', kepadatan=.8)
    h.tambah([balok((.028, .034, ZA1 - ZL), .005, 1, (sx * XB, y, (ZL + ZA1) / 2)) for y in (YM + .017, YL)] + [balok((.030, .034, ZA1 - ZA0), .005, 1, (sx * XB, YT + .006, ZC))], ck, 'gerobak', kepadatan=.7); h.kaca(balok((.005, YL - YM - .045, ZA1 - ZL - .030), .001, 1, (sx * XB, (YL + YM) / 2 + .001, (ZL + ZA1) / 2)), 'gerobak', '#d6ecf2', .17, .03)
h.tambah([balok((2 * XB, .034, .028), .005, 1, (0, y, z)) for y, z in ((YM + .017, ZA1), (YL, ZA1), (YL, ZL), (YT + .006, ZA0 + .010), (YT + .006, ZA1))], ck, 'gerobak', kepadatan=.7); h.kaca(balok((2 * XB - .030, YL - YM - .045, .005), .001, 1, (0, (YL + YM) / 2 + .001, ZA1)), 'gerobak', '#d6ecf2', .17, .03); h.tambah(balok((2 * XB + .010, .014, ZA1 - ZL + .010), .003, 1, (0, YL + .022, (ZL + ZA1) / 2)), cj, 'gerobak', kepadatan=.8)
YS = 1.215; h.tambah([balok((2 * XB - .034, .012, ZA1 - ZL - .036), .003, 1, (0, YS, (ZL + ZA1) / 2))] , cj, 'gerobak', kepadatan=.8); h.tambah([balok((.012, .016, ZA1 - ZL - .03), .003, 1, (sx * (XB - .022), YS - .013, (ZL + ZA1) / 2)) for sx in (-1, 1)], ck, 'gerobak', kepadatan=.4)
XA, Z0A, Z1A = .470, ZA0 - .105, ZA1 + .105; bs = lambda x: YT + .028 + .062 * (1 - (x / XA) ** 2); xx = np.linspace(-XA, XA, 25); pa = np.array([(x, bs(x) + .008) for x in xx] + [(x, bs(x) - .006) for x in xx[::-1]])
def cat_atap(P, N, px, info): r = polos('#dfe3e4', .40, .15, .05, .06, kotor=.3)(P, N, px, info); v = fbm(P * (1 / .02, 1, 1 / .25), 3, 7); r['warna'] = campur(r['warna'], lin('#a5673c'), .42 * ss((v - .22) / .25) * ss((np.abs(P[:, 0]) - .20) / .2)); return r
h.tambah(ubah(ekstrusi(pa, Z1A - Z0A, .003, n=1), None, (0, 0, (Z0A + Z1A) / 2)), cat_atap, 'gerobak', kepadatan=.8, tinggi=lambda P: .0040 * np.sin(P[:, 2] / .052 * TAU))
def lis(L, n, y1=.052, y0=-.050, dl=.030):
    """Papan lis dengan tepi bawah bergelombang (u sepanjang lis, v tegak)."""
    P = [(L / 2, y1), (-L / 2, y1)]; s = L / n
    for i in range(n): a_ = -L / 2 + s * i; P += [(a_ + s * (.5 - .5 * np.cos(t)) , y0 - dl * np.sin(t)) for t in np.linspace(0, np.pi, 8)[(0 if i == 0 else 1):]]
    return np.array(P)
def cat_lis(teks, samping):
    q = [T_(teks, 0.02, YT - .012, .056, s) for s in (1, -1)] if samping else [Tz(teks, 0, YT - .012, .056, 1)]
    def f(P, N, px, info):
        r = ck(P, N, px, info); w = r['warna']; y = P[:, 1] - YT - .010; u = P[:, 2] - ZC if samping else P[:, 0]; w = campur(w, lin(merah), topeng(y + .036, px, 1.4)); w = campur(w, lin(biru), topeng(np.abs(y - .046) - .004, px, 1.4))
        for i, g in enumerate(q): w = campur(w, lin(merah), g(P, info) * ((np.abs(N[:, 0]) > .7) if samping else (N[:, 2] > .7)))
        r['warna'] = w; return r
    return f
YF_ = YT + .010; Ls = Z1A - Z0A
for sg in (-1, 1): h.tambah(ubah(ekstrusi(lis(Ls, 14), .016, .004, n=1), np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]), (sg * XA, YF_, (Z0A + Z1A) / 2)), cat_lis('BAKSO  &  MI AYAM', True), 'gerobak', kepadatan=1.3)
def lis_depan(): P = lis(2 * XA, 9); P = np.vstack([[(x, .052 + .062 * (1 - (x / XA) ** 2)) for x in np.linspace(XA, -XA, 15)], P[2:]]); return P
for z, t in ((Z1A, 'BAKSO'), (Z0A, 'BAKSO')): h.tambah(ubah(ekstrusi(lis_depan(), .016, .004, n=1), None, (0, YF_, z)), cat_lis(t, False) if z > 0 else (lambda P, N, px, info, f=cat_lis('', False) if False else None: ck(P, N, px, info) if P is None else (lambda r: (r.update(warna=campur(r['warna'], lin(merah), topeng(P[:, 1] - YT - .010 + .036, px, 1.4))), r)[1])(ck(P, N, px, info))), 'gerobak', kepadatan=1.1)
# ---------------------------------------------------------------- panci kuah: dinding, telinga, kuah, bakso, tutup berengsel
prf = [(0, .720), (RP - .020, .720), (RP - .004, .735), (RP, .760), (RP, YM), (RP, YP - .018), (RP + .012, YP - .010), (RP + .016, YP - .002), (RP + .010, YP + .004), (RP - .002, YP), (RP - .008, YP - .014), (RP - .008, YM), (RP - .008, .860), (0, .858)]; h.tambah(bubut(prf, 44, PC, tajam=46), alm, 'gerobak', kepadatan=1.2); h.tambah(bubut([(RP + .001, YM - .001), (RP + .026, YM - .001), (RP + .026, YM + .004), (RP + .018, YM + .009), (RP + .001, YM + .010)], 48, PC, tajam=40, tutup=True), alm2, 'gerobak', kepadatan=.8)
for sg in (-1, 1): z0 = PC[2] + sg * (RP - .002); h.tambah(sapu(haluskan_jalur([(PC[0] - .042, .985, z0), (PC[0] - .040, .990, z0 + sg * .024), (PC[0], .992, z0 + sg * .032), (PC[0] + .040, .990, z0 + sg * .024), (PC[0] + .042, .985, z0)], 5), lingkaran(.0062, 9)), alm2, 'gerobak', kepadatan=.6)
YK = .972
def cat_kuah(P, N, px, info): n = len(P); v = fbm(P / .05, 4, 4); w = np.tile(lin('#b98a4a'), (n, 1)) * (1 + .18 * v)[:, None]; a, b, c = voronoi(P / .021, 4, .9); w = campur(w, lin('#e7c46b'), .75 * ss((.27 * c + .06 - a) / .05) * (c > .35)); d, e, c2 = voronoi(P / .010, 9, .9); w = campur(w, lin('#4f8a35'), .85 * ss((.16 - d) / .05) * (c2 > .72)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .10), logam=np.zeros(n))
h.tambah(bubut([(RP - .0075, YK), (RP * .5, YK), (0, YK)], 40, PC, tajam=80), cat_kuah, 'gerobak', kepadatan=1.6, tinggi=lambda P: .0012 * fbm(P / .03, 2, 5))
def cat_bakso(P, N, px, info): n = len(P); v, f = fbm(P / .010, 3, 4), fbm(P / .0030, 3, 7); w = np.tile(lin('#a98a72'), (n, 1)) * (1 + .18 * v + .14 * f)[:, None]; w = campur(w, lin('#7c5b45'), .5 * ss((v - .2) / .3)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.42 + .08 * f, 0, 1), logam=np.zeros(n))
tb_ = lambda P: .0007 * fbm(P / .004, 3, 7)
def bk(c, r, tulang='gerobak', kp=1., d=(14, 10)): h.tambah(bola((r, r * rg.uniform(.92, 1.), r), tuple(c), d[0], d[1], euler(rg.normal(size=3))), cat_bakso, tulang, kepadatan=kp, tinggi=tb_, bayang=tulang == 'gerobak')
for a_, q, r in ((.3, .135, .024), (1.2, .085, .021), (1.9, .150, .025), (2.9, .120, .022), (3.8, .150, .024), (4.6, .080, .026), (5.3, .140, .022), (0, .02, .024)): bk(PC + (np.cos(a_) * q, YK + .004, np.sin(a_) * q), r)
tt = [(RP + .013, YP + .006), (RP + .014, YP + .012), (RP - .004, YP + .020), (RP * .80, YP + .036), (RP * .45, YP + .052), (0, YP + .058)]; h.tambah(bubut([(0, YP + .054), (RP * .45, YP + .048), (RP * .80, YP + .032), (RP - .010, YP + .014), (RP - .010, YP + .006)] + tt, 44, PC, tajam=40), alm, 'tutup_panci', kepadatan=1.2, bayang=False)
h.tambah([silin(PC + (0, YP + .054, 0), PC + (0, YP + .074, 0), .009, bevel=.001, sisi=12)], alm2, 'tutup_panci', kepadatan=.5, bayang=False); h.tambah(bubut([(.010, .072), (.022, .076), (.028, .086), (.026, .097), (.014, .104), (0, .105)], 22, PC + (0, YP, 0), tajam=60), polos('#17191b', .35), 'tutup_panci', kepadatan=.8, bayang=False)
h.tambah([silin(EN - (0, 0, .036), EN + (0, 0, .036), .0058, bevel=.001, sisi=12), balok((.022, .010, .060), .002, 1, tuple(EN + (.010, -.012, 0)))], alm2, 'gerobak', kepadatan=.5); h.tambah([silin(EN - (0, 0, .016), EN + (0, 0, .016), .0085, bevel=.001, sisi=12), balok((.050, .005, .030), .0015, 1, tuple(EN + (.026, .004, 0)), rotz(.10))], alm2, 'tutup_panci', kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- sendok kuah di kait lemari
rs = .044; c = S0; h.tambah(bubut([(0, -rs * .72), (rs * .55, -rs * .60), (rs * .90, -rs * .25), (rs, .004), (rs * .955, .004), (rs * .84, -rs * .24), (rs * .50, -rs * .54), (0, -rs * .645)], 30, c, tajam=60), alm, 'sendok', kepadatan=1.2, bayang=False)
hg = haluskan_jalur([c + (0, -.012, rs * .97), c + (0, .02, rs * 1.04), c + (0, .10, rs * .95), c + (0, .24, rs * .80), c + (0, .315, rs * .80), c + (0, .338, rs * .98), c + (0, .328, rs * 1.28), c + (0, .312, rs * 1.30)], 5); h.tambah(sapu(hg, persegi(.013, .0045, .0018, 1), atas=(0, 0, 1), skala=np.interp(np.linspace(0, 1, len(hg)), [0, .15, .4, 1], [1.4, 1., .85, .9])), alm, 'sendok', kepadatan=.8, bayang=False)
yk_ = c[1] + .3305; h.tambah([silin((c[0] - .030, yk_, ZL - .0165), (c[0] + .030, yk_, ZL - .0165), .0042, bevel=.001, sisi=10)] + [silin((c[0] + dx, yk_, ZL - .0165), (c[0] + dx, yk_, ZL + .02), .0038, bevel=.001, sisi=8) for dx in (-.026, .026)] + [balok((.080, .055, .010), .002, 1, (c[0], YL - .030, ZL - .002))], alm2, 'gerobak', kepadatan=.5)
# ---------------------------------------------------------------- isi lemari kaca: baki bakso, mi, tahu, sawi, tumpukan mangkuk
def baki(xc, zc, lx, lz, y): h.tambah([balok((lx, .006, lz), .002, 1, (xc, y + .004, zc))] + [balok((lx, .026, .005), .002, 1, (xc, y + .014, zc + s * lz / 2)) for s in (-1, 1)] + [balok((.005, .026, lz), .002, 1, (xc + s * lx / 2, y + .014, zc)) for s in (-1, 1)], alm, 'gerobak', kepadatan=.5)
baki(.165, .140, .290, .270, YM); y0 = YM + .010
for lap, (nx, nz, r) in enumerate(((5, 4, .0255), (4, 3, .0255), (2, 2, .027))):
    for i in range(nx):
        for k in range(nz): bk((.165 + (i - (nx - 1) / 2) * .0530 + rg.normal() * .002, y0 + r + lap * .040, .140 + (k - (nz - 1) / 2) * .0530 + rg.normal() * .002), r * rg.uniform(.94, 1.02), kp=.6, d=(14, 10) if lap or i in (0, nx - 1) or k in (0, nz - 1) else (8, 5))
baki(-.165, .140, .290, .270, YM); ct = lambda P, N, px, info: (lambda v: dict(warna=np.clip(np.tile(lin('#c98a3c'), (len(P), 1)) * (1 + .30 * v)[:, None], 0, 1), kasar=np.full(len(P), .75), logam=np.zeros(len(P))))(fbm(P / .008, 4, 5))
for i in range(4):
    for k in range(3): h.tambah(balok((.048, .042, .048), .009, 1, (-.165 + (i - 1.5) * .060 + rg.normal() * .002, y0 + .022, .140 + (k - 1) * .070 + rg.normal() * .002), roty(rg.normal() * .15)), ct, 'gerobak', kepadatan=.6, tinggi=lambda P: .0012 * fbm(P / .006, 3, 5))
for i, k in ((0, 0), (1, 1), (2, 0)): h.tambah(balok((.048, .042, .048), .009, 1, (-.215 + i * .060, y0 + .064, .110 + k * .070), roty(rg.normal() * .3)), ct, 'gerobak', kepadatan=.6, tinggi=lambda P: .0012 * fbm(P / .006, 3, 5))
PM = np.array([(x, 0, z) for x, z in ((-.200, .470), (-.075, .580), (-.215, .610), (-.070, .455))] + [(MK[0], 0, MK[2])]) * (1, 0, 1)
def serat_mi(P):
    """Untaian mi yang melingkar di setiap gulungan: garis-garis sejajar lingkar, dibelokkan derau."""
    d = P[:, None, ::2] - PM[None, :, ::2]; q = np.hypot(d[..., 0], d[..., 1]); i = q.argmin(1); r_ = q[np.arange(len(P)), i]; b = .011 * derau(P / .022, 11) + .006 * derau(P / .009, 12); y = P[:, 1]; a = .5 + .5 * np.sin(TAU * (r_ * .8 + y * .75 + b) / .0050); c = .5 + .5 * np.sin(TAU * (P[:, 0] * .6 + P[:, 2] * .7 + 1.4 * b) / .0056); m = ss((derau(P / .018, 21) - .05) / .12); return a * (1 - m) + c * m
def cat_mi(P, N, px, info): s = serat_mi(P); w = campur(np.tile(lin('#b67a24'), (len(P), 1)), lin('#f4cf66'), ss((s - .12) / .55)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(len(P), .48), logam=np.zeros(len(P)))
baki(.0, .520, .600, .330, YM)
for i, (x, z) in enumerate(((-.200, .470), (-.075, .580), (-.215, .610), (-.070, .455))):
    M = Medan().tambah(elips((x, y0 + .022, z), (.066, .034, .062))).tambah(torus((x, y0 + .040, z), .034, .017), .012); j = h.sdf(M, .0085, 560, cat_mi, 'gerobak', tinggi=lambda P: .0016 * serat_mi(P), kepadatan=2.1)
def daun(c, arah, L, w, melintir, tulang='gerobak', n=8, kp=.9):
    """Daun sawi: lembar melengkung bertulang putih."""
    d = satuan(arah); t = np.linspace(0, 1, n); P = np.asarray(c, float) + d * (L * t)[:, None] + np.array([0, -1., 0]) * (L * .55 * t ** 2.2)[:, None]; sk = np.interp(t, [0, .18, .45, .75, .93, 1], [.10, .16, .80, 1., .62, .10]); K = np.array([(w, .004), (w * .5, .0125), (0, .004), (-w * .5, .0125), (-w, .004), (-w * .5, .0090), (0, .0005), (w * .5, .0090)]) * (1, 1); j = sapu(P, K, skala=np.stack([sk, np.maximum(sk, .5)], 1), atas=(0, 1, 0), putar_=melintir, tajam=70); c0 = np.asarray(c, float)
    def cat(P_, N, px, info): s = (P_ - c0) @ d / L; g = np.abs(np.cross(P_ - c0, d)[:, 1]); a = ss((s - .22) / .2); w_ = campur(np.tile(lin('#dbe6b8'), (len(P_), 1)), lin('#3f8a2c'), a * ss((g - .003) / .006)); return dict(warna=np.clip(w_ * (1 + .25 * fbm(P_ / .012, 3, 5))[:, None], 0, 1), kasar=np.full(len(P_), .5), logam=np.zeros(len(P_)))
    h.tambah(j, cat, tulang, kepadatan=kp)
for i in range(9): a_ = -.6 + i * .15; daun((.100 + (i % 3) * .030, y0 + .012 + .012 * (i // 3) + .002 * i, .600 - .04 * (i % 3)), (np.sin(a_ * .5) * .3 + .75, .42, -.62 + .13 * i), .150, .030, rg.normal() * .25)
def cat_mangkuk(c0, H): return polos('#f4f3ee', .16, 0, .02, .02, ((lambda P, i: np.minimum(np.abs(P[:, 1] - c0[1] - H * .86) - .0022, np.abs(P[:, 1] - c0[1] - H * .74) - .0010), '#2c5fae', .16, 0.), (lambda P, i: (lambda a: np.maximum(np.hypot(np.abs(a - np.round(a)) * .035, P[:, 1] - c0[1] - H * .50) - .0055, 0) - .0004)(np.arctan2(P[:, 0] - c0[0], P[:, 2] - c0[2]) / TAU * 8), merah, .2, 0.)), kotor=.15)
MB = lambda r, H: [(0, .004), (r * .50, .004), (r * .52, 0), (r * .57, 0), (r * .58, H * .12), (r * .80, H * .38), (r * .94, H * .70), (r, H - .002), (r - .0015, H), (r - .0035, H - .002), (r * .90, H * .68), (r * .74, H * .36), (r * .45, H * .18), (0, H * .15)]
for x, z, m in ((-.205, .560, 6), (-.030, .600, 5), (-.120, .360, 4)):
    P = []; r, H, d = .074, .060, .0165
    for i in range(m): P += [(r * .90, i * d + H * .70 - (.004 if i else 0)), (r, i * d + H - .003), (r - .001, i * d + H)] if i else [(0, .003), (r * .50, .003), (r * .52, 0), (r * .57, 0), (r * .58, H * .12), (r * .80, H * .38), (r * .93, H * .70), (r, H - .003), (r - .001, H)]
    P += [(r - .004, (m - 1) * d + H - .002), (r * .88, (m - 1) * d + H * .66), (r * .70, (m - 1) * d + H * .36), (r * .42, (m - 1) * d + H * .18), (0, (m - 1) * d + H * .15)]; h.tambah(bubut(P, 24, (x, YS + .006, z), tajam=50), cat_mangkuk((x, YS + .006, z), H), 'gerobak', kepadatan=.8)
baki(.185, .160, .240, .300, YS + .004); mc = lambda w: polos(w, .4, 0, .12, .006)
for i in range(7): daun((.115 + (i % 4) * .045, YS + .030 + .010 * (i // 4), .270 - .015 * (i % 3)), (rg.normal() * .15, .30, -1), .185, .034, rg.normal() * .3)
for x, w, r_ in ((.165, '#e9b64a', .043), (.262, '#8f3a22', .043)): h.tambah(bubut([(0, 0), (r_, 0), (r_, .098), (r_ - .004, .104), (r_ - .004, .110), (0, .110)], 26, (x, YS + .006, .560), tajam=40), mc(w), 'gerobak', kepadatan=.6); h.tambah(bubut([(r_ + .0012, .100), (r_ + .002, .118), (r_ - .002, .124), (0, .125)], 26, (x, YS + .006, .560), tajam=40), cm, 'gerobak', kepadatan=.5)
# kaleng kerupuk di atas lemari
KK = np.array([.02, YL + .030, .420]); kx, ky, kz = .300, .235, .235
def cat_kaleng(P, N, px, info): r = polos(biru, .30, .25, .04, .04, kotor=.35)(P, N, px, info); q = P - KK; w = r['warna']; w = campur(w, lin(krem), topeng(np.abs(np.abs(q[:, 1] - ky * .5) - ky * .40) - .010, px, 1.4)); r['warna'] = campur(w, lin(kuning), np.maximum(T_('KERUPUK', KK[2], KK[1] + .036, .030, 1, 90)(P, info), T_('KERUPUK', KK[2], KK[1] + .036, .030, -1, 90)(P, info)) * (np.abs(N[:, 0]) > .7)); return r
h.tambah(balok((kx, ky, kz), .014, 3, tuple(KK + (0, ky / 2, 0))), cat_kaleng, 'gerobak', kepadatan=1.); h.tambah(bubut([(.066, 0), (.078, 0), (.080, .010), (.072, .018), (.0, .020)], 30, KK + (0, ky - .002, 0), tajam=40), alm2, 'gerobak', kepadatan=.6)
for ar, c in (((1, 0, 0), KK + (kx / 2, .142, 0)), ((-1, 0, 0), KK + (-kx / 2, .142, 0)), ((0, 0, 1), KK + (0, .130, kz / 2))):
    h.tambah(bubut([(.052, -.002), (.062, -.002), (.062, .004), (.058, .007), (.054, .006), (.052, .002)], 32, c, ar, tajam=40, tutup=True), alm, 'gerobak', kepadatan=.6); w_ = satuan(np.array(ar, float))
    def cat_kr(P, N, px, info, w_=w_): a, b, k = voronoi(P / .026, 5, .8); e = np.clip((b - a) / .25, 0, 1); w = np.tile(lin('#f3e6c4'), (len(P), 1)) * (.55 + .45 * e + .12 * (k - .5))[:, None]; w = campur(w, lin('#e88f4a'), .5 * (k > .75) * e); return dict(warna=np.clip(w, 0, 1), kasar=np.full(len(P), .25), logam=np.zeros(len(P)))
    h.tambah(bubut([(.0530, .0012), (.030, .0022), (0, .0026)], 26, c, ar, tajam=80), cat_kr, 'gerobak', kepadatan=1.3, tinggi=lambda P: .003 * (lambda q: np.clip((q[1] - q[0]) / .4, 0, 1))(voronoi(P / .026, 5, .8)))
# ---------------------------------------------------------------- meja lipat samping: mangkuk racikan, botol saus, tempat sendok
xt0, xt1, zt0, zt1 = .374, .620, -.665, -.020; h.tambah(balok((xt1 - xt0, .022, zt1 - zt0), .005, 1, ((xt0 + xt1) / 2, YM - .011, (zt0 + zt1) / 2)), cj, 'gerobak', kepadatan=1.); h.tambah([sapu([(XB + .012, .700, z), (xt1 - .060, YM - .026, z)], persegi(.018, .020, .004, 1), atas=(0, 0, 1)) for z in (zt0 + .06, zt1 - .06)] + [balok((.200, .014, .020), .003, 1, (.470, YM - .028, z)) for z in (zt0 + .06, zt1 - .06)], ck, 'gerobak', kepadatan=.5); h.tambah([silin((xt0 - .004, YM - .004, z - .030), (xt0 - .004, YM - .004, z + .030), .0062, bevel=.001, sisi=10) for z in (zt0 + .10, zt1 - .10)], alm2, 'gerobak', kepadatan=.4)
rm, Hm = .084, .066; h.tambah(bubut(MB(rm, Hm), 40, MK, tajam=50), cat_mangkuk(MK, Hm), 'gerobak', kepadatan=1.3); M = Medan().tambah(elips(MK + (0, .031, 0), (.056, .018, .056))).tambah(torus(MK + (.004, .038, 0), .028, .011), .01); h.sdf(M, .0078, 560, cat_mi, 'gerobak', tinggi=lambda P: .0016 * serat_mi(P), kepadatan=2.2)
for i in range(3): daun(MK + (-.044 + .010 * i, .044, -.006 + .020 * i), (.62, .50, .55 - .35 * i), .052, .012, .2 * i, n=6)
h.tambah(bubut([(.0765, 0), (.04, 0), (0, 0)], 32, MK + (0, .046, 0), tajam=80), cat_kuah, 'kuah_mangkuk', kepadatan=1.4, bayang=False)
def botol(x, z, w, tutup, H=.205, r=.027): c = (x, YM, z); h.tambah(bubut([(0, 0), (r - .003, 0), (r, .004), (r, H * .58), (r * .92, H * .66), (r * .45, H * .80), (r * .40, H * .90), (0, H * .90)], 24, c, tajam=50), polos(w, .16, 0, .05, .02, ((lambda P, i: np.abs(P[:, 1] - YM - H * .33) - H * .15, '#f6efdc', .5, 0.), (lambda P, i: np.abs(np.abs(P[:, 1] - YM - H * .33) - H * .12) - .0022, tutup, .5, 0.))), 'gerobak', kepadatan=.9); h.tambah(bubut([(r * .50, H * .87), (r * .50, H * .95), (r * .22, H * 1.0), (r * .14, H * 1.10), (0, H * 1.10)], 18, c, tajam=40), polos(tutup, .35), 'gerobak', kepadatan=.6)
botol(.430, -.090, '#b81d14', '#f2c230'); botol(.505, -.075, '#20110b', '#c9281e'); botol(.575, -.095, '#d9681a', '#2f8f3f', .185)
cs = np.array([.555, YM, -.575]); h.tambah(bubut([(0, .0), (.036, 0), (.038, .004), (.038, .096), (.036, .098), (.034, .096), (.034, .008), (0, .008)], 26, cs, tajam=40), alm, 'gerobak', kepadatan=.8)
for i in range(5):
    a_ = i * TAU / 5 + .4; b = cs + (np.cos(a_) * .012, .010, np.sin(a_) * .012); e = cs + (np.cos(a_) * .040, .150, np.sin(a_) * .040); d = satuan(e - b); h.tambah([sapu([b, e], persegi(.008, .003, .001, 1), atas=(np.cos(a_), 0, np.sin(a_))), bola((.0150, .0230, .0045), tuple(e + d * .018), 12, 7, np.stack([np.cross(d, satuan(np.cross((0, 1, 0), np.cross(d, (np.cos(a_), 0, np.sin(a_)))) if False else np.array([np.cos(a_), 0, np.sin(a_)]))), d, np.cross(np.cross(d, np.array([np.cos(a_), 0, np.sin(a_)])), d)], 1))], alm, 'gerobak', kepadatan=.5)
h.tambah(bubut([(0, 0), (.036, 0), (.044, .020), (.045, .045), (.041, .050), (.038, .046), (.037, .034), (0, .032)], 26, (.440, YM, -.560), tajam=50), polos('#c23a1c', .3, 0, .1, .006, ((lambda P, i: .040 - np.hypot(P[:, 0] - .440, P[:, 2] + .560), '#f3f1ea', .2, 0.),)), 'gerobak', kepadatan=.8)
# ---------------------------------------------------------------- lampu gantung, handuk, kentongan
h.tambah([silin(LP + (0, .012, 0), LP - (0, .030, 0), .0030, bevel=.0005, sisi=8), bubut([(.012, -.030), (.014, -.040), (.030, -.052), (.062, -.074), (.064, -.078), (.060, -.076), (.028, -.056), (.010, -.050)], 28, LP, tajam=60, tutup=True)], cm, 'lampu', kepadatan=.7, bayang=False); h.nyala(bola((.020, .024, .020), tuple(LP - (0, .074, 0)), 16, 11), 'lampu', '#fff5d6', '#ffe6a0', .3); h.tambah(balok((2 * XB, .020, .030), .004, 1, (0, LP[1] + .012, LP[2])), ck, 'gerobak', kepadatan=.4)
hx, hy, hz = -.170, .925, -1.135; r_ = .0230; pr = [(hz + r_ + .001 + .004 * np.sin(q * 5), hy - .235 + .235 * q) for q in np.linspace(0, 1, 10)] + [(hz + np.cos(a_) * r_, hy + np.sin(a_) * r_) for a_ in np.linspace(.25, np.pi - .25, 7)] + [(hz - r_ - .001 - .004 * np.sin(q * 4), hy - .200 * q) for q in np.linspace(0, 1, 9)]
def cat_handuk(P, N, px, info): n = len(P); g = derau(P / .0016, 3); y = P[:, 1]; w = np.tile(lin('#f6f2e8'), (n, 1)) * (1 + .10 * g)[:, None]; e = np.minimum(np.abs(y - hy + .195), np.abs(y - hy + .160)) - .007; w = campur(w, lin('#d23b52'), topeng(np.minimum(e, np.abs(y - hy + .178) - .003), px, 1.4)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .95), logam=np.zeros(n))
def bobot_handuk(V): t = np.clip((hy - .02 - V[:, 1]) / .06, 0, 1); W = np.zeros((len(V), len(h.r.nama))); W[:, h.r.idx['handuk']] = t; W[:, h.r.idx['gerobak']] = 1 - t; return W
kx_ = np.linspace(-.068, .068, 11); h.b.tambah(sapu([(hx, y, z) for z, y in pr], np.array([(x, .0035 + .0035 * np.sin(x * 95)) for x in kx_] + [(x, .0 + .0035 * np.sin(x * 95)) for x in kx_[::-1]])[::-1], atas=[(0, np.sin(a_), np.cos(a_)) for a_ in np.concatenate([np.full(10, .0), np.linspace(.25, np.pi - .25, 7), np.full(9, np.pi)])], tajam=60), cat_handuk, tulang=bobot_handuk, kepadatan=1.2, bayang=False, tinggi=lambda P: .0008 * derau(P / .0024, 3))
bb = bambu('#c79a4e', .40, 1, .06, .40); ck_ = KT - (0, .215, 0); M = Medan().tambah(silinder(ck_ - (0, .110, 0), ck_ + (0, .110, 0), .034, .006)); M.tambah([torus(ck_ + (0, y, 0), .0325, .0035) for y in (-.098, .098)], .004); M.kurang(kapsul(ck_ - (-.02, .072, .010), ck_ + (.02, .072, -.010), .024) if False else kotak(ck_ + (.016, 0, -.030), (.012, .150, .060), .004, roty(-.45)), .002); M.kurang(silinder(ck_ - (0, .086, 0), ck_ + (0, .086, 0), .025, .004), .001); h.sdf(M, .0060, 1300, bb, 'kentongan', kepadatan=1., bayang=False)
tl_ = polos('#d9c79c', .92, 0, .14, .003); h.tambah([sapu(haluskan_jalur([ck_ + (0, .106, 0), ck_ + (0, .150, 0), KT], 4), lingkaran(.0026, 6)), lilitan(ck_ + (0, .110, 0), ck_ + (0, .124, 0), .003, .0025, 3, 6, 10)], tl_, 'kentongan', kepadatan=.5, bayang=False); cp_ = KT + (.105, 0, -.004); h.tambah([silin(cp_, cp_ - (0, .150, 0), .0024, bevel=.0005, sisi=6)], tl_, 'pemukul', kepadatan=.4, bayang=False); h.tambah(bubut([(0, -.148), (.0075, -.150), (.0080, -.200), (.0085, -.270), (.0130, -.285), (.0140, -.300), (.0100, -.312), (0, -.315)][::-1], 18, cp_, tajam=60), kayu('#8a5528', '#4a2812', 1, .8, .45), 'pemukul', kepadatan=.8, bayang=False); h.tambah([silin((-XB + .010, YT + .006, KT[2]), (KT[0] + .125, YT + .006, KT[2]), .0065, bevel=.001, sisi=10)] + [ring((x, YT + .000, KT[2]), (1, 0, 0), .0115, .0022, 16, 6) for x in (KT[0], cp_[0])], besi, 'gerobak', kepadatan=.4)
# ---------------------------------------------------------------- bakso di sendok, uap
for d in ((-.016, .002, .010), (.017, .001, .006), (.0, .003, -.018)): bk(S0 + d, .0195, 'bakso_racik', .8)
bu = Bahan('uap', '#ffffff', 1., 0., tembus=.24)
for i in range(4): j = asap_bola(np.random.default_rng(i + 21), 6, .052); q = Jala(j.V + PC + (0, YP + .03, 0), j.F, j.N, bu); q.tulang = 'uap%d' % (i + 1); h.b.bening.append(q)
h.rakit(1792, 1152)
# ---------------------------------------------------------------- gerak
S_ = lambda t, D, f=0.: np.sin(TAU * t / D + f); U0 = PC + (0, YP + .03, 0)
def uap(R, T, t, D, lama, kuat, dorong=(0, 0, 0)):
    for i in range(4): n = max(1, round(D / lama)); a = (t / D * n + i / 4.) % 1.; s = kuat * (.35 + 1.05 * a) * float(ss(a / .15) * ss((1 - a) / .5)); b = 'uap%d' % (i + 1); R[b] = np.eye(3) * max(s, .001); T[b] = np.array([.05 * np.sin(4 * a + i * 2.), -.055 + .52 * a, .04 * np.cos(3 * a + i * 1.7)]) + np.asarray(dorong, float) * a ** 1.3
def dasar(t, D, kuat=.80): R, T = {}, {}; uap(R, T, t, D, 2., kuat); R['lampu'] = rotz(.045 * S_(t, D / 2)) @ rotx(.03 * S_(t, D, .8)); R['handuk'] = rotx(.05 * S_(t, D / 2, 1.)); R['kentongan'] = rotz(.02 * S_(t, D / 2, .4)); R['pemukul'] = rotz(.03 * S_(t, D / 2, 2.)); R['bakso_racik'] = np.eye(3) * .001; R['kuah_mangkuk'] = np.diag([.3, 1., .3]); T['kuah_mangkuk'] = (0, -.026, 0); return R, T
klip(h, 'Diam', 4., lambda t, u: dasar(t, 4.))
def melaju(t, u):
    R, T = dasar(t, 3.2, .0); uap(R, T, t, 3.2, 1.6, .55, (0, 0, -.55)); R['gerobak'] = rotx(.045 + .006 * S_(t, .8)) @ rotz(.008 * S_(t, 1.6)); T['gerobak'] = np.array([0, .0035 * S_(t, .4), 0])
    for q in SISI: R['roda_' + q] = rotx(TAU * 2 * u)
    R['lampu'] = rotx(.16 * S_(t, .8) - .05) @ rotz(.08 * S_(t, 1.6)); R['handuk'] = rotx(.16 + .10 * S_(t, .8, 1.)); R['kentongan'] = rotx(.10 * S_(t, .8, .6)) @ rotz(.05 * S_(t, 1.6)); R['pemukul'] = rotx(.13 * S_(t, .8, .2)) @ rotz(.04 + .04 * S_(t, 1.6, 1.)); return R, T
klip(h, 'Melaju', 3.2, melaju)
# meracik: tutup dibuka, sendok turun mengambil bakso dan kuah, dituang ke mangkuk, sendok kembali ke kait, tutup ditutup
pt = [(0, S0, 0, 0), (1.0, S0, 0, 0), (1.35, S0 + (0, .035, -.045), .0, 0), (2.0, (PC[0] + .08, 1.245, PC[2] + .03), -.25, 0), (2.7, (PC[0] + .07, 1.000, PC[2] + .06), -.55, 0), (3.1, (PC[0] + .03, .962, PC[2] + .0), -.40, 0), (3.5, (PC[0] + .01, .972, PC[2] - .04), -.10, 0), (4.2, (PC[0] + .04, 1.215, PC[2] + .02), -.08, 0), (5.0, MK + (-.030, .215, .030), -.05, .0), (5.4, MK + (-.028, .150, .044), -.10, 0), (6.1, MK + (-.022, .140, .060), -1.42, 0), (6.7, MK + (-.022, .145, .060), -1.42, 0), (7.4, MK + (-.050, .260, .050), -.2, 0), (8.2, S0 + (0, .055, -.060), 0, 0), (8.6, S0 + (0, .030, -.032), 0, 0), (8.95, S0, 0, 0), (11., S0, 0, 0)]
tk_ = np.array([p[0] for p in pt]); FS = PchipInterpolator(tk_, np.array([[*np.asarray(p[1], float), p[2]] for p in pt])); buka = PchipInterpolator([0, .25, 1.05, 1.25, 8.9, 9.8, 10.1, 11.], [0, 0, 1.38, 1.36, 1.36, .05, 0, 0]); jt = PchipInterpolator([5.75, 6.15, 6.35], [0, 1, 1.])
def racik(t, u):
    R, T = dasar(t, 11., .0); b = float(buka(t)); uap(R, T, t, 11., 1.83, .80 + .75 * min(b / 1.3, 1)); R['tutup_panci'] = rotz(b); q = FS(t); R['sendok'] = rotx(q[3]); T['sendok'] = q[:3] - S0; ada = float(ss((t - 3.05) / .25) * ss((10.85 - t) / .35)); f = float(jt(np.clip(t, 5.75, 6.35))); pw = np.array([MK[0] + .004, MK[1] + .052, MK[2] - .004]); p = q[:3] * (1 - f) + pw * f + np.array([0, .035 * np.sin(np.pi * f), 0]); T['bakso_racik'] = p - S0; R['bakso_racik'] = np.eye(3) * max(ada, .001) @ rotx(q[3] * (1 - f) - .9 * f * 0)
    k = float(ss((t - 5.9) / .8) * ss((10.85 - t) / .5)); R['kuah_mangkuk'] = np.diag([.3 + .7 * k, 1., .3 + .7 * k]); T['kuah_mangkuk'] = (0, -.026 * (1 - k), 0); return R, T
klip(h, 'Meracik Bakso', 11., racik, False)
ket = [.7, 1.0, 1.3, 2.1, 2.4, 2.7]
def panggil(t, u):
    R, T = dasar(t, 4.); e = float(ss(t / .3) * ss((3.9 - t) / .6)); a = 0.
    for k in ket: x = (t - k) / .15; a += float(np.clip(1 - x * x, 0, 1) ** 2)
    R['pemukul'] = rotz(.03 * S_(t, 2., 2.) * (1 - e) + e * (.16 - .345 * a)); R['kentongan'] = rotz(.02 * S_(t, 2., .4) * (1 - e) - e * sum(.10 * np.exp(-max(t - k, 0) * 5) * np.sin(max(t - k, 0) * 16) * (t > k) for k in ket)); return R, T
klip(h, 'Memanggil Pembeli', 4., panggil, False); h.simpan('gerobak_bakso')
