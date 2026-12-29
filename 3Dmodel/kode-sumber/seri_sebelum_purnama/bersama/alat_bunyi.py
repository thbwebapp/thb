# alat_bunyi.py - alat musik gamelan, efek suara, dan campuran untuk seri "Sebelum Purnama". Dipakai semua episode; dijalankan dari folder episode.
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/root/.claude/skills/synced/002a909b-b724-486a-a284-c8ea7a66848c_f60586e0-9b7c-44c2-88ef-4c9d9b2536e9/video-3d-cerita/mesin')
import sfx
from sfx import lp,hp,bp,kentung,thunder,tepuk,ramai
from scipy.signal import fftconvolve,lfilter
SR=48000; _TL=json.load(open('kerja/tl.json')); TOT=round(_TL['total'],3); N=int(TOT*SR); R=np.random.default_rng(11); PI=2*np.pi
T0={s['n']:s['t0'] for s in _TL['shots']}
q_=lambda d: np.arange(int(d*SR))/SR
hz=lambda m: 440*2**((m-69)/12)
class Jalur:
    def __init__(s): s.b=np.zeros((N+SR*8,2),np.float32)
    def tambah(s,x,t,g=1.,pan=0.):
        i=int(round(t*SR)); x=np.asarray(x,np.float32)
        if i<0: x=x[-i:]; i=0
        if x.ndim==1: a=(pan+1)*np.pi/4; x=np.stack([x*np.cos(a)*1.414,x*np.sin(a)*1.414],1)
        m=min(len(x),len(s.b)-i)
        if m>0: s.b[i:i+m]+=x[:m]*g
def gema(x,s=2.4,m=.3,terang=5500,seed=0,pre=.018):
    r=np.random.default_rng(seed); n=int(s*SR); ir=lp(r.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR/(s/5.2))[:,None],terang); ir=hp(ir,140); ir/=np.sqrt((ir**2).sum(0)); p=int(pre*SR); w=np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in (0,1)],1); w=np.concatenate([np.zeros((p,2)),w[:-p]]); return x*(1-m*.4)+w*m
# ---------------------------------------------------------------- alat musik
MEMO={}
def simpan(f):
    def g(*a):
        k=(f.__name__,)+a
        if k not in MEMO: MEMO[k]=f(*a)
        return MEMO[k]
    return g
@simpan
def saron(m,d=1.6,keras=1.):                                 # bilah logam gamelan
    t=q_(d); f=hz(m); x=sum(a*np.sin(PI*f*k*t+p)*np.exp(-t/z) for k,a,z,p in ((1,1,.55,0),(1.004,.55,.60,1),(2.76,.42*keras,.22,2),(5.40,.22*keras,.09,.4),(8.93,.10*keras,.04,1.4))); return (x+bp(R.normal(0,1,len(t)),2500,9000)*np.exp(-t/.004)*.35)*np.minimum(1,t/.001)*np.clip((d-t)/.1,0,1)*.32
@simpan
def bonang(m,d=.9):
    t=q_(d); f=hz(m); x=sum(a*np.sin(PI*f*k*t*(1+.004*np.exp(-t/.03)))*np.exp(-t/z) for k,a,z in ((1,1,.26),(1.52,.45,.13),(2.62,.35,.09),(3.9,.2,.05))); return x*np.minimum(1,t/.0015)*np.clip((d-t)/.1,0,1)*.32
@simpan
def gong(m=29,d=7.):
    t=q_(d); f=hz(m); x=sum(a*np.sin(PI*f*k*t+p+(.35*np.sin(PI*2.1*t) if k<1.2 else 0))*np.exp(-t/z) for k,a,z,p in ((1,1,2.6,0),(1.012,.7,2.8,1),(1.49,.32,1.7,2),(2.02,.45,1.3,.3),(2.73,.22,.8,1),(3.6,.16,.5,2),(5.2,.09,.3,0))); return (x+lp(R.normal(0,1,len(t)),900)*np.exp(-t/.05)*.8)*np.minimum(1,t/.004)*np.clip((d-t)/1.,0,1)*.42
@simpan
def dug(f=62,d=.55,k=1.):
    t=q_(d); p=PI*np.cumsum(f*(1+1.7*np.exp(-t/.018)))/SR; return (np.sin(p)*np.exp(-t/.17)+lp(R.normal(0,1,len(t)),1400)*np.exp(-t/.016)*1.0*k)*np.minimum(1,t/.0008)*.75
