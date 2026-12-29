# musik.py - musik per suasana dan bunyi dari catatan shot (kerja/catat.json). Tiap episode cukup menulis TEMA (motif 8 ketuk, setengah nada dari dasar) dan DASAR di cerita.py
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.getcwd())
import alat_bunyi as A; from alat_bunyi import *; import cerita
C=json.load(open('kerja/catat.json')); TEMA=getattr(cerita,'TEMA',[(12,1),(16,.5),(19,1.5),(16,1),(14,1),(12,1),(7,2)]); K0=getattr(cerita,'DASAR',46)
MIN={4:3,9:8,16:15,21:20,28:27,-3:-4,-8:-9}; minor=lambda L: [(MIN.get(m,m),l) for m,l in L]
AK=dict(I=(0,7,12,16),IV=(5,12,17,21),V=(7,14,19,23),vi=(9,16,21,24),ii=(2,9,14,17),i=(0,7,12,15),iv=(5,12,17,20),bVI=(8,15,20,24),bVII=(10,17,22,26),bIII=(3,10,15,19),v=(7,14,19,22),sus=(0,7,12,17))
def bagi(d,b): n=max(1,round(d/(4*b))); return n,d/(4*n)                 # jumlah birama dan panjang ketuk supaya pas dengan lamanya
def akd(nm,t,d,g,k,alat='gesek',okt=0): akord([k+okt+x for x in AK[nm]],t,d,g,alat)
def motif(t,b,alat,g,k,pan=0.,L=None,geser=0): nada([(k+m if m is not None else 0,l) for m,l in (L or TEMA)],t,b,alat,g,pan,geser)
def s_malam(t,d,k,g):
    akd('sus',t+.3,d-.2,.26*g,k); M.tambah(gong(34,8.),t+.1,.42*g); L=minor(TEMA) if d<7 else TEMA; b=min(.62,(d-.6)/8.5); M.tambah(suling([(0,.35)]+[(k+12+m,l*b) for m,l in L]),t+.2,.34*g,-.2); [M.tambah(bonang(k+24+(0,7,12,7)[i%4]),t+.4+i*b,.10*g,(-1)**i*.5) for i in range(int((d-.6)/b))]
def s_tenang(t,d,k,g):
    n,b=bagi(d,.58); P=('I','vi','IV','V')
    for i in range(n): akd(P[i%4] if i<n-1 or n==1 else 'I',t+i*4*b,4*b+.3,.22*g,k)
    [M.tambah(bonang(k+12+(0,7,4,7,12,7,4,7)[i%8]),t+i*b/1,.15*g,-.3) for i in range(int(n*4))]; motif(t+.1,min(b,.6),'kotak',.24*g,k+12,.25)
def s_hangat(t,d,k,g):
    n,b=bagi(d,.52); P=('I','IV','vi','V')
    for i in range(n): akd(P[i%4] if i<n-1 or n==1 else 'I',t+i*4*b,4*b+.35,.34*g,k); M.tambah(bonang(k,1.4),t+i*4*b,.22*g)
    motif(t+.1,b if 8*b<=d+.6 else d/8.2,'saron',.26*g,k+12,.2); [M.tambah(bonang(k+24+(0,4,7,12)[i%4]),t+i*b/2,.10*g,(-1)**i*.5) for i in range(int(n*8))]
    if d>9: motif(t+8*b,b,'gesek',.30*g,k+12,.2)
def s_sedih(t,d,k,g):
    n,b=bagi(d,.70); P=('i','bVI','iv','i')
    for i in range(n): akd(P[i%4],t+i*4*b,4*b+.4,.24*g,k)
    M.tambah(suling([(0,.3)]+[(k+12+m,l*min(b,.62)) for m,l in minor(TEMA)]),t+.2,.26*g)
def s_kenangan(t,d,k,g):
    akd('I',t,d+.2,.26*g,k+12,'koor'); b=min(.52,(d-.3)/8.3); motif(t+.2,b,'kotak',.36*g,k+24,.1); [M.tambah(bonang(k+24+(0,7,12,16)[i%4]),t+.2+i*b,.08*g,(-1)**i*.6) for i in range(int(d/b))]
def s_misteri(t,d,k,g):
    M.tambah(kawah(round(d+.8,2)),t-.1,.40*g); akord((k+4,k+5),t+.3,d,.17*g); R2=np.random.default_rng(int(t*10)); x=t+.6
    while x<t+d-.5: M.tambah(bonang(k+24+int(R2.choice([0,1,3,7,8]))),x,.17*g,R2.uniform(-.6,.6)); x+=R2.choice([.45,.9,1.3])
