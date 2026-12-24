"""mamalia.py v3.0 - kerangka dan bentuk standar mamalia berkaki empat (dipakai kuda, sapi, singa, anjing, dan lain-lain)."""
from hewan import *

class Mamalia(Berkaki4):
    def rangka_std(s, pinggul, punggung, dada, leher, kepala, rahang, ekor, bahu, depan, belakang, telinga=None):
        """Semua titik (y, z) pada bidang tengah atau (x, y, z). leher/ekor = daftar titik."""
        q = lambda a: np.array((0, *a) if len(a) == 2 else a, float); s.tulang('pinggul', None, q(pinggul)); s.tulang('punggung', 'pinggul', q(punggung)); s.tulang('dada', 'punggung', q(dada)); s.nl = s.deret('leher', 'dada', [q(a) for a in leher]); s.tulang('kepala', s.nl[-1], q(kepala)); s.tulang('rahang', 'kepala', q(rahang)); s.ne = s.deret('ekor', 'pinggul', [q(a) for a in ekor]); s.pasang('bahu_%s', 'dada', bahu); s.kaki4(depan, belakang)
        if telinga is not None: s.pasang('telinga_%s', 'kepala', telinga)
        s.tb = s.ruas_bobot(['pinggul', 'punggung', 'dada'], q(leher[0]), .5); s.tl_ = s.ruas_bobot(s.nl, q(kepala), .5); return s
    def tubuh(s, M, badan, leher, kaki_d, kaki_b, k_badan=.03, k_leher=.06, k_kaki=.05, bulat=(.05, .05), otot=(), bulat_kaki=(.05, .012), lebar_sendi=.34):
        """Badan, leher, kaki, dan otot (daftar (pusat, jari, R, k, tag); cermin otomatis bila x > 0)."""
        M.tambah(lorong(badan, bulat), k_badan, s.tb); s.lr = lorong(leher, (.03, .03)); M.tambah(s.lr, k_leher, s.tl_)
        for o in otot:
            c, r = np.asarray(o[0], float), o[1]; R = o[2]; k = o[3] if len(o) > 3 else .04; tg = o[4] if len(o) > 4 else None; R = np.eye(3) if R is None else (euler(R) if np.ndim(R) == 1 else R)
            if abs(c[0]) < 1e-9: M.tambah(elips(c, r, R), k, tg or s.tb); continue
            for q, sg in SISI.items(): S = np.diag([sg, 1, 1.]); t = (tg % q if isinstance(tg, str) and '%s' in tg else s.tag_kaki(tg, q) if tg in ('d', 'b') else tg) or s.tb; M.tambah(elips(c * (sg, 1, 1), r, S @ R @ S), k, t)
        for kode, B in (('d', kaki_d), ('b', kaki_b)):
            for q, sg in SISI.items():
                b = [((sg * p[0][0], *p[0][1:]), *p[1:]) for p in B]; M.tambah(lorong(b, bulat_kaki, 100), k_kaki, s.tag_kaki(kode, q, lebar_sendi))
        return M
    def tunduk(s, moncong, y=.03, arah=.9, bagi=None, dasar=None, putar_=0.):
        """Pose leher menunduk agar titik moncong (pose ikat) mencapai tinggi y; arah = putaran kepala bersih (rad, + = menunduk). Mengembalikan dict pose kunci."""
        bagi = bagi or [1 / len(s.nl)] * len(s.nl); q = np.asarray(moncong, float); q = np.array([0, *q]) if len(q) == 2 else q; D = dict(dasar or {}); d0 = sum(np.atleast_1d(D.get(n, 0.))[0] for n in ('pinggul', 'punggung', 'dada'))
        def pose(a): P = dict(D); P.update({n: (a * b, putar_ * b, 0) for n, b in zip(s.nl, bagi)}); P['kepala'] = (arah - a - d0, 0, 0); return P
        def tinggi(a): R, T = jalur_pose([(0, pose(a)), (1, pose(a))])(0); W = s.r.fk(R, T); return (W['kepala'] @ np.append(q - s.r.pos['kepala'], 1))[1]
        A = np.linspace(-.5, 3.0, 80); H = np.array([tinggi(a) for a in A]); i = np.flatnonzero(H < y); a = A[i[0]] if len(i) else A[H.argmin()]
        if len(i) and i[0] > 0:
            lo, hi = A[i[0] - 1], A[i[0]]
            for _ in range(18): m = (lo + hi) / 2; lo, hi = (m, hi) if tinggi(m) > y else (lo, m)
            a = hi
        return pose(a)
    # ---- telapak bercakar, mulut, gigi
    def tapak(s, M, kode, w, pj, r=None, tinggi=.05, k=.010, cakar=None, warna_cakar='#3a322a', n=4, dewclaw=True, tag_=None, renggang=1.):
        """Telapak kucing/anjing/beruang: jari-jari terpisah + bantalan. w = lebar, pj = panjang jari ke depan bola kaki. cakar = (panjang, jari-jari)."""
        P = s.pd if kode == 'd' else s.pb; nm = (s.nd if kode == 'd' else s.nb)[3]; B = P[3]; r = r or w / n * .56
        for q, sg in SISI.items():
            tg = tag_ or (nm % q); M.tambah(elips((sg * B[0], tinggi * .56, B[2] + pj * .02), (w * .45, tinggi * .56, pj * .62), rotx(.22)), k * 2.6, s.tag_kaki(kode, q))
            for i in range(n):
                u = (i - (n - 1) / 2) / ((n - 1) / 2); x = B[0] + u * w * .5 * (1 - .56 / n) * renggang; L = pj * (1 - .16 * u * u) ; z0 = B[2] - pj * .05; M.tambah(urat([(sg * lerp(B[0], x, .75), tinggi * .72, z0), (sg * x, tinggi * .74, z0 + L * .55), (sg * x, r * .92, z0 + L)], [r * .92, r * 1.02, r * .90], 4), k * .55, tg)
                if cakar is not None and sg > 0:
                    a = np.array([x, r * 1.05, z0 + L + r * .62]); s.keras(duri([a - (0, 0, cakar[0] * .35), a + (0, .10 * cakar[0], cakar[0] * .35), a + (0, -.42 * cakar[0], cakar[0] * .95)], cakar[1], cakar[1] * .12, 8, 4, elips=(.62, 1)), cat_tanduk(warna_cakar, sk=.004, kasar=.35), nm, dua=True, kepadatan=.7)
        return M
    def rahang_buka(s, buka):
        """Fungsi titik (y, z) rahang tertutup -> terbuka sebesar buka (rad) mengelilingi engsel tulang rahang."""
        s.buka_mulut = buka; o = s.r.pos['rahang']; R = rotx(buka)
        def f(p): p = np.asarray(p, float); q = np.array([0, *p]) if len(p) == 2 else p; q = o + R @ (q - o); return tuple(q[1:]) if len(p) == 2 else tuple(q)
        f.R = R; return f
    def gigi(s, letak, tulang, warna='#efe6d2'):
        """letak = [(titik pangkal, arah+panjang, jari-jari)] sisi kiri (x > 0) dicerminkan; x = 0 satu saja."""
        J = []
        for p, d, r in letak:
            p, d = np.asarray(p, float), np.asarray(d, float); j = duri([p - d * .25, p + d * .45, p + d + np.array([0, 0, -.10 * np.linalg.norm(d)])], r, r * .10, 8, 3, elips=(.8, 1)); J.append(j)
            if p[0] > 1e-6: J.append(cermin(j))
        s.keras(J, polos(warna, .28, 0., .10, .004), tulang, kepadatan=.8)
    # ---- klip standar
    def klip_diam(s, D=4., napas=.006, kepala=(.06, .05), ekor=.16, telinga=.25, extra=None, nama='Diam', toleh=.12):
        nl = s.nl
        def f(t):
            u = t / D; b = np.sin(TAU * 2 * u); T = {'pinggul': np.array([0, -napas * .5 * (1 + b), 0]), 'dada': np.array([0, napas * .6 * b, 0])}; R = {'dada': rotx(-.004 * b)}
            for i, n in enumerate(nl): R[n] = euler((kepala[0] * .5 * np.sin(TAU * u + .4 * i), toleh / len(nl) * np.sin(TAU * u + .9), 0))
            R['kepala'] = euler((kepala[1] * np.sin(TAU * u + 1.4), toleh * .5 * np.sin(TAU * u + .5), .02 * np.sin(TAU * u))); R = gab(R, gelombang(s.ne, t, D, ekor, 1, 2, .45, 1.6), s.kedipan(t, D))
            for q, sg in SISI.items():
                if 'telinga_' + q in s.r.idx: R['telinga_' + q] = euler((-.05, sg * telinga * (ss((u - .15) / .05) * ss((.30 - u) / .06) if q == 'kiri' else ss((u - .55) / .05) * ss((.70 - u) / .06)), 0))
            if s.buka_mulut: R = gab(R, s.mulut(0))
            if extra: extra(t, u, R, T)
            return s.berdiri(R, T)
        s.tambah_klip(nama, D, f); return s
    def klip_jalan(s, D=1.2, S=.6, h=.08, gait='jalan', naik=.012, goyang=.03, angguk=.05, ekor=.18, lentur=.0, nama='Jalan', extra=None, kepala_diam=.6, dasar=None, turun=0., guling=.02, **lk):
        nl = s.nl
        def f(t):
            u = t / D; c2 = np.cos(TAU * 2 * u); T = {'pinggul': np.array([0, -turun + naik * np.cos(TAU * 2 * (u - .10)), 0])} if gait in ('jalan', 'trot', 'pace') else {'pinggul': np.array([0, -turun + naik * np.cos(TAU * (u - .72)), 0])}
            if gait in ('jalan', 'pace'): R = {'pinggul': euler((.010 * c2, -goyang * np.cos(TAU * u), guling * np.sin(TAU * (u - .1)))), 'punggung': euler((0, goyang * .9 * np.cos(TAU * u), -guling * .8 * np.sin(TAU * (u - .1)))), 'dada': euler((-.010 * c2, goyang * .9 * np.cos(TAU * (u - .22)), -guling * np.sin(TAU * (u - .3))))}; an = angguk * np.sin(TAU * 2 * (u - .05))
            elif gait == 'trot': R = {'pinggul': euler((.01 * c2, -goyang * np.cos(TAU * u), 0)), 'dada': euler((0, goyang * np.cos(TAU * u), 0))}; an = angguk * .6 * np.sin(TAU * 2 * (u - .05))
            else:                                                      # derap / lompat: punggung melentur, pinggul mengangguk
                w = np.cos(TAU * (u - .16)); R = {'pinggul': euler((lentur * .55 * w, 0, 0)), 'punggung': euler((-lentur * .75 * w, 0, 0)), 'dada': euler((-lentur * .55 * np.cos(TAU * (u - .26)), 0, 0))}; an = angguk * np.sin(TAU * (u - .1))
            for i, n in enumerate(nl): R[n] = euler((an / len(nl), -goyang * .3 * np.cos(TAU * (u - .22)), 0))
            R['kepala'] = euler((-an * kepala_diam, 0, 0)); R = gab(R, gelombang(s.ne, t, D, ekor, 1 if gait in ('jalan', 'trot', 'pace') else 0, 1, .5, 1.5), s.kedipan(t, D, [D * .5]) if D > .9 else {})
            for q, sg in SISI.items(): v = np.sin(TAU * (u - (.25 if q == 'kiri' else .75 if gait in ('jalan', 'trot', 'pace') else .32))); R['bahu_' + q] = euler((-.10 * v if gait == 'jalan' else -.16 * v, 0, 0))
            if s.buka_mulut: R = gab(R, s.mulut(0))
            if dasar: R = gab(dasar, R)
            if extra: extra(t, u, R, T)
            return s.berdiri(R, T, s.langkah(u, gait, S, h, **lk))
        s.tambah_klip(nama, D, f); return s
    def klip_kunci(s, nama, D, kunci_, loop=True, extra=None, periodik=False):
        """Klip dari pose kunci; kaki tetap menapak (kunci boleh memuat 'K:dk' dst = (dz, dy, a3, a4))."""
        ks = [(t, {n: v for n, v in p.items() if not n.startswith('K:')}) for t, p in kunci_]; kk = {}
        for kd in s.kk:
            X = np.array([np.pad(np.atleast_1d(np.asarray(p.get('K:' + kd, (0, 0, 0, 0)), float)), (0, 4))[:4] for _, p in kunci_])
            if np.abs(X).max() > 0: kk[kd] = PchipInterpolator([t for t, _ in kunci_], X)
        g = jalur_pose(ks, D if periodik else None)
        def f(t):
            R, T = g(t)
            if s.buka_mulut: R = gab(s.mulut(0), R)
            R = gab(R, s.kedipan(t, D))
            if extra: extra(t, t / D, R, T)
            return s.berdiri(R, T, {kd: tuple(q(t)) for kd, q in kk.items()})
        s.tambah_klip(nama, D, f, loop); return s