@simpan
def tak(d=.22,f=420):
    t=q_(d); return (np.sin(PI*f*t*(1+.25*np.exp(-t/.01)))*np.exp(-t/.035)+bp(R.normal(0,1,len(t)),1200,6500)*np.exp(-t/.022)*1.2)*np.minimum(1,t/.0006)*.42
@simpan
def taiko(d=1.5):
    t=q_(d); p=PI*np.cumsum(46*(1+1.1*np.exp(-t/.03)))/SR; return (np.sin(p)*np.exp(-t/.36)+.5*np.sin(p*1.58)*np.exp(-t/.16)+lp(R.normal(0,1,len(t)),700)*np.exp(-t/.03)*1.8)*np.minimum(1,t/.001)*.85
@simpan
def ceng(d=.35,z=.055):
    t=q_(d); return hp(R.normal(0,1,len(t)),5200)*np.exp(-t/z)*np.minimum(1,t/.0008)*.30
@simpan
def simbal(d=3.):
    t=q_(d); return np.stack([hp(R.normal(0,1,len(t)),3800)*np.exp(-t/.75)*np.minimum(1,t/.002)*.26 for _ in (0,1)],1)
def gergaji(f,t,n=14): p=PI*np.cumsum(np.broadcast_to(f,t.shape))/SR; return sum(np.sin(k*p)/k for k in range(1,n))
@simpan
def gesek(m,d,pendek=False):                                  # senar: beberapa gergaji sedikit sumbang
    t=q_(d); f=hz(m); x=sum(gergaji(f*(1+c)*(1+.004*np.sin(PI*5.4*t+i)),t,12) for i,c in enumerate((-.005,.0,.006))); x=lp(x,min(9000,f*7+900)); e=np.minimum(1,t/(.012 if pendek else .16))*np.clip((d-t)/(.05 if pendek else .22),0,1); return x*e*(np.exp(-t/.16) if pendek else 1)*.13
@simpan
def tiup(m,d,k=1.):                                           # terompet dan trombon
    t=q_(d); f0=hz(m); f=f0*(1-.02*np.exp(-t/.03)); a=gergaji(f*(1+.003*np.sin(PI*5.2*t)*np.clip(t-.25,0,1)*3),t,22); b=gergaji(f*1.004,t,22); e=np.minimum(1,t/.045)*np.clip((d-t)/.10,0,1); x=a+b; L=lp(x,min(3200*k,f0*5)); H=lp(x,min(12000,f0*14)); z=np.exp(-t/.18); return (L+(H-L)*z*.9)*e*.15
@simpan
def koor(m,d,v='a'):                                          # paduan suara "aa"
    t=q_(d); f=hz(m); x=0
    for i in range(6):
        r=np.random.default_rng(m*7+i); x=x+gergaji(f*(1+r.normal(0,.006))*(1+.007*np.sin(PI*r.uniform(4.6,6)*t+r.uniform(0,6))),t,26)
    F=((730,1.),(1090,.6),(2440,.22),(3400,.10)) if v=='a' else ((400,1.),(760,.6),(2400,.08)); y=sum(g*bp(x,c*.86,c*1.16) for c,g in F); e=np.minimum(1,t/.28)*np.clip((d-t)/.35,0,1); return y*e*.16
def suling(notes,g=1.):                                       # [(midi,detik)] legato
    d=sum(n[1] for n in notes)+.3; t=q_(d); f=np.zeros(len(t)); a=np.zeros(len(t)); c=0
    for m,l in notes:
        i,j=int(c*SR),int((c+l)*SR); 
        if m: f[i:j]=hz(m); a[i:j]=1; a[i:i+int(.05*SR)]*=np.linspace(.35,1,int(.05*SR))
        else: f[i:j]=f[max(0,i-1)]
        c+=l
    f[f==0]=f[f>0][-1]; k=int(.035*SR); f=np.convolve(np.pad(f,(k,k),'edge'),np.ones(k)/k,'same')[k:-k]; a=lp(a,18); s=np.clip(lp(np.ones(len(t)),2),0,1); p=PI*np.cumsum(f*(1+.008*np.sin(PI*5.1*t)))/SR; x=np.sin(p)+.28*np.sin(2*p)+.10*np.sin(3*p)+bp(R.normal(0,1,len(t)),1800,6000)*.22; return x*a*s*.22*g
