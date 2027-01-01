exec(open(E_+'/stkit3.py').read())
from props7 import *
from props10 import hardhat
from props15 import *
from props16 import lockp
from props18 import *
import props3 as _p3,props6 as _p6
SHAFT=();FADE=('pisa','mushy','war','ruka','settle','back','bent','drill','sat','why','best','quake','step','end')
SHAKE=[(24.85,14),(38.35,7),(64.3,9),(64.75,11),(65.2,11),(65.65,11),(66.05,8)]
wob_=math.sin
rig.LK.update({
'eng1':dict(top='#ff9a2e',top2='#ffd23f',leg='#4a5a7a',hair='#5a351f',shoe='#3a261b',hat='safari',hc='#ffd23f',must=.7,vest='#f6ff9a'),
'eng2':dict(top='#ff9a2e',top2='#ffffff',leg='#4a4f63',hair='#8a8a92',shoe='#3a261b',hat='safari',hc='#ffffff',must=0,glass=1,vest='#f6ff9a'),
'mas1':dict(top='#a8623a',top2='#7f4628',leg='#6b5a44',hair='#5a351f',shoe='#3a261b',hat='cap',must=1.,apron='#e8cf9a'),
'mas2':dict(top='#5f8a5a',top2='#446844',leg='#6b5a44',hair='#2a1d17',shoe='#3a261b',hat='straw',must=.5,hb='#c8433a',apron='#e8cf9a'),
'old1':dict(top='#7a5ab0',top2='#5a4088',leg='#6b5a44',hair='#e8e4dc',shoe='#3a261b',hat='cap',must=1.2,vest='#e8c24a'),
'kni1':dict(top='#b8c2ce',top2='#8a95a4',leg='#8a95a4',hair='#5a351f',shoe='#4a4f5a',hat='safari',hc='#c2ccd8',must=.6,vest='#e8432f'),
'kni2':dict(top='#b8c2ce',top2='#8a95a4',leg='#8a95a4',hair='#2a1d17',shoe='#4a4f5a',hat='safari',hc='#c2ccd8',must=0,vest='#e8432f'),
'grd':dict(top='#2f4f9a',top2='#22397a',leg='#2a3354',hair='#2a1d17',shoe='#17120f',hat='cap',must=1.,vest='#ffffff'),
'tr1':dict(top='#ff6f8f',top2='#ffffff',leg='#5a86c0',hair='#c4752e',shoe='#ffffff',hat='straw',must=0,hb='#3f7fd8'),
'tr2':dict(top='#4fc0b0',top2='#ffd23f',skirt='#ffd23f',hair='#5a351f',shoe='#ffffff',hat='straw',female=1,hb='#e8432f'),
'kid':dict(top='#5fa8f0',top2='#e8432f',leg='#4a4f63',hair='#5a351f',shoe='#ffffff',hat='cap',must=0),
'era1':dict(top='#8a3a5a',top2='#e8c24a',leg='#e8dcc0',hair='#5a351f',shoe='#3a261b',hat='bowler',must=.9,vest='#e8c24a'),
'era2':dict(top='#2b2f3d',top2='#1d2029',leg='#4a4f63',hair='#2a1d17',shoe='#17120f',hat='top',must=1.1,vest='#b23a2e')})
TK=lambda v,a,b:1 if a<v<b else 0
def Tw(K,x=0,y=12.6,S=1.9,z=0,tol=1.6,ang=0,**k):
    t=K.t;K.X(x,y,z,lambda c:(c.rotate(ang),pisa(c,S,t,**k)),tol=tol,sh=1 if not ang else .5,ext=(-1.9*S,1.9*S,-.6*S,3.75*S)) if S<1.2 and not ang else K.L.append(It(x,y,lambda c:(c.rotate(ang),pisa(c,S,t,**k)),z=z,ext=(-2.0*S-(3*S if ang else 0),2.0*S+(3*S if ang else 0),-.6*S,3.75*S),tol=tol,sh=1,big=4.))
def Mu(K,**k):
    t=K.t;W=k.pop('W',4.2);H=k.pop('H',1.32);K.L.append(It(0,6.45,lambda c:mush(c,W,H,t,**k),z=-.50,ext=(-4.4,4.4,-1.9,1.2),tol=3.,sh=0,big=4.))
def pnl(K,x,y,z,fn,a,v,s=1,b=1e9):
    if a<v<b:g=pop(a,v);K.X(x,y,z,lambda c:(c.scale(g*s,g*s),Cv(c).oval(0,0,.62,.50,'#ffffff',.045),fn(c)),tol=4.)
