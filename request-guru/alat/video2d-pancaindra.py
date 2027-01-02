# video2d-pancaindra.py - adegan video 2D Pancaindra (kelas 1): ikon lima indra, murid yang menunjuk bagian tubuhnya, papan tulis bertahap, kuis bel sekolah.
# Dipakai lewat mesin dari siapkan-video2d.py; fungsi: hook (3 kalimat), indra (6), papan (6), kuis (4; isian durasi_jawab > 0 = jawaban ditampilkan).
# Tokoh yang harus ada di naskah: Bu Rani (guru_p), Dika (anak_l), Sari (anak_p). Format 16:9 dan 9:16.
import math, sys
import tokoh as TK, pustaka as PS
from cine import *
from gm import JUDUL, LABEL, BACA, terang, gelap, campur, hexa
KL, KLG = "#e2a873", "#b9783f"
I5 = [dict(n="Mata", k="Melihat", w="#3f8fd6", b="#cfe6fb"), dict(n="Telinga", k="Mendengar", w="#f08a24", b="#ffe2bf"), dict(n="Hidung", k="Mencium", w="#3fa25a", b="#cdeed2"), dict(n="Lidah", k="Mengecap", w="#e0526a", b="#ffd5dc"), dict(n="Kulit", k="Meraba", w="#8a62c0", b="#e5d8f7")]

# ------------------------------------------------------------ ikon 5 indra (kotak 100 unit, pusat (0,0))
def ik_mata(p):
    p.garis([(-38, -27), (-12, -40), (18, -39), (40, -25)], 6, "#3a2a22")
    al = lambda: p._lengkung([(-46, 4, "s"), (-22, -19), (4, -24), (28, -17), (46, 4, "s"), (26, 21), (0, 27), (-26, 21)])
    al(); p._cat("#ffffff")
    p.dalam(al, lambda: (p.elips(0, 1, 22, isi="#7a4a2a"), p.elips(0, 1, 11.5, isi="#1d1512", garis=False, bayang=False), p.elips(7.5, -8, 5.6, isi="#ffffff", garis=False, bayang=False), p.elips(-7, 9, 2.8, isi="#ffffff", garis=False, bayang=False)))
    for a, b in (((-40, -5), (-50, -14)), ((-27, -16), (-33, -27)), ((27, -18), (34, -28)), ((40, -6), (50, -14))): p.garis([a, b], 3.6, "#3a2a22")
def ik_telinga(p):
    p.bentuk([(-20, -10), (-14, -34), (6, -45), (27, -36), (34, -12), (25, 10), (13, 24), (6, 40), (-8, 45), (-18, 34), (-17, 14)], KL)
    p.garis([(-7, -12), (-2, -27), (9, -32), (20, -24), (22, -8), (14, 8), (5, 18), (2, 29)], 4, KLG)
    p.garis([(-8, 6), (-1, -2), (7, -8), (9, -17), (4, -20)], 4, KLG); p.elips(-6, 13, 4.6, 6, "#8f5629", garis=False, bayang=False)
def ik_hidung(p):
    p.bentuk([(-9, -42), (0, -45), (9, -42), (12, -18), (19, -2), (35, 10), (37, 26), (22, 33), (0, 37), (-22, 33), (-37, 26), (-35, 10), (-19, -2), (-12, -18)], KL)
    p.garis([(-22, 9), (-27, 18), (-22, 27)], 3.6, KLG); p.garis([(22, 9), (27, 18), (22, 27)], 3.6, KLG)
    for q in (-1, 1): p.elips(q * 11.5, 26, 7.2, 4.6, "#7a4523", garis=False, bayang=False, rot=q * -12)
    p.garis([(4, -34), (6, -14)], 4.4, terang(KL, .5))
def ik_lidah(p):
    m = lambda: p._lengkung([(-44, -24, "s"), (-20, -28), (0, -25), (20, -28), (44, -24, "s"), (34, 2), (0, 16), (-34, 2)])
    m(); p._cat("#8c2533"); p.dalam(m, lambda: p.kotak(-46, -34, 92, 17, 5, "#ffffff", bayang=False))
    p.bentuk([(-22, -4), (0, -8), (22, -4), (25, 20), (15, 39), (0, 44), (-15, 39), (-25, 20)], "#f0788a"); p.garis([(0, 0), (0, 27)], 3.6, "#c94d63")
    for x, y in ((-12, 12), (-9, 26), (12, 12), (9, 26)): p.elips(x, y, 2, isi="#f9aab6", garis=False, bayang=False)
def ik_kulit(p):
    for x1, y1, x2, y2, r in ((-15, 2, -23, -27, 7.2), (-5, -2, -8, -37, 7.4), (7, -2, 8, -36, 7.3), (17, 3, 23, -25, 6.6)): p.kapsul(x1, y1, x2, y2, r, r * .92, KL)
    p.kapsul(-16, 24, -37, 3, 9, 7, KL); p.bentuk([(-22, 0), (0, -6), (22, 0), (24, 20), (17, 38), (0, 43), (-17, 38), (-24, 20)], KL)
    p.elips(0, 15, 19, 20, KL, garis=False, bayang=False)
    p.garis([(-15, 14), (-2, 11), (13, 14)], 2.8, KLG); p.garis([(-12, 25), (0, 20), (12, 24)], 2.8, KLG)
IK = [ik_mata, ik_telinga, ik_hidung, ik_lidah, ik_kulit]

def taruh(kv, fn, x, y, z, k=1.0, rot=0, **o):
    """Gambar fn (pusat (0,0), 100 unit) berpusat di (x, y) setinggi z px."""
    if k <= 0.01: return
    c = kv.c; c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); kv.objek(fn, 0, 0, z, tepi=max(2.2, z / 62), **o); c.restore()
def lencana(kv, i, x, y, d, k=1.0, isi=None, kabur_=False, rot=0):
    """Ikon indra di dalam lingkaran putih bertepi warna."""
    if k <= .01: return
    c = kv.c; c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); p = kv.pena(1); c.save(); c.translate(d * .02, d * .045); p.elips(0, 0, d / 2, isi="#1c3a33", garis=False, bayang=False, alpha=.22); c.restore()
    c.new_path(); c.arc(0, 0, d / 2, 0, 7); c.set_source_rgb(*hexa(isi or "#ffffff")); c.fill_preserve(); c.set_source_rgb(*hexa(I5[i]["w"])); c.set_line_width(d * .07); c.stroke(); kv.objek(IK[i], 0, 0, d * .70, tepi=max(2, d / 78)); c.restore()
