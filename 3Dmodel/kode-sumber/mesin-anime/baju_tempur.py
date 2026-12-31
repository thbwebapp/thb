# baju_tempur.py - perlengkapan tokoh pahlawan modern: gesper klip, sabuk berkantong, pelindung lutut, saku kargo, pelat di atas bot, selubung lengan bersudut, selang, turbin, pengeras suara, buku jari logam
# Pakai: from baju_tempur import *   (sudah termasuk bagian_siap, perlengkapan, alat)
from bagian_siap import *
kaku = lambda n: tetap(f"lengan_bawah_{n}")                                 # benda keras di lengan bawah tidak ikut menekuk di siku
def tegak_(o): o = nrm(A(*o)); s = nrm(np.cross(A(0, 1, 0), o)); return np.stack([s, np.cross(o, s), o], 1)          # rangka: x = kanan benda, y = atas, z = arah luar o
def balok(p, R, h, W, warna, tepi=.003, nama="balok", nt=420, kisi_=.0027, garis=.0011, **x):
    """balok bersudut bulat dengan rangka R (kolom x, y, z) dan setengah ukuran h"""
    k = kotak((0, 0, 0), h, min(tepi, min(h) * .9)); p = A(*p); r = float(np.linalg.norm(h)) + .004; return padat(nama, Bentuk(lambda P: k((P - p) @ R), p - r, p + r), kisi_, nt, W, warna, garis=garis, lokal=(R, p), uk=tuple(h), **x)
def klip_plastik(p, o, uk, W, warna="klip", miring=0.0, nama="klip"):
    """gesper klip: badan persegi dengan dua gerigi samping; uk = (setengah lebar, setengah tinggi, setengah tebal)"""
    R = tegak_(o) @ rz(miring); a, b, c = uk; balok(p, R, uk, W, warna, .003, nama); [balok(A(*p) + R @ A(s * a * .98, 0, -c * .15), R, (a * .16, b * .60, c * .72), W, warna, .002, nama, 200) for s in (-1, 1)]
def cat_klip(w="#8d9099", gelap_="#4a4d57"):
    def f(P, N, b):
        q = lokal_(b, P); a, h, _ = b["uk"]; c = np.tile(rgb(w), (len(P), 1)) * (1 + .10 * q[:, 1] / h)[:, None]
        if a < .008: return c
        m = np.minimum(np.abs(np.abs(q[:, 0]) - a * .52), np.abs(np.abs(q[:, 1]) - h * .60) + 9 * (np.abs(q[:, 0]) > a * .52)); return lerp(c, rgb(gelap_), .85 * g_(m, .0011) * (N @ b["lokal"][0][:, 2] > .4))
    return f
def sabuk_kantong(f, yf, daftar, W, warna="kulit_kantong", g=.0135, kancing="logam_tua"):
    """kantong berjajar di sabuk: daftar = [(sudut, geser y, (setengah lebar, setengah tinggi, setengah tebal))]"""
    for t, dy, uk in daftar: p, o = titik_lilit(f, t, (yf(t) if callable(yf) else yf) + dy, g); kantong_kulit(p, o, uk, di(W, p), warna, None, kancing)