def kawah(d):                                                 # dengung gelap
    t=q_(d); x=sum(gergaji(hz(26)*(1+c),t,9) for c in (-.006,0,.008)); return lp(x,240)*np.minimum(1,t/1.2)*np.clip((d-t)/1.2,0,1)*.20
def naik(d,seed=1):                                           # desir makin tinggi menjelang hentakan
    t=q_(d); u=t/d; r=np.random.default_rng(seed); x=r.normal(0,1,len(t)); y=lp(x,900)*(1-u)+bp(x,900,4200)*u+hp(x,4500)*u**3*.8; f=180*2**(3*u); return (y*.42+np.sin(PI*np.cumsum(f)/SR)*.10*u)*u**2.2
M=Jalur()
E=Jalur(); n_=lambda d: R.normal(0,1,int(d*SR))
def desir(d=.6,a=500,z=4500,g=1.): t=q_(d); u=t/d; x=n_(d); return (bp(x,a,a*2.6)*(1-u)+bp(x,z*.45,z)*u)*np.sin(np.pi*u)**1.6*.9*g
def dentum(s=1.,d=2.6): t=q_(d); p=PI*np.cumsum(38+70*np.exp(-t/.07))/SR; x=n_(d); y=np.sin(p)*np.exp(-t/(.55*s))*1.2+lp(x,2600)*np.exp(-t/(.10*s))*1.5+lp(x,420)*np.exp(-t/(.55*s))*2.2+bp(x,500,3500)*np.exp(-t/(.35*s))*.25; return np.tanh(y*1.3)*np.minimum(1,t/.001)*.8
def petir(d=1.6): t=q_(d); r=np.interp(t,np.arange(0,d+.02,.012),R.uniform(0,1,int(d/.012)+3)[:len(np.arange(0,d+.02,.012))]**3); x=n_(d); return (hp(x,1800)*r*1.1+bp(x,300,2200)*r*.9)*np.exp(-t/(d*.45))*np.minimum(1,t/.002)*.9+lp(n_(d),160)*np.exp(-t/.6)*1.6
def dengung_listrik(d): t=q_(d); x=gergaji(np.full(len(t),98.),t,30)*(.5+.5*np.sign(np.sin(PI*31*t+3*np.sin(PI*7*t)))); return (hp(x,700)*.25+hp(n_(d),3000)*(R.uniform(0,1,len(t))>.985)*2.0)*np.minimum(1,t/.05)*np.clip((d-t)/.1,0,1)*.6
def air(d=2.): t=q_(d); u=t/d; x=n_(d); return (lp(x,500)*1.6*np.sin(np.pi*u)+bp(x,600,3800)*np.sin(np.pi*np.minimum(1,u*1.15))**2*.8+hp(x,3500)*u**2*.35*np.clip((1-u)*6,0,1))*.8
def debur(d=2.2): t=q_(d); x=n_(d); return (bp(x,350,6500)*np.exp(-t/.42)*1.2+lp(x,300)*np.exp(-t/.3)*1.8)*np.minimum(1,t/.01)*.8
def perisai(d=1.6): t=q_(d); return sum(a*np.sin(PI*f*t+1.5*np.sin(PI*3*t))*np.exp(-t/(d*.5)) for f,a in ((220,.6),(330,.5),(554,.35),(880,.25),(1318,.15)))*np.minimum(1,t/.06)*np.clip((d-t)/.2,0,1)*.35
def denting(d=1.4,f=900): t=q_(d); return sum(a*np.sin(PI*f*k*t)*np.exp(-t/z) for k,a,z in ((1,1,.5),(2.76,.6,.25),(5.4,.4,.12),(8.9,.3,.06)))*np.minimum(1,t/.001)*.4
def kerlip(d=1.2,n=16,lo=1500,hi=5200):
    y=np.zeros(int((d+.6)*SR))
    for i in range(n): x=(lambda t,f: np.sin(PI*f*t)*np.exp(-t/.12))(q_(.5),R.uniform(lo,hi)); k=int(R.uniform(0,d)*SR); y[k:k+len(x)]+=x*R.uniform(.05,.16)
    return y
def kriuk(d=1.1,n=90):
    y=np.zeros(int((d+.1)*SR))
    for i in range(n): m=int(R.uniform(.004,.016)*SR); x=bp(R.normal(0,1,m+400),1500,9000)[400:]*np.exp(-np.arange(m)/(m*.35)); k=int((R.uniform(0,1)**1.8)*d*SR); y[k:k+m]+=x*R.uniform(.3,1.3)
    return y*1.2
