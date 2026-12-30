import numpy as np
from scipy.ndimage import gaussian_filter1d
from kepala import *
PUSAT=np.array([0,-.040,1.640])
def arah(az,el): a,e=np.radians(az),np.radians(el); return np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)])
def batas(az):      # garis rambut: elevasi minimum per azimut (0 depan, + kiri tokoh, 180 belakang)
    return np.interp(abs(az),[0,25,45,58,70,82,95,110,135,180],[36,35,29,17,2,-8,-6,-22,-34,-38])
def bez(P,t):
    P=np.asarray(P); t=np.asarray(t)[:,None]; n=len(P)-1
    from math import comb
    return sum(comb(n,i)*(1-t)**(n-i)*t**i*P[i] for i in range(n+1))
def helai(P,lebar,tebal,luar,nr=11,pilin=0,akar=.42,punc=.36,dorong=None):
    """satu gumpal rambut: P titik Bezier, luar = arah permukaan luar di akar"""
    t=np.linspace(0,1,nr)**.92; C=bez(P,t); C=dorong(C,t,tebal) if dorong else C; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    N=np.asarray(luar,float); V=[];F=[]; Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    prof=np.interp(t,[0,.15,punc,.6,.82,1],[akar,.80,1,.80,.42,.015])
    # penampang daun beralur: 10 titik (x lebar, y tebal)
    S=np.array([(-1,0),(-.62,.52),(-.30,.72),(0,1.0),(.34,.70),(.66,.50),(1,0),(.55,-.42),(0,-.55),(-.55,-.42)])
    for i in range(nr):
        N=N-T[i]*(N@T[i]); N/=np.linalg.norm(N); W=np.cross(T[i],N); a=pilin*t[i]; Wa=W*np.cos(a)+N*np.sin(a); Na=N*np.cos(a)-W*np.sin(a)
        for x,y in S: V.append(C[i]+Wa*x*lebar*prof[i]*.5+Na*y*tebal*prof[i]*.5)
    m=len(S)
    for i in range(nr-1):
        for j in range(m): F.append((i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m))
    F.append(tuple((nr-1)*m+j for j in range(m))[::-1]); F.append(tuple(range(m)))
    return np.array(V),F,Ls[-1],nr,m
PUSAR=arah(172,63)                       # pusar rambut di belakang-atas
KOL=26
BELAH=-24.                               # belahan di sisi kanan tokoh
PEN={8:np.array([(-1,0),(-.55,.60),(-.18,.86),(.20,1.0),(.60,.58),(1,0),(.45,-.5),(-.45,-.5)]),6:np.array([(-1,0),(-.45,.75),(.25,1.0),(1,0),(.40,-.5),(-.40,-.5)])}
def helai_kurva(C,t,lebar,tebal,luar,pilin=0,akar=.45,punc=.40,m=8):
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; nr=len(C); V=[];F=[]; Ls=np.sum(np.linalg.norm(np.diff(C,axis=0),axis=1)); S=PEN[m]
    prof=PchipInterpolator([0,.14,punc,.66,.86,1],[akar,.82,1,.76,.38,.012])(t); N0_=np.asarray(luar,float)
    for i in range(nr):
        N=C[i]-PUSAT; N=N-T[i]*(N@T[i]); n=np.linalg.norm(N); w_=np.clip((n-.012)/.03,0,1); N=N0_*(1-w_)+N/max(n,1e-9)*w_; N=N-T[i]*(N@T[i]); N/=np.linalg.norm(N); N0_=N; W=np.cross(T[i],N); a=pilin*t[i]; Wa=W*np.cos(a)+N*np.sin(a); Na=N*np.cos(a)-W*np.sin(a)
        for x,y in S: V.append(C[i]+Wa*x*lebar*prof[i]*.5+Na*y*tebal*prof[i]*.5-N*abs(x)**2*(lebar*prof[i]*.5)**2/.21)
    for i in range(nr-1):
        for j in range(m): F.append((i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m))
    F.append(tuple((nr-1)*m+j for j in range(m))[::-1]); F.append(tuple(range(m))); return np.array(V),F,Ls,nr,m
