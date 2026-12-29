# bunyi.py - musik gamelan epik, efek suara jurus, dialog, dan campuran akhir "Pertarungan di Candi Purnama". Semua dibuat dari kode.
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/root/.claude/skills/synced/002a909b-b724-486a-a284-c8ea7a66848c_f60586e0-9b7c-44c2-88ef-4c9d9b2536e9/video-3d-cerita/mesin')
import sfx
from sfx import lp,hp,bp,kentung,thunder,tepuk,ramai
from scipy.signal import fftconvolve,lfilter
SR=48000; TOT=140.2; N=int(TOT*SR); R=np.random.default_rng(11); PI=2*np.pi
T0={s['n']:s['t0'] for s in json.load(open('kerja/tl.json'))['shots']}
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
# ---------------------------------------------------------------- MUSIK
M=Jalur()
def pola(t0,b,bar,akar,lapis,tema=None,okt=0):                 # satu bar 4 ketuk
    s=b/4
    if 'g' in lapis:                                         # genderang
        for k,v in ((0,1),(6,.55),(8,.9),(11,.5),(14,.6)): M.tambah(dug(),t0+k*s,.62*v)
        for k,v in ((2,.4),(4,.8),(5,.35),(7,.4),(10,.4),(12,.85),(13,.45),(15,.5)): M.tambah(tak(),t0+k*s,.42*v,-.25)
        for k in range(0,16,2): M.tambah(ceng(),t0+k*s,.30 if k%4 else .46,.35)
    if 't' in lapis:
        for k,v in ((0,1),(3,.5),(8,.8),(12,.6),(14,.7)): M.tambah(taiko(),t0+k*s,.52*v)
    if 'o' in lapis:                                         # senar berderap
        for k in range(16): m=akar+12+(0,7,12,7,0,7,12,15,0,7,12,7,14,12,7,0)[k]; M.tambah(gesek(m,s*1.05,True),t0+k*s,.55 if k%4 else .8,-.35 if k%2 else .35)
        M.tambah(gesek(akar,b*4,False),t0,.75)
    if 'b' in lapis:                                         # bonang berjalin
        sk=[62,63,65,69,70,74]; 
        for k in range(16): M.tambah(bonang(sk[(k*3+bar*2)%6]+12*(k%4==3)),t0+k*s,.30 if k%4 else .42,.55 if k%2 else -.55)
    if 'k' in lapis:
        kord={38:(62,65,69),34:(58,62,65),31:(58,62,67),33:(57,61,64),41:(60,65,69),39:(58,63,67)}[akar]
        for i,m in enumerate(kord): M.tambah(koor(m,b*4+.3),t0,.62,(-.5,0,.5)[i])
    if 'r' in lapis:
        kord={38:(50,57,62),34:(46,53,58),31:(43,50,58),33:(45,52,57),41:(53,57,60),39:(51,55,58)}[akar]
        for i,m in enumerate(kord): M.tambah(tiup(m,b*1.4),t0,.42,(-.3,0,.3)[i]); M.tambah(tiup(m,b*.7),t0+b*2.5,.32,(-.3,0,.3)[i])
TEMA=[[(74,1),(77,.5),(75,.5),(74,1),(69,1)],[(70,1.5),(69,.5),(74,2)],[(74,1),(77,.5),(81,.5),(82,1),(81,1)],[(77,1.5),(75,.5),(74,2)],[(79,1),(82,.5),(81,.5),(79,1),(74,1)],[(75,1.5),(74,.5),(70,2)],[(69,1),(70,.5),(74,.5),(75,1),(77,1)],[(76,2),(73,2)]]
TEMA2=[[(74,1),(77,.5),(75,.5),(74,1),(70,1)],[(72,1.5),(70,.5),(74,2)],[(74,1),(77,.5),(79,.5),(82,1),(81,1)],[(79,1.5),(77,.5),(82,2)]]
def lagu(t0,b,notasi,alat,g,geser=0,pan=0.):
    c=0
    for m,l in notasi:
        d=l*b
        if alat=='saron': M.tambah(saron(m+geser),t0+c*b,g,pan); M.tambah(saron(m+geser-12),t0+c*b,g*.6,-pan)
        elif alat=='tiup': M.tambah(tiup(m+geser,round(d*.96,3),1.4),t0+c*b,g,pan)
        elif alat=='gesek': M.tambah(gesek(m+geser,round(d+.12,3)),t0+c*b,g,pan)
        c+=l
