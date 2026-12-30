"""penyelesai pose (numpy) + klip. Sumbu tokoh: X kiri tokoh, -Y depan, Z atas"""
import numpy as np, pickle
from scipy.interpolate import PchipInterpolator, CubicSpline
T=pickle.load(open('/home/claude/kaizen/tulang.pkl','rb')); H={n:v[1] for n,v in T.items()}; IND={n:v[0] for n,v in T.items()}; UJ={n:v[2] for n,v in T.items()}
def Rx(a): a=np.radians(a); c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): a=np.radians(a); c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): a=np.radians(a); c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def Rv(v,a): v=np.asarray(v,float); v=v/np.linalg.norm(v); a=np.radians(a); k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+np.sin(a)*k+(1-np.cos(a))*k@k
E3=lambda r: Rz(r[2])@Ry(r[1])@Rx(r[0])
nm=lambda v: v/max(np.linalg.norm(v),1e-9)
def bingkai(d,p): d=nm(d); p=nm(p-d*(p@d)); return np.stack([d,p,np.cross(d,p)],1)
def ortho(M): u,_,v=np.linalg.svd(M); return u@v
def campur(A,B,w): return ortho(A*(1-w)+B*w) if 0<w<1 else (B if w>=1 else A)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def ik(a,t,l1,l2,pole):
    d=t-a; L=np.linalg.norm(d); L2=np.clip(L,abs(l1-l2)+.01,(l1+l2)*.9985); u=d/L; k=(l1*l1-l2*l2+L2*L2)/(2*L2); h=np.sqrt(max(l1*l1-k*k,0)); p=nm(pole-u*(pole@u)); return a+u*k+p*h,a+u*L2
JARI=('telunjuk','jari_tengah','jari_manis','kelingking')
REST={}
for s in('kiri','kanan'):
    for a,b,c,k in(('lengan_atas_','lengan_bawah_','tangan_','L'),('paha_','betis_','kaki_','K')):
        A,B,C=H[a+s],H[b+s],H[c+s]; m=B-(A+nm(C-A)*((B-A)@nm(C-A))); pl=nm(m) if k=='L' else np.array([0,-1.,0]); REST[k+s]=(np.linalg.norm(B-A),np.linalg.norm(C-B),bingkai(B-A,pl),bingkai(C-B,pl))
    ks=nm(H['telunjuk_1_'+s]-H['kelingking_1_'+s]); fj=nm(H['jari_tengah_1_'+s]-H['tangan_'+s]); no=nm(np.cross(ks,fj)); d1=nm(H['jari_tengah_2_'+s]-H['jari_tengah_1_'+s]); d3=nm(UJ['jari_tengah_3_'+s]-H['jari_tengah_3_'+s]); 
    if (d3-d1)@no<0: no=-no                                     # no = arah telapak
    REST['T'+s]=(ks,fj,no)
JP={}
def jempol(s,q,g):
    if not JP: _cari_jempol()
    v=JP[s][q-1]*g; a=np.linalg.norm(v); return np.eye(3) if a<1e-6 else Rv(v,np.degrees(a))
def _cari_jempol():
    from scipy.optimize import minimize
    s='kiri'; JP[s]=[np.zeros(3)]*3; JP['kanan']=[np.zeros(3)]*3; G,p=hitung(pose(gL=1.,gR=1.)); Gt,pt=G['tangan_kiri'],p['tangan_kiri']; ke=lambda x: Gt.T@(x-pt)+H['tangan_kiri']; ks,fj,no=REST['Tkiri']
    d=lambda f: (Gt.T@G[f'{f}_2_kiri'])@(-no); m=lambda f: ke((p[f'{f}_2_kiri']+p[f'{f}_3_kiri'])/2); tuju=.35*(m('telunjuk')+d('telunjuk')*.017)+.65*(m('jari_tengah')+d('jari_tengah')*.018); pangkal=.8*(m('telunjuk')+d('telunjuk')*.020)+.2*(ke(p['telunjuk_2_kiri'])+d('telunjuk')*.02)
    h=[H[f'jempol_{q}_kiri'] for q in(1,2,3)]+[UJ['jempol_3_kiri']]
    def maju_(x):
        A=[x[0:3],x[3:6],x[6:9]]; R=np.eye(3); P=[h[0]]
        for i in range(3): a=np.linalg.norm(A[i]); R=R@(np.eye(3) if a<1e-9 else Rv(A[i],np.degrees(a))); P.append(P[-1]+R@(h[i+1]-h[i]))
        return P
    def biaya(x): P=maju_(x); return 900*np.sum((P[3]-tuju)**2)+350*np.sum((P[2]-pangkal)**2)+.05*np.sum(x[0:3]**2)+.03*np.sum(x[3:6]**2)+.04*np.sum(x[6:9]**2)
    r=min((minimize(biaya,x0,method='BFGS') for x0 in (np.zeros(9),np.random.default_rng(1).normal(0,.3,9),np.random.default_rng(2).normal(0,.3,9))),key=lambda r:r.fun).x; P=maju_(r); print('jempol jarak',np.linalg.norm(P[3]-tuju).round(4),'sudut',[round(float(np.degrees(np.linalg.norm(r[i:i+3])))) for i in(0,3,6)])
    JP['kiri']=[r[0:3],r[3:6],r[6:9]]; JP['kanan']=[v*[1,-1,-1] for v in JP['kiri']]
