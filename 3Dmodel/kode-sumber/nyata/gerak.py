"""gerak.py v3.2 - pose dan animasi alami: IK lengan dan kaki, tulang belakang, jari, kedipan, langkah manusia, dan klip.

Pose = {tulang: rotasi lokal 3x3} + geser pinggul. Dibuat dengan P = o.pose(...):
    pinggul=(rx, ry, rz), geser=(x, y, z), badan=.., dada=.., leher=.., kepala=(rx, ry, rz) (rad; rx + = menunduk, ry + = menoleh ke kiri, rz + = miring)
    tangan_kanan=dict(di=(x, y, z), telapak=(..), jari=(..), siku=(..), ruang='dada'|'dunia')   posisi pergelangan/telapak dan arah
    lengan_kanan=dict(depan=.., samping=.., putar=.., siku=.., pronasi=.., tekuk=..)               sudut anatomi bila tanpa IK
    kaki_kanan=dict(di=(x, y, z), ujung=(..), jinjit=..)                                           telapak kaki
    jari_kanan=genggaman, kedip=0..1, pandang=(yaw, pitch), rahang=rad
"""
from pakaian import *

def euler(r): return rotx(r[0]) @ roty(r[1] if len(r) > 1 else 0) @ rotz(r[2] if len(r) > 2 else 0)
def pelintir(R, ax):
    """Sudut putar R di sekitar sumbu ax (dekomposisi ayun-puntir)."""
    q = q_dari(R); return 2 * np.arctan2(q[:3] @ ax, q[3])

