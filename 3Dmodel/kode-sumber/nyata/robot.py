"""robot.py v3.0 - robot berbadan mirip manusia: rangka, tangan berjari lima dengan engsel di tiap ruas, sendi servo berbaut, karet lipat,
sisi kanan dicerminkan dari sisi kiri (tekstur dipakai bersama), IK kaki dan lengan, langkah tumit-ke-ujung kaki, dan genggaman."""
from mesin import *
from tarung import plat, plat_datar, putar_cat, cakram_, sayap_, bidik, belang, kunci_, KROM, BAJA, ANODA, R_ZY, R_XZ
JR = ('ibu_jari', 'telunjuk', 'jari_tengah', 'jari_manis', 'kelingking'); CR_ = np.diag([-1., 1, 1])
def ik2_(P0, T, L1, L2, kutub):
    """Dua ruas: arah ruas 1, arah ruas 2, sumbu engsel, titik sendi."""
    v = T - P0; d = np.linalg.norm(v); u = v / max(d, 1e-9); d = min(max(d, abs(L1 - L2) * 1.02 + 1e-6), (L1 + L2) * .9992); k = satuan(np.asarray(kutub, float) - (np.asarray(kutub, float) @ u) * u); a = np.arccos(np.clip((L1 ** 2 + d ** 2 - L2 ** 2) / (2 * L1 * d), -1, 1)); d1 = u * np.cos(a) + k * np.sin(a); J = P0 + d1 * L1; return d1, satuan(P0 + u * d - J), satuan(np.cross(k, u)), J
def langkah(u, S, H, zh, zt, ya, duty=.62, tumit=.24, ujung=.52):
    """Satu siklus langkah di tempat. Hasil: (dz, dy) pergelangan kaki terhadap sikap berdiri, jungkit telapak, tekuk ujung kaki. zh, zt = jarak tumit dan bola kaki dari pergelangan, ya = tinggi pergelangan."""
    u = u % 1.; he, to = np.array([-ya, -zh]), np.array([-ya, zt])
    def tapak(a): r = he if a < 0 else to; c, s_ = np.cos(a), np.sin(a); R = np.array([[c, -s_], [s_, c]]); q = r - R @ r; return q[1], q[0]                # (dz, dy); rotx: y' = yc - zs, z' = ys + zc
    if u < duty:
        k = u / duty; a = -tumit * (1 - ss(k / .20)) + ujung * ss((k - .62) / .38) ** 1.3; dz, dy = tapak(a); return S * (.5 - k) + dz, dy, a, max(a, 0)
    k = (u - duty) / (1 - duty); e = ss(k); z0, y0 = tapak(ujung); z1, y1 = tapak(-tumit); m = k * k * (3 - 2 * k); a = ujung * (1 - ss(k / .62)) - tumit * ss((k - .45) / .55); v = duty / (1 - duty); z = lerp(-S / 2 + z0, S / 2 + z1, m); return z, lerp(y0, y1, m) + H * np.sin(np.pi * k) ** 1.4, a, max(a, 0) * (1 - ss(k / .4))
def baja(w, kasar=.36, lg=.62, gores=.5):
    """Pelat baja bercat: goresan halus, tepi terkelupas, debu di celah."""
    p = polos(w, kasar, lg, .05, .10, kotor=.55)
    def f(P, N, px, info): r = p(P, N, px, info); g = fbm(P / .05, 4, 4); k = derau(P / (.010, .20, .010), 6); c = ss((k - .86) / .04) * gores * ss((g - .05) / .2); r['warna'] = np.clip(campur(r['warna'] * (1 + .10 * g)[:, None], lin('#c9d2da'), c * .7), 0, 1); r['kasar'] = np.clip(r['kasar'] + .10 * g - .10 * c, .05, 1); return r
    return f
def relief(d_, w=.007, dl=.010): return lambda P: -dl * np.exp(-(d_(P) / w) ** 2)
def celah(cat, d_, w=.009):
    """Celah antar pelat digelapkan."""
    def f(P, N, px, info): r = cat(P, N, px, info); r['warna'] = np.clip(r['warna'] * (1 - .75 * ss((w - d_(P)) / (w * .7)))[:, None], 0, 1); return r
    return f