def sparks(K,v,P,s=1.8,y=11,cc='#fff6b0'):[K.X(x,y,z,lambda c,j=j:spark(c,s*abs(wob_(v*5+j*1.7)),cc),tol=30.) for j,(x,z) in enumerate(P)]
def ham_(v,j=0):return lambda k,u,w,S:hammr(k,u,w,1.1,-30+45*abs(wob_(v*7+j)))
def cam_(k,u,w,S):_p3.photo(k,u,w-.02,1)
def stage(s,f):
    t=f/FPS;v=t*SP;i=s.id;L=[];GL.clear();K=Kit(L,t,v)
    if i=='hook':
        u=v>1.0;Tw(K,lean=6.5+.5*wob_(v*2),bend=2.2,expr='happy' if v<2.1 else 'joy',look=-.4 if v<2 else 0,arms={'l':(.34,.10+.10*wob_(v*9)),'r':(.30,-.16)})
        K.Q('eng1',-1.02,8.4,150,expr='happy',arms={'l':(.36,.1,.9),'r':(.30,.26,1.42+.05*wob_(v*7))},seed=1,tol=.4);K.Q('eng2',1.05,8.2,208,expr='happy' if v<1.9 else 'smug',arms={'l':(.16,.40,1.10),'r':(.16,.40,1.10)},hold={'r':lambda k,u,w,S:(k.c.save(),k.c.translate(u-.10,w+.10),level_(k.c,.72,6*wob_(v*3),wob_(v*3)),k.c.restore())},seed=2,tol=.4)
    elif i=='hook2':
        w=v>4.0;Tw(K,lean=6.5+2.*sm(U(v,3.9,4.2)),bend=2.2,expr='smug' if v<4.0 else 'joy',arms={'l':(.16,-.22),'r':(.16,-.22)},look=0);w and sparks(K,v,[(-1.9,4.6),(2.3,5.0),(-1.6,2.9),(2.2,3.0)],4.,11.5)
        for j,(lk,x,d) in enumerate((('eng1',-.95,160),('eng2',.95,200))):K.Q(lk,x,7.6,d if v<3.9 else 180,expr='smug' if v<4. else 'joy',arms={'l':(.44,.12,1.12),'r':(.44,.12,1.12)} if v<3.95 else {('l' if j else 'r'):(.36,.1,.9),('r' if j else 'l'):(.30,.24,1.42)},jump=.05*abs(wob_(v*8+j))*w,seed=j+1,tol=.4)
    elif i=='pisa':
        Tw(K,0,9.6,1.15,floors=float(np.interp(v,[6.4,6.9],[.02,1.])),lean=0,bend=0,expr='happy',fs=.8,face=v>6.9,tol=.6)
        for j,(lk,x,y,d) in enumerate((('mas1',-1.15,8.6,60),('mas2',1.2,8.9,290))):K.Q(lk,x,y,d if v<7.2 else 180,expr='happy' if v<7.2 else 'joy',lean=.12,arms={'l':(.16,.34,1.0),'r':(.18,.36,1.05+.25*abs(wob_(v*7+j)))},hold={'r':ham_(v,j)},seed=j+1,tol=.5)
        walk(K,'old1',[(5.0,2.6,7.2),(8.4,.9,6.6)],expr='happy',arms={'l':(.12,.36,1.1),'r':(.12,.36,1.0)},hold={'r':lambda k,u,w,S:paper(k,u,w,S,lambda k,x,y:(k.c.save(),k.c.translate(x,y-.11),pisa(k.c,.085,0,lean=0,bend=0,face=0),k.c.restore()),.30,.42)},seed=3);K.swarm(4,0,8.6,1.7,2.4,1.,.5,.22,1)
    elif i=='build':
        fl=1 if v<8.7 else float(np.interp(v,[8.7,9.05],[1.02,2.]));Tw(K,0,9.6,1.15,floors=fl,lean=0,bend=0,expr='happy' if v<9.2 else 'joy',tol=.6)
        for j,(lk,x,d) in enumerate((('mas1',-.98,60),('mas2',1.0,300))):K.Q(lk,x,8.4,d if v<9.2 else 180,expr='happy' if v<9.2 else 'joy',lean=.10,jump=.05*abs(wob_(v*8+j))*(v>9.2),arms={'l':(.16,.34,1.0),'r':(.18,.36,1.05+.30*abs(wob_(v*8+j)))} if v<9.2 else cheer(t,j),hold={'r':ham_(v,j)} if v<9.2 else None,seed=j+1,tol=.5)
        v>9.0 and v<9.5 and [dstp(K,sd*.65,8.6,.95,v-9.0,j) for j,sd in enumerate((-1,1))]
    elif i=='mushy':
        q=v>10.4;Mu(K,sq=.05*abs(wob_(v*4))*q,amp=1.4,sp=5.,expr='smug' if v<11.9 else 'joy',look=.3*wob_(v))
        Tw(K,0,6.95,.92,floors=2,lean=1.2*wob_(v*3)*q,bend=0,expr='happy' if v<10.4 else 'shock' if v<13.4 else 'sad',found=1,tol=1.,look=0)
        for j in range(4):
            u=((v*.8+j*.27)%1);v>10.6 and K.X(-1.5+1.0*j,6.35,-.42-.05*j+.35*u,lambda c,u=u,j=j:Cv(c).oval(0,0,.05+.05*u,.05+.05*u,'#e2c09a',.02),tol=3.)
        if v>12.3:
            g=pop(12.35,v);K.X(.86,6.3,-.20,lambda c:(c.scale(1,g),Cv(c).line([(0,.18),(0,-.22)],.085,INK,False),Cv(c).line([(0,.18),(0,-.22)],.042,'#ffd23f',False),[Cv(c).path([(-.09,e*.20-.02+b),(.09,e*.20-.02+b),(0,e*.33-.02+b)],'#ffd23f',.026,True,False) for e,b in((1,0),(-1,0))]),tol=3.);[K.X(.74,6.3,-.02-.19*j,lambda c:Cv(c).line([(-.05,0),(.05,0)],.05,'#ffffff'),tol=3.) for j in range(3) if v>12.8+.22*j]
        K.Q('mas1',-1.35,7.4,150,expr='happy' if v<12.4 else 'shock',arms={'l':(.36,.1,.9),'r':(.36,.1,.9)} if v<12.4 else {'l':(.24,.12,1.4),'r':(.24,.12,1.4)},seed=1,tol=.5)
    elif i=='sink':
        q=sm(U(v,15.75,16.4));fl=float(np.interp(v,[14.6,15.1],[2.02,3.]));Mu(K,sq=.08+.16*q,amp=1.2,sp=4,expr='joy' if v<15.7 else 'shock');Tw(K,.06*q,6.95,.92,z=-.14*q,floors=fl,lean=5.5*q+.6*wob_(v*20)*(15.7<v<16.5),bend=0,expr='happy' if v<15.6 else 'shock',found=1,arms={'l':(.32,.16+.1*wob_(v*13)),'r':(.32,.16-.1*wob_(v*13))} if v>15.7 else None,tol=1.)
        for j,(lk,x,d) in enumerate((('mas1',-1.25,140),('mas2',1.35,215))):K.Q(lk,x,7.5,d,expr='happy' if v<15.7 else 'shock',jump=.12*hopz(U(v,15.8,16.15),1),arms={'l':(.36,.1,.9),'r':(.36,.1,.9)} if v<15.7 else {'l':(.24,.12,1.42),'r':(.24,.12,1.42)},seed=j+1,tol=.5)
        v>15.8 and [K.X(.1+sd*(.72),6.4,.20+.13*j,lambda c,sd=sd:Cv(c).line([(0,0),(sd*.16,.05)],.045,'#ffe04a'),tol=3.) for sd in(-1,1) for j in(0,1)]
    elif i=='war':
        Tw(K,0,10.2,1.10,floors=3,lean=4,bend=0,expr='shock',look=.5*wob_(v*4),tol=.6)
        for j in range(4):x=-3.0+1.75*(v-16.6)-1.05*j+.6;lk='kni1' if j%2==0 else 'kni2';K.Q(lk,x+1.2,7.3+.15*(j%2),92,ph=v*8+j,w=.9,expr='angry',arms={'l':(.10,.34,1.05),'r':(.14,.26,1.02)},hold={'l':lambda k,u,w,S:shieldp(k,u,w,1.),'r':lambda k,u,w,S:spear(k,u,w,.75)},seed=j+1,tol=.4)
        for j,(lk,x) in enumerate((('mas1',.7),('mas2',1.3))):K.Q(lk,x+1.6*(v-16.9),9.0,80,ph=v*11+j,w=1,run=True,expr='shock',arms={'l':(.3,.16,1.36),'r':(.3,.16,1.36)},seed=j+7,tol=.5)
    elif i=='ruka':
        Tw(K,0,9.6,1.15,floors=3,lean=4,bend=0,expr='sleepy' if v<19.6 else 'sleep',tol=.6);v>19.5 and zzz(K,.62,8.6,2.15,1,.20)
        Hngo(K,[(18.3,-1.7,7.8),(19.6,-.75,7.7),(21.2,-.62,7.7)],.55,peck=1 if v>19.6 else 0,seed=2);Hn(K,1.1,8.3,220,.5,peck=1 if (v*.8)%1<.5 else 0,seed=4)
        K.X(-.30,8.7,1.62,lambda c:(Cv(c).line([(-.20,.16),(.0,.0)],.02,'#ffffff'),[Cv(c).line([(-.2*math.cos(a)*r*5,.2*math.sin(a)*r*5) for a in np.linspace(.0,1.5,5)],.014,'#ffffff') for r in(.10,.16,.22)]),tol=3.);K.X(.26,8.7,2.04,lambda c:_p3.sparrow(c,.24,t,1,face=-1),tol=3.);K.swarm(3,0,8.6,1.5,2.,.8,.4,.2,2)
    elif i=='settle':
        q=sm(U(v,21.6,23.0));Mu(K,sq=.24*(1-.4*q),H=1.32-.24*q,amp=1.2-.9*q,sp=3-1.5*q,expr='sad' if v<21.7 else 'strain' if v<22.7 else 'happy');Tw(K,.05,6.95,.92,z=-.14-.03*q,floors=3,lean=5.5,bend=0,expr='sleep',found=1,tol=1.);zzz(K,.55,6.5,1.35,2,.12)
        [K.X(sd*(1.0+.35*j),6.3,-.55+.62*(((v*.7+j*.3)%1)),lambda c,j=j:Cv(c).path([(0,.11),(.06,-.01),(0,-.07),(-.06,-.01)],'#7fd0ff',.020),tol=3.) for sd in(-1,1) for j in range(3) if 21.5<v<23.];[K.X(sd*1.15,6.3,-.22-.12*q,lambda c:(Cv(c).line([(0,.22),(0,-.04)],.085),Cv(c).line([(0,.22),(0,-.04)],.042,'#ffd23f'),Cv(c).path([(-.10,-.02),(.10,-.02),(0,-.17)],'#ffd23f',.028,True,False)),tol=3.) for sd in(-1,1)]
    elif i=='topple':
        q=U(v,23.7,24.85)**2.4;bk=v>25.25;a=78*q if not bk else 78*(1-sm(U(v,25.25,25.55)));Tw(K,-.25,10.2,.98,floors=7,lean=4,bend=0,ang=-a,expr='shock',arms={'l':(.30,.2+.1*wob_(v*13)),'r':(.30,.2-.1*wob_(v*13))},tol=6.)
        for j,(lk,x) in enumerate((('mas1',-1.0),('mas2',.75))):K.Q(lk,x-(1.4*sm(U(v,24.0,24.8)) if j else 0),8.3+.2*j,180 if v<23.9 else 200,expr='shock',jump=.10*hopz(U(v,24.85,25.15),1),arms={'l':(.24,.12,1.44),'r':(.24,.12,1.44)},seed=j+1,tol=.5)
        24.85<v<25.6 and [dstp(K,.4+.55*j,9.3,.2,(v-24.85)*.9,j,1.5) for j in range(5)]
    elif i=='back':
        a=v<26.4;Tw(K,0,9.8,1.12,floors=3,lean=4,bend=0,expr='sleep' if v<26.2 else 'shock' if v<26.8 else 'happy',tol=.6)
        walk(K,'old1',[(25.2,-2.2,7.0),(26.5,-.72,7.1),(28.7,-.72,7.1)],face=[(0,0)] if False else (150 if v<27.3 else 176),expr='happy' if v<27.4 else 'smug',arms={'l':(.36,.1,.9),'r':(.06,.26,1.16)} if v<27.8 else {'l':(.36,.1,.9),'r':(.26,.18,1.60)},head=14*wob_(v*3)*(26.6<v<27.6),seed=3);walk(K,'mas2',[(25.2,2.4,7.6),(26.6,.84,7.5),(28.7,.84,7.5)],face=205,expr='happy' if v<27.8 else 'joy',arms={'l':(.36,.1,.9),'r':(.18,.36,1.1)},hold={'r':ham_(0)},seed=4)
        v>27.85 and K.X(-.70,6.8,2.12,lambda c:bulb(c,1.1*pop(27.9,v)),tol=4.)
    elif i=='taller':
        n=3+sum(sm(U(v,28.75+.42*j,28.98+.42*j)) for j in range(5));n=min(8,max(3.02,n));Tw(K,-.15,10.2,1.02,floors=n,lean=6.,bend=6.0*U(n,3,8)*1.3,expr='happy' if v<30.6 else 'joy',tol=.8)
        if v<30.9:q=(v*2.4)%1;K.X(-.95,9.4,1.6+.9*q,lambda c:(Cv(c).path([(-.30,0),(.30,0),(.30,.16),(-.30,.34)],'#ffe9b8',.034,True,False),Cv(c).line([(-.44,0),(-.44,.34)],.045,'#ff5a4a'),Cv(c).line([(.42,0),(.42,.16)],.045,'#ff5a4a')),tol=4.)
        for j,(lk,x,d) in enumerate((('old1',-1.05,130),('mas2',1.1,230))):K.Q(lk,x,8.0,d,expr='smug' if j==0 else 'joy',arms={'l':(.36,.1,.9),'r':(.20,.30,1.42+.06*wob_(v*8))},seed=j+3,tol=.5)
    elif i=='bent':
        Tw(K,lean=8.,bend=13.*(.4+.6*sm(U(v,32.5,32.9))),expr='happy' if v<32.7 else 'shock' if v<33.3 else 'sad',look=0,arms={'l':(.20,-.24),'r':(.20,-.24)});a=U(v,32.7,33.3)
        if a>0:
            P=[];p=np.array([0.,0.]);SS=1.9
            for j in range(41):q=j/40;P.append((p[0]+1.35,p[1]));an=math.radians(8.-13.*q);p=p+np.array([math.sin(an),math.cos(an)])*3.0*SS/40
            P=P[:max(2,int(41*a))];K.L.append(It(0,11.9,lambda c:(Cv(c).line(P,.20),Cv(c).line(P,.115,'#ffd23f'),Cv(c).line([(1.35+x*.14,x) for x in np.linspace(0,5.6*a,12)],.045,'#ffffff')),z=0,ext=(-1,4,-.2,6.4),tol=20.,sh=0,big=4.))
        for j,(lk,x,d) in enumerate((('tr1',-.95,20),('tr2',1.0,-20))):K.Q(lk,x,7.8,d if v<32.7 else 180-(-1)**j*12,lean=(.12*(1 if v>32.0 else 0)),expr='happy' if v<32.8 else 'shock',head=(-1)**j*10*wob_(v*3),arms={'l':(.36,.1,.9),'r':(.18,.3,1.4)} if v<32.7 else {'l':(.24,.12,1.42),'r':(.24,.12,1.42)},seed=j+1,tol=.4)
    elif i=='tipping':
        n=int((v-33.85)/.8);q=5.2+1.1*sum(sm(U(v,34.3+.6*j,34.5+.6*j)) for j in range(3));Tw(K,lean=q,bend=2.2,expr='sad' if v<35.4 else 'shock',arms={'l':(.32,.10+.12*wob_(v*7)),'r':(.32,.05-.12*wob_(v*7))})
        for j,(lk,a) in enumerate((('era1',33.6),('era2',34.4),('tr1',35.2))):x=2.3-2.3*(v-a);-2.6<x<2.7 and K.Q(lk,x,7.6,272,ph=v*8+j,w=.95,expr='happy' if x>.2 else 'shock',arms={'l':(.36,.12,.95),'r':(.20,.20,1.45)},seed=j+1,tol=.4)
    elif i=='locked':
        lk_=v>38.3;Tw(K,lean=6.6,bend=2.2,expr='sad',lock=1.35*max(.01,pop(38.35,v)) if lk_ else 0);K.X(.18,8.2,.0,lambda c:barrier(c,1.05,sm(U(v,37.3,37.9))),tol=.6,sh=1,ext=(-1.4,2.2,-.1,2.4))
        K.Q('grd',-.78,7.6,176,expr='calm' if v<38.2 else 'angry',arms={'l':(.36,.1,.9),'r':(.36,.1,.9)} if v<37.2 else {'l':(.36,.1,.9),'r':(.20,.44,1.35)},seed=1,tol=.3)
        for j,(l_,x) in enumerate((('tr2',.62),('kid',1.22))):K.Q(l_,x,7.0,180-10*j,expr='happy' if v<37.8 else 'sad',nod=0 if v<37.9 else 14,scale=.78 if l_=='kid' else 1,arms={'l':(.36,.1,.85),'r':(.36,.1,.85)},seed=j+3,tol=.3)
        v>38.3 and K.X(-.12,6.9,1.05,lambda c:(c.scale(1.0*pop(38.35,v),1.0*pop(38.35,v)),lockp(c,1.6)),tol=6.)
    elif i=='lead':
        n=0
        for j in range(9):
            a=39.9+.27*j
            if v>a:
                r_=j//3;x=-2.35+.66*(j%3)+(.12*(r_%2));z=.10+.42*r_;q=min(1,(v-a)/.22);n+=1;K.X(x*1.0,11.7,z+2.0*(1-q)**2,lambda c:(c.scale(1.05,1.05),leadb(c,.64,.40)),tol=6.,sh=.5)
        Tw(K,lean=6.6-.12*n*.35,bend=2.2,expr='shock' if v<40.4 else 'strain',arms={'l':(.26,-.12),'r':(.30,.14)},look=-.5)
        for j,(lk,x,y,d) in enumerate((('eng1',.42,8.0,250),('eng2',1.38,8.2,235))):K.Q(lk,x,y,d,expr='happy' if j else 'smug',nod=5*wob_(v*5),arms={'l':(.36,.1,.9),'r':(.30,.24,1.35+.12*wob_(v*8+j))},seed=j+1,tol=.4)
    elif i=='heavy':
        tk=TK(v,42.65,44.25);[K.X(-2.35+.66*(j%3)+(.12*((j//3)%2)),11.7,.10+.42*(j//3),lambda c:(c.scale(1.05,1.05),leadb(c,.64,.40)),tol=6.) for j in range(9)];Tw(K,lean=6.2+.35*wob_(v*24)*.4,bend=2.2,expr='strain',talk=tk,arms={'l':(.34,-.05+.03*wob_(v*22)),'r':(.34,-.05-.03*wob_(v*22))});[K.X(sd*1.0+.5,11.4,4.4,lambda c,sd=sd:(c.scale(2.4,2.4),sweat(c,t,sd,1.)),tol=9.) for sd in(-1,1)]
    elif i=='drill':
        q=sm(U(v,45.9,47.2));Mu(K,sq=.20,H=1.1,amp=.8,sp=2.5,expr='happy' if v<46.2 else 'shock',look=-.6);Tw(K,.12,6.95,.90,z=-.14,lean=6.6+.25*wob_(v*30)*(46.2<v<47.5),bend=2.2,expr='happy' if v<46. else 'shock',found=1,look=-.6,tol=1.);dx,dz=-.45-1.25*(1-q),-.72+.95*(1-q);K.X(dx,6.35,dz,lambda c:drillp(c,2.6,37,v*12,0,t),tol=3.,ext=(-2.6,.4,-.4,2.0))
        K.Q('eng1',-1.40,7.6,120,expr='happy' if v<46 else 'smug',lean=.10,arms={'l':(.10,.40,1.12+.03*wob_(v*34)*(v>45.9)),'r':(.10,.40,1.02+.03*wob_(v*34)*(v>45.9))},seed=1,tol=.5);44.9<v<46.2 and K.X(-1.40,6.9,2.12,lambda c:bulb(c,1.*pop(45.0,v)),tol=4.);K.Q('eng2',1.45,7.6,210,expr='happy',arms={'l':(.36,.1,.9),'r':(.12,.36,1.15)},seed=2,tol=.5)
        v>46.4 and [K.X(-.45+.14*wob_(j*2.+v*9),6.3,-.70+.10*j,lambda c,j=j:Cv(c).oval(0,0,.04,.035,'#8a5f3e',.016),tol=3.) for j in range(4)]
    elif i=='steal':
        q=U(v,48.2,51.);Mu(K,sq=.20,H=1.1,amp=.8,sp=2.5,expr='happy' if v<48.8 else 'smug',look=-.6);Tw(K,.12-.04*q,6.95,.90,z=-.14,lean=6.6-.5*q,bend=2.2,expr='smug' if v<49.6 else 'happy',found=1,look=-.6,tol=1.);K.X(-.45,6.35,-.72,lambda c:drillp(c,2.3,37,-v*6,1,t),tol=3.,ext=(-2.6,.4,-.4,2.0));K.X(-.52,6.3,-.55,lambda c:Cv(c).oval(0,0,.12+.10*q,.05+.05*q,'#5a3a24',.02),tol=3.)
        n=int((v-47.7)/.62);x0=-1.45;K.X(-1.62,6.9,.02,lambda c:(Cv(c).path([(-.20,0),(.20,0),(.25,.34),(-.25,.34)],'#5fa8f0',.036,True,False),Cv(c).path([(-.24,.33),(-.12,.42+.03*n),(.0,.46+.04*n),(.12,.42+.03*n),(.24,.33)],'#8a5f3e',.030)),tol=.6,sh=1)
        u=(v-48.3)/2.7;x=-.95+2.5*u if v>48.3 else -.95;K.Q('eng1',x if v>48.3 else -.95,7.8,95 if v>48.3 else 200,ph=v*6,w=.6*(v>48.3),nod=6,expr='smug',arms={'l':(.10,.30,1.20),'r':(.12,.30,1.12)},hold={'r':lambda k,u,w,S:(k.path([(u-.20,w-.02),(u-.24,w+.20),(u-.10,w+.34),(u+.10,w+.34),(u+.24,w+.20),(u+.20,w-.02)],'#c9a068',.036),k.oval(u,w+.36,.07,.05,'#8a5f3e',.02))},seed=1,tol=.5)
        v>48.8 and [K.X(x+.28*(-1)**j,7.3,1.95+.08*j,lambda c:Cv(c).line([(-.05,0),(.05,.03)],.03,'#ffffff'),tol=3.) for j in range(2)]
    elif i=='sat':
        q=sm(U(v,51.3,53.0));th=6.1-1.6*q;Mu(K,sq=.18,H=1.1,amp=.7,sp=2.,expr='joy' if v>52.6 else 'happy');Tw(K,.08,6.95,.92,z=-.14,lean=th,bend=2.2,expr='shock' if v<51.7 else 'sleepy' if v<52.6 else 'joy',found=1,arms={'l':(.30,.06),'r':(.30,.06)} if v<53 else {'l':(.24,.26+.06*wob_(v*9)),'r':(.24,.26-.06*wob_(v*9))},tol=1.)
        if v>51.4:
            P=[(-.10+.28-.42*u,2.98+.03*math.sin(u*math.pi)) for u in np.linspace(0,max(.1,q),9)];K.X(.10,6.6,.0,lambda c:(Cv(c).line(P,.095),Cv(c).line(P,.048,'#ffd23f'),(lambda e:Cv(c).path([(e[0]+.02,e[1]+.11),(e[0]+.02,e[1]-.11),(e[0]-.17,e[1])],'#ffd23f',.030,True,False))(P[-1])),tol=6.,ext=(-1.2,1.2,2.4,3.6))
        if v>53.0:g=pop(53.1,v);K.X(.62,6.4,-.02,lambda c:(c.translate(0,1.3),c.rotate(0),c.scale(g*.9,g*.9),Cv(c).path([(-.42,-.09),(.42,-.09),(.42,.09),(-.42,.09)],'#ffd23f',.036,True,False),[Cv(c).line([(x,-.09),(x,.0 if j%2 else .04)],.022) for j,x in enumerate(np.linspace(-.34,.34,9))]),tol=6.) if False else None
        for j,(lk,x,d) in enumerate((('eng1',-1.3,150),('eng2',1.4,210))):K.Q(lk,x,7.6,d,expr='shock' if v<51.8 else 'joy' if v>52.8 else 'happy',jump=.07*abs(wob_(v*8+j))*(v>53),arms=cheer(t,j) if v>53 else {'l':(.36,.1,.95),'r':(.36,.1,.95)},seed=j+1,tol=.5)
    elif i=='why':
        Tw(K,lean=4.6,bend=2.2,expr='happy' if v<56.6 else 'shock');K.Q('kid',-.12,7.2,180 if v>55.8 else 12,scale=.98,expr='happy' if v<56 else 'think',head=10*wob_(v*3),arms={'l':(.16,.32,1.02),'r':(.16,.32,1.02)},hold={'r':lambda k,u,w,S:(k.c.save(),k.c.translate(u+.14,w+.02),level_(k.c,.80,5*wob_(v*3),wob_(v*3)),k.c.restore())},seed=1,tol=.3);55.7<v<56.35 and K.X(-.62,6.6,1.95,lambda c:qmark(c,2.0*pop(55.75,v)),tol=5.);v>56.3 and pnl(K,-.62,6.6,2.05,lambda c:(c.save(),c.translate(0,-.38),pisa(c,.24,t,lean=0,bend=0,face=0),c.restore()),56.35,v,.72)
    elif i=='photo':
        tk=TK(v,57.45,59.9);Tw(K,lean=4.6+.4*wob_(v*6),bend=2.2,expr='angry' if v<58.2 else 'sad' if v<58.8 else 'smug',talk=tk,arms={'l':(.12,-.26),'r':(.34,.14+.05*wob_(v*9))} if v<58.8 else {'l':(.34,.16),'r':(.12,-.26)});K.X(.0,8.2,.0,lambda c:None,tol=1.)
        K.Q('tr1',.0,8.0,12,expr='happy',arms={'l':(.20,.36,1.25),'r':(.12,.36,1.25)},hold={'r':cam_},seed=1,tol=.4) if False else None
    elif i=='half':
        Tw(K,lean=4.6,bend=2.2,expr='joy' if v>61.2 else 'smug',arms={'l':(.14,-.24),'r':(.24,.20+.06*wob_(v*7))})
        K.Q('tr2',.72,8.8,268,expr='joy',lean=.16,jump=.02*abs(wob_(v*9)),arms={'l':(.06,.44,1.35),'r':(.06,.44,1.30)},seed=3,tol=.4);K.Q('kid',1.35,8.4,262,scale=.8,expr='joy',lean=.12,arms={'l':(.06,.42,1.35),'r':(.06,.42,1.30)},seed=5,tol=.4);K.Q('tr1',-.98,7.4,60,expr='happy',lean=.16,arms={'l':(.12,.36,1.22),'r':(.10,.36,1.22)},hold={'l':cam_},seed=1,tol=.4)
        (v*1.4)%1<.13 and K.X(-.62,7.0,1.35,lambda c:spark(c,1.9,'#ffffff'),tol=3.);v>61.4 and K.X(-.55,7.6,2.65,lambda c:tick(c,1.35*pop(61.45,v)),tol=9.)
    elif i=='best':
        Tw(K,lean=4.6,bend=2.2,expr='smug' if v<63.2 else 'joy',arms={'l':(.14,-.24),'r':(.14,-.24)});sparks(K,v,[(-1.9,4.6),(2.0,5.2),(-1.8,2.7),(2.1,2.6),(0,6.6)],3.6,11.5);[K.Q(lk,x,7.8,14*(-1)**j,expr='happy',seed=j+1,tol=.4,arms={'l':(.36,.1,.9),'r':(.36,.1,.9)}) for j,(lk,x) in enumerate((('tr1',-.95),('tr2',.95)))]
    elif i=='quake':
        qk=v>64.2;a=wob_(v*38)*qk;Mu(K,sq=.18,H=1.15,amp=2.6 if qk else .8,sp=13 if qk else 3,expr='joy' if qk else 'happy');Tw(K,-.42+.02*a,6.95,.88,z=-.14,lean=4.6+1.3*wob_(v*5)*qk,bend=2.2,sway=-1.2*wob_(v*5)*qk,expr='shock' if v<64.9 else 'happy',found=1,arms={'l':(.30,.12),'r':(.30,.12)} if qk else None,tol=1.)
        cr=sum(pop(b,v)>0 for b in(64.4,64.85,65.3,65.75))/4;K.X(1.22+.05*a,6.95,.0,lambda c:house(c,.95,3.2*a+4*cr,cr,'shock' if v<65.6 else 'sad',t),tol=1.,sh=1)
        if qk:
            for j in range(5):x=-1.9+.95*j;K.X(x+.05*a,6.3,.05+.12*abs(wob_(v*17+j)),lambda c,j=j:Cv(c).oval(0,0,.07,.055,'#8a5f3e',.02),tol=3.)
            for j,b in enumerate((64.4,64.85,65.3,65.75)):v>b and K.X(-.66+.44*j,6.3,2.98+.0,lambda c,b=b:(c.scale(pop(b,v),pop(b,v)),Cv(c).oval(0,0,.17,.17,'#ffffff',.036),Cv(c).line([(-.11,-.02),(-.05,.07),(.0,-.09),(.05,.08),(.11,-.02)],.032,'#e8432f',False)),tol=9.)
    elif i=='soil':
        Mu(K,sq=.16,H=1.25,amp=1.,sp=3,expr='joy',arms={'l':(.62,.05+.04*wob_(v*4)),'r':(.62,.05-.04*wob_(v*4))});Tw(K,.05,6.95,.90,z=-.14,lean=4.6,bend=2.2,expr='joy' if v>67.2 else 'happy',found=1,tol=1.);v>67.2 and [K.X(-.7+.7*j,6.3,.35+.5*((v*.8+j*.33)%1),lambda c,j=j:heart(c,.20,12*j-12),tol=3.) for j in range(3)]
    elif i=='step':
        on=v>69.8;a=wob_(v*30)*on;Mu(K,sq=.16,H=1.2,amp=2.2 if on else .8,sp=10 if on else 3,expr='happy' if not on else 'joy',look=0);Tw(K,.05,6.95,.90,z=-.14,lean=4.6+(1.5*sm(U(v,69.0,69.3))*(1-sm(U(v,69.6,69.9))))+1.1*wob_(v*2.6)*on,bend=2.2,sway=1.6*wob_(v*2.6+.6)*on,expr='happy' if v<69 else 'joy' if v<69.8 else 'sleepy' if v<71.6 else 'smug',found=1,tol=1.)
        if on:
            for sd in(-1,1):
                for j in range(3):q=(v*1.3+j/3)%1;K.X(sd*(2.5-1.5*q),6.3,-1.15,lambda c,sd=sd,q=q:[Cv(c).line([(sd*.10*math.cos(b)*-1,.30*math.sin(b)) for b in np.linspace(-1.1,1.1,8)],w,cc) for w,cc in((.12,INK),(.065,'#ff5a4a'))],tol=3.)
            for j in range(4):q=(v*.5+j/4)%1;K.X(.55+.35*q+.06*wob_(q*9),6.4,2.05+.8*q,lambda c,j=j:note(c,.95,('#ffd23f','#ff7f9a','#7fd0ff')[j%3]),tol=6.)
            K.X(-1.45+.06*a,7.2,0,lambda c:house(c,.72,5*a,1.,'shock',t),tol=.6,sh=1)
    elif i=='guard':
        g=pop(73.9,v);Mu(K,sq=.14,H=1.28,amp=.7,sp=2.4,expr='smug',shades=min(1,sm(U(v,74.3,74.6))+.0) if v>74.3 else 0,arms={'l':(.50,-.02),'r':(.50,-.02)} if v>74.2 else None);Tw(K,.05,6.95,.90,z=-.14,lean=4.6,bend=2.2,expr='smug' if v<74.4 else 'joy',found=1,look=0,tol=1.);v>74.7 and [K.X(sd*1.1,6.3,-.75+.3*j,lambda c,j=j:spark(c,1.6*abs(wob_(v*6+j)),'#fff6b0'),tol=3.) for sd in(-1,1) for j in(0,1)]
    elif i=='end':
        b=lambda j:.06*abs(wob_(t*8+j));Tw(K,lean=4.6+.5*wob_(v*4),bend=2.2,expr='joy',arms={'l':(.28,.24+.08*wob_(t*11)),'r':(.28,.24+.08*wob_(t*11+1))});[K.Q(lk,x,y,d,expr='joy',jump=b(j),arms=cheer(t,j),scale=.8 if lk=='kid' else 1,seed=j+1,tol=.4) for j,(lk,x,y,d) in enumerate((('eng1',-1.0,7.8,166),('eng2',1.02,7.8,194),('kid',-.36,7.1,176),('tr2',.38,7.3,184)))]
        w_=pop(75.8,v);w_>0 and K.X(.0,5.4,3.0,lambda c:(c.scale(w_*.74,w_*.74),c.rotate(3*wob_(t*7)),subs(c)),tol=3.)
    return L
def dstp(K,x,y,z,q,seed,s=1.):
    if 0<q<1:K.X(x,y,z,lambda c:[c.drawCircle((-.3+.2*j)*s*(1+q),(.10+.25*q)*s,(.12+.22*q)*s,skia.Paint(AntiAlias=True,Color=skia.Color(236,214,170,int(210*(1-q))))) for j in range(4)],tol=6.)
_d=('day',420,(1.04,1.02,.95),1.,.42,1)
CFG={s.id:_d for s in SH}
BLOB=set()