def obj(kv, n, x, y, z, k=1.0, rot=0):
    """Objek pustaka berpusat di (x, y)."""
    if k <= .01: return
    c = kv.c; c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(k, k); PS.tempel(kv, n, 0, 0, z, z); c.restore()
def label(kv, x, y, t, z, w, k=1.0):
    if k <= .01: return
    c = kv.c; l = kv.lebar_teks(t, z, font=JUDUL) + z * 1.1; c.save(); c.translate(x, y); c.scale(k, k); kv.kotak(-l / 2, -z * .78, l, z * 1.56, z * .78, "#ffffff", w, max(3, z * .10)); kv.teks(0, z * .34, t, z, gelap(w, .25), font=JUDUL); c.restore()
def muncul(t, a, b=9e9, d=.45):
    """0 -> 1 (memantul) pada a, kembali 0 pada b."""
    return pantul(t, a, d) * (1 - halus((t - b) / .28)) if t > a else 0

# ------------------------------------------------------------ benda tambahan
def kue_bolu(p):
    """Kue bolu hangat di piring (kaki di y=0, tinggi ±62)."""
    p.elips(0, -6, 62, 9, "#ffffff"); p.elips(0, -8, 46, 5.5, "#dfe8f0", garis=False, bayang=False)
    p.bentuk([(-46, -14), (-45, -38), (-37, -52), (-18, -58), (0, -60), (18, -58), (37, -52), (45, -38), (46, -14), (30, -7), (0, -5), (-30, -7)], "#d98f45")
    p.bentuk([(-46, -36), (-38, -54), (-18, -61), (0, -63), (18, -61), (38, -54), (46, -36), (41, -25), (33, -35), (23, -23), (12, -34), (0, -22), (-12, -33), (-23, -24), (-33, -34), (-41, -26)], "#7b4426")
    p.elips(0, -52, 13, 4.6, "#552c17"); [p.elips(x, y, 2.1, 1.5, w, garis=False, bayang=False) for x, y, w in ((-28, -47, "#ffd45a"), (-16, -54, "#ff8aa0"), (20, -53, "#8fd0ff"), (31, -45, "#ffd45a"), (22, -42, "#ff8aa0"), (-22, -40, "#8fd0ff"), (-6, -43, "#ffd45a"), (8, -42, "#a7e08f"))]
def telur_asin(p):
    p.elips(-20, -8, 24, 31, "#7cc3c4", rot=-14); p.garis([(-32, -24), (-26, -31), (-19, -33)], 4, "#c5ecec")
    for x, y in ((-30, 2), (-14, -22), (-24, -10)): p.elips(x, y, 1.6, isi="#559fa2", garis=False, bayang=False)
    p.elips(18, 10, 30, 25, "#7cc3c4", rot=-8); p.elips(18, 8, 26, 21, "#fffdf6", rot=-8, tepi=p.tepi * .7); p.elips(18, 8, 13.5, 12.5, "#f08c1e"); p.elips(14, 4, 4, 3, "#ffc46a", garis=False, bayang=False)
def bel_sekolah(p, ayun=0):
    c = p.c; p.kotak(-34, -52, 68, 10, 4, "#8a5a34"); c.save(); c.translate(0, -44); c.rotate(math.radians(ayun)); p.garis([(0, 0), (0, 12)], 5, "#7a5a2a"); c.save(); c.translate(0, 72); c.rotate(math.radians(-ayun * .9)); p.garis([(0, -22), (0, 8)], 4.5, "#6b4a22"); p.elips(0, 10, 7.5, isi="#a8741e"); c.restore()
    p.bentuk([(-9, 12), (0, 8), (9, 12), (20, 26), (25, 50), (38, 66, "s"), (0, 72), (-38, 66, "s"), (-25, 50), (-20, 26)], "#f6bb2f"); p.garis([(-30, 60), (0, 65), (30, 60)], 3, "#b67f12"); p.garis([(-11, 24), (-15, 46)], 5, "#ffe59a"); c.restore()
def nada(p, dua=False):
    if dua: p.garis([(-16, 22), (-16, -26)], 6, "#2b3d55"); p.garis([(20, 14), (20, -32)], 6, "#2b3d55"); p.garis([(-16, -24), (20, -31)], 11, "#2b3d55", halus=False); p.elips(-24, 24, 11, 8.5, "#2b3d55", rot=-18, garis=False); p.elips(12, 17, 11, 8.5, "#2b3d55", rot=-18, garis=False)
    else: p.garis([(6, 22), (6, -34)], 6, "#2b3d55"); p.garis([(6, -33), (16, -20), (24, -10)], 8, "#2b3d55"); p.elips(-4, 24, 12, 9, "#2b3d55", rot=-18, garis=False)
def aroma(kv, x0, y0, x1, y1, t, w, lebar, n=3, k=1.0, amp=.05):
    """Gelombang bau mengalir dari (x0,y0) ke (x1,y1)."""
    d = math.dist((x0, y0), (x1, y1)); nx, ny = -(y1 - y0) / d, (x1 - x0) / d; c = kv.c; A = d * amp
    for i in range(n):
        f = (t * .42 + i / n) % 1; a, b = f - .20, f + .06; P = []
        for j in range(19):
            u = a + (b - a) * j / 18
            if 0 <= u <= 1: q = math.sin(u * 19 + i) * A; P.append((x0 + (x1 - x0) * u + nx * q, y0 + (y1 - y0) * u + ny * q - math.sin(u * math.pi) * d * .10))
        if len(P) > 2: c.push_group(); kv.jalur(P, w, lebar); c.pop_group_to_source(); c.paint_with_alpha(min(1, k) * min(1, 4 * f, 5 * (1.06 - f)))

