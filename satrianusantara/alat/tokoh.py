#!/usr/bin/env python3
"""tokoh.py - semua tokoh Satria Nusantara (rancangan asli), dibuat dengan generator skill model-3d-rig.
  M3D=/jalur/model-3d-rig/scripts python3 alat/tokoh.py KELUAR [nama ...]
Tiap tokoh = GLB bertulang 18 (kerangka sama) + klip. Klip bertarung ada di gerak_satria.py."""
import os, sys, math, json, time, glob
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [(os.environ.get("M3D") or os.path.dirname((glob.glob("/root/.claude/skills/**/model-3d-rig/scripts/halus3d.py", recursive=True) + glob.glob("/mnt/**/model-3d-rig/scripts/halus3d.py", recursive=True))[0])), D]
import numpy as np, halus3d as h
from halus3d import *
import orang3d, aksesori3d as ak
from orang3d import orang, UMUR
from gerak3d import klip_orang
from maskot3d import maskot, klip_maskot
from gerak_satria import klip_satria
UMUR.update(satria=dict(H=1.88, hk=.290, kaki=.480, bahu=.215, g=1.10), putri=dict(H=1.72, hk=.285, kaki=.480, bahu=.158, g=.90), gadis=dict(H=1.55, hk=.295, kaki=.462, bahu=.138, g=.86), pria=dict(H=1.72, hk=.295, kaki=.465, bahu=.182, g=1.04), wanita=dict(H=1.62, hk=.290, kaki=.465, bahu=.152, g=.94),
             sepuh=dict(H=1.62, hk=.295, kaki=.455, bahu=.165, g=1.05), bocah=dict(H=1.20, hk=.300, kaki=.430, bahu=.112, g=.80), buto=dict(H=2.75, hk=.56, kaki=.385, bahu=.40, g=2.15), cakil=dict(H=1.78, hk=.31, kaki=.475, bahu=.185, g=.98), klana=dict(H=2.35, hk=.36, kaki=.480, bahu=.265, g=1.36))
EMAS = "#e9b93c"; POLA_GEO = os.environ.get("POLA") == "1"      # POLA=1: motif kain dipotong ke jaring (untuk Koleksi Model 3D); di game motif digambar shader
def pola(m, bahan, jenis, w2): m.info.setdefault("pola", {})[bahan] = [jenis, w2]
def hexa(h_): return [int(h_[i:i + 2], 16) for i in (1, 3, 5)]
def dasar(m):
    U = m.U; return type("U", (), dict(U, hk=m.K["hk"], c=m.K["c"], r=m.K["r"], q=lambda s_, x, y, z: m.K["c"] + A(x, y, z) * m.K["r"], dd=.112 * U["g"]))()
def emas(m): m.warna("emas", EMAS, .32, .75); m.warna("permata", "#c4202f", .2); m.warna("hijau", "#1f8a5b", .2)
def bintang(R, r, n): return [((R if i % 2 == 0 else r) * math.sin(math.pi * i / n), (R if i % 2 == 0 else r) * math.cos(math.pi * i / n)) for i in range(2 * n)]