def dua(f):
    """Jalankan f(sg) untuk kiri (+1) dan kanan (-1)."""
    f(1); f(-1)
def cr_x(p, sg): return np.asarray(p, float) * (sg, 1, 1)
class Moncong:
    """Kepala dengan mulut yang bisa membuka (anjing, beruang, tikus, kera, dan lain-lain).
    atas/bawah = penampang [(y, z), rx, r_atas, r_bawah, pangkat]; bibir = titik (x, y, z) sepanjang bibir; semua dalam pose mulut tertutup."""
    def __init__(s, h, M, atas, bawah, buka, k, bulat=(.03, .015), bulat_b=(.02, .01), bibir_a=None, ra=.01, bibir_b=None, rb=.008, rongga_a=None, rongga_b=None, rapat=.08, kr=None):
        s.h = h; h.kep = s.kep = lorong(atas, bulat); M.tambah(s.kep, k, 'kepala'); J = s.J = h.rahang_buka(buka); h.rapat = rapat; kr = kr or k * .35; b = [(J(p[0]), *p[1:]) for p in bawah]; h.rh = s.rh = lorong(b, bulat_b); M.tambah(s.rh, kr, 'rahang'); s.rongga = Medan(); s.s = float(np.mean(ra))
        for sg in (1, -1):
            if bibir_a: M.tambah(urat([cr_x(p, sg) for p in bibir_a], np.broadcast_to(ra, len(bibir_a))), kr, 'kepala')
            if bibir_b: M.tambah(urat([cr_x(J(p), sg) for p in bibir_b], np.broadcast_to(rb, len(bibir_b))), kr, 'rahang')
        for g, R in ((rongga_a, np.eye(3)), (rongga_b, J.R)):
            if g: c = J(g[0]) if R is J.R else g[0]; e = elips(c, g[1], R); M.kurang(e, s.s * .3); s.rongga.tambah(e)
        s.ada = bool(rongga_a or rongga_b)
    def soket(s, M, c, r, R=None, k=.003): dua(lambda sg: M.kurang(elips(cr_x(c, sg), r, None if R is None else np.diag([sg, 1, 1.]) @ R @ np.diag([sg, 1, 1.])), k))
    def hidung(s, M, c, r, lubang=None, rl=None, k=.004):
        s.hd = (np.asarray(c, float), np.asarray(r, float)); M.tambah(elips(c, r), k, 'kepala')
        if lubang is not None: s.lb = np.asarray(lubang, float), rl; dua(lambda sg: M.kurang(elips(cr_x(lubang, sg), rl), k * .5))
    def cat(s, P, N, w, hidung='#1d1716', dalam='#8a4346', bibir='#241714', tebal_bibir=.5, lebar_hidung=1.0):
        """Tambahkan warna rongga mulut, bibir, dan cuping hidung pada hasil warna w."""
        r = w if isinstance(w, dict) else dict(warna=w); w = r['warna']; n = len(P); kasar = r.get('kasar', np.full(n, .86)); b = r.get('bulu', np.ones(n)); u = s.s
        if s.ada:
            lo, hi = s.rongga.kotak(); m = np.all((P > lo - u * 2) & (P < hi + u * 2), 1); d = np.full(n, 1.); d[m] = s.rongga.nilai(P[m]); a = ss((u * .30 - d) / (u * .25)); w = campur(w, lin(dalam), a); lb = np.exp(-((d - u * .55) / (u * .5)) ** 2); w = campur(w, lin(bibir), tebal_bibir * lb); kasar = kasar * (1 - a) + .36 * a; b = b * (1 - np.maximum(a, lb))
        if hasattr(s, 'hd'):
            c, q = s.hd; d = np.linalg.norm((P - c) / (q * lebar_hidung), axis=1); a = ss((1.10 - d) / .10 + .5); w = campur(w, lin(hidung), a); kasar = kasar * (1 - a) + .32 * a; b = b * (1 - a)
            if hasattr(s, 'lb'): l, rl = s.lb; e = np.linalg.norm((P * np.where(P[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]) - l) / np.asarray(rl), axis=1); w = campur(w, lin('#080505'), ss((1.25 - e) / .25) * .92)
        return dict(warna=w, kasar=kasar, bulu=b)
    def gigi(s, taring_a=None, seri_a=(), geraham_a=(), taring_b=None, seri_b=(), geraham_b=(), warna='#efe6d2'):
        """Tiap gigi = (titik (x, y, z) mulut tertutup, panjang, jari-jari)."""
        J = s.J; up = [(p, np.array([0, -L, .05 * L]), r) for p, L, r in ([taring_a] if taring_a else []) + list(seri_a) + list(geraham_a)]; dn = [(J(p), J.R @ np.array([0, L, .05 * L]), r) for p, L, r in ([taring_b] if taring_b else []) + list(seri_b) + list(geraham_b)]
        if up: s.h.gigi(up, 'kepala', warna)
        if dn: s.h.gigi(dn, 'rahang', warna)
    def lidah(s, bagian, warna='#c0605f', tulang='rahang', bulat=(.01, .01), segitiga=420, res=None):
        L = Medan().tambah(lorong([(s.J(p[0]), *p[1:]) for p in bagian], bulat)); u = max(p[1] for p in bagian); a, b = s.J((0, bagian[0][0][0] + bagian[0][2] * 1.15, bagian[0][0][1])), s.J((0, bagian[-1][0][0] + bagian[-1][2] * 1.1, bagian[-1][0][1])); L.kurang(kapsul(a, b, u * .07), u * .15); s.h.keras(dari_medan(L, res or u * .16, segitiga), polos(warna, .40, 0, .12, u * .2), tulang, kepadatan=.8)
