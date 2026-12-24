"""inti.py v3.0 "nyata" - inti pembuat model 3D: rangka, klip animasi, tekstur, dan penulis GLB.

Isi:
  Rangka            : tulang (nama, induk, posisi ikat). Semua tulang berorientasi identitas pada pose ikat.
  Bahan             : bahan PBR (warna, logam, kasar, pancar, tekstur warna/normal/orm).
  Jala              : potongan permukaan (V, N, UV, F, J, W, bahan, warna titik).
  tulis_glb()       : menulis GLB 2.0 (tanpa ekstensi wajib) dengan animasi hemat (kunci kuaternion int16, laju adaptif).
Konvensi: Y atas, menghadap +Z, 1 satuan = 1 m, berdiri di y = 0, kanan = -X, kiri = +X.
"""
import json, struct, io, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'halus'))
sys.path.insert(0, '/home/claude/thb/3Dmodel/kode-sumber/halus')
from halus import (rotx, roty, rotz, E, O, Tm, AA, m2q, srgb, ss, gel, kunci, lembut_pos, amplop, smin, smax, sumbu)

VERSI = '3.0'

def V3(*a): return np.array(a, float)
def satuan(v): v = np.asarray(v, float); return v / max(np.linalg.norm(v), 1e-12)
def lin(h):
    """'#rrggbb' -> warna linear (3,)."""
    return np.array(srgb(h)[:3])
def ke_srgb(c):
    c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)

# ---------------------------------------------------------------- rotasi
def putar(sumbu_, a):
    """Rotasi 3x3 sebesar a (rad) mengelilingi sumbu."""
    x, y, z = satuan(sumbu_); c, s = np.cos(a), np.sin(a); C = 1 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])
def dari_ke(a, b):
    """Rotasi terpendek yang membawa arah a ke arah b."""
    a, b = satuan(a), satuan(b); v = np.cross(a, b); c = a @ b
    if c < -.999999:
        u = np.cross(a, (1, 0, 0) if abs(a[0]) < .9 else (0, 1, 0)); return putar(u, np.pi)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def bingkai(y, z):
    """Matriks (x, y, z) dengan sumbu Y = y dan Z sedekat mungkin ke z."""
    y = satuan(y); z = np.asarray(z, float); z = satuan(z - (z @ y) * y); return np.stack([np.cross(y, z), y, z], 1)
def q_dari(R):
    w, x, y, z = m2q(np.asarray(R, float)); return np.array([x, y, z, w])
def R_dari(q):
    x, y, z, w = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def slerp(Ra, Rb, t):
    a, b = q_dari(Ra), q_dari(Rb); d = a @ b
    if d < 0: b, d = -b, -d
    if d > .9995: return R_dari(a + (b - a) * t)
    o = np.arccos(d); return R_dari((np.sin((1 - t) * o) * a + np.sin(t * o) * b) / np.sin(o))
def campurR(Rs, ws):
    """Rata-rata berbobot beberapa rotasi (kuaternion)."""
    q0 = q_dari(Rs[0]); s = np.zeros(4)
    for R, w in zip(Rs, ws):
        q = q_dari(R); s += w * (q if q @ q0 >= 0 else -q)
    return R_dari(s)

# ---------------------------------------------------------------- rangka
class Rangka:
    def __init__(s): s.nama, s.induk, s.pos, s.idx = [], {}, {}, {}
    def tulang(s, n, p, pos):
        assert n not in s.idx, n; s.idx[n] = len(s.nama); s.nama.append(n); s.induk[n] = p; s.pos[n] = np.asarray(pos, float)
    def anak(s, n): return [c for c in s.nama if s.induk[c] == n]
    def W0(s): return {n: Tm(*s.pos[n]) for n in s.nama}
    def fk(s, R=None, T=None):
        """R = {tulang: rotasi lokal 3x3}, T = {tulang: geser lokal}. Hasil: {tulang: matriks dunia 4x4}."""
        R = R or {}; T = T or {}; W = {}
        for n in s.nama:
            p = s.induk[n]; L = np.eye(4); L[:3, 3] = s.pos[n] - (s.pos[p] if p else 0)
            if n in T: L[:3, 3] += T[n]
            if n in R: L[:3, :3] = R[n]
            W[n] = L if p is None else W[p] @ L
        return W