# ------------------------------------------------------------ ruang kelas pastel
def kelas_pastel(kv, W, H, t):
    c = kv.c; lb = W > H; u = min(W, H); yl = H * (.86 if lb else .90); g = cairo.LinearGradient(0, 0, 0, yl); g.add_color_stop_rgb(0, *hexa("#dff3fb")); g.add_color_stop_rgb(1, *hexa("#fdf3dc")); c.set_source(g); c.rectangle(0, 0, W, yl); c.fill()
    for i in range(int(W / (u * .16)) + 2): c.rectangle(i * u * .16, 0, u * .08, yl); c.set_source_rgba(1, 1, 1, .28); c.fill()
    c.set_source_rgb(*hexa("#f3d3a4")); c.rectangle(0, yl, W, H - yl); c.fill(); c.set_source_rgb(*hexa("#d9a86c")); c.rectangle(0, yl, W, u * .014); c.fill()
    n = 15 if lb else 9; y = lambda x: H * .012 + math.sin(x / W * math.pi) * u * .05; kv.jalur([(W * j / 40, y(W * j / 40)) for j in range(41)], "#c9a06a", u * .005); p = kv.pena(3)
    for i in range(n): x = W * (i + .5) / n; s = u * .034; yy = y(x); r = math.sin(t * 1.6 + i) * s * .10; p.poli([(x - s * .8, yy), (x + s * .8, yy), (x + r, yy + s * 1.7)], ["#f28b82", "#fbc65a", "#8ecf8a", "#7fbbe8", "#c3a0e0"][i % 5])

def papan(kv, x, y, w, h, u):
    c = kv.c; f = u * .022; bayang_kartu(c, x - f, y - f, w + 2 * f, h + 2 * f, f, u); kv.kotak(x - f, y - f, w + 2 * f, h + 2 * f, f * .9, "#b9804a", "#7d5129", max(3, u * .004)); kv.kotak(x, y, w, h, f * .4, "#3d7a5f", "#2c5b46", max(2, u * .003))
    c.save(); c.rectangle(x, y, w, h); c.clip(); [(c.new_path(), c.move_to(x + w * a, y + h * b), c.line_to(x + w * (a + .34), y + h * (b - .10)), c.set_source_rgba(1, 1, 1, .035), c.set_line_width(h * .09), c.stroke()) for a, b in ((.02, .30), (.55, .62), (.18, .92))]; c.restore()
    for q, wq in ((.80, "#ffffff"), (.86, "#ffe27a"), (.92, "#ffb3c1")): kv.kotak(x + w * q, y + h + f * .12, w * .045, f * .52, f * .26, wq, "#8d8d8d", 1.5)
def isi_papan(kv, x, y, w, h, u, K, t, aktif=-1, centang=()):
    """Judul + lima baris: ikon, nama, panah, kegunaan. K[i] = (kemunculan ikon, kemunculan kegunaan)."""
    c = kv.c; jt = h * .155; z = jt * .62; kv.teks(x + w / 2, y + jt * .76, "5 Pancaindra", z, "#fff3b0", font=JUDUL); l = kv.lebar_teks("5 Pancaindra", z, font=JUDUL); kv.jalur([(x + w / 2 - l / 2 + l * j / 16, y + jt * .95 + math.sin(j * 1.3) * z * .03) for j in range(17)], "#ffffff", max(3, u * .005))
    bh = (h - jt - h * .035) / 5; zt = min(bh * .50, w * .067); d = bh * .84; xi, xn = x + w * .035 + d / 2, x + w * .07 + d; xk = x + w * .605; xa = x + w * .450
    for i, q in enumerate(I5):
        a, b = K[i]; yy = y + jt + h * .012 + bh * (i + .5)
        if t < a: continue
        if i == aktif: k = .5 + .5 * math.sin(t * 6); c.save(); kv.kotak(x + w * .015, yy - bh * .47, w * .97, bh * .94, bh * .25, campur("#3d7a5f", q["w"], .55), "#fff3b0", max(3, u * (.005 + .003 * k))); c.restore()
        lencana(kv, i, xi, yy, d, pantul(t, a) * (1 + (.06 * math.sin(t * 7) if i == aktif else 0)))
        wk = masuk(t, a + .12, .5)
        def tulis(tx, xx, warna, k):
            if k <= 0: return
            lw = kv.lebar_teks(tx, zt, font=JUDUL); c.save(); c.rectangle(xx - 4, yy - bh / 2, (lw + 8) * k, bh); c.clip(); kv.teks(xx, yy + zt * .34, tx, zt, warna, rata="kiri", font=JUDUL); c.restore()
        tulis(q["n"], xn, "#ffffff", wk); kp = masuk(t, b, .35)
        if kp > 0: x1 = xa + (xk - xa - w * .03) * kp; kv.jalur([(xa, yy), (x1, yy)], "#fff3b0", zt * .15); kv.jalur([(x1 - zt * .30, yy - zt * .28), (x1, yy), (x1 - zt * .30, yy + zt * .28)], "#fff3b0", zt * .15)
        tulis(q["k"], xk, q["b"], masuk(t, b + .22, .5))

# ------------------------------------------------------------ murid menunjuk bagian tubuhnya
def sasaran(T, P, i, q=1):
    """Titik ujung jari (unit tokoh) untuk indra i."""
    u = T["_u"]; yb = -u["kaki"] - u["torso"] - P["napas"] * .35 + P["y"]; r = u["r"]; hx, hy = P["arah"] * 1.2, yb - 3 - r * .86; a = math.radians(P["kepala"]); X, Y = [(r * .78, r * .34), (r * 1.13, r * .22), (r * .17, r * .44), (r * .40, r * .74), (0, 0)][i]; px, py = X * q, Y - r * .7
    return hx + px * math.cos(a) - py * math.sin(a), hy + r * .7 + px * math.sin(a) + py * math.cos(a), yb
def tangan_ke(T, P, tx, ty, yb, q=1):
    """Posisi tangan (satuan P) supaya ujung telunjuk tepat di (tx, ty)."""
    u = T["_u"]; lb, tr, la = u["lebar"], u["torso"], u["lengan"]; l1, l2 = tr * .62, tr * .62 * .95; L = l2 + la * .7 + la * 1.08 * 2.25 + la * .3; b = (q * lb * .92, yb + 3.2); d = max(abs(l1 - L) + .3, min(l1 + L - .2, math.dist(b, (tx, ty)))); A = math.atan2(ty - b[1], tx - b[0]); g = math.acos(max(-1, min(1, (l1 * l1 + d * d - L * L) / (2 * l1 * d)))); best = None
    for v in (-1, 1):
        e = (b[0] + l1 * math.cos(A + v * g), b[1] + l1 * math.sin(A + v * g)); h = (e[0] + (tx - e[0]) * l2 / L, e[1] + (ty - e[1]) * l2 / L); sk, _ = TK._ik(b, h, l1, l2, q); s = math.dist(sk, e) - .012 * q * e[0]
        if best is None or s < best[0]: best = (s, h)
    h = best[1]; return (h[0] / lb, (h[1] - yb - 2) / tr)