def susun():
    # pembuka: dengung, suling, gong
    M.tambah(kawah(10.6),0,.55); M.tambah(gong(29,9.),.35,.75); M.tambah(gong(34,7.),6.5,.55)
    M.tambah(suling([(0,.8),(69,.9),(70,.45),(69,.45),(65,1.5),(63,.4),(62,1.7)]),.2,.42,-.2); M.tambah(suling([(74,.7),(75,.35),(74,.35),(70,.5),(69,1.6)]),6.6,.36,.2)
    for i,m in enumerate((50,57,62)): M.tambah(gesek(m,6.0),.8,.34,(-.4,0,.4)[i])
    for i,m in enumerate((46,53,58,62)): M.tambah(gesek(m,4.2),6.5,.42,(-.5,-.1,.1,.5)[i])
    for i,m in enumerate((62,65,70)): M.tambah(koor(m,4.1),6.55,.5,(-.5,0,.5)[i])
    for k in range(18): M.tambah(bonang((74,70,69,65,63,62)[k%6]),3.3+k*.4,.13+.006*k,(-1)**k*.5)
    M.tambah(naik(2.0),8.63,.55); [M.tambah(taiko(),9.43+i*.2,.28+.10*i) for i in range(6)]
    # perkenalan regu: 5 bar, satu bar tiap regu
    b=.4; t=T0['s02']
    for r,a in enumerate((38,34,41,31,33)):
        x=t+r*1.6; pola(x,b,r,a,'gtorb'); M.tambah(simbal(),x,.75); M.tambah(gong(29 if r%2==0 else 34,4.),x,.45); [M.tambah(tiup(m,.34),x+k*.4,.34,.2) for k,m in ((0,a+36),(1,a+36),(1.5,a+39 if a in(38,31) else a+40))]; M.tambah(saron(a+36),x,.5)
    # aba-aba: gulungan genderang lalu berhenti
    t=T0['s03']; [M.tambah(tak(),t+i*.075,.12+.02*i,(-1)**i*.3) for i in range(20)]; M.tambah(naik(1.5,3),t,.40); M.tambah(gong(29,5.),t+1.62,.8); M.tambah(simbal(),t+1.62,.8)
    for i in range(6): M.tambah(taiko(),t+1.77+i*.2,.5+.06*i)
    # duel: 26 bar sampai benturan besar
    t=T0['s04']; e=T0['s10']+3.0; b=(e-t)/104
    AK=(38,38,34,34,31,31,33,33)
    for n in range(24):
        L='go'+('b' if n%2==0 or n>=8 else '')+('t' if n>=8 else '')+('r' if n>=4 else '')+('k' if n>=16 else ''); pola(t+n*4*b,b,n,AK[n%8],L); lagu(t+n*4*b,b,TEMA[n%8],'saron',.52 if n<8 else .40,0,.2)
        if n>=8: lagu(t+n*4*b,b,TEMA[n%8],'tiup',.34,-12 if n<16 else 0,-.15)
        if n>=16: lagu(t+n*4*b,b,TEMA[n%8],'gesek',.55,0,.3)
        if n%8==0: M.tambah(gong(29,5.),t+n*4*b,.6); M.tambah(simbal(),t+n*4*b,.6)
    x=t+96*b; M.tambah(naik(8*b,5),x,.95); [M.tambah(taiko(),x+i*b/2*(1 if i<8 else 1),.35+.035*i) for i in range(16)]; [M.tambah(tak(),x+4*b+i*b/4,.12+.03*i) for i in range(16)]
    for i,m in enumerate((57,61,64,69,73)): M.tambah(gesek(m,round(8*b,3)),x,.7,(-.5,-.2,0,.2,.5)[i]); M.tambah(koor(m,round(8*b,3)),x,.45,(.5,.2,0,-.2,-.5)[i])
    # gerhana dan Sang Gulita
    M.tambah(gong(26,8.),e,.95); t=T0['s11']; M.tambah(kawah(9.6),t-.3,1.15); 
    for i,m in enumerate((62,63,69,70)): M.tambah(koor(m-12,8.2,'o'),t+.4,.42,(-.6,-.2,.2,.6)[i])
    for i,m in enumerate((74,75)): M.tambah(gesek(m,7.),t+1.0,.20,(-.4,.4)[i])
    [M.tambah(taiko(),t+2.3+i*.9,.55+.08*i) for i in range(3)]
    def braam(x,g,a=26): [M.tambah(tiup(m,1.7),x,g*k,p) for m,k,p in ((a,1.2,0),(a+7,.7,-.3),(a+12,.9,.3),(a+13,.35,0))]; M.tambah(taiko(),x,g*1.3)
    braam(t+5.0,.55); braam(t+7.3,.95,25); M.tambah(naik(1.5,7),t+T0['s12']-T0['s11']-.0,.75); braam(T0['s12']+1.55,.95); M.tambah(gong(26,8.),T0['s12']+1.55,.9)
    for i,m in enumerate((50,57,62,65)): M.tambah(gesek(m,2.7),T0['s12']+2.1,.34,(-.4,0,.2,.4)[i])
    # kentongan membangunkan semua
    t=T0['s13']; [M.tambah(dug(),t+x,.35) for x in (.18,.54,1.5,2.35)]; M.tambah(gesek(38,3.3),t+.1,.55); M.tambah(gesek(50,2.2),t+1.2,.45)
    t=T0['s14']; M.tambah(gesek(50,3.9),t,.5); M.tambah(gesek(57,3.9),t,.4,-.3); [M.tambah(gesek(m,.8),t+.1+i*.62,.34,.3) for i,m in enumerate((62,63,65,69,70,74))]; [M.tambah(bonang((74,70)[i%2]),t+i*.31,.16) for i in range(12)]; M.tambah(naik(1.2,9),t+2.75,.6)
    # serangan balik: 10 bar
    t=T0['s15']; b=.398; AK2=(38,34,31,33,38,34,41,33,31,34)
    for n in range(10):
        if n==0: [M.tambah(taiko(),t+k*b,.6) for k in (0,1,2)]; M.tambah(gesek(38,1.6),t,.8); continue
        pola(t+n*4*b,b,n,AK2[n],'gtorbk'); lagu(t+n*4*b,b,TEMA[(n-1)%8],'tiup',.42,0,-.1); lagu(t+n*4*b,b,TEMA[(n-1)%8],'saron',.40,0,.25); lagu(t+n*4*b,b,TEMA[(n-1)%8],'gesek',.55,0,.3)
        if n in (1,5,9): M.tambah(gong(29,4.),t+n*4*b,.6); M.tambah(simbal(),t+n*4*b,.7)
    # menguap: musik ikut mengantuk
    t=T0['s18']+2.75; [M.tambah(saron(m,2.2),t+.15+i*.42,.40-.04*i,(-1)**i*.3) for i,m in enumerate((74,70,69,65,63))]
    # lupa nama jurus: petikan lucu
    t=T0['s19']; [M.tambah(bonang(m),t+.2+i*.36,.26,(-1)**i*.4) for i,m in enumerate((62,69,65,69,62,70,65,70,63))]; [M.tambah(dug(90,.3,.4),t+.2+i*.72,.24) for i in range(5)]; M.tambah(saron(74),t+3.7,.3); M.tambah(saron(77),t+3.95,.34)
    # GOTONG ROYONG
    t=T0['s20']; [M.tambah(koor(m,3.5),t+.1,.52,p) for m,p in ((55,-.5),(58,0),(62,.5))]; [M.tambah(koor(m,3.0),t+1.7,.52,p) for m,p in ((67,-.4),(70,.4),(74,0))]; [M.tambah(gesek(m,4.5),t,.55,p) for m,p in ((43,0),(50,-.3),(58,.3),(62,0))]; [M.tambah(bonang((62,65,70,74,77,82)[i%6]),t+.9+i*.1,.12+.007*i,(-1)**i*.6) for i in range(36)]
    [M.tambah(taiko(),t+x,.4+.07*i) for i,x in enumerate((.9,1.7,2.5,2.9,3.3,3.5,3.7,3.9,4.1,4.2,4.3,4.4,4.5))]; M.tambah(naik(2.6,13),t+2.05,1.0)
    x=t+4.65; b=.4; M.tambah(gong(34,8.),x,1.0); M.tambah(simbal(),x,1.0)
    for n,a in enumerate((34,39)):
        y=x+n*1.6 if n==0 else x+1.6; pola(y,b,n,a,'gtork' if n==0 else 'gtork'); lagu(y,b,TEMA2[n*2],'tiup',.55); lagu(y,b,TEMA2[n*2],'saron',.5); lagu(y,b,TEMA2[n*2],'gesek',.7,12)
    y=t+7.25; [M.tambah(koor(m,3.0),y-.05,.62,p) for m,p in ((58,-.5),(62,0),(65,.5),(70,0),(74,.2))]; M.tambah(gong(29,9.),y,1.0); M.tambah(simbal(),y,1.0)
    # damai
    t=T0['s21']; [M.tambah(gesek(m,2.9),t+.6+i*2.5,.34,p) for i,k in enumerate(((46,53,58,62),(51,55,58,63),(53,57,60,65))) for m,p in zip(k,(-.4,0,.2,.5))]
    M.tambah(suling([(74,.7),(77,.35),(75,.35),(74,.7),(70,1.0),(72,.35),(74,1.2),(0,.4),(79,.6),(77,.6),(74,1.2)]),t+.9,.50); [M.tambah(saron((58,65,70,62,63,70,67,63,65,69,72,69)[i%12]+12,1.4),t+.9+i*.55,.15,(-1)**i*.4) for i in range(12)]
    # pesta kemenangan
    t=T0['s22']; b=.4; [M.tambah(tak(),t+.9+i*.1,.10+.02*i) for i in range(12)]; t=t+2.1
    for n,a in enumerate((34,41,31,39,34,41)):
        pola(t+n*1.6,b,n,a,'gtorb'+('k' if n<5 else '')); lagu(t+n*1.6,b,TEMA2[n%4],'saron',.55,0,.2); lagu(t+n*1.6,b,TEMA2[n%4],'tiup',.40,0,-.2); lagu(t+n*1.6,b,TEMA2[n%4],'gesek',.55,0,.3)
        if n%2==0: M.tambah(gong(34,3.),t+n*1.6,.55); M.tambah(simbal(),t+n*1.6,.5)
    x=t+9.6-1.6*0; [M.tambah(tiup(m,.5),x-.0,.5,p) for m,p in ((46,0),(58,-.3),(62,.3),(65,0),(70,.1))]; M.tambah(gong(34,6.),x,.9); M.tambah(simbal(),x,.7); M.tambah(taiko(),x,.9); M.tambah(saron(82),x,.5)
