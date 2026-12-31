# Rasi, Penjelajah Bintang - rancangan orisinal: pemuda juru peta berambut ikal cokelat hangat, bintik di pipi, rompi kuning kunyit berkantong, celana selutut biru laut, syal hijau toska, tas peta.
from lemari import *
NAMA = "Rasi Penjelajah Bintang"; VERSI = "1.0"
UKURAN = dict(tinggi=1.60, kepala=1.02, kaki=1.0, badan=1.0, lengan=1.0, bahu=1.02, pinggul=.98)
EFEK = dict(utama="#ffc23c", terang="#fff3c4", kedua="#3fb8a8", percik="#ffffff", inti="#ffffff")
def warna():
    bt = [(sd * x, y) for sd in (-1, 1) for x, y in ((.040, 1.286), (.050, 1.291), (.058, 1.284), (.047, 1.279))]
    wajah(kulit="#e8b98e", iris="#4f7d3a", iris_bawah="#b8d86a", mata="lebar", bentuk="bulat", alis="#5a3420", alis_gaya="lembut", mulut="senyum", hidung="bulat", pola="cincin", sorot="ganda", rona_pipi=.22, rona_gaya="lembut", garis_mata="#3a2218", tanda=lambda K: [K.garis([(x - .0009, y), (x + .0009, y)], .0011, "#b87850") for x, y in bt])
    warna_rambut("#7a4526", ujung="#c4803e", y_ujung=1.30, kilau="#f0c48a")
def rambut_r():
    rambut_dasar(); rambut_landak(34, .066, .047, .34, (0, 0, .1), .04, (165, 70), benih=11); rambut_belakang(1.262, lentik=1.4, acak=.020); rambut_ikal(1.258)
    poni_runcing([(-52, -46, -.080, 1.326, .019, -.006, .002), (-28, -30, -.050, 1.342, .022, .007, .004), (-6, -8, -.014, 1.350, .022, -.008, .001), (18, 20, .026, 1.344, .022, .008, .005), (40, 40, .062, 1.334, .020, .006, .002)])
def bekal_r():
    cat_polos(k_tas="#8a5630", k_tali="#6b4226", peta="#f2e4bc", kuningan="#d0a040"); bahan("kilap", "kuningan")
    padat("tas_peta", kotak(A(.158, .742, -.020), (.022, .052, .062), .010), .0040, 900, lambda V: w_batang(V, .70, .84), "k_tas"); padat("tutup_tas", kotak(A(.166, .772, -.020), (.020, .026, .066), .008), .0040, 600, lambda V: w_batang(V, .70, .84), "k_tali")
    jaring("gulungan", gabung(pipa([(.155, .775, -.058), (.150, .905, -.092)], .0135, 10, 4), pipa([(.166, .775, -.030), (.170, .885, -.066)], .0115, 10, 4)), lambda V: w_batang(V, .70, .84), "peta")
    jaring("kompas", elip_jaring(A(0, 1.004, permukaan_z(dada_(False, .022), 0, 1.004) + .004), (.021, .021, .007), None, 9, 18), "badan", "kuningan")
def baju_r():
    k_atasan(False, .004, .345, .050, .041, .775, .012, kulit_=False); kain("k_atas", "#f4ead2", None, [h_belahan(None), h_kancing([1.04, .98, .92], "#b89a6a"), h_lengan(.300, .36, "#2f9c8c")]); k_kerah_lipat("#f4ead2")
    k_jaket("#d99a2a", "#7a4a1e", .72, 0, buka=(.036, .052), P_=False, hiasan=[h_saku(-.082, .845, .032, .030, "#c4861f"), h_saku(.082, .845, .032, .030, "#c4861f"), h_saku(.080, 1.005, .024, .022, "#c4861f"), h_lis_bawah(.72, .014, "#9a6418"), cap_ikon("bintang5", 0, .985, .046, "#fff0c0", "#2c5a72", -1)])
    k_celana(.40, .020, .010); kain("k_celana", "#2c5a72", None, [h_strip_celana("#f4ead2", .005), h_lis_bawah(.40, .022, "#1f4256")]); k_dalaman("#2c5a72"); k_warna_kaki(.33, "#3fa294", "#f4ead2"); k_sabuk("#6b4226", .800, .030, "#d0a040"); k_sepatu(.150, "#8a5630", "#e8d8b0", None, None, "#f4ead2"); k_syal("#2f9c8c", ((1, .20), (1, .14)), .028, -1, None); tangan(); cat_polos(k_gelang="#2f9c8c"); manset("k_gelang", .318, .046, .070)
def bentuk(): warna(); kulit(); rambut_r(); baju_r(); bekal_r()
def gerak(): klip_siap("Diam", "Siaga", "Jalan", "Lari", "Pukul", "Tendang", "Lompat", "Jurus", "Melambai", "Bicara", "Kena")
