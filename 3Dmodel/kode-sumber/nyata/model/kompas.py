"""Kompas saku kuningan: badan bubut berlapis patina, gelang derajat bergerigi yang dapat diputar, piringan delapan arah mata angin (U, TL, T, TG, S, BD, B, BL),
jarum merah-putih beralur di atas poros bertumpu permata, kaca cembung, tutup berengsel dengan daftar arah di sisi dalam dan bintang arah terukir di sisi luar, kancing kunci, mahkota dan cincin gantung.
Utara piringan mengarah ke belakang (-Z) sehingga tulisan terbaca dari depan. Klip: Diam, Mencari Utara, Membuka Menutup."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *; import panggang
_uv = panggang.uv_buka; panggang.uv_buka = lambda V, F, N=None, **k: (lambda r: (r[0], r[1], r[2] / 20))(_uv(V * 20, F, N, **k))   # benda kecil: buka UV pada skala 20x
h = Mesin('Kompas'); R = .0450; YB = .0165; EH = np.array([0, .0172, -.0478]); BUKA = np.radians(112); FT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FS = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
PK = np.array([R + .0085, .0092, 0]); YJ = .0118
h.tulang('akar', None, (0, 0, 0)); h.tulang('badan', 'akar', (0, .008, 0)); h.tulang('gelang', 'badan', (0, YB, 0)); h.tulang('tutup', 'badan', EH); h.tulang('jarum', 'badan', (0, YJ, 0)); h.tulang('cincin', 'badan', PK); h.tulang('kancing', 'badan', (0, .0100, R + .001))
# ---------------------------------------------------------------- bahan kuningan berpatina
def kuningan(warna='#d6b062', kasar=.26, patina=.75, ukir=None, tinta='#2c1c0c'):
    """Kuningan tua: mengilap di bagian menonjol, gelap di celah dan ukiran, goresan halus."""
    w0, p0, t0 = lin(warna), lin('#4a3214'), lin(tinta)
    def f(P, N, px, info):
        n = len(P); v, g = fbm(P / .012, 4, 3), fbm(P / .0022, 3, 8); s = derau(np.stack([P[:, 0] / .0003, P[:, 1] / .0040, P[:, 2] / .0040], 1), 5); c = np.tile(w0, (n, 1)) * (1 + .10 * v + .05 * g)[:, None]; a = patina * np.clip((.93 - info['ao']) * 1.7 + .30 * ss((v - .10) / .30), 0, 1); k = kasar + .07 * v + .05 * s + .25 * a; l = np.full(n, 1.) - .25 * a; c = campur(c, p0, a * .80)
        if ukir is not None: d = topeng(ukir(P), px, 1.4); c = campur(c, t0, .90 * d); k = campur(k, .75, d); l = l * (1 - .8 * d)
        return dict(warna=np.clip(c, 0, 1), kasar=np.clip(k, .10, 1), logam=np.clip(l, 0, 1))
    return f
kg = kuningan(); az = lambda P: np.arctan2(P[:, 0], -P[:, 2])                                        # 0 = utara (-z), naik ke timur (+x)
# ---------------------------------------------------------------- badan
h.tambah(bubut([(0, .0010), (.0340, .0010), (.0352, .0002), (.0370, .0000), (.0385, .0008), (.0405, .0016), (.0432, .0030), (.0446, .0046), (.0450, .0060), (.0450, .0068), (.0441, .0073), (.0441, .0082), (.0450, .0087), (.0450, .0110), (.0441, .0115), (.0441, .0124), (.0448, .0129), (.0446, .0138), (.0436, .0142), (.0400, .0142), (.0392, .0142), (.0386, .0136), (.0382, .0070), (.0378, .0064), (0, .0064)], 72, tajam=40), kg, 'badan', kepadatan=1.)
nm = [ubah(bola((.0016, .0016, .0009), sisi=9, baris=7), ke_sumbu((np.sin(a), 0, np.cos(a))), (np.sin(a) * .0448, .00985, np.cos(a) * .0448)) for a in (np.arange(44) + .5) * TAU / 44 if min(abs(((a + np.pi) % TAU) - np.pi), abs(a - np.pi), abs(a - np.pi / 2)) > .16]; h.tambah(nm, kg, 'badan', kepadatan=.7, bayang=False)
# ---------------------------------------------------------------- gambar piringan dan daftar arah
S = 1024; E_ = .0372
def ke_px(x, z, E=E_): return ((x / E * .5 + .5) * S, (z / E * .5 + .5) * S)
def tulis(im, teks, r, a, tg, warna, font=FS, tegak=False, E=E_):
    """Tulisan berpusat pada jari-jari r dan arah a (rad dari utara searah jarum jam), kaki huruf menghadap pusat."""
    q = int(tg / E * .5 * S * 1.38); f = ImageFont.truetype(font, q); b = f.getbbox(teks); L = Image.new('RGBA', (b[2] - b[0] + 12, b[3] - b[1] + 12), (0, 0, 0, 0)); ImageDraw.Draw(L).text((6 - b[0], 6 - b[1]), teks, font=f, fill=warna); L = L if tegak else L.rotate(-np.degrees(a), expand=True, resample=Image.BICUBIC); x, y = ke_px(np.sin(a) * r, -np.cos(a) * r, E); im.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)
def latar(warna=(243, 234, 208), tepi=(205, 184, 140)):
    y, x = (np.mgrid[0:S, 0:S] + .5) / S * 2 - 1; r = np.hypot(x, y); Q = np.stack([x.ravel() * 6, y.ravel() * 6, 0 * x.ravel()], 1); v = fbm(Q, 4, 3).reshape(S, S); t = np.clip((r - .45) / .6, 0, 1)[..., None] ** 1.6; c = np.array(warna) * (1 - t) + np.array(tepi) * t; return Image.fromarray(np.clip(c * (1 + .045 * v[..., None]), 0, 255).astype(np.uint8))
def piringan():
    K = 2; global S; S0 = S; S = S0 * K; im = latar(); d = ImageDraw.Draw(im); P = lambda r, a: ke_px(np.sin(a) * r, -np.cos(a) * r); ht, mr, bi, em = (34, 27, 22), (176, 28, 24), (30, 62, 110), (178, 132, 48)
    def lingkar(r, w, c): a, b = ke_px(-r, -r); e, f = ke_px(r, r); d.ellipse([a, b, e, f], outline=c, width=max(1, int(w / E_ * .5 * S)))
    lingkar(.0360, .00045, ht); lingkar(.0322, .0003, ht)
    for i in range(72):
        a = i * TAU / 72; w = .0011 if i % 18 == 0 else .0007 if i % 2 == 0 else .0004; r0 = .0322 if i % 18 == 0 else .0332 if i % 2 == 0 else .0344; u = np.array([np.cos(a), np.sin(a)]) * w / 2; p, q = np.array([np.sin(a), -np.cos(a)]) * r0, np.array([np.sin(a), -np.cos(a)]) * .0360; d.polygon([ke_px(*(p - u)), ke_px(*(p + u)), ke_px(*(q + u)), ke_px(*(q - u))], fill=ht)
    lingkar(.0150, .0003, em); lingkar(.0156, .0002, em)
    for n, pj, lb, c1, c2, g in ((16, .0140, .0016, (188, 160, 104), (226, 206, 160), .5), (8, .0170, .0030, em, (236, 214, 158), .5), (4, .0215, .0043, bi, (214, 226, 240), 0)):
        for i in range(n):
            if n == 16 and i % 2 == 0: continue
            if n == 8 and i % 2 == 0: continue
            a = i * TAU / n; b = TAU / 16 if n == 16 else TAU / 8 if n == 8 else TAU / 8; uj = P(pj, a); ki, ka = P(lb, a - b * (1 if n > 4 else 1)), P(lb, a + b); o = P(0, 0); d.polygon([o, ki, uj], fill=c2, outline=ht); d.polygon([o, ka, uj], fill=c1 if not (n == 4 and i == 0) else mr, outline=ht)
    d.ellipse([*P(.0022, -TAU / 8), *P(.0022, 3 * TAU / 8)], fill=em, outline=ht)
    for i, t in enumerate(('U', 'TL', 'T', 'TG', 'S', 'BD', 'B', 'BL')): a = i * TAU / 8; tulis(im, t, .0268 if i % 2 == 0 else .0262, a, .0066 if i % 2 == 0 else .0036, mr if i == 0 else ht, tegak=True)
    S = S0; return im.resize((S, S), Image.LANCZOS)
def daftar():
    K = 2; global S; S0 = S; S = S0 * K; im = latar((240, 231, 206), (214, 196, 154)); d = ImageDraw.Draw(im); E = E_
    for r, w in ((.0350, 5), (.0340, 2)): d.ellipse([*ke_px(-r, -r), *ke_px(r, r)], outline=(120, 84, 34), width=w * K)
    q = lambda s: int(s / E * .5 * S * 1.38); f0, f1, f2 = ImageFont.truetype(FS, q(.0029)), ImageFont.truetype(FS, q(.0033)), ImageFont.truetype(FS.replace('-Bold', ''), q(.0033)); t = 'ARAH MATA ANGIN'; b = d.textbbox((0, 0), t, font=f0); d.text((S / 2 - (b[2] - b[0]) / 2, ke_px(0, -.0272)[1]), t, font=f0, fill=(150, 30, 24)); x0, x1 = ke_px(-.020, 0)[0], ke_px(.020, 0)[0]; y = ke_px(0, -.0205)[1]; d.line([x0, y, x1, y], fill=(120, 84, 34), width=2 * K)
    for i, (a, n) in enumerate((('U', 'Utara'), ('TL', 'Timur Laut'), ('T', 'Timur'), ('TG', 'Tenggara'), ('S', 'Selatan'), ('BD', 'Barat Daya'), ('B', 'Barat'), ('BL', 'Barat Laut'))): y = ke_px(0, -.0188 + .0059 * i)[1]; d.text((ke_px(-.0165, 0)[0], y), a, font=f1, fill=(150, 30, 24) if i == 0 else (34, 27, 22)); d.text((ke_px(-.0072, 0)[0], y), n, font=f2, fill=(34, 27, 22))
    S = S0; return im.resize((S, S), Image.LANCZOS)
def cakram(r, bahan, tulang, Rm, c, sisi=56):
    """Cakram datar bertekstur gambar; normal +y lokal, atas gambar = -z lokal."""
    a = np.arange(sisi) * TAU / sisi; Q = np.vstack([[[0, 0, 0]], np.stack([np.sin(a) * r, 0 * a, -np.cos(a) * r], 1)]); F = np.array([(0, (i + 1) % sisi + 1, i + 1) for i in range(sisi)]); fn = np.cross(Q[F[0, 1]] - Q[F[0, 0]], Q[F[0, 2]] - Q[F[0, 0]]); F = F if fn[1] > 0 else F[:, ::-1]; j = Jala(Q @ Rm.T + c, F, np.tile(Rm[:, 1], (len(Q), 1)), bahan, np.stack([Q[:, 0] / E_ * .5 + .5, Q[:, 2] / E_ * .5 + .5], 1)); j.tulang = tulang; h.b.bening.append(j)
bp = Bahan('piringan', '#ffffff', .62, 0., t_warna=jpeg(np.asarray(piringan()), 86, 0)); bd = Bahan('daftar_arah', '#ffffff', .62, 0., t_warna=jpeg(np.asarray(daftar()), 84, 0)); cakram(.0372, bp, 'badan', np.eye(3), (0, .0074, 0))
h.tambah(bubut([(.0368, .0070), (.0368, .0080), (.0372, .0086), (.0383, .0088)], 60, tajam=40), kg, 'badan', kepadatan=.8)
# ---------------------------------------------------------------- poros, jarum, kaca
h.tambah(bubut([(.0030, .0074), (.0030, .0080), (.0018, .0086), (.0010, .0096), (.0006, .0112), (0, .0118)], 20, tajam=40), kg, 'badan', kepadatan=1.2)
def jarum(pj, lb, arah, tb=.00055):
    """Separuh jarum berpunggung: ujung runcing pada arah z = arah * pj."""
    z = arah; A = [(0, YJ + .0012, 0), (lb, YJ, 0), (0, YJ + .0006, z * pj), (-lb, YJ, 0), (0, YJ - tb, 0), (0, YJ - tb * .2, z * pj)]; T = [(0, 1, 2), (0, 2, 3), (4, 5, 1), (4, 3, 5), (1, 5, 2), (3, 2, 5)]; V, F, N = [], [], []; pt = np.array([0, YJ, z * pj * .3])
    for t in T:
        q = np.array([A[i] for i in t]); n = satuan(np.cross(q[1] - q[0], q[2] - q[0])); 
        if n @ (q.mean(0) - pt) < 0: q = q[::-1]; n = -n
        F.append([len(V), len(V) + 1, len(V) + 2]); V += list(q); N += [n] * 3
    return Jala(np.array(V), np.array(F), np.array(N), None)
def cat_j(P, N, px, info): n = len(P); c = campur(np.tile(lin('#efece4'), (n, 1)), lin('#c3161a'), (P[:, 2] < 0) * 1.); d = np.minimum(np.abs(np.abs(P[:, 2]) - .0225), 9); c = campur(c, lin('#202020'), topeng(np.abs(np.abs(P[:, 2]) - .0052) - .00035, px, 1.4)); return dict(warna=c, kasar=np.full(n, .26), logam=np.full(n, .15))
h.tambah([jarum(.0236, .0036, -1), jarum(.0236, .0036, 1)], cat_j, 'jarum', kepadatan=2.2, bayang=False); h.tambah(bubut([(.0033, YJ - .0002), (.0036, YJ + .0008), (.0033, YJ + .0016), (.0022, YJ + .0021), (.0016, YJ + .0021)], 28, tajam=40), kg, 'jarum', kepadatan=1.6, bayang=False); h.tambah(bubut([(.0017, YJ + .0020), (.0015, YJ + .0026), (.0008, YJ + .0030), (0, YJ + .0031)], 18, tajam=70), polos('#a01830', .12), 'jarum', kepadatan=1.4, bayang=False)
h.kaca(bubut([(.0385, .0150), (.030, .01575), (.018, .01635), (.008, .01660), (0, .01665)], 48, tajam=70), 'badan', '#e6f2f4', .14, .02)
# ---------------------------------------------------------------- gelang derajat bergerigi
def angka():
    im = Image.new('L', (2200, 2200), 0); d = ImageDraw.Draw(im); E = .0452; k = lambda x, z: ((x / E * .5 + .5) * 2200, (z / E * .5 + .5) * 2200)
    for i in range(72):
        a = i * TAU / 72; w = .00036 if i % 2 else .00055; r0 = .0424 if i % 6 else .0417; r0 = .0428 if i % 2 else r0; u = np.array([np.cos(a), np.sin(a)]) * w / 2; p, q = np.array([np.sin(a), -np.cos(a)]) * r0, np.array([np.sin(a), -np.cos(a)]) * .0437; d.polygon([k(*(p - u)), k(*(p + u)), k(*(q + u)), k(*(q - u))], fill=255)
    f = ImageFont.truetype(FT, int(.0021 / E * .5 * 2200 * 1.38))
    for i in range(12):
        t = str(i * 30); a = i * TAU / 12; b = f.getbbox(t); L = Image.new('L', (b[2] - b[0] + 8, b[3] - b[1] + 8), 0); ImageDraw.Draw(L).text((4 - b[0], 4 - b[1]), t, font=f, fill=255); L = L.rotate(-np.degrees(a), expand=True, resample=Image.BICUBIC); x, y = k(np.sin(a) * .04045, -np.cos(a) * .04045); im.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)
    return im
AG = cap(angka(), (1, 0, 0), (0, 0, -1), (-.0452, 0, .0452), (.0904, .0904)); uk = lambda P: np.where(P[:, 1] > YB - .0003, .5 - AG(P, None), 1.) * .001
ng = 90; a = np.arange(ng * 4) * TAU / (ng * 4); gr = np.where((np.arange(ng * 4) % 4) < 2, .0002, -.00055); K1, K2 = np.stack([np.cos(a) * (.0455 + gr), np.sin(a) * (.0455 + gr)], 1), None; V, F, N = [], [], []; m = len(a)
h.tambah(bubut([(.0386, .0146), (.0386, .0158), (.0390, .0166), (.0396, .0169), (.0436, .0169), (.0442, .0166)], 72, tajam=36), kuningan(kasar=.32, ukir=uk), 'gelang', kepadatan=2.4, bayang=False)
h.tambah(ubah(ekstrusi(np.stack([np.cos(a) * (.0450 + gr), np.sin(a) * (.0450 + gr)], 1), .0024, .0004, lubang=[lingkaran(.0432, 48)], n=1), rotx(np.pi / 2), (0, .01545, 0)), kuningan(patina=.9), 'gelang', kepadatan=.7, bayang=False)
# tanda bidik di tepi badan (utara) dan mahkota + cincin gantung di sisi timur
h.tambah(silin((R - .001, PK[1], 0), (R + .0030, PK[1], 0), .0044, .0038, bevel=.0006, sisi=24, n=1), kg, 'badan', kepadatan=.9); a = np.arange(36) * TAU / 36; h.tambah(ubah(ekstrusi(np.stack([np.cos(a) * np.where(np.arange(36) % 2, .0040, .0036), np.sin(a) * np.where(np.arange(36) % 2, .0040, .0036)], 1), .0042, .0005, n=1), roty(np.pi / 2), (R + .0050, PK[1], 0)), kg, 'badan', kepadatan=.9); h.tambah([bola((.0027, .0027, .0027), PK, 16, 9)], kg, 'badan', kepadatan=.8)
RC = .0105; cn = [PK + np.array([.0002 + RC + RC * np.cos(t) * -1, 0, RC * np.sin(t)]) for t in np.linspace(.0, TAU, 45)[:-1]]; h.tambah(sapu(cn, lingkaran(.0011, 10), tutup=True, atas=(0, 1, 0)), kg, 'cincin', kepadatan=.9, bayang=False)
# ---------------------------------------------------------------- engsel, kancing
zE = EH[2]; h.tambah([silin((x - .0032, EH[1], zE), (x + .0032, EH[1], zE), .0026, bevel=.0004, sisi=18, n=1) for x in (-.0070, .0070)] + [balok((.0064, .0024, .0060), .0006, 1, c=(x, EH[1] - .0028, zE + .0022)) for x in (-.0070, .0070)] + [balok((.0204, .0075, .0022), .0007, 1, c=(0, .0096, -R - .0008))], kg, 'badan', kepadatan=.9); h.tambah([baut((x, .0096, -R - .0019), (0, 0, -1), .0012, segi=0, cincin=False) for x in (-.0070, .0070)] + [bola(.0017, (s * .0108, EH[1], zE), 12, 7) for s in (-1, 1)] + [silin((-.0106, EH[1], zE), (.0106, EH[1], zE), .0010, bevel=.0002, sisi=10, n=1)], kuningan('#e2c27a', .2), 'badan', kepadatan=.8)
h.tambah([balok((.0110, .0062, .0022), .0008, 1, c=(0, .0100, R + .0006))], kg, 'badan', kepadatan=.9); h.tambah([silin((0, .0100, R + .0012), (0, .0100, R + .0036), .0021, .0019, bevel=.0005, sisi=18, n=1)], kuningan('#e2c27a', .18), 'kancing', kepadatan=1., bayang=False)
# ---------------------------------------------------------------- tutup: dibuat tertutup lalu diputar ke pose terbuka
def bintang(P2, r, n=8):
    """Jarak bertanda kira-kira ke bintang n sudut (untuk ukiran)."""
    a = np.arctan2(P2[:, 0], -P2[:, 1]); q = np.hypot(P2[:, 0], P2[:, 1]); k = np.abs((a / TAU * n + .5) % 1 - .5) * 2; k4 = np.abs((a / TAU * 4 + .5) % 1 - .5) * 2; e4 = r / (1 + 5.0 * k4); e8 = .70 * r / (1 + 4.2 * np.abs(((a / TAU * 4) % 1) - .5) * 2); return q - np.maximum(e4, e8)
YT = .0180; Lc = lambda V: (V - EH) @ rotx(-BUKA) + EH                                              # dari pose terbuka ke pose tertutup
def uk_luar(P):
    Q = Lc(P); r = np.hypot(Q[:, 0], Q[:, 2]); b = bintang(Q[:, [0, 2]], .0255); a = np.arctan2(Q[:, 0], -Q[:, 2]); g = np.abs((a / TAU * 48) % 1 - .5) * 2; d = np.minimum(np.abs(b) - .00022, np.minimum(np.abs(r - .0290) - .00025, np.maximum(np.abs(r - .0335) - .0022 * (.25 + .75 * g), -9.))); d = np.minimum(d, np.abs(r - .0380) - .00022); s = np.maximum(b, np.where((np.floor(a / TAU * 16 + 32) % 2) > 0, 1., -1.) * .004 + b * 0); return np.where(Q[:, 1] > YT + .0005, np.minimum(d, np.maximum(b, s)), 1.)
rl = lambda P: (lambda Q: -.00022 * ss((.0003 - uk_luar(P)) / .0004) + .00030 * ss(-bintang(Q[:, [0, 2]], .0255) / .0006))(Lc(P))
Rb = rotx(-BUKA); T_ = lambda j: ubah(j, Rb, EH - Rb @ EH); pr = [(.0432, YT + .0000), (.0450, YT + .0002), (.0456, YT + .0010), (.0455, YT + .0022), (.0446, YT + .0030), (.0420, YT + .0034), (.0395, YT + .0044), (.0300, YT + .0060), (.0150, YT + .0070), (0, YT + .0073)]; h.tambah(T_(bubut(pr, 72, tajam=50)), kuningan(kasar=.24, ukir=uk_luar), 'tutup', kepadatan=1.35, tinggi=rl, bayang=False)
jd = bubut([(.0370, YT + .0019), (.0376, YT + .0009), (.0386, YT + .0001), (.0410, YT - .0003), (.0434, YT + .0000)], 60, tajam=50); jd = jd if jd.N[:, 1].mean() < 0 else balik(jd); h.tambah(T_(jd), kg, 'tutup', kepadatan=.9, bayang=False); cakram(.0374, bd, 'tutup', Rb @ rotx(np.pi), EH + Rb @ (np.array([0, YT + .0016, 0]) - EH))
h.tambah([T_(silin((-.0036, EH[1], zE), (.0036, EH[1], zE), .0026, bevel=.0004, sisi=18, n=1)), T_(sapu([(0, EH[1] + .0012, zE + .0004), (0, YT + .0024, zE + .0022), (0, YT + .0034, zE + .0060)], persegi(.0070, .0016, .0004, 1), atas=(0, 1, 0)))], kg, 'tutup', kepadatan=.9, bayang=False); h.tambah([T_(balok((.0064, .0050, .0014), .0006, 1, c=(0, YT + .0002, R + .0010))), T_(balok((.0072, .0014, .0034), .0005, 1, c=(0, YT + .0022, R - .0002)))], kg, 'tutup', kepadatan=.9, bayang=False)
h.rakit(1536, 1024, q=84); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak: jarum = ayunan teredam di medan magnet bumi (utara dunia = -z)
def simulasi(D, yaw, th0=0., k=26., c=1.15, seret=.55, n=2400):
    """Sudut dunia jarum terhadap waktu; seret = bagian gerak badan yang terbawa lewat gesekan poros dan udara."""
    t = np.linspace(0, D, n); dt = t[1] - t[0]; y = np.array([yaw(q) for q in t]); dy = np.gradient(y, t); a, v, A = th0, 0., []
    for i in range(n): A.append(a); v += (-k * np.sin(a) - c * (v - seret * dy[i])) * dt; a += v * dt
    A = np.array(A); s = ss((t - D + 1.) / 1.); return PchipInterpolator(t, A * (1 - s) + th0 * s)
sj = lambda t, D, k=1, f=0.: np.sin(TAU * k * t / D + f); IK = euler((0, 0, -.92)); cin = lambda a=0.: rotz(-.372 + a)
def pose(jr, tutup=0., yaw=0., gel=0., cc=0., kn=0., miring=(0, 0)):
    """jr = sudut jarum terhadap badan; tutup 0 = terbuka .. 1 = tertutup."""
    return {'badan': roty(yaw) @ euler((miring[0], 0, miring[1])), 'jarum': roty(jr), 'gelang': roty(gel), 'tutup': rotx(BUKA * tutup), 'cincin': cin(cc)}, {'kancing': np.array([0, 0, -.0013 * kn])}
GD = lambda t, D: .020 * sj(t, D) + .012 * sj(t, D, 2, .7) + .006 * sj(t, D, 5, .3)
klip(h, 'Diam', 5., lambda t, u: pose(GD(t, 5.)))
YW = PchipInterpolator([0, .4, 2.2, 6.2, 8.2, 11.], [0, 0, np.radians(75), np.radians(75), 0, 0]); DN = 11.; TH = simulasi(DN, YW)
GL_ = PchipInterpolator([0, 3.9, 5.4, 8.6, 10.0, 11.], [0, 0, -np.radians(75), -np.radians(75), 0, 0])                # gelang diputar hingga 0 derajat segaris jarum
klip(h, 'Mencari Utara', DN, lambda t, u: pose(float(TH(t)) - float(YW(t)) + GD(t, DN) * float(1 - ss(t / .5) * ss((DN - t) / .8)) + 0., yaw=float(YW(t)), gel=float(GL_(t)), cc=.06 * abs(np.sin(TAU * t * .45)) * float(ss(t / .6) * ss((9 - t) / .8))))
def pantul(t, t0, f=3.2, r=5.): return 0. if t < t0 else np.exp(-r * (t - t0)) * abs(np.sin(np.pi * f * (t - t0)))
def bm(t, u):
    D = 6.4; a = float(PchipInterpolator([0, .3, 1.35, 3.6, 4.7, 6.4], [0, 0, 1, 1, 0, 0])(t)); a = a - .045 * pantul(t, 1.35) if 1.35 < t < 3.3 else a; a = a + .055 * pantul(t, 4.7, 2.6, 3.5) if t > 4.7 else a; k = float(ss((t - 3.15) / .15) * ss((3.75 - t) / .2)); return pose(GD(t, D) + .10 * np.exp(-1.3 * max(t - 1.35, 0)) * (t > 1.35) * np.sin(8 * (t - 1.35)) * float(ss((D - t) / 1.)), tutup=a, kn=k)
klip(h, 'Membuka Menutup', 6.4, bm); h.simpan('kompas', 'Kompas')