# ---------------------------------------------------------------- bahan & jala
class Bahan:
    def __init__(s, nama, warna='#ffffff', kasar=.6, logam=0., pancar=None, tembus=1., dua_sisi=False, t_warna=None, t_normal=None, t_orm=None, normal_skala=1., potong=None):
        s.nama, s.kasar, s.logam, s.pancar, s.tembus, s.dua_sisi = nama, kasar, logam, pancar, tembus, dua_sisi
        s.warna = lin(warna) if isinstance(warna, str) else np.asarray(warna, float); s.t_warna, s.t_normal, s.t_orm, s.normal_skala, s.potong = t_warna, t_normal, t_orm, normal_skala, potong

class Jala:
    """Potongan permukaan. J, W = tulang & bobot per titik (n x 4) atau tulang='nama' untuk benda kaku."""
    def __init__(s, V, F, N, bahan, UV=None, J=None, W=None, C=None):
        s.V, s.F, s.N, s.UV, s.J, s.W, s.C = np.asarray(V, float), np.asarray(F, np.int64), np.asarray(N, float), UV, J, W, C; s.bahan = bahan
    def kaku(s, i):
        n = len(s.V); s.J = np.zeros((n, 4), np.uint8); s.J[:, 0] = i; s.W = np.zeros((n, 4)); s.W[:, 0] = 1; return s

def normal_jala(V, F, halus=True):
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for i in range(3):                                           # berbobot sudut
        a, b = V[F[:, (i + 1) % 3]] - V[F[:, i]], V[F[:, (i + 2) % 3]] - V[F[:, i]]
        ang = np.arccos(np.clip((a * b).sum(1) / np.maximum(np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1), 1e-18), -1, 1))
        u = fn / np.maximum(np.linalg.norm(fn, axis=1), 1e-18)[:, None]; np.add.at(N, F[:, i], u * ang[:, None])
    return N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]

def jpeg(im, q=84, sub=2):
    """Larik (h, w, 3) 0..1 sRGB atau uint8 -> bytes JPEG."""
    from PIL import Image
    a = im if im.dtype == np.uint8 else (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8); b = io.BytesIO()
    Image.fromarray(a).save(b, 'JPEG', quality=q, subsampling=sub, optimize=True); return b.getvalue()
def png(im):
    from PIL import Image
    a = im if im.dtype == np.uint8 else (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8); b = io.BytesIO(); Image.fromarray(a).save(b, 'PNG', optimize=True); return b.getvalue()

# ---------------------------------------------------------------- tulis GLB
def _q8(w):
    q = np.round(w * 255).astype(int); i = np.argmax(q, 1); q[np.arange(len(q)), i] += 255 - q.sum(1); return np.clip(q, 0, 255).astype(np.uint8)
def _wakil(t, X, ts, sudut):
    """Galat terbesar bila X (di t) diganti contoh pada ts dengan interpolasi linear."""
    k = np.clip(np.searchsorted(ts, t, side='right') - 1, 0, len(ts) - 2); idx = np.searchsorted(t, ts - 1e-6); idx = np.clip(idx, 0, len(t) - 1)
    a, b = X[idx[k]], X[idx[k + 1]]; u = ((t - ts[k]) / (ts[k + 1] - ts[k]))[:, None]; Y = a * (1 - u) + b * u
    if sudut: Y /= np.linalg.norm(Y, axis=1, keepdims=True); return 2 * np.arccos(np.clip(np.abs((Y * X).sum(1)), 0, 1)).max()
    return np.abs(Y - X).max()

