# muka.py - wajah anime: bentuk muka, mata, alis, hidung, mulut. Tiap tokoh memakai susunan yang berbeda.
from dasar import *; import skia, hashlib
import lukis as _L; from lukis import Kanvas, gelap, rgb, lerp, sst
EX, EY = .0418, 1.3135                                                    # pusat mata (tubuh baku); mata kanan tokoh di x = -EX
Y_MULUT = 1.2445
# garis kelopak: u = -1 (dekat hidung) .. 1 (luar), v = -1 (bawah) .. 1 (atas); (atas, bawah, tinggi, lebar, iris, bulu)
MATA = {
    "bulat":  ([(-.98, -.12), (-.76, .50), (-.32, .90), (.16, .99), (.62, .80), (.95, .28), (1.05, -.04)], [(1.02, -.10), (.82, -.62), (.42, -.92), (-.10, -.99), (-.56, -.82), (-.88, -.46), (-.98, -.12)], 1.06, .98, 1.08, 1.0),
    "sayu":   ([(-.96, .06), (-.72, .62), (-.26, .92), (.24, .88), (.68, .52), (.98, -.06), (1.12, -.34)], [(1.05, -.38), (.82, -.72), (.36, -.95), (-.14, -.96), (-.60, -.74), (-.90, -.32), (-.96, .06)], 1.00, 1.02, 1.04, 1.0),
    "tajam":  ([(-1.02, -.42), (-.76, .20), (-.32, .66), (.18, .88), (.64, .88), (1.00, .62), (1.16, .46)], [(1.06, .34), (.88, -.26), (.46, -.74), (-.06, -.92), (-.56, -.84), (-.88, -.62), (-1.02, -.42)], .92, 1.04, .98, 1.0),
    "anggun": ([(-1.04, -.34), (-.78, .24), (-.34, .70), (.14, .88), (.60, .78), (.98, .38), (1.18, .18)], [(1.08, .08), (.88, -.40), (.46, -.80), (-.08, -.93), (-.58, -.78), (-.90, -.52), (-1.04, -.34)], .92, 1.06, 1.02, 1.12),
    "kucing": ([(-1.06, -.52), (-.80, .16), (-.36, .74), (.14, .96), (.60, .90), (.98, .52), (1.20, .34)], [(1.10, .20), (.88, -.36), (.44, -.82), (-.10, -.97), (-.60, -.88), (-.92, -.68), (-1.06, -.52)], 1.02, 1.02, 1.06, 1.15),
    "lebar":  ([(-.96, -.04), (-.82, .56), (-.42, .82), (.10, .88), (.60, .82), (.94, .48), (1.03, .10)], [(.94, -.26), (.68, -.80), (.26, -.94), (-.20, -.94), (-.62, -.80), (-.88, -.42), (-.96, -.04)], .96, .98, .92, .60),
    "tegas":  ([(-1.02, -.30), (-.72, .30), (-.26, .62), (.24, .72), (.70, .64), (1.02, .40), (1.10, .26)], [(1.00, .08), (.74, -.52), (.28, -.80), (-.24, -.82), (-.70, -.62), (-.92, -.42), (-1.02, -.30)], .76, 1.02, .84, .62),
}
# bentuk muka: setengah lebar pipi (m), pangkat atas dan bawah garis rahang (kecil = V, besar = kotak), naik dagu (m)
MUKA = {"hati": (.0885, 1.45, .74, .014), "oval": (.0845, 1.70, .68, .010), "bulat": (.0910, 2.05, .58, .017), "lancip": (.0835, 1.30, .80, .006), "tegas": (.0870, 2.50, .62, .004)}
ALIS = {"lembut": ([0, .0030, .0046, .0030, -.0012], [.0008, .0020, .0022, .0015, .0002], 1.0), "lurus": ([0, .0010, .0018, .0014, -.0004], [.0020, .0027, .0026, .0018, .0003], .95), "tegas": ([-.0034, .0004, .0040, .0052, .0022], [.0026, .0034, .0032, .0020, .0002], 1.05), "pendek": ([0, .0010, .0014, .0010, 0], [.0014, .0046, .0050, .0044, .0012], .42), "cemas": ([.0036, .0034, .0018, -.0014, -.0050], [.0018, .0024, .0022, .0014, .0002], .95)}
PIPIH = (.80, .235)                                                       # kulit: bagian yang diterangi lampu, bagian yang menyala sendiri (wajah anime rata, tidak kelabu)
_li = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); _sr = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def kulit_rata(c):
    """warna kulit (n, 3) atau hex -> (dasar, pijar) yang seragam dengan wajah; dipakai cat kulit bermotif"""
    c = rgb(c) if isinstance(c, str) else c; return _sr(_li(c) * PIPIH[0]), _sr(_li(c) * PIPIH[1])
