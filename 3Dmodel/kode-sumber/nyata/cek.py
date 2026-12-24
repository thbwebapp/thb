"""cek.py file.glb ... - periksa GLB: validator Khronos, lompatan gerak (derajat per 1/30 detik), kelim klip berulang, batas ukuran."""
import sys, json, struct, subprocess, os, numpy as np
ULANG = {'Diam', 'Jalan', 'Lari', 'Duduk', 'Menari', 'Menyapu', 'Merangkak', 'Berdiri', 'Lompat', 'Melompat', 'Terbang', 'Berenang', 'Angin', 'Gelombang', 'Melayang', 'Berputar', 'Berayun', 'Bernapas', 'Aliran_Udara', 'Aliran_Makanan', 'Gerak_Lambung', 'Melata', 'Hinggap'}
def baca(p):
    b = open(p, 'rb').read()
    if b[:4] != b'glTF': g = json.loads(b); import base64; u = g['buffers'][0]['uri']; return g, base64.b64decode(u.split(',', 1)[1])
    n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n]), b[20 + n + 8:]
def larik(g, B, i):
    a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; t = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); X = np.frombuffer(B, '<' + t, a['count'] * c, o).reshape(-1, c).astype(float)
    if a.get('normalized'): X = X / {'i1': 127, 'u1': 255, 'i2': 32767, 'u2': 65535}[t]
    return X
def periksa(p, batas=38.):
    g, B = baca(p); N = g['nodes']; msg = []
    for an in g.get('animations', []):
        kasus = []; D = 0
        for c in an['channels']:
            s = an['samplers'][c['sampler']]; t = larik(g, B, s['input'])[:, 0]; X = larik(g, B, s['output']); D = max(D, t[-1]); n = N[c['target']['node']].get('name'); u = np.arange(0, t[-1] + 1e-6, 1 / 30.); Y = np.stack([np.interp(u, t, X[:, k]) for k in range(X.shape[1])], 1)
            if not np.isfinite(X).all(): kasus.append('%s NaN' % n)
            if c['target']['path'] == 'rotation':
                nr = np.linalg.norm(Y, axis=1, keepdims=True); 
                if nr.min() < .3: kasus.append('%s putar balik' % n)
                Y = Y / np.maximum(nr, 1e-9); d = 2 * np.degrees(np.arccos(np.clip(np.abs((Y[1:] * Y[:-1]).sum(1)), 0, 1))); 
                if d.max() > batas: kasus.append('%s %.0f°@%.2f' % (n, d.max(), u[d.argmax()]))
                k = 2 * np.degrees(np.arccos(min(1, abs(X[0] @ X[-1]))))
                if an['name'] in ULANG and k > 1.0: kasus.append('%s kelim %.1f°' % (n, k))
            elif c['target']['path'] == 'translation' and an['name'] in ULANG and np.abs(X[0] - X[-1]).max() > .004: kasus.append('%s kelim geser %.3f' % (n, np.abs(X[0] - X[-1]).max()))
        if kasus: msg.append('%s: %s' % (an['name'], ', '.join(kasus[:6])))
    return g, msg
JS = "const v=require('gltf-validator'),fs=require('fs');(async()=>{for(const f of process.argv.slice(1)){const r=await v.validateBytes(new Uint8Array(fs.readFileSync(f)),{maxIssues:20,externalResourceFunction:()=>Promise.reject()});console.log(JSON.stringify({f,e:r.issues.numErrors,w:r.issues.numWarnings,m:r.issues.messages.filter(m=>m.severity<2).slice(0,4).map(m=>m.code+' '+m.pointer)}))}})()"
if __name__ == '__main__':
    fs = [os.path.abspath(a) for a in sys.argv[1:]]; d = os.path.dirname(os.path.abspath(__file__)); r = subprocess.run(['node', '-e', JS, *fs], capture_output=True, text=True, cwd=d); V = {json.loads(l)['f']: json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')}
    if r.returncode: print(r.stderr[:400])
    for p in fs:
        g, m = periksa(p); v = V.get(p, {}); print(os.path.basename(p), os.path.getsize(p) // 1024, 'KB galat', v.get('e'), 'peringatan', v.get('w'), v.get('m') if v.get('e') else '', '| ' + ' ; '.join(m) if m else '| gerak ok')