def tulis_glb(path, rangka, jala, klip, nama='Model', info=None, fps=30, bebas=None, pose_awal=True):
    """klip = [(nama, detik, fn(t) -> {tulang: dunia 4x4}, loop)]. Mengembalikan ringkasan."""
    names = rangka.nama; idx = rangka.idx; buf = bytearray(); views, accs, images, textures = [], [], [], []
    def view(data, target=None):
        while len(buf) % 4: buf.append(0)
        v = {'buffer': 0, 'byteOffset': len(buf), 'byteLength': len(data)}
        if target: v['target'] = target
        views.append(v); buf.extend(data); return len(views) - 1
    def acc(data, comp, typ, count, target=None, mn=None, mx=None, norm=False, bv=None, off=0):
        a = {'bufferView': view(data, target) if bv is None else bv, 'componentType': comp, 'type': typ, 'count': count}
        if off: a['byteOffset'] = off
        if mn is not None: a['min'] = mn; a['max'] = mx
        if norm: a['normalized'] = True
        accs.append(a); return len(accs) - 1
    bahan, materials, tcache = [], [], {}
    def tek(b):
        if b is None: return None
        if id(b) not in tcache:
            images.append({'bufferView': view(b), 'mimeType': 'image/png' if b[:4] == b'\x89PNG' else 'image/jpeg'}); textures.append({'sampler': 0, 'source': len(images) - 1}); tcache[id(b)] = len(textures) - 1
        return {'index': tcache[id(b)]}
    def mat_idx(m):
        if m in bahan: return bahan.index(m)
        bahan.append(m); p = {'baseColorFactor': [float(x) for x in m.warna] + [float(m.tembus)], 'metallicFactor': float(m.logam), 'roughnessFactor': float(m.kasar)}; d = {'name': m.nama, 'pbrMetallicRoughness': p}
        if m.t_warna is not None: p['baseColorTexture'] = tek(m.t_warna)
        if m.t_orm is not None: p['metallicRoughnessTexture'] = tek(m.t_orm); d['occlusionTexture'] = tek(m.t_orm)
        if m.t_normal is not None:
            d['normalTexture'] = tek(m.t_normal)
            if m.normal_skala != 1: d['normalTexture']['scale'] = float(m.normal_skala)
        if m.pancar is not None: d['emissiveFactor'] = [float(min(1, x)) for x in (lin(m.pancar) if isinstance(m.pancar, str) else m.pancar)]
        if m.potong: d['alphaMode'] = 'MASK'; d['alphaCutoff'] = float(m.potong)
        elif m.tembus < 1: d['alphaMode'] = 'BLEND'
        if m.dua_sisi: d['doubleSided'] = True
        materials.append(d); return len(materials) - 1
    # gabungkan jala dengan bahan yang sama
    grup = {}
    for j in jala: grup.setdefault(id(j.bahan), []).append(j)
    prims, nv, nt = [], 0, 0
    for js in grup.values():
        b = js[0].bahan; pakai_uv = any(x is not None for x in (b.t_warna, b.t_normal, b.t_orm)); pakai_c = any(j.C is not None for j in js); o = 0; Vs, Ns, Us, Js, Ws, Cs, Fs = [], [], [], [], [], [], []
        for j in js:
            Vs.append(j.V); Ns.append(j.N); Js.append(j.J); Ws.append(j.W); Fs.append(j.F + o); o += len(j.V)
            if pakai_uv: Us.append(j.UV if j.UV is not None else np.zeros((len(j.V), 2)))
            if pakai_c: Cs.append(j.C if j.C is not None else np.ones((len(j.V), 3)))
        v = np.vstack(Vs).astype(np.float32); n = np.vstack(Ns); n = (n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]).astype(np.float32); f = np.vstack(Fs); nv += len(v); nt += len(f)
        bad = np.abs(np.linalg.norm(n, axis=1) - 1) > .01; n[bad] = (0, 1, 0)
        w = np.vstack(Ws); w = w / np.maximum(w.sum(1, keepdims=True), 1e-9); w8 = _q8(w); j4 = np.where(w8 > 0, np.vstack(Js), 0).astype(np.uint8)
        a = {'POSITION': acc(v.tobytes(), 5126, 'VEC3', len(v), 34962, v.min(0).tolist(), v.max(0).tolist()), 'NORMAL': acc(n.tobytes(), 5126, 'VEC3', len(n), 34962)}
        if pakai_uv:
            u = np.vstack(Us)
            if u.min() >= 0 and u.max() <= 1: a['TEXCOORD_0'] = acc(np.round(u * 65535).astype(np.uint16).tobytes(), 5123, 'VEC2', len(u), 34962, norm=True)
            else: a['TEXCOORD_0'] = acc(u.astype(np.float32).tobytes(), 5126, 'VEC2', len(u), 34962)
        if pakai_c:
            q = np.clip(np.vstack(Cs), 0, 1); q = np.hstack([q, np.ones((len(q), 1))]) if q.shape[1] == 3 else q; a['COLOR_0'] = acc(np.round(q * 255).astype(np.uint8).tobytes(), 5121, 'VEC4', len(q), 34962, norm=True)
        a['JOINTS_0'] = acc(j4.tobytes(), 5121, 'VEC4', len(v), 34962); a['WEIGHTS_0'] = acc(w8.tobytes(), 5121, 'VEC4', len(v), 34962, norm=True)
        ind = f.reshape(-1).astype(np.uint16 if len(v) < 65535 else np.uint32)
        prims.append({'attributes': a, 'indices': acc(ind.tobytes(), 5123 if ind.dtype == np.uint16 else 5125, 'SCALAR', len(ind), 34963), 'material': mat_idx(b)})
    ukuran_jala = len(buf)
    ibm = np.array([np.linalg.inv(Tm(*rangka.pos[n])).T.reshape(-1) for n in names], np.float32); ibm_acc = acc(ibm.tobytes(), 5126, 'MAT4', len(names))
    # pose awal node = klip pertama pada t = 0 (penampil tanpa animasi pun memperlihatkan pose wajar)
    W0 = klip[0][2](0.) if klip and pose_awal else rangka.W0(); awal = {}
    for n in names:
        p = rangka.induk[n]; l = W0[n] if p is None else np.linalg.inv(W0[p]) @ W0[n]; sk_ = np.linalg.norm(l[:3, :3], axis=0); awal[n] = (l[:3, 3].copy(), q_dari(l[:3, :3] / sk_), sk_)
    nodes = []
    for n in names:
        p = rangka.induk[n]; t0, q0, s0 = awal[n]; d = {'name': n, 'translation': [round(float(x), 6) for x in t0]}; ch = [idx[c] for c in rangka.anak(n)]
        if abs(q0[3]) < .9999995: d['rotation'] = [round(float(x), 7) for x in q0]
        if np.abs(s0 - 1).max() > 1e-5: d['scale'] = [round(float(x), 6) for x in s0]
        if ch: d['children'] = ch
        nodes.append(d)
    mesh_node = len(nodes); nodes.append({'name': nama, 'mesh': 0, 'skin': 0}); akar = [idx[n] for n in names if rangka.induk[n] is None]
    # ---- animasi: kuaternion int16, laju 30/15/tetap per saluran sesuai kebutuhan
    animations = []; a0 = len(buf)
    for cname, dur, fn, loop in klip:
        Nf = max(4, int(round(dur * fps / 4)) * 4); t = np.linspace(0, dur, Nf + 1); Ws = [fn(0. if (loop and k == Nf) else float(x)) for k, x in enumerate(t)]
        jalur = {1: t, 2: t[::2], 4: t[::4], 0: t[[0, -1]]}; tacc = {}; data = bytearray(); chans, samps, tunda = [], [], []; lp = getattr(fn, 'lompat', 0)
        if lp:                                                   # gerak berulang yang melompat balik tiap periode (keping tapak): kunci rapat di kedua sisi lompatan
            pr = dur / lp; f = np.array([0, .25, .5, .75, 1.]); t = np.concatenate([j * pr + f * pr - (f == 1) * 2e-4 for j in range(lp)]); t[-1] = dur; Ws = [fn(float(x) if k % 5 != 4 else (k // 5 + 1) * pr - 2e-5) for k, x in enumerate(t)]; i = np.arange(len(t)) % 5; jalur = {1: t, 2: t[(i == 0) | (i == 2) | (i == 4)], 4: t[(i == 0) | (i == 4)], 0: t[[0, -1]]}
        def waktu(l):
            if l not in tacc: x = jalur[l].astype(np.float32); tacc[l] = acc(x.tobytes(), 5126, 'SCALAR', len(x), None, [float(x[0])], [float(x[-1])])
            return tacc[l]
        for n in names:
            p = rangka.induk[n]; L = [W[n] if p is None else np.linalg.inv(W[p]) @ W[n] for W in Ws]; Q = np.array([q_dari(l[:3, :3] / np.linalg.norm(l[:3, :3], axis=0)) for l in L]); Tn = np.array([l[:3, 3] for l in L]); Sk = np.array([np.linalg.norm(l[:3, :3], axis=0) for l in L])
            for k in range(1, len(Q)):
                if Q[k] @ Q[k - 1] < 0: Q[k] = -Q[k]
            for jenis, X, diam_, tol in (('rotation', Q, awal[n][1], .0022), ('translation', Tn, awal[n][0], 2.5e-4), ('scale', Sk, awal[n][2], 1e-3)):
                if jenis == 'rotation': dev = 2 * np.arccos(np.clip(np.abs(X @ diam_), 0, 1)).max()
                else: dev = np.abs(X - diam_).max()
                if dev < tol * .5: continue
                for l in (0, 4, 2, 1):
                    if l == 1 or _wakil(t, X, jalur[l], jenis == 'rotation') < tol: break
                Y = X[np.searchsorted(t, jalur[l] - 1e-6)]
                if jenis == 'rotation': b = np.round(np.clip(Y, -1, 1) * 32767).astype(np.int16).tobytes(); tunda.append((len(data), 5122, 'VEC4', len(Y), True, waktu(l), idx[n], jenis))
                else: b = Y.astype(np.float32).tobytes(); tunda.append((len(data), 5126, 'VEC3', len(Y), False, waktu(l), idx[n], jenis))
                data.extend(b)
        if data:
            bv = view(bytes(data))
            for off, comp, typ, cnt, norm, ta, node, jenis in tunda:
                samps.append({'input': ta, 'output': acc(None, comp, typ, cnt, norm=norm, bv=bv, off=off)}); chans.append({'sampler': len(samps) - 1, 'target': {'node': node, 'path': jenis}})
        else:
            bv = view(np.zeros(3 * 2, np.float32).tobytes()); samps.append({'input': waktu(0), 'output': acc(None, 5126, 'VEC3', 2, bv=bv)}); chans.append({'sampler': 0, 'target': {'node': idx[names[0]], 'path': 'translation'}})
        animations.append({'name': cname, 'samplers': samps, 'channels': chans})
    ukuran_klip = len(buf) - a0
    gj = {'asset': {'version': '2.0', 'generator': 'nyata v%s' % VERSI, **({'extras': info} if info else {})}, 'scene': 0, 'scenes': [{'nodes': akar + [mesh_node]}], 'nodes': nodes,
          'meshes': [{'name': nama, 'primitives': prims}], 'materials': materials, 'skins': [{'joints': list(range(len(names))), 'inverseBindMatrices': ibm_acc, 'skeleton': akar[0]}],
          'accessors': accs, 'bufferViews': views, 'buffers': [{'byteLength': len(buf)}]}
    if animations: gj['animations'] = animations
    if textures: gj['textures'] = textures; gj['images'] = images; gj['samplers'] = [{'magFilter': 9729, 'minFilter': 9987, 'wrapS': 10497, 'wrapT': 10497}]
    js = json.dumps(gj, separators=(',', ':'), ensure_ascii=False).encode(); js += b' ' * ((4 - len(js) % 4) % 4); bn = bytes(buf) + b'\0' * ((4 - len(buf) % 4) % 4)
    out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(bn)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(bn), 0x004E4942) + bn
    open(path, 'wb').write(out); tk = sum(views[i['bufferView']]['byteLength'] for i in images)
    return {'kb': len(out) // 1024, 'titik': nv, 'segitiga': nt, 'tulang': len(names), 'klip': [k[0] for k in klip], 'kb_jala': (ukuran_jala - tk) // 1024, 'kb_tekstur': tk // 1024, 'kb_klip': ukuran_klip // 1024, 'kb_json': len(js) // 1024}