def s_tegang(t,d,k,g):
    n,b=bagi(d,.46); akord((k+4,k+5,k+11),t+.2,d+.1,.15*g,'koor')
    for i in range(int(n*8)): M.tambah(gesek(k-8+(0,0,1,0,3,0,1,0)[i%8],round(b/2*1.1,3),True),t+i*b/2,(.40+.25*i/(n*8))*g,(-1)**i*.35)
    [M.tambah(taiko(),t+i*2*b,(.22+.2*i/(2*n))*g) for i in range(2*n)]; M.tambah(naik(round(min(1.6,d*.5),2),3),t+d-min(1.6,d*.5),.34*g)
def s_kejar(t,d,k,g):
    n,b=bagi(d,.30)
    for i in range(n*4):
        M.tambah(taiko(),t+i*b,(.50 if i%2==0 else .30)*g); [M.tambah(gesek(k-8+(0,7,12,7)[j],round(b/4*1.1,4),True),t+i*b+j*b/4,.58*g,(-1)**j*.4) for j in range(4)]; M.tambah(ceng(),t+(i+.5)*b,.14*g,.4)
    for i in range(n): P=((12,15),(11,14),(10,14),(8,12))[i%4]; [M.tambah(tiup(k+x,round(b*1.4,3)),t+i*4*b,.30*g,(j-.5)*.5) for j,x in enumerate(P)]; akord((k-8+(0,-2,-4,-5)[i%4],k-1+(0,-2,-4,-5)[i%4]),t+i*4*b,4*b+.1,.34*g)