def tunjuk_tepat(T, P, tx, ty, q=1):
    """Cari posisi tangan yang ujung telunjuknya paling dekat (tx, ty) (unit tokoh), dengan siku pilihan mesin."""
    u = T["_u"]; lb, tr, la = u["lebar"], u["torso"], u["lengan"]; yb = -u["kaki"] - tr - P["napas"] * .35 + P["y"]; l1 = tr * .62; l2 = l1 * .95; F = la * .7 + la * 1.08 * 2.25 + la * .3; b = (q * lb * .92, yb + 3.2); best = (9e9, 0, 0)
    def nilai(r, a):
        nonlocal best
        h = (b[0] + r * math.cos(a), b[1] + r * math.sin(a)); sk, h = TK._ik(b, h, l1, l2, q); d = math.atan2(h[1] - sk[1], h[0] - sk[0]); e = math.dist((h[0] + F * math.cos(d), h[1] + F * math.sin(d)), (tx, ty)) + .05 * abs(r - l1 * 1.3)
        if e < best[0]: best = (e, r, a)
    [nilai(l1 * (.35 + .1 * i), math.radians(-120 + 10 * j)) for i in range(17) for j in range(24)]
    for s in (.05, .02, .008): _, r0, a0 = best; [nilai(r0 + l1 * s * i, a0 + s * 1.7 * j) for i in range(-3, 4) for j in range(-3, 4)]
    return (b[0] + best[1] * math.cos(best[2])) / lb, (b[1] + best[1] * math.sin(best[2]) - yb - 2) / tr
def murid(p, T, P, lidah=0.0):
    A = TK.gambar_tokoh(p, T, P)
    if lidah > 0:
        u = T["_u"]; r = u["r"]; yb = -u["kaki"] - u["torso"] - P["napas"] * .35 + P["y"]; hx, hy = P["arah"] * 1.2, yb - 3 - r * .86; c = p.c; c.save(); c.translate(hx, hy + r * .7); c.rotate(math.radians(P["kepala"])); c.translate(-hx, -hy - r * .7); x, y = hx, hy + r * .60; w, h = r * .17, r * .30 * lidah
        p.bentuk([(x - w * .9, y - r * .02), (x, y - r * .05), (x + w * .9, y - r * .02), (x + w, y + h * .6), (x + w * .5, y + h), (x - w * .5, y + h), (x - w, y + h * .6)], "#f0788a"); p.garis([(x, y + r * .02), (x, y + h * .6)], None, "#c94d63"); c.restore()
    return A
RH = ((1.5, 1.1), "rileks")                                                                     # tangan santai

def pose_indra(T, t, i, k, **o):
    """Pose murid untuk indra i; k = 0..1 dari santai ke menunjuk."""
    eks = ["senang", "senyum", "senyum", "senang", "senyum"][i]; P = TK.gerak("diam", t, T, eks, "X", 0); P["ekspresi"] = "senyum" if i != 2 else "bangga"; P["kepala"] = [2.0, -5 + 3 * math.sin(t * 5), 1.0, 2.0, 3.0][i] * k + 1.0 * math.sin(t * 1.3)
    if i == 2: P["kedip"] = max(P["kedip"], k if k > .5 else 0); P["napas"] += 2.2 * k * math.sin(t * 2.4)
    if i == 3: P["mulut"] = "D" if k > .5 else "X"
    P["y"] = -.8 * abs(math.sin(t * 2.5)) if i in (1,) else 0
    if i == 3: P["tr"] = TK._lerp(RH[0], (2.02, .02 + .05 * math.sin(t * 3)), k); P["jr"] = "genggam" if k > .35 else "rileks"
    elif i < 4: tx, ty, yb = sasaran(T, P, i); h = tangan_ke(T, P, tx + 1.2 * math.sin(t * 4.2) * .5, ty, yb); P["tr"] = TK._lerp(RH[0], h, k); P["jr"] = "tunjuk" if k > .35 else "rileks"
    else:                                                                                       # tangan kiri mengelus kelinci, tangan kanan meraba batu
        k2 = o.get("k2", k); P["tl"] = TK._lerp((-1.5, 1.1), (o["gx"][0] + .14 * math.sin(t * 4), o["gy"]), k); P["jl"] = "buka" if k > .35 else "rileks"; P["tr"] = TK._lerp(RH[0], (o["gx"][1] + .10 * math.sin(t * 4 + 1), o["gy"]), k2); P["jr"] = "buka" if k2 > .35 else "rileks"
    return P

# ============================================================ ADEGAN 1: kue hangat
def _tata1(W, H):
    return dict(dika=(W * .23, H * .965, H * .84), guru=(W * .80, H * .965, H * .88), meja=(W * .335, H * .745, W * .30), kue=(W * .485, H * .752, H * .27)) if W > H else dict(dika=(W * .255, H * .865, H * .45), guru=(W * .745, H * .80, H * .475), meja=(W * .30, H * .735, W * .44), kue=(W * .52, H * .742, H * .125))
