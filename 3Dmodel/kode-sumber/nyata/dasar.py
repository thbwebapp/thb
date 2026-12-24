"""dasar.py v3.0 - tubuh manusia anatomi (data MakeHuman/MPFB2, lisensi CC0) yang dibentuk dari parameter:
jenis kelamin, usia, otot, berat, tinggi, ras, dan puluhan ukuran wajah/badan. Memberi titik, sendi, dan bobot kulit."""
import os, json, numpy as np
_D = None
def data():
    global _D
    if _D is None:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'manusia_dasar.npz')
        if not os.path.exists(p): p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'manusia_dasar.npz')
        z = np.load(p); _D = {k: z[k] for k in z.files}; _D['rig'] = json.loads(str(_D['rig'])); _D['t_idx'] = {n: i for i, n in enumerate(_D['t_nama'].tolist())}
        _D['F'] = _D['F'].astype(np.int64); _D['FT'] = _D['FT'].astype(np.int64); _D['V'] = _D['V'].astype(float); _D['VT'] = _D['VT'].astype(float)
    return _D

def terapkan(V, nama, w):
    d = data(); i = d['t_idx'].get(nama)
    if i is None: raise KeyError('target tidak ada: ' + nama)
    if abs(w) < 1e-6: return
    a, b = d['t_awal'][i], d['t_awal'][i + 1]; np.add.at(V, d['t_i'][a:b].astype(int), d['t_d'][a:b].astype(float) * float(d['t_s'][i]) * w)

def _bagi(x, titik):
    """[(nilai, nama), ...] -> {nama: bobot} (interpolasi linear)."""
    for (a, na), (b, nb) in zip(titik[:-1], titik[1:]):
        if x <= b:
            u = min(max((x - a) / (b - a), 0), 1); return {na: 1 - u, nb: u} if na != nb else {na: 1.}
    return {titik[-1][1]: 1.}

def bentuk(jk=1., usia=.5, otot=.5, berat=.5, tinggi=.5, ideal=0., ras=(0, 1, 0), detail=None):
    """jk 0 perempuan..1 laki-laki; usia 0 bayi, .1875 anak, .5 muda, 1 tua; tinggi 0..1 (pendek..jangkung);
    ras = (afrika, asia, kaukasia); detail = {'nose/nose-width3-incr': .4, ...} ('l-' otomatis juga untuk 'r-')."""
    d = data(); V = d['V'].copy(); r = np.array(ras, float); r /= r.sum()
    G = {'female': 1 - jk, 'male': jk}; U = _bagi(usia, [(0., 'baby'), (.1875, 'child'), (.5, 'young'), (1., 'old')])
    M = _bagi(otot, [(0., 'minmuscle'), (.5, 'averagemuscle'), (1., 'maxmuscle')]); B = _bagi(berat, [(0., 'minweight'), (.5, 'averageweight'), (1., 'maxweight')])
    for g, wg in G.items():
        for u, wu in U.items():
            if wg * wu < 1e-6: continue
            for ra, wr in zip(('african', 'asian', 'caucasian'), r): terapkan(V, 'macrodetails/%s-%s-%s' % (ra, g, u), wg * wu * wr)
            for mm, wm in M.items():
                for bb, wb in B.items(): terapkan(V, 'macrodetails/universal-%s-%s-%s-%s' % (g, u, mm, bb), wg * wu * wm * wb)
            if abs(tinggi - .5) > 1e-6: terapkan(V, 'macrodetails/height/%s-%s-averagemuscle-averageweight-%s' % (g, u, 'maxheight' if tinggi > .5 else 'minheight'), wg * wu * abs(tinggi - .5) * 2)
            if ideal > 0: terapkan(V, 'macrodetails/proportions/%s-%s-averagemuscle-averageweight-idealproportions' % (g, u), wg * wu * ideal)
    for n, w in (detail or {}).items():
        terapkan(V, n, w); a, b = n.rsplit('/', 1)
        if b.startswith('l-'): terapkan(V, a + '/r-' + b[2:], w)
        elif 'left' in b: terapkan(V, n.replace('left', 'right'), w)
    return V

def kubus(V):
    """Pusat kubus sendi 'joint-*' -> posisi sendi."""
    d = data(); out = {}
    for i, g in enumerate(d['grup'].tolist()):
        if g.startswith('joint-'): out[g] = V[np.unique(d['F'][d['G'] == i])].mean(0)
    return out
def titik_rig(V, J, spek, strategi):
    if strategi == 'CUBE': return J[spek]
    if strategi == 'VERTEX': return V[spek]
    return V[spek].mean(0)
def sendi(V):
    """{tulang_asli: (pangkal, ujung)} pada bentuk V."""
    d = data(); J = kubus(V); return {b: (titik_rig(V, J, r['h'], r['hs']), titik_rig(V, J, r['t'], r['ts'])) for b, r in d['rig'].items()}

# pemetaan tulang asli -> tulang nyata (nama Indonesia). %s = kanan/kiri
SISI = {'kanan': -1, 'kiri': 1}; LR = {'L': 'kiri', 'R': 'kanan'}
JARI = {1: 'ibu_jari', 2: 'telunjuk', 3: 'jari_tengah', 4: 'jari_manis', 5: 'kelingking'}
def peta_tulang():
    m = {'root': 'pinggul', 'spine05': 'pinggul', 'spine04': 'badan', 'spine03': 'badan', 'spine02': 'dada', 'spine01': 'dada', 'neck01': 'leher', 'neck02': 'leher', 'neck03': 'kepala', 'head': 'kepala', 'jaw': 'rahang'}
    d = data()
    for b in d['rig']:
        if b in m: continue
        n, _, s = b.partition('.'); q = LR.get(s)
        if q is None: m[b] = 'rahang' if n.startswith(('tongue', 'special01', 'special03', 'special04', 'oris06', 'oris02', 'oris07')) or n in ('oris06',) else 'kepala'; continue
        if n in ('pelvis',): m[b] = 'pinggul'
        elif n == 'breast': m[b] = 'dada'
        elif n in ('clavicle', 'shoulder01'): m[b] = 'bahu_' + q
        elif n == 'upperarm01': m[b] = 'lengan_atas_' + q
        elif n == 'upperarm02': m[b] = 'lengan_atas2_' + q
        elif n == 'lowerarm01': m[b] = 'lengan_bawah_' + q
        elif n == 'lowerarm02': m[b] = 'lengan_bawah2_' + q
        elif n == 'wrist' or n.startswith('metacarpal'): m[b] = 'tangan_' + q
        elif n.startswith('finger'): a, c = n[6:].split('-'); m[b] = '%s%s_%s' % (JARI[int(a)], c, q)
        elif n.startswith('upperleg'): m[b] = 'paha_' + q
        elif n.startswith('lowerleg'): m[b] = 'betis_' + q
        elif n == 'foot': m[b] = 'kaki_' + q
        elif n.startswith('toe'): m[b] = 'ujung_kaki_' + q
        elif n == 'eye': m[b] = 'mata_' + q
        elif n == 'orbicularis03': m[b] = 'kelopak_atas_' + q
        elif n == 'orbicularis04': m[b] = 'kelopak_bawah_' + q
        elif n.startswith(('oris06', 'oris07')): m[b] = 'rahang'
        else: m[b] = 'kepala'
    return m
