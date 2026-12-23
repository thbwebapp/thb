"""Kuda Nil v2.0 (halus): kuda nil gempal berkulit ungu keabu-abuan dengan perut, pipi, dan telinga merah muda, kepala besar bermoncong lebar,
mulut yang bisa membuka sangat lebar (rongga mulut merah muda, lidah, taring dan gigi tumpul), mata dan lubang hidung menonjol di atas kepala,
telinga bulat kecil, kaki pendek berkuku empat, dan ekor pendek pipih. Seluruh tubuh = satu permukaan mulus; mata, hidung, bintik kumis, kuku,
dan bagian dalam mulut dicat. Pose ikat dibuat dengan mulut terbuka supaya kedua rahang terpisah rapi; semua klip menutupnya kembali.
Tulang: akar, pinggul, badan, leher, kepala, rahang, telinga_kanan/kiri, ekor, ekor2, paha_/betis_/kaki_ x (depan|belakang) x (kanan|kiri).
Klip: Diam (bernapas, telinga mengibas), Jalan, Menguap (kepala terangkat, mulut membuka lebar), Merumput (kepala turun, mengunyah).
Untuk game: tulang rahang rx = -0.70 rad berarti mulut tertutup, +0.45 berarti membuka penuh.
python3 kuda_nil.py <folder_keluaran>"""
import sys, os
_d = os.path.dirname(os.path.abspath(__file__))
for _p in ('/home/claude/thb/3Dmodel/kode-sumber/halus', os.path.join(_d, '..')):
    sys.path.insert(0, _p)
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from halus import *
from hewan_halus import *
from bentuk_putar import Bubut

BAHAN = {'kulit': mat('#8d7c93', .6), 'perut': mat('#d8a9a4', .65), 'lipat': mat('#77677e', .7), 'kuku': mat('#efe2cc', .5),
         'mata': mat('#15110f', .22), 'kilau': mat('#ffffff', .3), 'hidung': mat('#4b3c4c', .6), 'mulut': mat('#e58a8f', .55),
         'dalam': mat('#b9545f', .6), 'lidah': mat('#d9636f', .5), 'gigi': mat('#faf3df', .4)}
def V(*a): return np.array(a, float)

class ModelHemat(Model):
    """Model yang hemat segitiga: pemecahan batas cat sekali untuk seluruh tubuh, tambahan hanya di area penting (mis. wajah),
    lalu titik-titik yang nyaris berimpit di batas warna disatukan (tanpa celah, garis cat tetap tajam)."""
    area = (); batas = 1.6; rapat = 3e-4; bulat = ()
    def mesh(s, res=.008, segitiga=20000, chunk=400000):
        s._lvl = 0; V, F, N, lab = super().mesh(res, segitiga, chunk)
        return V, F, N, lab
    def _perhalus_batas(s, V, F, N, res=.008):
        s._lvl += 1; C = V[F].mean(1); L = np.max([np.linalg.norm(V[F[:, i]] - V[F[:, (i + 1) % 3]], axis=1) for i in range(3)], 0)
        near = np.zeros(len(F), bool); vf = V[F].reshape(-1, 3)
        for c_ in s.cat_list:
            dc = c_['b'].d(C); dv = c_['b'].d(vf).reshape(-1, 3)
            near |= ((dv < 0) != (dc < 0)[:, None]).any(1) | ((np.abs(dc) < L * .3) & (s._lvl > 1))
        dekat = np.zeros(len(F), bool)
        for pc, pr, f in s.area: dekat |= (np.linalg.norm(C - pc, axis=1) < pr) & (L > res * f)
        near &= (L > res * s.batas) if s._lvl == 1 else dekat
        for pc, pr, f in s.bulat: near |= (np.linalg.norm(C - pc, axis=1) < pr) & (L > res * f)      # bentuk kecil: dibagi rata supaya bulat
        return s._pecah(V, F, N, near)
    def _potong_warna(s, V, F, N):
        V, F, N = super()._potong_warna(V, F, N)
        pr = cKDTree(V).query_pairs(s.rapat, output_type='ndarray')
        if len(pr):
            g = sparse.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V), len(V)))
            _, k = connected_components(g, directed=False); _, wakil = np.unique(k, return_index=True); F = wakil[k][F]
        F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
        pakai = np.unique(F); peta = -np.ones(len(V), int); peta[pakai] = np.arange(len(pakai))
        return V[pakai], peta[F], N[pakai]


