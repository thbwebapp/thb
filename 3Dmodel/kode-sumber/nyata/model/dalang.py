"""Dalang v3.2 (nyata): blangkon batik bermondolan, beskap hitam kebiruan berkancing dan berlis emas, stagen hijau berkamus emas, kain batik parang berwiru, keris di pinggang belakang, selop hitam;
gunungan (kayon) di tangan kanan dan wayang kulit ciptaan sendiri di tangan kiri, lengkap dengan gapit tanduk, lengan bersendi, dan tuding. Gambar kedua wayang dibuat dari kode (bukan tokoh pakem).
Klip: Diam, Jalan, Memainkan Wayang, Menggerakkan Gunungan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orang_dasar import *; import busana
from hewan import TAU
from mesin import silin
from benda import _luas
from skimage.measure import find_contours, approximate_polygon
# ---------------------------------------------------------------- gambar wayang kulit (warna + siluet, satuan tinggi wayang)
def kurva(P, n=10, tutup=True): return haluskan_jalur(np.column_stack([np.asarray(P, float), np.zeros(len(P))]), n, tutup)[:, :2]
class Gambar:
    """Kanvas warna + topeng siluet dalam satuan tinggi wayang (1 = tinggi penuh)."""
    def __init__(s, x0, y0, x1, y1, px=1500): s.b = (x0, y0, x1, y1); s.px = px; uk = (int((x1 - x0) * px), int((y1 - y0) * px)); s.im = Image.new('RGB', uk, '#c79a3c'); s.a = Image.new('L', uk, 0); s.d, s.m = ImageDraw.Draw(s.im), ImageDraw.Draw(s.a); s.olah = lambda P: P
    def t(s, P): P = s.olah(np.asarray(P, float)); return [(float((x - s.b[0]) * s.px), float((s.b[3] - y) * s.px)) for x, y in P]
    def poli(s, P, w, garis=None, l=.004, siluet=True):
        Q = s.t(P); s.d.polygon(Q, fill=w)
        if siluet: s.m.polygon(Q, fill=255)
        if garis: s.d.line(Q + [Q[0]], fill=garis, width=max(1, int(l * s.px)), joint='curve')
    def bulat(s, c, r, w, garis=None, l=.003, siluet=False):
        a = np.linspace(0, TAU, 40)[:-1]; r = r if np.ndim(r) else (r, r); s.poli(np.stack([c[0] + np.cos(a) * r[0], c[1] + np.sin(a) * r[1]], 1), w, garis, l, siluet)
    def sapuan(s, P, r, w, garis=None, l=.003, siluet=True, n=10):
        """Goresan setebal r (daftar jari-jari sepanjang P)."""
        J = kurva(P, n, False); R = np.interp(np.linspace(0, 1, len(J)), np.linspace(0, 1, len(r)), r); T = np.gradient(J, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); N = np.stack([-T[:, 1], T[:, 0]], 1); a = np.arctan2(T[-1][1], T[-1][0]); b = np.arctan2(T[0][1], T[0][0]); u = np.linspace(np.pi / 2, -np.pi / 2, 9)[1:-1]
        Q = np.vstack([J + N * R[:, None], J[-1] + np.stack([np.cos(a + u), np.sin(a + u)], 1) * R[-1], (J - N * R[:, None])[::-1], J[0] + np.stack([np.cos(b + np.pi + u), np.sin(b + np.pi + u)], 1) * R[0]]); s.poli(Q, w, garis, l, siluet)
    def lubang(s, c, r, sudut=0.): a = np.linspace(0, TAU, 25)[:-1]; q = np.stack([np.cos(a) * r[0], np.sin(a) * r[1]], 1); cs, sn = np.cos(sudut), np.sin(sudut); s.m.polygon(s.t(np.stack([c[0] + q[:, 0] * cs - q[:, 1] * sn, c[1] + q[:, 0] * sn + q[:, 1] * cs], 1)), fill=0)
EM, EM2, HT, MR, MR2, HJ, HJ2, KR, BR = '#d9a336', '#f0cd6a', '#1c1614', '#9c231c', '#c8402c', '#1f6b48', '#3f9a63', '#f3e4bd', '#2b5d92'
def gunungan(px=1500):
    g = Gambar(-.32, -.02, .32, 1.02, px); K = [(.125, 0), (.130, .035), (.165, .075), (.235, .135), (.285, .215), (.300, .300), (.288, .385), (.250, .480), (.198, .580), (.146, .675), (.100, .765), (.062, .850), (.030, .930), (0, 1.0)]; R = kurva(K, 10, False); L = lambda s_, dy=0.: np.vstack([R * (s_, 1) + (0, 0), (R * (-s_, 1))[::-1]])
    def kecil(e): # garis tepi masuk e
        T = np.gradient(R, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1); Q = R + N * e; Q = Q[(Q[:, 0] > 0)]; Q = Q[Q[:, 1] > e * .6]; return np.vstack([[(Q[0, 0], e * .6)], Q, (Q * (-1, 1))[::-1], [(-Q[0, 0], e * .6)]])
    g.poli(L(1), EM); g.poli(kecil(.008), HT); g.poli(kecil(.012), MR); g.poli(kecil(.034), EM); g.poli(kecil(.037), HT); g.poli(kecil(.041), '#5a1512')
    # rangkaian daun di bingkai merah
    T = np.gradient(R, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]); n = 27
    for i in range(1, n):
        s_ = d[-1] * (i + .3) / (n + .8); q = np.array([np.interp(s_, d, R[:, k]) for k in (0, 1)]); nn = np.array([np.interp(s_, d, N[:, k]) for k in (0, 1)]); tt = np.array([nn[1], -nn[0]]); c = q + nn * .023
        for sg in (1, -1): m = np.array([sg, 1]); e = .0105; P = [c + tt * e * 1.25, c + nn * e * .62, c - tt * e * 1.25, c - nn * e * .62]; g.poli(np.array(P) * m, EM2 if i % 2 else '#e8dcc0', siluet=False)
    # latar kebun: gradasi hijau tua di bawah
    for sg in (1, -1):
        m = np.array([sg, 1])
        # cabang pohon hayat
        for y, x1, y1, r in ((.40, .205, .425, .0085), (.475, .165, .520, .0075), (.555, .128, .610, .0065), (.635, .092, .695, .0055), (.710, .060, .775, .0045), (.785, .034, .845, .0035)):
            B = [(0, y - .035), (x1 * .35, y - .022), (x1 * .72, y - .002), (x1 * .92, y1 - .010), (x1 * .86, y1 + .020), (x1 * .70, y1 + .012)]; g.sapuan(np.array(B) * m, [r, r * .85, r * .7, r * .55, r * .4, r * .3], EM, siluet=False)
            for u in np.linspace(.22, .95, 6):
                p = np.array([np.interp(u, np.linspace(0, 1, 6), [b[k] for b in B]) for k in (0, 1)])
                for up in (1, -1): a = (1.15 if up > 0 else -1.0) + .25 * u; dr = np.array([np.cos(a) * .55, np.sin(a)]); o_ = np.array([-dr[1], dr[0]]); l = .030 * (r / .0085) ** .5; P = [p, p + dr * l * .45 + o_ * l * .24, p + dr * l, p + dr * l * .45 - o_ * l * .24]; g.poli(kurva(np.array(P) * m, 5), HJ2 if up > 0 else HJ, EM2, .0014, siluet=False)
            c = np.array([x1 * .70, y1 + .012]); 
            for a in np.arange(5) * TAU / 5: g.bulat((c + np.array([np.cos(a), np.sin(a)]) * .0085) * m, .0062 * (r / .0085) ** .4, MR2, siluet=False)
            g.bulat(c * m, .0055, EM2)
        # burung di dahan
        for bx, by, z in ((.105, .452, 1.), (.080, .585, .72)):
            q = lambda x, y: np.array([bx + x * z, by + y * z]) * m; g.poli(kurva([q(-.040, .020), q(-.012, .012), q(.012, .014), q(.026, .030), q(.036, .034), q(.028, .044), q(.014, .040), q(-.004, .030), q(-.022, .028)], 6), BR, EM2, .0016, False); g.bulat(q(.0255, .0375), .0022 * z, KR); g.poli([q(.034, .040), q(.047, .034), q(.034, .033)], EM2, siluet=False); g.poli(kurva([q(-.018, .022), q(-.002, .020), q(.008, .028), q(-.008, .032)], 5), HJ2, EM2, .0012, False)
        # api kecil dan daun di samping gapura
        for x, y, z in ((.185, .200, 1.), (.232, .262, .9), (.205, .315, .8), (.150, .150, .8)):
            for a, w in ((-.55, HJ), (.55, HJ), (0, HJ2)): dr = np.array([np.sin(a), np.cos(a)]); o_ = np.array([-dr[1], dr[0]]); p = np.array([x, y - .02]); l = .058 * z * (1 if a == 0 else .80); g.poli(kurva(np.array([p, p + dr * l * .40 + o_ * l * .20, p + dr * l, p + dr * l * .40 - o_ * l * .20]) * m, 6), w, EM2, .0016, False)
            g.bulat(np.array([x, y - .012]) * m, .0075 * z, MR2, EM2, .0014)
    g.sapuan([(0, .30), (.004, .45), (-.004, .60), (.002, .75), (0, .90)], [.020, .017, .013, .009, .003], EM, HT, .0018, False)
    for y in np.linspace(.36, .80, 12): g.sapuan([(-.010 * (1.1 - y), y), (.010 * (1.1 - y), y + .008)], [.0012, .0012], '#8a5a18', siluet=False)
    # gapura bertangga
    g.poli([(-.118, .046), (.118, .046), (.108, .075), (-.108, .075)], '#b98b3a', HT, .0018, False); g.poli([(-.100, .075), (.100, .075), (.092, .100), (-.092, .100)], EM, HT, .0018, False); g.poli([(-.085, .100), (.085, .100), (.085, .240), (-.085, .240)], KR, HT, .0018, False)
    for sg in (1, -1): m = np.array([sg, 1]); g.poli(np.array([(.062, .100), (.080, .100), (.080, .240), (.062, .240)]) * m, MR2, EM2, .0018, False); [g.bulat((sg * .071, y), .0055, EM2) for y in (.125, .150, .175, .200, .222)]
    g.poli([(-.050, .100), (.050, .100), (.050, .200), (.030, .222), (0, .232), (-.030, .222), (-.050, .200)], '#5d3416', EM, .0024, False); g.sapuan([(0, .100), (0, .230)], [.0014, .0014], EM2, siluet=False); [g.bulat((sg * .008, .155), .0032, EM2) for sg in (-1, 1)]
    for sg in (1, -1): [g.poli(np.array([(.012, y0), (.042, y0), (.042, y1), (.012, y1)]) * (sg, 1), '#7a4a20', EM, .0014, False) for y0, y1 in ((.110, .145), (.165, .198))]
    for w_, y0, h_, c in ((.128, .240, .034, MR), (.100, .270, .032, HJ), (.072, .298, .030, MR)): g.poli([(-w_, y0), (w_, y0), (w_ * .80, y0 + h_ * .55), (w_ * .55, y0 + h_), (-w_ * .55, y0 + h_), (-w_ * .80, y0 + h_ * .55)], c, EM2, .0022, False); [g.sapuan([(x, y0 + .003), (x * .72, y0 + h_ * .9)], [.0009, .0009], EM, siluet=False) for x in np.linspace(-w_ * .85, w_ * .85, 13)]
    g.poli(kurva([(-.022, .326), (.022, .326), (.012, .348), (0, .372), (-.012, .348)], 6), EM2, HT, .0014, False)
    [g.sapuan([(-.104 + .0 * i, .0585 + .0), (.104, .0585)], [.0010, .0010], HT, siluet=False) for i in (0,)]; [g.sapuan([(x, .0470), (x * .95, .0740)], [.0009, .0009], HT, siluet=False) for x in np.linspace(-.10, .10, 9)]
    for sg in (1, -1): [g.lubang((sg * x, y), (.0050, .0095), sg * a) for x, y, a in ((.205, .385, .5), (.222, .345, .3), (.176, .455, .5), (.148, .520, .5), (.128, .335, 0), (.150, .250, .2), (.118, .400, .4))]
    return g
def tokoh(px=1500):
    """Tokoh wayang ciptaan sendiri (bukan tokoh pakem): badan; lengan terpisah."""
    KL, KB = '#e7b553', '#5b3218'; g = Gambar(-.34, -.03, .30, 1.06, px)
    # kain belakang menjuntai
    g.poli(kurva([(-.02, .500), (.045, .495), (.050, .400), (.000, .330), (-.060, .270), (-.130, .200), (-.215, .135), (-.262, .120), (-.232, .185), (-.200, .260), (-.150, .350), (-.095, .440)], 8), KB, EM2, .004)
    for i in range(6): a = np.array([-.035 - .012 * i, .470 - .022 * i]); b = np.array([-.075 - .032 * i, .300 - .030 * i]); g.sapuan([a, (a + b) / 2 + (-.010, 0), b], [.0022, .0022], EM, siluet=False)
    # kaki
    for H, Kn, A, uj in (((-.030, .340), (-.070, .200), (-.112, .055), 1), ((.055, .350), (.110, .215), (.130, .055), 1)): g.sapuan([H, Kn, A], [.044, .030, .0165], KL, HT, .0024); g.poli(kurva([(A[0] - .021, .026), (A[0] - .013, .058), (A[0] + .014, .054), (A[0] + .040, .026), (A[0] + .082, .020), (A[0] + .084, .006), (A[0] + .02, .003), (A[0] - .019, .006)], 6), KL, HT, .0024); g.sapuan([(A[0] - .022, .078), (A[0] + .022, .082)], [.0085, .0085], EM2, HT, .0018)
    g.poli([(-.155, -.012), (.245, -.012), (.235, .010), (-.145, .010)], MR, EM, .004)
    # kain depan bermotif
    P = kurva([(-.052, .520), (.055, .520), (.100, .470), (.128, .395), (.118, .310), (.078, .255), (.030, .285), (-.010, .270), (-.048, .300), (-.080, .390), (-.075, .470)], 8); g.poli(P, '#6f2a1a', EM2, .0042)
    dalam = lambda *q: d_poli(np.array([a for a, _ in q], float), np.array([b for _, b in q], float), P) < 0
    for i in range(-8, 9):
        for j in range(20):
            x, y = i * .026 + (j % 2) * .013, .25 + j * .0145
            if dalam((x, y), (x + .010, y), (x - .010, y), (x, y + .011), (x, y - .011)).all(): g.poli([(x + .0085, y), (x, y + .0062), (x - .0085, y), (x, y - .0062)], EM2, siluet=False); g.bulat((x, y), .0022, '#6f2a1a')
    g.poli(kurva([(.018, .515), (.058, .512), (.075, .420), (.080, .320), (.066, .205), (.046, .185), (.030, .215), (.024, .330), (.016, .430)], 8), HJ, EM2, .0036); [g.sapuan([(.030 + .010 * i, .490), (.036 + .010 * i, .350), (.040 + .006 * i, .225)], [.0013, .0013], EM2, siluet=False) for i in range(4)]
    # badan ramping
    g.poli(kurva([(.010, .752), (.062, .758), (.115, .742), (.158, .722), (.166, .692), (.128, .662), (.088, .620), (.062, .565), (.056, .515), (-.050, .515), (-.050, .570), (-.066, .630), (-.098, .680), (-.128, .708), (-.122, .736), (-.075, .748)], 8), KL, HT, .0028)
    g.poli([(-.062, .488), (.066, .488), (.070, .528), (-.060, .528)], HJ, EM2, .0036); g.bulat((.012, .508), (.020, .024), EM2, HT, .002); g.bulat((.012, .508), (.009, .011), MR2)
    # kalung dan selempang
    g.poli(kurva([(-.040, .746), (.000, .690), (.045, .668), (.080, .700), (.092, .748), (.066, .728), (.042, .708), (.010, .722), (-.012, .750)], 6), EM2, HT, .002); [g.bulat(c, .0062, MR2, HT, .0012) for c in ((-.018, .722), (.010, .698), (.045, .686), (.074, .714))]; g.sapuan([(-.098, .712), (-.030, .640), (.035, .560), (.052, .530)], [.0075, .0075, .0075, .0075], MR2, EM2, .002, False)
    # leher, kepala menunduk, hidung runcing
    g.poli(kurva([(.020, .745), (.064, .748), (.064, .790), (.080, .815), (.030, .840), (.016, .800)], 6), KL, HT, .0024); g.olah = lambda P: (P - (.045, .815)) @ np.array([[np.cos(.17), -np.sin(.17)], [np.sin(.17), np.cos(.17)]]) + (.045, .815); W = kurva([(.018, .930), (.070, .944), (.112, .934), (.140, .912), (.178, .886), (.226, .856), (.232, .848), (.212, .846), (.186, .848), (.196, .838), (.184, .831), (.190, .822), (.176, .816), (.164, .800), (.132, .790), (.090, .796), (.052, .812), (.022, .850), (.006, .890)], 8); g.poli(W, KR, HT, .0026)
    g.sapuan([(.100, .892), (.124, .884), (.150, .868)], [.0012, .0042, .0010], HT, siluet=False); g.bulat((.126, .8825), .0024, KR); g.sapuan([(.092, .908), (.122, .906), (.150, .892)], [.0010, .0030, .0010], HT, siluet=False); g.sapuan([(.158, .826), (.176, .829), (.190, .826)], [.0010, .0024, .0010], MR2, siluet=False); g.sapuan([(.196, .852), (.207, .850)], [.0014, .0010], HT, siluet=False)
    # rambut bergelung supit dan jamang
    g.sapuan([(.050, .925), (-.010, .888), (-.052, .868), (-.110, .885), (-.142, .938), (-.128, .996), (-.076, 1.018), (-.034, .990), (-.044, .955), (-.074, .956)], [.034, .036, .034, .032, .028, .024, .020, .016, .012, .009], HT, EM, .003); [g.bulat(c, .0058, EM2) for c in ((-.052, .868), (-.092, .876), (-.124, .908), (-.137, .948), (-.120, .988), (-.080, 1.008), (-.012, .888))]
    g.poli(kurva([(.122, .946), (.080, .958), (.030, .948), (-.012, .918), (-.022, .880), (.000, .872), (.018, .902), (.052, .922), (.092, .928), (.126, .922)], 6), EM2, HT, .0022); [g.bulat(c, .0060, MR2, HT, .0012) for c in ((.098, .938), (.062, .938), (.028, .924), (.004, .898))]
    g.poli(kurva([(.104, .942), (.128, .938), (.140, .962), (.128, .996), (.106, .974)], 6), EM2, HT, .002); g.bulat((.121, .962), .0062, HJ2)
    g.poli(kurva([(.026, .872), (.052, .880), (.058, .850), (.040, .822), (.022, .842)], 6), EM2, HT, .002); g.bulat((.040, .853), .0070, MR2); g.sapuan([(.036, .826), (.030, .790), (.020, .764)], [.0050, .0040, .0025], EM2, HT, .0014)
    g.lubang((-.088, .946), (.0085, .0150), .2); g.olah = lambda P: P; [g.lubang(c, r, a) for c, r, a in (((-.150, .250), (.0050, .0140), -.6), ((-.180, .200), (.0050, .0130), -.7), ((-.105, .330), (.0050, .0140), -.45))]
    return g
def lengan(ruas, px=1500):
    """ruas 'atas' (bahu di 0,0 ke bawah .190) atau 'bawah' (siku di 0,0 ke bawah .195 + tangan)."""
    KL = '#e7b553'; g = Gambar(-.05, -.27, .06, .04, px)
    if ruas == 'atas': g.sapuan([(0, 0), (.002, -.09), (0, -.180)], [.0205, .0175, .0130], KL, HT, .0024); g.sapuan([(-.016, -.070), (.018, -.070)], [.0110, .0110], EM2, HT, .0018); g.poli(kurva([(-.006, -.060), (.008, -.060), (.016, -.036), (.001, -.022), (-.014, -.036)], 5), EM2, HT, .0016); g.bulat((.001, -.044), .0050, MR2); g.bulat((0, 0), .0060, EM2, HT, .0016)
    else: g.sapuan([(0, 0), (.001, -.09), (0, -.170)], [.0145, .0125, .0085], KL, HT, .0024); g.sapuan([(-.012, -.150), (.012, -.150)], [.0110, .0110], EM2, HT, .0018); g.poli(kurva([(-.008, -.166), (.008, -.166), (.014, -.190), (.011, -.222), (.004, -.246), (-.002, -.244), (-.006, -.215), (-.018, -.196), (-.012, -.180)], 6), KL, HT, .0022); g.sapuan([(.003, -.196), (.006, -.236)], [.0008, .0008], HT, siluet=False); g.bulat((0, 0), .0050, EM2, HT, .0014)
    return g
# ---------------------------------------------------------------- lembar kulit: siluet -> ekstrusi tipis, gambar dipakai bersama muka depan dan belakang
def lembar(g_, H, y0, z=0., cermin_=False, nama='wayang', sisi=880, tol=.0014, tebal=.0022):
    """Gambar -> Jala bertekstur. H = tinggi (m), y0 = letak dasar pada sumbu Y alat."""
    A_ = np.pad(np.asarray(g_.a, float) / 255., 2); C = [approximate_polygon(c, tol * g_.px) for c in find_contours(A_, .5)]; C = [np.column_stack([(c[:-1, 1] - 2) / g_.px + g_.b[0], g_.b[3] - (c[:-1, 0] - 2) / g_.px]) for c in C if len(c) > 5]; lu = [abs(_luas(c)) for c in C]; i0 = int(np.argmax(lu)); lb = [c for i, c in enumerate(C) if i != i0 and lu[i] > 2e-5]
    j = ekstrusi(C[i0] * H, tebal, tebal * .22, lubang=[c * H for c in lb], n=1); im = g_.im.copy(); ps = Image.new('RGB', im.size, '#c79a3c'); ps.paste(im, (0, 0), g_.a); sk = min(1., sisi / max(im.size)); im = ps.resize((int(im.width * sk), int(im.height * sk)), Image.LANCZOS); bh = Bahan(nama, '#ffffff', .46, 0., t_warna=jpeg(np.asarray(im), 82, 1)); UV = np.clip(np.column_stack([(j.V[:, 0] / H - g_.b[0]) / (g_.b[2] - g_.b[0]), (g_.b[3] - j.V[:, 1] / H) / (g_.b[3] - g_.b[1])]), 0, 1)
    q = Jala(j.V + (0, y0, z), j.F, j.N, bh, UV); return q if not cermin_ else (lambda c: Jala(c.V, c.F, c.N, bh, UV))(cermin(Jala(q.V, q.F, q.N, None)))
# ---------------------------------------------------------------- orang dan busana
o = Orang('Dalang', 1.66, 1, usia=.78, berat=.56, kulit='#a9764e', detail=wajah(517, 'oval'), seed=517, senyum=.40, bibir='#9c5a4a', rambut='#8f8b86', alis_tebal=1.15); rambut(o, 'pendek', topi=(1.33, .12)); janggut(o, 'kumis_tebal', '#a5a19b'); o.B = B = Busana(o); k = B.k; em, ht = '#d6a83f', '#1c2130'
wiru = lambda P, B_: .0040 * k * np.abs(np.sin(P[:, 0] / (.0105 * k) * np.pi)) * ss((.034 * k - np.abs(P[:, 0] + .012 * k)) / (.008 * k)) * (P[:, 2] > 0) * ss((B.y_pinggul + .02 * k - P[:, 1]) / (.10 * k))
rk = rok(o, '#6b3d1f', y_hem=.070, kembang=.026, lipat=.30, segitiga=2500, motif=batik(o, '#e6cd97', '#2c170c', .078, uv=uv_kaki, gaya='lereng') + [(lambda P, i: np.where(P[:, 2] > 0, np.abs(P[:, 0] + .012 * k) - .0315 * k, 1.), '#54301a'), (lambda P, i: np.where(P[:, 2] > 0, np.maximum(np.abs(((P[:, 0] / (.0105 * k)) + .5) % 1. - .5) * .0105 * k - .0011 * k, np.abs(P[:, 0] + .012 * k) - .0320 * k), 1.), '#2c170c')], relief=wiru)
y0 = B.y_pinggul - .035 * k; L_ = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); bj = kemeja(o, ht, lengan=1.90, masuk=False, y_hem=y0, saku_=(), kancing_=None, tinggi_kerah=.034, jatuh=None, lapis=[rk], bobot=B.bobot_rok, longgar=.012, kembang=.006, motif=[(lambda P, i: np.where(P[:, 2] > 0, np.abs(np.abs(P[:, 0]) - .0205 * k) - .0026 * k, 1.), em, .38, .7), (lambda P, i: np.where(B.aw(P) > .5, np.abs((1.90 - B.lengan(P)[0]) * L_ - .030 * k) - .0032 * k, 1.), em, .38, .7), (lambda P, i: np.where(B.aw(P) < .5, np.abs(P[:, 1] - y0 - .016 * k) - .0026 * k, 1.), em, .38, .7)])
f = luar(o); yk = o.titik_kerah[2][1] if hasattr(o, 'titik_kerah') else o.J['joint-l-clavicle'][1]; kancing(o, [(0, y) for y in np.arange(yk - .030 * k, B.y_pinggang + .060 * k, -.052 * k)], r=.0068, warna='#d8b04a', logam_=1., f=f)
yp = B.y_pinggang + .004 * k; ph_ = lambda P: np.arctan2(P[:, 0], P[:, 2]) * .155 * k
def cinde(P, i): u, v = ph_(P) / (.030 * k), (P[:, 1] - yp) / (.022 * k); a, b = u - np.floor(u) - .5, v - np.floor(v + .5); return (np.abs(a) + np.abs(b) * .72 - .30) * .030 * k * np.where(np.abs(np.abs(a) + np.abs(b) * .72 - .18) < .035, -1, 1) * .6
sabuk(o, y=yp, lebar=.092, tebal=.0042, cat=kain('#1d6146', .62, [(cinde, em, .4, .6), (lambda P, i: np.abs(np.abs(P[:, 1] - yp) - .0385 * k) - .0022 * k, em, .4, .6)], (), .06, k), gesper=None, naik=.0012, nama='stagen'); sabuk(o, y=yp - .004 * k, lebar=.030, tebal=.0032, warna='#2a1a10', gesper='#d9ac3f', bentuk_gesper='oval', f=luar(o, tempel=True), naik=.0012)
sepatu(o, 'datar', '#17161a', sol='#0d0d0f', kasar=.42)
# ---------------------------------------------------------------- blangkon: kain batik berlipit, lis depan, mondolan di belakang
def blangkon(o, y=1.30, miring=-.08):
    a, b, c = ukur_kepala(o, y, .20); t = Topi(o); K = o.K; jm = K.jm; h_ = K.atas - y + .42; br = [(y - .02, a - .07, b - .07, c), (y, a + .02, b + .02, c)] + [(y + h_ * np.sin(q), (a + .05) * np.cos(q) ** .62 if q < 1.55 else .01, (b + .05) * np.cos(q) ** .62 if q < 1.55 else .01, c - .10 * np.sin(q)) for q in np.linspace(.10, 1.50, 12)]
    zt = lambda P: P[:, 2] - c * jm; an = lambda P: np.arctan2(P[:, 0], zt(P)); yr = lambda P: (P[:, 1] - K.ye) / jm - y
    def lipit(P): u = np.abs(an(P)); w = yr(P) - (P[:, 2] - K.zt) / jm * miring; s_ = (w - .34 * u) / .29; return ss((u - .20) / .10) * ss((2.25 - u) / .45) * ss((h_ * .78 - w) / .25) * ss((w - .22) / .06), np.abs((s_ % 1.) - .5) * 2
    uvb = lambda o_, P: (an(P) * 2.6 * jm, P[:, 1] + .25 * np.abs(P[:, 0])); mt = batik(o, '#e4c78f', '#26140b', .0225, uv=uvb, gaya='bunga')
    gr = lambda P, i: (lambda q: (q[1] - .13 * q[0]) * .145 * jm)(lipit(P)); lis = lambda P, i: np.abs(yr(P) - .10 - (P[:, 2] - K.zt) / jm * miring) * jm - .075 * jm; lis2 = lambda P, i: np.abs(np.abs(yr(P) - .10 - (P[:, 2] - K.zt) / jm * miring) * jm - .085 * jm) - .010 * jm
    depan = lambda P, i: np.where(zt(P) > 0, (np.abs(P[:, 0]) / jm - .62 * np.clip(1 - (yr(P) - .18) / (h_ * .72), 0, 1)) * jm, 1.); tepi_ = lambda P, i: np.abs(depan(P, i)) - .022 * jm; ck = kain('#5a2f18', .82, mt + [(gr, '#2a160c'), (depan, '#3d1f10'), (tepi_, '#e4c78f'), (lis, '#2a160c'), (lis2, '#d9b46a')], (), .07, jm / .031)
    tg = lambda P: (lambda q: -.045 * jm * q[0] * np.exp(-(q[1] / .20) ** 2))(lipit(P)) + .018 * jm * ss(-depan(P, None) / (.03 * jm)); t.tambah(kulit_topi(o, br, 52, miring=miring), ck, tinggi=tg, kepadatan=1.3)
    m = np.array([0, K.ye + (y + .44) * jm, (c - b - .24) * jm]); t.tambah(ubah(bola((.84 * jm, .62 * jm, .56 * jm), sisi=26, baris=15), rotx(-.25), m), kain('#5a2f18', .82, batik(o, '#e4c78f', '#26140b', .0225, uv=lambda o_, P: (np.arctan2(P[:, 0] - m[0], -(P[:, 2] - m[2])) * .55 * jm, P[:, 1]), gaya='bunga'), (), .07, jm / .031), kepadatan=1.); t.tambah([sapu(haluskan_jalur([m + np.array([sg * .14, .08, -.50]) * jm, m + np.array([sg * .44, .00, -.52]) * jm, m + np.array([sg * .78, -.26, -.36]) * jm, m + np.array([sg * .94, -.50, -.16]) * jm], 5), persegi(.26 * jm, .045 * jm, .02 * jm, 1), atas=(0, .2, -1), skala=np.interp(np.linspace(0, 1, 16), [0, .4, 1], [.55, 1., .35])) for sg in (-1, 1)] + [ubah(bola((.15 * jm, .13 * jm, .10 * jm), sisi=14, baris=9), None, m + np.array([0, .08, -.52]) * jm)], kain('#3d1f10', .82), kepadatan=.8); t.pasang_(512); return t
blangkon(o); o.rakit(1536, 896, q=80)
g = rig_awal(o)
# ---------------------------------------------------------------- keris di pinggang belakang (warangka gayaman, gandar, hulu)
bk = Benda('keris'); kj, kt = kayu('#7d4a25', '#3d2010', 0, .5, .30), kayu('#4f2a16', '#24110a', 1, .4, .28); Mw = Medan().tambah(kotak((0, 0, 0), (.070, .040, .021), .009)).tambah(elips((-.040, .012, 0), (.034, .026, .0125)), .014).tambah(elips((.046, .006, 0), (.026, .020, .0115)), .012).kurang(elips((.004, .036, 0), (.030, .018, .04)), .006); bk.tambah(dari_medan(Mw, .0036, 900), kj, kepadatan=1.1)
bk.tambah(bubut([(0, -.330), (.0070, -.329), (.0085, -.322), (.0095, -.20), (.0118, -.016), (.0118, 0)], 20, elips=(1., .62), acuan=(1, 0, 0), tajam=50), logam('#c99b3a', .28, .05, 1), kepadatan=.8); bk.tambah([bubut([(.0095, .018), (.0125, .021), (.0125, .027), (.0085, .032), (.0070, .040)], 20, tajam=40)], logam('#d9ac3f', .22, .04), kepadatan=.7); bk.tambah(sapu(haluskan_jalur([(0, .036, 0), (0, .056, 0), (-.004, .080, 0), (-.016, .102, 0), (-.032, .114, 0)], 5), lingkaran(1., 14, (1., .78)), skala=np.interp(np.linspace(0, 1, 21), [0, .25, .6, .9, 1], [.0080, .0120, .0110, .0125, .0070])), kt, kepadatan=.9); bk.rakit(384)
fb = luar(o, tempel=True); yb_ = B.y_pinggang + .028 * k; Sk, Nk = sinar(fb, np.array([[-.020 * k, yb_, -.40 * k]]), np.array([[0, 0, 1.]])); zk = Sk[0, 2] - .0135 * k; pm = lambda m_: np.stack([(-np.cos(m_), -np.sin(m_), 0), (np.sin(m_) * -1, np.cos(m_), 0), (0, 0, -1.)], 1); RK_ = pm(.62); RK_ = RK_ if np.linalg.det(RK_) > 0 else RK_ * (1, 1, -1); tempel_benda(g, bk, 'badan', (-.040 * k, yb_ + .040 * k, zk), RK_)
# ---------------------------------------------------------------- gunungan dan wayang sebagai alat
tk_ = lambda P, N, px, i: (lambda v: dict(warna=np.clip(np.tile(lin('#c99a52'), (len(P), 1)) * (1 + .30 * v)[:, None] * (.65 + .35 * ss((P[:, 1] + .02) / .25))[:, None], 0, 1), kasar=np.full(len(P), .30), logam=np.zeros(len(P))))(fbm(P / np.array([.004, .06, .004]), 3, 4))
def gapit(a, y1, x1=0.):
    """Gapit tanduk: gagang bulat di bawah, terbelah menjepit lembar kulit di kedua muka."""
    a.tambah(bubut([(0, -.150), (.0030, -.149), (.0048, -.135), (.0078, -.095), (.0088, -.055), (.0084, 0), (.0088, .045), (.0072, .062), (.0050, .074), (0, .076)], 18, tajam=60), tk_, kepadatan=1.); q = np.linspace(0, 1, 12); [a.tambah(sapu(np.column_stack([x1 * np.sin(q * np.pi) * .5, .060 + (y1 - .060) * q, sg * np.interp(q, [0, .05, 1], [.0020, .0030, .0024])]), persegi(.0060, .0030, .0010, 1), skala=np.interp(q, [0, .1, 1], [1.3, 1.15, .40]), atas=(0, 0, 1)), tk_, kepadatan=.7) for sg in (-1, 1)]; return a
bt = [kapsul((0, -.075, 0), (0, .050, 0), .0086)]
a = gapit(Alat('gunungan', 'genggam', .0086, bt), .455, .006); q_ = lembar(gunungan(), .450, .066, nama='gunungan'); q_.tulang = None; a.bening.append(q_); GR = pasang_bertulang(g, 'kanan', 'gunungan', a, {}, 256, miring=-.10)
HW, YW = .425, .072; bh_, bb_ = np.array([-.142, .698]), np.array([.106, .708]); a = gapit(Alat('wayang', 'genggam', .0086, bt), YW + .90 * HW, -.010); q_ = lembar(tokoh(), HW, YW, cermin_=True, nama='wayang'); q_.tulang = None; a.bening.append(q_)
SH = {'depan': np.array([bh_[0] * HW, YW + bh_[1] * HW, .0042]), 'belakang': np.array([bb_[0] * HW, YW + bb_[1] * HW, -.0042])}; atas_, bawah_ = lengan('atas', 1200), lengan('bawah', 1200); tl = {}
for n, c in SH.items():
    zz = .0022 * np.sign(c[2]); qa, qb = lembar(atas_, HW, 0., 0., True, 'lengan_wayang', 256), lembar(bawah_, HW, 0., 0., True, 'lengan_wayang2', 256); qa.V = qa.V + c; qb.V = qb.V + c + (0, -.180 * HW, zz); qa.tulang, qb.tulang = 'wy_atas_' + n, 'wy_bawah_' + n; a.bening += [qa, qb]; tl['wy_atas_' + n] = (None, c); tl['wy_bawah_' + n] = ('wy_atas_' + n, c + (0, -.180 * HW, 0)); tl['tuding_' + n] = ('wy_bawah_' + n, c + (0, -.405 * HW, zz * 1.8)); a.tambah(silin(c + (0, -.405 * HW + .006, zz * 1.8), c + (0, -.405 * HW - .300, zz * 1.8), .0011, .0019, bevel=.0004, sisi=8), tk_, tulang='tuding_' + n, kepadatan=.4)
GL = pasang_bertulang(g, 'kiri', 'wayang', a, tl, 256, miring=-.10); AW = g.A['wayang']; RW_ = AW['R']
def ayun(nm, dasar_, kuat_, ph): return lambda W, P: W[g.r.induk[nm]][:3, :3] @ RW_ @ rotz(-(float(P['_kw'].get(nm, dasar_)) + kuat_ * ombak(P, .5, ph))) @ RW_.T
SD = {'wy_atas_depan': (.30, .05, 0.), 'wy_bawah_depan': (1.05, .07, .8), 'wy_atas_belakang': (-.20, .05, 2.), 'wy_bawah_belakang': (.55, .07, 2.7)}
for nm, v in SD.items(): g.gantung[nm] = ayun(nm, *v)
def tuding(n):
    def f_(W, P):
        H = W['tangan_kiri']; w = lambda p: H[:3, :3] @ (AW['c'] + RW_ @ np.asarray(p, float) * k - g.r.pos['tangan_kiri']) + H[:3, 3]; p0 = W['tuding_' + n][:3, 3]; p1 = w((-.010 if n == 'depan' else .012, -.055, .020)); return dari_ke(H[:3, :3] @ RW_[:, 1] * -1, p1 - p0) @ H[:3, :3]
    return f_
for n in SH: g.gantung['tuding_' + n] = tuding(n)
# ---------------------------------------------------------------- gerak
def gn(x, y, z, gul=0., yaw=0., cond=0., **e): Z = np.array([np.sin(yaw) * np.cos(cond), np.sin(cond), np.cos(yaw) * np.cos(cond)]); return g.ik_alat('gunungan', (x, y, z), (-np.sin(gul), np.cos(gul), 0), Z, **{**dict(siku=(-.75, -1, -.35), kaku=1.8), **e})
def wy(x, y, z, gul=0., yaw=0., cond=0., **e): Z = np.array([np.sin(yaw) * np.cos(cond), np.sin(cond), np.cos(yaw) * np.cos(cond)]); return g.ik_alat('wayang', (x, y, z), (-np.sin(gul), np.cos(gul), 0), Z, **{**dict(siku=(.75, -1, -.35), kaku=1.8), **e})
R0, L0 = gn(-.265, -.150, .285, .10, .10, -.05), wy(.265, -.150, .285, -.08, -.10, -.05); P0 = dasar_klip(g, dict(jari=GR, tangan=R0), dict(jari=GL, tangan=L0), ayun=.30, kuat=.62, Dj=1.25, jalan_kw=dict(lutut=.85), kepala=(.02, .04, 0))
def A_(kw=None, **e): P = g.pose(P0, **e); P['kw2'] = kw or {}; return P
def klip_(nama, D, kunci_, fn_kw):
    f_ = g.jalur(kunci_)
    def fn(t): P = f_(t); P['_kw'] = {**P['_kw'], **fn_kw(t)}; return g.hidup(P, t, D, .7)
    g.klip(nama, D, fn)
jd = lambda t, a_, b_, r=.4: float(ss((t - a_) / r) * ss((b_ - t) / r)); bicara = lambda t, a_, b_: jd(t, a_, b_, .15) * (.045 + .040 * np.sin(TAU * 2.6 * t) + .020 * np.sin(TAU * 4.1 * t))
# wayang bercerita: terangkat, mengangguk, menunjuk; dalang menoleh dan bersuara
rs = gn(-.285, -.190, .270, .16, .16, -.05); w1 = A_(tangan_kanan=rs, tangan_kiri=wy(.290, -.070, .330, .04, -.14), kepala=(.0, .24, .02), leher=(0, .08, 0), dada=(0, .06, 0), badan=(.02, .03, 0), pandang=(.08, .02)); w2 = A_(tangan_kanan=rs, tangan_kiri=wy(.262, -.050, .345, .15, -.10), kepala=(-.02, .20, .06), leher=(0, .08, 0), dada=(.02, .03, 0), badan=(.03, .02, 0), pandang=(.08, .05)); w3 = A_(tangan_kanan=rs, tangan_kiri=wy(.330, -.080, .315, -.10, -.20), kepala=(.03, .28, -.03), leher=(0, .08, 0), dada=(0, .08, 0), badan=(.01, .04, 0), pandang=(.10, .0))
D1 = 8.4; ks = [(0, P0), (1.0, w1), (1.7, w2), (2.2, w1), (2.8, w2), (3.6, w3), (4.4, w3), (5.2, w1), (5.8, w2), (6.4, w1), (7.1, w1), (D1, P0)]
def kw1(t): m = jd(t, .8, 7.4, .6); s1 = np.sin(TAU * .85 * t); return dict(wy_atas_depan=.30 + m * (.75 + .35 * s1) + .25 * jd(t, 3.3, 4.8), wy_bawah_depan=1.05 + m * (.10 + .45 * np.sin(TAU * .85 * t - .9)) - .75 * jd(t, 3.3, 4.8), wy_atas_belakang=-.20 + m * .22 * np.sin(TAU * .85 * t + 1.), wy_bawah_belakang=.55 + m * .30 * np.sin(TAU * .85 * t + .2), rahang=bicara(t, 1.0, 3.2) + bicara(t, 3.5, 7.0))
def klip_bicara(nama, D, kunci_, fn_kw):
    f_ = g.jalur(kunci_)
    def fn(t): P = f_(t); q = fn_kw(t); r = q.pop('rahang', 0.); P['_kw'] = {**P['_kw'], **q}; P['R']['rahang'] = rotx(max(r, 0.)); return g.hidup(P, t, D, .7)
    g.klip(nama, D, fn)
klip_bicara('Memainkan Wayang', D1, ks, kw1)
# gunungan: terangkat ke tengah, melayang membentuk busur sambil bergetar, lalu kembali
ls = wy(.290, -.200, .260, -.14, -.16, -.05); G_ = lambda x, y, z, gul, yaw=0., hd=0., **e: A_(tangan_kiri=ls, tangan_kanan=gn(x, y, z, gul, yaw), kepala=(-.02 - .10 * max(y, 0) * 3, hd, .02), leher=(0, hd * .3, 0), dada=(-.02, -.5 * hd * .2, 0), badan=(.01, 0, 0), pandang=(-.04, .04), **e)
g1, g2, g3, g4, g5 = G_(-.190, -.040, .365, .0, .05, -.12), G_(-.100, -.070, .385, -.24, -.12, -.02), G_(-.230, .050, .350, .26, .14, -.20), G_(-.330, -.030, .310, .42, .22, -.26), G_(-.205, .000, .365, .04, .04, -.12); D2 = 8.4; ks = [(0, P0), (1.0, g1), (2.0, g2), (3.0, g3), (3.8, g4), (4.8, g3), (5.7, g2), (6.5, g5), (7.1, g5), (D2, P0)]
f2 = g.jalur(ks); TR_ = lambda P, t: g.tambah(P, tangan_kanan=rotx(0) @ putar(g.A['gunungan']['R'][:, 1], .10 * np.sin(TAU * 2.4 * t) * jd(t, .9, 7.2, .6)))
g.klip('Menggerakkan Gunungan', D2, lambda t: g.hidup(TR_(f2(t), t), t, D2, .7))
bk_ = sorted(g.riwayat, key=lambda r: -r['tangan'])[:6]; print('koreksi terbesar:', [(r['q'], round(r['tangan']), np.round(r['sudut']).astype(int).tolist(), round(r['lebih'], 3)) for r in bk_]); simpan(o, 'dalang', 'Dalang')
