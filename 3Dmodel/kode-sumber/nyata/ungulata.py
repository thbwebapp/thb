"""ungulata.py v3.0 - hewan berkuku (sapi, kambing, rusa, jerapah, unta): kaki dari titik sendi, kepala pada bingkai sendiri, kuku belah."""
from mamalia import *
_D = [(.10, 2.7, 4.6, 5.0, -1.2, 1), (.55, 3.1, 4.4, 5.0, 0, 1), (1., 2.7, 3.15, 4.0, 1.3, 1), (1.35, 2.1, 2.55, 2.45, .8, .5), (1.66, 1.65, 1.8, 1.77, .2, 0), (1.87, 1.6, 1.65, 1.6, 0, 0), (2., 1.73, 1.77, 1.7, 0, 0), (2.18, 1.23, 1.2, 1.58, 0, 0), (2.5, 1., .96, 1.46, 0, 0), (2.83, 1.08, 1.04, 1.58, 0, 0), (3., 1.31, 1.27, 1.73, 0, 0), (3.3, 1.08, 1.08, 1.2, 0, 0), (3.5, 1.42, 1.42, 1.6, 0, 0)]
_B = [(.05, 3.8, 7.6, 8.3, -3.4, 1), (.45, 4.4, 8.8, 8.6, -5., 1), (.9, 3.85, 7.4, 7.4, -6.2, 1), (1.22, 2.9, 4.7, 4.9, -4.1, 1), (1.5, 2.1, 2.75, 3.1, -2.1, .6), (1.8, 1.54, 1.7, 2.1, -.5, 0), (2., 1.58, 1.7, 2.15, 0, 0), (2.2, 1.3, 1.35, 1.73, 0, 0), (2.52, 1.08, 1.08, 1.54, 0, 0), (2.84, 1.15, 1.12, 1.58, 0, 0), (3., 1.35, 1.3, 1.77, 0, 0), (3.3, 1.12, 1.12, 1.2, 0, 0), (3.5, 1.42, 1.42, 1.6, 0, 0)]
def kaki_kuku(P, g, atas=1., depan=True, akhir=3.5):
    """Penampang kaki dari 5 titik sendi; g = jari-jari tulang kering, atas = ketebalan paha/lengan atas."""
    P = np.asarray(P, float); out = []
    for t, rx, rf, rb, dz, u in (_D if depan else _B):
        if t > akhir + .01: continue
        i = min(int(t), 3); c = lerp(P[i], P[i + 1], t - i); f = g * (1 + (atas - 1) * u); out.append(((c[0], c[1], c[2] + dz * f), rx * f, rf * f, rb * f))
    return out