# ---------------------------------------------------------------- EFEK SUARA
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
        f=r.uniform(180,520); l=r.uniform(.7,1.6); s=r.uniform(0,d-l-.1); q=q_(l); u=q/l; z=gergaji(f*(1+.35*np.sin(np.pi*u)),q,18); z=(bp(z,650,1200)+.5*bp(z,1300,2600))*np.sin(np.pi*u)**.7*.16; k=int(s*SR); p=r.uniform(.1,.9); y[k:k+len(z),0]+=z*(1-p); y[k:k+len(z),1]+=z*p
    return (x+y)*np.minimum(1,t/.3)[:,None]*np.clip((d-t)/1.,0,1)[:,None]
def kembang(t,g=.4,pan=0): E.tambah(desir(.5,700,3000),t-.5,g*.4,pan); E.tambah(dentum(.45,1.2),t,g,pan); E.tambah(kerlip(1.0,26),t+.1,g*1.2,pan)
def langkah_(t0,t1,j=.36,g=.10):
    t=t0
    while t<t1:
        for _ in range(3): E.tambah(sfx.langkah(),t+R.uniform(0,.14),g*R.uniform(.5,1),R.uniform(-.7,.7))
        t+=j
def efek():
    J=sfx.jangkrik(18); E.tambah(J if J.ndim==2 else np.stack([J,J],1),0,.45); langkah_(1.0,6.4,.36,.2); E.tambah(kerlip(2.6,30),6.5,.9); E.tambah(perisai(3.),6.5,.30)
    a=T0['s02']; [ (E.tambah(desir(.38,900,6000),a+r*1.6-.16,.55),ledak(a+r*1.6,.35,.34)) for r in range(5)]; E.tambah(kriuk(.3,16),a+4.9,.3)
    a=T0['s03']; E.tambah(sfx.kain(.4,3.),a+.5,.8); E.tambah(peluit(.6),a+1.60,.75); E.tambah(desir(.5),a+1.45,.5); langkah_(a+1.8,a+3.0,.14,.22)
    a=T0['s04']; E.tambah(air(1.9),a+.1,.45,-.4); E.tambah(desir(.5),a+1.6,.5,-.3); E.tambah(air(2.0),a+1.65,1.0,-.2); E.tambah(perisai(2.6),a+2.75,.9,.4); ledak(a+3.46,.8,.7); E.tambah(debur(2.2),a+3.46,1.0); E.tambah(denting(1.4,620),a+3.46,.5,.4)
    a=T0['s05']; E.tambah(desir(1.1,900,8000),a,.8,-.4); E.tambah(dengung_listrik(1.15),a,.7,-.2); E.tambah(sfx.jatuh(),a+1.05,.4); E.tambah(desir(.35,900,7000),a+4.35,.7,-.4); E.tambah(desir(.8,500,3500),a+4.15,.8,.3); ledak(a+4.97,.6,.8); E.tambah(kriuk(.4,18),a+5.0,.35)
    a=T0['s06']; E.tambah(naik(1.6,21),a+.4,.5,-.3); E.tambah(denting(1.2,520),a+1.3,.35,-.3); x=lp(n_(2.05),700)*np.linspace(.1,1,int(2.05*SR))**2*1.6+bp(n_(2.05),500,2600)*np.linspace(0,1,int(2.05*SR))**3*.6; E.tambah(x,a+1.92,.75); [E.tambah(pukul(),a+3.18+i*.05,.5,.4) for i in range(5)]; ledak(a+3.95,1.3,1.15); E.tambah(debur(1.4),a+3.97,.5); [E.tambah(pukul(),a+4.3+R.uniform(0,.9),.16,R.uniform(-.7,.7)) for _ in range(12)]; E.tambah(sfx.ting(),a+4.8,.5)
    a=T0['s07']; E.tambah(sfx.ting(),a+.05,.45); E.tambah(desir(1.5,300,2600),a+1.8,1.0,-.4); E.tambah(desir(1.1,400,3800),a+2.4,.9); E.tambah(kriuk(1.2,120),a+3.25,1.0,.1); ledak(a+3.25,.3,.35); [E.tambah(kriuk(.12,5),a+4.0+i*.27,.4,.2) for i in range(4)]
    a=T0['s08']; E.tambah(desir(.7,400,2400),a+.35,.45); E.tambah(petir(1.4),a+1.72,1.2,-.3); E.tambah(thunder(4.),a+1.74,1.4); E.tambah(dengung_listrik(1.35),a+2.2,.9); E.tambah(perisai(1.1),a+3.5,.7,.3); E.tambah(kerlip(1.6,14),a+3.6,.6,.3); ledak(a+6.6,.8,.9); E.tambah(petir(.9),a+6.6,.7); [E.tambah(denting(.9,340+i*70),a+6.6+i*.045,.25,.4-i*.25) for i in range(5)]
    a=T0['s09']; W=[0,1.55,3.15,5.0,6.5,8.05]; [E.tambah(desir(.3,900,6500),a+w-.15,.5) for w in W[1:]]; E.tambah(desir(.7),a,.6); ledak(a+.72,.8,1.0); [E.tambah(pukul(),a+.95+R.uniform(0,.5),.2,R.uniform(-.6,.6)) for _ in range(7)]
    [E.tambah(kentung(.5,i),a+W[1]+.62+i*.024,.42,R.uniform(-.4,.6)) for i in range(16)]; E.tambah(aum(.6,150),a+W[1]+.05,.35,.4); [E.tambah(sfx.ketuk(),a+W[2]+.32+i*.075,.3,-.5+.06*i) for i in range(12)]; E.tambah(huaam(1.0),a+W[2]+.40,1.0,.3); E.tambah(sfx.jatuh(),a+W[2]+1.5,.7,.4)
    [(E.tambah(desir(.22,1800,8000),a+W[3]+.42+i*.055,.35,(-1)**i*.6),E.tambah(denting(.7,1300+R.uniform(0,900)),a+W[3]+.62+i*.055,.30,R.uniform(-.4,.4))) for i in range(9)]
    E.tambah(sfx.kain(.5,4.),a+W[4]-.1,.6,-.3); E.tambah(perisai(1.),a+W[4]+.3,.6); langkah_(a+W[4],a+W[4]+.85,.16,.2); E.tambah(desir(.4,300,5000),a+W[4]+.72,.8); E.tambah(desir(.4,300,5000),a+W[4]+.95,.8,.6)
    [E.tambah(gong(41,2.5),a+W[5]+x,.75,-.4) for x in (.42,.98)]; E.tambah(aum(1.3,75),a+W[5]+.15,.40,.5)
    a=T0['s10']; langkah_(a,a+.7,.12,.24); [E.tambah(desir(.7,400,3600),a+.6+i*.07,.4,(-1)**i*.6) for i in range(5)]; E.tambah(perisai(2.2),a+.9,.6); ledak(a+3.,1.8,1.35); E.tambah(petir(1.2),a+3.,.8); E.tambah(thunder(4.5),a+3.1,.9)
    a=T0['s11']; [E.tambah(petir(.8),a+2.5+i*.55,.40,(-1)**i*.6) for i in range(5)]; g=lp(n_(4.2),130)*np.sin(np.pi*q_(4.2)/4.2)*3.2; E.tambah(g,a+2.2,1.1); [E.tambah(pukul(),a+2.5+R.uniform(0,2.2),.35,R.uniform(-.7,.7)) for _ in range(16)]; ledak(a+4.6,1.0,.8); E.tambah(aum(1.6),a+3.4,.45); E.tambah(aum(2.6,58),a+7.05,1.35)
    a=T0['s12']; E.tambah(aum(1.2,70),a+.2,.5); E.tambah(desir(.8,200,1800),a+.8,1.0); ledak(a+1.55,2.4,1.6); E.tambah(debur(2.6),a+1.56,.7); [E.tambah(sfx.jatuh(),a+3.1+R.uniform(0,1.1),.45,R.uniform(-.8,.8)) for _ in range(12)]; [E.tambah(pukul(),a+2.6+R.uniform(0,1.4),.2,R.uniform(-.8,.8)) for _ in range(14)]
    a=T0['s13']; [E.tambah(kentung(1.,i),a+h,1.0,.1) for i,h in enumerate((.18,.36,.54,.72,1.5,1.68,2.35,2.53))]; [E.tambah(sfx.kain(.4,3.),a+.7+i*.22,.45,(-1)**i*.6) for i in range(6)]
    a=T0['s14']; E.tambah(sfx.ketuk(),a+1.45,.7); E.tambah(desir(.4),a+1.42,.5); [E.tambah(sfx.ting(.8),a+1.6+i*.32,.32) for i in range(4)]; E.tambah(sfx.ketuk(),a+2.95,.5)
    a=T0['s15']; E.tambah(desir(.7,200,1600),a+.45,1.1); [E.tambah(pukul(),a+.45+i*.06,.45) for i in range(6)]; E.tambah(perisai(3.2),a+.6,1.0); ledak(a+1.12,1.7,1.45); E.tambah(denting(2.,330),a+1.12,.7); g=(lp(n_(3.2),260)*2.2+bp(n_(3.2),900,3500)*.18)*np.minimum(1,q_(3.2)/.2)*np.clip((3.2-q_(3.2))/.4,0,1); E.tambah(g,a+1.2,.7)
    a=T0['s16']; [E.tambah(desir(.4,900,5000),a+.5,.6,p) for p in (-.4,.2)]; [E.tambah(kentung(.5,i),a+.62+i*.02,.36,R.uniform(-.5,.5)) for i in range(24)]; E.tambah(sfx.kain(.5,4.),a+1.2,.5); E.tambah(perisai(.9),a+1.75,.7); langkah_(a+1.5,a+2.4,.11,.26); [E.tambah(desir(.5,600,7000),a+2.75+i*.12,.8,(-1)**i*.5) for i in range(3)]; [ledak(a+3.36+i*.10,.7,.85,(-1)**i*.3) for i in range(3)]; E.tambah(aum(1.1,82),a+3.45,.7)
    a=T0['s17']; [(E.tambah(desir(.35,1600,8000),a+.46+i*.22,.22,-.5),E.tambah(denting(.5,1500+R.uniform(0,900)),a+1.01+i*.22,.13,R.uniform(-.4,.4))) for i in range(16)]; [E.tambah(sfx.ketuk(),a+.62+i*.2,.16,.4) for i in range(16)]; E.tambah(desir(.9,500,3500),a+.82,.6); E.tambah(kriuk(.5,40),a+1.72,.8); [(ledak(a+x,1.0,.95,p),E.tambah(desir(.7,250,1500),a+x-.7,.7,p)) for x,p in ((1.7,-.3),(2.95,0),(4.2,.3))]; E.tambah(aum(1.,80),a+3.1,.45); E.tambah(aum(.8,76),a+4.3,.5)
    a=T0['s18']; E.tambah(air(2.4),a+.35,1.1); E.tambah(debur(2.),a+1.5,.9); E.tambah(petir(1.5),a+1.15,1.1,.4); E.tambah(dengung_listrik(1.35),a+1.3,.9); E.tambah(thunder(3.5),a+1.2,1.0); [E.tambah(gong(41,3.),a+2.75+x,.6,-.4) for x in (.3,1.45)]; E.tambah(huaam(1.6),a+3.0,1.15); E.tambah(huaam(1.7,92,.62),a+3.75,1.3)
    a=T0['s19']; [E.tambah(sfx.kain(.3,2.5),a+.3+i*.55,.35,.3) for i in range(6)]; E.tambah(sfx.ting(),a+3.6,.3)
    a=T0['s20']; [E.tambah(desir(.45,900,6000),a+.95+i*.11,.22,(i%5-2)*.35) for i in range(25)]; E.tambah(perisai(3.8),a+.9,.7); E.tambah(kerlip(3.2,60),a+1.0,.7); E.tambah(naik(1.6,33),a+3.05,.55); ledak(a+4.65,1.4,1.2); E.tambah(sinar(3.0),a+4.65,1.0); E.tambah(aum(2.4,66),a+4.9,.6); [E.tambah(petir(.5),a+5.7+i*.3,.25,(-1)**i*.5) for i in range(5)]; ledak(a+7.25,3.0,1.5); E.tambah(kerlip(2.2,70),a+7.4,.9)
    a=T0['s21']; B=sfx.burung(14); E.tambah(B if B.ndim==2 else np.stack([B,B],1),a+.6,1.6); langkah_(a+1.0,a+3.4,.5,.12); E.tambah(kerlip(1.,18),a+7.45,.8); E.tambah(sfx.ting(),a+7.5,.6)
    a=T0['s22']; E.tambah(sfx.kain(.4,3.),a+.3,.6); E.tambah(peluit(.35),a+1.05+1.45,.0); E.tambah(sorak(6.4),a+2.05,.75); E.tambah(tepuk(5.6),a+2.2,.55); [E.tambah(desir(.3,900,5000),a+1.45+i*.45,.4,(-1)**i*.7) for i in range(6)]; [kembang(a+1.6+i*.42,.32,((i-3)*.25)) for i in range(7)]; [kembang(T0['end']+.3+i*.55,.22,(-1)**i*.5) for i in range(6)]