def aum(d=2.2,f0=62):                                         # raungan raksasa
    t=q_(d); e=np.minimum(1,t/.22)*np.clip((d-t)/.7,0,1); f=f0*(1+.35*np.sin(np.pi*np.minimum(1,t/d*1.2))+.03*np.sin(PI*9*t)); x=gergaji(f,t,40)+.8*gergaji(f*1.49,t,30)+lp(n_(d),1800)*1.6; x*=1+.6*np.sin(PI*27*t+2*np.sin(PI*5*t)); y=bp(x,120,420)*1.4+bp(x,520,980)*1.0+bp(x,1500,2600)*.35; return np.tanh(y*.9)*e*.95
def huaam(d=1.7,f0=210,k=1.):                                 # menguap
    t=q_(d); u=t/d; f=f0*(1+.42*np.sin(np.pi*np.minimum(1,u*1.35))-.32*u); x=gergaji(f*(1+.01*np.sin(PI*5*t)),t,30)+n_(d)*.25; a=np.clip(u*5,0,1); y=bp(x,560*k,900*k)*(1-u*.4)+bp(x,950*k,1350*k)*(1-u)*.8+bp(x,2300*k,3000*k)*.12+bp(x,250*k,420*k)*u*1.2; return y*a*np.clip((1-u)*4,0,1)*.42
def peluit(d=.55): t=q_(d); return (np.sin(PI*(2350+60*np.sign(np.sin(PI*28*t)))*t)+.4*np.sin(PI*2*2350*t)+bp(n_(d),2000,5000)*.25)*np.minimum(1,t/.01)*np.clip((d-t)/.04,0,1)*(.7+.3*np.sin(PI*28*t))*.33
def pukul(): t=q_(.35); return (np.sin(PI*np.cumsum(60+130*np.exp(-t/.02))/SR)*np.exp(-t/.08)+bp(n_(.35),500,3500)*np.exp(-t/.025))*.9
def sinar(d): t=q_(d); x=gergaji(np.full(len(t),73.4),t,30)+gergaji(np.full(len(t),110.3),t,26)+gergaji(np.full(len(t),146.6),t,20); y=bp(x,180,2600)*.5+bp(n_(d),900,6000)*.55*(1+.4*np.sin(PI*17*t))+lp(n_(d),150)*1.6; return np.tanh(y*.8)*np.minimum(1,t/.03)*np.clip((d-t)/.35,0,1)*.62
def ledak(t,s=1.,g=1.,pan=0.): E.tambah(dentum(s),t,g,pan)
def sorak(d=4.2):
    x=ramai(d,17)*3.2; t=q_(d)[:len(x)]; r=np.random.default_rng(5); y=np.zeros((len(t),2))
    for i in range(16):
        f=r.uniform(180,520); l=min(r.uniform(.7,1.6),max(.3,d-.25)); s=r.uniform(0,max(.02,d-l-.1)); q=q_(l); u=q/l; z=gergaji(f*(1+.35*np.sin(np.pi*u)),q,18); z=(bp(z,650,1200)+.5*bp(z,1300,2600))*np.sin(np.pi*u)**.7*.16; k=int(s*SR); p=r.uniform(.1,.9); z=z[:max(0,len(y)-k)]; y[k:k+len(z),0]+=z*(1-p); y[k:k+len(z),1]+=z*p
    return (x+y)*np.minimum(1,t/.3)[:,None]*np.clip((d-t)/1.,0,1)[:,None]
def kembang(t,g=.4,pan=0): E.tambah(desir(.5,700,3000),t-.5,g*.4,pan); E.tambah(dentum(.45,1.2),t,g,pan); E.tambah(kerlip(1.0,26),t+.1,g*1.2,pan)
def langkah_(t0,t1,j=.36,g=.10):
    t=t0
    while t<t1:
        for _ in range(3): E.tambah(sfx.langkah(),t+R.uniform(0,.14),g*R.uniform(.5,1),R.uniform(-.7,.7))
        t+=j