def jamang(m, tinggi=.17, puncak=5, sumping=True):
    """Mahkota rendah wayang: gelang emas dengan gerigi di dahi, permata, dan sumping di telinga."""
    u = dasar(m); hk = u.hk; P = m.permukaan(h=hk * .020, segitiga=2400, kaku="kepala", nama="jamang"); y = u.c[1] + hk * .20; R = u.r[0] + hk * .06; Rz = (u.r[2] + hk * .06) / R; z0 = u.c[2] - hk * .01
    P.tambah(bubut([(R, 0), (R * 1.05, .10 * hk), (R * 1.0, .10 * hk), (R * .95, 0)], (0, y, z0), (-8, 0, 0), hk * .012, Rz), None, "emas", 0)
    for i in range(puncak):
        a = math.radians((i - (puncak - 1) / 2) * 30); t = tinggi * (1.25 - .16 * abs(i - (puncak - 1) / 2)); P.tambah(kapsul((math.sin(a) * R * 1.02, y + .10 * hk, z0 + math.cos(a) * R * Rz * 1.02), (math.sin(a) * R * 1.06, y + (.10 + t) * hk, z0 + math.cos(a) * R * Rz * 1.05), hk * .050, hk * .010, (1, .55)), None, "emas", hk * .02)
        P.tambah(bola((math.sin(a) * R * 1.09, y + .085 * hk, z0 + math.cos(a) * R * Rz * 1.09), hk * .030), None, "permata" if i % 2 == puncak // 2 % 2 else "hijau", 0)
    if sumping:
        for sd in (-1, 1): P.tambah(tabung([u.q(sd * 1.04, -.02, -.10), u.q(sd * 1.22, .30, -.34), u.q(sd * 1.26, .66, -.52), u.q(sd * 1.14, .98, -.56)], [hk * .055, hk * .060, hk * .045, hk * .012]), None, "emas", hk * .02); P.tambah(bola(u.q(sd * 1.06, -.10, -.04), hk * .045), None, "permata", 0)
def gelung_supit(m, besar=1.0):
    """Gelung supit urang: rambut melengkung ke atas seperti capit udang, dengan garuda mungkur emas di belakang."""
    u = dasar(m); hk = u.hk * besar; q = u.q; P = m.permukaan(h=hk * .026, segitiga=3400, kaku="kepala", nama="gelung")
    P.tambah(elips(q(0, .15, -.86), (hk * .27, hk * .30, hk * .20)), None, "rambut", 0)
    P.tambah(tabung(lengkung([q(0, .0, -1.05), q(0, .52, -1.62), q(0, 1.25, -1.60), q(0, 1.72, -1.02), q(0, 1.70, -.42), q(0, 1.45, -.22)], 12), [hk * v for v in np.interp(np.linspace(0, 1, 12), [0, .35, .7, 1], [.20, .165, .11, .03])]), None, "rambut", hk * .05)
    P.tambah(tabung(lengkung([q(0, .9, -1.62), q(0, 1.18, -1.12), q(0, 1.10, -.70)], 7), [hk * v for v in np.linspace(.10, .025, 7)]), None, "rambut", hk * .05)
    G = m.permukaan(h=hk * .020, segitiga=2200, kaku="kepala", nama="garuda"); c = q(0, .22, -1.62)
    G.tambah(pelat(halus2([(0, .34), (.10, .16), (.34, .22), (.27, .02), (.36, -.10), (.16, -.12), (0, -.30), (-.16, -.12), (-.36, -.10), (-.27, .02), (-.34, .22), (-.10, .16)], 2) * hk * .72, hk * .030, c + A(0, 0, hk * .06), (12, 180, 0)), None, "emas", 0); G.tambah(bola(c + A(0, .03 * hk, -.01 * hk), hk * .06), None, "permata", 0)
    G.tambah(torus(q(0, .62, -1.60), hk * .165, hk * .030, (38, 0, 0)), None, "emas", 0)
def praba(m, skala=1.0):
    """Praba: hiasan punggung berbentuk sayap api."""
    u = dasar(m); s = u.s * skala; P = m.permukaan(h=.0085 * s, segitiga=3600, kaku="badan", nama="praba"); y, z = u.yb - u.T * .22, -u.dd - .030 * s
    for sd in (-1, 1):
        W = halus2([(0, -.14), (.10, -.17), (.20, -.10), (.36, -.12), (.31, .00), (.43, .06), (.33, .13), (.40, .26), (.26, .24), (.25, .38), (.13, .28), (.04, .36), (0, .20)], 2) * [sd, 1] * s; P.tambah(pelat(W if sd > 0 else W[::-1], .009 * s, (0, y, z), (-6, sd * 16, 0), .005 * s), None, "emas", 0)
        I = halus2([(.05, -.08), (.18, -.05), (.25, .02), (.22, .16), (.14, .18), (.05, .15)], 2) * [sd, 1] * s; P.cat(pelat(I if sd > 0 else I[::-1], .3, (0, y, z), (-6, sd * 16, 0)), "merah", ["emas"], 1)
    P.tambah(elips((0, y + .02 * s, z), (.05 * s, .10 * s, .022 * s)), None, "emas", .01 * s); P.tambah(bola((0, y + .03 * s, z - .02 * s), .022 * s), None, "permata", 0)
def gelang(m, atas=True, kaki=True, warna="emas", besar=1.0):
    u = dasar(m); s, g = u.s, u.g; P = m.permukaan(h=.0062 * s, segitiga=3000, nama="gelang")
    for n, sd in (("kanan", -1), ("kiri", 1)):
        b1, b2, b3 = m.sendi[n]; d = (b3 - b2) / np.linalg.norm(b3 - b2); R = arah(d); r = .040 * g * besar; f = lambda t: b2 + (b3 - b2) * t
        P.tambah(silinder(f(.60), f(.94), r * 1.08, r * .98, .006 * s), f"lengan_bawah_{n}", warna, 0)
        for t in (.62, .92): P.tambah(torus(f(t), r * 1.05, .0075 * s, R), f"lengan_bawah_{n}", warna, .004 * s)
        if atas: e = b1 + (b2 - b1) * .52; Ra = arah(b2 - b1); P.tambah(torus(e, .050 * g * besar, .012 * s, Ra), f"lengan_atas_{n}", warna, 0); P.tambah(kapsul(e + A(sd * .046 * g, 0, 0), e + A(sd * .088 * g, .085 * s, 0), .026 * s, .006 * s, (.6, 1.1)), f"lengan_atas_{n}", warna, .01 * s)
        if kaki: P.tambah(torus((sd * u.lp, u.ya + .030 * s, -.002), .047 * g * besar, .013 * s), f"betis_{n}", warna, 0)
def kalung(m, bulan=True):
    u = dasar(m); s, g = u.s, u.g; P = m.permukaan(h=.0065 * s, segitiga=1800, nama="kalung"); P.ikut = m.Pbaju; f = ak._lapis(m.Pbaju, .010 * s, .007 * s); y = u.yb - .012 * s
    P.tambah(f.dan(Bentuk(lambda X: np.abs(np.hypot(X[..., 0] * .92, (X[..., 1] - y) * 1.02 + .0) - .108 * g) - .020 * s, (-.3, u.yb - .4, -.4), (.3, u.yb + .1, .4))).kurang(kotak((0, 0, -1), (2, 9, .99), .001)), "badan", "emas", 0)
    if bulan: z = ak._depan(m.Pbaju, 0, u.yb - u.T * .30) + .006 * s; P.tambah(pelat(halus2([(-.085, .05), (-.05, -.028), (0, -.056), (.05, -.028), (.085, .05), (.045, .018), (0, .002), (-.045, .018)], 2) * s, .007 * s, (0, u.yb - u.T * .27, z), (-8, 0, 0)), "badan", "emas", 0); P.tambah(bola((0, u.yb - u.T * .31, z + .008 * s), .014 * s), "badan", "permata", 0)
def kain(m, w, motif, y1=.56, lebar=1.16, ujung=True, pinggir="emas"):
    """Kain dodot batik parang sebatas paha + ujung kain depan, bergerak mengikuti kaki."""
    u = dasar(m); s, g, L, lp = u.s, u.g, u.L, u.lp; m.warna("kain", w, .85); m.warna("kain2", motif, .85); P = m.permukaan(h=.0088 * s, segitiga=4200, nama="kain"); yh = L * y1; lb = (lp + .082 * g) * lebar; w1 = lp + .092 * g
    P.tambah(bubut([(w1 * .98, L + u.T * .13), (w1 * 1.02, L), (lb * .97, (L + yh) / 2), (lb, yh + .01), (lb - .014, yh), (lb * .80, yh + .08 * s), (w1 * .80, L)], (0, 0, 0), None, .007, u.dd * 1.22 / w1), "pinggul", "kain", 0)
    if ujung: P.tambah(kotak((0, (L + yh * .72) / 2 + .02, u.dd * 1.42), (.062 * s, (L - yh * .72) / 2, .010 * s), .008 * s, (-3, 0, 0)), "pinggul", "kain", .012 * s)
    p = .17 * s; pola(m, "kain", "parang", motif)
    def parang(X): a = (X[..., 0] + X[..., 2] * .5 + X[..., 1] * 1.0) / p; b = (X[..., 1] - X[..., 0] * .8) / (p * .62); return (np.abs(a - np.round(a)) - .17 - .09 * np.sin(b * TAU)) * p * .8
    lo = A(-1.5, -.2, -1.5); POLA_GEO and P.cat(Bentuk(parang, lo, A(1.5, 3, 1.5)), "kain2", ["kain"], 0)
    getattr(m, "Pbawah", None) and m.Pbawah.cat(Bentuk(lambda X: yh + .012 - X[..., 1], (-2, yh, -2), (2, 3, 2)), "kain", ["bawahan"], .5)      # celana di balik kain ikut sewarna, jadi tidak tampak menembus
    m.rok = dict(P=P, y0=L - .02 * s, y1=yh * (.72 if ujung else 1), lp=lp); m.warna("pinggir", EMAS, .4, .6); P.cat(Bentuk(lambda X: np.abs(X[..., 1] - yh - .014 * s) - .012 * s, lo, A(1.5, 3, 1.5)), "pinggir", None, .5)
def ikat_pinggang(m, w="#8c1f28", besar=1.0):
    u = dasar(m); s, L = u.s, u.L; m.warna("sabuk", w, .7); P = m.permukaan(h=.0075 * s, segitiga=1800, nama="sabuk"); y = L + u.T * .14; w1 = u.lp + .100 * u.g
    P.tambah(bubut([(w1, -.034 * s), (w1 * 1.03, 0), (w1, .034 * s), (w1 * .8, .034 * s), (w1 * .8, -.034 * s)], (0, y, 0), None, .006 * s, u.dd * 1.20 / w1), "pinggul", "sabuk", 0); z = u.dd * 1.22 + .014 * s
    P.tambah(pelat(halus2([(0, .055), (.05, .03), (.085, .04), (.065, 0), (.085, -.04), (.04, -.035), (0, -.07), (-.04, -.035), (-.085, -.04), (-.065, 0), (-.085, .04), (-.05, .03)], 2) * s * besar, .012 * s, (0, y, z)), "pinggul", "emas", 0); P.tambah(bola((0, y, z + .010 * s), .018 * s * besar), "pinggul", "permata", 0)
def sampur(m, w, w2=None, sisi=(-1, 1)):
    """Selendang yang menggantung di pinggul kiri dan kanan."""
    u = dasar(m); s = u.s; m.warna("sampur", w, .7); w2 and m.warna("sampur2", w2, .7)
    for sd in sisi:
        P = m.permukaan(h=.0070 * s, segitiga=900, nama="sampur"); x = sd * (u.lp + .105 * u.g); P.tambah(tabung([(x * .86, u.L + u.T * .12, u.dd * .5), (x, u.L - .03, u.dd * .55), (x * 1.05, u.L * .72, u.dd * .45), (x * 1.08, u.L * .47, u.dd * .40)], [.018 * s, .024 * s, .030 * s, .036 * s]).dan(Bentuk(lambda X: np.abs(X[..., 2] - u.dd * .47 - (X[..., 1] - u.L * .7) * .10) - .008 * s, (-2, 0, -2), (2, 3, 2))), f"paha_{'kiri' if sd > 0 else 'kanan'}", "sampur", 0)
        if w2: P.cat(Bentuk(lambda X: X[..., 1] - u.L * .54, (-2, 0, -2), (2, 3, 2)), "sampur2", None, .5)
def topeng(m, w, mata="#fff3d0", alis="#1c1412", mahkota=True, garang=True, kumis=False, taring=True):
    """Topeng kayu menutup wajah: mata melotot, alis tebal, mulut bergigi. Wajah asli tidak dipakai."""
    u = dasar(m); hk, c, r = u.hk, u.c, u.r; m.wajah = None; m.warna("topeng", w, .45); m.warna("tp_mata", mata, .3); m.warna("tp_hitam", alis, .5); m.warna("tp_gigi", "#fbf6e6", .3); m.warna("tp_bibir", "#7d1118", .4); K = next(p for p in m.P if p.nama == "kepala"); K.C = []
    P = m.permukaan(h=hk * .016, segitiga=5200, kaku="kepala", nama="topeng"); f = ak._lapis_kepala(m, .055 * hk, .030 * hk); P.tambah(f.dan(elips(u.q(0, -.10, .86), (r[0] * 1.03, r[1] * .98, r[2] * .74))), None, "topeng", 0)
    X, Y, Z = c[0], c[1], c[2] + r[2]; P.tambah(elips((X, Y - hk * .09, Z + hk * .07), (hk * .060, hk * .085, hk * .10)), None, "topeng", hk * .05)
    for sd in (-1, 1):
        P.tambah(elips((X + sd * hk * .165, Y + hk * .0, Z - hk * .015), (hk * .095, hk * .085, hk * .06)), None, "topeng", hk * .03); P.cat(cap(X + sd * hk * .165, Y - hk * .005, hk * .080, hk * (.060 if garang else .040), sd * (-10 if garang else 6), c[2]), "tp_mata", None, 2); P.cat(cap(X + sd * hk * .155, Y - hk * .008, hk * .030, hk * .034, 0, c[2]), "tp_hitam", None, 2)
        P.cat(garis_cat([(X + sd * hk * .05, Y + hk * (.075 if garang else .10)), (X + sd * hk * .17, Y + hk * .14), (X + sd * hk * .30, Y + hk * (.175 if garang else .08))], [hk * .020, hk * .030, hk * .008], c[2]), "tp_hitam", None, 1)
        kumis and P.cat(garis_cat([(X + sd * hk * .02, Y - hk * .185), (X + sd * hk * .12, Y - hk * .195), (X + sd * hk * .22, Y - hk * .12)], [hk * .022, hk * .026, hk * .007], c[2]), "tp_hitam", None, 1)
        taring and P.tambah(kapsul((X + sd * hk * .085, Y - hk * .29, Z - hk * .02), (X + sd * hk * .105, Y - hk * .19, Z + hk * .055), hk * .022, hk * .006), None, "tp_gigi", 0)
    P.cat(cap(X, Y - hk * .27, hk * .165, hk * .062, 0, c[2]), "tp_bibir", None, 2); P.cat(kotak((X, Y - hk * .268, Z), (hk * .125, hk * .026, hk), hk * .012), "tp_gigi", None, 2)
    if mahkota: P.tambah(pelat(halus2([(-.30, 0), (-.34, .10), (-.20, .12), (-.12, .24), (0, .34), (.12, .24), (.20, .12), (.34, .10), (.30, 0)], 2) * hk, hk * .022, (X, Y + hk * .20, Z - hk * .10), (-16, 0, 0)), None, "emas", hk * .01); P.tambah(bola((X, Y + hk * .32, Z - hk * .10), hk * .035), None, "permata", 0)
def busur(w="#8a4b1f"): 
    T = [[-.10, -.62, 0], [-.02, -.52, 0], [.055, -.32, 0], [.03, -.10, 0], [0, 0, 0], [.03, .10, 0], [.055, .32, 0], [-.02, .52, 0], [-.10, .62, 0]]
    return {"jenis": "khusus", "tangan": "kiri", "bentuk": [{"jenis": "tabung", "warna": w, "titik": T, "r": [.009, .014, .018, .019, .021, .019, .018, .014, .009]}, {"jenis": "tabung", "warna": "#f4ead0", "titik": [[-.095, -.60, 0], [-.095, 0, 0], [-.095, .60, 0]], "r": .0035}, {"jenis": "bola", "warna": EMAS, "logam": .7, "pos": [-.10, .62, 0], "r": .02}, {"jenis": "bola", "warna": EMAS, "logam": .7, "pos": [-.10, -.62, 0], "r": .02}]}
def kepal(sisi): return {"jenis": "khusus", "tangan": sisi, "bentuk": [{"jenis": "elips", "warna": EMAS, "logam": .7, "pos": [.052, 0, -.004], "ukuran": [.026, .092, .050]}, {"jenis": "bola", "warna": "#c4202f", "pos": [.062, 0, -.004], "r": .011}]}
def golok(p=.52, w="#b9c2c9", lengkung_=.05, gagang="#4a2a18"): return {"jenis": "khusus", "tangan": "kanan", "bentuk": [{"jenis": "kapsul", "warna": gagang, "dari": [0, -.07, 0], "ke": [0, .07, 0], "r": .018}, {"jenis": "bola", "warna": EMAS, "logam": .7, "pos": [0, .085, 0], "r": .028}, {"jenis": "pelat", "warna": w, "logam": .7, "kasar": .3, "poli": [[-.018, .09], [.022, .09], [.040, p * .7], [.045 + lengkung_, p * .92], [lengkung_, p + .06], [-.014, p * .8]], "tebal": .007}]}
def keris(p=.42, w="#cfd6dc", sisi="kanan"):
    n = 9; kn = [[.020 * (1 - i / n * .75) + .012 * math.sin(i * 1.5), .08 + p * i / n] for i in range(n)]; kr = [[-.020 * (1 - i / n * .75) + .012 * math.sin(i * 1.5), .08 + p * i / n] for i in range(n)][::-1]; return {"jenis": "khusus", "tangan": sisi, "bentuk": [{"jenis": "tabung", "warna": "#5a3018", "titik": [[0, -.08, 0], [.008, -.02, 0], [0, .06, 0]], "r": [.020, .015, .015]}, {"jenis": "elips", "warna": EMAS, "logam": .7, "pos": [0, .075, 0], "ukuran": [.10, .030, .04]}, {"jenis": "pelat", "warna": w, "logam": .75, "kasar": .25, "poli": kn + [[0, .10 + p]] + kr, "tebal": .006}]}
def tombak(): return {"jenis": "khusus", "tangan": "kanan", "bentuk": [{"jenis": "kapsul", "warna": "#6b3f1f", "dari": [0, -.85, 0], "ke": [0, .85, 0], "r": .014}, {"jenis": "pelat", "warna": "#cfd6dc", "logam": .7, "kasar": .3, "poli": [[-.02, .86], [.02, .86], [.042, .96], [0, 1.16], [-.042, .96]], "tebal": .009}, {"jenis": "torus", "warna": "#c4202f", "pos": [0, .86, 0], "r": .018, "tebal": .014}]}
def gada(w="#6b4a2c"): return {"jenis": "khusus", "tangan": "kanan", "skala": 1.0, "bentuk": [{"jenis": "kapsul", "warna": w, "dari": [0, -.10, 0], "ke": [0, .30, 0], "r": .020, "r2": .030}, {"jenis": "elips", "warna": w, "pos": [0, .42, 0], "ukuran": [.19, .34, .19], "lebur": .02}, {"jenis": "torus", "warna": "#8d979e", "logam": .7, "pos": [0, .34, 0], "r": .088, "tebal": .013}, {"jenis": "torus", "warna": "#8d979e", "logam": .7, "pos": [0, .50, 0], "r": .086, "tebal": .013}]}

# ================================================================= tokoh
def gatotkaca():
    o = dict(nama="gatotkaca", umur="satria", kelamin="l", kulit="#c98a57", rambut=dict(gaya="rapi", warna="#1d1716"), mata="#3a2416", ekspresi="yakin", baju=dict(jenis="rompi", warna="#23242f"), bawahan=dict(jenis="celana", warna="#8c1f28"), sepatu="#c98a57", aksesori=["kumis"], alat=[kepal("kanan"), kepal("kiri")]); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6); u = dasar(m)
    b = m.Pbaju; y = u.yb - u.T * .46; b.cat(pelat(bintang(.074 * u.s, .034 * u.s, 8), .4, (0, y, .4)), "emas", ["baju"], 1); b.cat(cap(0, y, .020 * u.s, .020 * u.s, 0, 0), "permata", ["emas"], 2)
    jamang(m, .17, 5); gelung_supit(m); praba(m, .92); gelang(m); kalung(m, False); kain(m, "#5b3420", "#d9a94e", .60, 1.13); ikat_pinggang(m, "#8c1f28", 1.15); return m, o