class Gerak:
    """Mesin pose untuk satu Orang."""
    def __init__(s, o):
        s.o = o; r = s.r = o.r; p = r.pos; s.k = o.mm * 1000; s.K0 = {}; s.gantung = {}; s.lama = {}; s.riwayat = []; s._sisi_ibu = {}
        for q, sg in SISI.items():
            S, E_, W = p['lengan_atas_' + q], p['lengan_bawah_' + q], p['tangan_' + q]; u, f = satuan(E_ - S), satuan(W - E_); h = satuan(np.cross(u, f)); n = o.normal_telapak(q); d = satuan(p['jari_tengah1_' + q] - W); n = satuan(n - (n @ d) * d)
            H, Kn, A = p['paha_' + q], p['betis_' + q], p['kaki_' + q]; t, b = satuan(Kn - H), satuan(A - Kn); dp = satuan((p['ujung_kaki_' + q] - A) * (1, 0, 1)); hk = satuan(np.cross((0, 1, 0), dp))
            s.K0[q] = dict(S=S, E=E_, W=W, u=u, f=f, h=h, Fu=np.stack([h, u, np.cross(h, u)], 1), Ff=np.stack([h, f, np.cross(h, f)], 1), n=n, d=d, Fh=np.stack([n, d, np.cross(n, d)], 1), l1=np.linalg.norm(E_ - S), l2=np.linalg.norm(W - E_), H=H, Kn=Kn, A=A, Ft=np.stack([satuan(hk - (hk @ t) * t), t, np.cross(satuan(hk - (hk @ t) * t), t)], 1), Fb=np.stack([satuan(hk - (hk @ b) * b), b, np.cross(satuan(hk - (hk @ b) * b), b)], 1), dp=dp, m1=np.linalg.norm(Kn - H), m2=np.linalg.norm(A - Kn), sg=sg)
        for q in SISI: s._sisi_ibu[q] = float(np.sign(np.cross(s.K0[q]['n'], s.K0[q]['d']) @ (p['telunjuk1_' + q] - p['kelingking1_' + q])))
        s.pusat_telapak = {q: (p['tangan_' + q] * .35 + p['jari_tengah1_' + q] * .65) for q in SISI}; s._jari()
        # titik tumpuan telapak: tumit, bola kaki (tulang kaki), ujung jari (tulang ujung_kaki)
        s.tumpu = []
        for q in SISI: A = s.K0[q]['A']; T = p['ujung_kaki_' + q]; tum = A - s.K0[q]['dp'] * .050 * s.k; s.tumpu += [('kaki_' + q, np.array([tum[0], 0, tum[2]])), ('kaki_' + q, np.array([T[0], 0, T[2]]) - s.K0[q]['dp'] * .004 * s.k), ('ujung_kaki_' + q, np.array([T[0], .004 * s.k, T[2]]) + s.K0[q]['dp'] * .066 * s.k)]
        s.santai = {q: s.genggaman(q, santai=True) for q in SISI}
    # ------------------------------------------------ jari
    def _jari(s):
        """Sumbu tekuk tiap ruas jari (rotasi positif = menekuk ke arah telapak)."""
        p = s.r.pos; s.sj = {}
        for q in SISI:
            n = s.K0[q]['n']; rad = satuan(p['telunjuk1_' + q] - p['kelingking1_' + q])          # arah ke sisi ibu jari
            for i, a in enumerate(JARI):
                P = [p['%s%d_%s' % (a, j, q)] for j in (1, 2, 3)] + [s.o.ujung[(a, q)]]
                for j in range(3):
                    d = satuan(P[j + 1] - P[j])
                    if a == 'ibu_jari':
                        e = satuan(np.cross(P[2] - P[1], P[3] - P[2])) if np.linalg.norm(np.cross(satuan(P[2] - P[1]), satuan(P[3] - P[2]))) > .12 else satuan(np.cross(d, n * .45 - rad)); t = satuan(np.cross(d, n * .5 - rad * .85)); e = t
                    else: e = satuan(np.cross(d, n))
                    s.sj[('%s%d_%s' % (a, j + 1, q))] = (e, d)
            s.K0[q]['rad'] = rad
    def genggaman(s, q, telunjuk=None, tengah=None, manis=None, kelingking=None, ibu=None, renggang=(.10, .02, -.05, -.13), santai=False, oposisi=0., rebah=0.):
        """Lengkungan jari (rad) -> {tulang: rotasi lokal}. ibu = (pangkal, tengah, ujung), oposisi memutar ibu jari ke depan telapak."""
        if santai: telunjuk, tengah, manis, kelingking, ibu, oposisi = (.20, .32, .20), (.28, .40, .24), (.34, .46, .26), (.38, .48, .28), (.05, .16, .22), .12
        out = {}
        for a, v, ab in zip(JARI[1:], (telunjuk, tengah, manis, kelingking), renggang):
            v = v or (0, 0, 0)
            for j in range(3):
                e, d = s.sj['%s%d_%s' % (a, j + 1, q)]; R = putar(e, v[j])
                if j == 0: R = putar(s.K0[q]['n'], ab * (-1 if q == 'kanan' else 1) * s._arah_renggang(q) * (1 - min(1., v[0] / 1.4))) @ R
                out['%s%d_%s' % (a, j + 1, q)] = R
        v = ibu or (0, 0, 0)
        for j in range(3):
            e, d = s.sj['ibu_jari%d_%s' % (j + 1, q)]; R = putar(e, v[j])
            if j == 0: rad = s.K0[q]['rad']; R = putar(np.cross(d, s.K0[q]['n']), oposisi) @ putar(d, rebah * s.K0[q]['sg']) @ R
            out['ibu_jari%d_%s' % (j + 1, q)] = R
        return out
    def _arah_renggang(s, q): n, rad, d = s.K0[q]['n'], s.K0[q]['rad'], s.K0[q]['d']; return np.sign(np.cross(n, d) @ rad) * (-1 if q == 'kanan' else 1)
    # ------------------------------------------------ pose
    def pose(s, dasar=None, **kw):
        """Bangun pose lengkap. dasar = pose lain yang dipakai untuk bagian yang tidak disebut (kunci '_kw')."""
        kw = {**(dasar['_kw'] if dasar else {}), **kw}; r = s.r; R = {}; Rw = {}; pos = r.pos; g = np.asarray(kw.get('geser', (0, 0, 0)), float) * s.k; T = {'pinggul': g}
        Rw['akar'] = np.eye(3); R['pinggul'] = euler(kw.get('pinggul', (0, 0, 0))); Rw['pinggul'] = R['pinggul']
        for n, p in (('badan', 'pinggul'), ('dada', 'badan'), ('leher', 'dada'), ('kepala', 'leher')): R[n] = euler(kw.get(n, (0, 0, 0))); Rw[n] = Rw[p] @ R[n]
        X = {'pinggul': pos['pinggul'] + g}
        for n, p in (('badan', 'pinggul'), ('dada', 'badan'), ('leher', 'dada'), ('kepala', 'leher')): X[n] = X[p] + Rw[p] @ (pos[n] - pos[p])
        for q in SISI:
            s._lengan(q, kw.get('tangan_' + q), kw.get('lengan_' + q), R, Rw, X); s._kaki(q, kw.get('kaki_' + q), R, Rw, X, kw)
            G = kw.get('jari_' + q) or s.santai[q]; R.update(G)
            y, p_ = kw.get('pandang', (0, 0)); R['mata_' + q] = rotx(-p_) @ roty(y); b = kw.get('kedip', 0.); b = max(b, 0) + max(0, -p_) * .55
            R['kelopak_atas_' + q] = rotx(s.kedip_sudut * b); R['kelopak_bawah_' + q] = rotx(-.10 * min(b, 1))
        if kw.get('rahang'): R['rahang'] = rotx(kw['rahang'])
        for n in ('rambut1', 'rambut2', 'rambut3', 'rambut_kanan', 'rambut_kiri'):
            if n in r.idx and n in kw: R[n] = euler(kw[n])
        for n, v in (kw.get('lain') or {}).items(): R[n] = v if np.ndim(v) == 2 else euler(v)
        return dict(R=R, T=T, _kw=kw)
    kedip_sudut = .62
    # Batas nyaman pergelangan (derajat): lipat ke telapak, tengadah ke punggung tangan, ke sisi ibu jari, ke sisi kelingking, telapak ke bawah, telapak ke atas
    NYAMAN = np.array([22., 28., 9., 17., 74., 82.]); BATAS_PERGELANGAN = np.array([45., 52., 22., 32., 100., 100.])
    def sudut_pergelangan(s, q, h1, f, Rh):
        """(lipat, samping, pronasi) dalam derajat. lipat + = ke arah telapak; samping + = ke sisi ibu jari; pronasi + = telapak ke bawah, 0 = ibu jari di atas."""
        K = s.K0[q]; n, d = Rh[:, 0], Rh[:, 1]; r = np.cross(n, d); r = r * s._sisi_ibu[q]; lp = np.degrees(np.arcsin(np.clip(-(f @ n), -1, 1))); sm = np.degrees(np.arctan2(-(f @ r), f @ d)); m = K['sg'] * h1; nn = n - (n @ f) * f; return np.array([lp, sm, np.degrees(np.arctan2(np.cross(m, nn) @ f, m @ nn)) * K['sg']])
    def _luwes(s, q, S1, tgt, off, Rh0, hint, Rd, poros=None, kaku=1., longgar=None):
        """IK lengan yang menjaga pergelangan tetap wajar: siku berputar dan arah tangan mengalah secukupnya, titik pegangan tetap di sasaran.
        poros = sumbu alat yang boleh diputar bebas; kaku > 1 = arah tangan lebih dipertahankan. longgar = dict(telapak, punggung, ibu, kelingking, bawah, atas) derajat, khusus tangan yang
        menumpu badan (merangkak, mendorong); JANGAN dipakai untuk tangan yang memegang alat. Keluaran: (Rh, sumbu siku, arah lengan atas, arah lengan bawah)."""
        K = s.K0[q]; sg = K['sg']; l1, l2 = K['l1'], K['l2']; mx = (l1 + l2) * .996; ny = s.NYAMAN.copy(); hint = satuan(hint)
        for n_, v in (longgar or {}).items(): ny[('telapak', 'punggung', 'ibu', 'kelingking', 'bawah', 'atas').index(n_)] = v
        e0 = tgt - (Rh0 @ K['Fh'].T) @ off - S1; L0 = np.linalg.norm(e0)
        if L0 > mx * .985: tgt = tgt - e0 * (1 - mx * .985 / L0)          # sasaran di luar jangkauan: didekatkan dulu, arah tangan tidak ikut dikorbankan

        def lengan(x):
            w = x[1:]; a = np.linalg.norm(w); Rh = (putar(w / a, a) if a > 1e-9 else np.eye(3)) @ Rh0; e = tgt - (Rh @ K['Fh'].T) @ off - S1; L = np.linalg.norm(e); lebih = max(0., L - mx)
            L1 = min(L, mx); e = e / L; hh = satuan(hint - (hint @ e) * e); hh = putar(e, x[0]) @ hh; ca = np.clip((l1 ** 2 + L1 ** 2 - l2 ** 2) / (2 * l1 * L1), -1, 1); u = e * ca + hh * np.sqrt(1 - ca * ca); f = satuan(e * L1 - u * l1); h1 = np.cross(u, f); h1 = satuan(h1) if np.linalg.norm(h1) > .02 else satuan(np.cross(u, -hh)); return Rh, h1, u, f, lebih
        def sisa(x):
            Rh, h1, u, f, lebih = lengan(x); lp, sm, pr = s.sudut_pergelangan(q, h1, f, Rh); c = lambda v, m, t: max(0., v - m) / t; w = np.degrees(x[1:]); wp = (w @ poros) if poros is not None else 0.; wt = w - wp * poros if poros is not None else w; E_ = Rd.T @ (u * l1); dl = max(0., -(sg * E_[0]) / (.035 * s.k)) * float(np.clip(1.2 - E_[2] / (.13 * s.k), 0, 1))
            return np.array([c(lp, ny[0], 4.), c(-lp, ny[1], 4.), c(sm, ny[2], 3.), c(-sm, ny[3], 3.), c(pr, ny[4], 6.), c(-pr, ny[5], 6.), .30 * lp / 20., .30 * sm / 12., np.degrees(x[0]) / 38., wt[0] * kaku / 20., wt[1] * kaku / 20., wt[2] * kaku / 20., wp / 70., lebih / (.010 * s.k), dl, max(0., E_[1] / (.03 * s.k))])
        x = np.zeros(4); r = sisa(x); lam = .02
        for _ in range(30):
            J = np.stack([(sisa(x + np.eye(4)[i] * 1e-4) - r) / 1e-4 for i in range(4)], 1); g = J.T @ r; H = J.T @ J; ok = False
            for _ in range(6):
                dx = -np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-3), g); n_ = np.linalg.norm(dx); dx = dx * min(1., .35 / max(n_, 1e-9)); r2 = sisa(x + dx)
                if r2 @ r2 <= r @ r: x, r, lam, ok = x + dx, r2, max(lam * .4, 1e-5), True; break
                lam *= 5.
            if not ok or n_ < 2e-4: break
        Rh, h1, u, f, lebih = lengan(x); s.luwes = dict(q=q, siku=float(np.degrees(x[0])), tangan=float(np.degrees(np.linalg.norm(x[1:]))), sudut=s.sudut_pergelangan(q, h1, f, Rh), lebih=float(lebih / s.k)); s.riwayat.append(s.luwes); s.sisa = lebih; return Rh, h1, u, f
    def _lengan(s, q, ik, fk, R, Rw, X):
        K = s.K0[q]; pos = s.r.pos; sg = K['sg']; Rd = Rw['dada']; B = 'bahu_' + q
        if ik is None and (fk or {}).get('atas') is not None:     # arah langsung di ruang dada (melambai, memberi isyarat): atas, bawah = arah lengan atas dan lengan bawah; telapak; serong = tangan ke sisi (+ = ke luar)
            u, f = satuan(Rd @ np.asarray(fk['atas'], float)), satuan(Rd @ np.asarray(fk['bawah'], float)); angkat = np.clip(np.arccos(np.clip(-(Rd[:, 1] @ u), -1, 1)) - .5, 0, 2.2) * .24; Rb = putar((0, 0, 1), sg * angkat); R[B] = Rb; Rw[B] = Rd @ Rb; h1 = satuan(np.cross(u, f))
            n = Rd @ np.asarray(fk.get('telapak', (0, 0, 1)), float); n = satuan(n - (n @ f) * f); Rh = np.stack([n, f, np.cross(n, f)], 1); Rh = putar(satuan(np.cross(f, n)), float(np.clip(fk.get('tekuk', 0.), -.45, .35))) @ putar(n, -float(np.clip(fk.get('serong', 0.), -.35, .28)) * sg) @ Rh
        elif ik is None:                                            # sudut anatomi: 0 = lengan tergantung di sisi badan, telapak menghadap paha
            a = dict(depan=.06, samping=.10, putar=0., siku=.22, pronasi=.0, tekuk=.0, serong=0.); a.update(fk or {}); u = Rd @ roty(0) @ rotx(-a['depan']) @ rotz(sg * a['samping']) @ np.array([0, -1., 0]); z0 = Rd @ rotx(-a['depan']) @ rotz(sg * a['samping']) @ roty(sg * -a['putar']) @ np.array([0, 0, 1.])
            h = satuan(np.cross(u, z0)); f = putar(h, a['siku']) @ u; el = a['depan'] + a['samping']; angkat = np.clip(el - .5, 0, 2.2) * .24; Rb = putar((0, 0, 1), sg * angkat); R[B] = Rb; Rw[B] = Rd @ Rb
            n_ref = satuan(np.cross(h, f)) * 0 + satuan(-Rd[:, 0] * sg - ((-Rd[:, 0] * sg) @ f) * f); dw = f; n = putar(f, -sg * a['pronasi']) @ n_ref; Rh = np.stack([n, dw, np.cross(n, dw)], 1); Rh = putar(satuan(np.cross(dw, n)), float(np.clip(a['tekuk'], -.70, .60))) @ putar(n, float(np.clip(a['serong'], -.42, .42)) * sg) @ Rh; h1 = h
        else:
            ruang = Rd if ik.get('ruang', 'dada') == 'dada' else np.eye(3); d = satuan(ruang @ np.asarray(ik['jari'], float)); n = np.asarray(ruang @ np.asarray(ik['telapak'], float)); n = satuan(n - (n @ d) * d); Rh = np.stack([n, d, np.cross(n, d)], 1); di = np.asarray(ik['di'], float) * s.k
            tgt = (X['dada'] + Rd @ di) if ik.get('ruang', 'dada') == 'dada' else np.asarray(ik['di'], float) * (s.k if ik.get('skala', True) else 1.)
            jk_ = ik.get('titik'); off = (np.asarray(jk_, float) if jk_ is not None else s.pusat_telapak[q]) - K['W']; W1 = tgt - (Rh @ K['Fh'].T) @ off
            S0 = X['dada'] + Rd @ (pos['lengan_atas_' + q] - pos['dada']); v = Rd.T @ (W1 - S0); L = np.linalg.norm(v); el = np.arccos(np.clip(-v[1] / max(L, 1e-6), -1, 1)); jauh = np.clip(L / (K['l1'] + K['l2']) - .80, 0, .3) * 1.1; naik = np.clip(el - 1.15, 0, 1.6) * .22 + jauh * .35 * (v[1] > 0); maju = np.clip(v[2] / max(L, 1e-6), -.5, 1) * jauh * 1.2
            Rb = putar((0, 1, 0), -sg * maju) @ putar((0, 0, 1), sg * naik) @ euler(ik.get('bahu', (0, 0, 0))); R[B] = Rb; Rw[B] = Rd @ Rb; XB = X['dada'] + Rd @ (pos[B] - pos['dada']); S1 = XB + Rw[B] @ (pos['lengan_atas_' + q] - pos[B]); hint = ruang @ np.asarray(ik.get('siku', (sg * .55, -1., -.35)), float)
            poros = satuan(ruang @ np.asarray(ik['poros'], float)) if ik.get('poros') is not None else None; Rh, h1, u, f = s._luwes(q, S1, tgt, off, Rh, hint, Rd, poros, ik.get('kaku', 1.), ik.get('longgar'))
        Fu = np.stack([h1, u, np.cross(h1, u)], 1); Ff = np.stack([h1, f, np.cross(h1, f)], 1); Ru = Fu @ K['Fu'].T; Rf = Ff @ K['Ff'].T; Rt = Rh @ K['Fh'].T
        # sebar puntiran: setengah atas lengan ikut sebagian, setengah bawah lengan bawah membawa pronasi
        Rel = Rw[B].T @ Ru; ay = dari_ke(K['u'], Rel @ K['u']); pt = ay.T @ Rel; tw = pelintir(pt, K['u']); R1 = ay @ putar(K['u'], tw * .35); R['lengan_atas_' + q] = R1; Rw['lengan_atas_' + q] = Rw[B] @ R1; R['lengan_atas2_' + q] = putar(K['u'], tw * .65); Rw['lengan_atas2_' + q] = Rw['lengan_atas_' + q] @ R['lengan_atas2_' + q]
        Rf0 = Rf; Rel = Rf.T @ Rt; tw = pelintir(Rel, K['f']); tw = (tw + np.pi) % (2 * np.pi) - np.pi; Rf = Rf @ putar(K['f'], tw * .28); R['lengan_bawah_' + q] = Rw['lengan_atas2_' + q].T @ Rf; Rw['lengan_bawah_' + q] = Rf; R['lengan_bawah2_' + q] = putar(K['f'], tw * .46); Rw['lengan_bawah2_' + q] = Rf @ R['lengan_bawah2_' + q]; R['tangan_' + q] = Rw['lengan_bawah2_' + q].T @ Rt; Rw['tangan_' + q] = Rt
    def _kaki(s, q, ik, R, Rw, X, kw):
        K = s.K0[q]; sg = K['sg']; pos = s.r.pos; Rp = Rw['pinggul']; H = X['pinggul'] + Rp @ (pos['paha_' + q] - pos['pinggul']); ik = dict(ik or {}); fk = kw.get('tungkai_' + q)
        if fk is not None:                                        # sudut anatomi: pinggul (depan, samping, putar), lutut, pergelangan, jari
            a = dict(depan=0., samping=.03, putar=.08, lutut=.05, kaki=0., jari=0.); a.update(fk); M = Rp @ rotx(-a['depan']) @ rotz(sg * a['samping']) @ roty(sg * a['putar']); t = M @ np.array([0, -1., 0]); hk = M @ np.array([1., 0, 0]); b = putar(hk, a['lutut']) @ t; F = putar(hk, a['lutut'] - a['kaki']) @ M; Rk = F @ np.stack([np.cross((0, 1, 0), K['dp']), (0, 1, 0), K['dp']], 1).T; jr = -a['jari']
        else:
            di = np.asarray(ik.get('di', (sg * .105, None, .0)), dtype=object); yk = K['A'][1]; dp = satuan(np.asarray(ik.get('ujung', (sg * .13, 0, 1.)), float)); jin = ik.get('jinjit', 0.); x, y, z = di; A1 = np.array([float(x) * s.k, (float(y) * s.k + yk) if y is not None else yk, float(z) * s.k]); hx = satuan(np.cross((0, 1, 0), dp)); Fk = np.stack([hx, np.cross(dp, hx), dp], 1); Rk = putar(hx, jin) @ Fk @ np.stack([np.cross((0, 1, 0), K['dp']), (0, 1, 0), K['dp']], 1).T; jr = ik.get('jari', -jin if jin > 0 else 0.)
            e = A1 - H; L = np.linalg.norm(e); mx = (K['m1'] + K['m2']) * .9985
            if L > mx: e = e * mx / L; L = mx
            e = e / L; hint = np.asarray(ik.get('lutut', dp + np.array([sg * .06, 0, 0])), float); hint = satuan(hint - (hint @ e) * e); ca = np.clip((K['m1'] ** 2 + L ** 2 - K['m2'] ** 2) / (2 * K['m1'] * L), -1, 1); t = e * ca + hint * np.sqrt(1 - ca * ca); b = satuan(H + e * L - H - t * K['m1']); hk = satuan(np.cross(hint, e)) * -1; hk = satuan(np.cross(e, hint)) * -1
            if hk @ hx < 0: hk = -hk
        Ft = np.stack([satuan(hk - (hk @ t) * t), t, np.cross(satuan(hk - (hk @ t) * t), t)], 1); Fb = np.stack([satuan(hk - (hk @ b) * b), b, np.cross(satuan(hk - (hk @ b) * b), b)], 1); Rt = Ft @ K['Ft'].T; Rb = Fb @ K['Fb'].T
        R['paha_' + q] = Rp.T @ Rt; Rw['paha_' + q] = Rt; R['betis_' + q] = Rt.T @ Rb; R['kaki_' + q] = Rb.T @ Rk; Rw['kaki_' + q] = Rk; hj = np.cross((0, 1, 0), K['dp']); R['ujung_kaki_' + q] = putar(hj, jr)
    # ------------------------------------------------ dunia dan klip
    def tinggi_tapak(s, W):
        """Tinggi titik telapak terendah (lembut) pada pose dunia W sebelum badan didudukkan ke lantai."""
        y = np.array([(W[b] @ np.append(p - s.r.pos[b], 1))[1] for b, p in s.tumpu]); e = .006 * s.k; return -e * np.log(np.exp(-(y - y.min()) / e).sum()) + y.min()
    def dunia(s, P, tapak=True, tinggi=0.):
        """Pose -> matriks dunia; tapak = telapak terendah menyentuh lantai (transisi lembut)."""
        W = s.r.fk(P['R'], P['T'])
        if s.gantung:                                             # benda yang selalu menggantung (kain, tali, keranjang): rotasi dunia ditentukan
            R, T = dict(P['R']), dict(P['T'])
            for n, f in s.gantung.items():
                p = s.r.induk[n]; h = f(W, P); h, dt = h if isinstance(h, tuple) else (h, None); R[n] = W[p][:3, :3].T @ np.asarray(h)
                if dt is not None: T[n] = W[p][:3, :3].T @ np.asarray(dt, float)
                W = s.r.fk(R, T)
        if tapak:
            D = Tm(0, tinggi - s.tinggi_tapak(W), 0); W = {n: D @ M for n, M in W.items()}
        elif tinggi: W = {n: Tm(0, tinggi, 0) @ M for n, M in W.items()}
        return W
    def campur(s, A, B, t):
        """Campuran dua pose per tulang (slerp). t = angka atau fungsi(tulang)."""
        f = t if callable(t) else (lambda n: t); R = {n: slerp(A['R'].get(n, np.eye(3)), B['R'].get(n, np.eye(3)), float(np.clip(f(n), 0, 1))) for n in set(A['R']) | set(B['R'])}; T = {n: A['T'].get(n, np.zeros(3)) * (1 - f(n)) + B['T'].get(n, np.zeros(3)) * f(n) for n in set(A['T']) | set(B['T'])}; return dict(R=R, T=T, _kw=A.get('_kw', {}))
    def tambah(s, A, **e):
        """Tambahkan rotasi kecil (euler) pada tulang."""
        R = dict(A['R'])
        for n, v in e.items():
            if n in s.r.idx: R[n] = R.get(n, np.eye(3)) @ (v if np.ndim(v) == 2 else euler(v))
        return dict(R=R, T=A['T'], _kw=A.get('_kw', {}))
    def jalur(s, kunci_, loop=None, jaga=True):
        """[(t, pose), ...] -> fungsi pose(t) dengan interpolasi kubik (Catmull-Rom pada kuaternion, tanpa lonjakan melewati kunci)."""
        ts = np.array([k[0] for k in kunci_], float); Ps = [k[1] for k in kunci_]; names = sorted(set().union(*[set(p['R']) for p in Ps])); Q = np.array([[q_dari(p['R'].get(n, np.eye(3))) for n in names] for p in Ps]); Tn = sorted(set().union(*[set(p['T']) for p in Ps])); X = np.array([[p['T'].get(n, np.zeros(3)) for n in Tn] for p in Ps])
        for i in range(1, len(Q)): f = (Q[i] * Q[i - 1]).sum(1) < 0; Q[i][f] *= -1
        def grad(Y):
            M = np.zeros_like(Y)
            for i in range(len(ts)):
                if loop and i in (0, len(ts) - 1): a, b = Y[-2], Y[1]; M[i] = ((b - Y[0]) + (Y[-1] - a)) / ((ts[1] - ts[0]) + (ts[-1] - ts[-2]))
                elif 0 < i < len(ts) - 1: d1, d2 = (Y[i] - Y[i - 1]) / (ts[i] - ts[i - 1]), (Y[i + 1] - Y[i]) / (ts[i + 1] - ts[i]); M[i] = np.where(np.abs(d1) + np.abs(d2) < 1e-9, 0, (d1 * (ts[i + 1] - ts[i]) + d2 * (ts[i] - ts[i - 1])) / (ts[i + 1] - ts[i - 1])); M[i] = M[i] if not jaga else np.where(d1 * d2 <= 0, 0, np.sign(M[i]) * np.minimum(np.abs(M[i]), 3 * np.minimum(np.abs(d1), np.abs(d2))))      # tidak melewati pose kunci: pergelangan tetap di antara dua pose yang sudah wajar
            return M
        MQ, MX = grad(Q), grad(X); kw = Ps[0].get('_kw', {})
        def fn(t):
            if loop: t = t % loop if t < ts[-1] else ts[-1]
            t = min(max(t, ts[0]), ts[-1]); i = int(np.clip(np.searchsorted(ts, t, side='right') - 1, 0, len(ts) - 2)); h = ts[i + 1] - ts[i]; u = (t - ts[i]) / h; a, b, c, d = 2 * u ** 3 - 3 * u * u + 1, u ** 3 - 2 * u * u + u, -2 * u ** 3 + 3 * u * u, u ** 3 - u * u
            q = Q[i] * a + MQ[i] * h * b + Q[i + 1] * c + MQ[i + 1] * h * d; x = X[i] * a + MX[i] * h * b + X[i + 1] * c + MX[i + 1] * h * d; return dict(R={n: R_dari(v) for n, v in zip(names, q)}, T={n: v for n, v in zip(Tn, x)}, _kw=kw)
        return fn
    def hidup(s, P, t, D, kuat=1., kedip=True, jari=True, n=1):
        """Lapisan hidup: napas, ayun halus, kedip, gerak kecil jari (berulang mulus setiap D detik)."""
        g = lambda k_, ph=0.: np.sin(2 * np.pi * k_ * t / D + ph); nf = max(1, round(D / 4.)); a = kuat
        P = s.tambah(P, badan=(-.006 * a * g(nf), .010 * a * g(n, .7), .006 * a * g(n, .2)), dada=(-.014 * a * g(nf), .008 * a * g(n, 1.9), 0), leher=(.010 * a * g(nf, .5), .012 * a * g(n, 2.4), 0), kepala=(.012 * a * g(n, .9), .026 * a * g(n, 1.6), .010 * a * g(n, .4)), **{'bahu_' + q: (0, 0, SISI[q] * .012 * a * g(nf, -.3)) for q in SISI})
        if jari:
            for q in SISI:
                for i, j in enumerate(JARI[1:]): e = s.sj['%s1_%s' % (j, q)][0]; P = s.tambah(P, **{'%s1_%s' % (j, q): putar(e, .035 * a * g(nf, i * .8 + (q == 'kiri') * 1.3)), '%s2_%s' % (j, q): putar(s.sj['%s2_%s' % (j, q)][0], .03 * a * g(nf, i * .8 + .6))})
        if kedip:
            b = 0.
            for t0 in ([D * .23, D * .71] if D > 3.5 else [D * .4]): b = max(b, ss((t - t0) / .07) * ss((t0 + .19 - t) / .10))
            if b > 0: P = s.tambah(P, **{'kelopak_atas_' + q: rotx(s.kedip_sudut * b) for q in SISI})
        return P

    # ------------------------------------------------ klip siap pakai
    def klip(s, nama, D, fn, loop=False, tapak=True, tinggi=None):
        """fn(t) -> pose. tinggi(t) = ketinggian telapak (untuk lompat)."""
        s.o.klip.append((nama, D, lambda t: s.dunia({**fn(t), 't': t, 'D': D}, tapak, tinggi(t) if tinggi else 0.), loop)); return s
    def diam(s, D=5.0, nama='Diam', kuat=1., **kw):
        P0 = s.pose(**{**dict(kaki_kanan=dict(di=(-.105, None, -.012)), kaki_kiri=dict(di=(.108, None, .018))), **kw}); a = np.sin
        def fn(t):
            w = 2 * np.pi * t / D; P = s.pose(P0, geser=np.asarray(P0['_kw'].get('geser', (0, 0, 0)), float) + (.0085 * kuat * a(w), .0012 * a(2 * w), 0), pinggul=np.asarray(P0['_kw'].get('pinggul', (0, 0, 0)), float) + (0, .012 * kuat * a(w + .5), .012 * kuat * a(w))); return s.hidup(P, t, D, kuat)
        return s.klip(nama, D, fn, True)
    LANGKAH = dict(pinggul=[(0, 27), (.10, 23), (.30, 5), (.50, -11), (.60, -5), (.74, 20), (.87, 30), (1, 27)], lutut=[(0, 4), (.07, 12), (.15, 17), (.28, 9), (.42, 5), (.51, 12), (.60, 35), (.72, 59), (.85, 31), (.95, 4), (1, 4)], kaki=[(0, 1), (.07, -6), (.20, 3), (.42, 10), (.52, 3), (.62, -17), (.73, -5), (.86, 3), (1, 1)], jari=[(0, 4), (.10, 0), (.38, 0), (.50, 15), (.60, 27), (.68, 8), (.80, 2), (1, 4)])
    def pose_jalan(s, u, kuat=1., lengan=1., lutut=1., **kw):
        """Pose langkah pada fase u (0..1, 0 = tumit kanan menapak)."""
        K = s.LANGKAH; f = lambda n, x: np.radians(kunci(x % 1., K[n], 1.)); w = 2 * np.pi * u; e = dict(pinggul=(.03 + .012 * np.cos(2 * w), .075 * kuat * np.cos(w), .045 * kuat * np.sin(w + .3)), geser=(-.017 * np.sin(w + .15), 0, 0), badan=(.012, -.055 * kuat * np.cos(w), -.030 * kuat * np.sin(w + .3)), dada=(.018 - .012 * np.cos(2 * w + .4), -.075 * kuat * np.cos(w + .1), -.022 * kuat * np.sin(w + .3)), leher=(-.005, .03 * kuat * np.cos(w), 0), kepala=(-.02 + .012 * np.cos(2 * w + .9), .035 * kuat * np.cos(w), .008 * np.sin(w)))
        for q, ph in (('kanan', 0.), ('kiri', .5)):
            x = u + ph; e['tungkai_' + q] = dict(depan=f('pinggul', x) * kuat, lutut=.02 + f('lutut', x) * (.35 + .65 * kuat) * lutut, kaki=f('kaki', x) * kuat, jari=f('jari', x) * kuat, samping=.035, putar=.10)
            c = np.cos(2 * np.pi * x); e['lengan_' + q] = dict(depan=.04 - .36 * kuat * lengan * c - .05 * np.cos(4 * np.pi * x), samping=.13, putar=.12, siku=.30 + .20 * lengan * np.clip(-np.cos(2 * np.pi * (x - .06)), -1, 1) * kuat + .06, pronasi=.15)
        e.update(kw); return s.pose(**e)
    def jalan(s, D=1.10, nama='Jalan', kuat=1., pegang=None, lengan=1., lutut=1., goyang=None, **kw):
        """pegang = dict pose bagian atas yang menggantikan ayunan (mis. tangan_kanan=..., jari_kanan=...)."""
        def fn(t):
            u = t / D; e = dict(kw); e.update(pegang(u) if callable(pegang) else (pegang or {})); P = s.pose_jalan(u, kuat, lengan, lutut, **e)
            if 'rambut1' in s.r.idx: w = 2 * np.pi * u; P = s.tambah(P, rambut1=(.10 * np.sin(2 * w - .9), .12 * np.sin(w - .6), .10 * np.sin(w - .8)), rambut2=(.12 * np.sin(2 * w - 1.7), 0, .14 * np.sin(w - 1.5)), rambut3=(.12 * np.sin(2 * w - 2.4), 0, .16 * np.sin(w - 2.2)))
            if 'rambut_kanan' in s.r.idx: w = 2 * np.pi * u; P = s.tambah(P, **{n: (.12 * np.sin(2 * w - .9 - f_), 0, .10 * np.sin(w - .8 - f_)) for q in SISI for n, f_ in (('rambut_' + q, 0.), ('rambut2_' + q, .8))})
            return goyang(P, u) if goyang else P
        return s.klip(nama, D, fn, True)
    def lari(s, D=.72, nama='Lari', **kw):
        K = dict(pinggul=[(0, 34), (.15, 18), (.36, -12), (.46, -9), (.68, 38), (.85, 50), (1, 34)], lutut=[(0, 16), (.14, 38), (.34, 18), (.46, 48), (.64, 98), (.84, 46), (.95, 18), (1, 16)], kaki=[(0, 4), (.16, 18), (.36, -22), (.50, -14), (.75, 2), (1, 4)], jari=[(0, 0), (.22, 5), (.36, 26), (.5, 6), (1, 0)])
        def fn(t):
            u = t / D; w = 2 * np.pi * u; f = lambda n, x: np.radians(kunci(x % 1., K[n], 1.)); e = dict(pinggul=(.10, .12 * np.cos(w), .05 * np.sin(w)), badan=(.06, -.10 * np.cos(w), 0), dada=(.05, -.14 * np.cos(w), 0), leher=(-.08, .06 * np.cos(w), 0), kepala=(-.10, .06 * np.cos(w), 0))
            for q, ph in (('kanan', 0.), ('kiri', .5)): x = u + ph; c = np.cos(2 * np.pi * x); e['tungkai_' + q] = dict(depan=f('pinggul', x), lutut=f('lutut', x), kaki=f('kaki', x), jari=f('jari', x), samping=.03, putar=.06); e['lengan_' + q] = dict(depan=-.10 - .78 * c, samping=.16, putar=.35, siku=1.45 - .25 * c, pronasi=.35); e['jari_' + q] = s.genggaman(q, (.75, .9, .5), (.85, .95, .5), (.9, 1., .5), (.95, 1., .5), (.35, .45, .4), oposisi=.45)
            e.update(kw); return s.pose(**e)
        return s.klip(nama, D, fn, True, tinggi=lambda t: .045 * s.k * (.5 - .5 * np.cos(4 * np.pi * (t / D) - 2.6)))
    def pose_lambai(s, A, sisi, x=0., w=0., angkat=1., jari=None, **e):
        """Pose melambai yang benar: siku di samping badan sedikit di bawah bahu, lengan bawah tegak, telapak terbuka menghadap DEPAN, jari ke atas, tangan setinggi wajah.
        x = ayunan lengan bawah (rad, + = ke luar), w = susulan pergelangan (rad, + = ke luar), angkat < 1 = pose antara saat naik dan turun."""
        sg = SISI[sisi]; m = 1. - angkat; a_, b_ = 1.02 - .52 * m, .34 + .06 * m; atas = (sg * np.sin(a_) * np.cos(b_), -np.cos(a_), np.sin(a_) * np.sin(b_)); c = .06 + x - .42 * m; d = .10 + .75 * m; bawah = (sg * np.sin(c) * np.cos(d), np.cos(c) * np.cos(d), np.sin(d))
        buka = s.genggaman(sisi, (.06, .10, .06), (.05, .10, .06), (.07, .12, .07), (.10, .15, .08), (.02, .06, .06), renggang=(.13, .03, -.07, -.17)) if jari is None else jari
        return s.pose(A, **{**{'tangan_' + sisi: None, 'lengan_' + sisi: dict(atas=atas, bawah=bawah, telapak=(-sg * .10 - sg * .55 * m, -.35 * m, 1.), serong=w, tekuk=-.06), 'jari_' + sisi: buka}, **e})
    def kunci_lambai(s, A, D=2.6, sisi='kanan', jari=None, ayun=.36, tempo=.56, naik=.62, turun=.66, badan=None, t0=0., akhir=None):
        """Daftar kunci [(t, pose)] satu lambaian penuh mulai detik t0 selama D: A -> tangan terangkat, berayun -> akhir (bawaan A). badan = pose dasar selama tangan terangkat."""
        sg = SISI[sisi]; At = A if badan is None else s.pose(badan); kd = lambda k_: np.asarray(At['_kw'].get(k_, (0, 0, 0)), float); d0, h0 = kd('dada'), kd('kepala'); t1, t2 = naik, D - turun; n = max(1, round((t2 - t1) / tempo)); T = (t2 - t1) / n
        def B(t, m=1.):
            p = 2 * np.pi * (t - t1) / T; e = ss((t - t1 + .12) / .30) * ss((t2 + .12 - t) / .30); x = ayun * e * np.sin(p); w = -.42 * ayun * e * np.sin(p + .75)      # tangan tertinggal dari lengan bawah
            return s.pose_lambai(At, sisi, x, w, m, jari, dada=d0 + (-.02, .03 * sg, -.030 * sg - .012 * sg * e * np.sin(p)), kepala=h0 + (-.02, .06 * sg, .055 * sg + .012 * sg * e * np.sin(p)))
        ks = [(0, A), (naik * .52, B(t1 - .12, .30))] + [(t, B(t)) for t in np.linspace(t1, t2, 8 * n + 1)] + [(t2 + turun * .45, B(t2 + .12, .30)), (D, A if akhir is None else akhir)]; return [(t0 + t, P) for t, P in ks]
    def lambai(s, D=2.6, nama='Lambai', sisi='kanan', dasar=None, olah=None, tapak=True, **kw):
        """Melambai: telapak menghadap ke depan, lengan bawah berayun kiri-kanan di siku, pergelangan menyusul lembut. Tangan yang melambai harus KOSONG;
        bila memegang alat, alatnya dititipkan dulu (lambai_titip di orang_dasar.py: koki, guru, dokter, perawat; nelayan.py menaruh ember di lantai). olah = fungsi yang diterapkan pada setiap pose kunci (mis. menempelkan badan ke lantai)."""
        k_ = {n: kw.pop(n) for n in ('jari', 'ayun', 'tempo', 'naik', 'turun', 'badan') if n in kw}; ks = s.kunci_lambai(s.pose(dasar, **kw), D, sisi, **k_); f = s.jalur([(t, olah(P)) for t, P in ks] if olah else ks); return s.klip(nama, D, lambda t: s.hidup(f(t), t, D, .6), tapak=tapak)
    def duduk(s, D=4.0, nama='Duduk', tinggi=.46, **kw):
        h = s.r.pos['pinggul'][1]; y = tinggi * s.k + .085 * s.k; e = dict(geser=(0, (y - h) / s.k, -.10), pinggul=(-.10, 0, 0), badan=(.08, 0, 0), dada=(.04, 0, 0), kaki_kanan=dict(di=(-.115, 0., .33), lutut=(-.05, .6, 1.)), kaki_kiri=dict(di=(.115, 0., .33), lutut=(.05, .6, 1.)))
        for q, sg in SISI.items(): e['tangan_' + q] = dict(di=(sg * .125, .625 + .0, .235), ruang='dunia', telapak=(0, -1, .1), jari=(-sg * .12, -.12, 1.), siku=(sg * .8, -.6, -.4)); e['jari_' + q] = s.genggaman(q, (.16, .22, .12), (.18, .24, .14), (.20, .26, .14), (.22, .28, .16), (.05, .1, .1), oposisi=.1)
        e.update(kw); P0 = s.pose(**e); return s.klip(nama, D, lambda t: s.hidup(P0, t, D, .8), True, tapak=False)
    def lompat(s, D=1.25, nama='Lompat', tinggi=.26):
        def P(j, a, l=0.): return s.pose(geser=(0, -.30 * j, -.05 * j), pinggul=(.42 * j, 0, 0), badan=(.22 * j - .05 * l, 0, 0), dada=(.10 * j - .04 * l, 0, 0), kepala=(-.40 * j - .05 * l, 0, 0), **{'kaki_' + q: dict(di=(SISI[q] * .115, 0., 0.), jinjit=.12 * j + .75 * l) for q in SISI}, **{'lengan_' + q: dict(depan=a, samping=.18 + .15 * l, siku=.45 + .3 * j, putar=.2) for q in SISI})
        f = s.jalur([(0, P(0, .05)), (.30, P(1., -.85)), (.47, P(.0, 1.9, 1.)), (.70, P(.12, 2.1, .7)), (.90, P(.55, .9, .1)), (D, P(0, .05))], jaga=False); T = (.45, .86)
        return s.klip(nama, D, f, True, tinggi=lambda t: tinggi * s.k * max(0., 1 - ((t - sum(T) / 2) / ((T[1] - T[0]) / 2)) ** 2) if T[0] < t < T[1] else 0.)

def tulis(o, path, nama=None, info=None):
    r = tulis_glb(path, o.r, o.jala, o.klip, nama or o.nama, dict(nama=nama or o.nama, versi='3.2', **(info or {}))); print(os.path.basename(path), r); return r