def bunyi_hook(s): s.sfx += [(.15, "kilau", .6), (s.q[1]["a"] + .1, "pop", 1), (s.q[1]["a"] + 2.9, "pop", 1), (s.q[2]["a"], "kilau", .7)]
def gambar_hook(kv, t, dur, W, H, s):
    c = kv.c; u = min(W, H); lb = W > H; kelas_pastel(kv, W, H, t); L = _tata1(W, H); D, G = s.V.tokoh_ada("Dika"), s.V.tokoh_ada("Bu Rani"); q1, q2 = s.q[1]["a"], s.q[2]["a"]
    bx, by, bw, bh = (W * .27, H * .115, W * .46, H * .285) if lb else (W * .09, H * .125, W * .82, H * .175); papan(kv, bx, by, bw, bh, u); k = pantul(t, .25, .6)
    z = u * (.088 if lb else .098); c.save(); c.translate(bx + bw / 2, by + bh / 2); c.scale(max(k, .002), max(k, .002)); kv.teks(0, -z * .12, "Bagian Tubuh &", z * .72, "#ffffff", font=JUDUL); kv.teks(0, z * 1.02, "Pancaindra", z * 1.28, "#fff3b0", font=JUDUL); c.restore()
    b, m = s.bicara(t, None); x, y, h = L["guru"]; gr = "lambai" if t < q1 - .1 else "tunjuk_kiri" if t < q1 + 2.6 else "pikir" if t < q2 else "senang"; J = [(0, "lambai"), (q1 - .1, "tunjuk_kiri"), (q1 + 2.9, "pikir"), (q2 - .1, "tunjuk_atas")]
    if not lb: J = [(0, "lambai"), (q1 - .1, "pegang"), (q1 + 2.9, "pikir"), (q2 - .1, "tunjuk_atas")]
    bayang_tanah(c, x, y, h * .2); P = TK.gerak(J, t, G, "senyum", m if b else "X", -.35, b)
    if not lb: P["tr"] = (min(P["tr"][0], 1.8), P["tr"][1])
    kv.objek(TK.gambar_tokoh, x, y, h, T=G, P=P)
    x, y, h = L["dika"]; kx, ky, kh = L["kue"]; bayang_tanah(c, x, y, h * .17); e = jepit((t - q1 - .3) / .5); cium = e * (1 - jepit((t - q1 - 3.6) / .4)); JD = [(0, "lambai"), (q1 - .2, "diam"), (q1 + 3.6, "pikir"), (q2 - .1, "senang")]; P = TK.gerak(JD, t, D, "senang" if t < q1 or t > q2 - .1 else "bangga" if cium > .5 else "pikir", "X", .55 * max(e, .3))
    if cium > .5: P["kedip"] = 1; P["napas"] += 3 * math.sin(t * 3); P["badan"] += 5 * cium; P["kepala"] -= 5 * cium
    A = kv.objek(murid, x, y, h, T=D, P=P)
    mx, my, mw = L["meja"]; p = kv.pena(max(3, u * .0042)); th = u * .032; kaki = (H * .965 if lb else H * .855)
    for q in (.07, .87): p.kotak(mx + mw * q, my + th * .6, mw * .06, kaki - my - th * .6, 4, "#a8703c")
    p.kotak(mx, my, mw, th, th * .3, "#d79a5b"); kk = pantul(t, q1 + .02, .5) if t > q1 else 0
    if kk > .01:
        c.save(); c.translate(kx, ky); c.scale(kk, kk); kv.objek(kue_bolu, 0, 0, kh, tepi=max(2.4, kh / 75)); c.restore()
        for j in (-1, 0, 1): f = (t * .5 + j * .33) % 1; c.push_group(); kv.jalur([(kx + j * kh * .2 + math.sin(v * .9 + t * 3 + j) * kh * .035, ky - kh * (.66 + f * .25 + v * .035)) for v in range(8)], "#cdbba6", u * .011); c.pop_group_to_source(); c.paint_with_alpha(.95 * math.sin(f * math.pi) * jepit(kk))
        hx, hy = x + h * .03, y - h * .63; aroma(kv, kx - kh * .22, ky - kh * .72, hx + h * .05, hy + h * .035, t, "#f2a33a", u * .012, 3, jepit((t - q1 - .5) / .4))
    kq = muncul(t, q1 + 2.9, q2 - .1)                                                              # tanda tanya
    for j, (dx, dy, zz) in enumerate(((-.02, -.02, 1), (.15, -.08, .8), (-.17, -.06, .75))): c.save(); c.translate(x + h * dx, y - h * (.90 if lb else .90) + h * dy * .7 + math.sin(t * 3 + j * 2) * h * .012); c.scale(max(kq, .001), max(kq, .001)); c.rotate(math.sin(t * 2.4 + j) * .16); kq > .01 and kv.teks(0, h * .05, "?", h * .14 * zz, ["#e0526a", "#3f8fd6", "#f08a24"][j], font=JUDUL, outline=h * .016, catat=False); c.restore()

# ============================================================ ADEGAN 2: lima indra
def kotak_papan(W, H, besar):
    if W > H: return (W * .30, H * .125, W * .655, H * .735) if besar else (W * .545, H * .145, W * .415, H * .665)
    return (W * .075, H * .115, W * .85, H * .415) if besar else (W * .075, H * .105, W * .85, H * .375)
def jadwal(s): return [(s.q[i + 1]["a"] - .1, s.q[i + 1]["a"] + (s.q[i + 1]["b"] - s.q[i + 1]["a"]) * .42) for i in range(5)]
def bunyi_indra(s):
    K = jadwal(s); s.sfx += [(s.q[0]["a"] + .9, "kilau", .6)] + [(a, "pop", 1) for a, _ in K] + [(b + .1, "ding", .35) for _, b in K] + [(s.q[2]["b"] - .55, "lagu", 1.0)]
def bintang(kv, x, y, r, w, a=0):
    kv.pena(3).poli([(x + r * (1 if j % 2 == 0 else .46) * math.cos(a - math.pi / 2 + j * math.pi / 5), y + r * (1 if j % 2 == 0 else .46) * math.sin(a - math.pi / 2 + j * math.pi / 5)) for j in range(10)], w)