def srikandi():
    o = dict(nama="srikandi", umur="putri", kelamin="p", kulit="#d9a071", rambut=dict(gaya="sanggul", warna="#1d1716"), mata="#3a2416", ekspresi="yakin", baju=dict(jenis="rompi", warna="#1f7a72"), bawahan=dict(jenis="celana", warna="#2a2d44"), sepatu="#7a4a2a", alat=[busur()]); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6)
    jamang(m, .13, 5); gelang(m, kaki=False); kalung(m, True); kain(m, "#6e3a63", "#e3b04b", .50, 1.26, False); ikat_pinggang(m, "#e3b04b", .8); sampur(m, "#f0c04a", "#c4202f", (1,)); u = dasar(m); s = u.s
    P = m.permukaan(h=.0085 * s, segitiga=1600, kaku="badan", nama="endong"); m.warna("kulit_endong", "#6b3a1e", .7); m.warna("bulu_panah", "#f3f0e2", .7); a, b = A(-.10 * s, u.yb - u.T * .92, -u.dd - .055 * s), A(.10 * s, u.yb + .02 * s, -u.dd - .055 * s); P.tambah(silinder(a, b, .042 * s, .050 * s, .008 * s), None, "kulit_endong", 0)
    for i, (x, z) in enumerate([(-.018, 0), (.016, .014), (.008, -.018)]): P.tambah(kapsul(b + A(x, 0, z) * s, b + A(x + .055, .13, z) * s, .013 * s, .011 * s), None, "bulu_panah", 0)
    return m, o
