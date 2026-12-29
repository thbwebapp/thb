# Musik dan bunyi episode 1 - Damar: Lampu Terakhir
import sys; sys.path.insert(0,'../bersama')
import alat_bunyi as A; from alat_bunyi import *
T=T0; A.GEMA.update(s07=(3.2,.30),s11=(2.8,.32))
TEMA=[(70,1),(72,.5),(74,1.5),(77,1),(74,1),(72,1),(70,2)]; TEMB=[(74,1),(77,.5),(79,1.5),(82,1),(79,1),(77,1),(74,2)]; TEMC=[(82,1),(81,.5),(79,1.5),(77,1),(74,1),(72,1),(70,2)]      # tema api, 8 ketuk
def musik():
    a=T['s01']; akord((46,53,58,62),.4,6.4,.30); akord((43,50,58,62),6.5,6.2,.30); M.tambah(suling([(0,.9),(70,.8),(72,.4),(74,1.2),(77,.8),(74,.8),(72,.8),(70,1.2)]),.2,.36,-.2); M.tambah(gong(34,8.),7.0,.55); nada(TEMA,7.05,.52,'saron',.30,.2); [M.tambah(bonang((74,77,82,86)[i%4]),7.0+i*.13,.12,(-1)**i*.5) for i in range(8)]
    a=T['s02']; b=.42; [nada([(58,1),(65,1),(62,1),(65,1)],a+.2+i*4*b,b,'bonang',.22,-.3) for i in range(4)]; nada([(0,1),(82,.5),(81,.5),(77,1),(74,1)],a+.55,b,'kotak',.26,.3); nada([(86,.5),(82,.5),(77,1)],a+4.75,b,'kotak',.28,.3)
    a=T['s03']; b=.36; nada([(50,1),(0,1),(51,1),(0,1),(50,1),(0,.5),(53,.5),(50,1)],a+.1,b,'bonang',.38); [M.tambah(dug(96,.22,.3),a+.1+i*b*2,.16) for i in range(5)]; nada([(62,.5),(0,.5),(63,.5),(0,1.5)],a+2.4,b,'bonang',.22,.4); [M.tambah(bonang((62,65,69,70,74,77,81,82)[i]),a+3.75+i*.10,.30,(-1)**i*.4) for i in range(8)]; nada([(82,.5),(77,.5),(74,1.5)],a+4.8,b,'kotak',.30,.2); akord((58,62,65),a+4.9,2.4,.20)
    a=T['s04']; M.tambah(kawah(6.4),a+.6,.55); akord((50,51),a+1.2,4.6,.18); nada([(74,1),(75,1),(74,2)],a+2.5,.5,'kotak',.20,-.4)
    a=T['s05']; b=.30; [ (M.tambah(taiko(),a+.1+i*b,.34 if i%2 else .5),[M.tambah(gesek(38+(0,7,12,7)[k],b/4*1.1,True),a+.1+i*b+k*b/4,.62,(-1)**k*.4) for k in range(4)]) for i in range(10)]; [M.tambah(tiup(m,.42),a+x,.34) for x,m in ((.35,62),(.85,61),(1.35,60),(1.85,58),(2.35,56))]; M.tambah(gong(26,6.),a+3.05,.55); akord((38,45),a+3.0,2.4,.4)
    a=T['s06']; M.tambah(suling([(0,1.0),(62,1.1),(63,.5),(62,1.5),(0,.6),(58,1.6)]),a+.4,.26); akord((38,50),a+.5,6.2,.20)
    a=T['s07']; akord((62,65,74),a+1.2,3.9,.10); nada([(74,1),(70,1),(69,2)],a+2.9,.6,'kotak',.22,.5)
    a=T['s08']; [nada([(50,1),(53,1),(51,1),(50,1)],a+.2+i*2.0,.5,'bonang',.20) for i in range(3)]; akord((74,75,81),a+2.0,2.9,.09); nada([(86,.5),(87,.5),(86,1)],a+2.0,.4,'kotak',.20,-.5)
    a=T['s09']; akord((46,53,62),a+.2,5.4,.20); akord((43,50,58),a+5.6,5.8,.20); nada([(70,2),(74,1),(72,1),(70,2),(65,2)],a+1.9,.62,'saron',.16,.2); nada([(77,1),(74,1),(72,1),(74,1),(70,2)],a+8.4,.46,'kotak',.26,.2)
    a=T['s10']; akord((51,58,67),a+.1,3.0,.18); akord((50,57,65),a+3.0,3.4,.18); nada([(74,1),(72,1),(70,1),(69,2)],a+3.2,.6,'saron',.14,-.2)
    a=T['s11']; nada(TEMA,a+.3,.46,'kotak',.36,.1); akord((58,65,70,74),a+.2,4.8,.26,'koor'); M.tambah(naik(.9,3),a+3.8,.25)
    a=T['s12']; akord((53,57,60),a,1.25,.25); x=a+1.15; [M.tambah(saron(m,2.2),x+i*.05,.34,(i-2)*.3) for i,m in enumerate((70,74,77,82,86))]; akord((46,58,62,65),x,5.7,.40); nada(TEMA,x+.35,.44,'gesek',.50,.2,12); nada(TEMA,x+.35,.44,'saron',.24,-.2); [M.tambah(tak(),x+2.6+i*.22,.05+.008*i,(-1)**i*.3) for i in range(13)]; M.tambah(naik(1.6,4),a+5.2,.40)
    a=T['s13']; b=.40; 
    for n,(ak,ak2) in enumerate(((34,(58,62,65)),(39,(58,63,67)),(41,(57,60,65)),(34,(58,62,65)),(39,(63,67,70)))):
        x=a+n*4*b; [M.tambah(dug(),x+k*b,.42 if k%2==0 else .24) for k in range(4)]; [M.tambah(tak(),x+(k+.5)*b,.22,-.3) for k in range(4)]; [M.tambah(ceng(),x+k*b/2,.12+.05*(k%2),.4) for k in range(8)]; M.tambah(gesek(ak,b*4),x,.7); akord(ak2,x,b*4+.2,.40,'koora' if n>=2 else 'gesek'); [M.tambah(bonang((70,74,77,82,86,77,74,82)[k%8]),x+k*b/2,.24,(-1)**k*.5) for k in range(8)]
        if n in (0,3): M.tambah(gong(34,5.),x,.5); M.tambah(simbal(),x,.4)
    for k,(tm,al,g,ge) in enumerate(((TEMA,'saron',.40,0),(TEMA,'gesek',.55,12))): nada(tm,a,b,al,g,.2,ge)
    x=a+8*b; [nada(TEMB,x,b,al,g,p,ge) for al,g,p,ge in (('saron',.44,.2,0),('gesek',.62,.3,0),('tiup',.40,-.2,-12))]; akord((58,62,65,70),a+5*4*b-.1,1.2,.4)
    a=T['s14']; M.tambah(kawah(6.8),a-.1,1.05); akord((62,63,69),a+.2,2.6,.20,'koor'); M.tambah(gong(26,6.),a+.1,.45); M.tambah(naik(1.4,6),a+1.6,.6); x=a+3.05; M.tambah(taiko(),x,.8); [ (M.tambah(taiko(),x+i*.30,.5),[M.tambah(gesek(38+(0,7,12,15)[k],.085,True),x+i*.30+k*.075,.7,(-1)**k*.4) for k in range(4)]) for i in range(10)]; [M.tambah(tiup(m,.5),x+.4+i*.6,.42) for i,m in enumerate((62,63,65,69))]; nada([(70,1),(74,1),(77,1)],a+5.0,.35,'tiup',.5); X=a+6.05; M.tambah(gong(34,8.),X,.95); M.tambah(simbal(),X,.9); akord((46,53,58,62,65,70),X,2.7,.55); akord((58,62,65,70,74),X,2.6,.6,'koora'); [M.tambah(tiup(m,1.6,1.4),X,.42,p) for m,p in ((46,0),(58,-.3),(62,.3),(65,0))]
    a=T['s15']; nada([(74,1),(70,1),(72,1),(69,1)],a+.4,.42,'kotak',.26,.3); akord((58,65),a+.2,3.0,.14); [M.tambah(bonang((86,82,81,77,74,72,70,69)[i%8]+(12 if i<4 else 0)),a+2.75+i*.09,.18,.2+.08*i) for i in range(8)]
    a=T['s16']; akord((50,57),a+1.4,4.6,.22); nada([(74,1),(75,1),(74,1),(70,2)],a+3.0,.55,'saron',.16,-.2)
    a=T['s17']; akord((46,53,58,62),a,3.3,.36); akord((51,58,63,67),a+3.2,3.6,.36); M.tambah(suling([(0,.3),(70,.55),(72,.3),(74,.85),(77,.6),(79,.6),(77,.6),(74,1.4)]),a+.2,.36); [M.tambah(dug(70,.5,.4),a+.3+i*.55,.18) for i in range(11)]; [M.tambah(bonang((58,65,70,74)[i%4]),a+.3+i*.275,.13,(-1)**i*.5) for i in range(22)]
    a=T['end']; akord((46,53,58,62,65),a,4.6,.42); nada([(82,1),(81,.5),(79,.5),(77,1),(74,1),(70,3)],a+.1,.46,'saron',.36,.1); nada([(82,1),(81,.5),(79,.5),(77,1),(74,1),(70,3)],a+.1,.46,'gesek',.4,.3); M.tambah(gong(34,5.),a,.5); M.tambah(gong(34,4.),a+3.2,.35)
