"""cek_tangan.py file.glb ... [--semua] - periksa pergelangan tangan orang pada setiap klip (untuk model nyata v3 maupun halus v2).

Sudut dihitung dari rangka dan animasi di dalam GLB, terhadap lengan bawah:
    lipat    + ke arah telapak, - ke arah punggung tangan      batas -52 .. +45 derajat
    samping  + ke sisi ibu jari, - ke sisi kelingking           batas -32 .. +22 derajat
    pronasi  0 = ibu jari di atas, + telapak ke bawah, - telapak ke atas (dinilai bila siku menekuk 30..150)   batas -100 .. +100
Klip melambai (Lambai, Melambai): saat tangan terangkat telapak harus menghadap depan (+Z), siku tidak lebih tinggi dari bahu, lengan bawah berayun kiri-kanan minimal 20 derajat.
Keluar dengan kode 1 bila ada yang lewat batas. Jalankan sebelum mengirim model orang apa pun."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cek import baca, larik
BATAS = dict(lipat=(-52., 45.), samping=(-32., 22.), pronasi=(-100., 100.)); BEBAS = {'Lambai', 'Melambai', 'Lompat', 'Lari'}; TUMPU = {'Merangkak'}; LAMBAI = {'Lambai', 'Melambai'}      # pronasi tidak dinilai (lengan terangkat); tangan menumpu di lantai
def _R(q): x, y, z, w = q; return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def _s(v): return v / max(np.linalg.norm(v), 1e-12)
def ukur(p, fps=10):
    """{(sisi, klip): larik [t, lipat, samping, pronasi, tekukan siku, telapak ke depan (kosinus), ayunan ke samping, tegak lengan bawah, naik lengan atas]}"""
    g, B = baca(p); N = g['nodes']; nm = {n.get('name'): i for i, n in enumerate(N)}; par = {c: i for i, n in enumerate(N) for c in n.get('children', [])}; T0 = [np.array(n.get('translation', (0, 0, 0)), float) for n in N]; Q0 = [np.array(n.get('rotation', (0, 0, 0, 1)), float) for n in N]
    if not g.get('skins'): return {}
    sk = g['skins'][0]; ib = larik(g, B, sk['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); bind = {j: np.linalg.inv(m) for j, m in zip(sk['joints'], ib)}; out = {}
    for q, sg in (('kanan', -1), ('kiri', 1)):
        I = {k: nm.get(k + '_' + q) for k in ('lengan_atas', 'lengan_bawah', 'tangan', 'jari_tengah1', 'telunjuk1', 'kelingking1', 'ibu_jari3')}
        if any(I[k] is None or I[k] not in bind for k in ('lengan_atas', 'lengan_bawah', 'tangan')): continue
        S, E, W = (bind[I[k]][:3, 3] for k in ('lengan_atas', 'lengan_bawah', 'tangan')); f0 = _s(W - E)
        if I['jari_tengah1'] is not None: a, b, c, d = (bind[I[k]][:3, 3] for k in ('jari_tengah1', 'telunjuk1', 'kelingking1', 'ibu_jari3')); d0 = _s(a - W); n0 = np.cross(b - W, c - W); n0 = n0 * np.sign(n0 @ (d - (b + c) / 2)); ibu = b - c
        else: d0 = f0; n0 = np.array([-sg * abs(f0[1]), -abs(f0[0]), 0.]); ibu = np.array([0, 0, 1.])
        n0 = _s(n0 - (n0 @ d0) * d0); r0 = np.cross(n0, d0); r0 = r0 * np.sign(r0 @ ibu)
        for an in g.get('animations', []):
            ch = {(c['target']['node'], c['target']['path']): (larik(g, B, an['samplers'][c['sampler']]['input'])[:, 0], larik(g, B, an['samplers'][c['sampler']]['output'])) for c in an['channels']}; D = max(t[-1] for t, _ in ch.values()); L = []
            def lokal(i, t):
                M = np.eye(4); T, Q = T0[i], Q0[i]
                if (i, 'translation') in ch: a, b = ch[(i, 'translation')]; T = np.array([np.interp(t, a, b[:, k]) for k in range(3)])
                if (i, 'rotation') in ch: a, b = ch[(i, 'rotation')]; Q = _s(np.array([np.interp(t, a, b[:, k]) for k in range(4)]))
                M[:3, :3] = _R(Q); M[:3, 3] = T; return M
            for t in np.arange(0, D + 1e-6, 1 / fps):
                C = {}
                def dunia(i):
                    if i not in C: C[i] = lokal(i, t) if par.get(i) is None else dunia(par[i]) @ lokal(i, t)
                    return C[i]
                A, Bw, H = (dunia(I[k]) for k in ('lengan_atas', 'lengan_bawah', 'tangan')); f, u = _s(H[:3, 3] - Bw[:3, 3]), _s(Bw[:3, 3] - A[:3, 3]); Rt = (H @ np.linalg.inv(bind[I['tangan']]))[:3, :3]; d, n, r = Rt @ d0, Rt @ n0, Rt @ r0
                h = np.cross(u, f); siku = np.degrees(np.arctan2(np.linalg.norm(h), u @ f)); m = _s(h) * sg; nn = n - (n @ f) * f; L.append((t, np.degrees(np.arcsin(np.clip(-(f @ n), -1, 1))), np.degrees(np.arctan2(-(f @ r), f @ d)), np.degrees(np.arctan2(np.cross(m, nn) @ f, m @ nn)) * sg, siku, n[2], np.degrees(np.arctan2(f[0] * sg, f[1])), f[1], u[1]))
            out[(q, an['name'])] = np.array(L)
    return out
def periksa(p):
    """Daftar pelanggaran: [(sisi, klip, jenis, sudut, waktu)]."""
    X = []; U = ukur(p)
    for k in LAMBAI & {k for _, k in U}:
        q = max((q for q, k_ in U if k_ == k), key=lambda q: np.sort(U[(q, k)][:, 7])[-len(U[(q, k)]) // 3:].mean() + .3 * np.ptp(U[(q, k)][:, 6][U[(q, k)][:, 7] > .5]) / 60 if (U[(q, k)][:, 7] > .5).any() else -9); L = U[(q, k)]; A = L[L[:, 7] > .80]; A = A[(A[:, 0] > L[-1, 0] * .28) & (A[:, 0] < L[-1, 0] * .72)]
        if len(A) < 5: X.append((q, k, 'lengan bawah tidak terangkat', 0, 0.)); continue
        if A[:, 5].min() < .70: i = int(np.argmin(A[:, 5])); X.append((q, k, 'telapak tidak menghadap depan', round(float(np.degrees(np.arccos(np.clip(A[i, 5], -1, 1))))), round(float(A[i, 0]), 1)))
        if A[:, 8].max() > .12: X.append((q, k, 'siku lebih tinggi dari bahu', round(float(np.degrees(np.arcsin(A[:, 8].max())))), round(float(A[int(np.argmax(A[:, 8])), 0]), 1)))
        if np.ptp(A[:, 6]) < 20: X.append((q, k, 'ayunan terlalu kecil', round(float(np.ptp(A[:, 6]))), 0.))
    for (q, k), L in U.items():
        if k in TUMPU: continue
        for j, jn in ((1, 'lipat'), (2, 'samping'), (3, 'pronasi')):
            v = L[:, j].copy(); a, b = BATAS[jn]
            if jn == 'pronasi':
                if k in BEBAS: continue
                v[(L[:, 4] < 30) | (L[:, 4] > 150)] = 0
            e = np.maximum(a - v, v - b); i = int(np.argmax(e))
            if e[i] > 0: X.append((q, k, jn, round(float(v[i])), round(float(L[i, 0]), 1)))
    return X
if __name__ == '__main__':
    buruk = 0; semua = '--semua' in sys.argv
    for p in [a for a in sys.argv[1:] if a != '--semua']:
        X = periksa(p); buruk += bool(X); print('%-28s %s' % (os.path.basename(p), 'pergelangan ok' if not X else 'TIDAK WAJAR: ' + '; '.join('%s %s %s %d° @%.1f' % x for x in X)))
        if semua:
            for (q, k), L in ukur(p).items(): print('   %-5s %-18s lipat %4.0f..%-4.0f samping %4.0f..%-4.0f pronasi %4.0f..%-4.0f siku %3.0f..%-3.0f' % (q, k, *[f(L[:, j]) for j in (1, 2, 3, 4) for f in (np.min, np.max)]))
    sys.exit(1 if buruk else 0)