def nada(notasi,t0,b,alat='saron',g=.4,pan=0.,geser=0):       # [(midi|0,ketuk)]
    c=0
    for m,l in notasi:
        if m:
            d=l*b
            if alat=='saron': M.tambah(saron(m+geser,2.0),t0+c*b,g,pan)
            elif alat=='bonang': M.tambah(bonang(m+geser),t0+c*b,g,pan)
            elif alat=='kotak': t=q_(1.8); f=hz(m+geser); M.tambah((np.sin(PI*f*t)*np.exp(-t/.5)+.35*np.sin(PI*f*3.01*t)*np.exp(-t/.16)+.12*np.sin(PI*f*6.2*t)*np.exp(-t/.05))*np.minimum(1,t/.001)*.34,t0+c*b,g,pan)
            elif alat=='tiup': M.tambah(tiup(m+geser,round(d*.96,3),1.2),t0+c*b,g,pan)
            else: M.tambah(gesek(m+geser,round(d+.14,3)),t0+c*b,g,pan)
        c+=l
def akord(ms,t0,d,g=.35,alat='gesek'):
    for i,m in enumerate(ms): p=(i/(max(1,len(ms)-1))-.5)*1.1; M.tambah(koor(m,round(d,3),'o') if alat=='koor' else koor(m,round(d,3)) if alat=='koora' else gesek(m,round(d,3)),t0,g,p)
def glup(f=420,d=.42): t=q_(d); u=t/d; p=PI*np.cumsum(f*(1-.72*u)+90*np.sin(PI*9*t))/SR; return (np.sin(p)*np.sin(np.pi*u)**.6*.7+bp(n_(d),300,1400)*u**2*np.clip((1-u)*9,0,1)*.8)*.6
def isak(f=640,d=.42):                                        # isak kecil
    t=q_(d); u=t/d; g=f*(1.12-.30*u+.05*np.sin(PI*7*t)); x=gergaji(g,t,9); return (bp(x,500,2600)*np.sin(np.pi*np.minimum(1,u*1.6))**1.5*(u<.63)*.32+hp(n_(d),2500)*np.exp(-((u-.8)/.09)**2)*.10)
def geram(d=1.2,f=70): t=q_(d); x=gergaji(f*(1+.1*np.sin(PI*3*t)),t,20); return bp(x,60,900)*np.sin(np.pi*t/d)*(.6+.4*np.sin(PI*24*t))*.5
def semburan(d=3.): t=q_(d); x=n_(d); return (bp(x,300,5200)*.7+lp(x,260)*1.4)*np.minimum(1,t/.12)*np.clip((d-t)/.6,0,1)*.6
def sedot(d=.5): t=q_(d); u=t/d; x=n_(d); return (bp(x,500,2600)*(1-u)+bp(x,250,900)*u)*u**1.6*np.clip((1-u)*14,0,1)*1.0
def kobar(d=.8): t=q_(d); x=n_(d); return (lp(x,900)*1.3+bp(x,1500,6000)*.35)*np.minimum(1,t/.05)*np.exp(-t/(d*.35))*.7
def kaca(n=4,d=1.3):
    y=np.zeros(int((d+1)*SR)); tt=0; g=.8
    for i in range(n): z=denting(.9,R.uniform(1900,2700)); k=int(tt*SR); y[k:k+len(z)]+=z*g; tt+=.30*.72**i+.04; g*=.68
    return y
def detak_1(): t=q_(.5); f=lambda s: np.where(t>=s,np.sin(PI*np.cumsum(46+40*np.exp(-np.maximum(t-s,0)/.03))/SR)*np.exp(-np.maximum(t-s,0)/.09),0); return (f(0)+.7*f(.17))*.8
def derit(d=.7): t=q_(d); f=300+160*np.sin(PI*1.1*t)+25*np.sin(PI*23*t); return bp(gergaji(f,t,18),700,2600)*np.sin(np.pi*t/d)*.10
def gong_sumbang(d=5.): t=q_(d); x=gong(38,7.)[:len(t)]*.8+gong(39,7.)[:len(t)]*.7; w=1+.018*np.sin(PI*3.1*t); y=np.interp(np.cumsum(w)/SR,t,x); return y+bp(n_(d),900,2600)*np.exp(-t/.35)*.10*np.sign(np.sin(PI*61*t))
def titik_langkah(t0,t1,j=.5,g=.16,pan=0.):
    t=t0
    while t<t1: E.tambah(sfx.langkah(),t,g*R.uniform(.7,1),pan); t+=j