SANTAI=dict(pel=(0,0,-.006),pr=(0,0,0),sp=(0,0,0),kp=(0,0,0),kakiL=(.128,-.010,0,0,6),kakiR=(-.128,.012,0,0,-6),lt=(0,0),tL=(.290,-.070,.882),tR=(-.290,-.070,.882),pL=(.35,1,0),pR=(-.35,1,0),gL=.22,gR=.22,wL=0,wR=0,bh=(0,0),hL=(0,0,0),hR=(0,0,0),nL=(-1,-.15,-.1),nR=(1,-.15,-.1),fkL=(0,0,0,0,0),fkR=(0,0,0,0,0),kain=0,ramb=(0,0))
"""kaki=(x,y,z angkat, pitch(+ = tumit naik), yaw); t=tangan (posisi ruang dada istirahat); p=arah siku; g=kepal; w=puntir lengan bawah; h=pergelangan"""
def hitung(P):
    G={};p={}
    def pas(n,R,geser=0):
        q=IND[n]; G[n]=R if q is None else R; p[n]=H[n]+geser if q is None else p[q]+G[q]@(H[n]-H[q])+geser
    G['akar']=np.eye(3); p['akar']=np.zeros(3)
    G['pinggul']=E3(P['pr']); p['pinggul']=H['pinggul']+np.array(P['pel'],float)
    sp=np.array(P['sp'],float)
    for n,k in(('perut',.28),('badan',.34),('dada',.38)): q=IND[n]; p[n]=p[q]+G[q]@(H[n]-H[q]); G[n]=G[q]@E3(sp*k)
    kp=np.array(P['kp'],float)
    for n,k in(('leher',.4),('kepala',.6)): q=IND[n]; p[n]=p[q]+G[q]@(H[n]-H[q]); G[n]=G[q]@E3(kp*k)
    for s,sg,k in(('kiri',1,'L'),('kanan',-1,'R')):
        n='bahu_'+s; p[n]=p['dada']+G['dada']@(H[n]-H['dada']); G[n]=G['dada']@Ry(-sg*P['bh'][0 if sg>0 else 1])
        a='lengan_atas_'+s; p[a]=p[n]+G[n]@(H[a]-H[n]); l1,l2,F1,F2=REST['L'+s]; tj=p['dada']+G['dada']@(np.array(P['t'+k],float)-H['dada']); pole=G['dada']@np.array(P['p'+k],float); m,e=ik(p[a],tj,l1,l2,pole)
        pl=m-p[a]-nm(e-p[a])*((m-p[a])@nm(e-p[a])); pl=pl if np.linalg.norm(pl)>.012 else pole
        G[a]=bingkai(m-p[a],pl)@F1.T; b='lengan_bawah_'+s; p[b]=m; ax=nm(e-m); G0=bingkai(e-m,pl)@F2.T; ks,fj,no=REST['T'+s]; tw=P['w'+k]
        if 'n'+k in P:
            u=G0@no; v=G['dada']@np.array(P['n'+k],float); u=nm(u-ax*(u@ax)); v=v-ax*(v@ax); tw+=0 if np.linalg.norm(v)<.05 else np.clip(np.degrees(np.arctan2(np.cross(u,nm(v))@ax,u@nm(v))),-95,95)*P.get('nw',1)
        G[b]=Rv(ax,tw*.5)@G0; c='tangan_'+s; p[c]=e; h=P['h'+k]; ax0=nm(H[c]-H[b])
        G[c]=G[b]@Rv(ax0,tw*.5)@Rv(ks,h[0]*sg*np.sign(np.cross(ks,fj)@no)*sg)@Rv(no,h[1]); g=P['g'+k]
        for i,f in enumerate(JARI):
            for q,mx in((1,80),(2,94),(3,44)):
                mx=mx*(.93 if i==3 else 1)
                n=f'{f}_{q}_{s}'; qn=IND[n]; p[n]=p[qn]+G[qn]@(H[n]-H[qn]); sgk=np.sign(np.cross(ks,fj)@no); ad=0
                if q==1: fd=nm(H[f'{f}_2_{s}']-H[n]); fd=nm(fd-no*(fd@no)); ad=np.degrees(np.arctan2(np.cross(fd,fj)@no,fd@fj))*min(1,.15+.95*g)+(0,0,0,0)[i]
                fr=nm(H[f'{f}_3_{s}']-H[f'{f}_1_{s}']); fr=nm(fr-no*(fr@no)); G[n]=G[qn]@Rv(no,ad)@Rv(nm(np.cross(fr,no)),mx*np.clip(g*(1+.06*i*(g<.5)),0,1))
        for q in(1,2,3): n=f'jempol_{q}_{s}'; qn=IND[n]; p[n]=p[qn]+G[qn]@(H[n]-H[qn]); G[n]=G[qn]@jempol(s,q,g)
        # kaki
        a='paha_'+s; p[a]=p['pinggul']+G['pinggul']@(H[a]-H['pinggul']); x,y,z,pit,yaw=P['kaki'+k]; an0,ba0=H['kaki_'+s],H['ujung_kaki_'+s]; he0=an0+np.array([0,.055,-an0[2]+.008]); Gf=Rz(yaw)@Rx(pit); 
        dasar=np.array([x,y,an0[2]+z]); pv=(ba0 if pit>0 else he0)-an0; an=dasar+Rz(yaw)@pv-Gf@pv if P.get('tapak',(1,1))[0 if sg>0 else 1] else dasar
        l1,l2,F1,F2=REST['K'+s]; lat=Rz(yaw+P['lt'][0 if sg>0 else 1])@np.array([1.,0,0]); pole=np.cross(nm(an-p[a]),lat)      # lutut selalu menekuk ke depan kaki, juga saat kaki terangkat
        w,mj_,lr_,lu_,pk_=P['fk'+k]
        if w>1e-4:                                      # kaki bebas: sudut paha maju, ke luar, tekuk lutut, telapak
            f_,o_,n_=np.radians([mj_,lr_,lu_]); th=np.array([sg*np.sin(o_),-np.sin(f_)*np.cos(o_),-np.cos(f_)*np.cos(o_)]); fr_=nm(np.cross(th,np.array([1.,0,0]))); bt=th*np.cos(n_)-fr_*np.sin(n_); an=an*(1-w)+(p[a]+l1*th+l2*bt)*w; pole=pole*(1-w)+fr_*w
        m,e=ik(p[a],an,l1,l2,pole); G[a]=bingkai(m-p[a],pole)@F1.T; b='betis_'+s; p[b]=m; G[b]=bingkai(e-m,pole)@F2.T; c='kaki_'+s; p[c]=e; G[c]=campur(Gf,G[b]@Rx(pk_),w) if w>1e-4 else Gf; u='ujung_kaki_'+s; p[u]=p[c]+G[c]@(H[u]-H[c]); G[u]=campur(Rz(yaw)@Rx(pit*(1-ss(0,8,pit)*.92)) if z<.03 and pit>0 else G[c],G[c]@Rx(-24*w),w)
        # kain mengikuti paha hanya ke arah luar tubuh
        Rp=G['pinggul'].T@G[a]; d=Rp@np.array([0,0,-1.]); maju=np.degrees(np.arctan2(-d[1],-d[2])); ky=P['kain']
        smp=np.degrees(np.arctan2(sg*d[0],np.hypot(d[1],d[2]))); smp=max(smp,0)*.95; tk=np.degrees(np.arccos(np.clip(nm(m-p[a])@nm(e-m),-1,1))); ld=10*ss(25,90,tk)*(1-ss(35,75,maju))+3.5*ss(8,28,abs(maju))*(1-ss(45,75,maju))
        for n,sag in(('kain_depan_'+s,maju*(1-.06*ss(50,90,maju))+ld if maju>0 else .84*maju+ld),('kain_belakang_'+s,maju if maju<0 else .16*maju*(1-ss(40,90,maju)))):
            kn=ss(4,40,abs(maju)) if (maju>0)==('depan' in n) else 0; h0=p['pinggul']+G['pinggul']@(H[n]-H['pinggul']); h1=p[a]+G[a]@(H[n]-H[a]); p[n]=h0*(1-.28*kn)+h1*.28*kn+(G['pinggul']@np.array([0,-.020,.052])*ss(68,100,maju) if 'depan' in n else 0)
            G[n]=G['pinggul']@Ry(-sg*smp)@Rx(-sag+(min(ky,0) if 'depan' in n else ky*.8))
    Rk=G['kain_depan_kanan']; d=(G['pinggul'].T@Rk)@np.array([0,0,-1.]); mj=max(0,np.degrees(np.arctan2(-d[1],-d[2]))); tk=np.degrees(np.arccos(np.clip(nm(p['betis_kanan']-p['paha_kanan'])@nm(p['kaki_kanan']-p['betis_kanan']),-1,1))); nk=ss(50,92,mj)
    for i,w,tr in((1,.50+.48*nk,-3*nk),(2,.94+.06*nk,0),(3,1.,46*ss(45,85,mj)*ss(35,85,tk))): n=f'sabuk_ekor_{i}'; q=IND[n]; p[n]=p[q]+G[q]@(H[n]-H[q])+(G['pinggul']@np.array([-.004,-.045,.070])*nk if i==1 else 0); G[n]=campur(G['pinggul'],Rk,w)@Rx(tr+sum(P.get('ekor',(0,0,0))[:i])*(1-.8*nk))@Ry(sum(P.get('ekor2',(0,0,0))[:i])*(1-.8*nk))
    for n in('mata_kiri','mata_kanan','rambut_depan','rambut_belakang','rambut_atas_1','rambut_atas_2','kepang_1','kepang_2'):
        q=IND[n]; p[n]=p[q]+G[q]@(H[n]-H[q]); r=P['ramb']; f={'mata_kiri':0,'mata_kanan':0,'rambut_depan':.7,'rambut_belakang':.8,'rambut_atas_1':.5,'rambut_atas_2':.7,'kepang_1':1.4,'kepang_2':1.6}[n]; G[n]=G[q]@Rx(r[0]*f)@Ry(r[1]*f)
    return G,p
