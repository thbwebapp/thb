"""reptil.py v3.0 - hewan berkaki sebar (buaya, kadal, komodo, katak, kura-kura): IK kaki tiga dimensi, jari beruas bercakar, badan meliuk,
sisik dan perisai punggung."""
from mamalia import *
GAIT['sebar'] = (dict(bk=0., dn=.06, bn=.5, dk=.56), .62); GAIT['sebar_lari'] = (dict(bk=0., dn=.0, bn=.5, dk=.5), .42)
class KakiSebar:
    """Rantai dua ruas + telapak di ruang 3D. P = [pangkal, siku/lutut, pergelangan], arah tekuk dari pose ikat."""
    def __init__(s, tulang, P): s.tl = tulang; s.P = np.asarray(P, float); s.d1, s.d2 = s.P[1] - s.P[0], s.P[2] - s.P[1]; s.L1, s.L2 = np.linalg.norm(s.d1), np.linalg.norm(s.d2); s.n0 = satuan(np.cross(s.d1, s.d2)); e = satuan(s.P[2] - s.P[0]); s.kutub = satuan(s.d1 - (s.d1 @ e) * e); s.A0, s.R0, s.kutub0 = s.P[2].copy(), np.eye(3), s.kutub
    def istirahat(s, A0, geleng=0., lutut=None):
        """Pose diam berbeda dari pose ikat: A0 = letak pergelangan saat menapak, geleng = putaran telapak, lutut = letak siku/lutut kira-kira."""
        s.A0 = np.asarray(A0, float); s.R0 = roty(geleng)
        if lutut is not None: e = satuan(s.A0 - s.P[0]); d = np.asarray(lutut, float) - s.P[0]; s.kutub0 = satuan(d - (d @ e) * e)
    def ik(s, H, A, kutub=None):
        e = A - H; L = np.linalg.norm(e); mx = s.L1 + s.L2; ds = .05 * mx; m0 = mx - ds
        if L > m0: q = m0 + ds * .985 * (1 - np.exp(-(L - m0) / ds)); e = e * q / L; L = q
        L = max(L, abs(s.L1 - s.L2) * 1.05 + 1e-6); u = e / np.linalg.norm(e); k = s.kutub if kutub is None else kutub; v = satuan(k - (k @ u) * u); c = np.clip((s.L1 ** 2 + L * L - s.L2 ** 2) / (2 * s.L1 * L), -1, 1); K = H + u * s.L1 * c + v * s.L1 * np.sqrt(1 - c * c); A2 = H + u * L; a, b = K - H, A2 - K; n = satuan(np.cross(a, b)); n = n if n @ satuan(np.cross(u, v)) * np.sign(satuan(np.cross(satuan(s.P[2] - s.P[0]), s.kutub)) @ s.n0) >= 0 else -n; fr = lambda d, n: np.stack([satuan(d), n, np.cross(satuan(d), n)], 1); return fr(a, n) @ fr(s.d1, s.n0).T, fr(b, n) @ fr(s.d2, s.n0).T
