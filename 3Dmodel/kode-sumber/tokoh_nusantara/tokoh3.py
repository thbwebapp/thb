#!/usr/bin/env python3
# Gulita Kecil: Sang Gulita sebelum punya tanduk. Bayangan mungil bermata ungu untuk seri "Sebelum Purnama".
import sys; import numpy as np
import tokoh as T1; from dasar_tokoh import *
from dasar_tokoh import _lapis,_depan,_gelap,_bintang
import tokoh2 as T2; from tokoh2 import *
def gulita_kecil():
    from orang3d import orang; from gerak3d import klip_orang
    def kp(m, o):
        U = m.U; s, hk = U["s"], U["hk"]; F = 1.85; h = hk * F; c = A(0, U["yn"] + h * .40, .03 * s); m.K = dict(c=c, r=(h * .50, h * .42, h * .44), hk=h); m.warna("mata_g", "#ffe6b0", .35, 0, "#b45cff"); m.warna("iris_g", "#8a35e0", .35, 0, "#7a20d8"); m.warna("nyala_g", "#c78aff", .4, 0, "#8a3cff"); m.warna("pupil_g", "#1a0a2c", .4); m.warna("kilap_g", "#ffffff", .3, 0, "#ffffff"); m.warna("tubuh", "#1f1a3a", .9); m.warna("ujung_g", "#4a3f86", .8)
        P = m.permukaan(h=h * .017, segitiga=6500, nama="kepala"); q = lambda x, y, z: c + A(x, y, z) * h
        P.tambah(elips(c + A(0, -.02, 0) * h, A(.52, .40, .43) * h), "kepala", "tubuh", 0); P.tambah(elips(q(0, .16, -.04), A(.40, .30, .36) * h), "kepala", "tubuh", h * .12); P.tambah(kapsul((0, U["yb"] - .04 * s, -.01 * s), (0, U["yn"] + h * .1, 0), .080 * U["g"], .080 * U["g"]), "kepala", "tubuh", h * .06)
        for sd in (-1, 1):                                            # telinga asap menjuntai ke samping
            t = lengkung([q(sd * .30, .28, -.06), q(sd * .58, .40, -.08), q(sd * .82, .22, -.10), q(sd * .90, -.10, -.10), q(sd * .80, -.36, -.08)], 13); P.tambah(tabung(t, np.interp(np.linspace(0, 1, 13), (0, .35, .75, 1), (h * .13, h * .15, h * .115, h * .012))), "kepala", "tubuh", h * .07)
        for x, y1, z in ((-.13, .62, -.10), (.02, .70, -.14), (.15, .60, -.12)): P.tambah(tabung([q(x * .8, .38, -.04), q(x, (y1 + .38) / 2, z * .7), q(x * 1.6, y1, z * 1.7)], [h * .075, h * .05, h * .006]), "kepala", "tubuh", h * .05)
        for n, sd in (("kanan", -1), ("kiri", 1)):
            pm = q(sd * .205, -.04, .395); m.tulang("mata_" + n, "kepala", pm - A(0, 0, .02) * h); E_ = m.permukaan(h=h * .010, segitiga=1100, kaku="mata_" + n, nama="mata_" + n); r = (0, sd * 24, 0); w = lambda x, y, z: pm + A(x + sd * z * .42, y, z) * h; E_.tambah(elips(pm, A(.130, .148, .040) * h, r), None, "mata_g", 0); E_.tambah(elips(w(-sd * .014, -.008, .022), A(.092, .108, .030) * h, r), None, "iris_g", 0); E_.tambah(elips(w(-sd * .016, -.010, .038), A(.052, .064, .024) * h, r), None, "pupil_g", 0); E_.tambah(elips(w(.028, .044, .060), A(.024, .028, .012) * h, r), None, "kilap_g", 0)
        m.tulang("mulut_k", "kepala", q(0, -.225, .385)); B = m.permukaan(h=h * .008, segitiga=400, kaku="mulut_k", nama="mulut_g"); B.tambah(elips(q(0, -.225, .392), A(.042, .026, .022) * h), None, "nyala_g", 0)
    o = dict(nama="gulita_kecil", umur="anak", kelamin="l", kulit="#1f1a3a", tinggi=.92, gemuk=1.12, rambut=dict(gaya="botak"), baju=dict(jenis="gamis", warna="#1f1a3a"), sepatu="#17122c", ekspresi="kaget"); m = orang(o, kp); klip_orang(m, o); m.info.update(jenis="karakter"); m.nama = "gulita_kecil"; s, g, bw, L, T, yb, lp, dd = ukur(m)
    for b in ('sol', 'kaus_kaki'):
        if b in m.bahan: m.warna(b, '#17122c', .9)
    for b in m.bahan: 
        if b in ("kulit", "baju", "sepatu", "baju2", "tubuh"): m.bahan[b]["kasar"] = .9
    for i, x in enumerate((-.75, -.25, .25, .75)): juntai(m, f"asap{i}", "badan", [(x * bw, yb - T * .05, -dd * .95), (x * bw * 1.3, yb - T * .75, -dd * 1.6), (x * bw * 1.5, L * .62, -dd * 2.1)], bw * .30, bw * .05, .018 * s, "tubuh", 7, .010 * s, 900)
    hapus(m, "Lambai", "Bicara", "Duduk") if False else [hapus(m, k) for k in ("Lambai", "Bicara", "Duduk")]
    lahap = {"lengan_kanan": (78, 14, 0), "siku_kanan": 26, "lengan_kiri": (78, 14, 0), "siku_kiri": 26, "badan": (-14, 0, 0), "kepala": (-16, 0, 0)}; aksi(m, "Lahap", 2.2, [(0, {}), (.45, lahap), (1.35, {**lahap, "badan": (-18, 0, 0)}), (1.65, {"badan": (12, 0, 0), "kepala": (12, 0, 0), "lengan_kanan": (30, 20, 0), "siku_kanan": 70, "lengan_kiri": (30, 20, 0), "siku_kiri": 70}), (2.2, {})], "kaget")
    ring = {"badan": (26, 0, 0), "kepala": (4, 0, 0), "lengan_kanan": (60, -6, 0), "siku_kanan": 96, "lengan_kiri": (60, -6, 0), "siku_kiri": 96, "paha_kanan": (24, 4, 0), "paha_kiri": (24, 4, 0), "lutut_kanan": 46, "lutut_kiri": 46, "kaki_kanan": -20, "kaki_kiri": -20}
    aksi(m, "Meringkuk", 3.0, [(0, {}), (.4, ring), (1.5, {**ring, "badan": (30, 0, 0)}), (2.6, ring), (3.0, {})], "takut")
    intip = {"badan": (4, 0, 16), "kepala": (0, 0, 12), "lengan_kiri": (56, 10, 0), "siku_kiri": 60}; aksi(m, "Intip", 3.0, [(0, {}), (.5, intip), (1.6, {**intip, "kepala": (0, -16, 12)}), (2.4, intip), (3.0, {})], "kaget")
    return m
if __name__ == "__main__":
    T1.TOKOH.update(dict(gulita_kecil=gulita_kecil)); T1.buat("gulita_kecil", "hasil", lembar=True)
