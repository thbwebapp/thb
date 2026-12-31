# tokoh_ukuran.py - letak dan ukuran pedang panjang Aurelia (dipakai bentuk dan gerakan)
from dasar import *
MULUT = A(.152, .838, .108); T_SARUNG = nrm(A(.30, -.64, -.705)); MIRING = 26; BIL = .61; TSU = .088
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, 1, 0) - y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung bilah, +Z mata bilah (di atas saat tersarung)
def lengkung_z(y): return 0 * np.asarray(y, float)                       # bilah lurus
