# jurus.py - gerakan Hiroto: Tinju Palu (kepalan baja raksasa terbentuk di atas kepala lalu menghantam tanah), Benteng Baja (hentakan kaki menaikkan dinding lempeng baja, lalu dinding ditinju ke depan)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_kartun import _balok
from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan
from klip import KEPAL, jaga, pukul_kanan
EFEK_SENDIRI = {}; JG, KN_, BJ, BT = lin("#ff9a3c"), lin("#ffe2a0"), lin("#aeb6c6"), lin("#5e636e"); NL, NB = 5, 9; rad, sin, cos = math.radians, math.sin, math.cos
SK = [(-.8, -.5), (.1, -1), (.9, -.2), (.5, .8), (-.6, .7)]
hias = lambda lo=.018, hi=.045: (lambda c: EJ.lembaran(EJ._r.uniform(lo, hi), EJ.Racak(), c, SK, BJ, BT, .98) if EJ._r.uniform() < .55 else bintang(c, EJ._r.uniform(.014, .034), KN_ if EJ._r.uniform() < .5 else JG, 1.0))
def bangun_efek():
    EJ.benih(311); E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias(.024, .055), 15, (.03, .26), JG, .12)
    E_["efek_kejut"] = kejut(JG, BJ, hias(.03, .06), 26); E_["efek_padat_kepalan"] = kepalan(); L_ = lempeng_baja()
    for i in range(NL): E_[f"efek_padat_lempeng_{i + 1}"] = L_
    BB = [padatkan([(*_balok((0, 0, 0), h, .02, ry(20 * i) @ rx(15 * i)), w)], .0060, "#15171d", kuat_=.4) for i, (h, w) in enumerate((((.075, .055, .065), "#8b8f98"), ((.055, .075, .050), "#565a64"), ((.060, .045, .075), "#6e727c")))]
    for i in range(NB): E_[f"efek_padat_bongkah_{i + 1}"] = BB[i % 3]
    E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .95, JG, .42, 8, 22), EK.halo(A(0, 0, 0), .40, KN_, .6, 8, 18)])
bangun_efek()
def L(n, a, b, c, s, j=KEPAL): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x)
def lontar(nama, n, t0, c, benih_, v=(.9, 1.9), sud=(0, 360), lama=.95, g=5.2, rr=.10):
    """bongkah baja terlempar dari titik c lalu jatuh"""
    r_ = np.random.default_rng(benih_); D = [(rad(r_.uniform(*sud)), r_.uniform(*v), r_.uniform(1.4, 2.7), r_.uniform(-400, 400, 2), r_.uniform(.7, 1.35)) for _ in range(n)]
    def f(i):
        a, vh, vy, pt, s = D[i]
        def h(t, W):
            q = t - t0
            if q < 0 or q > lama: return NOL
            y = c[1] + vy * q - g * q * q / 2; return A(c[0] + sin(a) * (rr + vh * q), max(.05, y), c[2] + cos(a) * (rr + vh * q)), rx(pt[0] * min(q, .7)) @ ry(pt[1] * min(q, .7)), s * min(1, q / .06) * (1 - naik_(q, lama - .22, lama))
        return h
    return {f"{nama}{i + 1}": f(i) for i in range(n)}
def tinju_palu():
    """tangan kanan diangkat, kepalan raksasa terbentuk di atas, dihantamkan ke tanah di depan"""
    ang = lambda dy=0, bd=-12: T_((-.004, -.050 + dy, -.020), (2, -14, 0), (bd, -16, 0), kn=KN(-.150, toleh=-30), kr=KR(.120), pd=(1, 0, -10), **ka(158, 12, 0, 26), **ki(64, 22, 10, 100)); pk = lambda dy=0, bd=34: T_((.006, -.210 + dy, .090), (16, 10, 0), (bd, 14, 0), kn=KN(-.210, toleh=-20, jin=40), kr=KR(.240), pd=(.9, 0, 4), **ka(66, 8, 0, 8), **ki(-20, 34, 0, 60))
    K = [(0, D0), (.36, T_((-.006, -.080, -.020), (4, -20, 0), (10, -24, 0), kn=KN(-.150, toleh=-32), kr=KR(.100), **ka(-20, 34, 0, 100), **ki(66, 20, 12, 104))), (.68, ang()), (1.02, ang(-.006, -15)), (1.20, pk()), (1.30, pk(-.014, 37)), (1.90, pk(.004, 33)), (2.35, T_((0, -.060, .030), (4, 0, 0), (8, 0, 0), kn=KN(-.150, toleh=-22, jin=12), kr=KR(.140, y=.010), **ka(30, 28, 6, 70), **ki(30, 28, 6, 70))), (2.8, D0)]
    BW = rx(100); z = .78; pos = lambda t: lerp_(A(-.12, 2.12, -.10), A(-.10, .40, 1.12), naik_(t, 1.03, 1.19)); S = lambda t: z * naik_(t, .46, .78) * (1 + .10 * math.exp(-9 * max(0, t - .78)) * math.sin(26 * max(0, t - .78)) * (t > .78)) * (1 - naik_(t, 1.92, 2.10))
    def kp(t, W):
        s = S(t); u = naik_(t, 1.03, 1.19)
        if s < .02: return NOL
        a = -62 + 162 * u; p = pos(t) + A(0, .55 * math.sin(math.pi * u) * (1 - u) + .05 * math.sin(5 * t) * (t < 1.03), .42 * math.sin(math.pi * u)); q = max(0, t - 1.19); sq = 1 - .16 * math.exp(-10 * q) * (t > 1.17); return p, rx(a) @ ry(0), A(s * (2 - sq), s * (2 - sq), s * sq)
    def chy(t, W): h = hidup(t, .40, .72, 1.05, 1.18); return (pos(t), np.eye(3), .35 + .75 * h) if h > .02 else NOL
    klip("Tinju_Palu", 2.8, Kurva(K, 2.8), efek_sendiri={"efek_padat_kepalan": kp, "efek_cahaya": chy, "efek_kejut": cincin([(1.19, 1.12, 1.15), (1.30, 1.12, 1.70)], .75), **percik_sekali(lambda W: A(-.10, .30, 1.15), [(1.19, 2.1, 1.6), (1.96, 1.7, 1.3)], jatuh=.35), **lontar("efek_padat_bongkah_", NB, 1.19, A(-.10, .12, 1.12), 5, (.8, 1.7), rr=.36)})