def timun_mas():
    o = dict(nama="timun_mas", umur="gadis", kelamin="p", kulit="#e0a878", rambut=dict(gaya="kuncir_satu", warna="#241a18", pita="#5fa544"), mata="#3f5a22", ekspresi="senang", baju=dict(jenis="kebaya", warna="#f0c531", lengan="pendek"), bawahan=dict(jenis="celana", warna="#3c6b34"), sepatu="#8a5a34"); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6)
    kain(m, "#4f8f3d", "#f3e08a", .52, 1.30, False); ikat_pinggang(m, "#2f6a35", .7); gelang(m, atas=False, kaki=False); u = dasar(m); s, hk = u.s, u.hk; m.warna("timun", "#6fae3c", .5); m.warna("timun2", "#cfe08a", .5); P = m.permukaan(h=hk * .018, segitiga=1200, kaku="kepala", nama="jepit")
    P.tambah(tabung([u.q(.55, .86, .52), u.q(.78, .72, .40), u.q(.94, .52, .26)], [hk * .055, hk * .068, hk * .050]), None, "timun", 0); P.tambah(elips(u.q(.50, .92, .56), (hk * .05, hk * .02, hk * .05)), None, "bunga_kuning", 0) if m.warna("bunga_kuning", "#ffd23c", .6) else 0
    R = m.permukaan(h=hk * .022, segitiga=2600, kaku="kepala", nama="kepang"); jl = lengkung([u.q(0, .10, -.96), u.q(0, -.40, -1.28), u.q(0, -1.15, -1.22), u.q(0, -2.0, -1.02), u.q(0, -2.75, -.92)], 15)
    for i, p in enumerate(jl): R.tambah(elips(p, (hk * (.115 - .004 * i), hk * .085, hk * (.085 - .002 * i)), (0, 0, 24 if i % 2 else -24)), None, "rambut", hk * .025)
    for i in (1, 13): R.tambah(torus(jl[i], hk * .10, hk * .030, (6, 0, 0)), None, "timun", 0)
    Q = m.permukaan(h=.0085 * s, segitiga=1500, nama="kantong"); m.warna("kantong", "#a8703c", .85); x = u.lp + .13 * u.g; Q.tambah(elips((x, u.L - .035 * s, .01), (.058 * s, .072 * s, .062 * s)), "pinggul", "kantong", 0); Q.tambah(torus((x, u.L + .028 * s, .01), .030 * s, .010 * s), "pinggul", "merah", .005 * s)
    T = m.permukaan(h=.0075 * s, segitiga=1200, nama="tali"); T.ikut = m.Pbaju; f = ak._lapis(m.Pbaju, .010 * s, .006 * s); T.tambah(f.dan(Bentuk(lambda X: np.abs((X[..., 0] * .74 + (X[..., 1] - (u.yb - u.T * .5)) * .67)) - .014 * s, (-1, u.L, -1), (1, u.yb + .1, 1))), "badan", "kantong", 0); return m, o
