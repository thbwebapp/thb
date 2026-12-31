# tokoh_ukuran.py - letak dan ukuran golok Kenjiro: terselip mendatar di belakang pinggang, gagang di sisi kanan tokoh
from dasar import *
MULUT = A(-.060, .884, -.142); T_SARUNG = nrm(A(.966, -.255, -.035)); MIRING = 26; BIL = .43; TSU = .088
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, -1, 0) + y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung, +Z mata golok (ke bawah saat terselip)
def lengkung_z(y): t = np.clip((np.asarray(y, float) - TSU) / BIL, 0, 1); return -.026 * t ** 2.2                         # punggung bilah melengkung menjauhi mata
KIP = (-24, 50)                                                            # golok ditarik dari belakang pinggang: gagang boleh lebih berputar di telapak