def gambar_indra(kv, t, dur, W, H, s):
    c = kv.c; u = min(W, H); lb = W > H; kelas_pastel(kv, W, H, t); K = jadwal(s); ak = max([i for i in range(5) if t >= K[i][0]], default=-1); fn = math.sin
    px, py, pw, ph = kotak_papan(W, H, False); papan(kv, px, py, pw, ph, u); isi_papan(kv, px, py, pw, ph, u, K, t, ak)
    T = s.V.tokoh_ada("Dika"); x, y, h = (W * .268, H * 1.16, H * 1.10) if lb else (W * .5, H * 1.032, H * .58)
    GY = .12 if lb else -.14
    if ak < 0: P = TK.gerak([(0, "diam"), (s.q[0]["a"] + .7, "senang")], t, T, "senang", "X"); P["y"] *= .6
    else:
        a = K[ak][0]; k = halus((t - a) / .45); kl = 1 - halus((t - (K[ak + 1][0] if ak < 4 else dur) + .3) / .3) if ak < 4 else 1; sl = (.352 * u if lb else .365 * W) / (h / 100) / T["_u"]["lebar"]; P = pose_indra(T, t, ak, min(k, kl), gx=(-sl + .22, sl - .18), gy=GY, k2=halus((t - K[4][0] - .85) / .45))
    tl = jepit((t - K[3][0] - .35) / .3) * (1 - jepit((t - K[4][0] + .35) / .25)); cx = lambda d: x + d * h / 100
    akhir = lambda i: K[i + 1][0] - .12 if i < 4 else 9e9
    sisi = (x - u * .352, x + u * .352) if lb else (x - W * .365, x + W * .365); yo = y - (45 - 2 - GY * 22) * h / 100 - u * .055; yl = yo + u * (.175 if lb else -.185)
    if ak == 4:                                                                                 # benda untuk diraba: di belakang tangan
        v = lambda d: muncul(t, K[4][0] + .35 + d); obj(kv, "kelinci", sisi[0] + u * .012, yo - u * .030, u * .29, v(0)); obj(kv, "batu", sisi[1], yo + u * .01, u * .235, v(.6)); label(kv, sisi[0], yl - u * .025 * (not lb), "Halus", u * .046, "#8a62c0", v(.3)); label(kv, sisi[1], yl + u * .03 * (not lb), "Kasar", u * .046, "#6d6f76", v(.9))
    A = kv.objek(murid, x, y, h, T=T, P=P, lidah=tl)
    w = I5[max(ak, 0)]["w"]
    if ak >= 0:                                                                                 # lingkaran penanda bagian tubuh
        r0 = T["_u"]["r"]; yb = -45 - P["napas"] * .35 + P["y"]; hx, hy = 0, yb - 20.2; k = muncul(t, K[ak][0] + .45, akhir(ak)); pl = 1 + .07 * fn(t * 7); R = []
        def kp(X, Y): a = math.radians(P["kepala"]); Y -= r0 * .7; return hx + X * math.cos(a) - Y * math.sin(a), hy + r0 * .7 + X * math.sin(a) + Y * math.cos(a)
        if ak == 0: R = [(*kp(-8, 1.2), 6.9), (*kp(8, 1.2), 6.9)]
        elif ak == 1: R = [(*kp(-r0 * 1.03, r0 * .12), 6.2), (*kp(r0 * 1.03, r0 * .12), 6.2)]
        elif ak == 2: R = [(*kp(0, r0 * .28), 4.9)]
        elif ak == 3: R = [(*kp(0, r0 * .72), 8.0)]
        elif ak == 4: R = [((A[n][0] - x) * 100 / h, (A[n][1] - y) * 100 / h, 5.6) for n, d in (("tangan_kiri", 0), ("tangan_kanan", .9)) if t > K[4][0] + .45 + d]
        for X, Y, r in R:
            if k > .01: c.new_path(); c.arc(x + X * h / 100, y + Y * h / 100, r * h / 100 * pl * max(k, .01), 0, 7); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(u * .0125); c.stroke_preserve(); c.set_source_rgb(*hexa(w)); c.set_line_width(u * .0075); c.stroke()
    kiri, kanan = (x - u * .352, x + u * .352) if lb else (x - W * .365, x + W * .375); ya, yt, yw = (H * .30, H * .50, H * .74) if lb else (H * .555, H * .635, H * .715)
    def ada(i, d=0): return muncul(t, K[i][0] + .45 + d, akhir(i)) if K[i][0] <= t < akhir(i) + .3 else 0
    k = ada(0)
    if k: obj(kv, "pelangi", kiri + u * .012, ya + u * .0, u * .235, k, 2 * fn(t * 1.5)); obj(kv, "kupu_kupu", kiri + fn(t * 1.6) * u * .025, yw - u * (.07 if lb else .03) + fn(t * 2.3) * u * .03, u * .17, ada(0, .3) * (1 + .05 * fn(t * 9)), 8 * fn(t * 2)); obj(kv, "balon", kanan + fn(t * 1.1) * u * .010, yt - u * .03 + fn(t * 1.5) * u * .03, u * .25, ada(0, .15), 3 * fn(t * 1.4))
    k = ada(1)
    if k:
        obj(kv, "angklung", kiri, yt + u * .08, u * .225, k, 5 * fn(t * 22) * jepit((t - K[1][0] - .7) * 3))
        for j in range(4):
            f = (t * .55 + j * .25) % 1; zz = math.sin(f * math.pi); X0, Y0 = (kiri, yt - u * .06) if j % 2 == 0 else (kanan + u * .03, yt - u * .20); X1, Y1 = (x - .24 * h, yt - u * .07) if j % 2 == 0 else (x + .25 * h, yt - u * .07); taruh(kv, nada, lerp(X0, X1, f), lerp(Y0, Y1, f) - zz * u * .10, u * .10, min(1, zz * 1.6) * min(1, k), 10 * fn(t * 4 + j), dua=j % 2 == 1)
    k = ada(2)
    if k: obj(kv, "mawar", kiri, yt + u * .11, u * .28, k, 3 * fn(t * 2)); obj(kv, "mawar", kanan, yt + u * .15, u * .23, ada(2, .2), -3 * fn(t * 2)); aroma(kv, kiri + u * .03, yt - u * .0, x - .04 * h, y - .585 * h, t, "#ff6f9c", u * .012, 3, min(1, k), .045)
    k = ada(3)
    if k: k2 = ada(3, .85); taruh(kv, telur_asin, kiri, yt + u * .02, u * .23, k2, 3 * fn(t * 2.1)); label(kv, kiri, yt + u * .165, "Asin", u * .046, "#3c9a9c", k2); hx, hy = A["tangan_kanan"]; obj(kv, "es_krim", hx + u * .004, hy - u * .085, u * .215, k); label(kv, kanan + u * .005, hy - u * .255, "Manis", u * .046, "#e0526a", ada(3, .2))
    if ak < 0:
        k = pantul(t, s.q[0]["a"] + .55)
        for i in range(5): an = math.radians(-158 + i * 34); R = h * (.325 if lb else .37); X, Y = x + R * math.cos(an) * (1.02 if lb else .98), y - .645 * h + R * math.sin(an) * (.93 if lb else .64); lencana(kv, i, X, Y + fn(t * 3 + i) * u * .008, u * (.145 if lb else .15), pantul(t, s.q[0]["a"] + .45 + i * .14))