# ---------------------------------------------------------------- dialog dan campuran
GEMA={}
def dialog():
    D=Jalur(); K=[]
    for s in json.load(open('kerja/tl.json'))['shots']:
        for k,o in s['lines']:
            x,_=sf.read(f'kerja/suara/d_{k}.wav'); t=s['t0']+o; aktif=x[np.abs(x)>.02*np.abs(x).max()]; x=x*(.105/np.sqrt((aktif**2).mean())); x=np.tanh(x*1.5)/1.5; g=1.0
            if s['n'] in GEMA: x=x*1.0
            K.append((t,t+len(x)/SR,k))
            D.tambah(x,t,g)
    b=D.b; w=gema(b,1.4,.09,4200,3)
    for n,(sc,mx) in GEMA.items():
        q=next(s for s in _TL['shots'] if s['n']==n); a=int(q['t0']*SR); z=int((q['t0']+q['dur']+.6)*SR); w[a:z]=gema(b[a:z],sc,mx,4600,4)
    return w,K

def loud(x):
    import pyloudnorm; return pyloudnorm.Meter(SR).integrated_loudness(x)
def campur(gm=.50,ge=.62,gd=1.25,marjin=None,kecil=(),hening=(),lufs=-15.5):
    """kecil: [(a,b,tingkat)] musik dikecilkan; hening: sama untuk efek"""
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    marjin=marjin or {}; D,K=dialog(); m=gema(M.b,2.6,.26,6500,1); e=gema(E.b,2.0,.16,6000,2); t=np.arange(len(m))/SR; duk=np.ones(len(t)); de=np.ones(len(t))
    for a,b,k in K: w=np.clip(np.minimum((t-a+.18)/.18,(b+.32-t)/.32),0,1); w=w*w*(3-2*w); duk=np.minimum(duk,1-.58*w); de=np.minimum(de,1-.45*w)
    for L,arr in ((kecil,'m'),(hening,'e')):
        for a,b,l in L:
            w=np.clip(np.minimum((t-a)/.15,(b-t)/.2),0,1)
            if arr=='m': duk=np.minimum(duk,1-(1-l)*w)
            else: de=np.minimum(de,1-(1-l)*w)
    m=np.stack([hp(m[:,c],40)+.30*bp(m[:,c],1400,5200) for c in(0,1)],1)*duk[:,None]; e=np.stack([hp(e[:,c],36) for c in(0,1)],1)*de[:,None]
    for a,b,k in K:
        i,j=int(a*SR),int(b*SR); r=lambda y: 20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-9); kur=marjin.get(k,10.)-(r(D*gd)-r(m*gm+e*ge))
        if kur>0: w=np.clip(np.minimum((t-a+.14)/.14,(b+.22-t)/.22),0,1); w=w*w*(3-2*w); f=1-(1-10**(-kur/20))*w; m*=f[:,None]; e*=f[:,None]
    x=(m*gm+e*ge+D*gd)[:N]; env=np.sqrt(np.maximum(lp((x**2).mean(1),6),0)+1e-9); g=np.minimum(1,(.16/np.maximum(env,1e-4))**.40); x=x*g[:,None]; L=loud(x); x=x*10**((lufs-L)/20); pk=maximum_filter1d(np.abs(x).max(1),int(.006*SR)); g=uniform_filter1d(np.minimum(1,.89/np.maximum(pk,1e-6)),int(.004*SR)); x=np.clip(x*g[:,None],-.94,.94); f=np.ones(N); k=int(1.0*SR); f[-k:]=np.linspace(1,0,k)**1.3; x=x*f[:,None]
    print('  '.join(f"{q['n']} m{20*np.log10(np.sqrt((m[int(q['t0']*SR):int((q['t0']+q['dur'])*SR)]**2).mean())*gm+1e-9):.0f} e{20*np.log10(np.sqrt((e[int(q['t0']*SR):int((q['t0']+q['dur'])*SR)]**2).mean())*ge+1e-9):.0f}" for q in _TL['shots']))
    assert not np.isnan(x).any(); sf.write('kerja/campur.wav',x.astype(np.float32),SR,subtype='PCM_16'); print('lama',round(len(x)/SR,2),'loudness',round(loud(x),1),'puncak',round(float(np.abs(x).max()),2),flush=True)
    for a,b,k in K: i,j=int(a*SR),int(b*SR); r=lambda y: 20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-9); print(k,round(r(D[:N]*gd)-r((m*gm+e*ge)[:N]),1),end=' ')
    print()

def detak(d=None):
    """detak jantung; d = lama (detik), berulang tiap 0,8 detik"""
    x=np.asarray(detak_1())
    if not d: return x
    n=max(1,int(np.ceil(d/.8))); y=np.zeros((int((n-1)*.8*SR)+len(x),)+x.shape[1:])
    for i in range(n): k=int(i*.8*SR); y[k:k+len(x)]+=x
    return y