def lokal(G): return {n:(G[n] if IND[n] is None else G[IND[n]].T@G[n]) for n in T}
# ---------------- alat klip ----------------
def pose(**k): d=dict(SANTAI); d.update(k); return d
def antar(kunci):
    """kunci=[(detik,pose)] -> fungsi t; tiap parameter PCHIP"""
    ts=np.array([k[0] for k in kunci],float); par=sorted(set().union(*[k[1].keys() for k in kunci])); f={}
    for q in par:
        A=np.array([np.atleast_1d(np.asarray(k[1].get(q,SANTAI.get(q,k[1].get(q)) if q in SANTAI else 0),float)) if (q in k[1] or q in SANTAI) else np.zeros(3) for k in kunci]); f[q]=(PchipInterpolator(ts,A,axis=0),q)
    def F(t):
        o={}
        for q,(c,_) in f.items(): v=c(t); o[q]=v if len(v)>1 else float(v[0])
        return o
    return F
S=lambda t,T_,f=0: np.sin(2*np.pi*(t/T_+f))
ZL,YL=.7,.0
def diam(t,T_=4.):
    b=S(t,T_/1); return pose(pel=(.006*S(t,T_,.25),0,-.008-.0025*b),sp=(-1.0-1.0*b,0,.6*S(t,T_)),kp=(1.0+.8*b,0,1.5*S(t,T_,.1)),bh=(.9*b+.4,.9*b+.4),tL=(.292,-.072+.004*b,.882+.003*b),tR=(-.292,-.072+.004*b,.882+.003*b),gL=.22+.03*b,gR=.22+.03*S(t,T_,.1),kain=.8*S(t,T_,.2),ekor=(.8*S(t,T_,.1),1.2*S(t,T_,.0),1.5*S(t,T_,-.1)),ekor2=(.5*S(t,T_),.8*S(t,T_,-.1),1*S(t,T_,-.2)),ramb=(1.2*S(t,T_,.1),1.6*S(t,T_,.3)))