def paman_sabda():
    o = dict(nama="paman_sabda", umur="sepuh", kelamin="l", gemuk=1.22, kulit="#cf9466", rambut=dict(gaya="rapi", warna="abu"), ekspresi="senang", baju=dict(jenis="kemeja", warna="#7a5a3c"), bawahan=dict(jenis="kain", warna="#4a2f22"), sepatu="#6b4a2f", topi=dict(jenis="blangkon", warna="#3d2a20"), aksesori=["kumis", dict(jenis="tas_punggung", warna="#a8703c"), "sabuk"]); m = orang(o); emas(m); u = dasar(m); m.warna("lurik", "#d9c08a", .85)
    pola(m, "baju", "lurik", "#d9c08a"); pola(m, "bawahan", "kawung", "#c9a15a"); POLA_GEO and m.Pbaju.cat(Bentuk(lambda X: np.abs((X[..., 0] + X[..., 2] * .3) / (.030 * u.s) - np.round((X[..., 0] + X[..., 2] * .3) / (.030 * u.s))) * .030 * u.s - .0042 * u.s, (-2, 0, -2), (2, 3, 2)), "lurik", ["baju"], .5); return m, o
def ratu():
    o = dict(nama="ratu", umur="putri", kelamin="p", kulit="#dba676", rambut=dict(gaya="sanggul", warna="#1d1716"), ekspresi="biasa", baju=dict(jenis="kebaya", warna="#8c1f38"), bawahan=dict(jenis="kain", warna="#5b2f1c"), sepatu="#c98a3a", topi=dict(jenis="mahkota")); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6); pola(m, "bawahan", "kawung", "#e3b04b"); kalung(m, True); ikat_pinggang(m, "#e3b04b", 1.0); sampur(m, "#e3b04b", "#1f8a5b"); gelang(m, atas=False, kaki=False); return m, o
def patih():
    o = dict(nama="patih", umur="pria", kelamin="l", kulit="sawo", rambut=dict(gaya="rapi", warna="hitam"), ekspresi="marah", baju=dict(jenis="jaket", warna="#2a2d44"), bawahan=dict(jenis="kain", warna="#5b3420"), sepatu="#3a2a22", topi=dict(jenis="peci", warna="#8c1f28"), aksesori=["kumis", "janggut"]); m = orang(o); emas(m); pola(m, "bawahan", "parang", "#d9a94e"); kalung(m, True); ikat_pinggang(m, "#c4202f", 1.0); return m, o
def abah():
    o = dict(nama="abah", umur="sepuh", kelamin="l", kulit="sawo", rambut=dict(gaya="rapi", warna="putih"), ekspresi="senang", baju=dict(jenis="kemeja", warna="#26262c"), bawahan=dict(jenis="celana", warna="#26262c"), sepatu="#cf9466", topi=dict(jenis="blangkon", warna="#e9e2d0"), aksesori=["janggut", dict(jenis="sabuk", warna="#4f7a3c")], alat=[{"jenis": "tongkat", "warna": "#7a5230"}]); m = orang(o); emas(m); return m, o
def resi():
    o = dict(nama="resi", umur="sepuh", kelamin="l", kulit="#c98a57", rambut=dict(gaya="panjang", warna="putih"), ekspresi="senang", baju=dict(jenis="gamis", warna="#f1ead8"), sepatu="#8a5a34", aksesori=["janggut", "kumis"]); m = orang(o); emas(m); ikat_pinggang(m, "#e09a2c", .7); return m, o
W = lambda **k: (lambda: (orang(k), k))
WARGA = dict(
    petani=dict(umur="pria", kelamin="l", kulit="sawo", baju=dict(jenis="kemeja", warna="#4f6f9a"), bawahan=dict(jenis="celana_pendek", warna="#3a3a44"), sepatu="#cf9466", topi="caping", ekspresi="senang"),
    ibu=dict(umur="wanita", kelamin="p", kulit="sawo", rambut=dict(gaya="sanggul"), baju=dict(jenis="kebaya", warna="#d98a4a"), bawahan=dict(jenis="kain", warna="#5b3420"), sepatu="#8a5a34", ekspresi="senang"),
    pembatik=dict(umur="wanita", kelamin="p", kulit="kuning", rambut=dict(gaya="sanggul"), baju=dict(jenis="kemeja", warna="#274b7a"), bawahan=dict(jenis="kain", warna="#8a3a2a"), sepatu="#8a5a34", ekspresi="senang"),
    anak_l=dict(umur="bocah", kelamin="l", kulit="sawo", baju=dict(jenis="kaos", warna="#d9d0b8"), bawahan=dict(jenis="celana_pendek", warna="#8a4b2d"), sepatu="#cf9466", topi=dict(jenis="blangkon", warna="#5b3a24"), ekspresi="senang"),
    anak_p=dict(umur="bocah", kelamin="p", kulit="kuning", rambut=dict(gaya="kuncir", pita="#e0483e"), baju=dict(jenis="kaos", warna="#e58aa0"), bawahan=dict(jenis="rok", warna="#6e3a63"), sepatu="#cf9466", ekspresi="senang"),
    prajurit=dict(umur="pria", kelamin="l", kulit="sawo", tinggi=1.78, baju=dict(jenis="rompi", warna="#a3202b"), bawahan=dict(jenis="celana", warna="#2f3a57"), sepatu="#6b4a2f", topi=dict(jenis="blangkon", warna="#2f2320"), aksesori=["kumis", dict(jenis="sabuk", warna="#e3b04b")], alat=[tombak()], ekspresi="biasa"),
    dalang=dict(umur="sepuh", kelamin="l", kulit="kuning", rambut=dict(gaya="rapi", warna="abu"), baju=dict(jenis="jaket", warna="#1f2a3a"), bawahan=dict(jenis="kain", warna="#6b3a1e"), sepatu="#3a2a22", topi=dict(jenis="blangkon", warna="#5b3a24"), aksesori=["kumis"], ekspresi="senang"),
    nelayan=dict(umur="pria", kelamin="l", kulit="gelap", baju=dict(jenis="kaos", warna="#e9e2d0"), bawahan=dict(jenis="celana_pendek", warna="#2f5a6a"), sepatu="#96603c", topi="topi_jerami", ekspresi="senang"))
def warga(n):
    def f():
        o = dict(nama=n, **WARGA[n]); m = orang(o); emas(m); n == "pembatik" and pola(m, "baju", "mega", "#e9dfc3")
        if WARGA[n]["bawahan"]["jenis"] == "kain": pola(m, "bawahan", "kawung", "#d9b070")
        return m, o
    return f
def topeng_prajurit(nama="topeng_prajurit", w="#b3202c", baju="#2b2438", alat=None):
    def f():
        o = dict(nama=nama, umur="pria", kelamin="l", kulit="#a86f48", tinggi=1.78, rambut=dict(gaya="panjang", warna="#1d1716"), baju=dict(jenis="rompi", warna=baju), bawahan=dict(jenis="celana", warna="#1f1b2a"), sepatu="#3a2a22", alat=[alat or golok()]); m = orang(o); emas(m); topeng(m, w); gelang(m, kaki=False, warna="emas"); kain(m, "#3a2a4a", "#8a6ab0", .60, 1.16, True); ikat_pinggang(m, w, .8); return m, o
    return f
