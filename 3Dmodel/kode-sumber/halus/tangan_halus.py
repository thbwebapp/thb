"""tangan_halus.py v2.1 - tangan menggenggam dan IK lengan dengan BATAS PERGELANGAN untuk model orang halus.py.

Pakai (setelah tubuh(), sebelum bagian lain ditempel):
    from tangan_halus import *
    GN = {'kanan': genggam(m, c, 'kanan', R_BOTOL), 'kiri': genggam(m, c, 'kiri', R_GELAS)}   # jari melingkari benda; sumbu benda = GN[..]['zf'] lewat GN[..]['C']
    ik, W_dari = siapkan_ik(m, c)
    pose.update(ik('kanan', pose, [titik], [sasaran_dunia], [(GN['kanan']['zf'], arah_dunia, bobot)], x0))
Aturan: pergelangan tidak pernah melewati BATAS di bawah. Bila sasaran tidak tercapai, ubah letak atau arah alatnya (dekatkan ke garis lengan bawah),
jangan longgarkan batasnya. Periksa hasil akhirnya dengan ../nyata/cek_tangan.py."""
import numpy as np
from scipy.optimize import least_squares
from halus import *
from manusia_halus import SISI

# batas pergelangan (rad): ke telapak, ke punggung tangan, ke sisi ibu jari, ke sisi kelingking, puntir tangan, puntir lengan bawah
BATAS = dict(telapak=.55, punggung=.62, ibu=.20, kelingking=.40, puntir=.15, pronasi=1.22)

def genggam(m, c, sn, Rc, bh='kulit', tebal=1.):
    """Ganti tangan datar dengan tangan yang jarinya melingkari silinder berjari-jari Rc (sumbu = arah ibu jari zf).
    Keluaran: C titik tengah genggaman, n arah telapak, d2 arah jari, zf arah ibu jari (semua pada pose ikat)."""
    k = c['k']; s = SISI[sn]; sh, el, wr, d, d2 = c['arah_lengan'][sn]; n = np.array([-s * np.cos(c['sudut_a']), -np.sin(c['sudut_a']), 0.]); zf = np.cross(n, d2); zf *= np.sign(zf[2]); nm = 'tangan_' + sn
    rk = m.tambah_list[m.rok['prim']] if hasattr(m, 'rok') else None; m.tambah_list[:] = [t for t in m.tambah_list if t['tulang'] != nm]
    if rk is not None: m.rok['prim'] = next(i for i, t in enumerate(m.tambah_list) if t is rk)
    pc = wr + d2 * .062 * k; R = np.stack([n, d2, zf], 1); C_ = pc + n * (.0165 * k * tebal + Rc) + d2 * .012 * k
    m.tambah(kapsul(wr - d2 * .012 * k, wr + d2 * .030 * k, .031 * k * tebal), nm, bh, k=.02, lentur=.03); m.tambah(elips(pc, np.array([.0205 * tebal, .044, .040]) * k, R), nm, bh, k=.018, lentur=.03)
    def lingkar(b, z, r): return C_ + (Rc + r * .80) * (-n * np.cos(b) + d2 * np.sin(b)) + zf * z
    for j, z in enumerate((-.0285, -.0095, .0095, .0285)):
        r = (.0088 if j == 0 else .0098) * k * tebal; q = [lingkar(b, z * k * (1 + (tebal - 1) * .7) + .004 * k * np.sin(b), r) for b in np.radians(np.linspace(22, (150, 165, 168, 160)[j], 6))]; m.tambah(tabung_jalur(q, r), nm, bh, k=.0045, lentur=.02)
    r = .0112 * k * tebal; q = [pc - d2 * .020 * k + zf * .026 * k] + [lingkar(np.radians(b), (.0300 + e) * k, r) for b, e in ((-38, .004), (-75, .008), (-112, .010))]; m.tambah(tabung_jalur(q, r), nm, bh, k=.010, lentur=.02)
    return dict(C=C_, n=n, d2=d2, zf=zf)

def siapkan_ik(m, c):
    """Mengembalikan (ik, W_dari). ik(sisi, pose_dasar, titik, target, ori, x0): titik = daftar titik pada pose ikat, target = posisi dunia,
    ori = [(vektor pose ikat, vektor dunia, bobot)]. Pergelangan dibatasi BATAS dan ditarik ke posisi lurus; siku dijaga di luar badan."""
    k = c['k']; W0 = m.W0(); iW0 = {n: np.linalg.inv(W0[n]) for n in m.names}; b = BATAS
    def arm(sn, x): return {'lengan_atas_' + sn: (x[0], x[1], x[2]), 'lengan_bawah_' + sn: (x[3], x[4], 0.), 'tangan_' + sn: (x[5], x[6], x[7])}
    def W_dari(pose): return m.fk(gabung(pose, kerangka=c['kerangka']))
    def ik(sn, dasar, titik, target, ori, x0, w_ori=.35, reg=.03, lurus=.22, cetak=True):
        s = SISI[sn]; nm = 'tangan_' + sn; x0 = np.asarray(x0, float); z = sorted((-s * -b['punggung'], -s * b['telapak'])); a = sorted((s * -.75, s * 2.3))
        LB = np.array([-2.9, -1.1, a[0], -2.35, -b['pronasi'], -b['ibu'], -b['puntir'], z[0]]); UB = np.array([.9, 1.1, a[1], -.04, b['pronasi'], b['kelingking'], b['puntir'], z[1]])
        def res(x):
            p = dict(dasar); p.update(arm(sn, x)); W = W_dari(p); M = W[nm] @ iW0[nm]; R, t = M[:3, :3], M[:3, 3]; e = W['lengan_bawah_' + sn][:3, 3]
            r = [12 * (R @ np.asarray(q) + t - v) for q, v in zip(titik, target)] + [w_ori * w * (R @ q - v) for q, v, w in ori] + [reg * (x - x0)[:5], lurus * x[5:] / (.35, .3, .35), [4 * max(0., .175 * k - s * e[0]) * float(np.clip(1.3 - e[2] / (.12 * k), 0, 1)), 2.2 * max(0., e[1] - W['lengan_atas_' + sn][1, 3] + .10 * k), .12 * x[4]]]
            return np.concatenate(r)
        o = least_squares(res, np.clip(x0, LB + 1e-3, UB - 1e-3), bounds=(LB, UB)); r = res(o.x); g = max(np.linalg.norm(r[3 * i:3 * i + 3]) / 12 for i in range(len(titik)))
        if cetak: print('IK %-5s galat %.4f m%s | pergelangan: telapak %.0f, kelingking %.0f, pronasi %.0f' % (sn, g, ' <- SASARAN TIDAK TERCAPAI, pindahkan alat' if g > .006 else '', np.degrees(-s * o.x[7]), np.degrees(o.x[5]), np.degrees(o.x[4])))
        return arm(sn, o.x)
    return ik, W_dari
def vektor(p, sn): return [*p['lengan_atas_' + sn], *p['lengan_bawah_' + sn][:2], *p['tangan_' + sn]]          # pose lengan -> x0 untuk ik()

def campur(p0, p1, e):
    """Campuran pose (kamus sudut) tulang demi tulang; e = angka atau fungsi(nama_tulang)."""
    out = {}
    for b in set(p0) | set(p1):
        a, z = np.zeros(6), np.zeros(6); va, vz = p0.get(b, (0,)), p1.get(b, p0.get(b, (0,))); a[:len(va)] = va; z[:len(vz)] = vz; w = e(b) if callable(e) else e; out[b] = tuple(a + (z - a) * w)
    return out
