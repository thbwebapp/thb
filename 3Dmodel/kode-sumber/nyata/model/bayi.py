"""Bayi v3.0 (nyata): kaus kuning lengan pendek, celana kodok biru muda bertali (menutup popok), rambut tipis, tanpa alas kaki. Klip: Duduk, Merangkak, Lambai, Berdiri."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; import busana
o = Orang('Bayi', .76, .5, usia=.02, otot=.5, berat=.60, kulit='#cf9d78', detail={'eyes/l-eye-scale-incr': .35, 'cheek/l-cheek-volume-incr': .5}, seed=71, senyum=.12, sol=0., alis_tebal=.45, bibir='#c07a70', rambut='#2a1a13'); o.B = B = Busana(o); k = B.k
rambut(o, 'cepak', tebal=.55, naik=.35); yk = B.pk['kiri'][1][1]; cl = celana(o, '#8fbfdf', y_hem=yk - .10 * k, lurus=.8, ujung=.074, longgar=.022, tebal=.017, saku=False, resleting=False, y_atas=B.y_pinggang + .03 * k)
atasan(o, '#f2c53a', lengan=.72, leher=('bulat', .004), lapis=[], y_hem=B.y_pinggang - .03 * k, masuk=True, ujung_lengan=.012, tebal=.008); f = luar(o); yp = B.y_pinggang + .03 * k; tempelan(o, poli_bulat([(-.075 * k, yp - .02 * k), (.075 * k, yp - .02 * k), (.062 * k, B.y_dada + .055 * k), (-.062 * k, B.y_dada + .055 * k)], .018 * k), '#8fbfdf', .005, f=f, motif=[(lambda P, i: (np.hypot(i['ab'][:, 0], i['ab'][:, 1] - (yp + B.y_dada + .03 * k) / 2) - .030 * k - .006 * k * np.cos(5 * np.arctan2(i['ab'][:, 0], i['ab'][:, 1] - (yp + B.y_dada + .03 * k) / 2))), '#f6f2e6')], nama='dada_kodok')
zn = o.J['joint-neck'][2]
ft_ = luar(o, tempel=True); bw = kain('#8fbfdf', .88, (), (), .05, k)
for sg in (-1, 1): lilit(o, busana.muka(o, ft_, [(sg * .050 * k, B.y_dada + .040 * k), (sg * .062 * k, B.y_dada + .085 * k)]) + [(sg * .080 * k, B.y_bahu + .030 * k, zn + .060 * k), (sg * .088 * k, B.y_bahu + .055 * k, zn - .01 * k), (sg * .074 * k, B.y_bahu - .01 * k, zn - .10 * k)] + busana.muka(o, ft_, [(sg * .056 * k, yp + .045 * k), (sg * .048 * k, yp - .015 * k)], (0, 0, -1)), .026, bw, 'tali_kodok', f=ft_, angkat=.0016, tebal=.0036, tutup=False, pusat_z=zn - .01 * k, bayang=False, tepat=True)
kancing(o, [(-.050 * k, B.y_dada + .040 * k), (.050 * k, B.y_dada + .040 * k)], r=.011, warna='#f6f2e6', tinggi=.004); o.rakit(1024, 768)
g = rig_awal(o); s_ = lambda q, a, b: g.genggaman(q, *[(a, b, b * .5)] * 4, ibu=(.15, .2, .2), oposisi=.3); jr = dict(jari_kanan=s_('kanan', .35, .5), jari_kiri=s_('kiri', .4, .55)); h = g.r.pos['pinggul'][1] / g.k; ps = .150
DD = dict(geser=(0, ps - h, 0), pinggul=(-.06, 0, 0), badan=(.14, 0, 0), dada=(.10, 0, 0), kepala=(-.04, 0, 0), tungkai_kanan=dict(depan=1.42, samping=.42, putar=.75, lutut=.85, kaki=.1), tungkai_kiri=dict(depan=1.42, samping=.42, putar=.75, lutut=.80, kaki=.1), lengan_kanan=dict(depan=.62, samping=.22, siku=.55, pronasi=.8), lengan_kiri=dict(depan=.62, samping=.22, siku=.50, pronasi=.8), **jr)
def lantai(P, t0=.004):
    """Letakkan titik kulit/pakaian terendah di lantai."""
    W = g.r.fk(P['R'], P['T']); y = min((np.einsum('ij,nj->ni', W[n][:3, :3], X - g.r.pos[n]) + W[n][:3, 3])[:, 1].min() for n, X in TT.items()); return y
bd_ = np.zeros(len(o.V), bool); bd_[np.unique(o.d['F'][o.d['G'] == 0])] = True; TT = {n: o.V[bd_ & (o.Wb[:, g.r.idx[n]] > .6)] for n in g.r.nama if (bd_ & (o.Wb[:, g.r.idx[n]] > .6)).sum() > 5}
def di_lantai(P, tebal=.012): y = lantai(P); P = dict(P); P['T'] = dict(P['T']); P['T']['pinggul'] = P['T']['pinggul'] + (0, tebal - y, 0); return P
D0 = g.pose(**DD); A = di_lantai(D0); D1 = di_lantai(g.pose(DD and D0, badan=(.10, .06, .05), dada=(.08, .08, .03), kepala=(-.08, .22, .06), lengan_kanan=dict(depan=.95, samping=.25, siku=.9, pronasi=.6))); D2 = di_lantai(g.pose(D0, badan=(.16, -.05, -.05), kepala=(.10, -.18, -.05), lengan_kiri=dict(depan=.95, samping=.25, siku=.85, pronasi=.6)))
f1 = g.jalur([(0, A), (1.2, D1), (2.0, A), (3.1, D2), (4., A)], 4.); g.klip('Duduk', 4., lambda t: g.hidup(f1(t), t, 4., .8), True, tapak=False)
def rangkak(t, dy=0.):
    u = t / 1.4; w = 2 * np.pi * u; e = dict(geser=(0, .255 / .76 * 1.7 * .76 - h + .012 * np.cos(2 * w) + dy, 0), pinggul=(1.36, .10 * np.cos(w), .06 * np.sin(w)), badan=(-.02, -.06 * np.cos(w), 0), dada=(-.10, -.08 * np.cos(w), 0), leher=(-.45, 0, 0), kepala=(-.62, .06 * np.sin(w), 0), jari_kanan=s_('kanan', .02, .06), jari_kiri=s_('kiri', .02, .06))
    for q, ph, sg in (('kanan', 0., -1), ('kiri', .5, 1)):
        c = np.cos(w + 2 * np.pi * ph); n = max(0., -np.sin(w + 2 * np.pi * ph)); e['tungkai_' + q] = dict(depan=1.34 + .34 * c, samping=.10, putar=-.05, lutut=1.62 + .30 * n - .12 * c, kaki=-1.0, jari=.2); c2 = -c; n2 = max(0., np.sin(w + 2 * np.pi * ph)); e['tangan_' + q] = dict(ruang='dunia', di=(sg * .165, .030 + .09 * n2, .60 + .17 * c2), telapak=(0, -1, .05), jari=(sg * -.05, .02, 1), siku=(sg * .5, .2, -1), longgar=dict(punggung=95, ibu=25, kelingking=30, bawah=110))
    return g.pose(**e)
def merangkak(t):
    P = rangkak(t); W = g.r.fk(P['R'], P['T']); y = min((np.einsum('ij,nj->ni', W[n][:3, :3], TT[n] - g.r.pos[n]) + W[n][:3, 3])[:, 1].min() for n in TT if n.startswith(('betis', 'kaki'))); return rangkak(t, (.010 - y) / g.k)
g.klip('Merangkak', 1.4, merangkak, True, tapak=False)
g.lambai(2.6, dasar=D0, badan=g.pose(D0, badan=(.08, 0, .02), dada=(.05, 0, .0), kepala=(-.10, .04, .03)), olah=di_lantai, tapak=False, ayun=.34)
def berdiri(t):
    w = 2 * np.pi * t / 3.; b = .5 - .5 * np.cos(2 * w); return g.hidup(g.pose(geser=(.012 * np.sin(w), -.022 - .030 * b, -.010), pinggul=(.10, 0, .05 * np.sin(w)), badan=(.03, 0, -.05 * np.sin(w)), dada=(.0, 0, -.04 * np.sin(w)), kepala=(-.06, .10 * np.sin(w), .04 * np.sin(w)), kaki_kanan=dict(di=(-.115, 0., 0), ujung=(-.28, 0, 1)), kaki_kiri=dict(di=(.115, 0., .02), ujung=(.28, 0, 1)), lengan_kanan=dict(depan=.45 + .15 * np.sin(w), samping=1.0, putar=-.3, siku=.55, pronasi=.8), lengan_kiri=dict(depan=.45 - .15 * np.sin(w), samping=1.0, putar=-.3, siku=.55, pronasi=.8), **jr), t, 3., .8)
g.klip('Berdiri', 3., berdiri, True); simpan(o, 'bayi', 'Bayi')