# ============================================================ ADEGAN 3: baca bersama
def jadwal3(s): return [s.q[i + 1]["a"] - .08 for i in range(5)] + [s.q[5]["b"] + s.q[5].get("tahan", 0)]
def bunyi_papan(s): s.sfx += [(a, "pop", .7) for a in jadwal3(s)[:5]]
def gambar_papan(kv, t, dur, W, H, s):
    c = kv.c; u = min(W, H); lb = W > H; kelas_pastel(kv, W, H, t); J = jadwal3(s); ak = max([i for i in range(5) if t >= J[i]], default=-1); k = halus(t / .6); A, B = kotak_papan(W, H, False), kotak_papan(W, H, True); R = [lerp(a, b, k) for a, b in zip(A, B)]
    papan(kv, *R, u); isi_papan(kv, *R, u, [(-9, -9)] * 5, t, ak); b, m = s.bicara(t, None); G, D, S = s.V.tokoh_ada("Bu Rani"), s.V.tokoh_ada("Dika"), s.V.tokoh_ada("Sari"); q = 1 - halus((t - .1) / .55)
    if lb: gx, gy, gh = W * .145, H * .975, H * .90
    else: gx, gy, gh = W * .5, H * 1.05, H * .47
    if not lb:
        for T, xx, d in ((D, .17, 1), (S, .83, -1)): P = TK.gerak([(0, "diam"), (.5, "pegang")], t, T, "senang", "DCBX"[int(t * 7) % 4] if ak >= 0 and t > J[ak] + .15 and t < J[ak] + 1.25 else "X", .2 * d); kv.objek(TK.gambar_tokoh, W * xx - d * q * W * .4, H * 1.045, H * .40, T=T, P=P)
    P = TK.gerak([(0, "diam"), (.35, "tunjuk_kanan" if lb else "tunjuk_atas")], t, G, "senang" if t > J[5] - .2 else "senyum", m if b else "X", .4 if lb else 0, b)
    if not lb: P["tr"] = TK._lerp((1.5, 1.08), (1.80, -.80 + .04 * math.sin(t * 5)), halus((t - .5) / .4))
    if lb and k > .6:
        X = gx - q * W * .35; bh = (R[3] - R[3] * .155 - R[3] * .035) / 5; a = max(ak, 0); pos = a if ak < 1 else a - 1 + halus((t - J[a]) / .3); ty = R[1] + R[3] * .167 + bh * (pos + .5); P["badan"] = 0; P["tr"] = TK._lerp(P["tr"], tunjuk_tepat(G, P, (R[0] - W * .002 - X) * 100 / gh, (ty - gy) * 100 / gh), halus((t - .5) / .4)); P["jr"] = "tunjuk"
    bayang_tanah(c, gx - q * W * .35 * lb, gy, gh * .2) if lb else None; kv.objek(TK.gambar_tokoh, gx - (q * W * .35 if lb else 0), gy + (0 if lb else q * H * .4), gh, T=G, P=P)

# ============================================================ ADEGAN 4: kuis
def bunyi_kuis(s):
    q = s.q; s.sfx += [(q[0]["a"] + i * .12, "pop", .5) for i in range(5)] + [(q[1]["a"] - .75, "lonceng", .75), (q[2]["b"] + .15, "lonceng", 1.0)]; s.sfx += [(q[3]["a"] + (.95 if s.j["durasi_jawab"] else -.05), "ding" if s.j["durasi_jawab"] else "pop", 1)] + ([(q[3]["a"] + 1.3, "kilau", 1)] if s.j["durasi_jawab"] else [])