BUKA = .70                                       # sudut mulut pada pose ikat (rad)
H = V(0, .93, 1.14)                              # engsel rahang
Rb = rotx(BUKA)
def buka(p): return H + Rb @ (np.asarray(p, float) - H)      # titik pada pose tertutup -> pose ikat (terbuka)

def buat():
    m = ModelHemat('Kuda Nil', BAHAN)
    m.tulang('akar', None, (0, 0, 0)); m.tulang('pinggul', 'akar', (0, .90, -.50)); m.tulang('badan', 'pinggul', (0, .90, .25))
    m.tulang('leher', 'badan', (0, .98, .72)); m.tulang('kepala', 'leher', (0, 1.02, 1.04)); m.tulang('rahang', 'kepala', H)
    for sn, s in SISI.items(): m.tulang('telinga_' + sn, 'kepala', (s * .215, 1.30, 1.00))
    m.tulang('ekor', 'pinggul', (0, 1.02, -1.02)); m.tulang('ekor2', 'ekor', (0, .84, -1.13))
    # ---- badan tong
    m.tambah(elips((0, .88, .30), (.52, .49, .62)), 'badan', 'kulit', k=.14, lentur=.26)
    m.tambah(elips((0, .84, -.12), (.60, .53, .78)), 'badan', 'kulit', k=.16, lentur=.3)
    m.tambah(elips((0, .88, -.58), (.52, .48, .50)), 'pinggul', 'kulit', k=.16, lentur=.26)
    m.tambah(kapsul((0, .98, .62), (0, 1.00, 1.00), .42, .335), 'leher', 'kulit', k=.12, lentur=.24)
    # ---- kepala besar, moncong lebar
    m.tambah(elips((0, 1.06, 1.12), (.30, .285, .30)), 'kepala', 'kulit', k=.08, lentur=.14)
    m.tambah(kotak((0, 1.035, 1.45), (.46, .31, .66), .15), 'kepala', 'kulit', k=.08, lentur=.08)
    m.tambah(kotak((0, 1.015, 1.68), (.62, .29, .40), .135), 'kepala', 'kulit', k=.07, lentur=.06)
    for s in (-1, 1):
        m.tambah(elips((s * .20, 1.005, 1.17), (.13, .19, .19)), 'kepala', 'kulit', k=.06, lentur=.08)        # pipi
        m.tambah(kapsul((s * .205, .915, 1.22), (s * .245, .905, 1.66), .078, .082), 'kepala', 'kulit', k=.06, lentur=.06)   # bibir samping
        m.tambah(elips((s * .185, 1.285, 1.22), (.075, .075, .085)), 'kepala', 'kulit', k=.05, lentur=.05)    # tonjolan mata
        m.tambah(elips((s * .150, 1.150, 1.765), (.082, .060, .085)), 'kepala', 'kulit', k=.06, lentur=.05)   # tonjolan hidung
    # ---- rahang bawah (dibentuk pada pose tertutup, lalu diputar membuka)
    m.tambah(kotak(buka((0, .800, 1.40)), (.42, .185, .62), .088, Rb), 'rahang', 'kulit', k=.06, lentur=.07)
    m.tambah(elips(buka((0, .812, 1.615)), (.268, .102, .245), Rb), 'rahang', 'kulit', k=.05, lentur=.06)
    m.tambah(elips(buka((0, .892, 1.50)), (.115, .040, .24), Rb), 'rahang', 'lidah', k=.012, lentur=.05, prioritas=.004)
    m.kurang(elips((0, .868, 1.56), (.185, .062, .255)), k=.03)                                            # langit-langit mulut
    # ---- telinga, ekor
    for sn, s in SISI.items():
        R = rotz(-s * .55) @ rotx(-.15)
        m.tambah(kapsul((s * .19, 1.26, 1.0), (s * .235, 1.335, .995), .036, .034), 'telinga_' + sn, 'kulit', k=.03, lentur=.05)
        m.tambah(elips((s * .262, 1.385, 1.0), (.058, .072, .034), R), 'telinga_' + sn, 'kulit', k=.03, lentur=.05)
        m.cat(elips((s * .268, 1.388, 1.035), (.036, .050, .026), R), 'perut')
    m.tambah(kapsul((0, 1.03, -1.00), (0, .84, -1.13), .058, .038), 'ekor', 'kulit', k=.08, lentur=.09)
    m.tambah(elips((0, .755, -1.150), (.052, .125, .026), rotx(.12)), 'ekor2', 'lipat', k=.03, lentur=.06)
    # ---- kaki pendek
    for sn, s in SISI.items():
        kaki_hewan(m, 'depan', sn, [(s * .32, .78, .50), (s * .32, .46, .52), (s * .32, .215, .50), (s * .32, 0, .52)], [.225, .185, .150, .150], 'badan', 'kulit', 'kulit', (.155, .085, .165), k_lebur=.07)
        kaki_hewan(m, 'belakang', sn, [(s * .33, .80, -.62), (s * .33, .48, -.56), (s * .33, .235, -.65), (s * .33, 0, -.63)], [.25, .195, .150, .150], 'pinggul', 'kulit', 'kulit', (.155, .085, .165), k_lebur=.07)
        for zc in (.52, -.63):                    # empat kuku tiap kaki (cat)
            for a in (-.82, -.28, .28, .82):
                m.cat(elips((s * .32 + .160 * np.sin(a) + (s * .01 if zc < 0 else 0), .040, zc + .021 + .172 * np.cos(a)), (.034, .036, .05), roty(a)), 'kuku')
    m.kurang(kotak((0, -.2, 0), (6, .4, 6), .001), k=.012)
    # ---- cat: perut, moncong, dalam mulut
    kk = [t['b'] for t in m.tambah_list if t['tulang'].startswith(('paha', 'betis', 'kaki'))]; bd = [t['b'] for t in m.tambah_list[:3]]
    def perut(P):                               # perut merah muda, batas mengikuti badan (kaki tetap ungu)
        a = (np.sqrt((P[:, 0] / .40) ** 2 + ((P[:, 2] + .14) / .70) ** 2) - 1) * .4
        return np.maximum.reduce([a, P[:, 1] - .66, np.min([b.d(P) for b in bd], 0) - np.min([b.d(P) for b in kk], 0) + .012])
    m.cat(daerah(perut, (-.6, .2, -1.1), (.6, .68, 1.0)), 'perut')
    def lokal(P): return (P - H) @ Rb + H          # pose ikat -> koordinat rahang tertutup
    def moncong_atas(P):                            # bibir atas merah muda (tepi bergelombang lembut)
        return np.maximum.reduce([P[:, 1] - .955 + .02 * np.cos(P[:, 0] * 14), 1.50 - P[:, 2] - .10 * np.cos(P[:, 0] * 3), .82 - P[:, 1]])
    m.cat(daerah(moncong_atas, (-.5, .8, 1.3), (.5, 1.0, 2.0)), 'perut')
    def bibir_bawah(P):
        q = lokal(P); return np.maximum.reduce([.60 - q[:, 1], 1.36 + .6 * (.82 - q[:, 1]) - q[:, 2] - .05 * np.cos(q[:, 0] * 7), q[:, 1] - .93, P[:, 1] - .84])
    m.cat(daerah(bibir_bawah, (-.5, .1, 1.0), (.5, .86, 2.0)), 'perut')
    def rongga_atas(P):
        r = np.maximum(np.abs(P[:, 0]) - .205, P[:, 2] - 1.80); b = np.hypot(np.maximum(np.abs(P[:, 0]) - .125, 0), np.maximum(P[:, 2] - 1.72, 0)) - .08
        return np.maximum.reduce([b, P[:, 1] - .955, .84 - P[:, 1], 1.10 - P[:, 2], -((P - H) @ Rb)[:, 1] * 0 - 1 + 0 * r])
    m.cat(daerah(rongga_atas, (-.3, .8, 1.05), (.3, .96, 1.9)), 'mulut')
    def rongga_bawah(P):
        q = lokal(P); b = np.hypot(np.maximum(np.abs(q[:, 0]) - .105, 0), np.maximum(q[:, 2] - 1.68, 0)) - .08
        return np.maximum.reduce([b, .868 - q[:, 1], q[:, 1] - 1.0, P[:, 1] - .90, 1.12 - q[:, 2]])
    m.cat(daerah(rongga_bawah, (-.3, .2, 1.0), (.3, .92, 1.9)), 'mulut')
    m.cat(daerah(lambda P: np.maximum.reduce([np.linalg.norm((P - H - V(0, -.075, .10)) / V(1.25, 1, 1), axis=1) - .135, np.abs(P[:, 0]) - .15]), H - .4, H + .4), 'dalam')
    m.cat(elips(buka((0, .905, 1.50)), (.108, .060, .232), Rb), 'lidah')
    # ---- cat: mata, hidung, bintik kumis, lipatan leher
    for s in (-1, 1):
        n = V(s * .80, .12, .58); n /= np.linalg.norm(n); e = V(s * .185, 1.285, 1.22) + n * .078; Re = sumbu(n, (0, 1, 0))
        m.cat(elips(e, (.047, .05, .047), Re), 'perut'); m.cat(elips(e, (.0345, .055, .0385), Re), 'mata')
        m.cat(elips(e + V(s * -.004, .0135, .010), (.0115, .06, .0115), Re), 'kilau')
        m.cat(elips((s * .155, 1.188, 1.815), (.026, .035, .036), rotx(-.55)), 'hidung')
        for x, y in ((.255, 1.045), (.285, 1.0), (.225, .995)):
            m.cat(elips((s * x, y, 1.85), (.0135, .0135, .09)), 'lipat')
    def lipat(z0, y0):                          # lipatan kulit leher: garis lengkung meruncing di ujung
        return daerah(lambda P: np.abs(P[:, 2] - z0 + .30 * P[:, 0] ** 2 - .16 * (P[:, 1] - 1.0)) - .0105 * np.sqrt(np.clip((P[:, 1] - y0) * 6, 0, 1)) + np.where(P[:, 1] < y0, .01, 0), (-.6, y0 - .1, z0 - .3), (.6, 1.6, z0 + .3))
    m.cat(lipat(.90, 1.02), 'lipat'); m.cat(lipat(.76, 1.10), 'lipat')
    m.perhalus = 3; m.bulat = [(V(s * .25, 1.36, 1.0), .11, 1.9) for s in (-1, 1)] + [(V(0, .80, -1.14), .16, 2.6)]
    m.area = [(V(s * .27, 1.01, 1.80), .10, .7) for s in (-1, 1)] + [(V(0, 1.25, .84), .42, 1.1), (V(0, 1.1, 1.45), .55, 1.3), (V(.2, 1.3, 1.25), .13, .7), (V(-.2, 1.3, 1.25), .13, .7)]
    # ---- gigi (kaku): taring dan gigi seri tumpul pada rahang bawah, gigi kecil pada rahang atas
    def gigi(p, d, r, L):
        pr = [(0., 0., 'gigi'), (r * .9, 0.001, 'gigi'), (r, L * .15, 'gigi'), (r * .94, L * .45, 'gigi')] + [(r * .82 * np.cos(a) ** .8 if a < 1.5 else 0., L * (.62 + .38 * np.sin(a)), 'gigi') for a in np.linspace(.12, np.pi / 2, 7)]
        return Bubut(BAHAN, pr, c=p, sumbu=d, sisi=18)
    for s in (-1, 1):
        m.pasang(gigi(buka((s * .165, .862, 1.690)), Rb @ V(s * .06, 1, .0), .030, .125), 'rahang')
        m.pasang(gigi(buka((s * .056, .866, 1.755)), Rb @ V(s * .03, 1, .18), .021, .080), 'rahang')
        m.pasang(gigi(V(s * .165, .905, 1.66), V(s * .02, -1, .0), .025, .085), 'kepala')
        m.pasang(gigi(V(s * .060, .905, 1.715), V(s * .03, -1, .0), .019, .062), 'kepala')
    return m