def pelat_lutut(n, sd, kk, warna="lutut", tali="tali_lutut", yk=.405, uk=(.70, .058), r=.0100, tonjol=.0110, tebal=.0085, segi=.38, lebar_tali=.034, paku=None, g=.0010, **x):
    """pelindung lutut bersegi dan talinya; uk = (setengah sudut, setengah tinggi); kk = satu_kaki(CL, sd)"""
    ck = A(sd * (LP + .005), 0, .004); wl_ = lambda V: campur(satu(len(V), f"paha_{n}"), satu(len(V), f"betis_{n}"), np.full(len(V), .52)); d0 = A(sin(sd * .06), 0, cos(sd * .06)); r0 = cari_luar(kk, ck + A(0, yk, 0), d0)
    def f(u, v): y = yk + uk[1] - 2 * uk[1] * v; k = 1 - segi * max(0, abs(2 * v - 1) - .40) / .60; a = u * uk[0] * k + sd * .06; q = A(sin(a), 0, cos(a)); return ck + A(0, y, 0) + q * (r0 + r + tonjol * (1 - (2 * v - 1) ** 2) * (1 - .5 * u * u)), nrm(q + A(0, .45 * (1 - 2 * v), 0))
    if tali: lilit("tali_lutut", kk, yk + .002, lebar_tali, g, .0045, tali, wl_, 40, c=(ck[0], ck[2]), rapat=1.2)
    papan("lutut", f, 15, 13, tebal, wl_, warna, 40, uk=(uk[0] * .085, uk[1] * 2), garis=.0016, rapat=1.6, **x)
    if paku: jaring("paku", gabung(*[elip_jaring(f(u, v)[0] + f(u, v)[1] * tebal * .5, (.0040, .0040, .0024), bingkai(f(u, v)[1]), 5, 8) for u, v in ((-.62, .20), (.62, .20), (-.62, .80), (.62, .80))]), wl_, paku, garis=.0007)
    return f, wl_
def saku_kargo(sd, kk, warna="saku", a0=80, da=26, y0=.665, y1=.520, tebal=.015, kancing="logam_tua", c=None):
    """saku kargo berpenutup di sisi paha: a0 = sudut tengah ke luar (derajat), da = setengah lebar"""
    c = A(sd * (LP + .004), 0, .004) if c is None else A(*c); w = lambda V: w_kaki(V, sd)
    def fk(u, v): a = sd * rad(a0 + u * da); y = y0 + (y1 - y0) * v; q = A(sin(a), 0, cos(a)); return c + A(0, y, 0) + q * (cari_luar(kk, c + A(0, y, 0), q) + .002 + tebal * (1 - .55 * abs(u) ** 3) * (1 - .45 * abs(2 * v - 1) ** 4)), q
    def fl(u, v): p, q = fk(u * 1.06, .30 * v - .02); return p + q * .0062, q
    papan("saku", fk, 13, 11, .011, w, warna, 60, uk=(.0015 * da, y0 - y1)); papan("saku", fl, 11, 4, .0055, w, warna, 60, uk=(.0016 * da, (y0 - y1) * .3)); p, q = fl(0, .74); kancing and jaring("kancing", elip_jaring(p + q * .0032, (.0046, .0046, .0022), bingkai(q), 5, 9), w, kancing, garis=.0007)

def bentuk_ketat(g=.0015, pinggul_=(.120, .131, .127), paha=.0660):
    """celana ketat: pinggul menyatu halus dengan tiap paha, kedua kaki hanya bertemu di selangkangan. pinggul_ = setengah lebar di y .70, .76, .83; paha = jari-jari pangkal paha"""
    pg = kerucut([(.640, .040, .046, .001), (.656, .072, .072, .001), (.676, pinggul_[0] * .82, .090 + g, .001), (.698, pinggul_[0] * .95, .100 + g, .001), (.72, pinggul_[0] + g * .6, .104 + g, .001), (.76, pinggul_[1] + g * .5, .109 + g * .5, .002), (.83, pinggul_[2] - .006 + g * .3, .103 + g * .3, .005), (.875, .1185 + g * .3, .101 + g * .3, .007)]); b = None
    for n, sd in SISI: X = titik_kaki(sd); k = kapsul(X(.002, .715, .001), X(.002, .52, .004), paha + g, .0570 + g).atau(kapsul(X(.002, .52, .004), X(0, .385, .004), .0570 + g, .0465 + g), .03).atau(kapsul(X(0, .385, .004), X(0, .27, -.006), .0465 + g, .0445 + g), .03).atau(kapsul(X(0, .27, -.006), X(0, .06, -.004), .0445 + g, .0330 + g), .03); h = pg.atau(k, .045); b = h if b is None else b.atau(h, .005)
    return b