def trap(cx, cz, y0, y1, w0, w1, d0, d1, rad=.05):
    """Balok meruncing bersudut bulat (setengah lebar w, setengah tebal d dari y0 ke y1)."""
    H = y1 - y0; kx, kz = (w1 - w0) / H, (d1 - d0) / H; ax, az = np.sqrt(1 + kx * kx), np.sqrt(1 + kz * kz)
    def fn(P): y = P[:, 1]; t = np.clip((y - y0) / H, 0, 1); w, d = w0 + (w1 - w0) * t, d0 + (d1 - d0) * t; q = np.stack([(np.abs(P[:, 0] - cx) - w + rad) / ax, np.abs(y - (y0 + y1) / 2) - H / 2 + rad, (np.abs(P[:, 2] - cz) - d + rad) / az], 1); return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - rad
    W, D = max(w0, w1), max(d0, d1); return bebas(fn, np.array([cx - W, y0, cz - D]) - .01, np.array([cx + W, y1, cz + D]) + .01)
def pindah_medan(M, R, c):
    """Medan M (ruang setempat) dipindah ke p = R q + c."""
    c = np.asarray(c, float); lo, hi = M.kotak(); K = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ R.T + c; return Medan().tambah(bebas(lambda P: M.nilai((P - c) @ R, detail=False), K.min(0) - .003, K.max(0) + .003))