class Reptil(Mamalia):
    def __init__(s, nama): super().__init__(nama); s.kk = {}; s.jr = {}
    def bobot_medan(s, M, V, sigma=None):
        """Di daerah mulut dipakai baur yang jauh lebih sempit, agar bibir atas dan bawah menutup rapat."""
        W = super().bobot_medan(M, V, sigma); g = sigma or s.sigma
        if not s.buka_mulut: return W
        a = ss((V[:, 2] - s.r.pos['rahang'][2]) / (g * 1.6))[:, None]; return W * (1 - a) + super().bobot_medan(M, V, g * .14) * a
    def rangka_reptil(s, pinggul, tengah, dada, leher, kepala, rahang, ekor, depan, belakang):
        """tengah = daftar titik perut (tulang perut1..). depan/belakang = [pangkal, siku/lutut, pergelangan] kiri."""
        q = lambda a: np.array((0, *a) if len(a) == 2 else a, float); s.tulang('pinggul', None, q(pinggul)); s.np_ = s.deret('perut', 'pinggul', [q(a) for a in tengah]); s.tulang('dada', s.np_[-1], q(dada)); s.nl = s.deret('leher', 'dada', [q(a) for a in leher]); s.tulang('kepala', s.nl[-1], q(kepala)); s.tulang('rahang', 'kepala', q(rahang)); s.ne = s.deret('ekor', 'pinggul', [q(a) for a in ekor]); s.pf, s.pb_ = np.asarray(depan, float), np.asarray(belakang, float)
        for kode, P, nm, ind in (('d', s.pf, ('lengan_atas_%s', 'lengan_bawah_%s', 'telapak_depan_%s'), 'dada'), ('b', s.pb_, ('paha_%s', 'betis_%s', 'telapak_belakang_%s'), 'pinggul')):
            for q_, sg in SISI.items():
                X = P * (sg, 1, 1); par = ind
                for n, p in zip(nm, X): s.r.tulang(n % q_, par, p); par = n % q_
                s.kk[kode + ('n' if q_ == 'kanan' else 'k')] = KakiSebar([n % q_ for n in nm], X)
        s.tulang_badan = ['pinggul'] + s.np_ + ['dada']; s.tb = s.ruas_bobot(s.tulang_badan, q(leher[0]), .5); s.tl_ = s.ruas_bobot(s.nl, q(kepala), .5); return s
    def istirahat(s, kode, A0, geleng=0., lutut=None):
        for q, sg in SISI.items(): s.kk[kode + ('n' if q == 'kanan' else 'k')].istirahat(cr_x(A0, sg), geleng * sg, None if lutut is None else cr_x(lutut, sg))
    def tag_sebar(s, kode, q, ujung, lebar=.34): return s.ruas_bobot([n for n in s.kk[kode + ('n' if q == 'kanan' else 'k')].tl], np.asarray(ujung, float) * (SISI[q], 1, 1), lebar)
    def jari(s, kode, pusat, arah, pj, r, cat, cakar=None, tinggi=None, warna_cakar='#2a2622', ruas=2, segitiga=200, k_akar=.35, uj=.66):
        """Jari-jari satu telapak: pusat = pangkal, arah = sudut (rad) dari +z ke luar, pj = panjang tiap jari."""
        ind = 'telapak_depan_%s' if kode == 'd' else 'telapak_belakang_%s'; s.jr[kode] = []; s.tj = getattr(s, 'tj', {}); s.tj[kode] = []
        for i, (a, l) in enumerate(zip(arah, pj)):
            d = np.array([np.sin(a), 0, np.cos(a)]); p = np.asarray(pusat, float) + d * r * .8; T = [p] + [p + d * l * (j + 1) / ruas + (0, (r * .35 if j + 1 < ruas else -r * .15), 0) for j in range(ruas)]; nm = jari_ruas(s, 'jari_%s%d' % ('depan' if kode == 'd' else 'belakang', i + 1), ind, T, r, cat, segitiga=segitiga, pangkal=k_akar, sk_uj=uj, tinggi=tinggi); s.jr[kode].append(nm); s.tj[kode].append(np.array(T))
            if cakar: e = T[-1]; s.keras(duri([e - d * r * .3, e + d * cakar[0] * .5 + (0, r * .10, 0), e + d * cakar[0] - (0, r * .55, 0)], cakar[1], cakar[1] * .08, 8, 4, elips=(.75, 1.1)), cat_tanduk(warna_cakar, None, sk=r, kasar=.38), nm[-1], dua=True, kepadatan=.6)
    def selaput(s, kode, cat, tebal=.008, capai=.86, cekung=.30, pasangan=None, n=7, m=5):
        """Selaput renang di antara jari-jari (sesudah jari())."""
        ind = 'telapak_depan_%s' if kode == 'd' else 'telapak_belakang_%s'
        for i in (pasangan if pasangan is not None else range(len(s.tj[kode]) - 1)):
            A, B = s.tj[kode][i], s.tj[kode][i + 1]; ru = lambda T, u: np.stack([np.interp(u * (len(T) - 1), np.arange(len(T)), T[:, k]) for k in range(3)], -1); V = []
            for a in np.linspace(0, 1, m):
                e = capai * (1 - cekung * np.sin(np.pi * a))
                for u in np.linspace(0, e, n): V.append(ru(A, u) * (1 - a) + ru(B, u) * a)
            V = np.array(V); F = np.array([f for a in range(m - 1) for u in range(n - 1) for f in ((a * n + u, a * n + u + 1, (a + 1) * n + u + 1), (a * n + u, (a + 1) * n + u + 1, (a + 1) * n + u))]); N = normal_jala(V, F)
            if N[:, 1].mean() < 0: F = F[:, ::-1].copy(); N = -N
            k = len(V); G = np.vstack([F, F[:, ::-1] + k]); j = Jala(np.vstack([V + N * tebal / 2, V - N * tebal / 2]), G, np.vstack([N, -N]), None); wa = np.repeat(np.linspace(0, 1, m), n); wa = np.concatenate([wa, wa])
            for q, sg in SISI.items():
                n1, n2 = [x % q for x in s.jr[kode][i]], [x % q for x in s.jr[kode][i + 1]]; S_ = np.array([sg, 1, 1.]); f1, f2 = s.ruas_bobot([ind % q] + n1, A[-1] * S_, .28), s.ruas_bobot([ind % q] + n2, B[-1] * S_, .28); V0 = j.V * S_; P1, P2 = f1(np.vstack([np.array([ru(A, u) for a in range(m) for u in np.linspace(0, capai * (1 - cekung * np.sin(np.pi * a / (m - 1))), n)])] * 2) * S_), f2(np.vstack([np.array([ru(B, u) for a in range(m) for u in np.linspace(0, capai * (1 - cekung * np.sin(np.pi * a / (m - 1))), n)])] * 2) * S_); W = P1 * (1 - wa[:, None]) + P2 * wa[:, None]; po = cKDTree(V0); s.b.tambah(j if sg > 0 else cermin(j), cat, tulang=(lambda V, po=po, W=W: W[po.query(V)[1]]), kepadatan=.7)
    def jari_lipat(s, kode, q, v): return {n % q: rotx(v * (.5 if i == 0 else .8)) for nm in s.jr.get(kode, []) for i, n in enumerate(nm)}
    def pose_sebar(s, R, T, sasaran, lepas=()):
        """sasaran {kode: (dx, dy, dz, angguk, geleng)} relatif letak pergelangan pose ikat (dunia)."""
        W0 = s.r.fk(R, T)
        for kd, K in s.kk.items():
            if kd in lepas: continue
            dx, dy, dz, pt, yw = sasaran.get(kd, (0, 0, 0, 0, 0)); p = s.r.induk[K.tl[0]]; H = (W0[p] @ np.append(K.P[0] - s.r.pos[p], 1))[:3]; Rp = W0[p][:3, :3]; A = K.A0 + (dx, dy, dz); R1, R2 = K.ik(H, A, Rp @ K.kutub0); R3 = roty(yw) @ rotx(pt) @ K.R0; R[K.tl[0]] = Rp.T @ R1; R[K.tl[1]] = R1.T @ R2; R[K.tl[2]] = R2.T @ R3
        return R
    def berdiri(s, R, T=None, geser=None, tambahan=None, lepas=()):
        R = dict(R); T = T or {}; s.pose_sebar(R, T, geser or {}, lepas); R = gab(R, tambahan) if tambahan else R; return s.fk(R, T)
    def liuk(s, u, amp_b, amp_e, fase_e=.42, naik=1.4, kepala=1.):
        """Badan meliuk ke samping (gelombang berdiri di badan, berjalan di ekor); kepala tetap menghadap depan."""
        c = np.cos(TAU * u); n = len(s.tulang_badan); R = {'pinggul': roty(-amp_b * c)}; tot = -amp_b * c
        for i, b in enumerate(s.tulang_badan[1:]): a = 2 * amp_b * c / (n - 1); R[b] = roty(a); tot += a
        for i, b in enumerate(s.nl): R[b] = roty(-tot * kepala * .5 / len(s.nl))
        R['kepala'] = roty(-tot * kepala * .5)
        for i, b in enumerate(s.ne): R[b] = roty((amp_b * c * 1.2 if i == 0 else 0) + amp_e * (1 + (naik - 1) * i / len(s.ne)) * np.sin(TAU * u - fase_e * (i + 1) - 1.2))
        return R
    def klip_diam(s, D=4., napas=.004, extra=None, ekor=.05, toleh=.12, nama='Diam', kepala=.03):
        def f(t):
            u = t / D; b = np.sin(TAU * 2 * u); R = {'dada': rotx(-napas * 2 * (1 + b)), 'kepala': euler((kepala * np.sin(TAU * u), toleh * np.sin(TAU * u + .6), 0))}; T = {'pinggul': np.array([0, napas * .5 * b, 0])}
            for n in s.nl: R[n] = roty(toleh * .5 / len(s.nl) * np.sin(TAU * u + .9))
            R = gab(R, gelombang(s.ne, t, D, ekor, 1, 1, .5, 1.8), s.kedipan(t, D), s.mulut(0) if s.buka_mulut else {}); extra(t, u, R, T) if extra else None; return s.berdiri(R, T)
        s.tambah_klip(nama, D, f); return s
    def klip_jalan(s, D=1.6, S=.3, h=.05, amp=.14, amp_e=.10, nama='Jalan', gait='sebar', naik=.0, lipat=.9, extra=None, guling=.03, angkat=0., Sd=None, geleng=.35, kepala=1.):
        def f(t):
            u = t / D; R = s.liuk(u, amp, amp_e, kepala=kepala); T = {'pinggul': np.array([0, angkat + naik * np.cos(TAU * 2 * u), 0])}; R['pinggul'] = R['pinggul'] @ rotz(guling * np.sin(TAU * u)); fs, du = GAIT[gait]; sas = {}; jr = {}
            for kd, f0 in fs.items():
                S_ = (Sd or S) if kd[0] == 'd' else S; z, y, v, st = jejak(u + 1 - f0, du, S_, h); b = np.sin(np.pi * v ** .85) if 0 < v < 1 else 0.; ak = ss((st - .72) / .28) if not 0 < v < 1 else 1 - ss(v / .5); sg = 1 if kd[1] == 'k' else -1; sas[kd] = (sg * .10 * S_ * b, y + .28 * h * ak, z, .75 * ak + lipat * .45 * b * (1 - v), sg * geleng * (-z / max(S_, 1e-6))); jr.update(s.jari_lipat(kd[0], 'kiri' if kd[1] == 'k' else 'kanan', lipat * b - .55 * ak * (1 - b)))
            R = gab(R, s.mulut(0) if s.buka_mulut else {}, s.kedipan(t, D, [D * .5]) if D > .9 else {}, jr); extra(t, u, R, T) if extra else None; return s.berdiri(R, T, sas)
        s.tambah_klip(nama, D, f); return s
    def klip_kunci(s, nama, D, kunci_, loop=True, extra=None):
        ks = [(t, {n: v for n, v in p.items() if not n.startswith(('K:', 'mulut'))}) for t, p in kunci_]; tt = [t for t, _ in kunci_]; kk = {}
        for kd in s.kk:
            X = np.array([np.pad(np.atleast_1d(np.asarray(p.get('K:' + kd, (0,) * 5), float)), (0, 5))[:5] for _, p in kunci_])
            if np.abs(X).max() > 0: kk[kd] = PchipInterpolator(tt, X)
        g = jalur_pose(ks); mu = PchipInterpolator(tt, [float(p.get('mulut', 0.)) for _, p in kunci_])
        def f(t):
            R, T = g(t); R = gab(s.mulut(float(mu(t))) if s.buka_mulut else {}, R, s.kedipan(t, D)); extra(t, t / D, R, T) if extra else None; return s.berdiri(R, T, {kd: tuple(q(t)) for kd, q in kk.items()})
        s.tambah_klip(nama, D, f, loop); return s