def acak_wajah(nama):
    """susunan wajah dari nama tokoh: nama berbeda = wajah berbeda; pakai sebagai titik awal, lalu sesuaikan dengan sifat tokoh"""
    b = hashlib.sha256(nama.encode()).digest(); p = lambda i, L: L[b[i] % len(L)]
    return dict(mata=p(0, ["bulat", "sayu", "tajam", "anggun", "kucing"]), bentuk=p(1, ["hati", "oval", "bulat", "lancip"]), alis_gaya=p(2, ["lembut", "lurus", "tegas", "cemas", "pendek"]), pola=p(3, [None, "cincin", "bintang", "kelopak", None]), sorot=p(4, ["bulat", "lonjong", "jendela", "ganda"]), mulut=p(5, ["senyum", "datar", "kecil", "kucing", "miring"]), rona_gaya=p(6, ["lembut", "garis", "hidung", "lembut"]), hidung=p(7, ["titik", "garis", "bayang"]), jarak_mata=1 + (b[8] / 255 - .5) * .08, tinggi_mata=1 + (b[9] / 255 - .5) * .14)
def _kur(m, L):
    g = TK.WAJAH; a, h = .0256 * g["lebar"], .0202 * g["tinggi"]; r = math.radians(g["miring"]); O = []
    for u, v in L: x, y = u * a, v * h; x, y = x * math.cos(r) - y * math.sin(r) * .5, y + x * math.sin(r); O.append(((-1 if m == 0 else 1) * (EX * g["jarak_mata"] + x), EY + g["naik_mata"] + y))
    return O
def garis_mata_(m, n=26):
    """(kelopak atas, kelopak bawah) dalam meter dari hidung ke luar"""
    s = MATA[TK.WAJAH["mata"]]; q = lambda L: lengkung(np.array([[*p, 0] for p in _kur(m, L)]), n)[:, :2]; return q(s[0]), q(s[1])[::-1]
