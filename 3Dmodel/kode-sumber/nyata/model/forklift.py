"""Forklift gudang (tanpa merek): pemberat belakang, kap mesin, kabin terbuka berpelindung atap, jok, setir dan tuas yang bergerak, roda belakang membelok,
tiang angkat dua tingkat dengan silinder hidrolik dan rantai yang benar-benar melingkari katrol, garpu, palet kayu bermuatan kardus.
Tiang dalam naik setengah dari kereta garpu, seperti aslinya (rantai menggandakan gerak). Klip: Diam, Melaju, Mengangkat."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
from benda import _luas
h = Mesin('Forklift'); KN = '#e2631a'
cp, cb, bj, ht = cat_mobil(KN, .26, 0., kotor=.40), polos('#34383e', .48, .10, .05, kotor=.45), polos('#43484f', .5, .35, .06, kotor=.5), polos('#17191c', .55, 0, .05, .01)
kr, bs, ck = logam('#dfe3e6', .14, .03), logam('#8f959a', .34, .10, kotor=.4), logam('#e6eaed', .08, .02)
RZ = np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]]); RY = np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]])            # (z, y, x) dan (x, z, y)
def plat(P, t, x=0., r=.004, bulat=.02, n=1): return ubah(ekstrusi(np.array(poli_bulat(P, bulat)) if bulat else np.array(P, float), t, r, n=n), RZ, (x, 0, 0))
# ---------------------------------------------------------------- ukuran
RD, LD, ZD, XD = .340, .215, .450, .478                                       # roda depan (penggerak)
RB, LB, ZB, XB = .255, .160, -.930, .432                                      # roda belakang (kemudi)
PT = np.array([0, .34, .555])                                                 # engsel tiang
HMAX, ZR = .82, .690                                                          # kenaikan tiang dalam, letak rel
YK, RK, ZK = 1.905, .046, .690                                                # katrol rantai
YA, YC = 1.080, .640                                                          # jangkar rantai di tiang luar, pangkal rantai di kereta
# ---------------------------------------------------------------- tulang
h.tulang('akar', None, (0, 0, 0)); h.tulang('bodi', 'akar', (0, .42, -.2)); h.tulang('lampu_putar', 'bodi', (.27, 2.16, -.50))
PS = np.array([0, 1.165, .165]); NS = satuan((0, .80, -.60)); h.tulang('kemudi', 'bodi', PS)
for i in range(3): h.tulang('tuas_%d' % (i + 1), 'bodi', (-.215 - .055 * i, 1.10, .425))
h.tulang('tiang', 'bodi', PT); h.tulang('tiang_dalam', 'tiang', (0, 1.0, ZR)); h.tulang('kereta', 'tiang', (0, .30, .84)); h.tulang('muatan', 'kereta', (0, .11, 1.45))
h.tulang('katrol', 'tiang_dalam', (0, YK, ZK)); QA, QB = np.array([0, .585, .10]), np.array([0, .80, .640])
for q, sg in SISI.items(): h.tulang('miring_' + q, 'bodi', QA + (sg * .27, 0, 0)); h.tulang('batang_' + q, 'tiang', QB + (sg * .27, 0, 0))
h.pasang('roda_depan_%s', 'akar', (XD, RD, ZD)); h.pasang('belok_%s', 'akar', (XB - .06, RB, ZB)); h.pasang('roda_belakang_%s', 'belok_%s', (XB, RB, ZB))
PR = YK - YC + np.pi * RK + YK - YA; NR = 44
def rantai_(s, n=0.):
    """Titik rantai pada jarak s dari kereta saat tiang dalam naik n: (y, z, sudut)."""
    f = YK + n - (YC + 2 * n)
    if s < f: return YC + 2 * n + s, ZK + RK, 0.
    if s < f + np.pi * RK: a = (s - f) / RK; return YK + n + RK * np.sin(a), ZK + RK * np.cos(a), -a
    return YK + n - (s - f - np.pi * RK), ZK - RK, -np.pi
SR = np.linspace(0, PR, NR); P0 = [rantai_(s) for s in SR]
for i, (y, z, a) in enumerate(P0): h.tulang('mata_%02d' % i, 'tiang', (0, y, z))
# ---------------------------------------------------------------- bodi: rangka, spatbor, kap, dasbor, pemberat
gb = [garis_poli([(-.655, .20), (-.655, 1.3)], lebar=.004, dalam=.007, tutup=False), garis_poli([(-.60, .660), (-.06, .660)], lebar=.0035, dalam=.005, syarat=lambda P: np.abs(P[:, 0]) > .30, tutup=False)]; tgb = lambda P: np.min([g[1](P) for g in gb], 0)
def cat_bodi(P, N, px, info): r = cp(P, N, px, info); d = np.min([g[0](P) for g in gb], 0); r['warna'] = campur(r['warna'], lin('#26130a'), ss((.0045 - d) / .003) * .8); return r
M = Medan().tambah(prisma(poli_bulat([(-.66, .235), (.17, .235), (.17, .625), (-.66, .625)], .03), -.520, .520, .03, 'x'))
M.tambah(kotak((0, .44, .27), (.56, .36, .36), .03), .02); M.tambah(prisma(poli_bulat([(-.655, .60), (-.03, .60), (-.05, .93), (-.10, .985), (-.655, 1.015)], [.02, .02, .06, .05, .02]), -.455, .455, .045, 'x'), .025)
[M.kurang(kotak((sg * .52, .47, -.095), (.26, .245, .235), .035), .015) for sg in (-1, 1)]
h.sdf(M, .0165, 2500, cat_bodi, 'bodi', tinggi=tgb, kepadatan=1., h_normal=.004)
for sg in (-1, 1):                                                               # spatbor depan melengkung + pijakan
    a = np.radians(np.linspace(38, 186, 21)); P = [(sg * .478, RD + .405 * np.sin(q), ZD + .405 * np.cos(q)) for q in a]; h.tambah(sapu(P, persegi(.250, .024, .009, 2), atas=[(0, np.sin(q), np.cos(q)) for q in a]), cp, 'bodi', kepadatan=.8)
    pl = [(ZD + .405 * np.cos(q), RD + .405 * np.sin(q)) for q in a]; h.tambah(ubah(ekstrusi(np.array(pl + [(.05, .30), (.10, .235), (.20, .235), (.30, .60), (.66, .56)]), .016, .003, n=1), RZ, (sg * .352, 0, 0)), cp, 'bodi', kepadatan=.6)
    h.tambah(balok((.150, .014, .222), .004, 1, c=(sg * .462, .355, -.095)), logam('#4b4e52', .6, .1, kotor=.4), 'bodi', kepadatan=.9, tinggi=lambda P: .0030 * (np.maximum(np.cos((P[:, 0] + P[:, 2]) * 110), np.cos((P[:, 0] - P[:, 2]) * 110)) > .75))
h.tambah(balok((.86, .014, .420), .004, 1, c=(0, .634, .160)), karet('#26282b', .85), 'bodi', kepadatan=.8, tinggi=lambda P: .0022 * (np.cos(P[:, 0] * 260) > .4))
M = Medan().tambah(prisma(poli_bulat([(.345, .62), (.545, .62), (.515, 1.045), (.460, 1.105), (.350, 1.060)], [.01, .02, .05, .04, .03]), -.470, .470, .022, 'x')); h.sdf(M, .0135, 900, cp, 'bodi', kepadatan=.9)
# pemberat: denah membulat, atap landai, rongga roda, kisi angin, lubang derek
KP_ = haluskan_jalur([(-.525, -.665), (-.530, -.95), (-.505, -1.17), (-.415, -1.300), (-.22, -1.352), (0, -1.362), (.22, -1.352), (.415, -1.300), (.505, -1.17), (.530, -.95), (.525, -.665), (0, -.660)], 5, True)
M = Medan().tambah(prisma(KP_, .225, 1.050, .045, 'y')); M.iris(prisma(poli_bulat([(-1.5, .335), (-1.18, .2), (-.6, .2), (-.6, 1.045), (-.95, 1.045), (-1.30, .985), (-1.5, .93)], .05), -.7, .7, 0., 'x'), .03)
for sg in (-1, 1): M.kurang(silinder((sg * .245, RB + .010, ZB), (sg * .70, RB + .010, ZB), .318, .02), .012); M.kurang(kotak((sg * .48, .10, ZB), (.47, .32, .636), .02), .01)
[M.kurang(kotak((0, y, -1.36), (.40, .030, .11), .012), .006) for y in (.60, .665, .730, .795)]; M.kurang(silinder((0, .43, -1.5), (0, .43, -1.27), .055, .008), .012)
teks = tulisan('2,5 TON', 150); lt = .210; tt = lt * teks.height / teks.width; cap_ = [cap(teks, (0, 0, -sg), (0, 1, 0), (sg * .5, .500 - tt / 2, -.345 + sg * lt / 2), (lt, tt)) for sg in (1, -1)]
for sg, c in zip((1, -1), cap_): h.tambah(balok((.008, .080, .250), .003, 1, c=(sg * .5205, .500, -.345)), polos('#efece2', .4, motif=[(lambda P, info, c=c, sg=sg: c(P, info) * (P[:, 0] * sg > .5225), '#1a1b1d', .5, None, 'alfa')]), 'bodi', kepadatan=2.2)
def cat_pb(P, N, px, info):
    r = cb(P, N, px, info); d = np.abs(P[:, 1] - .925) - .036; s = np.abs(((-np.abs(P[:, 0]) - P[:, 2] + P[:, 1]) / .13) % 1 - .5) * .13 - .0325; m = topeng(d, px, 1.5) * (N[:, 1] < .5) * (P[:, 2] < -.70); r['warna'] = campur(r['warna'], campur(np.tile(lin('#17181a'), (len(P), 1)), lin('#f0b622'), topeng(s, px, 1.5)), m)
    return r
h.sdf(M, .0165, 2600, cat_pb, 'bodi', kepadatan=1.1, h_normal=.004)
h.tambah([silin((0, .43, -1.285), (0, .43, -1.335), .020, bevel=.003, sisi=14), silin((0, .34, -1.318), (0, .53, -1.318), .013, bevel=.003, sisi=12)], bs, 'bodi', kepadatan=.6)
for sg in (-1, 1): R_ = roty(-sg * .62); c = np.array([sg * .452, .800, -1.262]); h.tambah(balok((.085, .165, .034), .010, 2, c=c, R=R_), polos('#b3121a', .18, 0, .02, motif=[(lambda P, info: np.abs(P[:, 1] - .800) - .024, '#e8961a')]), 'bodi', kepadatan=1.); h.tambah(balok((.105, .185, .024), .008, 1, c=c + R_ @ np.array([0, 0, .010]), R=R_), ht, 'bodi', kepadatan=.6)
# ---------------------------------------------------------------- tabung gas di atas pemberat
yt, zt, rt = 1.232, -1.010, .152; pr = [(0, 0), (.055, .004), (.105, .022), (.138, .055), (rt, .105), (rt, .515), (.138, .565), (.105, .598), (.055, .616), (0, .620)]
h.tambah(bubut(pr, 36, (-.310, yt, zt), (1, 0, 0), tajam=50), polos('#c9ccc9', .34, .15, .05, .05, motif=[(lambda P, info: np.abs(P[:, 0]) - .055, '#2f7d4a')], kotor=.35), 'bodi', kepadatan=1.); h.tambah([ring((x, yt, zt), (1, 0, 0), rt + .003, .0065, 32, 6) for x in (-.165, .165)] + [ring((.305, yt, zt), (1, 0, 0), .095, .010, 26, 6)] + [silin((.300, yt + np.cos(a) * .090, zt + np.sin(a) * .090), (.268, yt + np.cos(a) * .095, zt + np.sin(a) * .095), .009, bevel=.001, sisi=8) for a in (.6, 2.6, 4.6)], bs, 'bodi', kepadatan=.6)
h.tambah([silin((.300, yt, zt), (.350, yt, zt), .020, .016, bevel=.003, sisi=16), silin((.332, yt, zt), (.332, yt + .055, zt), .009, bevel=.002, sisi=10), silin((.332, yt + .050, zt), (.332, yt + .064, zt), .026, bevel=.004, sisi=18)], logam('#c09a44', .3, .08), 'bodi', kepadatan=.6); h.tambah(pipa([(.350, yt, zt), (.392, yt - .012, zt + .02), (.404, yt - .09, zt + .07), (.395, yt - .19, zt + .10), (.390, yt - .27, zt + .10)], .009, 8, 5), ht, 'bodi', kepadatan=.5)
M = Medan(); [M.tambah(prisma(poli_bulat([(zt - .165, 1.000), (zt + .165, 1.000), (zt + .165, 1.125), (zt + .125, 1.150), (zt + .07, 1.095), (zt - .07, 1.095), (zt - .125, 1.150), (zt - .165, 1.125)], .012), x - .022, x + .022, .006, 'x')) for x in (-.165, .165)]; h.sdf(M, .010, 520, ht, 'bodi', kepadatan=.6)
# ---------------------------------------------------------------- jok, kemudi, tuas, pedal
h.sdf(kursi((0, 1.135, -.560), .47, .45, .42, .15, .09, False, .11), .0165, 1400, cat_jok('#24262a'), 'bodi', kepadatan=.9); h.tambah(balok((.36, .05, .34), .012, 1, c=(0, 1.020, -.34)), ht, 'bodi', kepadatan=.5)
h.tambah([sapu(haluskan_jalur([(sg * .262, 1.03, -.50), (sg * .285, 1.12, -.50), (sg * .285, 1.235, -.47), (sg * .285, 1.255, -.40), (sg * .285, 1.250, -.24)], 4), lingkaran(.012, 8)) for sg in (-1, 1)], ht, 'bodi', kepadatan=.5); h.tambah(sapu([(-.225, 1.142, -.33), (-.10, 1.150, -.31), (.10, 1.150, -.31), (.225, 1.142, -.33)], persegi(.046, .004, .001, 1), atas=(0, 1, 0)), polos('#c4361c', .8), 'bodi', kepadatan=.6); h.tambah(balok((.05, .022, .06), .005, 1, c=(.03, 1.154, -.31)), kr, 'bodi', kepadatan=.6)
Q = ke_sumbu(NS); h.tambah(ring(PS, NS, .165, .0125, 36, 8), karet('#17181a', .6), 'kemudi', kepadatan=.7, bayang=False); h.tambah([sapu([PS + Q @ np.array([np.cos(a) * .03, np.sin(a) * .03, -.012]), PS + Q @ np.array([np.cos(a) * .163, np.sin(a) * .163, 0])], persegi(.026, .008, .003, 1), atas=NS) for a in (np.pi / 2, np.pi / 2 + TAU / 3, np.pi / 2 - TAU / 3)] + [silin(PS - NS * .02, PS + NS * .012, .036, .028, bevel=.004, sisi=20)], ht, 'kemudi', kepadatan=.6, bayang=False)
kn = PS + Q @ np.array([np.cos(2.5) * .163, np.sin(2.5) * .163, 0]); h.tambah([silin(kn, kn + NS * .030, .008, bevel=.001, sisi=10), bola((.020, .020, .020), tuple(kn + NS * .042), 14, 9)], ht, 'kemudi', kepadatan=.5, bayang=False)
h.tambah(sapu([PS - NS * .012, PS - NS * .11, PS - NS * .22 + (0, -.02, .02), (0, .88, .372)], lingkaran(.024, 14)), ht, 'bodi', kepadatan=.5)
for i in range(3): a = h.r.pos['tuas_%d' % (i + 1)]; b = a + (0, .150, -.045); h.tambah(silin(a - (0, .03, -.009), b, .0065, bevel=.001, sisi=10), kr, 'tuas_%d' % (i + 1), kepadatan=.5, bayang=False); h.tambah(bola((.017, .022, .017), tuple(b), 14, 9), polos(('#c4261c', '#e0a21c', '#1f2226')[i], .3), 'tuas_%d' % (i + 1), kepadatan=.7, bayang=False)
h.tambah(balok((.20, .020, .065), .006, 1, c=(-.270, 1.098, .418), R=rotx(-.25)), ht, 'bodi', kepadatan=.6); h.tambah([ubah(balok((.085, .012, .105), .004, 1), rotx(-.55), (x, .705, .290)) for x in (-.16, .16)] + [silin((x, .700, .300), (x, .745, .350), .008, bevel=.001, sisi=8) for x in (-.16, .16)], ht, 'bodi', kepadatan=.5)
R0 = rotx(np.pi / 2 - .78 - np.pi / 2 + .20); c0 = np.array([.235, 1.090, .405]); h.tambah(balok((.200, .095, .020), .008, 1, c=c0, R=rotx(-.98)), ht, 'bodi', kepadatan=.7); uD = rotx(-.98) @ np.array([0, 0, -1.]); [h.tambah(silin(c0 + (dx, 0, 0) + uD * .009, c0 + (dx, 0, 0) + uD * .013, .030, bevel=.001, sisi=22), polos('#f2f0e6', .4, motif=[(lambda P, info, dx=dx: np.abs(P[:, 0] - (c0[0] + dx) - .006) - .0016, '#c4261c'), (lambda P, info, dx=dx: .0265 - np.linalg.norm(P - (c0 + (dx, 0, 0) + uD * .013), axis=1), '#22252a')]), 'bodi', kepadatan=1.8) for dx in (-.045, .045)]
# ---------------------------------------------------------------- pelindung atap
def bulat3(P, r, n=5):
    P = np.asarray(P, float); O_ = [P[0]]
    for a, b, c in zip(P[:-2], P[1:-1], P[2:]):
        u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); p, q = b + u / lu * min(r, lu * .45), b + v / lv * min(r, lv * .45); O_ += [(1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q for t in np.linspace(0, 1, n + 1)]
    return np.array(O_ + [P[-1]])
PD, PB = lambda y: .425 - (y - 1.0) * .165, lambda y: -.735 + (y - 1.0) * .115
for sg in (-1, 1):
    J = bulat3([(sg * .462, .66, .448), (sg * .478, 1.0, PD(1.0)), (sg * .462, 2.10, PD(2.10)), (sg * .462, 2.115, PB(2.115)), (sg * .478, .92, PB(.92))], .085); T_ = satuan_baris(np.gradient(J, axis=0)); h.tambah(sapu(J, persegi(.046, .062, .012, 1), atas=np.cross(np.tile((sg * 1., 0, 0), (len(J), 1)), T_)), ht, 'bodi', kepadatan=.8)
zb = np.linspace(PD(2.1) - .075, PB(2.1) + .075, 9); h.tambah([balok((.900, .030, .026), .006, 1, c=(0, 2.110, z)) for z in zb] + [balok((.900, .050, .040), .010, 1, c=(0, 2.105, z)) for z in (PD(2.1) - .005, PB(2.1) + .010)], ht, 'bodi', kepadatan=.5)
for sg in (-1, 1):                                                               # lampu kerja dan spion
    c = np.array([sg * .455, 1.860, PD(1.86) + .085]); h.tambah([bubut([(.056, .020), (.060, .010), (.058, -.02), (.034, -.052), (0, -.060)], 24, c, (0, -.10, 1), tajam=45), silin(c - (0, 0, .045), c - (0, 0, .085), .013, bevel=.002, sisi=12)], ht, 'bodi', kepadatan=.7); h.nyala(ubah(bubut([(.053, .012), (.040, .020), (0, .025)], 22, (0, 0, 0), (0, 0, 1), tajam=60), None, c), 'bodi', '#fffdf2', '#8f856a')
    m = np.array([sg * .600, 1.640, .345]); h.tambah([pipa([(sg * .470, 1.60, PD(1.60)), (sg * .540, 1.62, .345), (sg * .580, 1.640, .335)], .008, 8, 5)], ht, 'bodi', kepadatan=.4); MM = Medan().tambah(kotak(m, (.115, .165, .036), .016)); MM.kurang(kotak(m - (0, 0, .020), (.096, .146, .018), .010), .002); h.sdf(MM, .0085, 220, ht, 'bodi', kepadatan=.7); h.tambah(balok((.094, .144, .004), .001, 1, c=m - (0, 0, .0095)), logam('#e4eaee', .04, 0), 'bodi', kepadatan=.7)
cl = np.array([.27, 2.122, -.50]); h.tambah(silin(cl, cl + (0, .026, 0), .052, bevel=.006, sisi=26), ht, 'bodi', kepadatan=.6); h.kaca(bubut([(.045, .026), (.044, .085), (.034, .108), (0, .115)], 24, cl, tajam=50), 'bodi', '#ff9a1f', .55, .08); h.nyala([balok((.052, .050, .010), .003, 1, c=cl + (0, .062, 0))], 'lampu_putar', '#ffd27a', '#ff9a2a')
# ---------------------------------------------------------------- roda
cpel = polos('#e9e6dc', .36, 0, .03, .05, kotor=.45)
for q, sg in SISI.items():
    for nm, x, R, L, z, f, m, pal in (('roda_depan_', XD, RD, LD, ZD, .60, 22, 6), ('roda_belakang_', XB, RB, LB, ZB, .58, 20, 5)):
        c = np.array([sg * x, R, z]); rd, w = R * f, L / 2; cbn, tbn = cat_ban(R=R, lebar=L, pusat=c, m=m, dalam=R * .040, miring=.35); h.tambah(ubah(ban(R, L, rd, 44, 1), None, c), cbn, nm + q, tinggi=tbn, kepadatan=.9, bayang=False)
        lb_ = lambda P, info, c=c, rd=rd: np.min([np.hypot(P[:, 1] - c[1] - np.cos(b) * rd * .66, P[:, 2] - c[2] - np.sin(b) * rd * .66) for b in np.arange(pal) * TAU / pal + .3], 0) - rd * .115
        h.tambah(ubah(bubut([(0, -w * .05), (rd * .86, -w * .05), (rd * .90, -w * .88), (rd * 1.04, -w * .90), (rd * .99, -w * .7), (rd * .99, w * .7), (rd * 1.05, w * .84), (rd * 1.0, w * .90), (rd * .96, w * .66), (rd * .92, w * .22), (rd * .84, w * .10), (rd * .58, w * .14), (rd * .46, w * .34), (rd * .26, w * .40), (rd * .20, w * .62), (0, w * .66)], 36, (0, 0, 0), (sg, 0, 0), tajam=38), None, c), polos('#e9e6dc', .36, 0, .03, .05, kotor=.45, motif=[(lb_, '#0c0d0e', .9)]), nm + q, kepadatan=1., bayang=False)
        h.tambah([baut(c + (sg * w * .36, np.cos(b) * rd * .36, np.sin(b) * rd * .36), (sg, 0, 0), rd * .042, cincin=False) for b in np.arange(pal) * TAU / pal], bs, nm + q, kepadatan=.6, bayang=False)
    h.tambah([silin((sg * .30, RD, ZD), (sg * .48, RD, ZD), .085, bevel=.008, sisi=22)], bj, 'bodi', kepadatan=.5); h.tambah([silin((sg * (XB - .06), RB - .12, ZB), (sg * (XB - .06), RB + .12, ZB), .034, bevel=.004, sisi=16), silin((sg * (XB - .06), RB, ZB), (sg * XB, RB, ZB), .040, bevel=.004, sisi=16)], bj, 'belok_' + q, kepadatan=.5, bayang=False)
h.tambah(balok((.76, .090, .110), .015, 1, c=(0, RB, ZB)), bj, 'akar', kepadatan=.5); h.tambah(balok((.62, .15, .15), .02, 1, c=(0, RD, ZD - .02)), bj, 'bodi', kepadatan=.5)
# ---------------------------------------------------------------- tiang luar dan dalam (rel berpenampang U), silinder angkat, katrol
def rel(sg, x, w, d, t, y0, y1, tl):
    K = [(0, -d / 2), (w, -d / 2), (w, -d / 2 + t), (t, -d / 2 + t), (t, d / 2 - t), (w, d / 2 - t), (w, d / 2), (0, d / 2)]; K = np.array([(-sg * a, b) for a, b in K]); K = K if _luas(K) > 0 else K[::-1]; h.tambah(ubah(ekstrusi(poli_bulat(K, .003, 1), y1 - y0, .003, n=1), RY, (sg * x, (y0 + y1) / 2, ZR)), bj, tl, kepadatan=.8, bayang=False)
for sg in (-1, 1): rel(sg, .345, .046, .128, .013, .105, 2.030, 'tiang'); rel(sg, .292, .042, .098, .012, .130, 2.045, 'tiang_dalam')
h.tambah([balok((.690, .100, .030), .006, 1, c=(0, y, ZR - .080)) for y in (.215, 1.080, 1.965)] + [balok((.034, .20, .075), .008, 1, c=(sg * .300, PT[1], .590)) for sg in (-1, 1)] + [silin((sg * .270, PT[1], PT[2]), (sg * .345, PT[1], PT[2]), .050, bevel=.006, sisi=20) for sg in (-1, 1)], bj, 'tiang', kepadatan=.7, bayang=False)
h.tambah([balok((.560, .080, .034), .006, 1, c=(0, 1.780, ZR)), balok((.560, .055, .030), .006, 1, c=(0, .175, ZR - .020))], bj, 'tiang_dalam', kepadatan=.7, bayang=False)
XS = .212
for sg in (-1, 1):
    a, b = np.array([sg * XS, .160, ZR - .018]), np.array([sg * XS, 1.060, ZR - .018]); h.tambah([silin(a, b, .036, bevel=.004, sisi=24), silin(b - (0, .045, 0), b + (0, .012, 0), .042, bevel=.005, sisi=24), sapu([a + (0, .10, -.045), b + (0, -.06, -.045)], lingkaran(.008, 8))], cp, 'tiang', kepadatan=.7, bayang=False); h.tambah(silin((sg * XS, .200, ZR - .018), (sg * XS, 1.750, ZR - .018), .022, bevel=.002, sisi=20), ck, 'tiang_dalam', kepadatan=.6, bayang=False)
XT = .105
for sg in (-1, 1):
    c = np.array([sg * XT, YK, ZK]); h.tambah(bubut([(.012, .020), (RK + .008, .020), (RK + .008, .0155), (RK - .006, .0135), (RK - .006, -.0135), (RK + .008, -.0155), (RK + .008, -.020), (.012, -.020)], 28, c, (1, 0, 0), tajam=36), bs, 'katrol', kepadatan=.7, bayang=False)
    h.tambah([balok((.010, .165, .046), .003, 1, c=c + (d, -.062, 0)) for d in (-.028, .028)] + [silin(c - (.040, 0, 0), c + (.040, 0, 0), .012, bevel=.002, sisi=14)], bj, 'tiang_dalam', kepadatan=.6, bayang=False)
    def wr(V):
        s = np.array([np.argmin([(v[1] - y) ** 2 + (v[2] - z) ** 2 for y, z, _ in HR]) for v in V]) / (len(HR) - 1) * (NR - 1); i = np.clip(s.astype(int), 0, NR - 2); u = s - i; W = np.zeros((len(V), len(h.r.nama))); k0 = h.r.idx['mata_00']; W[np.arange(len(V)), k0 + i] = 1 - u; W[np.arange(len(V)), k0 + i + 1] += u; return W
    HR = [rantai_(s) for s in np.linspace(0, PR, (NR - 1) * 4 + 1)]; sr = np.unique(np.concatenate([SR[::2], SR[(SR > YK - YC - .06) & (SR < YK - YC + np.pi * RK + .06)], [PR]])); PP = [rantai_(s) for s in np.linspace(0, PR, NR * 2 - 1)]
    def cat_rantai(P, N, px, info): r = bs(P, N, px, info); s = np.array([0.] * len(P)); y = P[:, 1]; k = np.abs((y / .0286) % 1 - .5) * 2; r['warna'] = campur(r['warna'] * .75, lin('#1d1c1b'), ss((k - .72) / .14) * .85); return r
    h.b.tambah(sapu([(sg * XT, y, z) for y, z, _ in PP], persegi(.020, .0085), atas=[(0, np.sin(-a), np.cos(-a)) for _, _, a in PP]), cat_rantai, tulang=wr, kepadatan=1.4, bayang=False)
    h.tambah([silin((sg * XT, YA - .02, ZK - RK), (sg * XT, YA + .035, ZK - RK), .010, bevel=.002, sisi=12), balok((.045, .030, .050), .005, 1, c=(sg * XT, YA - .020, ZK - RK - .006))], bs, 'tiang', kepadatan=.6, bayang=False)
# silinder miring (memiringkan tiang)
for q, sg in SISI.items():
    a, b = QA + (sg * .27, 0, 0), QB + (sg * .27, 0, 0); d = satuan(b - a); L = np.linalg.norm(b - a); h.tambah([silin(a, a + d * L * .62, .030, bevel=.004, sisi=20), silin(a + d * (L * .62 - .03), a + d * (L * .62 + .008), .035, bevel=.004, sisi=20)], cp, 'miring_' + q, kepadatan=.6, bayang=False); h.tambah([silin(a + d * L * .40, b, .016, bevel=.002, sisi=16)], ck, 'batang_' + q, kepadatan=.6, bayang=False); h.tambah(silin(b - (.026, 0, 0), b + (.026, 0, 0), .028, bevel=.004, sisi=18), bs, 'batang_' + q, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- kereta garpu: pelat, rol, dua palang, sandaran beban, garpu
for sg in (-1, 1):
    h.tambah(plat([(.655, .190), (.850, .150), (.850, .640), (.655, .600)], .022, sg * .222, .003), bj, 'kereta', kepadatan=.7, bayang=False); h.tambah([silin((sg * .228, y, ZR), (sg * .276, y, ZR), .036, bevel=.004, sisi=24) for y in (.245, .545)], bs, 'kereta', kepadatan=.6, bayang=False); h.tambah([silin((sg * XT, .600, ZK + RK), (sg * XT, YC + .012, ZK + RK), .011, bevel=.002, sisi=12)], bs, 'kereta', kepadatan=.6, bayang=False)
h.tambah([balok((.980, .090, .036), .006, 1, c=(0, y, .862)) for y in (.200, .590)] + [balok((.52, .034, .120), .005, 1, c=(0, .588, .775))], bj, 'kereta', kepadatan=.8, bayang=False)
JS = bulat3([(-.470, .630, .862), (-.470, 1.235, .862), (.470, 1.235, .862), (.470, .630, .862)], .05); h.tambah(sapu(JS, persegi(.030, .034, .006, 1), atas=(0, 0, 1)), bj, 'kereta', kepadatan=.6, bayang=False); h.tambah([balok((.022, .600, .020), .004, 1, c=(x, .932, .862)) for x in np.linspace(-.47, .47, 8)[1:-1]], bj, 'kereta', kepadatan=.5, bayang=False)
GP = [(.884, .700), (.884, .072), (.892, .064), (1.930, .080), (1.938, .086), (1.932, .092), (1.50, .1065), (.950, .1065), (.932, .112), (.924, .126), (.924, .690), (.916, .700)]
for sg in (-1, 1): h.tambah(ubah(ekstrusi(np.array(GP), .115, .004, n=1), RZ, (sg * .225, 0, 0)), polos('#2a2c2f', .42, .55, .12, .05, motif=[(lambda P, info: .20 * fbm(P / .06, 3, 4) + .05 - ss((P[:, 2] - 1.0) / .3) * .06 - .0 * P[:, 0], '#85878a', .30, .9)], kotor=.3), 'kereta', kepadatan=.9, bayang=False); h.tambah(balok((.075, .055, .030), .006, 1, c=(sg * .225, .672, .874)), bs, 'kereta', kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- palet kayu dan kardus
rg = np.random.default_rng(7); paku = lambda P, info: np.maximum(np.hypot(np.abs(np.abs(P[:, 0]) - .240 - .240 * np.sign(np.abs(P[:, 0]) - .24)) - .018, ((P[:, 2] - Z0 - .05) / ((Z1 - Z0 - .1) / 6) + .5) % 1 * ((Z1 - Z0 - .1) / 6) - (Z1 - Z0 - .1) / 12) - .0045, .1265 - P[:, 1]); Z0, Z1 = .958, 1.948; kw = [kayu(w, arah=0, kasar=.78, pusat=(rg.uniform(0, .2), .3), motif=[(paku, '#6d6a66', .5, .6)]) for w in ('#c9a06a', '#bd915c', '#d0ab78')]; kz = kayu('#b98d58', arah=2, kasar=.8)
Z0, Z1 = .958, 1.948; zc = (Z0 + Z1) / 2
for y, n, lb in ((.1175, 7, .100), (.0095, 3, .110)):
    for i, z in enumerate(np.linspace(Z0 + lb / 2, Z1 - lb / 2, n)): h.tambah(balok((1.04, .019, lb), .0025, 1, c=(0, y, z), R=roty(rg.normal() * .003)), kw[i % 3], 'muatan', kepadatan=.8, bayang=False)
h.tambah([balok((.075, .088, Z1 - Z0 - .006), .003, 1, c=(x, .0635, zc)) for x in (-.480, 0, .480)], kz, 'muatan', kepadatan=.8, bayang=False)
def ikon(k):
    im = Image.new('L', (300, 150), 0); d = ImageDraw.Draw(im)
    for x in (45, 105): d.polygon([(x, 18), (x - 24, 58), (x + 24, 58)], fill=255); d.rectangle([x - 8, 56, x + 8, 112], fill=255)
    d.rectangle([18, 122, 132, 132], fill=255); d.polygon([(182, 18), (258, 18), (252, 62), (226, 80), (214, 80), (188, 62)], fill=255); d.rectangle([215, 78, 225, 116], fill=255); d.rectangle([194, 116, 246, 128], fill=255); return im
IK = ikon(0)
def kardus(c, uk, w, seed):
    c, uk = np.asarray(c, float), np.asarray(uk, float); a = lin(w); R = roty(np.random.default_rng(seed).normal() * .018); lk = [cap(IK, u, (0, 1, 0), c + R @ np.array(o), (.190, .095)) for u, o in ((R @ np.array([1., 0, 0]), (-.095, -uk[1] * .36, 0)), (R @ np.array([0, 0, 1.]), (0, -uk[1] * .36, -.095)))]
    def f(P, N, px, info):
        n = len(P); Q = (P - c) @ R; M_ = N @ R; g = derau(np.stack([Q[:, 0] / .004, Q[:, 1] / .05, Q[:, 2] / .004], 1), seed); v = fbm(P / .09, 3, seed); C = np.tile(a, (n, 1)) * (1 + .05 * g + .10 * v)[:, None]; at = np.abs(M_[:, 1]) > .6; lp = np.abs(Q[:, 0]) - .028; pita = (at | ((np.abs(M_[:, 2]) > .6) & (np.abs(Q[:, 1]) > uk[1] / 2 - .075)))
        C = campur(C, a * .35, topeng(np.abs(Q[:, 0]) - .0012, px) * at * .9); C = campur(C, lin('#c8a268') * 1.05, topeng(lp, px) * pita * .75); k = np.full(n, .88) - .5 * topeng(lp, px) * pita
        C = campur(C, lin('#3d2a1c'), np.maximum(lk[0](P, info) * (np.abs(M_[:, 2]) > .8), lk[1](P, info) * (np.abs(M_[:, 0]) > .8)) * .85); return dict(warna=np.clip(C, 0, 1), kasar=k, logam=np.zeros(n))
    h.tambah(balok(uk, .006, 2, c=c, R=R), f, 'muatan', kepadatan=1.15, bayang=False)
y0 = .1275; W_ = ['#b98a55', '#c4965f', '#b28350', '#bf9059']
for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): kardus((sx * .252, y0 + .190, zc + sz * .242), (.490, .378, .470), W_[i], 11 + i)
for i, (sx, sz) in enumerate(((-1, -1), (1, -1), (-1, 1))): kardus((sx * .250, y0 + .380 + .155, zc + sz * .240), (.480, .306, .462), W_[3 - i], 21 + i)
kardus((.240, y0 + .380 + .105, zc + .238), (.440, .206, .430), '#c9a06c', 31)
h.fps = 24; h.rakit(2048, 1152, q=80); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
S_ = lambda u, k=1, f=0.: np.sin(TAU * k * u + f)
def pose(t, D, n=0., miring=0., belok=0., setir_=0., v=0., tuas=(0, 0, 0), getar=1., bodi=(0., 0., 0.), putar_lampu=1.):
    """n = kenaikan tiang dalam (m); kereta naik 2n. miring > 0 = tiang condong ke belakang (rad)."""
    R, T = {}, {}; T['bodi'] = np.array([0, getar * .0012 * np.sin(TAU * round(9 * D) / D * t) + bodi[2], 0]); R['bodi'] = euler((bodi[0], 0, bodi[1])); R['lampu_putar'] = roty(TAU * round(D * putar_lampu) / D * t)
    R['tiang'] = rotx(-miring); T['tiang_dalam'] = np.array([0, n, 0]); T['kereta'] = np.array([0, 2 * n, 0]); R['katrol'] = rotx(-n / RK)
    for i, s in enumerate(SR): y, z, a = rantai_(s, n); y1, z1, a1 = P0[i]; T['mata_%02d' % i] = np.array([0, y - y1, z - z1]); R['mata_%02d' % i] = rotx(a - a1)
    B1 = PT + rotx(-miring) @ (QB - PT); sd = lambda w: np.arctan2(w[1], w[2]); g = sd(QB - QA) - sd(B1 - QA)
    for q in SISI: R['miring_' + q] = rotx(g); R['batang_' + q] = rotx(g + miring); R['belok_' + q] = roty(belok); R['roda_depan_' + q] = rotx(TAU * v * 10); R['roda_belakang_' + q] = rotx(TAU * v * 13)
    R['kemudi'] = putar(NS, setir_)
    for i in range(3): R['tuas_%d' % (i + 1)] = rotx(tuas[i])
    return R, T
klip(h, 'Diam', 4., lambda t, u: pose(t, 4.))
def melaju(t, u):
    b = .16 * S_(u); return pose(t, 8., .085, .070, -b, 1.5 * S_(u), u, (0, 0, 0), 1., (.004 * S_(u, 5), .010 * S_(u, 1, .3) + .003 * S_(u, 4), .003 * S_(u, 10)))
klip(h, 'Melaju', 8., melaju)
def mulus(t, a, b): x = np.clip((t - a) / (b - a), 0, 1); return float(x * x * x * (x * (6 * x - 15) + 10))
def angkat(t, u):
    n = HMAX * (.055 * mulus(t, .6, 1.8) + .945 * mulus(t, 2.4, 7.0) - .945 * mulus(t, 8.6, 13.0) - .055 * mulus(t, 13.6, 14.8)); m = .070 * (mulus(t, 1.5, 2.6) - mulus(t, 12.8, 13.9)); t1 = -.30 * max(jendela(t, .3, 1.9, .3), jendela(t, 2.1, 7.0, .3)) + .30 * max(jendela(t, 8.3, 13.0, .3), jendela(t, 13.3, 14.9, .3)); t2 = .30 * jendela(t, 1.4, 2.7, .25) - .30 * jendela(t, 12.7, 14.0, .25); gy = .0022 * np.sin(TAU * 1.6 * t) * jendela(t, 6.6, 8.4, .5)
    return pose(t, 15.4, max(n, 0.), m + gy, 0., 0., 0., (t1, t2, 0), 1. + .5 * jendela(t, .4, 7.2, .5), (.006 * mulus(t, .5, 1.5) * (1 - mulus(t, 13.6, 14.8)), 0, 0))
klip(h, 'Mengangkat', 15.4, angkat)
h.simpan('forklift', 'Forklift')