def celana_ketat(warna="celana", y_bawah=.28, g=.0015, y1=.868, nt=5600, rapat=1.55, lubang=True, **x):
    F = bentuk_ketat(g, **x); b = F.dan(medan(lambda P: mx(y_bawah - P[..., 1], P[..., 1] - y1), (-1, y_bawah - .004, -1), (1, y1 + .008, 1)))
    if lubang:
        for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(0, y_bawah - .03, -.005), titik_kaki(sd)(0, y_bawah + .010, -.005), .034, .030))
    V, T, N = sdf(b, .0048, nt, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); W = campur(W, WP(V), sst(V[:, 1], .80, .84)); bagian("celana", V, T, N, rapikan(W, T, 6), warna, rapat=rapat); return F

def pelat_badan(nama, f, t0, t1, y0, y1, warna, g=.0100, tonjol=.0100, tebal=.0075, W=None, nu=17, nv=11, garis=.0016, c=(0, 0), rapat=1.7, pangkat=2.0, **x):
    """pelat melengkung menempel pada bentuk badan f: sudut t0..t1 (radian, 0 = depan, + = kiri tokoh); y0, y1 = tepi atas dan bawah (angka atau fungsi u -1..1); tonjol = cembung di tengah"""
    Y0 = y0 if callable(y0) else (lambda u: y0); Y1 = y1 if callable(y1) else (lambda u: y1); tm, th = (t0 + t1) / 2, (t1 - t0) / 2; mid = Y0(0) - Y1(0)
    def h(u, v): y = Y0(u) + (Y1(u) - Y0(u)) * v; t = tm + u * th; q, o = titik_lilit(f, t, y, g + tonjol * (1 - abs(u) ** pangkat) * (1 - abs(2 * v - 1) ** pangkat), c); return q, nrm(o + A(0, .35 * (1 - 2 * v), 0))
    papan(nama, h, nu, nv, tebal, W or WP, warna, 55, uk=(abs(th) * .115, mid), garis=garis, rapat=rapat, **x); return h
def paku_di(h, uv, W, warna="logam_tua", r=.0042, tebal=.0040): jaring("paku", gabung(*[elip_jaring(h(u, v)[0] + h(u, v)[1] * tebal, (r, r, r * .62), bingkai(h(u, v)[1]), 5, 8) for u, v in uv]), W, warna, garis=.0007)
def lengan_otot(sisi=("kanan", "kiri"), dari=-.010, k=1.0, warna="kulit_lengan"):
    """lengan berotot tanpa baju: bahu, bisep, trisep, lengan bawah"""
    for n, sd in SISI:
        if n not in sisi: continue
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; R = arah(d); q = lambda s, a=0, z=0: b + d * s + o * a + Z_ * z; f = kapsul(q(max(dari, .02)), q(LA), .0400 * k, .0335 * k).atau(elips(q(.030, .010, .002), (.0560 * k, .062, .0540 * k), R), .02).atau(elips(q(.120, -.002, .015), (.0400 * k, .060, .0370 * k), R), .018).atau(elips(q(.115, .006, -.016), (.0385 * k, .066, .0350 * k), R), .018).atau(kapsul(q(LA), q(LA + LB - .088), .0335 * k, .0265 * k), .02).atau(elips(q(LA + .052, .004, .003), (.0405 * k, .062, .0385 * k), R), .02)
        padat("lengan", f.dan(medan(lambda P, b=b, d=d: dari - (P - b) @ d, f.lo, f.hi)) if dari > .02 else f, .0042, 1900, lambda V, sd=sd: w_lengan(V, sd), warna, maks=.022, garis=.0012, rapat=1.5)

# ================================================================= pelat di atas sepatu
def muka_bot(sd, f):
    """titik di permukaan bot: mk(z, sudut dari atas ke samping (derajat), jarak); z = maju mundur pada telapak"""
    X = titik_kaki(sd); return lambda z, phi, g=.003: (lambda C, d: (C + d * (cari_luar(f, C, d) + g), d))(X(0, .032, z), nrm(A(sin(rad(phi)), cos(rad(phi)), .10 if z > .05 else 0)))