def s_megah(t,d,k,g):
    n,b=bagi(d,.42); P=('I','IV','V','I','vi','IV','V','I')
    for i in range(n):
        x=t+i*4*b; q=P[i%8] if i<n-1 else 'I'; [M.tambah(dug(),x+j*b,(.42 if j%2==0 else .24)*g) for j in range(4)]; [M.tambah(tak(),x+(j+.5)*b,.20*g,-.3) for j in range(4)]; [M.tambah(ceng(),x+j*b/2,(.11+.05*(j%2))*g,.4) for j in range(8)]; M.tambah(gesek(k-12+AK[q][0],round(b*4,3)),x,.65*g); akd(q,x,b*4+.2,.38*g,k+(12 if AK[q][0]<5 else 0),'koora' if i>=n//2 else 'gesek'); [M.tambah(bonang(k+24+(0,4,7,12,16,7,4,12)[j%8]),x+j*b/2,.20*g,(-1)**j*.5) for j in range(8)]
        if i%4==0: M.tambah(gong(34,6.),x,.55*g); M.tambah(simbal(),x,.42*g)
    r=max(1,round(d/(8*b))); 
    for i in range(r):
        if i*8*b<d-2*b: motif(t+i*8*b,b,'saron',.38*g,k+12,-.2); motif(t+i*8*b,b,'gesek',.55*g,k+24,.25); motif(t+i*8*b,b,'tiup',.34*g,k+12,.0)
    akd('I',t+d-.1,1.4,.36*g,k)
def s_lucu(t,d,k,g):
    n,b=bagi(d,.40)
    for i in range(n*4): M.tambah(tiup(k-12+(0,7,5,7)[i%4],round(b*.5,3)),t+i*b,.24*g,-.2); M.tambah(bonang(k+12+(4,7,9,7)[i%4]),t+(i+.5)*b,.26*g,.3); M.tambah(tak(.12,620),t+(i+.5)*b,.10*g,.4)
    motif(t+.02,b,'kotak',.34*g,k+12,.2); 
    if d>9*b*1.6: motif(t+8*b,b,'saron',.24*g,k+12,-.2)
def s_heran(t,d,k,g):
    akd('sus',t,d+.2,.22*g,k+12,'koor'); [M.tambah(bonang(k+12+(0,4,7,11,12,16,19,23,24)[i%9]),t+.1+i*.13,(.26-.004*i)*g,(-1)**i*.5) for i in range(int(min(d,3.4)/.13))]; M.tambah(sfx_ting(),t+.1,.3*g)
def s_hentak(t,d,k,g):
    M.tambah(gong(34,8.),t,.95*g); M.tambah(simbal(),t,.9*g); M.tambah(taiko(),t,.7*g); akord([k+x for x in (0,7,12,16,19,24)],t,d,.50*g); akord([k+x for x in (12,16,19,24)],t,d,.55*g,'koora'); [M.tambah(tiup(k+x,round(min(d,1.8),2),1.4),t,.40*g,p) for x,p in ((0,0),(12,-.3),(16,.3),(19,0))]
def s_gelap(t,d,k,g):
    M.tambah(gong(26,8.),t,.6*g); M.tambah(kawah(round(d+.6,2)),t-.1,.8*g); akord((k+4,k+5,k+11),t+.1,d,.24*g,'koor'); [M.tambah(tiup(k+x,round(min(1.4,d*.7),2),1.2),t+.1,.34*g) for x in (-12,-11)]
def s_haru(t,d,k,g):
    n,b=bagi(d,.62); P=('I','V','vi','IV')
    for i in range(n): akd(P[i%4] if i<n-1 or n==1 else 'I',t+i*4*b,4*b+.4,.40*g,k); akd(P[i%4] if i<n-1 or n==1 else 'I',t+i*4*b,4*b+.4,.22*g,k+12,'koor')
    motif(t+.05,min(b,(d-.1)/8),'gesek',.50*g,k+12,.2); motif(t+.05,min(b,(d-.1)/8),'kotak',.20*g,k+24,-.2)
def s_langkah(t,d,k,g):
    n,b=bagi(d,.50); P=('I','V','IV','I')
    for i in range(n): akd(P[i%4],t+i*4*b,4*b+.2,.26*g,k); [M.tambah(dug(70,.5,.4),t+i*4*b+j*b,.20*g) for j in range(4)]; [M.tambah(bonang(k+12+(0,7,12,16,12,7,4,7)[j]),t+i*4*b+j*b/2,.15*g,(-1)**j*.4) for j in range(8)]
    M.tambah(suling([(0,.2)]+[(k+12+m,l*min(b,(d-.3)/8.2)) for m,l in TEMA]),t+.1,.34*g)
def s_sunyi(t,d,k,g): akord((k-12,k),t+.3,d,.12*g)
sfx_ting=sfx.ting
def main():
    F={n[2:]:f for n,f in globals().items() if n.startswith('s_')}
    for s in A._TL['shots']:
        n=s['n']; a=s['t0']
        if n=='end': continue
        for nm,t0,t1,o in C[n]['musik']: F[nm](a+t0,t1-t0,K0+o.get('naik',0),o.get('g',1.))
        for t,nm,g,p in C[n]['bunyi']:
            x=eval(nm,{**vars(sfx),**globals()}) if '(' in nm else eval(nm+'()',{**vars(sfx),**globals()}); x=np.asarray(x); E.tambah(x,a+t,g,p)
        for t,g,p in C[n]['langkah']: E.tambah(sfx.langkah(),a+t,g*R.uniform(.75,1.),p)
    a=T0['end']; akd('I',a,4.6,.36,K0+12); b=.46; motif(a+.1,b,'saron',.36,K0+24,.1); motif(a+.1,b,'gesek',.4,K0+24,.3); M.tambah(gong(34,5.),a,.5); M.tambah(gong(34,4.),a+3.2,.35)
    for nm,t0,t1,g in getattr(cerita,'LATAR_BUNYI',[('jangkrik',0,1e9,.34)]):          # suara alam sepanjang shot-shot tertentu
        t0=T0.get(t0,t0); t1=min(TOT-5,T0.get(t1,t1)); x=np.asarray({'jangkrik':sfx.jangkrik,'ombak':sfx.ombak,'sungai':sfx.river,'hujan':lambda d: sfx.rain(d,False),'ramai':sfx.ramai,'burung':sfx.burung,'angin':lambda d: np.stack([bp(n_(d),180,700)*(.5+.4*np.sin(PI*.13*q_(d)+p)) for p in (0,1.4)],1)*.35,'bawah_air':lambda d: np.stack([lp(n_(d),260)*(.6+.3*np.sin(PI*.21*q_(d)+p)) for p in (0,2.)],1)*1.1}[nm](t1-t0)); x=x if x.ndim==2 else np.stack([x,x],1); f=np.clip(np.minimum(np.arange(len(x))/SR/.4,(len(x)-np.arange(len(x)))/SR/.4),0,1); E.tambah(x*f[:,None],t0,g)
    for n,v in getattr(cerita,'GEMA',{}).items(): A.GEMA[n]=v
    campur(marjin=getattr(cerita,'MARJIN',None))
if __name__=='__main__': main()