def buat_rambut(K,bvh):
    """rambut mengalir: tiap helai menyusuri kulit kepala dari pusar, jatuh oleh berat, ujungnya saja yang lepas"""
    rng=np.random.default_rng(23); L=[]; J=lambda s: rng.normal(0,s); c0=Vector(PUSAT)
    def jari(u):
        h=bvh.ray_cast(c0,Vector(u)); return (h[0]-c0).length if h[0] else .10
    def akar(az,el,dalam=.008): d=arah(az,el); return PUSAT+d*(jari(d)-dalam),d
    def tang(v,u): v=v-u*(v@u); n=np.linalg.norm(v); return v/n if n>1e-6 else v*0
    def arus(u,sapu,berat,az0):
        """arah tumbuh di titik u: menjauhi pusar + berat + sapuan menyamping dari belahan"""
        az=np.degrees(np.arctan2(u[0],-u[1])); jauh=tang(u-PUSAR,u); d=np.degrees(np.arccos(np.clip(u@PUSAR,-1,1))); dep=smooth(95,35,abs(az))
        s=1. if az0>BELAH else -1.
        return tang(jauh*1.0+np.array([0,0,-1.])*berat*smooth(15,70,d)+np.array([s,0,0])*sapu*dep*smooth(20,55,d),u)
    def helai_arus(az,el,pj,lb,tb,H,sapu=.8,berat=.6,lepas=.42,ujung=(0,0,0),pilin=0,nr=10,punc=.40,geser=0.,ombak=0.,akar_=.45,naik=.018,mulai=None,m=8):
        """H = tinggi volume di atas kulit; lepas = bagian ujung yang keluar dari permukaan"""
        u=arah(az,el) if mulai is None else mulai; az0=az; n=26; ds=pj/n; P=[]; v=None; uj=np.asarray(ujung,float)
        p=PUSAT+u*(jari(u)-.006); s=0.; fasa=rng.uniform()
        for i in range(n+1):
            t=i/n; P.append(p.copy()); q=p-PUSAT; r=np.linalg.norm(q); u=q/r; f=arus(u,sapu,berat,az0); 
            gs=geser+ombak*np.sin(2*np.pi*(t*.85+fasa)); f=f*np.cos(gs)+np.cross(u,f)*np.sin(gs)
            f=f if v is None else tang(v*.55+f*.45,u); v=f
            hh=H*(1-np.exp(-(s+ds)/naik))*(1-.35*smooth(.45,1,t)); tuju=jari(u)+hh; k=smooth(1-lepas,1.0,t); dr=(tuju-r)*(1-k)
            langkah=f*ds+u*np.clip(dr,-.9*ds,.9*ds)+(uj+np.array([0,0,-.25]))*ds*k*1.3; langkah*=ds/np.linalg.norm(langkah); p=p+langkah; s+=ds
        P=np.array(P); T_=np.linspace(0,1,nr)**.95; C=np.stack([np.interp(T_,np.linspace(0,1,n+1),gaussian_filter1d(P[:,k],1.3,mode='nearest')) for k in range(3)],1); C=dorong(C,T_,tb)
        L.append(helai_kurva(C,T_,lb,tb,arah(az,el) if mulai is None else mulai,pilin,akar_,punc,m)); return P
    def dorong(C,t,tb):
        g=np.zeros(len(C))
        for i,c in enumerate(C):
            d=c-PUSAT; r_=np.linalg.norm(d); d=d/r_
            if t[i]>.15: g[i]=max(0,jari(d)+.0022+tb*.40*np.interp(t[i],[.15,.5,1],[.3,1,.3])-r_)
        g=np.maximum(g,np.convolve(np.pad(g,1,mode='edge'),[.25,.5,.25],'valid')); D=C-PUSAT; return C+D/np.linalg.norm(D,axis=1)[:,None]*g[:,None]
    def rumpun(az,el,pj,lb,tb,H,anak=2,**k):
        """gumpal utama + anak helai yang memisah di ujung"""
        uj=np.array(k.pop('ujung',(0,0,0)),float); om=k.pop('ombak',.22); helai_arus(az,el,pj,lb,tb,H,ujung=uj+[J(.12),J(.12),J(.10)],pilin=J(.15),ombak=om*rng.choice([-1,1])*rng.uniform(.5,1.2),**k)
        for a in range(anak):
            sg=1 if a%2 else -1; helai_arus(az+sg*lb*330/max(np.cos(np.radians(el)),.35)*.34+J(1.5),el+J(2),pj*rng.uniform(.74,1.12),lb*rng.uniform(.38,.60),tb*.66,H+tb*rng.uniform(-.1,.35),ujung=uj*1.15+[sg*.20*abs(np.cos(np.radians(az)))+J(.16),J(.16),J(.14)],geser=sg*rng.uniform(.02,.16),ombak=om*J(1.),pilin=J(.3),punc=.30,nr=8,m=6,**{q:w for q,w in k.items() if q not in('punc','nr','m')})
    sn=lambda a: np.sin(np.radians(a))
    # tengkuk
    for el,pj,na,lb,H in ((-27,.048,7,.024,.003),(-13,.064,8,.027,.005),(2,.080,8,.031,.008)):
        for i in range(na):
            az=180+np.linspace(-68,68,na)[i]+J(3)+(5 if el==-13 else 0); a_=(az+180)%360-180; rumpun(a_,max(el,batas(a_)+4)+J(2),pj*(1+J(.13)),lb,.011,H,1,sapu=0,berat=1.0,lepas=.42,ujung=(sn(az)*.16+.10,.30,.02))
    # sisi kanan tokoh lebih pendek; sisi kiri lebih panjang
    for az,el,pj in ((-71,16,.044),(-82,10,.042),(-97,11,.050),(-112,3,.058),(-68,31,.062),(-81,28,.064),(-95,28,.070),(-112,24,.076)):
        rumpun(az+J(2),el+J(2),pj*(1+J(.08)),.026,.010,.006,1,sapu=0,berat=.9,lepas=.36,ujung=(-.12,.34,.02))
    for az,el,pj in ((69,17,.082),(81,10,.080),(95,12,.088),(111,4,.086),(66,34,.108),(80,31,.112),(96,31,.118),(113,26,.116)):
        rumpun(az+J(2),el+J(2),pj*(1+J(.11)),.030,.012,.011,1,sapu=0,berat=.9,lepas=.44,ujung=(.30,.22,.04))
    # belakang berlapis
    for el,pj,na,lebar_,H in ((20,.100,8,70,.011),(37,.116,8,68,.018),(52,.124,7,68,.026)):
        for i in range(na):
            az=180+np.linspace(-lebar_,lebar_,na)[i]+J(4)+(4 if el==37 else 0); a_=(az+180)%360-180
            rumpun(a_,el+J(3),pj*(1+J(.11)),.036,.015,H,1 if el<30 else 2,sapu=0,berat=.75,lepas=.50,ujung=(sn(az)*.30+.16,.55,.10+.30*(el>30)*rng.uniform()))
    # sebelah kanan belahan: turun ke pelipis kanan
    for az,el,pj,H in ((-44,60,.112,.026),(-60,49,.104,.020),(-76,46,.104,.019),(-97,50,.106,.021),(-84,64,.116,.027),(-60,72,.118,.030)):
        rumpun(az+J(2),el+J(2),pj*(1+J(.06)),.034,.014,H,2,sapu=.45,berat=.62,lepas=.42,ujung=(-.26,.20,.12))
    # atas: dari belahan menyapu ke kiri tokoh, bervolume
    for az,el,pj,H in ((-16,72,.168,.036),(2,63,.172,.038),(20,66,.174,.040),(38,63,.168,.038),(56,59,.158,.035),(73,53,.148,.031),(90,47,.136,.026),(74,69,.164,.037),(100,60,.148,.031),(30,80,.182,.041),(118,70,.150,.033),(128,52,.140,.028),(-150,74,.130,.031),(160,78,.136,.032),(-122,66,.122,.027)):
        rumpun(az+J(2.5),el+J(2),pj*(1+J(.07)),.040,.017,H,2,sapu=1.05 if abs(az)<95 else 0,berat=.34,lepas=.50,ujung=((.50 if az<45 else .22) if az>-20 else .05,.22,rng.choice([.05,.30,.55]) if az<60 else .05),naik=.022)
    # poni bawah: panjang berbeda-beda, sebagian menyentuh alis
    for az,el,pj,lb,sp,uj in ((-59,36,.096,.023,.12,(-.12,.06,-.25)),(-50,39,.108,.024,.16,(-.12,0,-.25)),(-41,41,.100,.022,.18,(-.10,-.05,-.25)),(-32,43,.112,.023,.08,(-.04,-.08,-.25)),(-25,44,.090,.018,.02,(.02,-.10,-.2)),
                              (-17,44,.106,.022,.22,(.12,-.08,-.2)),(-8,45,.128,.025,.38,(.14,-.06,-.25)),(2,45,.116,.024,.52,(.18,-.08,-.2)),(12,44,.134,.027,.58,(.18,-.05,-.25)),(23,43,.122,.026,.64,(.24,-.05,-.2)),(34,41,.138,.028,.62,(.20,0,-.3)),(45,38,.128,.027,.46,(.20,.03,-.3)),(55,33,.136,.027,.28,(.14,.06,-.35)),(63,28,.118,.024,.12,(.12,.10,-.35))):
        rumpun(az+J(1.5),el+J(1),pj*(1+J(.09)),lb,.0105,.015,1,sapu=sp*1.75,berat=.80,lepas=.34,ujung=uj,naik=.013,ombak=.16)
    # poni atas: naik dulu di belahan lalu jatuh
    for az,el,pj,lb,sp,H in ((-54,50,.124,.030,.18,.022),(-40,53,.126,.031,.16,.027),(-29,55,.118,.026,.06,.031),(-15,55,.142,.031,.42,.033),(-3,56,.156,.034,.58,.034),(10,56,.160,.035,.68,.034),(23,56,.168,.036,.72,.033),(36,53,.164,.036,.66,.031),(49,48,.156,.034,.50,.027)):
        rumpun(az+J(1.5),el+J(1),pj*(1+J(.05)),lb,.0145,H,2,sapu=sp*1.8,berat=.50,lepas=.42,ujung=((.34 if az>BELAH else -.20),-.06,-.02),naik=.019)
    for az,el,pj,sp in ((-28,63,.098,.5),(-21,66,.104,.8),(-31,71,.096,.4),(-18,60,.100,.9),(-34,57,.090,.3)): helai_arus(az+J(1),el,pj*(1+J(.08)),.030,.013,.024,sapu=sp,berat=.5,lepas=.40,ujung=((.2 if az>BELAH else -.2),.05,.05),naik=.012,ombak=.12,pilin=J(.1))
    # penutup pusar: berputar searah jarum jam, saling menindih
    for i in range(11):
        a=2*np.pi*i/11+J(.12); e1=tang(np.array([1.,0,0]),PUSAR); e2=np.cross(PUSAR,e1); u=PUSAR*np.cos(.10)+(e1*np.cos(a)+e2*np.sin(a))*np.sin(.10); az_,el_=np.degrees(np.arctan2(u[0],-u[1])),np.degrees(np.arcsin(u[2]))
        helai_arus(az_,el_,.092*(1+J(.12)),.034,.014,.030,sapu=0,berat=.35,lepas=.45,ujung=(.10+J(.15),.25+J(.1),.15+J(.15)),geser=.55,ombak=.1,pilin=J(.2))
    # jumbai runcing di ubun-ubun dan pusar: aksen, tidak seragam
    for az,el,pj,uj in ((172,64,.080,(.12,.60,.55)),(148,72,.088,(.42,.35,.62)),(-160,70,.074,(-.18,.50,.50)),(98,76,.096,(.62,.12,.55)),(58,72,.104,(.80,-.02,.42)),(16,70,.098,(.72,-.22,.44)),(84,60,.102,(.90,.16,.18)),(128,58,.096,(.62,.60,.18)),(-172,54,.088,(0,.90,.10)),(-72,70,.076,(-.50,.12,.42)),(40,82,.100,(.66,.06,.60)),(-128,56,.080,(-.35,.70,.12))):
        rumpun(az+J(3),el+J(2),pj*(1+J(.10)),.022,.0105,.032,1,sapu=.45,berat=.15,lepas=.66,ujung=tuple(np.array(uj)*.95),naik=.02)
    # helai tipis lepas supaya siluet tidak kaku
    for az,el,pj,uj in ((-24,46,.100,(.05,-.16,-.1)),(8,47,.126,(.24,-.14,-.1)),(44,42,.134,(.32,-.04,-.2)),(72,36,.122,(.50,.05,-.05)),(100,40,.126,(.55,.25,.05)),(135,36,.122,(.40,.55,.05)),(175,30,.110,(.05,.75,.05)),(-140,34,.106,(-.35,.55,.05)),(-95,36,.092,(-.50,.18,.05)),(-62,40,.098,(-.40,-.05,-.1)),(90,70,.130,(.60,.12,.35)),(30,76,.138,(.60,-.15,.40)),(-140,70,.098,(-.25,.50,.40))):
        helai_arus(az+J(2),el+J(2),pj,.008,.005,.030,sapu=.6,berat=.55,lepas=.55,ujung=uj,pilin=J(.3),ombak=.3*J(1),nr=8,m=6)
    # 6) dua helai pelipis; kiri panjang memakai cincin emas
    p,n=akar(66,12); PK=[p,p+[.012,-.020,-.012],p+[.020,-.022,-.055],p+[.010,-.026,-.092],p+[.016,-.032,-.128]]; L.append(helai(PK,.0165,.011,n,nr=14,punc=.45,akar=.7)); K.kepang=np.array(PK)
    p,n=akar(-66,12); L.append(helai([p,p+[-.010,-.018,-.010],p+[-.014,-.020,-.035],p+[-.008,-.024,-.062]],.018,.010,n,punc=.4))
    # gabung + UV petak
    V=[];F=[];UV=[];k=0; n=len(L); kol=KOL; brs=int(np.ceil(n/kol)); K.id_helai=[]; K.t_helai=[]
    for h,(v,f,pj,nr,m) in enumerate(L):
        cx,cy=(h%kol)/kol,(h//kol)/(brs)*.80; w=1/kol; hh=.80/brs; pad=.06
        U=lambda i,j:(cx+w*(pad+(1-2*pad)*j/m),cy+hh*(pad*.5+(1-pad)*(1-i/(nr-1))))
        V.append(v); 
        for i in range(nr-1):          # urutan titik: sisi luar menghadap keluar
            for j in range(m): F.append(tuple(q+k for q in (i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j,i*m+j))); UV+= [U(i,j+1),U(i+1,j+1),U(i+1,j),U(i,j)]
        F.append(tuple((nr-1)*m+j+k for j in range(m))); UV+=[(cx+w*(.5+.02*np.cos(j)),cy+hh*(.03+.003*np.sin(j))) for j in range(m)]
        F.append(tuple(range(k,k+m))[::-1]); UV+=[(cx+w*(.5+.05*np.cos(6.28*j/m)),cy+hh*(.955+.01*np.sin(6.28*j/m))) for j in range(m)]
        K.id_helai+= [h]*len(v); K.t_helai+=[i/(nr-1) for i in range(nr) for _ in range(m)]; k+=len(v)
    # tudung kulit kepala
    fc=[f for f in K.badan_muka if all(diatas(K.B[v]) for v in f)]; idx={}; Vc=[]
    nrm=K.normal
    for f in fc:
        for v in f:
            if v not in idx: idx[v]=k+len(Vc); Vc.append(K.B[v]+nrm[v]*.0045*tebal_tepi(K.B[v]))
    Vc=np.array(Vc); 
    for f in fc:
        F.append(tuple(idx[v] for v in f)); 
        q=Vc[[idx[v]-k for v in f]]-PUSAT; az=np.arctan2(q[:,0],-q[:,1]); r=np.arccos(np.clip(q[:,2]/np.linalg.norm(q,axis=1),-1,1))/np.pi; UV+=[(.5+a_*.22*.9*np.sin(b),.90-c_*.22*.9*.45) for a_,b,c_ in zip(r,az,r*np.cos(az))]
    V.append(Vc); K.id_helai+=[-1]*len(Vc); K.t_helai+=[0]*len(Vc); K.n_helai=n
    return np.concatenate(V),F,UV
def sudut(p): q=p-PUSAT; r=np.linalg.norm(q); return np.degrees(np.arctan2(q[0],-q[1])),np.degrees(np.arcsin(q[2]/r))
def diatas(p):
    if p[2]<1.50: return False
    a,e=sudut(p); return e>batas(a) and not (abs(a)>78 and abs(a)<106 and e<6)
def tebal_tepi(p): a,e=sudut(p); return np.clip((e-batas(a))/12,.05,1)
def cincin_kepang(K,t=.60):
    from math import comb
    c=bez(K.kepang,[t-.02,t,t+.02]); T=c[2]-c[0]; T/=np.linalg.norm(T); a=np.cross(T,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(T,a); V=[];F=[]
    prof=[(.0060,-.0055),(.0072,-.0050),(.0076,-.0030),(.0070,-.0016),(.0070,.0016),(.0076,.0030),(.0072,.0050),(.0060,.0055)]; n=20
    for r,h in prof:
        for i in range(n): w=6.2832*i/n; V.append(c[1]+T*h+a*np.cos(w)*r*1.12+b*np.sin(w)*r*.86)
    for j in range(len(prof)): 
        for i in range(n): p,q=j,(j+1)%len(prof); F.append((p*n+i,p*n+(i+1)%n,q*n+(i+1)%n,q*n+i))
    return np.array(V),F
