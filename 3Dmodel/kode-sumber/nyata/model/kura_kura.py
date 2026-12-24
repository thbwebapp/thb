"""Kura-kura darat: tempurung kubah berkeping dengan cincin pertumbuhan, kaki kokoh bersisik, paruh tanduk; kepala dan kaki bisa masuk ke tempurung. Klip: Diam, Jalan, Sembunyi."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from reptil import *
h = Reptil('Kura-kura'); h.sigma = .030; S_ = .25
DP = [(.33, .37, .44), (.53, .315, .40), (.585, .115, .56)]; BL = [(.29, .35, -.55), (.49, .30, -.44), (.505, .115, -.60)]
h.rangka_reptil((.42, -.35), [(.44, 0)], (.42, .28), [(.352, .40), (.360, .60), (.425, .77)], (.535, .93), (.495, .95), [(.30, -.80), (.24, -.96)], DP, BL)
A_, B_, H_, YR, ZC = .655, .835, .585, .345, -.05
D_ = Medan(); D_.tambah(elips((0, YR, ZC), (A_, H_, B_))); D_.iris(kotak((0, YR + .45, ZC), (2.4, .94, 2.6), .01), .02); D_.tambah(elips((0, YR + .008, ZC), (A_ * 1.075, .058, B_ * 1.065)), .055)
def angkat(P):                                                                            # bibir tempurung melengkung naik di atas leher dan ekor
    x, y, z = P.T; return (.150 * np.exp(-(x / .34) ** 2) * ss((z - .30) / .42) + .055 * np.exp(-(x / .30) ** 2) * ss((-z - .42) / .40)) * ss((.86 - y) / .40)
def bengkok(P): Q = np.array(P, float); Q[:, 1] -= angkat(P); return Q
T_ = Medan(); T_.tambah(bebas(lambda P: D_.nilai(bengkok(P)) * .92, np.array([-.80, .20, -1.05]), np.array([.80, 1.06, .95]))); T_.tambah(elips((0, .325, ZC), (A_ * .93, .150, B_ * .90)), .03); T_.iris(kotak((0, .70, ZC), (2.4, 1.0, 2.6), .02), .03)
LB = [((0, .345, .88), (.47, .105, .44)), ((0, .335, -.93), (.45, .085, .36))]
for c_, r_ in LB: T_.kurang(elips(c_, r_), .035)
def uv(P):
    P = bengkok(P); x, y, z = P[:, 0] / (A_ * 1.05), np.maximum((P[:, 1] - YR) / H_, 0), (P[:, 2] - ZC) / (B_ * 1.04); r = np.hypot(x, z); f = np.arctan2(r, y) / (np.pi / 2); return np.stack([x / np.maximum(r, 1e-6) * f, z / np.maximum(r, 1e-6) * f], 1)
ct = [(0, z) for z in (.70, .36, .0, -.36, -.68)] + [(sg * x, z) for sg in (1, -1) for x, z in ((.47, .52), (.545, .18), (.545, -.19), (.46, -.52))] + [(np.sin(a) * .985, np.cos(a) * .985) for a in np.linspace(0, TAU, 25)[:-1]]
kp = Keping(ct, uv); warna_kp = np.random.default_rng(4).uniform(-1, 1, (len(ct), 3))
def relief(P): e, i, q = kp(P); at = ss((P[:, 1] - .285) / .03) * (1 - .80 * ss((np.linalg.norm(uv(P), axis=1) - .90) / .08)); return at * (.0165 * ss(e / .035) + .010 * ss(e / .16) + .0024 * np.sin(e * 190.) * ss(e / .03) * ss((.17 - e) / .05))
T_.geser(relief)
tp = [lin(c) for c in ('#5f5a2c', '#8f7a3e', '#c9ab62', '#2f2a18', '#d9c58d')]
def cat_t(P, N, px, info):
    e, i, q = kp(P); n = len(P); v = fbm(P / .07, 3, 4); j = np.linalg.norm(q, axis=1); w = campur(np.tile(tp[0], (n, 1)), tp[1], ss(e / .15)); w = campur(w, tp[2], ss((e - .085) / .075) * .80); w = w * (1 + .10 * np.sin(e * 190.) * ss((.17 - e) / .05) + .14 * v + .10 * warna_kp[i, 0])[:, None]; w = campur(w, tp[3], np.exp(-(e / .013) ** 2) * .9); w = campur(w, tp[3], ss((fbm(P / .035, 2, 8) - .30) / .12) * .30); bw = ss((.300 - bengkok(P)[:, 1]) / .03); g = np.minimum.reduce([np.abs(P[:, 0])] + [np.abs(P[:, 2] - z + .10 * np.abs(P[:, 0])) for z in (.36, .10, -.16, -.42)]); wp = campur(np.tile(tp[4], (n, 1)), tp[3], np.exp(-(g / .010) ** 2) * .7) * (1 + .12 * v)[:, None]; w = campur(w, wp, bw); dl = ss((e_dalam(P) + .012) / .012); w = campur(w, lin('#1c1812'), dl * .92); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.46 + .12 * v + .2 * np.exp(-(e / .013) ** 2) + .3 * dl, .1, 1), logam=np.zeros(n))
bk = [elips(*q_) for q_ in LB]; _bk = [Medan().tambah(b) for b in bk]
def e_dalam(P): return -np.minimum(_bk[0].nilai(P), _bk[1].nilai(P)) - .03
jt = dari_medan(T_, .018, 9000, detail=True); jt.medan = T_; h.keras(jt, cat_t, 'pinggul')
# ---- kulit: leher, kepala, kaki, ekor
M = Medan(); lh = lorong([((.352, .22), .125, .100, .095), ((.350, .48), .118, .096, .098), ((.385, .70), .110, .092, .098), ((.475, .86), .114, .096, .098), ((.535, .96), .122, .100, .085)], (.05, .05)); M.tambah(lh, .02, h.tl_); et = lorong([((.33, -.62), .085, .080, .070), ((.275, -.88), .055, .055, .050), ((.215, -1.03), .022, .022, .020)], (.03, .02)); M.tambah(et, .02, h.ruas_bobot(h.ne, (0, .20, -1.06), .5))
for kode, B in (('d', [((.24, .375, .42), .130), ((.40, .345, .40), .130), ((.535, .30, .415), .118), ((.575, .19, .51), .108), ((.592, .085, .575), .104), ((.600, .055, .60), .102)]), ('b', [((.20, .355, -.56), .140), ((.36, .325, -.50), .140), ((.488, .285, -.455), .125), ((.500, .18, -.56), .112), ((.508, .080, -.62), .112), ((.510, .058, -.61), .110)])):
    for q, sg in SISI.items(): M.tambah(urat([cr_x(b[0], sg) for b in B], [b[1] for b in B]), .03, h.tag_sebar(kode, q, np.array(B[-1][0]) - (0, .05, 0)))
M.iris(kotak((0, 1.0, 0), (3, 2.0, 4), .02), .03)
A = Moncong(h, M, [((.540, .88), .118, .112, .055), ((.533, .98), .146, .128, .030), ((.529, 1.08), .136, .116, .022), ((.527, 1.17), .102, .092, .019), ((.526, 1.215), .076, .068, .018, 2.3)], [((.492, .92), .118, .040, .085), ((.507, 1.00), .138, .020, .080), ((.511, 1.09), .124, .014, .060), ((.512, 1.17), .088, .012, .040), ((.513, 1.205), .062, .011, .030, 2.2)], .42, .035, bulat=(.06, .042), bulat_b=(.05, .036), rongga_a=((0, .517, 1.08), (.085, .010, .115)), rongga_b=((0, .519, 1.075), (.085, .010, .110)), rapat=.0)
A.s = .018; M.tambah(elips((0, .515, 1.245), (.026, .022, .018)), .014, 'kepala'); dua(lambda sg: (M.kurang(elips((sg * .118, .578, 1.075), (.038, .036, .042)), .010), M.tambah(torus((sg * .124, .580, 1.076), .037, .009, (sg * .9, .12, .4)), .010, 'kepala'), M.kurang(elips((sg * .022, .566, 1.255), (.008, .007, .010)), .004), M.kurang(elips((sg * .132, .555, .950), (.012, .030, .028)), .010)))
kl, tb, kr = lin('#77704f'), lin('#3c3826'), lin('#c2b283')
def warna(P, N, px, info):
    n = len(P); v = fbm(P / .11, 3, 4); w = np.tile(kl, (n, 1)) * (1 + .18 * v)[:, None]; w = campur(w, kr, ss((fbm(P / .05, 2, 7) - .22) / .16) * .35); w = campur(w, kr, ss((-N[:, 1] - .3) / .5) * .35); w = campur(w, tb, ss((.10 - P[:, 1]) / .10) * .30); y = P[:, 1]; z = P[:, 2]; x = np.abs(P[:, 0]); pr = ss((z - 1.10) / .04) * ss((.050 - np.abs(y - .517)) / .02); w = campur(w, lin('#5b4a26'), pr * .85); g = np.exp(-(((y - .545 + .25 * (1.0 - z) * 0) / .010) ** 2)) * ss((1.06 - z) / .05) * ss((z - .70) / .1) * ss((x - .05) / .03); w = campur(w, kr, g * .6); r = A.cat(P, N, dict(warna=w, kasar=np.full(n, .66) - .25 * pr, bulu=1.), dalam='#c98a82', bibir='#4a3f26', tebal_bibir=.4); return r
kaki = lambda P: ss((np.abs(P[:, 0]) - .30) / .08) * ss((.42 - P[:, 1]) / .05); kc = kat_campur(kat_sisik(warna, sk=.030, kasar=.66, relief=.0034, kontras=.40, acak=.8, tepi=.18), kat_sisik(warna, sk=.062, kasar=.60, relief=.0110, kontras=.55, acak=.75, tepi=.20), kaki); h.kulit(M, .0165, 12500, *kc, halus_bobot=6, fokus=[((0, .53, 1.07), .30, 1.7)], sisa=.004)
ck = lambda p, a: duri([np.array(p) - (np.sin(a) * .03, 0, np.cos(a) * .03), np.array(p) + (np.sin(a) * .026, -.004, np.cos(a) * .026), np.array(p) + (np.sin(a) * .062, -.030, np.cos(a) * .062)], .024, .006, 10, 4, elips=(1.05, .72))
for kode, c, ang, ind in (('d', (.600, .034, .60), (-.75, -.38, 0, .38, .76), 'telapak_depan_%s'), ('b', (.510, .034, -.61), (-.55, -.18, .20, .58), 'telapak_belakang_%s')): h.keras([ck(np.array(c) + np.array([np.sin(a), 0, np.cos(a)]) * .098, a) for a in ang], cat_tanduk('#cdbb8c', '#8d7a4e', sk=.02, kasar=.42), ind, dua=True, kepadatan=.8)
h.mata((.1190, .5800, 1.0750), .0350, (.88, .14, .42), iris='#7a4c1c', pupil='bulat', kelopak='#6a6345', tutup=.34, bawah=.26, sklera='#2c2012', besar_iris=1.28)
A.lidah([((.500, .97), .058, .012, .016), ((.506, 1.08), .056, .011, .014), ((.508, 1.15), .036, .009, .012)], '#cf8a86', bulat=(.03, .03)); h.rakit(1536, 1024)
h.klip_diam(4., napas=.004, toleh=.30, kepala=.08, ekor=.10); h.klip_jalan(1.6, .26, .050, amp=.0, amp_e=.10, guling=.025, geleng=.3, naik=.008, extra=lambda t, u, R, T: R.update(gab(R, {'leher1': rotx(.03 * np.sin(TAU * 2 * u)), 'kepala': rotx(-.03 * np.sin(TAU * 2 * u))})))
def sembunyi(t):
    b = float(ss((t - .25) / .55) * ss((3.25 - t) / 1.05)); g = float(ss((t - .15) / .45) * ss((3.40 - t) / .95)); T = {'pinggul': np.array([0, -.150 * b, 0]), 'leher1': np.array([0, -.010, -.46]) * g, 'ekor1': np.array([0, .01, .22]) * g}; R = {'leher1': rotx(.05 * g), 'leher2': rotx(.22 * g), 'leher3': rotx(.24 * g), 'kepala': rotx(-.40 * g)}; int_ = float(jendela(t, 2.45, 3.3, .3)); R['kepala'] = R['kepala'] @ roty(.22 * int_ * np.sin(TAU * (t - 2.5) / 1.1))
    for q, sg in SISI.items(): T['lengan_atas_' + q] = np.array([-sg * .05, -.02, -.20]) * b; T['paha_' + q] = np.array([-sg * .06, -.01, .16]) * b
    s = {}
    for k, sg in (('k', 1), ('n', -1)): s['d' + k] = (-sg * .10 * b, .085 * b, -.30 * b, -.15 * b, sg * -.5 * b); s['b' + k] = (-sg * .07 * b, .075 * b, .20 * b, .1 * b, sg * .5 * b)
    return h.berdiri(gab(R, h.mulut(0), h.kedip(max(jendela(t, .55, 2.55, .18), 0))), T, s)
h.tambah_klip('Sembunyi', 3.5, sembunyi); h.simpan('kura_kura', skala=S_)
