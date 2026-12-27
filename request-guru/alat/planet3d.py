#!/usr/bin/env python3
"""planet3d: melukis planet, cincin, Matahari, dan bongkahan batu 3D tanpa kartu grafis (numpy + numba).
Tekstur dibuat dari rumus; hanya Bumi memakai peta NASA Blue Marble dari paket npm three-globe (npm pack three-globe).
Pakai:  import planet3d as p3
        p3.siapkan('folder_tekstur', 'folder/three-globe/package/example')      # sekali, sekitar 1 menit
        kam = p3.Kamera(1920, 1080, pos=(0, 0, 8), sudut=22)
        img = p3.latar(kam); p3.bola(img, kam, 'mars', putar=-60, miring=25); p3.simpan(p3.akhir(img), 'mars.png')
Untuk video: gambar tiap bingkai, alirkan ke ffmpeg, lalu pasang hasilnya dengan [klip: nama.mp4] di naskah skill video-3d-cerita (tambah tpad 1,8 detik).
Contoh: python3 planet3d.py folder_tekstur folder/three-globe/package/example contoh.jpg   (pip: numpy numba opencv-python-headless)
Sumbu dunia: x kanan, y atas, z ke arah penonton. Semua warna diolah dalam cahaya linear."""
import os, sys, math, numpy as np, cv2
from numba import njit, prange
PI = math.pi
_r = np.random.default_rng(7); _p = _r.permutation(256).astype(np.int32); PERM = np.concatenate([_p, _p, _p[:2]]).astype(np.int32)
G3 = np.array([[1,1,0],[-1,1,0],[1,-1,0],[-1,-1,0],[1,0,1],[-1,0,1],[1,0,-1],[-1,0,-1],[0,1,1],[0,-1,1],[0,1,-1],[0,-1,-1],[1,1,0],[-1,1,0],[0,-1,1],[0,-1,-1]], np.float64)

# ---------- derau ----------
@njit(fastmath=True, cache=True)
def gn(x, y, z):
    xi = math.floor(x); yi = math.floor(y); zi = math.floor(z); X = int(xi) & 255; Y = int(yi) & 255; Z = int(zi) & 255; x -= xi; y -= yi; z -= zi
    u = x*x*x*(x*(x*6-15)+10); v = y*y*y*(y*(y*6-15)+10); w = z*z*z*(z*(z*6-15)+10); A = PERM[X]+Y; B = PERM[X+1]+Y
    s = 0.0
    for i in range(2):
        AB = B if i else A; wx = u if i else 1-u
        for j in range(2):
            h = PERM[(AB+j) & 255]+Z; wy = v if j else 1-v
            for k in range(2):
                g = PERM[(h+k) & 255] & 15; s += wx*wy*(w if k else 1-w)*(G3[g,0]*(x-i)+G3[g,1]*(y-j)+G3[g,2]*(z-k))
    return s
@njit(fastmath=True, cache=True)
def fbm(x, y, z, n, gain=.5):
    a = 1.0; s = 0.0; t = 0.0
    for i in range(n): s += a*gn(x, y, z); t += a; a *= gain; x = x*2.03+11.3; y = y*2.03+5.7; z = z*2.03+3.1
    return s/t
@njit(fastmath=True, cache=True)
def ss(a, b, x):
    t = (x-a)/(b-a); t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return t*t*(3-2*t)
def lin(c):
    c = np.asarray(c, np.float32); return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4).astype(np.float32)