KAKI = ['kaki_depan_kanan', 'kaki_depan_kiri', 'kaki_belakang_kanan', 'kaki_belakang_kiri']
TUTUP = {'rahang': (-BUKA - .045, 0, 0)}
def kibas(t, D, t0, n=2, L=1.0):                   # kibasan telinga cepat tetapi lembut (dalam loop)
    u = (t - t0) / L; return float(np.sin(2 * np.pi * n * u) * ss(u / .3) * ss((1 - u) / .3)) if 0 < u < 1 else 0.
def p_diam(t, D=4.0):
    kr = .30 * kibas(t, D, 1.0) + .05 * gel(t, D); kl = .30 * kibas(t, D, 2.5) + .05 * gel(t, D, 1, 1.)
    return {'badan': (.010 * gel(t, D), 0, 0), 'pinggul': (0, 0, .006 * gel(t, D, 1, .6)), 'leher': (.018 * gel(t, D, 1, .4), .03 * gel(t, D, 1, 1.), 0),
            'kepala': (.022 * gel(t, D, 1, .8), .05 * gel(t, D, 1, 1.5), .014 * gel(t, D, 1, .9)), 'rahang': (.018 + .018 * gel(t, D, 2, -1.57), 0, 0),
            'ekor': (.03 * gel(t, D, 2), 0, .16 * gel(t, D, 2)), 'ekor2': (.05 * gel(t, D, 2, .8), 0, .24 * gel(t, D, 2, -.8)),
            'telinga_kanan': (.3 * kr, 0, kr), 'telinga_kiri': (.3 * kl, 0, -kl)}
