# kostum.py - 5 kostum Chiaki: agen siber yang tenang dan cekatan
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_chiaki(); implan()
def alat_(k_=1.24): (sarung_(k_), tangan(warna="tangan"))                       # sarung lengan selalu ada: layar dan bilah hologram keluar dari sana
def kaus_(w="#1b1e27"):
    """kaus kaki di antara ujung celana dan sepatu: kaki tokoh ini panjang"""
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .215, -.008), .0275, .0360), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_kaki", garis=.0012)
    cat_polos(kaus_kaki=w)
def pakai(f, w="#1b1e27", k_=1.24): return lambda: (dasar_(), f(), kaus_(w), alat_(k_))
KOSTUM = [
    dict(id="sandi_merah", nama="Sandi Merah", ganti=[("#2f4655", "#7a222c"), ("#243441", "#541820"), ("#2a4250", "#70202a"), ("#2f8187", "#d8862c"), ("#33898f", "#e0902f"), ("#416672", "#a8382e"), ("#2f333c", "#2c2529"), ("#434b5e", "#5e2b35"), ("#353944", "#30272c"), ("#424b5f", "#602d37"), ("#505867", "#5d4b51"), ("#313743", "#382b30"), ("#383e49", "#372c31"), ("#4d5561", "#55454a"), ("#464c58", "#4f4146"), ("#416373", "#94323a"), ("#365360", "#7c2a32"), ("#45cdd4", "#ff8038"), ("#57cfdb", "#ff9a4a"), ("#3aa6b8", "#f07a34"), ("#4c4d4f", "#4b4745"), ("#444547", "#434040"), ("#515254", "#514d4b"), ("#bec2cd", "#c6bfc0"), ("#a7abb6", "#afa7a9"), ("#858f9a", "#908889")], lebar=.045, kecuali=("untai_toska",)),
    dict(id="hantu_salju", nama="Hantu Salju", ganti=[("#2f4655", "#dfe7ef"), ("#243441", "#b4c1cf"), ("#2a4250", "#d3dde7"), ("#2f8187", "#3f78cc"), ("#33898f", "#4783d6"), ("#416672", "#8fb0d6"), ("#2f333c", "#5d6978"), ("#434b5e", "#bccad9"), ("#353944", "#64707f"), ("#424b5f", "#bccad9"), ("#505867", "#d6e0ea"), ("#313743", "#8592a2"), ("#383e49", "#7c8998"), ("#4d5561", "#aab7c5"), ("#464c58", "#a2afbd"), ("#416373", "#5f8fc8"), ("#365360", "#4f7cb2"), ("#45cdd4", "#5cc0ff"), ("#57cfdb", "#70ccff"), ("#3aa6b8", "#48a8f0"), ("#4c4d4f", "#4d5561"), ("#444547", "#444b56"), ("#4a4b4d", "#525b68"), ("#515254", "#5d6774"), ("#bec2cd", "#eef2f7"), ("#a7abb6", "#d5dde6")], lebar=.040, kecuali=("untai_toska",)),
    dict(id="hoodie_peretas", nama="Hoodie Peretas", bentuk=pakai(lambda: s_hoodie("#2a2e3a", ("panjang", "#1f232d"), ("#2fa9b2", "#e9f4f5", "#1f232d"), "#45cdd4", True, ("petir", "#45cdd4", "#d8fbff"), None, True, "#23707a", False, ("gerigi", "#45cdd4", "#7f8cff")))),
    dict(id="batik_sirkuit", nama="Batik Sirkuit", bentuk=pakai(lambda: s_batik("#17313e", [pola("kawung", "#3aa9b4", "#9fe9ee", jarak=.066)], "#20242e", True, False, "#9fe9ee", ("#2b303b", "#14171d", None, None, "#45cdd4"), tangan_=False))),
    dict(id="mantel_kota", nama="Mantel Malam Kota", bentuk=pakai(lambda: s_mantel("#2c3a52", ("#2f9ea8", None), ("panjang", "#1e222c"), ("#2a2e38", "#15181e"), "#9fe9ee", True, tangan_=False, dalam="#20242e"), k_=1.46)),
]