def langkah(ph,v,Tc,st,angkat,p_akhir,p_awal,lebih=0):
    """posisi telapak rata (y,z,pitch) pada fase 0..1; pijak 0..st"""
    L=v*Tc*st/2; ph=ph%1
    if ph<st: u=ph/st; y=-L+2*L*u; pit=np.interp(u,[0,.16,.60,1],[p_awal,0,0,p_akhir]) if p_awal<0 else np.interp(u,[0,.45,1],[0,0,p_akhir]); pit=pit if u<.6 else p_akhir*ss(.58,1.02,u); return y,0,pit
    u=(ph-st)/(1-st); c=CubicSpline([0,1],[L,-L],bc_type=((1,v*Tc*(1-st)),(1,v*Tc*(1-st)))); y=float(c(u)); z=angkat*np.sin(np.pi*u**.85)**1.3+lebih*np.sin(np.pi*u)**2*(1-u); pit=float(PchipInterpolator([0,.18,.6,1],[p_akhir,p_akhir*1.05,2,p_awal])(u)); return y,z,pit
def jalan(t,T_=1.1,v=1.25):
    f=t/T_; yL,zL,pL=langkah(f,v,T_,.60,.045,42,-16); yR,zR,pR=langkah(f+.5,v,T_,.60,.045,42,-16); a=np.cos(2*np.pi*f); a2=np.cos(4*np.pi*f)
    aL,aR=-a,a                                     # ayun lengan berlawanan kaki
    tg=lambda sg,w: (sg*(.290-.035*max(w,0)),-.075-.185*w-.02,.905+.050*max(w,0)+.018*max(-w,0))
    return pose(pel=(.014*S(t,T_,-.05),-.01,-.036-.016*a2),pr=(2.5,1.6*S(t,T_,.0),-6*a),sp=(1.5,-1.6*S(t,T_),11*a),kp=(-2.5,0,-5*a),kakiL=(.095,yL,zL,pL,4),kakiR=(-.095,yR,zR,pR,-4),tL=tg(1,aL),tR=tg(-1,aR),gL=.30,gR=.30,bh=(1+aL,1+aR),kain=1.5+2.0*np.cos(4*np.pi*f+.8),ekor=(2*a2,3*np.cos(4*np.pi*f-.8),5*np.cos(4*np.pi*f-1.6)),ekor2=(2.0*a,3*np.cos(2*np.pi*f-.7),4*np.cos(2*np.pi*f-1.4)),ramb=(2.2*np.cos(4*np.pi*f-.9),1.8*np.cos(2*np.pi*f-.6)))