def diam(t): return gabung(p_diam(t), TUTUP)
def jalan(t, D=2.0):
    o = pose_jalan4(t, D, ['depan_kanan', 'depan_kiri', 'belakang_kanan', 'belakang_kiri'], .23, 'langkah', .95)
    ext = {'badan': (.010 * gel(t, D, 2), 0, .028 * gel(t, D)), 'pinggul': (0, .03 * gel(t, D), .018 * gel(t, D, 1, .5)), 'leher': (.035 * gel(t, D, 2, 1), .035 * gel(t, D), 0),
           'kepala': (-.03 * gel(t, D, 2, .5), .03 * gel(t, D, 1, .5), 0), 'rahang': (.02 + .014 * gel(t, D, 2, .2), 0, 0),
           'ekor': (.04, 0, .2 * gel(t, D)), 'ekor2': (.04, 0, .26 * gel(t, D, 1, -.7)), 'telinga_kanan': (.05 * gel(t, D, 2), 0, .08 * gel(t, D, 2, .4)), 'telinga_kiri': (.05 * gel(t, D, 2, .5), 0, -.08 * gel(t, D, 2, 1.1))}
    return gabung(o, ext, TUTUP)
def menguap(t, D=5.6):
    b = kunci(t, [(0, 0), (.7, .04), (1.9, 1.0), (2.5, 1.08), (3.1, 1.02), (4.1, .10), (4.6, 0), (D, 0)]); k = kunci(t, [(0, 0), (.6, -.25), (1.9, 1.), (3.1, 1.), (4.4, -.08), (D, 0)])
    g = .02 * np.sin(2 * np.pi * 1.6 * t) * ss((t - 1.8) / .4) * ss((3.4 - t) / .4)
    add = {'badan': (-.035 * k, 0, 0), 'leher': (-.16 * k, 0, 0), 'kepala': (-.30 * k + g, 0, .05 * k), 'rahang': (1.10 * b + g, 0, 0),
           'telinga_kanan': (-.12 * k, 0, .28 * k), 'telinga_kiri': (-.12 * k, 0, -.28 * k), 'ekor': (-.12 * k, 0, 0)}
    return gabung(p_diam(t * 4. / D), TUTUP, add)