def pelat_punggung_kaki(sd, f, z0, z1, warna, phi=58, g=.0035, tebal=.0060, nama="pelat_kaki", garis=.0014, **x):
    """pelat atau tali lebar melintang di punggung kaki dari z0 (belakang) ke z1 (depan)"""
    mk = muka_bot(sd, f); return papan(nama, lambda u, v: mk(z0 + (z1 - z0) * v, u * phi, g + .0015 * (1 - u * u)), 17, 6, tebal, lambda V: w_kaki(V, sd), warna, 60, uk=(phi / 57.3 * .040, abs(z1 - z0)), garis=garis, **x)
def pelat_ujung(sd, f, warna, z=.066, el=62, az=100, g=.0032, tebal=.0055, nama="pelat_ujung", garis=.0014, **x):
    """tutup jari kaki"""
    X = titik_kaki(sd); C = X(0, .030, z); return papan(nama, lambda u, v: (lambda d: (C + d * (cari_luar(f, C, d) + g), d))(nrm(A(sin(rad(az) * u) * cos(rad(el * (1 - v))), sin(rad(el * (1 - v))) - .10 * v, cos(rad(az) * u) * cos(rad(el * (1 - v)))))), 19, 8, tebal, tetap(f"kaki_{'kanan' if sd < 0 else 'kiri'}"), warna, 70, uk=(.055, .050), garis=garis, **x)
def pelat_tumit(sd, f, warna, y0=.080, az=62, g=.0030, tebal=.0050, nama="pelat_tumit", garis=.0013, **x):
    """penguat tumit"""
    X = titik_kaki(sd)
    def h(u, v): y = .030 + (y0 - .030) * (1 - v) * (1 - .25 * u * u); d = nrm(A(sin(math.pi + rad(az) * u), 0, cos(math.pi + rad(az) * u))); C = X(0, y, -.018); return C + d * (cari_luar(f, C, d) + g), d
    return papan(nama, h, 15, 6, tebal, tetap(f"kaki_{'kanan' if sd < 0 else 'kiri'}"), warna, 70, uk=(.038, y0 - .03), garis=garis, **x)
def cat_sol(w="#6b6e74", gelap_="#33343a", rapat=.0125):
    """sol bergerigi"""
    def f(P, N, b): sd = sd_kaki(P); q = np.where(np.abs(N[:, 0]) > np.abs(N[:, 2]), P[:, 2], P[:, 0] - sd * LP); m = np.abs(((q / rapat) % 1) - .5) * 2; c = np.tile(rgb(w), (len(P), 1)); c = np.where(((P[:, 1] < .0085) & (m < .34))[:, None], rgb(gelap_), c); return lerp(c, rgb(gelap_), .8 * g_(P[:, 1] - .0095, .0011) * (m >= .34))
    return f

# ================================================================= selubung lengan bersudut, buku jari, selang
def selubung_lengan(nama, n, prof, warna, p=4.5, seg=36, W=None, putar=0.0, garis=.0014, tutup=(True, True), pusat=(0, 0), **x):
    """selubung keras di lengan berpenampang persegi bulat: prof = [(s, setengah lebar ke arah luar-dalam, setengah lebar depan-belakang)]; p = 2 bulat, 6 kotak; pusat = geser (luar, depan)"""
    b, d, o = SENDI[n][0], ARAH[n], NORM[n]; th = np.linspace(0, TAU, seg, endpoint=False) + putar; c, s_ = np.cos(th), np.sin(th); r = (np.abs(c) ** p + np.abs(s_) ** p) ** (-1 / p); L_ = list(prof); L_ = ([(prof[0][0] + .004, prof[0][1] * .72, prof[0][2] * .72)] if tutup[0] else []) + L_ + ([(prof[-1][0] - .004, prof[-1][1] * .72, prof[-1][2] * .72)] if tutup[1] else [])
    V = np.concatenate([b + d * s + o * pusat[0] + Z_ * pusat[1] + np.outer(c * r * a, o) + np.outer(s_ * r * z, Z_) for s, a, z in L_]); T = kisi(len(L_), seg, True); q = V[T]; f_ = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); m = len(L_) // 2; k = slice((m - 1) * seg * 2, m * seg * 2); ax = b + d * np.array([l[0] for l in L_]).mean(); T = T if (f_[k] * (q[k].mean(1) - ax - ((q[k].mean(1) - ax) @ d)[:, None] * d)).sum() > 0 else T[:, ::-1]
    return jaring(nama, (V, T, np.zeros((len(V), 2))), W or kaku(n), warna, 45, garis=garis, uv2=np.stack([np.tile(th, len(L_)), np.repeat([l[0] for l in L_], seg)], 1), **x)