def lari(t,T_=.70,v=3.7):
    f=t/T_; yL,zL,pL=langkah(f,v,T_,.34,.13,52,0,.16); yR,zR,pR=langkah(f+.5,v,T_,.34,.13,52,0,.16); a=np.cos(2*np.pi*(f+.03)); a2=np.cos(4*np.pi*(f-.17)); 
    k=lambda z: 0
    pL=pL+ (38*np.sin(np.pi*np.clip(((f%1)-.34)/.66,0,1))**2 if (f%1)>.34 else 0); fr=(f+.5)%1; pR=pR+(38*np.sin(np.pi*np.clip((fr-.34)/.66,0,1))**2 if fr>.34 else 0)
    tg=lambda sg,w: (sg*(.265-.10*max(w,0)),-.165-.165*w,1.095+.105*w)
    return pose(pel=(0,-.03,-.055+.030*a2*-1),pr=(9,2*S(t,T_),-9*a),sp=(6,-2*S(t,T_),20*a),kp=(-11,0,-9*a),kakiL=(.075,yL-.03,zL,pL,2),kakiR=(-.075,yR-.03,zR,pR,-2),tL=tg(1,-a),tR=tg(-1,a),pL=(.55,1,-.15),pR=(-.55,1,-.15),gL=.72,gR=.72,bh=(2,2),kain=9+5*np.cos(4*np.pi*f+.5),ekor=(10+4*a2,9+6*np.cos(4*np.pi*f-.8),8+8*np.cos(4*np.pi*f-1.6)),ekor2=(3*a,4*np.cos(2*np.pi*f-.7),5*np.cos(2*np.pi*f-1.4)),ramb=(-6+4*np.cos(4*np.pi*f-.9),2.5*np.cos(2*np.pi*f-.6)))
D0=diam(0)
# kuda-kuda: kaki kiri depan, tangan kiri menjaga depan, kanan di dagu
KD=pose(pel=(.0,.0,-.135),pr=(3,0,-32),sp=(5,0,-12),kp=(-3,0,40),kakiL=(.115,-.27,0,0,4),kakiR=(-.165,.27,0,12,-46),lt=(6,-4),tL=(.115,-.455,1.330),tR=(-.105,-.265,1.300),pL=(.75,.25,-1),pR=(-.85,.35,-1),gL=.97,gR=.97,nL=(-.8,.2,-.7),nR=(.9,.1,-.35),bh=(5,3))
def ganti(d,**k): e=dict(d); e.update(k); return e
def kuda(t,T_=1.6):
    b=S(t,T_); c=S(t,T_,.18); return ganti(KD,pel=(.004*c,0,-.135-.011*b),tL=(.115,-.455+.006*c,1.330+.010*b),tR=(-.105,-.265,1.300+.009*c),sp=(5+1.0*b,0,-12+.8*c),kain=1.5*c,ekor=(1.5*b,2.4*c,3*S(t,T_,.3)),ekor2=(0,1.2*c,2*S(t,T_,.3)),ramb=(1.6*c,1.2*b))