class Robot(Mesin):
    fps = 30
    def __init__(s, nama): super().__init__(nama); s.hp = {}
    def rangka(s, pinggul, badan, kepala, bahu, siku, gelang, pangkal, lutut, tumit, ujung, klavikula=None, antara=(), nama_kepala='kepala'):
        """Titik sisi kiri (x positif)."""
        s.tulang('akar', None, (0, 0, 0)); s.tulang('pinggul', 'akar', pinggul); s.tulang('badan', 'pinggul', badan); s.nk = nama_kepala; s.tulang(nama_kepala, 'badan', kepala)
        for n, p, c in antara: s.tulang(n, p, c)
        A = lambda v, sg: np.asarray(v, float) * (sg, 1, 1)
        for q, sg in SISI.items():
            if klavikula is not None: s.tulang('bahu_' + q, 'badan', A(klavikula, sg))
            s.tulang('lengan_atas_' + q, 'badan' if klavikula is None else 'bahu_' + q, A(bahu, sg)); s.tulang('lengan_bawah_' + q, 'lengan_atas_' + q, A(siku, sg)); s.tulang('tangan_' + q, 'lengan_bawah_' + q, A(gelang, sg))
        for q, sg in SISI.items(): s.tulang('paha_' + q, 'pinggul', A(pangkal, sg)); s.tulang('betis_' + q, 'paha_' + q, A(lutut, sg)); s.tulang('kaki_' + q, 'betis_' + q, A(tumit, sg)); s.tulang('ujung_kaki_' + q, 'kaki_' + q, A(ujung, sg))
        return s
    # ------------------------------------------------ bentuk
    def kiri(s, j, cat, tulang, kepadatan=1., tinggi=None, bayang=False): s.keras(j, cat, tulang + '_kiri', kepadatan, False, tinggi, bayang); return s
    def bening_(s, j, tulang, b):
        for x in (j if isinstance(j, (list, tuple)) else [j]): q = Jala(x.V, x.F, x.N, b); q.tulang = tulang; s.b.bening.append(q)
        return s
    def rakit(s, ukuran=1536, ukuran_normal=1024, q=82, ukuran_orm=512, ao_kuat=.55, alas=0.):
        kr = [b['j'] for b in s.b.L if isinstance(b['tulang'], str) and b['tulang'].endswith('_kiri')]; s.b.rakit(ukuran, ukuran_normal, rangka=s.r, q=q, ukuran_orm=ukuran_orm, alas=alas, ao_kuat=ao_kuat, tambahan_ao=[cermin(j) for j in kr]); tb = []
        for j, t in zip(s.b.jala, [b['tulang'] for b in s.b.L] + [x.tulang for x in s.b.bening]):
            if isinstance(t, str) and t.endswith('_kiri'): c = Jala(j.V * (-1, 1, 1), j.F[:, ::-1].copy(), j.N * (-1, 1, 1), j.bahan, j.UV); tb.append(c.kaku(s.r.idx[t[:-4] + 'kanan']))
        s.jala = s.b.jala + tb + s.jala; return s
    def servo(s, c, sumbu, r, w, tulang, cat, cat_baut=None, m=5, lubang=True):
        """Cakram sendi berbaut di kedua ujung poros."""
        c, a = np.asarray(c, float), satuan(sumbu); u = satuan(np.cross(a, (.31, .9, .27))); v = np.cross(a, u); J = [ubah(bubut([(0, -r * .10), (r, -r * .10), (r, r * .10), (r * .93, r * .19), (r * .70, r * .22), (r * .62, r * .10), (r * .36, r * .10), (r * .30, r * .22), (0, r * .24)], 22, tajam=32), ke_sumbu(sg * a) @ rotx(np.pi / 2), c + sg * a * w) for sg in (-1, 1)]; s.keras(J, cat, tulang, .8, False, None, False); s.keras([baut(c + sg * a * (w + r * .10) + (u * np.cos(b) + v * np.sin(b)) * r * .49, sg * a, r * .085, None, 6, False) for sg in (-1, 1) for b in np.arange(m) * TAU / m], cat_baut or BAJA(.25), tulang, .35, False, None, False); return s
    def karet(s, jalur, r, m, dalam=.16, elips_=(1, 1), sisi=40, atas=(0, 0, 1)):
        """Karet lipat (bellow) mengikuti jalur. r = daftar jari-jari sepanjang jalur."""
        n = m * 4 + 1; P = np.asarray(haluskan_jalur([tuple(p) for p in jalur], 8)) if len(jalur) > 2 else np.asarray(jalur, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, d[-1], n); Q = np.stack([np.interp(t, d, P[:, i]) for i in range(3)], 1); k = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r) * (1 - dalam * (.5 + .5 * np.cos(np.arange(n) * np.pi / 2)) ** .8); return sapu(Q, lingkaran(1., sisi, elips_), skala=k, atas=atas, tajam=70)
    def tangan_(s, k, cat_b, cat_s, cat_k, cat_p=None, zirah=False, lebar=1., tebal=1.):
        """Tangan kiri berjari lima (tergantung ke bawah, telapak menghadap badan). k = skala; cat_b = badan jari, cat_s = sendi, cat_k = karet bantalan, cat_p = pelat punggung."""
        g = s.r.pos['tangan_kiri']; O = lambda x, y, z: g + np.array([x * tebal, y, z * lebar]) * k; cat_p = cat_p or cat_b; M = Medan().tambah(kotak(O(0, -.040, 0), np.array([.036 * tebal, .054, .066 * lebar]) * k, .011 * k)); M.tambah(kotak(O(-.004, -.026, .026), np.array([.030 * tebal, .034, .026 * lebar]) * k, .009 * k), .006 * k); s.keras(dari_medan(M, .0042 * k, 520), cat_b, 'tangan_kiri', 1., False, None, False); s.keras([balok(np.array([.0050, .040, .050 * lebar]) * k, .0022 * k, 1, c=O(.0190, -.040, 0))], cat_p, 'tangan_kiri', .8, False, None, False); s.keras([baut(O(.0212, -.040 + a, b), (1, 0, 0), .0026 * k, cincin=False) for a in (-.013, .013) for b in (-.017, .017)], BAJA(.25), 'tangan_kiri', .4, False, None, False); s.keras([balok(np.array([.0040, .032, .044 * lebar]) * k, .0018 * k, 1, c=O(-.0185, -.046, -.002))], cat_k, 'tangan_kiri', .6, False, None, False)
        F = {'telunjuk': ((0, -.0680, .0245), (.0225, .0175, .0165), .0080), 'jari_tengah': ((0, -.0700, .0082), (.0245, .0190, .0170), .0082), 'jari_manis': ((0, -.0690, -.0082), (.0230, .0175, .0165), .0080), 'kelingking': ((0, -.0655, -.0245), (.0190, .0145, .0145), .0074), 'ibu_jari': ((-.0080, -.0300, .0340), (.0225, .0190, .0175), .0092)}; s.jr = {}
        for q, sg in SISI.items():
            W = s.r.pos['tangan_' + q]
            for a, (p, L, r) in F.items():
                P = W + np.array([p[0] * tebal * sg, p[1], p[2] * lebar]) * k; d = satuan(np.array([-.18 * sg, -.76, .62])) if a == 'ibu_jari' else satuan(np.array([0, -1., p[2] * 1.2])); n = satuan(np.array([-.80 * sg, -.10, -.60])) if a == 'ibu_jari' else np.array([-1. * sg, 0, 0]); e = satuan(np.cross(d, n)); n = satuan(np.cross(e, d))
                for i in range(3):
                    nm = '%s%d_%s' % (a, i + 1, q); s.tulang(nm, 'tangan_' + q if i == 0 else '%s%d_%s' % (a, i, q), P); s.jr[nm] = (e, d, n)
                    if q == 'kiri':
                        l, R0 = L[i] * k, r * k * (1 - .09 * i); w = np.cross(d, e); E = P + d * l; J = [silin(P - e * R0 * .98 * (lebar ** .5), P + e * R0 * .98 * (lebar ** .5), R0 * .80, bevel=R0 * .10, sisi=12, n=1)]; s.keras(J, cat_s, nm, .5, False, None, False); q1 = P + d * R0 * .50; q2 = E - d * R0 * (.62 if i < 2 else -.10); pn = persegi(2 * lebar ** .5, 1.86, .62, 2); j = sapu([q1, lerp(q1, q2, .35), lerp(q1, q2, .72), q2] if i < 2 else [q1, lerp(q1, q2, .35), lerp(q1, q2, .70), lerp(q1, q2, .90), q2], pn, skala=np.array([.90, 1., .97, .84] if i < 2 else [.90, .98, .90, .70, .34]) * R0, atas=n); s.keras(j, cat_b, nm, .8, False, None, False)
                        if i == 2 or zirah: s.keras(sapu([lerp(q1, q2, .22) + (-n if zirah and i < 2 else n) * R0 * .80, lerp(q1, q2, .55) + (-n if zirah and i < 2 else n) * R0 * .86, lerp(q1, q2, .84) + (-n if zirah and i < 2 else n) * R0 * (.80 if zirah and i < 2 else .56)], persegi(1.44 * lebar ** .5, .44, .18, 1), skala=np.array([.92, 1., .82]) * R0, atas=n), cat_p if zirah and i < 2 else cat_k, nm, .5, False, None, False)
                    P = E if q == 'kiri' else P + d * L[i] * k
        return s
    def genggam(s, q, t=(.25, .35, .22), ibu=(.15, .20, .15), renggang=0., **per):
        """Tekukan jari -> rotasi. t = (pangkal, tengah, ujung) untuk empat jari; per = penggantian per jari."""
        R = {}
        for i, a in enumerate(JR):
            v = per.get(a, ibu if a == 'ibu_jari' else t)
            for j in range(3):
                nm = '%s%d_%s' % (a, j + 1, q); e, d, n = s.jr[nm]; R[nm] = putar(e, v[j])
                if j == 0 and i and renggang: R[nm] = putar(n, (2.5 - i) * renggang * (1 if q == 'kiri' else -1)) @ R[nm]
        return R
    # ------------------------------------------------ pose
    def pose(s, P):
        """P: geser, pinggul, badan, kepala (euler); bahu_q; lengan_q (euler), siku_q (sudut, + = menekuk ke depan), tangan_q (euler); raih_q = dict(di, kutub, tangan=euler dunia); kaki_q = dict(di=(dx,dy,dz), yaw, jungkit, ujung, kutub); jari_q = dict rotasi; lain = {tulang: rotasi}."""
        p = s.r.pos; R, T = dict(P.get('lain', {})), dict(P.get('T', {})); gs = np.asarray(P.get('geser', (0, 0, 0)), float); T['pinggul'] = gs; Rp = euler(P.get('pinggul', (0, 0, 0))); R['pinggul'] = Rp; Hp = p['pinggul'] + gs; Rb = euler(P.get('badan', (0, 0, 0))); R['badan'] = Rb; R[s.nk] = euler(P.get('kepala', (0, 0, 0))); Wb = Rp @ Rb; Bp = Hp + Rp @ (p['badan'] - p['pinggul'])
        for q, sg in SISI.items():
            H, K, A = p['paha_' + q], p['betis_' + q], p['kaki_' + q]; kk = P.get('kaki_' + q, {}); Tg = A + np.asarray(kk.get('di', (0, 0, 0)), float); yw = kk.get('yaw', 0.); Hw = Hp + Rp @ (H - p['pinggul']); d1, d2, h1, _ = ik2_(Hw, Tg, np.linalg.norm(K - H), np.linalg.norm(A - K), kk.get('kutub', (np.sin(yw) + sg * kk.get('buka', 0.), 0, np.cos(yw)))); t0, b0 = satuan(K - H), satuan(A - K); hx = np.array([1., 0, 0])
            def rk(h, t, h0, t_0): f = lambda h, t: (lambda a: np.stack([a, t, np.cross(a, t)], 1))(satuan(h - (h @ t) * t)); return f(h, t) @ f(h0, t_0).T
            R1, R2 = rk(h1, d1, hx, t0), rk(h1, d2, hx, b0); R3 = roty(yw) @ rotx(kk.get('jungkit', 0.)) @ rotz(kk.get('miring', 0.)); R['paha_' + q], R['betis_' + q], R['kaki_' + q] = Rp.T @ R1, R1.T @ R2, R2.T @ R3; R['ujung_kaki_' + q] = rotx(-kk.get('ujung', 0.))
            Wa, Pa = Wb, Bp
            if 'bahu_' + q in p: Rk = euler(P.get('bahu_' + q, (0, 0, 0))); R['bahu_' + q] = Rk; Pa = Bp + Wb @ (p['bahu_' + q] - p['badan']); Wa = Wb @ Rk; S0 = Pa + Wa @ (p['lengan_atas_' + q] - p['bahu_' + q])
            else: S0 = Bp + Wb @ (p['lengan_atas_' + q] - p['badan'])
            if 'raih_' + q in P:
                r = P['raih_' + q]; S_, E_, G_ = p['lengan_atas_' + q], p['lengan_bawah_' + q], p['tangan_' + q]; d1, d2, h1, _ = ik2_(S0, np.asarray(r['di'], float), np.linalg.norm(E_ - S_), np.linalg.norm(G_ - E_), r.get('kutub', (sg * .5, -.4, -1.))); R1, R2 = rk(-h1, d1, hx, satuan(E_ - S_)), rk(-h1, d2, hx, satuan(G_ - E_)); R['lengan_atas_' + q], R['lengan_bawah_' + q] = Wa.T @ R1, R1.T @ R2; Rt = r.get('tangan'); R['tangan_' + q] = np.eye(3) if Rt is None else R2.T @ (Rt if np.ndim(Rt) == 2 else euler(Rt))
            else: R['lengan_atas_' + q] = euler(P.get('lengan_' + q, (0, 0, 0))); R['lengan_bawah_' + q] = rotx(-P.get('siku_' + q, 0.)) @ roty(P.get('puntir_' + q, 0.)); R['tangan_' + q] = euler(P.get('tangan_' + q, (0, 0, 0)))
            lb = P.get('lambai_' + q)                             # melambai: dict(e=0..1 terangkat, x=ayunan, w=susulan pergelangan); telapak menghadap DEPAN, siku di samping badan
            if lb and lb.get('e', 1.) > 0:
                S_, E_, G_ = p['lengan_atas_' + q], p['lengan_bawah_' + q], p['tangan_' + q]; a_, c_ = lb.get('angkat', 1.10), .06 + lb.get('x', 0.); u = np.array([sg * np.sin(a_) * .95, -np.cos(a_), np.sin(a_) * .31]); u = satuan(u); b = satuan(np.array([sg * np.sin(c_), np.cos(c_), .10])); h = np.cross(u, b); n = np.array([-sg * .10, 0, 1.]); n = satuan(n - (n @ b) * b); f0 = satuan(G_ - E_); X_ = np.array([-1., 0, 0]); n0 = np.array([-sg * 1., 0, 0])
                R1, R2 = rk(h, u, X_, satuan(E_ - S_)), rk(h, b, X_, f0); R3 = putar(n, -sg * float(np.clip(lb.get('w', 0.), -.35, .30))) @ rk(n, b, n0, f0); e_ = min(1., lb.get('e', 1.)); e1 = min(1., lb.get('e_atas', e_)); R['lengan_atas_' + q] = slerp(R['lengan_atas_' + q], Wa.T @ R1, e1); R['lengan_bawah_' + q] = slerp(R['lengan_bawah_' + q], R1.T @ R2, e_); R['tangan_' + q] = slerp(R['tangan_' + q], R2.T @ R3, e_)
            if hasattr(s, 'jr'): R.update(P.get('jari_' + q) or s.genggam(q))
        return R, T
    def klip_(s, nama, D, f, loop=True): klip(s, nama, D, lambda t, u: s.pose(f(t, u)), loop); return s
    def periksa_tapak(s, klip_, titik):
        """Titik terendah tapak tiap klip (untuk memastikan tidak menembus lantai)."""
        for n, D, fn, l in s.klip:
            m = [min((W[b] @ np.append(np.asarray(c, float) - s.r.pos[b], 1))[1] for b, c in titik) for W in [fn(t) for t in np.linspace(0, D, 25)]]; print(n, 'tapak terendah %.4f tertinggi %.4f' % (min(m), max(m)))