lerp_ = lambda a, b, u: a + (b - a) * u
def benteng_baja():
    """angkat lutut, hentak, lima lempeng baja naik dari tanah; lalu satu tinju melontarkan dinding ke depan"""
    pdk = dict(pd=(1, 0, 2)); an = T_((.030, -.030, -.010), (-4, -6, 0), (2, -4, 0), kn=KN(.020, y=.240, toleh=-6, gt=.6), kr=KR(.020), **ka(96, 30, 0, 100), **ki(96, 30, 0, 100)); hn = lambda dy=0: T_((-.004, -.150 + dy, .030), (8, 0, 0), (20, 0, 0), kn=KN(.110, -.050, toleh=-20), kr=KR(-.070, .040, toleh=20), **ka(28, 44, 0, 34), **ki(28, 44, 0, 34)); sr = lambda dz=0: jaga(geser=(-.012, -.080, -.020 + dz), pinggul=(2, -24, 0), badan=(6, -28, 0), kepala=(-4, 44, 0), lengan_kanan=(16, 30, 10), siku_kanan=124, tapak_kanan=(-.040, 0, -.120, -28, 0, 14, 0), tapak_kiri=(.034, 0, .105, 8, 0, 0, 0)); pu = {**pukul_kanan(), "tapak_kanan": (-.034, 0, -.120, 6, 0, 34, 0)}
    K = [(0, D0), (.34, an), (.46, {**an, "geser": (.030, -.022, -.010)}), (.60, hn()), (.72, hn(-.018)), (1.24, hn(.010)), (1.62, sr()), (1.94, sr(-.012)), (2.06, pu), (2.18, {**pu, "geser": (.012, -.082, .096)}), (2.48, pu), (3.2, D0)]
    AG = (0, -31, 31, -60, 60); R0, tl = .86, 2.05
    def lp(i):
        a = AG[i]; d = A(sin(rad(a)), 0, cos(rad(a))); g_v = np.random.default_rng(40 + i).uniform(-1, 1, 3)
        def f(t, W):
            t0 = .60 + .07 * abs(a) / 31; b = naik_(t, t0, t0 + .16); b = b * (1 + .10 * math.sin(math.pi * min(1, max(0, (t - t0 - .10) / .22))))
            if b < .02: return NOL
            q = max(0, t - tl - .02 * abs(a) / 31)
            if q > .85: return NOL
            v = d * .5 + A(.12 * g_v[0], 0, 1); p = d * R0 + v * 2.9 * q * math.exp(-.8 * q) + A(0, (1.5 + .5 * g_v[1]) * q - 2.6 * q * q, 0) * (q > 0); s = 1 - naik_(q, .50, .85); return p, ry(a) @ rx(-190 * q + 40 * g_v[2] * q) @ rz(60 * g_v[0] * q), A(1, .80 * min(1.1, max(.02, b)), 1) * .98 * max(.02, s)
        return f
    klip("Benteng_Baja", 3.2, Kurva(K, 3.2), efek_hantam=[(2.02, 2.05, 2.24, "tangan_kanan")], efek_sendiri={**{f"efek_padat_lempeng_{i + 1}": lp(i) for i in range(NL)}, "efek_kejut": cincin([(.60, .06, .75), (.70, .55, 1.35), (2.06, 1.0, 1.4)], .7), **percik_sekali(lambda W: A(0, .9, .85), [(.70, 1.5, 1.2), (2.06, 2.0, 1.6)], jatuh=.35), **lontar("efek_padat_bongkah_", NB, .64, A(0, .06, .80), 9, (.4, 1.2))})
def gerak():
    from tokoh import UKURAN
    TK.PANDANG.update(Tinju_Palu=(.45, 1.45), Benteng_Baja=(.55, 1.45)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang"); lari_biasa(38, 82, 22); tinju_palu(); benteng_baja()