def cakil():
    o = dict(nama="cakil", umur="cakil", kelamin="l", kulit="#c9703a", rambut=dict(gaya="panjang", warna="#1d1716"), ekspresi="marah", mata="#7a1016", baju=dict(jenis="rompi", warna="#7a1f2a"), bawahan=dict(jenis="celana", warna="#234a5a"), sepatu="#c9703a", alat=[keris(.40), keris(.40, sisi="kiri")]); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6); u = dasar(m); hk = u.hk; K = next(p for p in m.P if p.nama == "kepala"); m.warna("taring", "#fff6dc", .3)
    K.tambah(elips(u.q(0, -.66, .92), (hk * .20, hk * .10, hk * .17)), "kepala", "kulit", hk * .10); K.tambah(elips(u.q(0, -.10, 1.06), (hk * .075, hk * .075, hk * .10)), "kepala", "kulit", hk * .06); P = m.permukaan(h=hk * .014, segitiga=900, kaku="kepala", nama="taring")
    for x, t in ((0, .24), (-.45, .11), (.45, .11)): P.tambah(kapsul(u.q(x * .62, -.58, 1.24 - abs(x) * .22), u.q(x * .66, -.58 + t * 2, 1.30 - abs(x) * .2), hk * .030, hk * .008), None, "taring", 0)
    jamang(m, .14, 5); gelung_supit(m, .86); gelang(m); kalung(m, False); kain(m, "#4a2f5a", "#e3b04b", .56, 1.18); ikat_pinggang(m, "#e3b04b", .9); return m, o
def buto_ijo():
    o = dict(nama="buto_ijo", umur="buto", kelamin="l", kulit="#6fa03a", rambut=dict(gaya="panjang", warna="#2a1a16"), ekspresi="marah", mata="#a3202b", baju=dict(jenis="bulu", warna="#6fa03a"), bawahan="tanpa", sepatu="#5d8a30", alat=[{**gada(), "skala": 1.35}]); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6); u = dasar(m); s, hk = u.s, u.hk; m.warna("taring", "#fff6dc", .3); m.warna("perut", "#93bd58", .7)
    m.Pbaju.tambah(elips((0, u.yb - u.T * .66, .10 * s), (.215 * s, .20 * s, .20 * s)), "badan", "baju", .10 * s); m.Pbaju.cat(cap(0, u.yb - u.T * .62, .15 * s, .17 * s, 0, .05), "perut", ["baju"], 1); K = next(p for p in m.P if p.nama == "kepala"); K.tambah(elips(u.q(0, -.12, 1.04), (hk * .10, hk * .075, hk * .085)), "kepala", "kulit", hk * .05); P = m.permukaan(h=hk * .014, segitiga=900, kaku="kepala", nama="taring")
    for sd in (-1, 1): P.tambah(kapsul(u.q(sd * .30, -.62, .92), u.q(sd * .36, -.26, 1.10), hk * .034, hk * .008), None, "taring", 0); P.tambah(tabung([u.q(sd * .55, .80, .45), u.q(sd * .72, 1.06, .52), u.q(sd * .66, 1.26, .66)], [hk * .055, hk * .040, hk * .010]), None, "taring", 0)
    kain(m, "#26262c", "#e9e2d0", .56, 1.10, True); ikat_pinggang(m, "#a3202b", 1.6); gelang(m, kaki=True, besar=1.12); return m, o
def klana():
    o = dict(nama="klana", umur="klana", kelamin="l", kulit="#a86f48", rambut=dict(gaya="panjang", warna="#1d1716"), baju=dict(jenis="kemeja", warna="#8c1420"), bawahan=dict(jenis="celana", warna="#23242f"), sepatu="#5a3018", alat=[{**keris(.52, "#ffd76a"), "skala": 1.5}]); m = orang(o); emas(m); m.warna("merah", "#a3202b", .6); topeng(m, "#c81f28", kumis=True, taring=False, garang=True); jamang(m, .34, 7); praba(m, 1.05); gelang(m, kaki=True, besar=1.28, atas=False); kalung(m, True); kain(m, "#4a2418", "#e3b04b", .52, 1.22); ikat_pinggang(m, "#e3b04b", 1.3); sampur(m, "#f0c04a", "#c4202f"); return m, o
def kancil():
    o = dict(nama="kancil", hewan="kancil", baju=dict(jenis="rompi", warna="#1f7a72"), bawahan=dict(jenis="celana_pendek", warna="#7a3f28"), aksesori=[]); o = dict(o); m = maskot(o); return m, o
def topeng_layang():
    """Topeng terbang: topeng kayu ungu dengan rumbai dan rahang yang membuka."""
    m = Model("topeng_layang", lentur=.05); m.info = dict(tinggi=.9, jenis="benda"); m.tulang("akar", None, (0, 0, 0)); m.tulang("badan", "akar", (0, .9, 0)); m.tulang("rahang", "badan", (0, .78, -.05)); emas(m)
    for n in range(5): x = (n - 2) * .13; m.tulang(f"rumbai{n}a", "badan", (x, .66, -.10)); m.tulang(f"rumbai{n}b", f"rumbai{n}a", (x * 1.05, .44, -.13))
    for n, w in (("topeng", "#5a2f8a"), ("putih", "#fff3d0"), ("hitam", "#1c1412"), ("bibir", "#c4202f"), ("rumbai", "#c4202f"), ("rumbai_b", "#f0c04a")): m.warna(n, w, .5)
    m.warna("nyala", "#ffdf7a", .3, 0, "#ffb52e"); P = m.permukaan(h=.012, segitiga=5200, nama="topeng"); f = elips((0, .95, 0), (.27, .34, .17)).kurang(elips((0, .95, -.07), (.24, .31, .16))).kurang(kotak((0, .52, 0), (1, .20, 1), .002)); P.tambah(f, "badan", "topeng", 0); P.tambah(elips((0, .90, .17), (.05, .075, .07)), "badan", "topeng", .04)
    R = m.permukaan(h=.011, segitiga=1500, kaku="rahang", nama="rahang"); R.tambah(elips((0, .72, .015), (.18, .10, .145)).kurang(elips((0, .79, -.02), (.15, .11, .125))), None, "topeng", 0)
    for sd in (-1, 1):
        P.tambah(elips((sd * .115, .985, .135), (.080, .066, .045)), "badan", "topeng", .02); P.cat(cap(sd * .115, .985, .062, .048, sd * -14, 0), "nyala", None, 2); P.cat(cap(sd * .108, .982, .018, .026, 0, 0), "hitam", None, 2); P.cat(garis_cat([(sd * .03, 1.045), (sd * .12, 1.085), (sd * .22, 1.115)], [.016, .024, .007], 0), "putih", None, 1); P.tambah(tabung([(sd * .20, 1.18, .02), (sd * .30, 1.32, .02), (sd * .27, 1.46, .05)], [.05, .036, .008]), "badan", "emas", .02)
        R.tambah(kapsul((sd * .085, .765, .125), (sd * .10, .87, .165), .018, .005), None, "putih", 0); P.tambah(kapsul((sd * .045, .745, .14), (sd * .045, .70, .15), .016, .006), "badan", "putih", 0)
    P.tambah(pelat(halus2([(-.17, 0), (-.14, .12), (0, .24), (.14, .12), (.17, 0)], 2), .016, (0, 1.20, .07), (-14, 0, 0)), "badan", "emas", .01); P.tambah(bola((0, 1.27, .075), .026), "badan", "permata", 0); Q = m.permukaan(h=.012, segitiga=2600, nama="rumbai")
    for n in range(5): x = (n - 2) * .13; Q.tambah(kapsul((x, .72, -.09), (x * 1.05, .44, -.13), .038, .034, (1, .5)), f"rumbai{n}a", "rumbai" if n % 2 else "rumbai_b", 0); Q.tambah(kapsul((x * 1.05, .44, -.13), (x * 1.1, .16, -.15), .034, .019, (1, .5)), f"rumbai{n}b", "rumbai" if n % 2 else "rumbai_b", .01)
    def rb(t, T, k=1): return {f"rumbai{n}{c}": E(k * (10 + 9 * gel(t, T, n * .13 + (.18 if c == "b" else 0))), 0, 4 * gel(t, T, n * .2)) for n in range(5) for c in "ab"}
    m.gerak("Diam", 3.0, lambda t: {"badan": E(3 * gel(t, 3), 4 * gel(t, 3, .2), 3 * gel(t, 3, .4), (0, .05 * gel(t, 3), 0)), "rahang": E(4 + 3 * gel(t, 1.5)), **rb(t, 1.5)}); m.gerak("Terbang", 1.2, lambda t: {"badan": E(18 + 3 * gel(t, 1.2), 0, 5 * gel(t, 1.2, .3), (0, .04 * gel(t, 1.2), 0)), "rahang": E(6), **rb(t, .6, 2.2)})
    m.gerak("Serang", 1.0, lambda t: {"badan": E(kunci(t, [(0, 0), (.4, -24), (.62, 20), (1.0, 0)]), 0, 0, (0, 0, kunci(t, [(0, 0), (.4, -.12), (.62, .18), (1, 0)]))), "rahang": E(kunci(t, [(0, 4), (.4, 40), (.62, 46), (1.0, 4)])), **rb(t, 1.0, 1.5)}); m.gerak("Kena", .5, lambda t: {"badan": E(kunci(t, [(0, 0), (.12, -34), (.5, 0)]), 0, kunci(t, [(0, 0), (.12, 14), (.5, 0)])), "rahang": E(kunci(t, [(0, 4), (.12, 24), (.5, 4)])), **rb(t, .5, 1)}); return m, None