class Ungulata(Mamalia):
    def bangun(s, *a, D, B, g, gb=None, badan, leher, atas=1., atas_b=None, bulat=(.12, .12), otot=(), k_leher=.06, k_kaki=.05, baku=True, pantat=.15, belikat=1., **k):
        """rangka_std(*a) lalu tubuh; g/gb = jari-jari tulang kering depan/belakang."""
        s.rangka_std(*a, D, B, **k); s.M = M = Medan(); u = s.u = D[0][1] / 1.08; o = []
        if baku: H, S = np.asarray(B[0], float), np.asarray(D[0], float); o = [((S[0] * .94, S[1] + .14 * u * belikat, S[2] - .07 * u), (.075 * u, .24 * u * belikat, .13 * u), (.42, 0, .10), .05 * u, 'bahu_%s'), ((S[0] * 1.0, S[1] - .06 * u, S[2] - .21 * u), (.075 * u, .13 * u, .12 * u), (.2, 0, 0), .05 * u, 'bahu_%s'), ((H[0] * 1.05, H[1] + .12 * u, H[2] - .04 * u), (.12 * u, .12 * u, .22 * u), (.2, 0, 0), .06 * u, 'pinggul'), ((H[0] * .85, H[1] - .03 * u, H[2] - pantat * u), (.10 * u, .17 * u, .12 * u), (-.15, 0, 0), .09 * u, 'pinggul')]
        s.tubuh(M, badan, leher, kaki_kuku(D, g, atas), kaki_kuku(B, gb or g, atas_b or atas, False), k_badan=.03 * u, k_leher=k_leher * u, k_kaki=k_kaki * u, bulat=bulat, otot=o + list(otot), bulat_kaki=(.05 * u, .012 * u)); return M
    def kuku(s, w, depan, belakang, tinggi, belah, warna='#3b3029', maju=.40, wb=1., mancung=.40):
        for P, tl, q in ((s.pd, s.nd[3], 1.), (s.pb, s.nb[3], wb)): c = (P[4][0], 0, P[4][2] - depan * q); s.keras(kuku_kaki(c, w * q, depan * q, belakang * q, tinggi, belah * q, mancung), cat_tanduk(warna, None, sk=.012 * s.u), tl, dua=True, kepadatan=.8)
    # ---- kepala pada bingkai sendiri: u sepanjang kepala (0 ubun..1 ujung moncong), v ke arah dahi, x ke samping; satuan = panjang kepala L
    def kepala_kuku(s, O, th, L, bagian, bulat=(.05, .06), k=.055, pipi=None, mata=(.195, .34, .06, .042), alis=(.012, .020), hidung=(.085, .06, .05, .97, .01), lubang=(.070, 1.0, .035, .026, .018, .034), mulut=((.02, 1.03, -.075), (.075, .98, -.085), (.105, .86, -.075), (.118, .72, -.06)), dagu=(.075, .045, .10, .88, -.115), tebal_bibir=.004, soket=(1.02, .92, 1.15)):
        """hidung = (rx, rv, ru, u, v) cuping; lubang = (x, u, v, rx, rv, ru); dagu = (rx, rv, ru, u, v)."""
        O = np.array([0, *O]) if len(O) == 2 else np.asarray(O, float); d = np.array([0, -np.sin(th), np.cos(th)]); up = np.array([0, np.cos(th), np.sin(th)]); R = np.stack([[1., 0, 0], up, d], 1); s.L, s.RK, s.OK, s.mt = L, R, O, mata; M = s.M
        s.k3 = k3 = lambda x, u, v: O + L * (np.array([x, 0, 0]) + v * up + u * d); E = lambda x, u, v, rx, rv, ru, k_=.03, tg='kepala', Rx=None: M.tambah(elips(k3(x, u, v), (rx * L, rv * L, ru * L), R if Rx is None else R @ Rx), k_ * L, tg); s.E = E
        s.kep = lorong([(tuple(k3(0, b[0], b[1])[1:]), b[2] * L, b[3] * L, b[4] * L, b[5] if len(b) > 5 else 2.) for b in bagian], (bulat[0] * L, bulat[1] * L)); M.tambah(s.kep, k * L, 'kepala'); mx, mu, mv, mr = mata
        for sg in (1, -1):
            if pipi: E(sg * pipi[0], pipi[1], pipi[2], *pipi[3:6], .045)
            E(sg * (mx - mr * 1.05), mu, mv, mr * 1.25, mr * 1.30, mr * 1.75, .035); E(sg * (mx - mr * .75), mu + mr * .1, mv + mr * 1.05, mr * .95, mr * .45, mr * 1.35, .022); E(sg * lubang[0] * .75, lubang[1] - .035, lubang[2] - .005, lubang[3] * 1.5, lubang[4] * 2.0, lubang[5] * 1.2, .028)
        E(0, hidung[3], hidung[4], hidung[0], hidung[1], hidung[2], .03); E(0, dagu[3], dagu[4], dagu[0], dagu[1], dagu[2], .025, 'rahang')
        for sg in (1, -1):
            M.kurang(elips(k3(sg * (mx + mr * .12), mu, mv), (mr * soket[0] * L, mr * soket[1] * L, mr * soket[2] * L), R), .010 * L); M.kurang(elips(k3(sg * lubang[0], lubang[1], lubang[2]), (lubang[3] * L, lubang[4] * L, lubang[5] * L), R @ rotz(sg * .5)), .012 * L)
            pt_ = [k3(0, mulut[0][1], mulut[0][2])] + [k3(sg * p[0], p[1], p[2]) for p in mulut]; M.kurang(urat(pt_, [tebal_bibir * L] * (len(pt_) - 1) + [tebal_bibir * .4 * L]), .006 * L)
        s.lubang_, s.hidung_ = lubang, hidung; return s
    def uv_kepala(s, P):
        """Letak pada bingkai kepala (x, u, v) dalam satuan panjang kepala."""
        Q = (P - s.OK) @ s.RK / s.L; return Q[:, 0], Q[:, 2], Q[:, 1]
    def cat_kepala(s, P, w, hidung=None, gelap='#0b0808'):
        """Warnai cuping hidung basah dan lubang hidung; mengembalikan (w, topeng cuping)."""
        x, u, v = s.uv_kepala(P); ax = np.abs(x); l = s.lubang_; m = np.zeros(len(P))
        if hidung: h = s.hidung_; e = np.sqrt((x / (h[0] * 1.02)) ** 2 + ((v - h[4]) / (h[1] * 1.10)) ** 2); m = ss((1.05 - e) / .12 + .5) * ss((u - h[3] - h[2] * .25) / .02 + .5); w = campur(w, lin(hidung), m)
        d = np.sqrt(((ax - l[0]) / l[3]) ** 2 + ((u - l[1]) / l[5]) ** 2 + ((v - l[2]) / l[4]) ** 2); return campur(w, lin(gelap), ss((1.12 - d) / .25) * .92), m
    def mata_kuku(s, iris='#3a2314', pupil='datar', kelopak='#4a2e1c', arah=(.90, .10, .38), tutup=.48, bawah=.32, miring=-.05, masuk=.55, **k):
        mx, mu, mv, mr = s.mt; a = s.RK @ np.array([arah[0], arah[1], arah[2]]); c = s.k3(mx - mr * masuk, mu, mv); s.mata(c, mr * 1.12 * s.L, a, iris=iris, pupil=pupil, kelopak=kelopak, sklera='#1a100b', besar_iris=.98, tutup=tutup, bawah=bawah, miring=miring, **k)
    def merumput(s, nama='Merumput', D=6., moncong=(1.02, -.10), y=.03, arah=.45, bagi=None, dasar=None, belok=.18, ekor=.16, kunyah=.05, y2=.06):
        mc = s.k3(0, *moncong); ds = dict(dada=(.12, 0, 0)); ds['K:dk'] = (.13 * s.u, 0, -.10, 0); ds['K:dn'] = (-.13 * s.u, 0, .14, 0); ds['T:pinggul'] = (0, -.02 * s.u, 0); ds.update(dasar or {}); b, b1, b2 = s.tunduk(mc, y, arah, bagi, ds, -belok * .5), s.tunduk(mc, y2, arah * .85, bagi, ds, belok), s.tunduk(mc, y, arah, bagi, ds, -belok)
        def ex(t, u, R, T): e = jendela(t, 1.3, D - 1.2, .3); R['rahang'] = euler((kunyah * e * (.5 - .5 * np.cos(TAU * 1.6 * t)), kunyah * e * np.sin(TAU * 1.6 * t), 0)); R.update(gab(gelombang(s.ne, t, D, ekor, 1, 3, .4, 1.5)))
        s.klip_kunci(nama, D, [(0, {}), (1.4, b), (D * .45, b1), (D * .62, b2), (D - 1.4, b), (D, {})], extra=ex)
