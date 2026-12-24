"""tangan.py v3.0 - genggaman otomatis: alat dipasang pada tangan lalu tiap ruas jari menutup sampai menyentuh alat.

    g.alat('kanan', 'palu', jala, bentuk, grip='genggam', r=.016)   jala/bentuk dalam koordinat alat:
        asal = titik genggam, +Y = sumbu gagang ke arah sisi ibu jari (ujung kerja), +Z = searah jari/lengan (muka kerja).
    grip: 'genggam' (kepal), 'pena' (tiga jari), 'jepit' (ibu jari + telunjuk), 'telapak' (menadah), 'bulat' (gelas/labu/mangkuk), 'jinjing' (pegangan tas/ember)
"""
from gerak import *

BATAS = np.array([1.50, 1.80, 1.15]); BATAS_IBU = np.array([.75, .95, 1.20])

class Tangan(Gerak):
    def __init__(s, o): super().__init__(o); s.A = {}; s._titik_jari()
    def _titik_jari(s):
        """Titik kulit tiap ruas jari dan telapak (pose ikat)."""
        W = s.o.Wb; r = s.r; body = np.zeros(len(s.o.V), bool); body[np.unique(s.o.d['F'][s.o.grup('body')])] = True; s.tj, s.tp = {}, {}
        for q in SISI:
            for a in JARI:
                for j in (1, 2, 3): n = '%s%d_%s' % (a, j, q); s.tj[n] = s.o.V[body & (W[:, r.idx[n]] > .55)]
            s.tp[q] = s.o.V[body & (W[:, r.idx['tangan_' + q]] > .6)]
        f = s.o.d['F'][s.o.grup('body')]; NV = normal_jala(s.o.V, np.vstack([f[:, [0, 1, 2]], f[:, [0, 2, 3]]])); s.bt = {}
        for q in SISI:
            for a in JARI:                                        # bantalan ujung jari: titik dan arah hadapnya
                n = '%s3_%s' % (a, q); m = body & (W[:, r.idx[n]] > .55); e, d = s.sj[n]; h = satuan(np.cross(e, d)); X, N = s.o.V[m], NV[m]; g = N @ h > .55; s.bt[n] = (X[g].mean(0) + h * .0015 * s.k, h)
        s.pp = {}
        for q in SISI:
            for a in JARI:
                for j in (1, 2, 3): n = '%s%d_%s' % (a, j, q); m = body & (W[:, r.idx[n]] > .55); e, d = s.sj[n]; h = satuan(np.cross(e, d)); g = NV[m] @ h > .62; s.pp[n] = np.where(g)[0] if g.sum() > 3 else np.arange(m.sum())
    def _maju(s, q, a, th, op=0., rb=0., bantalan=False, ab=None):
        """Posisi titik ketiga ruas jari a untuk sudut th (ruang tangan pose ikat)."""
        p = s.r.pos; R = np.eye(3); T = p['%s1_%s' % (a, q)].copy(); out = []
        for j in range(3):
            n = '%s%d_%s' % (a, j + 1, q); e, d = s.sj[n]; L = putar(e, th[j])
            if j == 0 and a == 'ibu_jari': L = putar(np.cross(d, s.K0[q]['n']), op) @ putar(d, rb * s.K0[q]['sg']) @ L
            elif j == 0: L = putar(s.K0[q]['n'], (s._rg.get(a, 0.) if ab is None else ab) * s._arah_renggang(q) * (-1 if q == 'kanan' else 1) * (1 - min(1., th[0] / 1.4))) @ L
            if j: T = T + R @ (p[n] - p['%s%d_%s' % (a, j, q)])
            R = R @ L; out.append((T + (s.tj[n] - p[n]) @ R.T))
        if bantalan: X, h = s.bt[n]; return out, T + R @ (X - p[n]), R @ h
        return out
    def cari(s, q, a, sasaran, arah, med, lain=None, w_arah=.35, mulai=None, eps=.0004):
        """Cari sudut jari a supaya bantalannya menyentuh 'sasaran' (menghadap 'arah') tanpa menembus alat/jari lain."""
        from scipy.optimize import minimize
        k = s.k; ibu = a == 'ibu_jari'; lb, ub = (np.array([-.6, -.7, -.45, -.25, -.35]), np.array([1.45, .9, .85, 1.0, 1.25])) if ibu else (np.array([-.28, -.35, -.05, -.05]), np.array([.28, 1.55, 1.85, 1.2])); arah = satuan(arah)
        def urai(x):
            x = np.clip(x, lb, ub); return (x[2:], x[0], x[1], None) if ibu else (x[1:], 0., 0., x[0])
        def f(x):
            y = np.clip(x, lb, ub); th, op, rb, ab = urai(y); S, B, h = s._maju(q, a, th, op, rb, True, ab); X = np.vstack(S); d = med.nilai(X, detail=False); pen = np.clip(-d - eps * k, 0, None).max() / (.001 * k)
            if lain is not None and lain.L: pen += np.clip(-lain.nilai(X) + .0004 * k, 0, None).max() / (.001 * k)
            return ((B - sasaran) ** 2).sum() / (.01 * k) ** 2 + 1.6 * pen ** 2 + w_arah * (1 - h @ arah) + (.02 * (y[1] ** 2 + y[0] ** 2 * .3) if ibu else .02 * (y[0] ** 2 + (y[3] - .6 * y[2]) ** 2)) + 40 * ((x - y) ** 2).sum()
        best = None
        for x0 in (mulai or ([[.5, 0, .2, .3, .3], [1.0, .3, .3, .4, .4], [.9, -.3, .1, .5, .5], [.2, 0, .1, .1, .1], [1.2, 0, .5, .3, .6]] if ibu else [[0, .4, .5, .3], [0, .8, .7, .4], [0, 1.1, 1.1, .6]])):
            m = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=260, xatol=3e-3, fatol=1e-3, initial_simplex=np.vstack([x0] + [np.array(x0) + np.eye(len(x0))[i] * .22 for i in range(len(x0))])))
            if best is None or m.fun < best.fun: best = m
        th, op, rb, ab = urai(best.x); return dict(th=th, op=op, rb=rb, ab=ab, biaya=best.fun)
    def cubit(s, q, tebal=.0015, lurus=False):
        """Pertemuan bantalan ibu jari dan telunjuk: (sudut telunjuk, hasil ibu jari, titik telunjuk, arah hadap telunjuk, arah ruas ujung)."""
        key = ('cubit', q, round(tebal, 4), lurus)
        if key in s.A: return s.A[key]
        s._rg = dict(zip(JARI[1:], (.02, .0, -.02, -.05))); best = None
        for t1 in ((.40, .60) if lurus else (.55, .75, .95)):
            for t2 in ((.18, .36) if lurus else (.55, .80, 1.05)):
                th = (t1, t2, t2 * .45); S, B, h = s._maju(q, 'telunjuk', th, bantalan=True, ab=.02); hal = Medan().tambah(s._kapsul_jari(q, 'telunjuk', th, .02)); I = s.cari(q, 'ibu_jari', B + h * tebal * s.k, -h, hal, None, w_arah=.8, mulai=[[.5, .2, .2, .3, .3], [.9, .3, .1, .4, .4]]); b = I['biaya'] + (0 if lurus else .35 * abs(t1 - .7) + .25 * abs(t2 - .8))
                if best is None or b < best[0]: X = S[2]; c = X.mean(0); u = np.linalg.svd(X - c, full_matrices=False)[2][0]; u = u if u @ (c - S[1].mean(0)) > 0 else -u; best = (b, th, I, B, h, u)
        s.A[key] = best[1:]; return s.A[key]
    def rakit_genggam(s, q, sudut, ibu, renggang):
        """sudut = {jari: (t1, t2, t3)}, ibu = hasil cari()."""
        s.sudut = {**{a: np.round(v, 2) for a, v in sudut.items()}, 'ibu_jari': ibu}
        return s.genggaman(q, *[tuple(sudut[a]) for a in JARI[1:]], ibu=tuple(ibu['th']), renggang=renggang, oposisi=ibu['op'], rebah=ibu['rb'])
    def _kapsul_jari(s, q, a, th, ab=None):
        """Kapsul pengganti ruas jari (penghalang untuk ibu jari)."""
        out = []
        for X in s._maju(q, a, th, ab=ab): c = X.mean(0); u = np.linalg.svd(X - c, full_matrices=False)[2][0]; t = (X - c) @ u; rr = np.percentile(np.linalg.norm(X - c - np.outer(t, u), axis=1), 70); out.append(kapsul(c + u * (t.min() + rr * .6), c + u * (t.max() - rr * .6), rr * .92))
        return out
    def tutup(s, q, med, mulai=None, batas=None, laju=(.05, .055, .036), eps=.0006, renggang=(.10, .02, -.05, -.13), jari=JARI[1:], oposisi=.0, rebah=.0, ibu_mulai=(0, 0, 0), maks=None, sasaran_ibu=None):
        """Tutup jari sampai menyentuh medan alat. Mengembalikan genggaman."""
        s._rg = dict(zip(JARI[1:], renggang)); hasil = {}; hal = Medan(); mulai = mulai or {}; maks = maks or {}; eps = eps * s.k
        def cek(a, th, op, rb, j, lain=None):
            S = s._maju(q, a, th, op, rb); X = np.vstack(S[j:]); d = med.nilai(X, detail=False).min()
            if lain is not None and lain.L: d = min(d, lain.nilai(X).min() + .0012 * s.k)
            return d > -eps
        for a in JARI[1:]:
            th = np.array(mulai.get(a, (0., 0., 0.)), float); bt = np.minimum(BATAS, maks.get(a, BATAS))
            if a in jari:
                if a in mulai or a in maks:                       # menadah: tutup bertahap dari sudut awal
                    mati = [False] * 3
                    for _ in range(60):
                        for j in range(3):
                            if mati[j]: continue
                            t2 = th.copy(); t2[j] += laju[j]
                            if t2[j] > bt[j] or not cek(a, t2, 0, 0, j): mati[j] = True
                            else: th = t2
                        if all(mati): break
                else: th = s._rangkul(q, a, med, bt, hal)
            hasil[a] = th
            hal.tambah(s._kapsul_jari(q, a, th))
        if sasaran_ibu is None: return s.genggaman(q, *[tuple(hasil[a]) for a in JARI[1:]], ibu=tuple(ibu_mulai), renggang=renggang, oposisi=oposisi, rebah=rebah)
        I = s.cari(q, 'ibu_jari', sasaran_ibu[0], sasaran_ibu[1], med, hal); return s.rakit_genggam(q, hasil, I, renggang)
    def _rangkul(s, q, a, med, bt, hal):
        """Sudut ruas supaya jari melingkari alat: tiap ruas sedekat mungkin tanpa menembus, lengkungan alami."""
        from scipy.optimize import minimize
        k = s.k; bb = np.array([.8, 1., 1.1])
        def f(x):
            y = np.clip(x, (-.15, 0., 0.), bt); S = s._maju(q, a, y); c = 0.
            for j in range(3): D_ = med.nilai(S[j], detail=False); d = D_.min(); m = np.clip(np.sort(D_[s.pp['%s%d_%s' % (a, j + 1, q)]])[:14], 0, .03 * k).mean(); c += bb[j] * m / (.004 * k) + 2.2 * (max(-d - .0006 * k, 0.) / (.001 * k)) ** 2
            if hal.L: c += (max(-hal.nilai(S[2]).min() - .001 * k, 0.) / (.002 * k)) ** 2 * .4
            return c + .45 * (y[2] - .60 * y[1]) ** 2 + .22 * (y[0] - .75 * y[1]) ** 2 + 40 * ((x - y) ** 2).sum()
        best = None
        for x0 in ([.35, .5, .3], [.7, .9, .5], [1., 1.3, .75], [.5, 1.4, .8]):
            m = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=170, xatol=4e-3, fatol=2e-3, initial_simplex=np.vstack([x0] + [np.array(x0) + np.eye(3)[i] * .2 for i in range(3)])))
            if best is None or m.fun < best.fun: best = m
        return np.clip(best.x, (-.15, 0., 0.), bt)
    def kerangka_genggam(s, q, grip, r=.012, miring=None, geser=(0., 0.), putar_=0., tekan=-.0032, tebal=.0008, lurus=False):
        """Letak alat pada tangan: (R, c) = rotasi dan titik asal alat dalam ruang tangan pose ikat."""
        p = s.r.pos; K = s.K0[q]; n, d, t = K['n'], K['d'], K['rad']; t = satuan(t - (t @ n) * n); d_ = satuan(np.cross(n, t)); d_ = d_ if d_ @ d > 0 else -d_; k = s.k; mcp = np.mean([p[a + '1_' + q] for a in JARI[1:]], 0); r = r * k
        if grip in ('genggam', 'jinjing'):
            mr = (.17 if grip == 'genggam' else .05) if miring is None else miring; y = satuan(t * np.cos(mr) + d_ * np.sin(mr)); z = satuan(d_ - (d_ @ y) * y); c0 = mcp + d_ * ((-.016 if grip == 'genggam' else .006) + geser[0]) * k + t * geser[1] * k; R = np.stack([np.cross(y, z), y, z], 1); uji = Medan().tambah(kapsul(c0 - y * .10 * k, c0 + y * .10 * k, r)); arah = n
            tt = np.vstack([s.tp[q]] + [s.tj[a + '1_' + q] for a in JARI[1:]])
        elif grip == 'telapak':
            y = n; z = d_; c0 = mcp * .62 + p['tangan_' + q] * .38 + d_ * (.012 + geser[0]) * k + t * geser[1] * k; R = np.stack([np.cross(y, z), y, z], 1); tt = np.vstack([s.tp[q]] + [s.tj[a + '1_' + q] for a in JARI[1:]]); h = ((tt - c0) @ n).max(); return R @ roty(putar_), c0 + n * (h + .0005 * k)
        elif grip == 'bulat':
            y = t; z = d_; c0 = mcp + d_ * (.002 + geser[0]) * k + t * (.006 + geser[1]) * k; R = np.stack([np.cross(y, z), y, z], 1); uji = Medan().tambah(kapsul(c0 - y * .02 * k, c0 + y * .02 * k, r)); arah = n; tt = np.vstack([s.tp[q]] + [s.tj[a + '1_' + q] for a in JARI[1:]])
        elif grip in ('pena', 'jepit'):
            th, I, B, h, u = s.cubit(q, 2 * r / k if grip == 'pena' else tebal, lurus); G = B + h * (r if grip == 'pena' else tebal * .5 * k)
            if grip == 'pena': sela = p['telunjuk1_' + q] * .66 + p['ibu_jari2_' + q] * .34 + n * .001 * k + t * .013 * k; y = satuan(G - sela); z = satuan(u - (u @ y) * y); return np.stack([np.cross(y, z), y, z], 1) @ roty(putar_), G + y * (.030 + geser[0]) * k
            y = satuan(u - (u @ h) * h); return np.stack([np.cross(y, h), y, h], 1) @ roty(putar_), G + y * geser[0] * k
        lo, hi = -.03 * k, .16 * k                                 # dekatkan alat ke telapak sampai bersentuhan
        f = lambda h: uji.nilai(tt - arah * h).min() > tekan * k
        for _ in range(26): m = (lo + hi) / 2; (lo, hi) = (lo, m) if f(m) else (m, hi)
        return R @ roty(putar_), c0 + arah * hi
    def alat(s, q, nama, jala, bentuk, grip='genggam', r=.012, tutup=None, pasang=True, **kw):
        """Pasang alat ke tangan q dan hitung genggaman. bentuk = daftar Bentuk (koordinat alat) untuk benturan jari. jala = [Jala] koordinat alat."""
        R, c = s.kerangka_genggam(q, grip, r, **kw); med = Medan()
        for b in (bentuk if isinstance(bentuk, (list, tuple)) else [bentuk]): med.tambah(_pindah(b, R, c, s.k))
        med.L = [(b, o, k_, t_, p_) for b, o, k_, t_, p_ in med.L]
        K = s.K0[q]; n, d, t = K['n'], K['d'], K['rad']; t = satuan(t - (t @ n) * n); d = satuan(np.cross(n, t)) * np.sign(np.cross(n, t) @ d); k = s.k; y, z = R[:, 1], R[:, 2]; op = dict(tutup or {})
        if grip in ('genggam', 'jinjing', 'bulat'):
            rr = r * k; ar = satuan(n * .80 - d * .60) if grip != 'bulat' else satuan(n * .80 - d * .60); g0 = c + y * (.020 if grip == 'genggam' else (.012 if grip == 'jinjing' else .010)) * k; e = dict(sasaran_ibu=(g0 + ar * rr, -ar)); e.update(dict(renggang=(.16, .04, -.07, -.19)) if grip == 'bulat' else {}); e.update(op); G = s.tutup(q, med, **e)
        elif grip == 'telapak':
            e = dict(mulai={a: (-.42, -.24, -.16) for a in JARI[1:]}, maks={a: (.5, .5, .4) for a in JARI[1:]}, renggang=(.13, .03, -.07, -.18), ibu_mulai=(-.10, -.10, -.10), oposisi=-.45); e.update(op); G = s.tutup(q, med, **e)
        else:
            th, I, B, h, u = s.cubit(q, 2 * r if grip == 'pena' else kw.get('tebal', .0008), kw.get('lurus', False)); hal = Medan().tambah(s._kapsul_jari(q, 'telunjuk', th, .02)).tambah(s._kapsul_jari(q, 'ibu_jari', I['th'])) if False else Medan().tambah(s._kapsul_jari(q, 'telunjuk', th, .02)); sd = dict(telunjuk=th); rad = satuan(np.cross(h, u)); rad = rad if rad @ t < 0 else -rad
            if grip == 'pena': X = s.cari(q, 'jari_tengah', B + h * r * k + rad * (r + .0015) * k + u * .004 * k, -rad * .8 + h * .3, med, hal, w_arah=.1); sd['jari_tengah'] = X['th']; ab = X['ab']
            else: sd['jari_tengah'] = np.array(op.get('tengah', (th[0] + .06, th[1] + .08, th[2] + .02))); ab = .0
            m2 = np.asarray(sd['jari_tengah'])
            for a, f in (('jari_manis', 1.18), ('kelingking', 1.30)): sd[a] = np.minimum(np.maximum(m2 * f, (.80, 1.0, .45)), (1.35, 1.6, .9)) if grip == 'pena' else m2 * (1 + .12 * (1 + (a == 'kelingking')))
            G = s.rakit_genggam(q, sd, I, (.02, ab, -.03, -.05))
        if pasang:
            for j in jala: v = c + (j.V * s.k) @ R.T; s.o.jala.append(Jala(v, j.F, j.N @ R.T, j.bahan, j.UV, C=j.C).kaku(s.r.idx['tangan_' + q]))
        s.A[nama] = dict(q=q, R=R, c=c, G=G); return G
    def arah_alat(s, nama, y, telapak, jari):
        """Sumbu Z alat yang membuat telapak dan jari paling mendekati arah yang diminta (alat berputar di sumbu Y-nya)."""
        a = s.A[nama]; K = s.K0[a['q']]; y = satuan(y); z0 = np.cross(y, (.3, .5, .81)); z0 = satuan(z0); best = None
        for t in np.radians(np.arange(0, 360, 4)):
            z = putar(y, t) @ z0; Rt = np.stack([np.cross(y, z), y, z], 1) @ a['R'].T; c = (Rt @ K['n']) @ satuan(telapak) + .8 * (Rt @ K['d']) @ satuan(jari)
            if best is None or c > best[0]: best = (c, z)
        return best[1]
    def ik_alat(s, nama, di, y, z=None, ruang='dada', siku=None, q=None, lokal=None, telapak=None, jari=None, **kw):
        """Sasaran tangan supaya titik asal alat berada di 'di' dengan sumbu Y dan Z mengarah ke y dan z."""
        a = s.A[nama]; q = q or a['q']; y = satuan(y); bebas_ = z is None; z = s.arah_alat(nama, y, telapak, jari) if z is None else z; z = np.asarray(z, float); z = satuan(z - (z @ y) * y); M = np.stack([np.cross(y, z), y, z], 1); Rt = M @ a['R'].T; K = s.K0[q]; e = dict(di=di, jari=Rt @ K['d'], telapak=Rt @ K['n'], ruang=ruang, titik=a['c'], **{**(dict(poros=y) if bebas_ else {}), **kw})
        if siku is not None: e['siku'] = siku
        return e
    # ------------------------------------------------ menitipkan alat (tangan menjadi kosong, mis. untuk melambai)
    def titip(s, nama, pada, R=None, t=(0, 0, 0)):
        """Alat 'nama' (dipasang dengan pakai(..., lepas=True), punya tulang sendiri) dapat berpindah dari tangan ke tempat titipan: P['_kw']['titip_<nama>'] = 0 (di tangan) .. 1 (dititipkan).
        pada = nama alat lain (R, t = letak alat ini pada koordinat alat itu, meter), nama tulang badan (R, t di pose ikat; lihat titip_saku), atau 'dunia' (R, t di ruang dunia)."""
        a = s.A[nama]; a['titip'] = (pada, np.eye(3) if R is None else np.asarray(R, float), np.asarray(t, float))
        def f(W, P):
            e = float(P.get('_kw', {}).get('titip_' + nama, 0.)); H = W['tangan_' + a['q']]; R0 = H[:3, :3]
            if e <= 0: return R0
            R1, p1 = s.letak_titipan(nama, W); R1 = R1 @ a['R'].T; p0 = R0 @ (a['c'] - s.r.pos['tangan_' + a['q']]) + H[:3, 3]; return slerp(R0, R1, min(e, 1.)), (p1 - p0) * min(e, 1.)
        s.gantung[nama] = f
    def titip_saku(s, nama, x, y, ujung, masuk=.09, tebal=.0046, muka=2, tulang='dada'):
        """Titipkan alat kecil (pena, termometer) di saku tempel: (x, y) = tengah tepi atas saku (koordinat model), ujung = koordinat Y alat pada ujung yang masuk, masuk = panjang di dalam saku (m),
        tebal = setengah tebal alat, muka = sumbu alat yang menghadap ke luar (2 = +Z, -1 = -X). Bagian bawah alat berada di balik kain."""
        from busana import luar
        k = s.k; f = luar(s.o); q = np.linspace(.45, -.02, 1200) * k
        def z(y_): d = f(np.column_stack([np.full(1200, x), np.full(1200, y_), q])); return q[int(np.argmax(d < 0))]
        a = np.array([x, y, z(y) - (tebal - .0032) * k]); c = np.array([x, y - masuk * k, z(y - masuk * k) - (tebal + .0015) * k]); Y = satuan(c - a); F_ = satuan(np.array([0, 0, 1.]) - Y * Y[2]); R = np.stack([np.cross(Y, F_), Y, F_], 1) if muka == 2 else np.stack([-F_, Y, np.cross(-F_, Y)], 1)
        s.titip(nama, tulang, R, a + Y * (masuk - ujung) * k); return s
    def letak_titipan(s, nama, W):
        """Bingkai dunia (R, asal) alat 'nama' ketika dititipkan, untuk pose dunia W."""
        pada, R, t = s.A[nama]['titip']
        if pada == 'dunia': return R, t * s.k
        if pada not in s.A: H = W[pada]; return H[:3, :3] @ R, H[:3, :3] @ (t - s.r.pos[pada]) + H[:3, 3]
        b = s.A[pada]; H = W['tangan_' + b['q']]; return H[:3, :3] @ b['R'] @ R, H[:3, :3] @ (b['c'] + b['R'] @ t * s.k - s.r.pos['tangan_' + b['q']]) + H[:3, 3]
    def ke_titipan(s, nama, P, geser=(0, 0, 0), telapak=None, jari=None, **kw):
        """Sasaran tangan (ik_alat, ruang dunia) supaya alat di tangan tepat di tempat titipannya pada pose P. geser = jarak tambahan di dunia (m); telapak dan jari = arah tangan bila alatnya bulat (boleh berputar di sumbu Y)."""
        R, p = s.letak_titipan(nama, s.r.fk(P['R'], P['T'])); return s.ik_alat(nama, p / s.k + np.asarray(geser, float), R[:, 1], None if telapak is not None else R[:, 2], ruang='dunia', telapak=telapak, jari=jari, **{**dict(kaku=1.5), **kw})

def _pindah(b, R, c, k):
    """Bentuk pada koordinat alat -> ruang tangan pose ikat."""
    e = np.array([[x, y, z] for x in (b.lo[0], b.hi[0]) for y in (b.lo[1], b.hi[1]) for z in (b.lo[2], b.hi[2])]); w = c + (e * k) @ R.T; m = Medan().tambah(b); return bebas(lambda P: m.nilai((P - c) @ R / k) * k, w.min(0) - .01, w.max(0) + .01)