def buku_jari(n, warna, r=(.0068, .0062, .0056), s=.050, luar_=.0150, lebar=.0118, W=None):
    """empat paku logam di pangkal jari (punggung kepalan)"""
    d, o = ARAH[n], NORM[n]; jaring("buku_jari", gabung(*[elip_jaring(SENDI[n][2] + d * (s - .0016 * abs(i)) + o * luar_ + Z_ * (i * lebar + .002), r, np.stack([np.cross(d, o), d, o], 1), 6, 9) for i in (-1.5, -.5, .5, 1.5)]), W or f"tangan_{n}", warna, garis=.0008)
def selang(nama, P, r, W0, W1, warna, n=30, a=.25, b=.75, garis=.0010, ruas=0, **x):
    """selang atau kabel lentur dari tulang W0 ke tulang W1 (nama tulang atau fungsi bobot); ruas = banyak gelang"""
    Q = kurva([A(*p) for p in P], n); t = np.linspace(0, 1, n); R_ = r * (1 + (.16 * np.sign(np.sin(TAU * ruas * t)) if ruas else 0 * t)); f0, f1 = (w if callable(w) else tetap(w) for w in (W0, W1))
    def w(V): k = np.argmin(np.linalg.norm(V[:, None] - Q[None], axis=2), 1) / (n - 1); return campur(f0(V), f1(V), sst(k, a, b))
    return jaring(nama, pipa(Q, R_, n, 8, halus=False), w, warna, garis=garis, jalur=Q, gantung=True, **x)
def wadah_selang(p, o, r, W, warna): R = arah(nrm(A(*o))); jaring("wadah_selang", putar_jaring([(0, -.004), (r * 1.25, -.004), (r * 1.30, .002), (r * 1.10, .006), (r * 1.05, .012), (0, .012)], p, 14, R), W, warna, 45, garis=.0009)

# ================================================================= turbin dan pengeras suara
CEPAT_TURBIN = {}                                                          # klip -> putaran per detik; klip lain: Diam pelan, sisanya sedang
def putar_turbin(klip_, t, lama): n = max(1, round(CEPAT_TURBIN.get(klip_, .5 if klip_ in ("Diam", "Bicara", "Melambai") else 1.6) * lama)); return 360 * n * t / lama          # selalu putaran penuh supaya klip berulang tidak melompat
def turbin(p, o, r, W, ring="logam", dalam_="turbin_dalam", bilah="turbin_bilah", pusat="logam_tua", nama="turbin", n=9, dalamnya=.55, putar=None, garis=.0013):
    """turbin: cincin luar, corong gelap, bilah, hub. putar = nama tulang baru supaya bilahnya bisa berputar (ditambahkan pada tulang W)"""
    o = nrm(A(*o)); R = arah(o); h = r * dalamnya; jaring(nama, putar_jaring([(r * .80, -h), (r * 1.02, -h), (r * 1.08, -h * .3), (r * 1.08, .000), (r * 1.00, r * .13), (r * .88, r * .15), (r * .80, r * .06), (r * .78, -h * .8)], p, 30, R), W, ring, 45, garis=garis, lokal=(R, A(*p)), uk=(r, h)); jaring(nama + "_dalam", putar_jaring([(0, -h * .75), (r * .81, -h * .72), (r * .81, .0)], p, 22, R), W, dalam_, garis=0); w = W
    if putar: tulang(putar, W, p); TK.KAKU.add(putar); w = putar; TK.PUTAR[putar] = (o, putar_turbin)
    J = []
    for i in range(n): a = TAU * i / n; e = R @ A(cos(a), 0, sin(a)); t = nrm(np.cross(o, e)); J.append(helai([A(*p) + e * r * .20 - o * h * .28, A(*p) + e * r * .50 - o * h * .26 + t * r * .05, A(*p) + e * r * .78 - o * h * .30 + t * r * .12], [r * .10, r * .17, r * .20], [r * .030] * 3, lambda _, t=t: nrm(o * .82 + t * .57), 6, 5, .9))
    jaring(nama + "_bilah", gabung(*J), w, bilah, 60, garis=.0006); jaring(nama + "_hub", putar_jaring([(0, h * .10), (r * .16, h * .04), (r * .24, -h * .14), (r * .24, -h * .5), (0, -h * .5)], p, 14, R), w, pusat, 60, garis=.0008); return R