# ---------------------------------------------------------------- dialog dan campuran
def dialog():
    D=Jalur(); K=[]
    for s in json.load(open('kerja/tl.json'))['shots']:
        for k,o in s['lines']:
            x,_=sf.read(f'kerja/suara/d_{k}.wav'); t=s['t0']+o; aktif=x[np.abs(x)>.02*np.abs(x).max()]; x=x*(.105/np.sqrt((aktif**2).mean())); x=np.tanh(x*1.5)/1.5; g=1.0
            if k in('a1','a2'): x=x*1.05
            K.append((t,t+len(x)/SR,k))
            if k=='q0':
                D.tambah(x,t,1.05)
                for i,z in enumerate(('z1','z2','z3','z4','z5','z6')): y,_=sf.read(f'kerja/suara/d_{z}.wav'); y=y*(.105/np.sqrt((y[np.abs(y)>.02]**2).mean())); [D.tambah(y,t+R.uniform(-.02,.05)+j*.018,.30,p) for j,p in enumerate((-.7+.28*i,.7-.28*i))]
            else: D.tambah(x,t,g)
    b=D.b; w=gema(b,2.0,.16,4200,3); a=int(T0['s20']*SR); z=int((T0['s20']+7)*SR); w2=gema(b[a:z],2.8,.40,5000,4); w[a:z]=w2; return w,K