def hexl(h): h = h.lstrip('#'); return lin([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
def tangga(titik, n=2048):                                             # warna menurut lintang (derajat -> hex) menjadi tabel linear
    k = sorted(titik); x = np.linspace(-90, 90, n); c = np.array([hexl(h) for _, h in k]); return np.stack([np.interp(x, [a for a, _ in k], c[:, i]) for i in range(3)], 1).astype(np.float32)

# ---------- tekstur ----------
H_, W_ = 2048, 4096
@njit(parallel=True, fastmath=True, cache=True)
def _gas(H, W, tab, warp, garis, kasar, bintik, benih, kuat):          # planet bersabuk (Jupiter, Saturnus, Uranus, Neptunus)
    o = np.zeros((H, W, 3), np.float32); n = tab.shape[0]
    for j in prange(H):
        la0 = PI/2-(j+.5)/H*PI
        for i in range(W):
            lo = (i+.5)/W*2*PI-PI; la = la0; merah = 0.0; pucat = 0.0; lc = 0.0
            if bintik > 0:
                dx = lo*math.cos(la)/.118; dy = (la+.384)/.072; r = math.sqrt(dx*dx+dy*dy)
                if r < 4:
                    a = 3.6*math.exp(-r*r*.55); c = math.cos(a); s = math.sin(a); X = dx*c-dy*s; Y = dx*s+dy*c; la = -.384+Y*.072; lo = X*.118/max(.2, math.cos(la)); q = r+.10*gn(X*1.6, Y*1.6, 4.2); merah = 1-ss(.78, 1.06, q); pucat = ss(.85, 1.1, q)*(1-ss(1.25, 1.75, q)); lc = X
            cl = math.cos(la); x = cl*math.cos(lo); y = cl*math.sin(lo); z = math.sin(la)
            w1 = fbm(x*2.2+benih, y*2.2, z*9, 4); w2 = fbm(x*6+w1*2.0, y*6+benih, z*26+w1*3, 5); w3 = fbm(x*16+w2*1.6, y*16, z*60+benih, 4, .6)
            kerut = warp*(1.5*w1+1.3*w2+.55*w3); d = la*180/PI+kerut; f = (d+90)/180*(n-1); f = 0.0 if f < 0 else (n-1.001 if f > n-1.001 else f); k = int(f); f -= k
            g = 1+garis*fbm(x*3+w2*1.2, y*3, z*70+w1*2+benih, 4, .62)+kasar*w3
            for c_ in range(3): o[j,i,c_] = (tab[k,c_]*(1-f)+tab[k+1,c_]*f)*g
            if merah > 0 or pucat > 0:
                t = 1+.35*fbm(lc*1.3, dy*3.0, w2*2, 4)
                R = (.56*t, .145*t, .062*t); P = (.80, .69, .53)
                for c_ in range(3): o[j,i,c_] = o[j,i,c_]*(1-pucat*.75)+P[c_]*pucat*.75
                for c_ in range(3): o[j,i,c_] = o[j,i,c_]*(1-merah)+R[c_]*merah
            for c_ in range(3): o[j,i,c_] = max(0., o[j,i,c_])**(1/kuat)
    return o
@njit(parallel=True, fastmath=True, cache=True)
def _venus(H, W, a, b, c):
    o = np.zeros((H, W, 3), np.float32)
    for j in prange(H):
        la = PI/2-(j+.5)/H*PI
        for i in range(W):
            lo = (i+.5)/W*2*PI-PI+1.5*abs(la)**1.25; cl = math.cos(la); x = cl*math.cos(lo); y = cl*math.sin(lo); z = math.sin(la)
            w = fbm(x*1.4, y*1.4+7, z*3.2, 4); v = fbm(x*2.6+w*2.4, y*2.6, z*8+w*3.2, 6, .55); u = fbm(x*7+v*2, y*7, z*22+w*4, 4, .55)
            t = ss(-.42, .42, v+.35*u+.25*w); s = ss(.05, .55, u*.9+v*.6)
            for k in range(3): o[j,i,k] = (a[k]*(1-t)+b[k]*t)*(1-.35*s)+c[k]*.35*s
    return o
@njit(parallel=True, fastmath=True, cache=True)
def _batu(H, W, skala, benih, okt):                                    # ketinggian dasar dan noda
    h = np.zeros((H, W), np.float32); m = np.zeros((H, W), np.float32)
    for j in prange(H):
        la = PI/2-(j+.5)/H*PI
        for i in range(W):
            lo = (i+.5)/W*2*PI-PI; cl = math.cos(la); x = cl*math.cos(lo)+benih; y = cl*math.sin(lo); z = math.sin(la)
            w = fbm(x*1.3, y*1.3, z*1.3+9, 4); m[j,i] = fbm(x*skala+w*1.4, y*skala+w, z*skala, 6, .56); h[j,i] = fbm(x*5+w, y*5, z*5, okt, .58)
    return h, m
@njit(parallel=True, fastmath=True, cache=True)
def _kawah(h, a, C, R, D, S):                                          # kawah: cekungan, bibir, dan sinar terang
    H, W = h.shape
    for j in prange(H):
        la = PI/2-(j+.5)/H*PI; cl = math.cos(la); sl = math.sin(la)
        for q in range(len(R)):
            r = R[q]; luas = r*(2.1 if S[q] == 0 else 9.0)
            if abs(la-C[q,0]) > luas: continue
            sc = math.sin(C[q,0]); cc = math.cos(C[q,0]); k = (math.cos(luas)-sl*sc)/max(1e-6, cl*cc)
            if k >= 1: continue
            dl = PI if k <= -1 else math.acos(k); i0 = int((C[q,1]-dl+PI)/(2*PI)*W); i1 = int((C[q,1]+dl+PI)/(2*PI)*W)+1
            for ii in range(i0, i1+1):
                i = ii % W; lo = (ii+.5)/W*2*PI-PI-C[q,1]; ca = sl*sc+cl*cc*math.cos(lo); d = math.acos(min(1., max(-1., ca)))/r
                if d < 1: h[j,i] += D[q]*(d*d*d*1.15-1.0+(.35 if d < .16 and r > .03 else 0.)*(1-d/.16))
                e = (d-1.0)/(.14 if d < 1 else .34)
                if d < 2.1: h[j,i] += D[q]*.42*math.exp(-e*e)
                if S[q] > 0 and d > .3:
                    az = math.atan2(cl*math.sin(lo), sl*cc-cl*sc*math.cos(lo)); s = max(0., gn(math.cos(az)*6+q*3.1, math.sin(az)*6, d*.10)+.12)*3.4; a[j,i] += S[q]*s*math.exp(-d*.42)*ss(.3, 1.2, d)
                if S[q] > 0 and d < 1.3: a[j,i] += S[q]*.55*(1-ss(.8, 1.3, d))
def kawah_acak(n, rmin, rmax, dalam, benih, sinar=0, pangkat=1.9, lin_max=90):
    r = np.random.default_rng(benih); u = r.random(n); R = (rmin**-pangkat+(rmax**-pangkat-rmin**-pangkat)*u)**(-1/pangkat); z = r.uniform(-1, 1, n)*math.sin(math.radians(lin_max)); C = np.stack([np.arcsin(z), r.uniform(-PI, PI, n)], 1); o = np.argsort(-R); C, R = C[o], R[o]
    S = np.zeros(n); ix = r.choice(np.arange(8, min(n, 420)), sinar, replace=False) if sinar else []; S[ix] = r.uniform(.25, .7, len(ix)); return C, R, dalam*R**.86, S
def lereng(h, k):                                                      # turunan ketinggian ke timur dan utara
    H, W = h.shape; la = PI/2-(np.arange(H)+.5)/H*PI; e = (np.roll(h, -1, 1)-np.roll(h, 1, 1))/(2*2*PI/W)/np.maximum(.06, np.cos(la))[:, None]; n = np.zeros_like(h); n[1:-1] = (h[:-2]-h[2:])/(2*PI/H); return (e*k).astype(np.float32), (n*k).astype(np.float32)
def susun(rgb, h=None, k=0., f6=None, f7=None):
    H, W = rgb.shape[:2]; o = np.zeros((H, W, 7), np.float32); o[..., :3] = np.clip(rgb, 0, 1.2)
    if h is not None: o[..., 3], o[..., 4] = lereng(h.astype(np.float32), k)
    if f6 is not None: o[..., 5] = f6
    if f7 is not None: o[..., 6] = f7
    return o
def campur(a, b, t): return a*(1-t[..., None])+b*t[..., None]
def sst(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def lintang_bujur(): return np.meshgrid(180-0-(np.arange(W_)+.5)/W_*-360-360, 90-(np.arange(H_)+.5)/H_*180)
def buat(nama, bumi=None):
    if nama == 'jupiter':
        t = tangga([(-90,'#7f7b74'),(-68,'#958c80'),(-54,'#ab9b86'),(-44,'#c7b397'),(-38,'#b89a78'),(-33,'#dccdb3'),(-27,'#eae0cd'),(-21,'#b98560'),(-17,'#a1704f'),(-13,'#946246'),(-9,'#b98a64'),(-6,'#eadbc0'),(0,'#f3e9d6'),(5,'#e9d9bc'),(7.5,'#ad7852'),(11,'#8f5a3d'),(16,'#a26b4a'),(19,'#d9c3a2'),(23,'#eee3cf'),(27,'#cdb08a'),(30,'#b08460'),(34,'#d6c4a7'),(42,'#b9a78e'),(52,'#c0b19a'),(64,'#978e82'),(90,'#7d7973')]); return susun(_gas(H_, W_, t, 1.9, .30, .10, 1., 3.1, 1.0))
    if nama == 'saturnus':
        t = tangga([(-90,'#8d8568'),(-70,'#b09f76'),(-55,'#c9b586'),(-42,'#d8c594'),(-30,'#cdb684'),(-20,'#e0cd9d'),(-10,'#ead9ae'),(0,'#f3e6c2'),(9,'#ecdcb3'),(17,'#d9c391'),(26,'#e3d1a2'),(38,'#ccb684'),(52,'#d2bf90'),(66,'#b7a67c'),(76,'#93896c'),(90,'#77725c')]); return susun(_gas(H_, W_, t, .55, .10, .012, 0., 8.4, 1.0))
    if nama == 'uranus':
        t = tangga([(-90,'#a9d9df'),(-60,'#a3d6dd'),(-35,'#98cfd8'),(-15,'#a6d9e0'),(0,'#9ad1da'),(18,'#aadce2'),(35,'#b6e3e7'),(48,'#c9ecee'),(65,'#dbf3f3'),(90,'#e4f7f6')]); o = _gas(H_, W_, t, 2.2, .16, .02, 0., 5.5, 1.0); return susun(o)
    if nama == 'neptunus':
        t = tangga([(-90,'#3a62b4'),(-65,'#4371c6'),(-45,'#5687d8'),(-30,'#4776cd'),(-12,'#5b8fe0'),(5,'#6a9be6'),(22,'#4f80d5'),(40,'#5d8edd'),(60,'#4570c4'),(90,'#3860b0')]); o = _gas(H_, W_, t, 3.0, .24, .04, 0., 2.2, 1.0)
        L, B = lintang_bujur(); bj, la = L, B; dx = (bj+10)*np.cos(np.radians(la))/13; dy = (la+20)/6.5; r = np.sqrt(dx*dx+dy*dy); o = campur(o, np.broadcast_to(hexl('#27488f'), o.shape), (1-sst(.6, 1.25, r)).astype(np.float32)*.85)      # bintik gelap
        _, m = _batu(H_, W_, 1.6, 4.4, 2); x = np.zeros((H_, W_), np.float32)
        for b0, l0, pj, tb, k in [(-6,-28.5,17,1.5,.95),(-22,-12,8,.8,.6),(60,-34,16,1.0,.7),(120,24,20,1.0,.7),(-80,30,22,.9,.65),(150,-42,14,.9,.7),(-130,-25,12,.8,.6),(35,38,13,.8,.6)]:
            d = (bj-b0+180) % 360-180; x = np.maximum(x, k*np.exp(-(d/pj)**2*2-((la-l0-.02*d-1.2*m*3)/tb)**2)*(1+1.2*m))
        return susun(campur(o, np.ones_like(o)*.92, np.clip(x, 0, 1).astype(np.float32)))
    if nama == 'venus': return susun(_venus(H_, W_, hexl('#d9a964'), hexl('#f0d8a4'), hexl('#fbf0d6')))
    if nama in ('merkurius', 'bulan'):
        mk = nama == 'merkurius'; h, m = _batu(H_, W_, 1.5 if mk else 1.15, 2.7 if mk else 6.1, 7); h = h.astype(np.float32)*.030; a = np.zeros((H_, W_), np.float32)
        if not mk: mar = sst(.02, .20, m).astype(np.float32); h *= 1-.75*mar
        C, R, D, S = kawah_acak(5200 if mk else 4200, .0045, .13, .23, 5 if mk else 12, 16 if mk else 12); D = D*(1 if mk else .9); _kawah(h, a, C, R, D, S)
        if mk: rgb = campur(np.broadcast_to(hexl('#6d655e'), (H_, W_, 3)), np.broadcast_to(hexl('#b3a493'), (H_, W_, 3)), sst(-.35, .35, m).astype(np.float32))
        else: rgb = campur(np.broadcast_to(hexl('#b9b6b0'), (H_, W_, 3)), np.broadcast_to(hexl('#5f5e60'), (H_, W_, 3)), mar)
        rgb = rgb*(1+h*4.0)[..., None]+np.clip(a, 0, 1)[..., None]*.42; return susun(rgb, h, 1.15)
    if nama == 'mars':
        h, m = _batu(H_, W_, 1.55, 9.3, 8); L, B = lintang_bujur(); h = h.astype(np.float32)*.028; a = np.zeros((H_, W_), np.float32)
        g = np.exp(-((L-68)/11)**2-((B-9)/15)**2)*.55+np.exp(-((L+10)/55)**2-((B+8)/8)**2)*.30+np.exp(-((L-10)/70)**2-((B+36)/13)**2)*.26+np.exp(-((L+80)/45)**2-((B+42)/12)**2)*.24+np.exp(-((L+35)/20)**2-((B-45)/12)**2)*.30-np.exp(-((L+115)/30)**2-((B-5)/24)**2)*.35-np.exp(-((L-68)/14)**2-((B+42)/9)**2)*.6
        C, R, D, S = kawah_acak(2200, .004, .06, .16, 31); sel = np.degrees(C[:, 0]) < 22+18*np.sin(C[:, 1]*2); _kawah(h, a, C[sel], R[sel], D[sel], S[sel])
        gl = sst(.06, .40, m*.95+g*1.25); tr = sst(-.4, .4, h*14+m*.4); rgb = campur(np.broadcast_to(hexl('#a9502d'), (H_, W_, 3)), np.broadcast_to(hexl('#d8925f'), (H_, W_, 3)), tr.astype(np.float32)); rgb = campur(rgb, np.broadcast_to(hexl('#54322a'), (H_, W_, 3)), (gl*.92).astype(np.float32))
        t = (L+92)/54; yl = -6-7*np.clip(t, 0, 1)**1.4+1.1*np.sin(L*.21+1); lb = 2.1*np.sin(np.clip(t, 0, 1)*PI)**.6+.05; v = np.where((t > 0) & (t < 1), np.exp(-(np.abs(B-yl+m*7+h*60)/lb)**2.2), 0).astype(np.float32); h -= v*.020; rgb = campur(rgb, np.broadcast_to(hexl('#5a2c20'), (H_, W_, 3)), v*.62)       # Valles Marineris
        for lo, la, r, t_ in [(-134, 18.5, 5.4, .05), (-113, .5, 3.2, .028), (-121, -9.5, 3.2, .028), (-104.5, 11.5, 3.2, .028)]:          # Olympus Mons dan tiga gunung Tharsis
            d = np.sqrt(((L-lo)*np.cos(np.radians(la)))**2+(B-la)**2)/r; h += (t_*np.exp(-(d*1.05)**2*1.4)-t_*.35*np.exp(-(d/.17)**4)).astype(np.float32); rgb = campur(rgb, np.broadcast_to(hexl('#c8713f'), (H_, W_, 3)), (np.exp(-(d*.9)**4)*.6).astype(np.float32))
        es = np.maximum(sst(75, 77.5, B+m*9), sst(80, 82.5, -B+m*8)); rgb = campur(rgb, np.ones_like(rgb)*np.array([.90, .92, .95], np.float32), es.astype(np.float32)); return susun(rgb, h, 1.25)
    if nama == 'bumi':
        rd = lambda f, k=1: cv2.resize(cv2.imread(os.path.join(bumi, f), k), (W_, H_), interpolation=cv2.INTER_CUBIC); d = lin(rd('img/earth-blue-marble.jpg')[..., ::-1]/255.); w = rd('img/earth-water.png', 0).astype(np.float32)/255; t = rd('img/earth-topology.png', 0).astype(np.float32)/255; n = rd('img/earth-night.jpg').astype(np.float32)/255
        d = d*(1.35-.10*w[..., None])+w[..., None]*np.array([.004, .018, .050], np.float32); lm = np.clip((n[..., 2]-n[..., 0]*.62-.10)*3.2, 0, 1); return susun(d, cv2.GaussianBlur(t, (0, 0), 1.0)*.075, 1., w, lm)
    raise ValueError(nama)
NAMA = ('merkurius', 'venus', 'bumi', 'bulan', 'mars', 'jupiter', 'saturnus', 'uranus', 'neptunus')
DIR = None; _T = {}
def siapkan(folder, bumi, nama=NAMA, ulang=False):
    global DIR; DIR = folder; os.makedirs(folder, exist_ok=True)
    for n in nama:
        f = f'{folder}/{n}.npy'
        if ulang or not os.path.exists(f): np.save(f, buat(n, bumi).astype(np.float16)); print('tekstur', n, flush=True)
    f = f'{folder}/awan.npy'
    if not os.path.exists(f): a = cv2.imread(os.path.join(bumi, 'clouds/clouds.png'), -1); np.save(f, (a[..., 3].astype(np.float32)/255).astype(np.float16))
def muat(n):                                                           # piramida tekstur [4096, 2048, 1024, ...]; tiap tingkat baru dibaca saat dipakai supaya hemat memori
    if n not in _T:
        f = f'{DIR}/{n}'
        if not os.path.exists(f+'_1.npy') or os.path.getmtime(f+'_1.npy') < os.path.getmtime(f+'.npy'):
            a = np.load(f+'.npy').astype(np.float32); k = 0
            while a.shape[0] > 64: k += 1; a = cv2.resize(a, (a.shape[1]//2, a.shape[0]//2), interpolation=cv2.INTER_AREA); np.save(f'{f}_{k}.npy', a.astype(np.float16))
        _T[n] = [f'{f}.npy']+[f'{f}_{k}.npy' for k in range(1, 6)]
    return _T[n]
_A = {}
def tingkat(P, rpx):
    k = 0
    while k < len(P)-1 and 4096/2**k/(2*PI) > rpx*2.1: k += 1
    f = P[k]
    if f not in _A:
        if k < 2:                                                      # paling banyak tiga tekstur besar di memori
            for g in [g for g in _A if _A[g].shape[1] >= 2048][:-2]: del _A[g]
        a = np.load(f).astype(np.float32); _A[f] = np.ascontiguousarray(a if a.ndim == 3 else a[..., None])
    else: _A[f] = _A.pop(f)
    return _A[f]
KOSONG = np.zeros((2, 2, 1), np.float32); TANPA = np.zeros((2, 4), np.float32)

# ---------- cincin ----------
def cincin_saturnus(n=4096):                                           # jari-jari 1.10-2.30 kali Saturnus: C, B, celah Cassini, A, celah Encke
    r = np.linspace(1.10, 2.30, n); x = np.random.default_rng(11).normal(0, 1, (6, n)); hal = sum(cv2.GaussianBlur(x[i][None].astype(np.float32), (0, 0), s)[0]*s**.5*k for i, (s, k) in enumerate([(1.5, .5), (4, .7), (10, .9), (26, 1.), (60, .8), (140, .6)])); hal = hal/hal.std()
    a = np.zeros(n); f = lambda p, q, w=.004: sst(p-w, p+w, r)*(1-sst(q-w, q+w, r)); a += f(1.235, 1.525, .012)*(.20+.05*hal)*(.6+.8*(r-1.235)/.29); a += f(1.525, 1.95)*(.90+.05*hal); a += f(1.95, 2.027)*(.09+.03*hal); a += f(2.027, 2.269)*(.66+.035*hal); a *= 1-.95*f(2.211, 2.219, .002); a = np.clip(a, 0, .985)
    b = .78+.055*hal; b = np.where(r < 1.525, .52+.05*hal, b); b = np.where(r > 2.027, .66+.03*hal, b); c = b[:, None]*np.array([1., .885, .70]); return np.concatenate([np.clip(c, 0, 1.1), a[:, None]], 1).astype(np.float32), 1.10, 2.30
def cincin_tipis(n=2048, garis=((1.64, .10), (1.75, .10), (1.87, .12), (2.0, .55)), warna=(.62, .72, .76)):
    r = np.linspace(1.5, 2.1, n); a = np.zeros(n)
    for q, k in garis: a += k*np.exp(-((r-q)/.006)**2)
    return np.concatenate([np.tile(np.array(warna), (n, 1)), a[:, None]], 1).astype(np.float32), 1.5, 2.1

# ---------- kamera ----------
class Kamera:
    def __init__(s, W=1920, H=1080, pos=(0, 0, 8), lihat=(0, 0, 0), sudut=30., geser=(0, 0), atas=(0, 1, 0)):
        s.W, s.H = W, H; s.pos = np.array(pos, float); f = np.array(lihat, float)-s.pos; f /= np.linalg.norm(f); r = np.cross(f, atas); r /= np.linalg.norm(r); s.R, s.U, s.F = r, np.cross(r, f), f; s.f = H/2/math.tan(math.radians(sudut)/2); s.cx = W/2+geser[0]; s.cy = H/2+geser[1]
    def titik(s, P): P = np.atleast_2d(np.asarray(P, float))-s.pos; z = P@s.F; return np.stack([s.cx+s.f*(P@s.R)/z, s.cy-s.f*(P@s.U)/z, z], 1)
    def mat(s): return np.stack([s.R, s.U, s.F])

# ---------- bola berplanet ----------
@njit(fastmath=True, cache=True)
def _amb(T, u, v, o, n):                                               # sampel bilinear, u melingkar
    H, W = T.shape[0], T.shape[1]; x = (u*W-.5) % W; y = v*H-.5; y = 0.0 if y < 0 else (H-1.001 if y > H-1.001 else y); i = int(x); j = int(y); fx = x-i; fy = y-j; i2 = i+1 if i+1 < W else 0; a = (1-fx)*(1-fy); b = fx*(1-fy); c = (1-fx)*fy; d = fx*fy
    for k in range(n): o[k] = T[j,i,k]*a+T[j,i2,k]*b+T[j+1,i,k]*c+T[j+1,i2,k]*d
@njit(fastmath=True, cache=True)
def _cin(C, r0, r1, r, o):
    x = (r-r0)/(r1-r0)*(C.shape[0]-1)
    if x < 0 or x >= C.shape[0]-1: o[0] = 0; o[1] = 0; o[2] = 0; o[3] = 0; return
    i = int(x); f = x-i
    for k in range(4): o[k] = C[i,k]*(1-f)+C[i+1,k]*f
@njit(parallel=True, fastmath=True, cache=True)
def _bola(img, y0, y1, x0, x1, SS, cp, cm, f, cx, cy, P, R, X, Y, Z, L, T, AW, aw_geser, C, cr0, cr1, atm, atm_k, halo, lunak, tepi, amb, kilau, lampu, cahaya, bump, malamwarna, pipih):
    # P pusat, X/Y/Z sumbu badan (Z = kutub utara), L arah Matahari
    ada_c = C.shape[0] > 4; ada_a = AW.shape[0] > 4; inv = 1.0/(SS*SS); nk = T.shape[2]
    ox = cp[0]-P[0]; oy = cp[1]-P[1]; oz = cp[2]-P[2]; oo = ox*ox+oy*oy+oz*oz
    for j in prange(y0, y1):
        s = np.zeros(8); q = np.zeros(4); aw = np.zeros(2)
        for i in range(x0, x1):
            ar = 0.0; ag = 0.0; ab = 0.0; al = 0.0
            for sj in range(SS):
                for si in range(SS):
                    a = (i+(si+.5)/SS-cx)/f; b = -(j+(sj+.5)/SS-cy)/f; dx = cm[0,0]*a+cm[1,0]*b+cm[2,0]; dy = cm[0,1]*a+cm[1,1]*b+cm[2,1]; dz = cm[0,2]*a+cm[1,2]*b+cm[2,2]; m = 1/math.sqrt(dx*dx+dy*dy+dz*dz); dx *= m; dy *= m; dz *= m
                    B = ox*dx+oy*dy+oz*dz; disk = B*B-(oo-R*R); ts = 1e9; hit = disk > 0 and B < 0; cr = 0.0; cg = 0.0; cb = 0.0; ca = 0.0
                    if hit:
                        ts = -B-math.sqrt(disk); nx = (ox+dx*ts)/R; ny = (oy+dy*ts)/R; nz = (oz+dz*ts)/R; px = nx*X[0]+ny*X[1]+nz*X[2]; py = nx*Y[0]+ny*Y[1]+nz*Y[2]; pz = nx*Z[0]+ny*Z[1]+nz*Z[2]; pz = 1. if pz > 1 else (-1. if pz < -1 else pz)
                        u = math.atan2(py, px)/(2*PI)+.5; v = .5-math.asin(pz)/PI; _amb(T, u, v, s, nk); ndv = -(nx*dx+ny*dy+nz*dz); g0 = nx*L[0]+ny*L[1]+nz*L[2]; bx, by, bz = nx, ny, nz
                        if bump > 0:
                            ex = Z[1]*nz-Z[2]*ny; ey = Z[2]*nx-Z[0]*nz; ez = Z[0]*ny-Z[1]*nx; e = 1/max(1e-6, math.sqrt(ex*ex+ey*ey+ez*ez)); ex *= e; ey *= e; ez *= e; ux = ny*ez-nz*ey; uy = nz*ex-nx*ez; uz = nx*ey-ny*ex; k1 = s[3]*bump; k2 = s[4]*bump; bx -= k1*ex+k2*ux; by -= k1*ey+k2*uy; bz -= k1*ez+k2*uz; e = 1/math.sqrt(bx*bx+by*by+bz*bz); bx *= e; by *= e; bz *= e
                        g = bx*L[0]+by*L[1]+bz*L[2]; g = max(0., (g+lunak)/(1+lunak))*ss(-lunak-.02, .10, g0); bay = 1.0
                        if ada_c:
                            dn = L[0]*Z[0]+L[1]*Z[1]+L[2]*Z[2]
                            if abs(dn) > 1e-4:
                                t = -pz/dn
                                if t > 0:
                                    hx = nx+L[0]*t; hy = ny+L[1]*t; hz = nz+L[2]*t; _cin(C, cr0, cr1, math.sqrt(hx*hx+hy*hy+hz*hz), q); bay = 1-.80*q[3]
                        r_ = s[0]; g_ = s[1]; b_ = s[2]; tutup = 0.0
                        if ada_a:
                            _amb(AW, u+aw_geser, v, aw, 1); tutup = min(1., aw[0]*1.25); lx = L[0]*X[0]+L[1]*X[1]+L[2]*X[2]; ly = L[0]*Y[0]+L[1]*Y[1]+L[2]*Y[2]; sh = .006; _amb(AW, u+aw_geser+sh*(ly*px-lx*py), v-sh*.6*(L[0]*Z[0]+L[1]*Z[1]+L[2]*Z[2]), aw, 1); bay *= 1-.45*min(1., aw[0])*(1-tutup)
                            r_ = r_*(1-tutup)+.93*tutup; g_ = g_*(1-tutup)+.95*tutup; b_ = b_*(1-tutup)+.98*tutup
                        k = (g*bay*cahaya+amb)*(1-tepi+tepi*math.sqrt(max(0., ndv))); cr = r_*k; cg = g_*k; cb = b_*k
                        if kilau > 0 and s[5] > 0 and g0 > 0:
                            hx = L[0]-dx; hy = L[1]-dy; hz = L[2]-dz; e = 1/math.sqrt(hx*hx+hy*hy+hz*hz); sp = max(0., (nx*hx+ny*hy+nz*hz)*e); sp = (sp**60*.55+sp**14*.10)*s[5]*(1-tutup)*kilau; cr += sp; cg += sp*.93; cb += sp*.80
                        if lampu > 0: k = lampu*s[6]*(1-ss(-.18, .06, g0))*(1-.8*tutup); cr += k*malamwarna[0]; cg += k*malamwarna[1]; cb += k*malamwarna[2]
                        if atm_k > 0: k = atm_k*(.10+.90*(1-max(0., ndv))**2.6)*ss(-.30, .45, g0); t = min(.92, k*.75); cr = cr*(1-t)+atm[0]*k; cg = cg*(1-t)+atm[1]*k; cb = cb*(1-t)+atm[2]*k
                        ca = 1.0
                    elif halo > 0 and B < 0:
                        d2 = oo-B*B; h = (math.sqrt(max(0., d2))-R)/(R*halo)
                        if h < 7:
                            hx = ox-dx*B; hy = oy-dy*B; hz = oz-dz*B; e = 1/math.sqrt(hx*hx+hy*hy+hz*hz); k = math.exp(-h*1.15)*atm_k*ss(-.45, .55, (hx*L[0]+hy*L[1]+hz*L[2])*e)*.95; cr = atm[0]*k; cg = atm[1]*k; cb = atm[2]*k
                    if ada_c:
                        dn = dx*Z[0]+dy*Z[1]+dz*Z[2]
                        if abs(dn) > 1e-5:
                            t = -(ox*Z[0]+oy*Z[1]+oz*Z[2])/dn
                            if t > 0:
                                hx = (ox+dx*t)/R; hy = (oy+dy*t)/R; hz = (oz+dz*t)/R; rr = math.sqrt(hx*hx+hy*hy+hz*hz)
                                if cr0 < rr < cr1:
                                    _cin(C, cr0, cr1, rr, q); hl = hx*L[0]+hy*L[1]+hz*L[2]; sd = 1.0
                                    if hl < 0: sd = ss(.97, 1.03, math.sqrt(max(0., rr*rr-hl*hl)))
                                    sm = (dn < 0) == (L[0]*Z[0]+L[1]*Z[1]+L[2]*Z[2] > 0); k = cahaya*(.03+.97*sd)*(.92 if sm else .92*(.30+.45*(1-q[3]))); ql = q[3]
                                    if t < ts: cr = cr*(1-ql)+q[0]*k*ql; cg = cg*(1-ql)+q[1]*k*ql; cb = cb*(1-ql)+q[2]*k*ql; ca = ca+(1-ca)*ql
                                    elif not hit: pass
                    ar += cr; ag += cg; ab += cb; al += ca
            if al > 0 or ar > 0 or ab > 0:
                k = 1-al*inv; img[j,i,0] = img[j,i,0]*k+ar*inv; img[j,i,1] = img[j,i,1]*k+ag*inv; img[j,i,2] = img[j,i,2]*k+ab*inv
def sumbu(miring=0., putar=0., condong=0.):                            # derajat. miring: kutub utara rebah ke kanan layar; condong: kutub utara mendekat ke penonton
    m, c, p = map(math.radians, (miring, condong, putar)); Z = np.array([math.sin(m)*math.cos(c), math.cos(m)*math.cos(c), math.sin(c)]); X = np.array([0, 0, 1.])-Z*Z[2]; X /= np.linalg.norm(X); Y = np.cross(Z, X); return X*math.cos(p)+Y*math.sin(p), np.cross(Z, X*math.cos(p)+Y*math.sin(p)), Z
PADA = dict(  # atmosfer (warna, kuat, tebal), lunak = batas siang-malam, tepi = gelap di pinggir
 merkurius=dict(lunak=.0, tepi=.10, bump=1.), bulan=dict(lunak=.0, tepi=.05, bump=1.), venus=dict(atm=(1., .80, .45), atm_k=.42, halo=.028, lunak=.10, tepi=.35, cahaya=1.05),
 bumi=dict(atm=(.22, .48, 1.), atm_k=.62, halo=.022, lunak=.04, tepi=.10, bump=.8, kilau=.9, lampu=1.2, awan=True, cahaya=1.35), mars=dict(atm=(.95, .55, .34), atm_k=.22, halo=.012, lunak=.02, tepi=.12, bump=.55, cahaya=1.35),
 jupiter=dict(atm=(.75, .62, .48), atm_k=.10, halo=.006, lunak=.06, tepi=.45, cahaya=1.18), saturnus=dict(atm=(.8, .7, .5), atm_k=.10, halo=.006, lunak=.06, tepi=.45, cahaya=1.05), uranus=dict(atm=(.50, .85, .92), atm_k=.30, halo=.014, lunak=.08, tepi=.40), neptunus=dict(atm=(.28, .48, 1.), atm_k=.42, halo=.016, lunak=.08, tepi=.40, cahaya=1.2))
CIN = {}
def bola(img, kam, nama, pusat=(0, 0, 0), jari=1., putar=0., miring=0., condong=0., surya=(-.75, .35, .56), geser_awan=0., cincin=None, SS=2, amb=.006, **k):
    o = {**PADA[nama], **k}; P = np.array(pusat, float); X, Y, Z = sumbu(miring, putar, condong); q = kam.titik(P)[0]
    if q[2] <= 0: return
    rp = kam.f*jari/q[2]; T = tingkat(muat(nama), rp); L = np.array(surya, float); L /= np.linalg.norm(L)
    if cincin == 'saturnus': c = CIN.setdefault('s', cincin_saturnus())
    elif cincin == 'tipis': c = CIN.setdefault('t', cincin_tipis())
    else: c = (TANPA, 0., 0.)
    lu = rp*max(c[2]*1.12, 1+7*o.get('halo', 0))+4; lu *= 1.06; x0, x1, y0, y1 = [int(v) for v in (max(0, q[0]-lu), min(kam.W, q[0]+lu), max(0, q[1]-lu), min(kam.H, q[1]+lu))]
    if x1 <= x0 or y1 <= y0: return
    AW = tingkat(muat('awan'), rp) if o.get('awan') else KOSONG
    _bola(img, y0, y1, x0, x1, SS, kam.pos, kam.mat(), kam.f, kam.cx, kam.cy, P, float(jari), X, Y, Z, L, T, AW, float(geser_awan), c[0], float(c[1]), float(c[2]), np.array(o.get('atm', (0, 0, 0)), float), float(o.get('atm_k', 0)), float(o.get('halo', 0)), float(o.get('lunak', 0)), float(o.get('tepi', 0)), float(amb), float(o.get('kilau', 0)), float(o.get('lampu', 0)), float(o.get('cahaya', 1.2)), float(o.get('bump', 0)), np.array([1., .72, .36]), 1.)
def arah_permukaan(lat, lon, miring=0., putar=0., condong=0.):         # vektor dunia untuk satu tempat di permukaan
    X, Y, Z = sumbu(miring, putar, condong); a, b = math.radians(lat), math.radians(lon); return X*math.cos(a)*math.cos(b)+Y*math.cos(a)*math.sin(b)+Z*math.sin(a)

# ---------- Matahari ----------
@njit(parallel=True, fastmath=True, cache=True)
def _surya(img, qx, qy, rp, t, kuat, detail, putar):
    H, W = img.shape[0], img.shape[1]
    for j in prange(H):
        for i in range(W):
            x = (i+.5-qx)/rp; y = -(j+.5-qy)/rp; r = math.sqrt(x*x+y*y); aa = min(1., max(0., (1-r)*rp+.5)); R = 0.0; G = 0.0; B = 0.0
            if aa > 0:
                rr = min(r, .9995); z = math.sqrt(1-rr*rr); X = x*math.cos(putar)+z*math.sin(putar); Z = -x*math.sin(putar)+z*math.cos(putar)
                a = fbm(X*3.2, y*3.2+t*.10, Z*3.2, 4, .55); b = fbm(X*detail+a*1.8, y*detail, Z*detail+t*.35, 5, .62); g = 1-abs(gn(X*detail*2.4+b, y*detail*2.4, Z*detail*2.4-t*.5))*1.4
                e = .52+.62*a+.75*b+.22*g; e *= .50+.50*z**.55; e = max(0., e); R = 1.9*min(1.5, e*1.55); G = 1.05*e**1.55; B = .30*e**2.9
                tp = (1-z)**3; R += .7*tp; G += .22*tp
            if r > .985:
                an = math.atan2(y, x); d = max(0., r-1); s = .78+.55*fbm(math.cos(an)*3.4, math.sin(an)*3.4, d*1.3-t*.16, 4); k = (.95*math.exp(-d*9)+.30*math.exp(-d*2.6)+.055*math.exp(-d*.8))*s*kuat
                n = max(0., fbm(math.cos(an)*9, math.sin(an)*9, d*5-t*.22+3, 4, .6)+.02)*math.exp(-d*17)*2.6*kuat; gR = 1.5*k+1.3*n; gG = .62*k+.36*n; gB = .15*k+.06*n
                R = R*aa+gR*(1-aa); G = G*aa+gG*(1-aa); B = B*aa+gB*(1-aa); img[j,i,0] = img[j,i,0]*(1-aa)+R; img[j,i,1] = img[j,i,1]*(1-aa)+G; img[j,i,2] = img[j,i,2]*(1-aa)+B
            elif aa > 0: img[j,i,0] = R; img[j,i,1] = G; img[j,i,2] = B
def surya(img, x, y, r, t=0., kuat=1., detail=9., putar=0.): _surya(img, float(x), float(y), float(r), float(t), float(kuat), float(detail), float(putar))

# ---------- bongkahan batu / es ----------
def _ico(n):
    p = (1+5**.5)/2; V = np.array([[-1,p,0],[1,p,0],[-1,-p,0],[1,-p,0],[0,-1,p],[0,1,p],[0,-1,-p],[0,1,-p],[p,0,-1],[p,0,1],[-p,0,-1],[-p,0,1]], float); F = np.array([[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]])
    for _ in range(n):
        E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, iv = np.unique(E, axis=0, return_inverse=True); iv = iv.reshape(-1); m = len(F); M = V[u].mean(1); a = len(V)+iv[:m]; b = len(V)+iv[m:2*m]; c = len(V)+iv[2*m:]; V = np.concatenate([V, M]); F = np.concatenate([np.stack([F[:, 0], a, c], 1), np.stack([F[:, 1], b, a], 1), np.stack([F[:, 2], c, b], 1), np.stack([a, b, c], 1)])
    return V/np.linalg.norm(V, axis=1, keepdims=True), F
@njit(cache=True)
def _bentuk(V, b, tajam):
    o = np.zeros(len(V)); w = np.zeros(len(V))
    for i in range(len(V)):
        x, y, z = V[i]; a = fbm(x*.9+b, y*.9, z*.9, 3); r = 1-abs(fbm(x*1.7+b, y*1.7+3, z*1.7, 4, .5))*2; h = 1+.55*a+tajam*.17*(r-.6)+.028*fbm(x*6, y*6+b, z*6, 4, .6); w[i] = fbm(x*3+b, y*3, z*3, 5, .6); o[i] = h
    return o, w
def batu(benih, es=False, n=5):
    V, F = _ico(n); r = np.random.default_rng(benih); h, w = _bentuk(V, benih*3.7, 1.0); D = V*h[:, None]
    for _ in range(0 if es else 14):
        c = r.normal(size=3); c /= np.linalg.norm(c); q = r.uniform(.10, .34); d = np.arccos(np.clip(V@c, -1, 1))/q; k = np.where(d < 1, d**2*1.1-1, 0)+.35*np.exp(-((d-1)/.22)**2); D += c*(-0)+V*(q*.24*k)[:, None]
    D *= r.uniform(.72, 1.15, 3); N = np.zeros_like(D); f = np.cross(D[F[:, 1]]-D[F[:, 0]], D[F[:, 2]]-D[F[:, 0]]); [np.add.at(N, F[:, i], f) for i in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True); a = (.5+.5*np.clip(w*1.6, -1, 1))[:, None]
    C = (hexl('#cfe3ee')*(1-a)+hexl('#f6fbff')*a) if es else hexl('#5b4d42')*(1-a)+hexl('#a08a74')*a; return D, F, N, C
@njit(fastmath=True, cache=True)
def _segi(img, zb, P, F, S):
    H, W = zb.shape
    for t in range(len(F)):
        a, b, c = F[t]; x0, y0, z0 = P[a]; x1, y1, z1 = P[b]; x2, y2, z2 = P[c]
        if z0 < .05 or z1 < .05 or z2 < .05: continue
        A = (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if A >= 0: continue
        i0 = max(0, int(min(x0, x1, x2))); i1 = min(W-1, int(max(x0, x1, x2))+1); j0 = max(0, int(min(y0, y1, y2))); j1 = min(H-1, int(max(y0, y1, y2))+1)
        for j in range(j0, j1+1):
            for i in range(i0, i1+1):
                x = i+.5; y = j+.5; u = ((x1-x)*(y2-y)-(x2-x)*(y1-y))/A; v = ((x2-x)*(y0-y)-(x0-x)*(y2-y))/A; w = 1-u-v
                if u < -1e-6 or v < -1e-6 or w < -1e-6: continue
                z = u*z0+v*z1+w*z2
                if z < zb[j,i]:
                    zb[j,i] = z
                    for k in range(3): img[j,i,k] = u*S[a,k]+v*S[b,k]+w*S[c,k]
def putar_mat(ax, s): ax = np.asarray(ax, float); ax = ax/np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3)+math.sin(s)*K+(1-math.cos(s))*K@K
def gambar_batu(img, kam, daftar, surya=(-.7, .5, .5), SS=2, amb=.03, kabut=None, kuat=1.5):  # daftar: [(bentuk, pusat, besar, matriks putar)]
    L = np.array(surya, float); L /= np.linalg.norm(L); W, H = kam.W*SS, kam.H*SS; b = np.zeros((H, W, 3), np.float32); zb = np.full((H, W), 1e9, np.float32)
    for (D, F, N, C), p, s, M in daftar:
        P = D*s@M.T+np.asarray(p); n = N@M.T; q = kam.titik(P)
        if q[:, 2].min() < .05: continue
        q[:, :2] *= SS; V = kam.pos-P; V /= np.linalg.norm(V, axis=1, keepdims=True); g = np.clip(n@L, 0, 1)[:, None]; e = (1-np.clip((n*V).sum(1), 0, 1))[:, None]**3; k = 1. if kabut is None else math.exp(-max(0, q[:, 2].mean()-kabut[0])/kabut[1]); _segi(b, zb, q, F, ((C*(g*kuat+amb)+e*g*.10)*k).astype(np.float32))
    m = (zb < 1e8).astype(np.float32); a = cv2.resize(m, (kam.W, kam.H), interpolation=cv2.INTER_AREA)[..., None]; img *= 1-a; img += cv2.resize(b, (kam.W, kam.H), interpolation=cv2.INTER_AREA)

# ---------- latar bintang ----------
_B = {}
def _bintang(n=5200, benih=3):
    r = np.random.default_rng(benih); v = r.normal(size=(n, 3)); m = r.random(n) < .45; v[m] = v[m]*np.array([1, .22, 1]); v /= np.linalg.norm(v, axis=1, keepdims=True); th = .9; R = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, 1]]); v = v@R.T; b = .035+.9*r.random(n)**9; c = np.array([[1, .82, .66], [1, .95, .88], [.80, .88, 1], [.95, .97, 1]])[r.integers(0, 4, n)]; return v, b, c, R
@njit(fastmath=True, cache=True)
def _titik(img, X, B, C):
    H, W = img.shape[0], img.shape[1]
    for k in range(len(X)):
        x, y = X[k]; s = .62+.75*B[k]**.5; r = int(s*3)+1; i0 = int(x); j0 = int(y)
        if i0 < -r or j0 < -r or i0 >= W+r or j0 >= H+r: continue
        for j in range(max(0, j0-r), min(H, j0+r+1)):
            for i in range(max(0, i0-r), min(W, i0+r+1)):
                g = B[k]*math.exp(-((i+.5-x)**2+(j+.5-y)**2)/(2*s*s))
                for c in range(3): img[j,i,c] += g*C[k,c]
@njit(parallel=True, fastmath=True, cache=True)
def _kabut(h, w, M, f, cx, cy, R):
    o = np.zeros((h, w, 3), np.float32)
    for j in prange(h):
        for i in range(w):
            a = (i+.5-cx)/f; b = -(j+.5-cy)/f; x = M[0,0]*a+M[1,0]*b+M[2,0]; y = M[0,1]*a+M[1,1]*b+M[2,1]; z = M[0,2]*a+M[1,2]*b+M[2,2]; m = 1/math.sqrt(x*x+y*y+z*z); x *= m; y *= m; z *= m; X = R[0,0]*x+R[1,0]*y+R[2,0]*z; Y = R[0,1]*x+R[1,1]*y+R[2,1]*z; Z = z
            n = fbm(X*2.2, Y*2.2, Z*2.2, 5, .55); p = math.exp(-(Y/.20)**2)*(.55+1.5*n); q = max(0., fbm(X*1.2+5, Y*1.2, Z*1.2, 4)); p = max(0., p); o[j,i,0] = .0016+.013*p+.0055*q; o[j,i,1] = .0024+.0115*p+.0045*q; o[j,i,2] = .0062+.022*p+.0150*q
    return o
def latar(kam, terang=1.):
    if 'v' not in _B: _B['v'] = _bintang()
    v, b, c, R = _B['v']; k = 6; img = cv2.resize(_kabut(kam.H//k, kam.W//k, kam.mat(), kam.f/k, kam.cx/k, kam.cy/k, R), (kam.W, kam.H), interpolation=cv2.INTER_CUBIC)*terang; z = v@kam.F; m = z > .05; X = np.stack([kam.cx+kam.f*(v[m]@kam.R)/z[m], kam.cy-kam.f*(v[m]@kam.U)/z[m]], 1); _titik(img, X, b[m]*terang, c[m]); return img

# ---------- hasil akhir ----------
_LUT = (np.where((_x := np.linspace(0, 1, 4097)) <= .0031308, 12.92*_x, 1.055*np.maximum(_x, 1e-9)**(1/2.4)-.055)).astype(np.float32)
_V = {}
def akhir(img, pendar=.5, gelap_tepi=.22, benih=0):                    # pendar cahaya, lengkung nada, sRGB 0-1
    H, W = img.shape[:2]
    if pendar > 0: k = cv2.resize(img, (W//4, H//4), interpolation=cv2.INTER_AREA); k = np.maximum(k-.72, 0); k = cv2.GaussianBlur(k, (0, 0), 5)*.55+cv2.GaussianBlur(k, (0, 0), 18)*.45; img = img+cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR)*pendar
    if (H, W) not in _V: y, x = np.mgrid[0:H, 0:W]; _V[H, W] = (((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2).astype(np.float32)[..., None]/2; _V['g', H, W] = np.random.default_rng(1).normal(0, .0042, (4, H, W, 1)).astype(np.float32)
    img = img*(1-gelap_tepi*_V[H, W]); m = img > .75; img = np.where(m, .75+.25*(1-np.exp(-(img-.75)/.25*.9)), img); return np.clip(_LUT[np.clip(img*4096, 0, 4096).astype(np.int32)]+_V['g', H, W][benih % 4], 0, 1)
def simpan(im, f): cv2.imwrite(f, (np.clip(im, 0, 1)*255+.5).astype(np.uint8)[..., ::-1], [1, 95])
if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    siapkan(sys.argv[1], sys.argv[2]); O = []
    for n, k in dict(merkurius={}, venus={}, bumi=dict(putar=-112, miring=20), bulan={}, mars=dict(putar=-40, miring=20), jupiter=dict(miring=3), saturnus=dict(miring=18, condong=16, cincin='saturnus'), uranus=dict(miring=98, condong=8, cincin='tipis'), neptunus=dict(miring=24)).items():
        kam = Kamera(960, 720, pos=(0, 0, 8), sudut=38 if n == 'saturnus' else 28); im = latar(kam); bola(im, kam, n, **k); O.append(akhir(im))
    simpan(np.vstack([np.hstack(O[i:i+3]) for i in (0, 3, 6)]), sys.argv[3]); print('LULUS:', sys.argv[3])