def merumput(t, D=6.0):
    e = amplop(t, D, 1.5, 1.4); w = ss((t - 1.5) / .4) * ss((D - 1.5 - t) / .4)
    kunyah = .12 * (.5 - .5 * np.cos(2 * np.pi * (t - 1.5) / .6)) * w
    add = {'badan': (.08 * e, 0, 0), 'leher': (.56 * e + .03 * np.sin(2 * np.pi * (t - 1.5) / 1.5) * w, 0, 0), 'kepala': (.56 * e, .08 * np.sin(2 * np.pi * (t - 1.5) / 3.0) * w, 0), 'rahang': (kunyah, 0, 0),
           'telinga_kanan': (.1 * e, 0, .10 * e), 'telinga_kiri': (.1 * e, 0, -.10 * e)}
    return gabung(p_diam(t * 4. / D), TUTUP, add)

def klip():
    return [('Diam', 4.0, diam, True), ('Jalan', 2.0, jalan, True), ('Menguap', 5.6, menguap, False), ('Merumput', 6.0, merumput, False)]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    m = buat()
    print(tulis_glb(os.path.join(out, 'kuda_nil.glb'), m, klip(), res=.011, segitiga=13000, ground=(KAKI, m.bind[KAKI[0]][1, 3]),
                    info={'nama': 'Kuda Nil', 'versi': '2.0', 'kategori': 'hewan'}))