def loud(x):
    import pyloudnorm
    return pyloudnorm.Meter(SR).integrated_loudness(x)
if __name__=='__main__':
    import time; t0=time.time(); susun(); print('musik',round(time.time()-t0),flush=True); efek(); print('efek',round(time.time()-t0),flush=True)
    D,K=dialog(); m=gema(M.b,2.6,.26,6500,1); e=gema(E.b,2.2,.18,6000,2); t=np.arange(len(m))/SR
    duk=np.ones(len(t)); duk_e=np.ones(len(t))
    for a,b,k in K:
        lv=.30 if k not in('q0',) else .62; le=.42 if k!='q0' else .7; w=np.clip(np.minimum((t-a+.16)/.16,(b+.28-t)/.28),0,1); w=w*w*(3-2*w); duk=np.minimum(duk,1-(1-lv)*w); duk_e=np.minimum(duk_e,1-(1-le)*w)
    # jeda lucu: musik mundur sesaat setelah "Yah... remuk", saat hening gerhana, dan ketika semua menguap
    for a,b,l in ((T0['s07']+3.25,T0['s08']+.1,.22),(T0['s09']+3.55,T0['s09']+4.9,.40),(T0['s18']+2.75,T0['s19'],.75)): w=np.clip(np.minimum((t-a)/.12,(b-t)/.15),0,1); duk=np.minimum(duk,1-(1-l)*w)
    np.save('/tmp/m.npy',m[:N]); np.save('/tmp/e.npy',e[:N])
    m=np.stack([hp(m[:,c],40)+.35*bp(m[:,c],1400,5200) for c in(0,1)],1)*duk[:,None]; e=np.stack([hp(e[:,c],36) for c in(0,1)],1)*duk_e[:,None]
    gm,ge,gd=[float(x) for x in (sys.argv[1:4] or (.50,.62,1.25))]
    # setiap dialog minimal 8 dB di atas musik dan efek (sorakan bersama 4,5 dB)
    for a,b,k in K:
        i,j=int(a*SR),int(b*SR); r=lambda y: 20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-9); kur=dict(q0=6.5,k1=11.,g1=11.,f1=11.,d1=10.,o1=10.,p2=22.,h1=10.).get(k,8.)-(r(D*gd)-r(m*gm+e*ge))
        if kur>0: w=np.clip(np.minimum((t-a+.14)/.14,(b+.22-t)/.22),0,1); w=w*w*(3-2*w); f=1-(1-10**(-kur/20))*w; m*=f[:,None]; e*=f[:,None]
    x=(m*gm+e*ge+D*gd)[:N]
    # kompresi halus lalu pembatas
    env=np.sqrt(np.maximum(lp((x**2).mean(1),6),0)+1e-9); g=np.minimum(1,(.20/np.maximum(env,1e-4))**.42); x=x*g[:,None]; L=loud(x); x=x*10**((-15.0-L)/20); pk=np.abs(x).max(1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    pk=maximum_filter1d(pk,int(.006*SR)); g=np.minimum(1,.89/np.maximum(pk,1e-6)); g=uniform_filter1d(g,int(.004*SR)); x=np.clip(x*g[:,None],-.94,.94); f=np.ones(N); k=int(1.6*SR); f[-k:]=np.linspace(1,0,k)**1.4; x=x*f[:,None]
    sf.write('kerja/campur.wav',x.astype(np.float32),SR,subtype='PCM_16'); sf.write('kerja/dialog.wav',(D*gd)[:N].astype(np.float32),SR); print('loudness',round(loud(x),1),'puncak',round(float(np.abs(x).max()),2),round(time.time()-t0),flush=True)
    for a,b,k in K:
        i,j=int(a*SR),int(b*SR); r=lambda y: 20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-9); print(k,'dialog di atas musik+efek',round(r(D[:N]*gd)-r((m*gm+e*ge)[:N]),1),'dB')