K0=kuda(0)
_pukul=antar([(0,K0),(.12,ganti(KD,tL=(.12,-.36,1.31),sp=(4,0,-16),pr=(3,0,-34),pel=(0,.012,-.137))),(.25,ganti(KD,nL=(-.15,0,-1),tL=(.03,-.545,1.375),sp=(6,0,-34),pr=(4,0,-40),kp=(-4,0,62),pel=(0,-.050,-.142),bh=(8,3),ekor=(-5,-6,-6),ramb=(5,2))),(.40,ganti(KD,tL=(.115,-.37,1.32),sp=(4,0,-6),pr=(3,0,-26),kp=(-3,0,30))),
 (.52,ganti(KD,tR=(-.13,-.215,1.29),sp=(3,0,-10),pr=(2,0,-30))),(.68,ganti(KD,nR=(.15,0,-1),tR=(-.02,-.555,1.375),tL=(.10,-.265,1.315),sp=(9,0,36),pr=(6,0,18),kp=(-8,0,-44),pel=(.012,-.105,-.160),kakiR=(-.150,.245,0,40,-16),bh=(3,8),ekor=(-9,-11,-12),ekor2=(5,7,9),ramb=(8,-4),kain=-4)),(.80,ganti(KD,nR=(.15,0,-1),tR=(-.025,-.535,1.365),tL=(.10,-.265,1.315),sp=(9,0,34),pr=(6,0,17),kp=(-8,0,-42),pel=(.012,-.100,-.158),kakiR=(-.150,.245,0,38,-16),bh=(3,7),ekor=(4,6,8),ramb=(-3,1))),(1.02,ganti(KD,sp=(5,0,-6),pr=(3,0,-24),kp=(-3,0,28),ekor=(2,3,4))),(1.25,K0)])
def pukul(t): return _pukul(t)
# tendangan depan (kaki belakang): ancang-ancang, angkat lutut, hentak lurus, tarik lutut, kembali ke kuda-kuda
A_=lambda **k: ganti(KD,**k)
KT=ganti(K0,fkR=(0,-18,4,30,10))
_tend=antar([(0,KT),
 (.13,A_(pel=(.030,-.060,-.148),pr=(4,0,-28),sp=(6,0,-12),kp=(-4,0,36),kakiR=(-.165,.27,0,34,-40),fkR=(0,-16,4,34,14),kain=1,ramb=(2,1))),
 (.26,A_(pel=(.070,-.150,-.098),pr=(2,-2,-10),sp=(7,2,-10),kp=(-4,0,18),kakiL=(.115,-.27,0,0,12),kakiR=(-.150,.20,.03,40,-24),fkR=(1,24,3,92,24),tL=(.125,-.420,1.330),tR=(-.135,-.245,1.285),ekor=(3,4,5),ramb=(4,1))),
 (.40,A_(pel=(.092,-.205,-.052),pr=(-6,-5,4),sp=(9,5,-12),kp=(-1,0,8),kakiL=(.115,-.27,0,0,26),kakiR=(-.130,.15,.03,40,-10),fkR=(1,93,-1,121,30),tL=(.140,-.365,1.330),tR=(-.190,-.195,1.245),ekor=(5,7,9),ramb=(2,1))),
 (.51,A_(pel=(.098,-.238,-.032),pr=(-17,-8,14),sp=(13,8,-20),kp=(4,0,5),kakiL=(.115,-.27,0,7,40),kakiR=(-.130,.15,.03,40,0),fkR=(1,100,-6,3,20),tL=(.155,-.335,1.315),tR=(-.305,.000,1.105),kain=-3,ekor=(-7,-9,-11),ramb=(-7,-2))),
 (.59,A_(pel=(.098,-.236,-.034),pr=(-16,-8,14),sp=(13,8,-20),kp=(4,0,5),kakiL=(.115,-.27,0,7,40),kakiR=(-.130,.15,.03,40,0),fkR=(1,99,-6,6,18),tL=(.155,-.335,1.315),tR=(-.300,-.010,1.110),kain=2,ekor=(3,5,7),ramb=(3,1))),
 (.75,A_(pel=(.093,-.200,-.048),pr=(-6,-5,5),sp=(9,5,-13),kp=(0,0,8),kakiL=(.115,-.27,0,2,28),kakiR=(-.135,.16,.03,40,-10),fkR=(1,86,-1,114,26),tL=(.140,-.370,1.325),tR=(-.200,-.180,1.235),ekor=(4,6,8),ramb=(4,1))),
 (.98,A_(pel=(.066,-.110,-.095),pr=(1,-2,-13),sp=(6,2,-10),kp=(-3,0,21),kakiL=(.115,-.27,0,0,14),kakiR=(-.160,.24,.03,38,-28),fkR=(1,17,4,80,20),tL=(.120,-.425,1.330),tR=(-.130,-.240,1.285),ekor=(-2,-3,-4),ramb=(-2,0))),
 (1.18,A_(pel=(.022,-.028,-.142),pr=(3,0,-27),sp=(6,0,-12),kp=(-4,0,35),kakiR=(-.165,.27,0,32,-42),fkR=(0,-16,4,40,14),ekor=(-3,-3,-3),ramb=(-3,0))),
 (1.34,A_(pel=(.004,-.004,-.146),kakiR=(-.165,.27,0,16,-46),fkR=(0,-18,4,32,10),ekor=(1,2,2),ramb=(1,1))),(1.60,KT)])
