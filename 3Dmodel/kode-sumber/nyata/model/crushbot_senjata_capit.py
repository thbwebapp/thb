"""Senjata Crush Bot: capit. Dua cakar baja berlapis ganda dengan gerigi, pasak, dan ujung runcing, digerakkan silinder hidrolik. Klip: Diam, Serang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tarung import *
J = np.array([.110, -.030, .060]); A0, L0 = np.array([.036, .028, .050]), np.array([.110 + .062, .028, .060 + .072]); tl = []
for q, sg in SISI.items(): m = np.array([sg, 1, 1]); tl += [('capit_' + q, 'akar', J * m), ('silinder_capit_' + q, 'akar', A0 * m), ('batang_capit_' + q, 'capit_' + q, L0 * m)]
h = Senjata('Senjata Capit', *tl); h.dudukan(.26); ak = cat_k('aksen', .34, kotor=.5)
M = Medan().tambah(kotak((0, -.030, .050), (.250, .024, .050), .006)); [M.tambah(silinder((sg * J[0], y0, J[2]), (sg * J[0], y1, J[2]), .0300, .003)) for sg in (-1, 1) for y0, y1 in ((.0065, .0170), (-.0770, -.0665))]; [M.tambah(kotak((sg * J[0], y, .046), (.060, .0105, .046), .003)) for sg in (-1, 1) for y in (.01175, -.07175)]; [M.tambah(kotak((sg * J[0], -.030, .036), (.060, .092, .016), .004)) for sg in (-1, 1)]; M.tambah(kotak((0, .0125, .044), (.110, .012, .040), .004)); [M.tambah(kotak((sg * A0[0], .0230, .046), (.030, .012, .036), .004), .002) for sg in (-1, 1)]; h.sdf(M, .0052, 2400, ANODA(), 'akar', kepadatan=.8)
LU = haluskan_jalur([(-.024, -.006), (-.006, -.0255), (.026, -.014), (.066, .026), (.098, .080), (.112, .140), (.103, .200), (.072, .252), (.034, .282), (.008, .2935)], 3); DL = [(.000, .2880), (.004, .2800)]
g = haluskan_jalur([(.004, .2760), (.024, .2560), (.047, .2260), (.064, .1800), (.066, .1340), (.052, .0860), (.022, .0460), (-.014, .0220)], 3); gg = [g[0]]
for i in range(1, len(g) - 1):
    gg.append(g[i])
    if 1 <= i <= 12 and i % 2: t = satuan(g[i + 1] - g[i]); nn = np.array([-t[1], t[0]]); nn = nn if nn @ (np.array([-.02, .15]) - g[i]) > 0 else -nn; gg += [g[i] + (g[i + 1] - g[i]) * .30 + nn * .0095, g[i] + (g[i + 1] - g[i]) * .52]
P = np.vstack([LU, DL[:1], gg, [(-.0255, .012)]]) + (J[0], J[2]); hl = [cakram_((J[0] + x, J[2] + z), r, 18) for x, z, r in ((.045, .043, .0125), (.082, .098, .0125), (.086, .158, .0110), (.064, .216, .0085))] + [cakram_((J[0], J[2]), .0100, 18)]
if (P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1)).sum() < 0: P = P[::-1]
for y in (-.0110, -.0490): h.tambah(plat_datar(P, .0085, y, .0010, [q if (q[:, 0] * np.roll(q[:, 1], -1) - q[:, 1] * np.roll(q[:, 0], -1)).sum() > 0 else q[::-1] for q in hl]), ak, 'capit_%s', kepadatan=1., bayang=False, dua=True) if 0 else h.keras(plat_datar(P, .0085, y, .0010, hl), ak, 'capit_%s', 1., True, None, False)
at = lambda x, z: np.array([J[0] + x, J[1], J[2] + z]); by = np.array([0, .024, 0])
h.keras([silin(at(x, z) - by * 1.06, at(x, z) + by * 1.06, r, bevel=.0012, sisi=14) for x, z, r in ((.066, .070, .0072), (.090, .128, .0072), (.080, .188, .0066))] + [baut(at(x, z) + (0, sg * .0235, 0), (0, sg, 0), .0060) for x, z in ((.066, .070), (.090, .128), (.080, .188)) for sg in (-1, 1)], BAJA(.25), 'capit_%s', .5, True, None, False)
h.keras([silin(at(0, 0) - (0, .0350, 0), at(0, 0) + (0, .0350, 0), .0200, bevel=.0015, sisi=24)], ANODA(), 'capit_%s', .6, True, None, False); h.keras([silin(at(0, 0) - (0, .0500, 0), at(0, 0) + (0, .0500, 0), .0095, bevel=.0015, sisi=18), baut(at(0, 0) + (0, .0472, 0), (0, 1, 0), .0115)], BAJA(.22), 'akar', .5, True)
# ujung runcing baja di antara dua pelat
M = Medan().tambah(rantai([(J[0] + .050, J[1], J[2] + .250), (J[0] + .012, J[1], J[2] + .2815), (J[0] - .018, J[1], J[2] + .2960), (J[0] - .058, J[1], J[2] + .3010)], [.0190, .0170, .0135, .0022])); M.iris(kotak(at(0, .28), (.3, .029, .2), .002), .003); h.sdf(M, .0045, 700, TAJAM(), 'capit_%s', kepadatan=1., dua=True, bayang=False)
# silinder hidrolik tiap sisi
D0 = satuan(L0 - A0); LL = np.linalg.norm(L0 - A0); h.keras([silin(A0 - D0 * .002, A0 + D0 * .088, .0140, bevel=.002, sisi=20), silin(A0 + D0 * .084, A0 + D0 * .096, .0162, bevel=.0015, sisi=20), silin(A0 - (0, .011, 0), A0 + (0, .011, 0), .0135, bevel=.0012, sisi=18)], GELAP(), 'silinder_capit_%s', .7, True, None, False); h.keras([silin(L0 - D0 * .070, L0 - D0 * .004, .0068, bevel=.0008, sisi=16)], KROM(), 'batang_capit_%s', .6, True, None, False); h.keras([silin(L0 - (0, .0100, 0), L0 + (0, .0100, 0), .0110, bevel=.001, sisi=18)], ANODA(), 'batang_capit_%s', .6, True, None, False); h.keras([silin(L0 - (0, .042, 0), L0 + (0, .014, 0), .0052, bevel=.001, sisi=12), silin(L0 - (0, .036, 0), L0 - (0, .0102, 0), .0085, bevel=.001, sisi=16)], BAJA(.22), 'capit_%s', .5, True, None, False); h.keras([silin(A0 - (0, .012, 0), A0 + (0, .015, 0), .0052, bevel=.001, sisi=12), baut(A0 + (0, .0125, 0), (0, 1, 0), .0072)], BAJA(.22), 'akar', .5, True)
h.rakit(1024, 768); AN = kunci_((0, 0), (.1, -.25), (.25, .50), (.4, .50), (.6, 0), (.7, 0))
def ps(a):
    R = {}
    for q, sg in SISI.items(): m = np.array([sg, 1, 1]); W = roty(-sg * a); E = J * m + W @ ((L0 - J) * m); Q = bidik(A0 * m, E, (L0 - A0) * m); R['capit_' + q] = W; R['silinder_capit_' + q] = Q; R['batang_capit_' + q] = W.T @ Q
    return R, {}
h.klip2(.7, lambda t, u: ps(-.04 * np.sin(TAU * u)), lambda t, u: ps(AN(t))); h.simpan('crushbot_senjata_capit', info=dict(game='Crush Bot'))