def pengeras(p, o, r, W, ring="logam", corong="corong", pusat="logam_tua", nama="pengeras", garis=.0011):
    """pengeras suara: cincin, corong cekung, kubah tengah"""
    o = nrm(A(*o)); R = arah(o); jaring(nama, putar_jaring([(r * .55, -r * .20), (r * 1.04, -r * .20), (r * 1.06, r * .06), (r * .98, r * .16), (r * .86, r * .16), (r * .82, r * .06)], p, 28, R), W, ring, 45, garis=garis); jaring(nama + "_corong", putar_jaring([(r * .86, r * .10), (r * .60, -r * .06), (r * .30, -r * .14), (0, -r * .15)][::-1], p, 24, R), W, corong, garis=0); jaring(nama + "_kubah", elip_jaring(A(*p) - o * r * .10, (r * .30, r * .20, r * .30), R, 7, 14), W, pusat, garis=.0007); return R

# ================================================================= cat
def ruas_lengan(P, r=.075):
    """untuk cat baju: [(nama, s dari bahu, sudut a (0 = luar, + = depan), jarak ke sumbu, termasuk lengan?)] kanan lalu kiri"""
    H = []
    for n, sd in SISI: q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); j = np.linalg.norm(q - s[:, None] * ARAH[n], axis=1); H.append((n, s, a, j, (j < r) & (s > -.012) & (sd * P[:, 0] > .098)))
    return H
def garis_cat(c, d, w, warna, tinta="#14161c", tepi=.0010, al=.85):
    """pita berwarna selebar 2w di sekitar d = 0 dengan garis tinta di kedua tepinya"""
    c = np.where((np.abs(d) < w)[:, None], rgb(warna), c); return lerp(c, rgb(tinta), al * g_(np.abs(d) - w, tepi))
def lipat_kain(c, f, gelap_=.72, terang_=1.18, a=.55): return lerp(lerp(c, c * gelap_, a * sst(f, .3, .9)), np.clip(c * terang_, 0, 1), a * .6 * sst(-f, .5, .95))
def cat_baja(w="#7d8087", goresan=.5, tepi=None, lebar_tepi=.0045, paku=None, gelap_=.44):
    """pelat baja kusam dengan kilau miring dan goresan halus; dipakai pada papan(..., uk=) atau benda lain"""
    W1 = rgb(w); f0 = cat_pelat(w, tepi, paku, lebar_tepi, gelap_)
    def kilau_(c, P): q = np.sin(P @ A(23, 41, 17) + .8 * np.sin(P @ A(31, -19, 27))); c = lerp(c, np.clip(W1 * 1.26, 0, 1), .45 * sst(q, .55, .95)); c = lerp(c, W1 * .80, .40 * sst(-q, .50, .95)); r = np.abs(np.sin(P @ A(180, 330, 90) + 3 * np.sin(P @ A(40, 22, 61)))); return lerp(c, W1 * .55, goresan * .5 * np.clip(1.4 - r / .035, 0, 1) * (np.sin(P @ A(67, 53, 81)) > .72))
    def f(P, N, b): c = f0(P, N, b) if b.get("uvp") is not None and isinstance(b.get("uk"), tuple) and len(b["uk"]) == 2 else np.tile(W1, (len(P), 1)) * (1 + .10 * N[:, 1])[:, None]; return kilau_(c, P)
    return f
