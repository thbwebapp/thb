# tokoh_ukuran.py - letak dan ukuran pisau rimba Taka: bersarung di pinggul kiri, mata menghadap ke bawah
from dasar import *
MULUT = A(.156, .800, .088); T_SARUNG = nrm(A(.36, -.68, -.64)); MIRING = 26; BIL = .400; TSU = .084
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, -1, 0) + y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung bilah, +Z mata bilah (di bawah saat tersarung)
def lengkung_z(y): t = np.clip((np.asarray(y, float) - TSU) / BIL, 0, 1.1); return -.034 * t ** 2
SATU_TANGAN = True
