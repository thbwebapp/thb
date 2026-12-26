"""Jurnalis v3.2 (nyata): rambut belah rapi, kacamata, jas marun di atas kemeja putih berkerah terbuka, kartu PERS terjepit di saku dada, celana arang, sabuk cokelat, sepatu pantofel cokelat, jam tangan;
mikrofon genggam berbusa jingga dengan kubus penanda bergambar gelombang suara di tangan kanan, tangan kiri bebas memberi isyarat. Klip: Diam, Jalan, Melaporkan Berita, Mewawancarai, Lambai."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; import busana
o = Orang('Jurnalis', 1.73, 1, otot=.56, berat=.47, kulit='#a9744c', detail=wajah(447, 'oval'), seed=447, senyum=.35); rambut(o, 'belah', warna='#15100d', tebal=1.05); o.B = B = Busana(o); k = B.k; w = '#7b2c3a'
jam_tangan(o, 'kiri', '#3a2417', '#f4f1e6', u=1.945); cl = celana(o, '#30343d', lurus=.72, tenun=.08); bj = kemeja(o, '#f1efe8', lengan=1.86, saku_=(), lapis=[cl], buka=16., kancing_='#e6e2d6'); sabuk(o, warna='#4a2d1b', gesper='#c9b27a')
jas(o, w, y_hem=B.y_pinggul - .055 * k, lapis=[bj, cl], lengan=1.815, kancing_='#3a1a20', kasar=.84, n_kancing=2, yv=B.y_dada - .045 * k, kembang=.008, longgar=.016, saku_=False)
[saku(o, sg * .104 * k, B.y_pinggul + .080 * k, .118, .108, w, tutup=True, f=luar(o), bobot=B.bobot_rok, lancip=.0, nama='jas_saku', kasar=.84) for sg in (-1, 1)]
sepatu(o, 'pantofel', '#5b341d', sol='#20140c', kasar=.38); kacamata(o, 'kotak', '#232427'); f = luar(o, tempel=True)
# kartu pers terjepit di saku dada
im = Image.new('L', (420, 300), 0); d_ = ImageDraw.Draw(im); t_ = tulisan('PERS', 150); im.paste(t_, ((420 - t_.width) // 2, (300 - t_.height) // 2)); xk, yk, lw, th = .094 * k, B.y_dada + .012 * k, .066 * k, .094 * k; cp = cap(im, (1, 0, 0), (0, 1, 0), (xk - lw * .46, yk + th * .06, 0), (lw * .92, lw * .92 * 300 / 420)); ab = lambda i: np.column_stack([i['ab'], np.zeros(len(i['ab']))])
tempelan(o, poli_bulat([(xk - lw / 2, yk - th * .5), (xk + lw / 2, yk - th * .5), (xk + lw / 2, yk + th * .5), (xk - lw / 2, yk + th * .5)], .006 * k), '#fbfaf5', .0024, .32, motif=[(lambda P, i: -(i['ab'][:, 1] - yk - th * .02), '#1f5fa8'), (lambda P, i: (.5 - cp(ab(i), i)) * .0016 * k, '#ffffff'), (lambda P, i: np.hypot(i['ab'][:, 0] - xk + lw * .26, i['ab'][:, 1] - yk + th * .17) - lw * .085, '#a9744c'), (lambda P, i: np.maximum(np.hypot(i['ab'][:, 0] - xk + lw * .26, i['ab'][:, 1] - yk + th * .44) - lw * .19, -(i['ab'][:, 1] - yk + th * .43)), '#7b2c3a')] + [(lambda P, i, q=q: np.maximum(np.abs(i['ab'][:, 0] - xk - lw * .14) - lw * .24, np.abs(i['ab'][:, 1] - yk + th * q) - th * .018), '#7b858d') for q in (.14, .24, .34)], jahit=False, f=f, halus=30, angkat=.0035, kepadatan=2.6, nama='kartu_pers')
S, N = di_depan(o, [(xk, yk + th * .50)], f); benda_tempel(o, [balok((.017 * k, .024 * k, .006 * k), .0018 * k, 2), silin((-.0050 * k, .009 * k, .0035 * k), (.0050 * k, .009 * k, .0035 * k), .0036 * k, bevel=.0008 * k, sisi=14)], Bahan('penjepit', '#c3c8cd', .22, 1.), S[0] + (0, .002 * k, 0) + N[0] * .0062 * k, bingkai((0, 1, 0), N[0])); o.rakit()
g = rig_awal(o)
# ---------------------------------------------------------------- mikrofon genggam (tanpa merek)
KM = .135
def mikrofon():
    a = Alat('mikrofon', 'genggam', .0132, [kapsul((0, -.105, 0), (0, .045, 0), .0136)]); a.tambah(bubut([(0, -.142), (.0098, -.142), (.0112, -.138), (.0114, -.120), (.0122, -.095), (.0132, -.040), (.0142, .020), (.0152, .060), (.0156, .092)], 28, tajam=40), polos('#1d1f23', .46, .2, .06, .006, motif=[(lambda P, i: np.abs(P[:, 1] + .121) - .0022, '#b9bfc5', .22, 1.), (lambda P, i: np.maximum(np.abs(P[:, 1] - .036) - .0085, np.hypot(P[:, 0], (P[:, 2] + .0145)) - .0062), '#8d949b', .4, .6), (lambda P, i: np.hypot(P[:, 1] - .0190, np.hypot(P[:, 0], P[:, 2] + .0145)) - .0022, '#36d06a', .3)])); a.tambah(bubut([(.0156, .090), (.0176, .092), (.0182, .098), (.0176, .104), (.0160, .108), (.0150, .118), (0, .119)], 28, tajam=40), logam('#b9bfc5', .22))
    def gelombang(P, info):
        d = np.full(len(P), 9.)
        for p, q in ((0, 1), (2, 1)):
            s = np.abs(P[:, p if p else 2 - 2]) if False else P[:, 0 if p == 0 else 2]; m = np.abs(P[:, 2 if p == 0 else 0]) > .0190
            for x_, h_ in ((-.0116, .0042), (-.0058, .0082), (0, .0118), (.0058, .0072), (.0116, .0036)): e = np.maximum(np.abs(s - x_) - .0013, np.abs(P[:, 1] - .0735) - h_); d = np.minimum(d, np.where(m, e, 9.))
        return d
    a.tambah(balok((.0400, .0360, .0400), .0045, 3, c=(0, .0735, 0)), polos('#1d7f8c', .38, 0, .03, motif=[(gelombang, '#f6f4ec'), (lambda P, i: np.abs(np.abs(P[:, 1] - .0735) - .0160) - .0007, '#f6f4ec')]))
    M = Medan().tambah(elips((0, KM, 0), (.0275, .0315, .0275)), .0).tambah(silinder((0, .1075, 0), (0, KM, 0), .0190, .004), .006); a.tambah(dari_medan(M, .0042, 900), polos('#e07424', .97, 0, .10, .004, relief=lambda P: .0011 * derau(P / .0021, 5) + .0008 * derau(P / .0009, 8)), kepadatan=1.1); return a.jadi(448)
GR = pakai(g, 'kanan', 'mikrofon', mikrofon(), miring=.02); SG = g.genggaman('kiri', (.10, .18, .10), (.13, .22, .12), (.18, .28, .14), (.24, .34, .16), (.02, .08, .06), renggang=(.10, .02, -.05, -.13), oposisi=-.05); ST = g.genggaman('kiri', (.04, .10, .06), (.85, 1.05, .6), (.95, 1.15, .6), (1.0, 1.2, .6), (.45, .50, .45), oposisi=.45); m_ = mulut(g)
mk = lambda p, Y, tl=(.88, .10, -.30), jr=(.55, .35, .62), sk=(-.70, -1, -.15), **e: g.ik_alat('mikrofon', np.asarray(p, float) - satuan(Y) * KM, Y, telapak=tl, jari=jr, siku=sk, **e)
Kn = g.ik_alat('mikrofon', (-.165, -.150, .270), (.10, .93, .30), telapak=(.93, .05, .22), jari=(.30, -.05, .93), siku=(-.7, -1, -.35)); kl = dict(depan=.08, samping=.14, siku=.30, pronasi=.05)
P0 = dasar_klip(g, dict(jari=GR, tangan=Kn), dict(lengan=kl), ayun=.45)
BB = lambda x=0., y=0., z=0.: mk(m_ + (-.012 + x, -.062 + y, .070 + z), (.22, .90, -.12), tl=(.80, .18, -.42), jr=(.62, .50, .45))                                              # mikrofon di depan dagu
TK = lambda x, y, z, tl=(-.25, .85, .30), jr=(-.12, .18, 1.), jari=SG: dict(tangan_kiri=dict(di=(x, y, z), telapak=tl, jari=jr, siku=(.8, -1, -.35)), lengan_kiri=None, jari_kiri=jari)
def bicara(t, a, b, kuat=1.):
    """Bukaan rahang saat berbicara antara detik a dan b (suku kata tak seragam)."""
    e = float(ss((t - a) / .15) * ss((b - t) / .18)); return e * kuat * max(0., .040 + .034 * np.sin(TAU_ * 3.1 * t) + .026 * np.sin(TAU_ * 4.7 * t + 1.3) + .012 * np.sin(TAU_ * 1.3 * t))
TAU_ = 2 * np.pi
L = lambda kep=(.02, 0, 0), kiri=None, mic=(0, 0, 0), **e: g.pose(P0, tangan_kanan=BB(*mic), **{**dict(kepala=kep, dada=(.02, .02, 0), leher=(.02, 0, 0)), **(kiri or TK(.175, -.110, .330)), **e})
ks = [(0, P0), (1.0, L()), (1.8, L((-.01, .06, .03), TK(.215, -.060, .365, jr=(.10, .22, 1.)), dada=(.02, .05, 0))), (2.5, L((.05, .02, -.02), TK(.150, -.105, .350))), (3.3, L((0, -.08, .02), TK(.105, -.030, .385, (-.75, .25, .45), (-.10, .55, .85)), dada=(.02, -.03, 0))), (4.1, L((.04, 0, .03), TK(.200, -.090, .360))), (4.9, L((-.02, .07, -.02), TK(.235, -.045, .345, jr=(.16, .24, 1.)), dada=(.02, .05, 0))), (5.6, L((.06, 0, 0), TK(.170, -.110, .335))), (6.9, P0)]; f1 = g.jalur(ks)
g.klip('Melaporkan Berita', 6.9, lambda t: g.hidup(g.tambah(f1(t), rahang=(max(bicara(t, 1.15, 2.95), bicara(t, 3.15, 5.65)), 0, 0)), t, 6.9, .6))
# mewawancarai: bertanya, menyodorkan mikrofon ke lawan bicara di depan, mendengarkan sambil mengangguk, lalu bertanya lagi
SD = lambda x=0., y=0., z=0., kep=(.04, .06, .04), **e: g.pose(P0, tangan_kanan=mk((-.030 + x, .150 + y, .660 + z), (.10, .74, .66), tl=(.90, .25, -.10), jr=(.30, .20, .93), sk=(-.60, -1, -.20)), **{**dict(kepala=kep, badan=(.05, .03, 0), dada=(.04, .06, 0), leher=(.02, 0, 0), kaki_kiri=dict(di=(.108, None, .050))), **TK(.160, -.140, .300), **e})
ks = [(0, P0), (.95, L((0, .04, .03), TK(.185, -.080, .355))), (1.7, L((.05, .02, 0), TK(.170, -.105, .340))), (2.7, SD()), (3.1, SD(0, .004, 0, (.13, .06, .05))), (3.5, SD(kep=(.02, .07, .05))), (3.95, SD(0, .005, .004, (.12, .05, .05))), (4.4, SD(kep=(.03, .06, .02))), (5.4, L((.01, .03, -.02), TK(.205, -.070, .355))), (6.2, L((.05, 0, .02), TK(.175, -.105, .335))), (7.4, P0)]; f2 = g.jalur(ks)
g.klip('Mewawancarai', 7.4, lambda t: g.hidup(g.tambah(f2(t), rahang=(max(bicara(t, .95, 1.95), bicara(t, 5.25, 6.25)), 0, 0)), t, 7.4, .6))
g.lambai(2.6, sisi='kiri', dasar=P0)
rw = sorted([(round(r['tangan']), r['q'], [round(x) for x in r['sudut']]) for r in g.riwayat], key=lambda x: -x[0]); print('koreksi terbesar', rw[:6]); simpan(o, 'jurnalis', 'Jurnalis')