def ikat_kepala(m, w, w2=None, bulu=(), tanduk=None, simpul=True, tinggi=.16):
    """Ikat kepala daerah: gelang kain di dahi; bulu = [(warna, panjang, sudut)], tanduk = warna penutup kepala bersudut dua (tengkuluk)."""
    u = dasar(m); hk = u.hk; m.warna("ikat", w, .7); w2 and m.warna("ikat2", w2, .5); P = m.permukaan(h=hk * .020, segitiga=2600, kaku="kepala", nama="ikat"); y = u.c[1] + hk * .18; R = u.r[0] + hk * .06; Rz = (u.r[2] + hk * .06) / R; z0 = u.c[2] - hk * .01
    P.tambah(bubut([(R, 0), (R * 1.05, tinggi * .5 * hk), (R * .98, tinggi * hk), (R * .93, 0)], (0, y, z0), (-8, 0, 0), hk * .014, Rz), None, "ikat", 0)
    if w2: P.cat(Bentuk(lambda X: np.abs(X[..., 1] - y - hk * (tinggi * .5) + (X[..., 2] - z0) * -.14) - hk * .022, (-2, 0, -2), (2, 3, 2)), "ikat2", None, .5)
    if simpul:
        for sd in (-1, 1): P.tambah(kapsul((sd * hk * .02, y + tinggi * .5 * hk, z0 + R * Rz * 1.04), (sd * hk * .10, y + (tinggi + .13) * hk, z0 + R * Rz * 1.02), hk * .052, hk * .024, (1, .8)), None, "ikat", hk * .02)
    BL = m.permukaan(h=hk * .018, segitiga=3000, kaku="kepala", nama="bulu") if bulu else None
    for i, (wb, pj, sdt) in enumerate(bulu):
        n = f"bulu{i}"; m.warna(n, wb, .7); a = math.radians(sdt); b = A(math.sin(a) * R * .9, y + tinggi * .6 * hk, z0 - R * Rz * .35 + math.cos(a) * hk * .06); t = b + A(math.sin(a) * pj * .75, math.cos(a) * pj, -.12) * hk; BL.tambah(tabung([b, b + (t - b) * .45, b + (t - b) * .85, t], [hk * .045, hk * .080, hk * .070, hk * .022]), None, n, 0)
    if tanduk:
        m.warna("tanduk", tanduk, .7); Q = m.permukaan(h=hk * .022, segitiga=2600, kaku="kepala", nama="tanduk"); Q.tambah(elips(u.q(0, .62, -.08), (u.r[0] * 1.06, u.r[1] * .62, u.r[2] * 1.06)).dan(Bentuk(lambda X: y + hk * .02 - X[..., 1], (-2, 0, -2), (2, 3, 2))), None, "tanduk", 0)
        for sd in (-1, 1): Q.tambah(tabung(lengkung([u.q(0, 1.02, .02), u.q(sd * .62, 1.12, .02), u.q(sd * 1.18, 1.62, .02)], 9), [hk * v for v in np.linspace(.20, .035, 9)]), None, "tanduk", hk * .05); Q.tambah(bola(u.q(sd * 1.19, 1.66, .02), hk * .045), None, "emas", 0)
def manik(m, W_=("#c4202f", "#f0c04a", "#f6f0e0")):
    """Kalung manik beberapa baris."""
    u = dasar(m); s = u.s; f = ak._lapis(m.Pbaju, .009 * s, .006 * s); P = m.permukaan(h=.0066 * s, segitiga=2200, nama="manik"); P.ikut = m.Pbaju
    for i, w in enumerate(W_): n = f"manik{i}"; m.warna(n, w, .5); y = u.yb - .010 * s; r = (.108 + .034 * i) * u.g; P.tambah(f.dan(Bentuk(lambda X, r=r, y=y: np.abs(np.hypot(X[..., 0] * .92, (X[..., 1] - y) * 1.02) - r) - .011 * s, (-.3, u.yb - .4, -.4), (.3, u.yb + .1, .4))).kurang(kotak((0, 0, -1), (2, 9, .99), .001)), "badan", n, 0)