def bunyi():
    J=sfx.jangkrik(62); J=J if J.ndim==2 else np.stack([J,J],1); f=np.ones(len(J)); f[int(31*SR):int(37*SR)]=.12; E.tambah(J*f[:,None],0,.40); J2=J[:int(26*SR)]; E.tambah(J2,99.5,.40); titik_langkah(5.0,12.2,.56,.10,.2)
    a=T['s02']; [ (E.tambah(desir(.35,900,5000),a+x-.32,.35),E.tambah(kobar(.7),a+x,.55),E.tambah(sfx.ting(),a+x,.55),E.tambah(kerlip(.8,12),a+x,.6)) for x in (.55,4.75)]; titik_langkah(a+3.5,a+4.6,.30,.30)
    a=T['s03']; titik_langkah(a,a+1.5,.40,.26); [E.tambah(detak(),a+1.9+i*.62,.35) for i in range(3)]; titik_langkah(a+3.75,a+4.6,.12,.34); E.tambah(desir(.6,500,3000),a+3.7,.4); E.tambah(kobar(.7),a+4.75,.6); E.tambah(sfx.ting(),a+4.75,.6); E.tambah(desir(.8,250,900,.7),a+5.4,.5)
    a=T['s04']; [ (E.tambah(sedot(.55),a+x-.15,.9,p),E.tambah(glup(),a+x+.38,.95,p),E.tambah(dengung_listrik(.25),a+x-.27,.18,p)) for x,p in ((.95,.4),(3.15,.2))]
    a=T['s05']; titik_langkah(a+.05,a+3.4,.17,.42); [ (E.tambah(sedot(.4),a+x-.1,.8,.5),E.tambah(glup(460-40*i),a+x+.25,.85,.4)) for i,x in enumerate((.35,.85,1.35,1.85,2.35))]; g=lp(n_(3.2),220)*np.sin(np.pi*q_(3.2)/3.2)*2.4; E.tambah(g,a+.1,.7); E.tambah(kaca(5),a+3.15,.9,-.3); E.tambah(sfx.kain(.4,3.),a+3.4,.4)
    a=T['s06']; [E.tambah(detak(),a+.3+i*.78,.55-.03*i) for i in range(6)]; [E.tambah(bp(n_(.05),1500,7000)*np.exp(-q_(.05)/.01),a+R.uniform(0,6),.12,R.uniform(-.4,.4)) for _ in range(22)]; E.tambah(sfx.ketuk(),a+3.95,.5)
    a=T['s07']; titik_langkah(a,a+.95,.45,.28); E.tambah(desir(.4,400,1500),a+1.6,.25)
    a=T['s08']; titik_langkah(a+.1,a+5.4,.52,.26); [E.tambah(detak(),a+.2+i*.60,.42) for i in range(9)]; E.tambah(denting(.6,2300),a+2.05,.16,-.5); titik_langkah(a+2.3,a+4.8,.31,.07,-.5); E.tambah(glup(700,.2),a+4.5,.2,-.5)
    a=T['s09']; titik_langkah(a,a+.9,.42,.26); E.tambah(sfx.kain(.3,2.),a+8.6,.25)
    a=T['s11']; E.tambah(kerlip(3.8,34),a+.3,.55)
    a=T['s12']; E.tambah(desir(.45,900,5200),a+.72,.55); E.tambah(kobar(1.0),a+1.15,.95); E.tambah(sfx.ting(),a+1.15,.7); E.tambah(kerlip(2.2,44),a+1.15,.9); E.tambah(kobar(.6),a+1.4,.4); [E.tambah(sfx.langkah(),a+x,.35) for x in (5.15,6.25)]
    a=T['s13']; L=((.6,-.2),(2.6,.1),(3.0,.3),(3.2,-.4),(3.5,.5),(3.6,-.5)); [ (E.tambah(kobar(.7),a+x,.55,p),E.tambah(sfx.ting(),a+x,.40,p)) for x,p in L]; [E.tambah(derit(),a+x,.6,p) for x,p in ((.9,-.2),(1.8,.2),(2.2,-.5),(2.7,.4),(3.2,.1),(3.5,-.4))]; [E.tambah(desir(.6,600,4200),a+x,.24,R.uniform(-.7,.7)) for x in (1.0,1.8,2.0,2.5,2.6,3.0,3.1,3.2,3.5,3.7,3.9)]; titik_langkah(a+1.9,a+5,.2,.22); E.tambah(sorak(5.4),a+2.6,.40); E.tambah(tepuk(3.6),a+4.2,.22); E.tambah(kerlip(4.,70),a+4.0,.7)
    a=T['s14']; g=lp(n_(3.0),150)*np.minimum(1,q_(3.0)/1.2)*3.0; E.tambah(g,a+.1,.8,.3); E.tambah(aum(1.7,96),a+.7,.50,.3); E.tambah(sedot(.9),a+1.8,.8,.3); E.tambah(perisai(3.3),a+2.75,1.0); E.tambah(dentum(1.),a+3.45,1.0); g=(bp(n_(2.7),260,2400)*.9+lp(n_(2.7),200)*2.0)*np.minimum(1,q_(2.7)/.15)*np.clip((2.7-q_(2.7))/.2,0,1); E.tambah(g,a+3.3,.42,.2); [E.tambah(denting(1.,520+90*i),a+3.45+i*.55,.30) for i in range(5)]; E.tambah(naik(.8,9),a+5.25,.5); E.tambah(dentum(1.5),a+6.05,1.25); E.tambah(kobar(1.6),a+6.05,1.0); E.tambah(kerlip(2.2,60),a+6.15,.9); E.tambah(sfx.ting(),a+6.2,.6); E.tambah(glup(900,.5),a+6.25,.35,.3)
    a=T['s15']; E.tambah(denting(.5,1900),a+.8,.14); t=q_(.5); E.tambah(np.sin(PI*np.cumsum(900+260*np.sin(PI*3*t))/SR)*np.sin(np.pi*t/.5)*.12,a+.55,.8); titik_langkah(a+2.8,a+4.4,.13,.20,.4); E.tambah(kerlip(1.2,10,700,1600),a+2.9,.6,.4)
    a=T['s16']; E.tambah(gong_sumbang(),a+.45,1.15,.35); E.tambah(gong_sumbang(),a+1.60,.70,.35)
    a=T['s17']; titik_langkah(a,a+6.4,.52,.24,.1); E.tambah(denting(.5,2200),a+2.5,.14,.3)
    E.tambah(gong_sumbang(),T['end']+3.6,.30,.3)
if __name__=='__main__': musik(); bunyi(); campur(marjin=dict(g1=16.,k1=12.,n2=9.,m1=9.),kecil=[(T['s06'],T['s06']+6.2,.8)])