def tendang(t): return _tend(t)
# hormat: kepalan kanan bertemu telapak kiri di depan dada, menunduk
_hor=antar([(0,D0),(.45,pose(tL=(.185,-.265,1.15),tR=(-.200,-.265,1.15),pL=(.75,.45,-1),pR=(-.75,.45,-1),nL=(-.9,.35,0),nR=(.7,.5,-.3),gL=.10,gR=.75,kp=(2,0,0),kakiL=(.085,-.010,0,0,6),kakiR=(-.085,.012,0,0,-6))),(.75,pose(tL=(.100,-.265,1.225),tR=(-.128,-.270,1.215),pL=(.75,.35,-1),pR=(-.75,.35,-1),nL=(-.75,.55,.1),nR=(.35,.75,-.35),gL=.04,gR=1,kp=(2,0,0),kakiL=(.085,-.010,0,0,6),kakiR=(-.085,.012,0,0,-6))),
 (1.15,pose(pel=(0,.035,-.012),pr=(9,0,0),sp=(20,0,0),kp=(12,0,0),tL=(.100,-.265,1.235),tR=(-.128,-.270,1.225),pL=(.75,.35,-1),pR=(-.75,.35,-1),nL=(-.75,.55,.1),nR=(.35,.75,-.35),gL=.04,gR=1,kakiL=(.085,-.010,0,0,6),kakiR=(-.085,.012,0,0,-6),ramb=(-8,0),ekor=(-5,-4,-3))),(1.50,pose(pel=(0,.035,-.012),pr=(9,0,0),sp=(20,0,0),kp=(12,0,0),tL=(.100,-.265,1.235),tR=(-.128,-.270,1.225),pL=(.75,.35,-1),pR=(-.75,.35,-1),nL=(-.75,.55,.1),nR=(.35,.75,-.35),gL=.04,gR=1,kakiL=(.085,-.010,0,0,6),kakiR=(-.085,.012,0,0,-6),ramb=(-6,0))),
 (1.95,pose(tL=(.100,-.265,1.225),tR=(-.128,-.270,1.215),pL=(.75,.35,-1),pR=(-.75,.35,-1),nL=(-.75,.55,.1),nR=(.35,.75,-.35),gL=.04,gR=1,kakiL=(.085,-.010,0,0,6),kakiR=(-.085,.012,0,0,-6),ramb=(4,0))),(2.6,D0)])
def hormat(t): return _hor(t)
_lom=antar([(0,D0),(.28,pose(pel=(0,.03,-.230),pr=(16,0,0),sp=(16,0,0),kp=(-20,0,0),tL=(.33,.12,.93),tR=(-.33,.12,.93),kakiL=(.128,-.01,0,14,8),kakiR=(-.128,.012,0,14,-8),kain=3)),(.44,pose(pel=(0,-.02,.060),pr=(0,0,0),sp=(-5,0,0),kp=(-4,0,0),tL=(.36,-.40,1.42),tR=(-.36,-.40,1.42),pL=(1,.4,-.6),pR=(-1,.4,-.6),nL=(0,-.2,-1),nR=(0,-.2,-1),kakiL=(.115,.0,.03,52,6),kakiR=(-.115,.02,.03,52,-6),kain=-8,ekor=(-8,-10,-12),ramb=(-9,0))),
 (.70,pose(pel=(0,-.02,.390),pr=(6,0,0),sp=(3,0,0),kp=(-2,0,0),tL=(.42,-.33,1.38),tR=(-.42,-.33,1.38),pL=(1,.4,-.6),pR=(-1,.4,-.6),nL=(0,-.2,-1),nR=(0,-.2,-1),kakiL=(.115,-.04,.50,34,6),kakiR=(-.115,.10,.47,40,-6),kain=4,ekor=(8,12,14),ramb=(3,0))),(.95,pose(pel=(0,0,.045),pr=(4,0,0),sp=(2,0,0),kp=(3,0,0),tL=(.42,-.24,1.18),tR=(-.42,-.24,1.18),pL=(1,.6,-.3),pR=(-1,.6,-.3),kakiL=(.128,-.01,.03,34,6),kakiR=(-.128,.012,.03,34,-6),kain=12,ekor=(14,18,20),ramb=(10,0))),
 (1.10,pose(pel=(0,.03,-.200),pr=(15,0,0),sp=(13,0,0),kp=(-14,0,0),tL=(.38,-.16,.98),tR=(-.38,-.16,.98),pL=(1,.8,0),pR=(-1,.8,0),kakiL=(.128,-.01,0,4,8),kakiR=(-.128,.012,0,4,-8),kain=-3,ekor=(-4,-6,-8),ramb=(-9,0))),(1.55,D0)])