def deret_perisai(jalan, baris, s0, s1, n, uk, tinggi, seed=3, runcing=.5):
    """Perisai punggung berlunas: baris = [(sudut dari puncak rad, skala)], sepanjang jalan s0..s1. uk = (panjang, lebar). Hasil daftar Jala."""
    J = []; rg = np.random.default_rng(seed); m = len(jalan.pusat)
    for b, (th, sk) in enumerate(baris):
        for sg in ((1,) if abs(th) < 1e-6 else (1, -1)):
            for i in range(n):
                s_ = lerp(s0, s1, (i + .5 * (b % 2)) / n); k = np.interp(s_, jalan.s, np.arange(m)); a = min(int(k), m - 2); f = k - a; c = lerp(jalan.pusat[a], jalan.pusat[a + 1], f); jr = lerp(jalan.jari[a], jalan.jari[a + 1], f); Y = satuan(lerp(jalan.ats[a], jalan.ats[a + 1], f)); jr = jr if Y[1] >= 0 else jr[[0, 2, 1, 3]]; Y = Y if Y[1] >= 0 else -Y; X = np.array([1., 0, 0]); tg = satuan(jalan.pusat[a + 1] - jalan.pusat[a]); p = c + X * sg * np.sin(th) * jr[0] + Y * np.cos(th) * jr[1]; nm = satuan(X * sg * np.sin(th) / jr[0] + Y * np.cos(th) / jr[1]); sx = np.cross(nm, tg); l, w, h = uk[0] * sk * rg.uniform(.9, 1.1), uk[1] * sk, tinggi * sk; V = []; q = np.linspace(0, TAU, 9)[:-1]; ring = [(1., -.35), (.86, .22), (.45, .62)]
                for rr, hh in ring: V += [p + tg * np.cos(t) * l / 2 * rr + sx * np.sin(t) * w / 2 * rr + nm * h * hh for t in q]
                V.append(p - tg * l * .16 + nm * h * (1 + runcing)); V = np.array(V); F = []
                for r in range(2): F += [(r * 8 + j, r * 8 + (j + 1) % 8, (r + 1) * 8 + (j + 1) % 8) for j in range(8)] + [(r * 8 + j, (r + 1) * 8 + (j + 1) % 8, (r + 1) * 8 + j) for j in range(8)]
                F += [(16 + j, 16 + (j + 1) % 8, 24) for j in range(8)]; F = np.array(F); N = normal_jala(V, F)
                if (N @ nm).mean() < 0: F = F[:, ::-1].copy(); N = -N
                J.append(Jala(V, F, N, None))
    return J