def gambar_kuis(kv, t, dur, W, H, s):
    c = kv.c; u = min(W, H); lb = W > H; kelas_pastel(kv, W, H, t); q = s.q; fn = math.sin; jwb = bool(s.j["durasi_jawab"]); tk, tj, tb = q[1]["a"] - .85, q[3]["a"] + (1.0 if s.j["durasi_jawab"] else 0), q[2]["b"]; G, D, S = (s.V.tokoh_ada(n) for n in ("Bu Rani", "Dika", "Sari")); b, m = s.bicara(t, None)
    x0, x1 = (W * .31, W * .965) if lb else (W * .07, W * .93); cx = (x0 + x1) / 2; w = x1 - x0; k = halus((t - tk) / .5); ybd = (lerp(H * .47, H * .70, k) if lb else lerp(H * .33, H * .432, k)); d = w * (.168 if lb else .172)
    # kartu kuis
    if t > tk:
        kk = pantul(t, tk + .1, .5); ch = H * (.43 if lb else .245); cy = H * (.115 if lb else .115); c.save(); c.translate(cx, cy + ch / 2); c.scale(max(kk, .01), max(kk, .01)); c.translate(-cx, -cy - ch / 2); s.kartu(kv, x0, cy, w, ch, 1, "#fffdf5", "#f2a33a", u * .035); bz = ch * (.74 if lb else .62); bxx = x0 + bz * (.60 if lb else .55); rg = max(0, 1 - abs(t - tk - .75) / .9) + max(0, 1 - abs(t - tb - .9) / 1.1); taruh(kv, bel_sekolah, bxx, cy + ch * (.50 if lb else .50), bz, 1, 0, ayun=fn(t * 19) * 20 * min(1, rg))
        for j in (1, 2):
            if rg > .05:
                for sd in (-1, 1): c.new_path(); c.arc(bxx, cy + ch * .60, bz * (.42 + .11 * j), *((-.5, .5) if sd > 0 else (math.pi - .5, math.pi + .5))); c.set_source_rgba(*hexa("#f08a24"), min(1, rg)); c.set_line_width(u * .008); c.stroke()
        tx0 = bxx + bz * .68; tw = x1 - tx0 - w * .03; z = u * (.072 if lb else .062); z = min(z, z * tw / (kv.lebar_teks("Mendengar bel sekolah,", z * .84, font=JUDUL) + 1)); kv.teks(tx0 + tw / 2, cy + ch * (.25 if lb else .31), "Kuis Cepat!", z * .92, "#e0526a", font=JUDUL)
        for j, tt in enumerate(("Mendengar bel sekolah,", "kita memakai …?")): kv.teks(tx0 + tw / 2, cy + ch * (.25 if lb else .31) + z * (1.55 + 1.3 * j), tt, z * .84, "#26466b", font=JUDUL)
        c.restore()
    # judul tahap A
    ka = muncul(t, .15, tk - .05)
    if ka > .01: c.save(); c.translate(cx, H * (.235 if lb else .185)); c.scale(ka, ka); kv.teks(0, 0, "Ada 5 pancaindra!", u * (.125 if lb else .105), "#26466b", font=JUDUL, outline=u * .014); c.restore()
    # lima lencana
    for i in range(5):
        X = x0 + w * (i + .5) / 5; Y = ybd + fn(t * 2.6 + i * .9) * u * .010; kk = pantul(t, q[0]["a"] + i * .12); r = 0; al = 1
        if jwb and t > tj:
            e = halus((t - tj) / .4); al = 1 - .68 * e if i != 1 else 1; kk *= 1 + (.20 * e + .03 * fn(t * 8) if i == 1 else -.12 * e)
            if i == 1:
                for a in range(12): an = a * math.pi / 6 + t * .5; c.new_path(); c.move_to(X + d * .70 * math.cos(an), Y + d * .70 * math.sin(an)); c.line_to(X + d * (.70 + .14 * e) * math.cos(an), Y + d * (.70 + .14 * e) * math.sin(an)); c.set_source_rgb(*hexa("#f6bb2f")); c.set_line_width(u * .011); c.stroke()
        c.push_group(); lencana(kv, i, X, Y, d, kk, rot=r); zz = d * (.25 if lb else .255); kk > .3 and kv.teks(X, Y + d * (.5 if not (jwb and t > tj and i == 1) else .62) + zz * 1.25, I5[i]["n"], zz * (1.18 if jwb and t > tj and i == 1 else 1), gelap(I5[i]["w"], .28), font=JUDUL, outline=zz * .16); c.pop_group_to_source(); c.paint_with_alpha(al)
    # tokoh
    JG = [(0, "jelaskan"), (tk, "tunjuk_kanan"), (tb + .1, "pikir"), (q[3]["a"] - .1, "jelaskan") if jwb else (tj - .2, "pikir"), (tj - .1, "tepuk" if jwb else "lambai")]; P = TK.gerak(JG, t, G, "senang" if t > tj or t < tk else "senyum" if t < tb else "pikir", m if b else "X", .3 if lb else 0, b)
    pik = tb + .1; lima = jepit((t - .3) / .35) * (1 - jepit((t - tk) / .3)); nj = jepit((t - tk - .1) / .4) * (1 - jepit((t - pik) / .35))
    if lima > 0: P["tl"], P["jl"] = (-1.5, 1.08), "rileks"; P["tr"] = TK._lerp((1.5, 1.08), (1.92, -.72 + .05 * fn(t * 5)), lima); P["jr"] = "buka"
    if lb and nj > 0: P["badan"] = 0; P["tr"] = TK._lerp(P["tr"], tunjuk_tepat(G, P, (x0 - W * .004 - W * .15) * 100 / (H * .90), (H * .36 - H * .975) * 100 / (H * .90)), nj); P["jr"] = "tunjuk"
    if not lb and nj > 0: P["tl"], P["jl"] = (-1.5, 1.08), "rileks"; P["tr"] = TK._lerp((1.5, 1.08), (1.80, -.80 + .04 * fn(t * 5)), nj); P["jr"] = "tunjuk"
    if lb: bayang_tanah(c, W * .15, H * .975, H * .18); kv.objek(TK.gambar_tokoh, W * .15, H * .975, H * .90, T=G, P=P)
    else:
        for T, xx, dd in ((D, .18, 1), (S, .82, -1)): Q = TK.gerak([(0, "senang"), (tk, "diam"), (pik, "pikir"), (tj, "senang")], t, T, "senang" if t < tk or t > tj else "pikir" if t > pik else "senyum", "X", .25 * dd); kv.objek(TK.gambar_tokoh, W * xx, H * 1.045, H * .40, T=T, P=Q)
        kv.objek(TK.gambar_tokoh, W * .5, H * 1.05, H * .47, T=G, P=P)
    # waktu berpikir
    if pik < t < tj - 1.1 and jwb: kb = 1 - (t - pik) / (tj - 1.1 - pik); hb = u * .030; bw = w * .62; yb = H * (.90 if lb else .60); kv.kotak(cx - bw / 2, yb, bw, hb, hb / 2, "#ffffff", "#f2a33a", 3); bw * kb > hb and kv.kotak(cx - bw / 2 + 4, yb + 4, (bw - 8) * kb, hb - 8, hb / 2, "#f2a33a", None)
    if not jwb:                                                                                  # kotak komentar
        kk = pantul(t, tj - .05, .5)
        if kk > .01:
            bw, bh = (w * .74, H * .115) if lb else (W * .86, H * .062); by = H * (.885 if lb else .520) + fn(t * 4) * u * .004; c.save(); c.translate(cx, by + bh / 2 if lb else by + bh / 2); c.scale(kk, kk); kv.kotak(-bw / 2, -bh / 2, bw, bh, bh / 2, "#ffffff", "#3f8fd6", u * .007); r = bh * .33; kv.pena(2).elips(-bw / 2 + bh * .55, 0, r, isi="#8ec5f0"); n = int(jepit((t - tj - .15) / 1.1) * 22); tx = "Tulis jawabanmu di sini"[:n + 1]; z = bh * .40; kv.teks(-bw / 2 + bh * 1.15, z * .34, tx, z, "#26466b", rata="kiri"); l = kv.lebar_teks(tx, z); int(t * 2.5) % 2 == 0 and kv.jalur([(-bw / 2 + bh * 1.22 + l, -z * .5), (-bw / 2 + bh * 1.22 + l, z * .5)], "#3f8fd6", u * .005)
            obj(kv, "pensil", bw / 2 - bh * .55, 0, bh * .72, 1, 8 * fn(t * 6)); c.restore()
    if jwb and t > tj:                                                                           # konfeti
        import random; r = random.Random(4)
        for _ in range(60): X, v, f, sz = r.random() * W, r.uniform(.25, .5), r.random(), r.uniform(.007, .014) * u; Y = -H * .05 + (t - tj) * H * v - f * H * .25; Y > 0 and (c.save(), c.translate(X + fn(t * 3 + f * 9) * u * .02, Y), c.rotate(t * 3 + f * 7), c.rectangle(-sz, -sz * .5, 2 * sz, sz), c.set_source_rgb(*hexa(r.choice([q_["w"] for q_ in I5] + ["#f6bb2f"]))), c.fill(), c.restore())