def raja(n):
    B = dict(
        raja_bali=dict(o=dict(umur="pria", kelamin="l", kulit="sawo", rambut=dict(gaya="rapi"), baju=dict(jenis="jaket", warna="#f4efe2"), bawahan=dict(jenis="kain", warna="#f4efe2"), aksesori=["kumis"]), pola=("bawahan", "poleng", "#1c1a1a"), ikat=dict(w="#f4efe2", w2="#e9b93c"), sabuk="#e3b04b"),
        ratu_sumatra=dict(o=dict(umur="putri", kelamin="p", kulit="kuning", rambut=dict(gaya="sanggul"), baju=dict(jenis="kebaya", warna="#7d1626"), bawahan=dict(jenis="kain", warna="#7d1626")), pola=("bawahan", "titik", "#e9b93c"), ikat=dict(w="#8c1f28", w2="#e9b93c", tanduk="#a3202b", simpul=False), sabuk="#e9b93c"),
        ratu_kalimantan=dict(o=dict(umur="putri", kelamin="p", kulit="kuning", rambut=dict(gaya="panjang"), baju=dict(jenis="rompi", warna="#26262c"), bawahan=dict(jenis="kain", warna="#26262c")), pola=("bawahan", "kawung", "#e0483e"), ikat=dict(w="#c4202f", w2="#f6f0e0", simpul=False, bulu=[("#f4efe2", .95, 0), ("#26262c", .80, -24), ("#26262c", .80, 24), ("#f4efe2", .62, -46), ("#f4efe2", .62, 46)]), manik=("#c4202f", "#f0c04a", "#1f8a5b"), sabuk="#f0c04a"),
        raja_sulawesi=dict(o=dict(umur="pria", kelamin="l", kulit="sawo", rambut=dict(gaya="rapi"), baju=dict(jenis="jaket", warna="#1f5a4a"), bawahan=dict(jenis="kain", warna="#8a2a3c"), topi=dict(jenis="peci", warna="#2a1c18"), aksesori=["kumis"]), pola=("bawahan", "lurik", "#e9b93c"), pita="#e9b93c", sabuk="#e9b93c"),
        ratu_nusa_tenggara=dict(o=dict(umur="wanita", kelamin="p", kulit="sawo", rambut=dict(gaya="sanggul"), baju=dict(jenis="kemeja_pendek", warna="#26262c"), bawahan=dict(jenis="kain", warna="#274b7a")), pola=("bawahan", "parang", "#e0a04a"), ikat=dict(w="#e9b93c", w2="#c4202f", simpul=False, tinggi=.13), manik=("#e9b93c", "#c4202f"), sabuk="#c4202f"),
        raja_maluku=dict(o=dict(umur="pria", kelamin="l", kulit="gelap", rambut=dict(gaya="ikal"), baju=dict(jenis="jaket", warna="#a3202b"), bawahan=dict(jenis="celana", warna="#f4efe2"), aksesori=["janggut"]), ikat=dict(w="#c4202f"), sabuk="#26262c"),
        raja_papua=dict(o=dict(umur="pria", kelamin="l", kulit="#6b412a", rambut=dict(gaya="ikal"), baju=dict(jenis="rompi", warna="#8a5a30"), bawahan=dict(jenis="kain", warna="#c08a4a"), aksesori=["janggut"]), pola=("bawahan", "lurik", "#7a4a24"), ikat=dict(w="#8a4b2d", w2="#f6f0e0", simpul=False, bulu=[("#f0a020", 1.05, 0), ("#e0483e", .92, -20), ("#e0483e", .92, 20), ("#f6d870", .76, -40), ("#f6d870", .76, 40)]), manik=("#f6f0e0", "#c4202f", "#f0c04a"), sabuk="#5b3420"))
    def f():
        b = B[n]; o = dict(nama=n, ekspresi="senang", sepatu="#5b3a24", **b["o"]); m = orang(o); emas(m); "pola" in b and pola(m, *b["pola"]); "ikat" in b and ikat_kepala(m, **b["ikat"])
        if "pita" in b: u = dasar(m); hk = u.hk; m.warna("pita_topi", b["pita"], .3, .7); P = m.permukaan(h=hk * .02, segitiga=1200, kaku="kepala", nama="pita_topi"); R = u.r[0] + hk * .085; P.tambah(bubut([(R * .95, 0), (R * 1.04, 0), (R * 1.03, .13 * hk), (R * .95, .13 * hk)], (0, u.c[1] + hk * .22, u.c[2] - hk * .01), (-8, 0, 0), hk * .012, (u.r[2] + hk * .085) / R), None, "pita_topi", 0)
        manik(m, b["manik"]) if "manik" in b else kalung(m, True); ikat_pinggang(m, b["sabuk"], .8); gelang(m, atas=False, kaki=False); return m, o
    return f
RAJA = ["raja_bali", "ratu_sumatra", "ratu_kalimantan", "raja_sulawesi", "ratu_nusa_tenggara", "raja_maluku", "raja_papua"]

SEMUA = dict(gatotkaca=(gatotkaca, "normal"), srikandi=(srikandi, "normal"), timun_mas=(timun_mas, "normal"), kancil=(kancil, "ringan"), paman_sabda=(paman_sabda, "ringan"), ratu=(ratu, "ringan"), patih=(patih, "ringan"), abah=(abah, "ringan"), resi=(resi, "ringan"), **{n: (warga(n), "ringan") for n in WARGA},
             topeng_prajurit=(topeng_prajurit(), "ringan"), topeng_pemanah=(topeng_prajurit("topeng_pemanah", "#2f5fae", "#24323f", busur("#3a2a22")), "ringan"), cakil=(cakil, "ringan"), buto_ijo=(buto_ijo, "ringan"), klana=(klana, "normal"), topeng_layang=(topeng_layang, "ringan"), **{n: (raja(n), "ringan") for n in RAJA})
if __name__ == "__main__":
    keluar = sys.argv[1]; os.makedirs(keluar, exist_ok=True); import pratinjau as PR; from buat_model import periksa_model; L = PR.Layar(); h.MUTU["asli"] = h.MUTU["normal"]
    for n in sys.argv[2:] or SEMUA:
        f, mutu = SEMUA[n]; h.MUTU["normal"] = {"ringan": (1.30, .50), "normal": (1.0, .80)}[mutu]; t = time.time(); m, o = f()
        if "kaus_kaki" in m.bahan:                                                        # bertelanjang kaki: sepatu, sol, dan kaus kaki sewarna kulit
            a, b = hexa(m.bahan["sepatu"]["w"]), hexa(m.bahan["kulit"]["w"])
            if max(abs(x - y) for x, y in zip(a, b)) < 34 or n == "kancil": [m.bahan[k].update(w=m.bahan["kulit"]["w"]) for k in ("sepatu", "sol", "kaus_kaki")]
            else: m.bahan["sol"]["w"] = m.bahan["sepatu"]["w"]
        m.info.update(versi="1.0.0", jenis=m.info.get("jenis", "orang"))
        if n == "kancil": klip_maskot(m, o)
        elif o is not None: klip_orang(m, o); klip_satria(m, o)
        if not POLA_GEO:                                                                  # motif kecil (blangkon) digambar shader
            for q in m.P:
                if any(c["m"] == "motif" for c in q.C): q.C = [c for c in q.C if c["m"] != "motif"]; pola(m, "topi", "titik", m.bahan["motif"]["w"])
        m.bangun(); p = f"{keluar}/{n}.glb"; r = m.tulis(p); R = periksa_model(m, p); PR.lembar(p, f"{keluar}/{n}_cek.jpg", L, wajah=True); R = [x for x in R if not ("gerak melompat" in x or "menembus lantai" in x and x.split(":")[0] in ("Naik", "Jatuh", "Melayang", "Panjat", "Renang", "Apung", "Kelit", "Terpental"))]; json.dump(dict(nama=n, pola=m.info.get("pola", {}), versi="1.0.0", kecepatan=m.info.get("kecepatan"), laju=m.info.get("laju"), klip=[k[0] for k in m.klip], L=getattr(m, "U", {}).get("L")), open(f"{keluar}/{n}.json", "w")); print("PERBAIKI" if R else "LULUS", n, r["byte"] // 1024, "KB", r["segitiga"], "segitiga", len(m.klip), "klip", f"{time.time() - t:.0f} dtk", *R, flush=True)
    L.tutup()