def wajah(kulit="#fdebe0", iris="#2b9fa0", mata=None, bentuk="hati", pupil="bulat", pola=None, sorot="bulat", alis="#2a2a4a", alis_gaya=None, alis_tebal=1.0, alis_miring=0.0, tinggi_mata=1.0, lebar_mata=1.0, jarak_mata=1.0, naik_mata=0.0, miring=0, iris_besar=1.0, iris_bawah=None, bulu_mata=1.0, mulut="senyum", bibir=None, hidung="titik", rona_pipi=.38, rona_gaya="lembut", bayang_poni=.45, tanda=None, garis_mata="#18162a", nama=None):
    """Wajah anime; ubah susunannya untuk tiap tokoh (lihat references/wajah.md).
    mata: bulat | sayu | tajam | anggun | kucing | lebar | tegas; bentuk (muka): hati | oval | bulat | lancip | tegas; pupil: bulat | celah | tanpa; pola iris: None | bintang | kelopak | cincin | kilat | hati; sorot: bulat | lonjong | jendela | ganda
    alis_gaya: lembut | lurus | tegas | pendek | cemas; mulut: senyum | datar | kecil | kucing | miring | taring | cemberut | None (tertutup topeng); hidung: titik | garis | bayang | None; rona_gaya: lembut | garis | hidung; iris_bawah = warna pantulan bawah iris
    tanda = fungsi(K) untuk tahi lalat, sisik, bekas luka, cat wajah (meter: mata x=+-.042 y=1.3135, mulut y=1.2445)."""
    mata = mata or ("tegas" if bulu_mata <= .6 else "bulat"); alis_gaya = alis_gaya or ("tegas" if alis_tebal > 1.3 else "lembut"); hidung = {True: "titik", False: None}.get(hidung, hidung) if isinstance(hidung, bool) else hidung; st = MATA[mata]
    g = TK.WAJAH = dict(mata=mata, bentuk=bentuk, tinggi=tinggi_mata * st[2], lebar=lebar_mata * st[3], jarak_mata=jarak_mata, naik_mata=naik_mata, miring=miring, mulut=mulut, kulit=kulit, garis_mata=garis_mata, hidung=hidung, ringkas=f"mata {mata}, muka {bentuk if isinstance(bentuk, str) else 'khusus'}, alis {alis_gaya}, mulut {mulut or 'topeng'}, pola {pola or 'polos'}, sorot {sorot}, rona {rona_gaya}")
    K = Kanvas(-.13, .13, 1.155, 1.435, 3900); K.dasar([(1.44, kulit), (1.30, kulit), (1.20, gelap(kulit, .995, ("#f2a48c", .05)))]); c = K.c[0]; gk = gelap(kulit, .80, ("#c8604c", .28)); hangat = gelap(kulit, .90, ("#e07a6c", .22)); bl_ = st[5] * bulu_mata
    G = lambda q0, q1, st_, a=1.0, blur=0: (lambda p: (p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)) if blur else None, p)[1])(skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*map(float, q0)), skia.Point(*map(float, q1))], [skia.Color4f(*rgb(w), a_ * a).toColor() for _, w, a_ in st_], [t for t, _, _ in st_])))
    if bayang_poni: K.bidang([(-.105, 1.44), (.105, 1.44), (.098, 1.358), (.060, 1.352), (.046, 1.340), (.020, 1.349), (0, 1.338), (-.020, 1.349), (-.046, 1.340), (-.060, 1.352), (-.098, 1.358)], gelap(kulit, .93, ("#d9788a", .20)), bayang_poni, blur=.0030)
    dg = 1.196 + (MUKA[bentuk] if isinstance(bentuk, str) else bentuk)[3]
    if mulut:                                                             # bayangan dagu di leher: tegas di atas, habis ke bawah
        q = [(-.14, dg + .012), (-.056, dg + .012), (-.024, dg - .001), (0, dg - .004), (.024, dg - .001), (.056, dg + .012), (.14, dg + .012)]; c.save(); c.clipPath(K.jalur(np.concatenate([lengkung(np.array([[*p, 0] for p in q]), 60)[:, :2], [(.14, 1.14), (-.14, 1.14)]]), True), doAntiAlias=True); w_ = gelap(kulit, .84, ("#c8586c", .20)); c.drawPaint(G((0, dg + .010), (0, dg - .046), [(0, w_, .80), (.45, w_, .62), (1, w_, 0)])); c.restore()
    for sd in (-1, 1):                                                    # rona pipi
        x, y = sd * (.0600 * (.5 + .5 * jarak_mata)), 1.2800 + (.012 if not mulut else 0); rona_pipi and c.drawOval(skia.Rect.MakeXYWH(x - .0190, y - .0062, .0380, .0135), K.cat("#ff8f8a", rona_pipi, None, .0058))
        if rona_pipi and rona_gaya == "garis":
            for i in (-1, 0, 1): K.garis([(x + i * .0062 + .0014, y + .0040), (x + i * .0062 - .0014, y - .0034)], [.0002, .0011, .0002], "#f0686a", min(1, rona_pipi * 1.7), False)
    if rona_pipi and rona_gaya == "hidung": c.drawOval(skia.Rect.MakeXYWH(-.034, 1.2795, .068, .0095), K.cat("#ff8f8a", rona_pipi * .9, None, .0042))
    I = dict(tepi=gelap(iris, .36, ("#1a1030", .30)), atas=gelap(iris, .46, ("#1c1440", .22)), utama=iris, terang=iris_bawah or gelap(iris, 1.28, ("#ffffff", .30)), pupil=gelap(iris, .15, ("#120a24", .5)))
    for m in (0, 1):
        s = -1 if m == 0 else 1; P, Q = garis_mata_(m, 40); bola = K.jalur(np.concatenate([P, Q[::-1]]), True); w_, h_ = .0256 * g["lebar"], .0202 * g["tinggi"]
        ix = s * EX * jarak_mata - s * .0010; rx_ = .0156 * st[4] * iris_besar; k = np.argmin(np.abs(Q[:, 0] - ix)); yb, ya = Q[k, 1], P[np.argmin(np.abs(P[:, 0] - ix)), 1]; ry_ = max(rx_ * 1.16, (ya - yb) * .56) if mata not in ("tegas", "lebar") else max(rx_ * 1.06, (ya - yb) * .54); iy = yb + ry_ * (.985 if mata != "lebar" else 1.10)
        O = lambda a, b, d, e: skia.Rect.MakeLTRB(ix + rx_ * a, iy + ry_ * b, ix + rx_ * d, iy + ry_ * e); X = lambda u, v: (ix + rx_ * u, iy + ry_ * v)
        c.save(); c.clipPath(bola, doAntiAlias=True); c.drawPaint(K.cat("#fdfbfd"))
        c.drawOval(O(-1.03, -1.03, 1.03, 1.03), K.cat(I["tepi"])); c.save(); c.clipPath((lambda q: (q.addOval(O(-.90, -.92, .90, .92)), q)[1])(skia.Path()), doAntiAlias=True)
        c.drawPaint(G(X(0, 1), X(0, -1), [(0, I["atas"], 1), (.34, gelap(iris, .72), 1), (.60, I["utama"], 1), (1, I["terang"], 1)]))
        for i, t in enumerate(np.linspace(0, TAU, 34, endpoint=False)): K.garis([X(.34 * math.cos(t), .36 * math.sin(t)), X((.74 + .12 * (i % 2)) * math.cos(t), (.74 + .12 * (i % 2)) * math.sin(t))], [.0002, .0007, .0001], gelap(iris, .62) if math.sin(t) > -.2 else gelap(iris, 1.5, ("#ffffff", .35)), .38, False)
        c.drawOval(O(-.62, -.98, .62, -.42), K.cat(gelap(iris, 1.5, ("#ffffff", .55)), .62, None, .0014))                                                                                                        # pantulan bawah
        if pola == "cincin": c.drawOval(O(-.60, -.62, .60, .62), K.cat(gelap(iris, 1.5, ("#ffffff", .45)), .75, .0011))
        if pola == "kelopak":
            for t in np.linspace(0, TAU, 8, endpoint=False) + .39: K.bidang([X(.30 * math.cos(t), .30 * math.sin(t)), X(.56 * math.cos(t - .26), .56 * math.sin(t - .26)), X(.80 * math.cos(t), .80 * math.sin(t)), X(.56 * math.cos(t + .26), .56 * math.sin(t + .26))], gelap(iris, 1.45, ("#ffffff", .40)), .55)
        if pola == "kilat": [K.garis([X(a, b), X(a + .16 * e, b - .20), X(a + .02 * e, b - .24), X(a + .20 * e, b - .52)], [.0002, .0012, .0012, .0002], gelap(iris, 1.6, ("#ffffff", .62)), .92, False) for a, b, e in ((-.70, .10, 1), (.70, .10, -1))]
        c.restore()
        if pupil == "celah": K.garis([X(0, .70), X(0, .05), X(0, -.68)], [.0003, rx_ * .30, .0003], I["pupil"], 1)
        elif pupil == "bulat":
            c.drawOval(O(-.37, -.42, .37, .42), K.cat(I["pupil"])); c.drawOval(O(-.26, -.38, .26, -.06), K.cat(gelap(iris, .70), .55, None, .0010))
            if pola == "bintang": K.bidang([X(q * math.cos(t), q * 1.05 * math.sin(t)) for t, q in ((TAU * i / 8 + TAU / 4, .30 if i % 2 == 0 else .10) for i in range(8))], gelap(iris, 1.6, ("#ffffff", .70)), 1, False)
            if pola == "hati": K.bidang([X(.27 * math.sin(t) ** 3, .024 + .021 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in np.linspace(0, TAU, 40, endpoint=False)], gelap(iris, 1.5, ("#ffd0e0", .60)), 1, False)
        th = np.linspace(0, 1, len(P)); K.bidang(np.concatenate([P + A(0, .004), (P - np.stack([0 * th, .0062 * np.sin(np.pi * np.clip(th * .9 + .08, 0, 1))], 1) * (h_ / .0202))[::-1]]), "#4b3a78", .46, False, .0011)     # bayangan kelopak
        R_ = lambda u, v, a, b, al=1.0, w="#ffffff": c.drawOval(skia.Rect.MakeXYWH(ix + rx_ * (u - a), iy + ry_ * (v - b), rx_ * 2 * a, ry_ * 2 * b), K.cat(w, al))
        if sorot == "bulat": R_(-.36, .40, .27, .25); R_(.42, -.46, .13, .12, .95); R_(.48, .20, .07, .065, .8)
        elif sorot == "lonjong": R_(-.34, .36, .20, .33); R_(.38, -.44, .16, .10, .95)
        elif sorot == "jendela": K.bidang([X(-.62, .62), X(-.10, .66), X(-.14, .16), X(-.60, .20)], "#ffffff", 1); R_(.42, -.44, .13, .13, .95)
        elif sorot == "ganda": R_(-.38, .44, .23, .22); R_(-.08, .12, .10, .09, .95); R_(.40, -.38, .17, .16, .9)
        c.restore()
        # bulu mata atas: pita tebal yang menebal ke luar, bersayap; ujung dalam meruncing
        t_ = np.gradient(P, axis=0); t_ /= np.linalg.norm(t_, axis=1)[:, None]; nn = np.stack([-t_[:, 1], t_[:, 0]], 1); nn *= np.sign(nn[:, 1])[:, None]; tb = np.interp(th, [0, .10, .35, .70, 1], [.0006, .0018, .0030, .0040, .0046]) * (.45 + .55 * bl_); sy = P[-1] + t_[-1] * .0062 * bl_ + A(0, .0024 * bl_); atas = P + nn * tb[:, None]
        K.bidang(np.concatenate([atas, [sy], [P[-1] - nn[-1] * .0012], (P - nn * .0005)[::-1]]), garis_mata, 1, False); K.garis(P[2:-2] - nn[2:-2] * .0002, [.0002, .0010, .0010, .0002], gelap(garis_mata, 1.6, ("#8a3a5a", .40)), .85, False)
        if bl_ > .75:
            for q, l_, na in ((.985, .0058, .50), (.90, .0056, 1.0), (.79, .0044, 1.4))[:3 if bl_ > 1.05 else 2]: i = int(q * (len(P) - 1)); o = t_[i] * math.cos(na) + nn[i] * math.sin(na); e = P[i] + nn[i] * tb[i] * .6; K.bidang([e - t_[i] * .0013, e + o * l_ * bl_ + A(0, .0004), e + t_[i] * .0013], garis_mata, 1, False)
        cr = P[int(len(P) * .16):int(len(P) * .90)] + nn[int(len(P) * .16):int(len(P) * .90)] * (tb[int(len(P) * .16):int(len(P) * .90)] + .0030)[:, None]; K.garis(cr, [.0001, .0008, .0009, .0002], gk, .85, False)                       # lipatan kelopak
        j = int(len(Q) * .34); K.garis(Q[j:], [.0001, .0007, .0011, .0015 * (.5 + .5 * bl_)], gelap(garis_mata, 1.5, ("#8a4050", .45)), .90, False)                                                                                       # garis bawah: hanya bagian luar
        if bl_ > .9:
            for q in (.80, .90): i = int(q * (len(Q) - 1)); K.garis([Q[i], Q[i] + A(s * .0016, -.0030 * bl_)], [.0009, .0001], garis_mata, .85, False)
        v_, tl, pj = ALIS[alis_gaya]; hx = np.linspace(-.86, 1.14, 5) * pj * .0225 + (.004 if alis_gaya == "pendek" else 0); yy = EY + naik_mata + h_ * .55 + .0225; K.garis([(s * (EX * jarak_mata + a), yy + b * 1.0 + alis_miring * a * .55) for a, b in zip(hx, v_)], [q * alis_tebal for q in tl], alis, 1)
    if hidung and mulut:
        if hidung == "titik": K.bidang([(.0004, 1.2800), (.0030, 1.2778), (.0006, 1.2768)], gk, .78, False)
        elif hidung == "garis": K.garis([(.0016, 1.2866), (.0030, 1.2806), (.0006, 1.2782)], [.0001, .0010, .0002], gk, .85)
        elif hidung == "bayang": c.drawOval(skia.Rect.MakeXYWH(-.0036, 1.2752, .0072, .0030), K.cat(gk, .50, None, .0007))
        c.drawOval(skia.Rect.MakeXYWH(-.0014, 1.2826, .0022, .0028), K.cat("#ffffff", .75, None, .0005))
    if mulut:
        y0 = Y_MULUT; ml = gelap(kulit, .42, ("#8a2436", .50)); lb = dict(kecil=.0056, kucing=.0088, miring=.0095, datar=.0082).get(mulut, .0108); q = np.linspace(-1, 1, 15)
        if bibir: K.bidang([(-lb * .9, y0), (-lb * .3, y0 + .0024), (0, y0 + .0014), (lb * .3, y0 + .0024), (lb * .9, y0), (lb * .4, y0 - .0034), (-lb * .4, y0 - .0034)], bibir, .42, blur=.0007)
        Y_ = dict(senyum=.0036 * (q ** 2 - .4), taring=.0040 * (q ** 2 - .4), datar=.0003 * (q ** 2), kecil=.0008 * (q ** 2), cemberut=-.0030 * (q ** 2 - .4), kucing=-.0030 * np.abs(np.sin(q * np.pi)) + .0010, miring=.0016 * q + .0012 * q ** 2)[mulut]
        K.garis(np.column_stack([q * lb, y0 + Y_]), [.0003, .0012, .0014, .0012, .0003], ml, 1, False); K.garis([(-lb * .34, y0 - .0068), (0, y0 - .0074), (lb * .34, y0 - .0068)], [0, .0009, 0], gk, .60)
        if mulut in ("senyum", "taring", "kucing"): [K.garis([(sd * lb * .96, y0 + Y_[-1] - .0002), (sd * lb * 1.12, y0 + Y_[-1] + .0010)], [.0011, .0002], ml, .9, False) for sd in (-1, 1)]
        if mulut == "taring": K.bidang([(.0046, y0 - .0010), (.0082, y0 + .0004), (.0068, y0 - .0052)], "#ffffff", 1, False); K.garis([(.0046, y0 - .0010), (.0068, y0 - .0052), (.0082, y0 + .0004)], .0006, ml, .9, False)
    else: K.bidang([(-.075, 1.245), (.075, 1.245), (.05, 1.17), (-.05, 1.17)], gelap(kulit, .86, ("#c8705c", .18)), .55, blur=.006)
    tanda and tanda(K); g["K"] = K; d_, e_ = kulit_rata(kulit); TK.POLOS.setdefault("kulit_tubuh", "#%02x%02x%02x" % tuple(int(round(x * 255)) for x in d_)); TK.PIJAR.setdefault("kulit_tubuh", tuple(e_)); return K
# ---------------------------------------------------------------- bentuk kepala
def bentuk_kepala():
    """tengkorak bergaya anime menurut TK.WAJAH['bentuk']: pipi penuh, dagu kecil dan naik, hidung hanya titik"""
    import bagian as B; bt = TK.WAJAH.get("bentuk", "hati"); W, p, q, nk = MUKA.get(bt, bt) if isinstance(bt, str) else bt; f0 = elips(B.C0, (.101, .110, .114)).atau(elips((0, 1.283, .016), (.079, .080, .078)), .05).atau(elips((0, 1.216, .052), (.030, .022, .030)), .045).atau(elips((0, 1.345, .058), (.072, .050, .036)), .04)
    lift = lambda y: nk * sst(-y, -1.262, -1.200 - nk); Y = np.linspace(1.18, 1.36, 91); X, Z = np.meshgrid(np.linspace(0, .12, 121), np.linspace(-.05, .10, 31), indexing="ij"); w0 = np.array([(lambda m: X[m].max() if m.any() else 0)(f0(np.stack([X, np.full_like(X, y - lift(y)), Z], -1)) < 0) for y in Y])
    yb = Y[np.argmax(w0 > .006)]; Y0 = 1.302; t = np.clip((Y0 - Y) / (Y0 - yb), 0, .97); tuju = W * (1 - t ** p) ** q; ki = sst(Y, 1.302, 1.350); s_ = np.where(w0 > .006, tuju / np.maximum(w0, .006), 1) * (1 - ki) + ki; s_[Y < yb + .004] = s_[np.argmax(Y >= yb + .004)]; s_ = np.clip(s_, .35, 1.2); from scipy.ndimage import gaussian_filter1d; s_ = gaussian_filter1d(s_, 1.6, mode="nearest")
    def f(P): y = P[..., 1]; s = np.interp(y, Y, s_); return f0(np.stack([P[..., 0] / s, y - lift(y), P[..., 2]], -1)) * np.minimum(s, 1)
    k = Bentuk(f, f0.lo - A(.01, .01, .01), f0.hi + A(.01, .01, .01)).atau(elips((0, 1.2800, .0985), (.0026, .0034, .0060)), .011)
    for sd in (-1, 1): k = k.atau(elips((sd * .098, 1.308, -.026), (.010, .024, .017), (0, sd * 18, sd * -8)), .008).kurang(elips((sd * .110, 1.309, -.019), (.008, .015, .010)))
    return k
def normal_wajah(V, N):
    """normal dibulatkan supaya cahaya jatuh rata di muka (tanpa bayangan kelabu di hidung dan pipi)"""
    n = (V - A(0, 1.300, -.030)) / A(.10, .16, .13) ** 2; n /= np.linalg.norm(n, axis=1)[:, None]; w = (.82 * sst(V[:, 2], .000, .050) * sst(V[:, 1], 1.205, 1.235))[:, None]; n = N * (1 - w) + n * w; return n / np.linalg.norm(n, axis=1)[:, None]