def lompat(t): p=_lom(t); p['tapak']=(1,1); return p
# melambai: tangan kanan, siku setinggi di bawah bahu, telapak ke depan
def lambai(t):
    w=ss(0,.45,t)*ss(2.6,2.1,t); d=diam(0); g=np.sin(2*np.pi*(t-.45)/.62)*ss(.40,.7,t)*ss(2.2,1.9,t); ang=np.radians(4+22*g); el=np.array([-.405,-.105,1.215]); ha=el+.262*np.array([-np.sin(ang)*1.0,-.18,np.cos(ang)]); A=np.array(d['tR']); mid=np.array([-.50,-.24,1.14]); tR=(1-w)**2*A+2*w*(1-w)*mid+w*w*ha
    return ganti(d,tR=tuple(tR),pR=tuple(np.array([-.35,1,0])*(1-w)+np.array([-.75,.12,-1])*w),gR=.22*(1-w)+.03*w,nR=tuple(np.array([1,-.15,-.1])*(1-w)+np.array([.10,-1,0])*w),sp=(-1,0,-3*w),kp=(1,-4*w,-4*w+2*g*w),ramb=(1*g,2*g))
TWL=0.
def duduk(t,T_=4.):
    b=S(t,T_); return pose(pel=(0,.10,-.425-.002*b),pr=(-4,0,0),sp=(5-1.0*b,0,0),kp=(0,0,3*S(t,T_,.1)),kakiL=(.150,-.375,0,0,10),kakiR=(-.150,-.375,0,0,-10),lt=(4,-4),tL=(.185,-.390,1.050+.002*b),tR=(-.185,-.390,1.050+.002*b),pL=(.8,.7,-.2),pR=(-.8,.7,-.2),gL=.16,gR=.16,nL=(-.1,0,-1),nR=(.1,0,-1),bh=(.8*b,.8*b),ramb=(1*b,1.2*S(t,T_,.2)))
_bic=antar([(0,D0),(.5,pose(tR=(-.235,-.330,1.170),pR=(-.6,.7,-1),nR=(.75,-.15,.65),gR=.10,kp=(1,0,-5),sp=(0,0,3))),(.95,pose(tR=(-.285,-.345,1.200),pR=(-.6,.7,-1),nR=(.75,-.15,.65),gR=.05,kp=(4,0,-3),sp=(1,0,1))),(1.4,pose(tR=(-.225,-.325,1.150),tL=(.245,-.310,1.140),pR=(-.6,.7,-1),nR=(.75,-.15,.65),pL=(.6,.7,-1),nL=(-.75,-.15,.65),gR=.12,gL=.10,kp=(0,0,5),sp=(0,0,-3))),(1.9,pose(tR=(-.300,-.335,1.180),tL=(.300,-.335,1.180),pR=(-.6,.7,-1),nR=(.75,-.15,.65),pL=(.6,.7,-1),nL=(-.75,-.15,.65),gR=.04,gL=.04,kp=(4,0,2),sp=(1,0,-1))),(2.4,pose(tR=(-.250,-.290,1.120),tL=(.255,-.285,1.115),pR=(-.6,.7,-1),nR=(.75,-.15,.65),pL=(.6,.7,-1),nL=(-.75,-.15,.65),gR=.12,gL=.12,kp=(1,0,-2))),(3.2,D0)])
def bicara(t): return _bic(t)
KLIP={'Diam':(4.,diam),'Jalan':(1.1,jalan),'Lari':(.70,lari),'Lompat':(1.55,lompat),'Lambai':(2.6,lambai),'Duduk':(4.,duduk),'Bicara':(3.2,bicara),'Kuda_kuda':(1.6,kuda),'Pukul':(1.25,pukul),'Tendang':(1.60,tendang),'Hormat':(2.6,hormat)}