def kat_campur(a, b, topeng_):
    """Campur dua pasangan (cat, tinggi) menurut topeng_(P) -> 0..1 (1 = b)."""
    def cat(P, N, px, info): m = topeng_(P); x, y = a[0](P, N, px, info), b[0](P, N, px, info); return {k: (x[k] * (1 - (m[:, None] if np.ndim(x[k]) == 2 else m)) + y[k] * (m[:, None] if np.ndim(y[k]) == 2 else m)) for k in ('warna', 'kasar', 'logam')}
    return cat, (lambda P: (lambda m: a[1](P) * (1 - m) + b[1](P) * m)(topeng_(P)))
def kat_pelat(warna_fn, lebar=.11, kasar=.45, relief=.004, kontras=.4, sumbu_=2):
    """Pelat perut melintang (ular, buaya)."""
    f = lambda P: np.abs((P[:, sumbu_] / lebar) % 1 - .5) * 2
    def cat(P, N, px, info): e = np.clip((1 - f(P)) / .16, 0, 1); w = warna_fn(P, N, px, info); w = w['warna'] if isinstance(w, dict) else w; return dict(warna=np.clip(w * (1 - kontras * (1 - e))[:, None], 0, 1), kasar=np.full(len(P), kasar) + .2 * (1 - e), logam=np.zeros(len(P)))
    return cat, (lambda P: relief * (np.clip((1 - f(P)) / .25, 0, 1) ** .6 + .3 * (P[:, sumbu_] / lebar % 1)))
class Keping:
    """Pola keping tempurung: titik pusat keping pada bidang (u, v); jarak ke tepi keping dihitung tepat (garis bagi antarpusat)."""
    def __init__(s, pusat, uv): s.C = np.asarray(pusat, float); s.po = cKDTree(s.C); s.uv = uv
    def __call__(s, P):
        Q = s.uv(P); d, i = s.po.query(Q, k=3); a = s.C[i[:, 0]]; e = 1e9 * np.ones(len(P))
        for k in (1, 2): b = s.C[i[:, k]]; e = np.minimum(e, (d[:, k] ** 2 - d[:, 0] ** 2) / np.maximum(2 * np.linalg.norm(a - b, axis=1), 1e-9))
        return e, i[:, 0], Q - a