def pasang_telinga(h, a, arah, pj, lebar, cekung, hadap, tebal, luar_cat, dalam_cat, lentik=.05, sk=.0024, nt=14, nf=13, lentur=None):
    """Daun telinga kiri & kanan pada tulang telinga_%s."""
    a = np.asarray(a, float); luar, dalam = telinga(a, a + satuan(arah) * pj, lebar, cekung, hadap, tebal, lentik=lentik, nt=nt, nf=nf); tegak = lambda P: np.ones(len(P)); f = lambda c: c if callable(c) else (lambda P, N, px, info: np.tile(lin(c), (len(P), 1))); h.keras(luar, kat_bulu(f(luar_cat), sk=sk, kaki=tegak)[0], 'telinga_%s', dua=True); h.keras(dalam, kat_bulu(f(dalam_cat), sk=sk * 1.3, kaki=tegak)[0], 'telinga_%s', dua=True)
def jari_ruas(h, nama, induk, titik, r, cat, kuku=None, res=None, segitiga=300, pangkal=.35, sk_uj=.78, tinggi=None):
    """Satu jari kiri + kanan sebagai jala sendiri: tulang nama+a/b/c_%s pada titik[0..], ujung = titik terakhir. r = jari-jari pangkal. kuku = (panjang, cat) bila perlu."""
    T = np.asarray(titik, float); nm = []; par = induk
    for i in range(len(T) - 1): n = nama + 'abcd'[i] + '_%s'; h.pasang(n, par, T[i]); par = n; nm.append(n)
    a = T[0] - (T[1] - T[0]) * pangkal; P = np.vstack([a, T]); R = r * np.linspace(1, sk_uj, len(P)); j = dari_medan(Medan().tambah(urat(P, R, 5), r * .4), res or r * .34, segitiga)
    for q, sg in SISI.items(): h.b.tambah(j if sg > 0 else cermin(j), cat, tulang=h.ruas_bobot([induk % q] + [n % q for n in nm], T[-1] * (sg, 1, 1), .28), kepadatan=.8, tinggi=tinggi)
    if kuku: d = satuan(T[-1] - T[-2]); at = kuku.get('atas', np.array([0, 1., 0])); at = satuan(at - (at @ d) * d); c = T[-1] + at * r * sk_uj * .62 + d * r * .10; h.keras(ubah(bola((r * .60, r * .22, r * .85), sisi=12, baris=7), np.stack([np.cross(at, d), at, d], 1), c), kuku['cat'], nm[-1], dua=True, kepadatan=.6)
    return nm
