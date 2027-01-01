exec(open(E_+'/stkit3.py').read())
from props7 import *
from props9 import *
from props12 import *
from props15 import *
from props17 import *
from props19 import *
from props14 import magn
SHAFT=();FADE=('dweep','teen','beet','podium','maza','natak','khatm','karz','hunar','end')
SHAKE=[(27.1,8),(47.0,6),(57.7,7),(66.3,7)]
wob_=math.sin
rig.LK.update({
'raj':dict(top='#ff7f3a',top2='#d85f22',leg='#fff3da',hair='#2a1d17',shoe='#4a2f1e',hat=None,must=0,short='#3f9ac0'),
'rajr':dict(top='#8f3fc0',top2='#6b2a94',leg='#4a2f6a',hair='#2a1d17',shoe='#17120f',hat='top',must=0,vest='#ffd23f'),
'gar':dict(top='#ffffff',top2='#dddddd',leg='#ffffff',hair='#2a1d17',shoe='#ffffff',hat=None,must=0),
'afs':dict(top='#fff8ea',top2='#e0d3b8',leg='#fff8ea',hair='#8a4b25',shoe='#4a2f1e',hat='safari',must=1.),
'ell':dict(top='#8a6a4a',top2='#6a4f36',leg='#5a5348',hair='#5a351f',shoe='#2b1d18',hat='boater',must=0,glass=1,vest='#e8d8b0'),
'chf':dict(top='#3a5aa6',top2='#22386e',leg='#2f4a8a',hair='#2a1d17',shoe='#17120f',hat='cap',must=1.,fat=1.32),
'cp1':dict(top='#5a80cc',top2='#2f4a8a',leg='#2f3f66',hair='#5a351f',shoe='#17120f',hat='cap',must=0),
'cp2':dict(top='#5a80cc',top2='#2f4a8a',leg='#2f3f66',hair='#2a1d17',shoe='#17120f',hat='cap',must=.7),
'bnk':dict(top='#3a4256',top2='#2a3040',leg='#4a4f63',hair='#d8d4cc',shoe='#17120f',hat='bowler',must=.9,vest='#c8433a'),
'bnk2':dict(top='#4f5a48',top2='#3a4434',leg='#4a4f45',hair='#8a4b25',shoe='#17120f',hat='bowler',must=0,glass=1,vest='#ffd23f'),
'oil':dict(top='#f4f1e6',top2='#d8d2c0',leg='#e8e2d0',hair='#2a1d17',shoe='#4a2f1e',hat=None,must=.9,vest='#3f9a86'),
'trd':dict(top='#3fae6a',top2='#2f8a52',leg='#5a5348',hair='#c4752e',shoe='#2b1d18',hat=None,must=0),
'kis':dict(top='#e85a48',top2='#b83f30',leg='#4a6a9a',hair='#8a4b25',shoe='#4a2f1e',hat='straw',must=.7),
'leo':dict(top='#b8324a',top2='#8a2236',leg='#6a4a2f',hair='#e8e2d4',shoe='#4a2f1e',hat='safari',hc='#7a2f5a',must=1.2),
'fan':dict(top='#e85a78',top2='#b83f58',skirt='#e85a78',hair='#6b3a22',shoe='#2b1d18',hat='boater',female=1),
'isl':dict(top='#ffd23f',top2='#e0a82a',skirt='#4fae5a',hair='#17120f',shoe='#4a2f1e',hat=None,female=1)})
DX,DY=.10,9.4
TK=lambda v,a,b:1 if a<v<b else 0
def Bird(K,x,y,z,S=.42,seed=0,tol=2.,sh=0,**k):t=K.t;K.X(x,y,z,lambda c:pakshi(c,S,t,seed,**k),tol=tol,sh=sh,ext=(-1.2,1.2,-1,1.2))
def flock(K,n,cx,cy,cz,rx=1.4,rz=.3,S=.26,seed=0,sp=.8):
    for j in range(n):q=K.v*sp+j*6.283/n+seed;Bird(K,cx+rx*math.cos(q),cy+.8*math.sin(q),cz+rz*math.sin(q*1.7+j),S*(.8+.3*((j*3)%4)/3),j+seed,face=-1 if math.sin(q)>0 else 1)
def plop(K,x,y,z0,z1,a,v,s=.09,d=.45):
    q=(v-a)/d
    if 0<q<1:K.X(x,y,z0+(z1-z0)*q*q,lambda c:drop(c,s),tol=3.)
    if 1<=q<1.8:K.X(x,y,z1,lambda c:[Cv(c).line([(.10*sd*(1+q*.4),.05),(.20*sd*(1+q*.4),.14)],.035,'#ffffff') for sd in(-1,1)],tol=3.)
def rain(K,v,a,n=22,y=6.6,w=1.9,top=3.1,kind='mix',tol=3.,al=1):
    for j in range(n):
        r_=random.Random(j*7+3);q=(v-a)*(.75+.35*r_.random())-r_.random()*1.1
        if q<0:continue
        z=top+.3-1.55*(q%2.1);x=-w+2*w*r_.random()+.10*wob_(v*3+j)
        if z>.1:
            if kind=='coin' or (kind=='mix' and j%2):K.X(x,y+1.2*r_.random(),z,lambda c,j=j:coin(c,.085,v*7+j),tol=tol)
            else:K.X(x,y+1.2*r_.random(),z,lambda c,j=j:cash(Cv(c),0,0,.62,25*wob_(v*4+j)),tol=tol)
def sweaty(K,x,y,z=1.72,n=1,seed=0):t=K.t;[K.X(x+.20*(-1)**j,y-.35,z,lambda c,j=j:sweat(c,t,seed+j,1.),tol=2.) for j in range(n)]
def twk(K,x,y,z,r=.6,n=4,s=1.5,sp=6):[K.X(x+r*math.cos(.5+j*6.283/n),y,z+r*.8*math.sin(.5+j*6.283/n),lambda c,j=j:spark(c,s*abs(wob_(K.v*sp+j*1.4)),'#fff6b0'),tol=3.) for j in range(n)]
def door(K,ang):
    a=R_D(ang);H=(DX+.60,DY-.20);E=(H[0]-1.18*math.cos(a),H[1]-1.18*math.sin(a))
    def dr(c,pr):
        k=Cv(c);P=lambda q,z:tuple(pr((H[0]+(E[0]-H[0])*q,H[1]+(E[1]-H[1])*q,z))[:2])
        k.path([P(0,.05),P(1,.05),P(1,2.38),P(0,2.38)],'#3f9a86',.045,True,False)
        for z0,z1 in((.25,1.05),(1.25,2.18)):k.path([P(.16,z0),P(.84,z0),P(.84,z1),P(.16,z1)],'#58b8a2',.026,True,False)
        q=P(.90,1.14);k.oval(q[0],q[1],.055,.055,'#ffd23f',.024)
    K.P3((H[0]+E[0])/2,(H[1]+E[1])/2,0,dr,tol=.6,ext=(-1.4,1.4,-.1,2.7),sh=.6,big=1.3)
def rk(K,x,y,s=1.,z=0,tol=.4,sh=1,**k):t=K.t;K.X(x,y,z,lambda c:rockf(c,s,t,**k),tol=tol,sh=sh,ext=(-.9,.9,-.1,1.2))
def Pl(K,x,y,z,s=1.,ang=0,tol=1.5,sh=0,**k):t=K.t;K.L.append(It(x,y,lambda c:(c.rotate(ang),plane(c,s,t,**k)),z=z,ext=(-2.6*s-.2,2.6*s+.2,-.6*s-.2,2.3*s+.5),tol=tol,sh=sh,big=1.6))
def Cr(K,x,y,s=1.,z=0,fn=None,**k):t=K.t;K.L.append(It(x,y,lambda c:(scar(c,s,t,**k),fn and fn(c)),z=z,ext=(-1.8,1.8,-.1,1.9),tol=.9,sh=1,big=1.4))
def table(c):
    k=Cv(c);[k.line([(q,0),(q,.62)],.10) or k.line([(q,0),(q,.62)],.052,'#b98350') for q in(-.78,.78)];k.path([(-.95,.62),(.95,.62),(.95,.74),(-.95,.74)],'#e0a860',.045,True,False);k.path([(-.95,.62),(.95,.62),(.90,.36),(-.90,.36)],'#ff8a5a',.040,True,False);[k.path([(-.90+.36*j,.62),(-.72+.36*j,.62),(-.74+.36*j,.37),(-.90+.36*j,.37)],'#ffffff',0,True,False) for j in range(5)]
def big(K,x,y,z,fn,e=8,tol=30.):K.L.append(It(x,y,fn,z=z,ext=(-e,e,-e*.3,e),tol=tol,sh=0,big=5))
def stage(s,f):
    t=f/FPS;v=t*SP;i=s.id;L=[];GL.clear();K=Kit(L,t,v);K.sid=i
    if i=='hook':
        g=v>2.45;flock(K,3,.1,8.2,2.55,1.5,.15,.30,1,1.1);Bird(K,-.10+.9*(max(0,v-1.75)),6.9,2.36+.4*max(0,v-1.9),.44,1,expr='joy' if v>1.55 else 'smug')
        K.Q('raj',-.30,7.25,176 if v<2.3 else 156,expr='happy' if v<1.95 else 'shock' if v<2.25 else 'joy',nod=-8*(v<1.95),arms={'l':(.36,.14,1.15),'r':(.36,.14,1.15)} if v<2.3 else {'l':(.10,.44,1.12),'r':(.34,.12,1.40)},seed=1,tol=.4)
        K.Q('bnk',1.0,7.1,206,expr='happy' if v<2.4 else 'joy',arms={'l':(.36,.1,.9),'r':(.14,.46,1.10)},hold={'r':lambda k,u,w,S:cash(k,u,w+.04,.9,10*wob_(v*6))},seed=2,tol=.4)
        K.X(.10,6.55,0,table,tol=.5,sh=1,ext=(-1.1,1.1,-.1,1));t_=K.t;[K.X(x,6.45,.73,lambda c,q=q:pile(c,q,t_,tiers=2),tol=.6) for x,q in((-.55,.52),(.68,.46),(.08,.60))]
        plop(K,-.10+.25,6.8,2.3,1.45,.55,v,.08);plop(K,-.30,6.9,2.30,1.78,1.70,v,.10,.24)
        v>1.94 and K.X(-.30,6.95,1.66,lambda c:pile(c,.36,t_,tiers=1),tol=1.)
        v>2.5 and [K.X(.25+.24*j,6.2,1.25+.5*hopz(U(v,2.5+.06*j,2.95+.06*j),1),lambda c,j=j:coin(c,.09,v*9+j),tol=3.) for j in range(3)]
    elif i=='amir':
        rn=v>4.3;x=.0;K.X(.0,7.05,0,lambda c:[coin(c.translate(0,0) or c,.0001)] and [ (c.save(),c.translate(-1.25+.25*(j%11)+.06*((j*7)%3),.05+.085*(j//11)*(1-abs(j%11-5)/7)+.03*((j*5)%3)),coin(c,.105,.3*((j*3)%5)),c.restore()) for j in range(44)],tol=.8,ext=(-1.6,1.6,-.1,.8))
        K.Q('raj' if v<3.75 else 'rajr',x,7.2,180+12*wob_(v*2),z=.20+.05*abs(wob_(v*7)),expr='happy' if v<3.8 else 'joy' if v>4.4 else 'smug',arms={'l':(.36,.12,.95),'r':(.36,.12,.95)} if v<3.75 else cheer(K.t,1),seed=1,tol=.6);poof(K,x,6.7,1.1,3.75,v,.9)
        rain(K,v,3.5,30);twk(K,.0,6.5,1.35,.95,5);[Bird(K,sd*1.05,7.7,1.95+.08*wob_(v*4+sd),.34,j,face=-sd,expr='joy') for j,sd in enumerate((-1,1))]
    elif i=='kangal':
        K.Q('gar',.0,6.9,180,expr='sad' if v<8.2 else 'shock',nod=8,head=6*wob_(v*3),arms={'l':(.44,.10,1.02),'r':(.44,.10,1.02)},seed=1,tol=.4);K.X(.0,6.62,0,lambda c:barrel(c,1.02),tol=.8,ext=(-.9,.9,0,1.5));[K.X(.45*(-1)**j+.12*wob_(v*3+j),6.3,1.15+.25*wob_(v*2+j*2)+.1*j,lambda c,j=j:moth(c,.10,K.t,j),tol=3.) for j in range(3)];sweaty(K,.05,6.6,1.76)
        v>7.5 and Bird(K,.92,7.3,0,.50,3,fly=0,face=-1,expr='smug',tol=.5,sh=1)
    elif i in('dweep','assi'):
        t_=K.t;i=='dweep' and v<12.4 and [big(K,-9+18*((v*.10+j*.23)%1),-7+2.5*j,8.5+1.2*wob_(v*1.3+j*2),lambda c,j=j:pakshi(c,1.7,t_,j,flap=7),4) for j in range(4)]
        if i=='dweep':
            g=pop(9.68,v);g>0 and v<12.35 and big(K,.0,-1.5,2.6+.45*abs(wob_(v*4)),lambda c:pin(c,8.2*g),9)
            if v>12.4:
                u=sm(U(v,12.45,12.9));tk=0;big(K,.0,13.5,-5.5+5.8*u,lambda c:(c.rotate(5*wob_(v*3)),bust(c,11.5,t_,1,'joy' if v>13.2 else 'happy',0,0,None,'#ff7f3a',0,'#2a1d17')),13)
                q=U(v,13.0,13.5);[big(K,sd*(9.8-1.4*q),-3,5.0,lambda c,sd=sd:Cv(c).path([(0,1.1),(0,.45),(sd*2.6,.45),(sd*2.6,-.45),(0,-.45),(0,-1.1),(-sd*1.7,0)],'#ffd23f',.24,True,False),5) for sd in(-1,1)] if q>0 else None
        else:
            u=sm(U(v,69.8,70.2));big(K,.0,13.0,-5.5+5.6*u,lambda c:(c.rotate(3*wob_(v*5)),bust(c,11.5,t_,1,'shock',0,0,None,'#ff7f3a',0,'#2a1d17')),13)
            for j in range(5):q=(v*1.3+j*.2)%1;big(K,-5+2.5*j,-1.5+1.4*wob_(j*3),2.0+2.2*q,lambda c,q=q:Cv(c).oval(0,0,.5+1.1*q,.4+.9*q,'#efe4c8',.10*(1-q)),3)
    elif i=='patthar':
        up=v>17.35;bn=sm(U(v,16.5,16.85))*(1-sm(U(v,17.05,17.4)))
        walk(K,'afs',[(14.0,-2.0,8.4),(16.2,-.05,6.9),(18.6,-.05,6.9)],face=176,expr='happy' if v<16.9 else 'shock' if v<17.6 else 'smug',nod=22*bn-4,lean=.55*bn,arms={'l':(.36,.12,.85),'r':(.12,.44,.45 if bn>.2 else .85)} if not up else {'l':(.36,.12,.85),'r':(.40,.24,1.42)},hold={'r':lambda k,u,w,S:(k.c.save(),k.c.translate(u,w+.02),rockf(k.c,.72,K.t,'happy' if v<18 else 'joy',seed=2),k.c.restore())} if up else None,seed=1)
        v<17.0 and rk(K,.38,6.45,.72,expr='happy',look=-.6,seed=2);not up and v>17 and rk(K,.32,6.4,.72,z=.55*U(v,17.0,17.35),sh=0,tol=2.,expr='shock',seed=2)
        up and twk(K,.42,6.3,1.75,.42,4,1.3);Bird(K,1.05,7.4,0,.56,4,fly=0,face=-1,expr='happy' if v<17.4 else 'shock',tol=.5,sh=1);flock(K,3,.0,9.5,3.0,1.8,.2,.26,2,.7)
    elif i=='darwaza':
        a=58+30*wob_((v-18.5)*4.2) if v<20.25 else 58+(76-58)*sm(U(v,20.25,20.5));door(K,a);pl=v>20.35
        walk(K,'afs',[(18.0,-.55,5.6),(19.5,-.42,7.2),(22.0,-.42,7.2)],face=150 if v>20.9 else 60,expr='angry' if v<20.2 else 'happy' if v<20.9 else 'joy',lean=.45*sm(U(v,20.0,20.3))*(1-sm(U(v,20.55,20.85))),arms={'l':(.36,.12,.85),'r':(.10,.42,1.02 if v<20 else .55)} if v<20.8 else {'l':(.16,.32,1.1+.09*wob_(v*17)),'r':(.16,.32,1.1-.09*wob_(v*17))},hold={'r':lambda k,u,w,S:(k.c.save(),k.c.translate(u,w),rockf(k.c,.72,K.t,'happy',seed=2),k.c.restore())} if not pl else None,seed=1)
        pl and rk(K,DX+.08,7.85,.80,expr='shock' if v<21.0 else 'sad',seed=2)
    elif i=='teen':
        door(K,76);rk(K,DX+.08,7.72,1.02,expr='sleepy' if (v<23.8) else 'sad',look=.7*wob_(v*1.7),seed=2,web=v>22.7)
        for j,(lk,a,d) in enumerate((('afs',21.5,1),('fan',22.4,-1),('ell',23.5,1))):x0=-2.2*d;x=x0+2.3*d*(v-a);abs(x)<2.4 and K.Q(lk,x,8.75,90*d,ph=v*7+j,w=1,expr='happy',seed=j+4,tol=.4)
        g=pop(21.9,v);K.X(-.40,6.9,1.28,lambda c:(c.scale(g,g),clockc(c,.17,v*5,v*30)),tol=4.);v>22.3 and zzz(K,DX+.30,7.2,.55,1,.09)
    elif i=='jaanch':
        door(K,76);rk(K,.12,6.95,.95,expr='shock' if v>26 else 'happy',look=-.5,seed=2)
        K.Q('ell',-.50,7.0,130,lean=.42,nod=18,expr='happy' if v<26.2 else 'shock',arms={'l':(.36,.16,.9),'r':(.08,.52,.80+.03*wob_(v*5))},seed=3,tol=.4);K.X(.10+.06*wob_(v*3),6.55,.40+.03*wob_(v*4),lambda c:(Cv(c).line([(-.22,.18),(-.42,.40)],.10),Cv(c).line([(-.22,.18),(-.42,.40)],.055,'#7a4a2a'),c.drawCircle(0,0,.30,skia.Paint(AntiAlias=True,Color=skia.Color(200,240,255,70))),Cv(c).oval(0,0,.30,.30,None,.075),Cv(c).oval(0,0,.30,.30,None,.032,skia.Color(255,210,63))),tol=3.)
        v>26.1 and K.X(-.36,6.4,1.80,lambda c:bulb(c,.62*pop(26.1,v)),tol=3.);K.Q('afs',1.05,8.2,215,expr='smug',arms={'l':(.20,.26,1.0),'r':(.20,.26,.95)},seed=1,tol=.4)
    elif i=='khazana':
        door(K,76);tk=TK(v,27.08,29.45);K.Q('ell',.0,6.7,180,expr='joy' if not tk else 'happy',talk=tk,jump=.16*hopz(U(v,27.1,27.5),1)+.03*abs(wob_(v*9)),arms={'l':(.24,.06,1.78),'r':(.24,.06,1.78)},seed=3,tol=.4);jj=.16*hopz(U(v,27.1,27.5),1)+.03*abs(wob_(v*9));rk(K,.0,6.45,1.0,z=1.92+jj,sh=0,tol=3.,expr='joy',seed=2)
        def rays(c):[Cv(c).line([(.50*math.cos(a),.50*math.sin(a)),((.70+.10*wob_(v*8+j))*math.cos(a),(.70+.10*wob_(v*8+j))*math.sin(a))],.07,'#ffe04a') for j,a in enumerate(np.linspace(-.4,3.54,9))]
        v>27.5 and K.X(.0,6.6,2.18+jj,rays,tol=3.,ext=(-1.2,1.2,-1,1.2));K.Q('afs',-.98,7.7,150,expr='shock',arms={'l':(.16,.16,1.40),'r':(.16,.16,1.40)},seed=1,tol=.4);K.Q('fan',1.0,7.8,210,expr='shock' if v<28.6 else 'joy',seed=5,tol=.4)
    elif i=='fos':
        g=pop(30.35,v);rk(K,.0,6.6,2.0,z=.02+.10*abs(wob_(v*7)),expr='happy' if v<30.3 else 'joy',seed=2,crown_=g);twk(K,.0,6.3,.75,.95,6,1.7);[Bird(K,sd*1.02,7.1,0,.60,j,fly=0,face=-sd,expr='joy' if v>30.4 else 'happy',tol=.5,sh=1) for j,sd in enumerate((-1,1))]
    elif i=='beet':
        h=U(v,31.4,34.2);t_=K.t;K.X(.0,7.3,0,lambda c:pile(c,.35+1.25*h,t_,face=v>34.0,expr='smug',tiers=3),tol=.8,sh=1,ext=(-1.3,1.3,-.1,1.7))
        for j in range(6):
            q=v*1.5+j*1.05;x=1.35*math.cos(q);Bird(K,x,7.2+.3*math.sin(q),2.35+.18*wob_(q*2),.40,j,face=-1 if math.sin(q)>0 else 1,expr=('happy','joy','smug')[j%3])
            a=31.35+.45*j;[plop(K,.55*math.cos(j*2.1+n),7.0,2.2,.45+.75*h*(1-.5*abs(math.cos(j*2.1+n))),a+n*1.35,v,.10) for n in range(2)]
        v>34.0 and K.Q('raj',-1.08,7.0,150,expr='joy',arms=cheer(t,1),seed=1,tol=.4)
    elif i=='khaad':
        g=sm(U(v,36.6,37.7));t_=K.t;jn=v>37.6
        for j,(x,y) in enumerate(((-.98,7.35),(.98,7.35),(.40,7.75),(-.42,7.8))):K.X(x,y,0,lambda c,j=j:tplant(c,max(.10,min(1,g*1.12-.06*j)),t_,j),tol=.7,sh=1,ext=(-1,1,-.1,2.2))
        K.Q('kis',.0,6.7,180 if v<36.0 or jn else 180+40*wob_((v-36)*4),expr='happy' if v<36.6 else 'shock' if not jn else 'joy',jump=.08*abs(wob_(v*8))*jn,arms={'l':(.34,.18,.85),'r':(.44,.22,1.0+.15*wob_(v*9))} if v<36.7 else {'l':(.40,.12,1.35),'r':(.40,.12,1.35)},hold={'l':lambda k,u,w,S:mbag(k,u,w-.12,.72,'#f6f0de')} if v<36.7 else None,seed=1,tol=.4)
        if 35.4<v<36.8:
            for j in range(12):q=((v-35.4)*1.8+j/12)%1;K.X((-1 if j%2 else 1)*(.35+.65*q),6.7,1.0+.35*q-1.1*q*q,lambda c:Cv(c).oval(0,0,.035,.035,'#ffffff',.014),tol=3.)
        jn and twk(K,.0,6.4,1.5,1.15,6)
    elif i=='daud':
        for j,(lk,x,dy,it) in enumerate((('bnk',-.55,0,0),('trd',.45,.5,1),('fan',1.35,1.3,0),('bnk2',-1.45,1.2,1),('kis',.0,2.0,1),('ell',-.75,2.7,0),('w3',.95,2.9,1))):
            y=10.4+dy-1.9*(v-38.4);K.Q(lk,x,y,180,ph=v*11.5+j*1.3,w=1,run=True,expr=('joy','happy','shock')[j%3],arms={'l':(.36,.14,1.45+.08*wob_(v*12+j)),'r':(.36,.14,1.45+.08*wob_(v*12+j+2))},hold={'r':(lambda k,u,w,S:cash(k,u,w+.08,.9,15*wob_(v*9))) if it==0 else (lambda k,u,w,S:mbag(k,u,w+.12,.8))},seed=j,tol=.4)
        flock(K,4,.0,10.5,3.1,2.0,.2,.30,3,1.)
    elif i=='podium':
        a=v>42.1;b=v>43.7;K.X(.0,7.35,0,lambda c:podium(c,1.0),tol=.7,sh=1,ext=(-1.4,1.4,-.1,.9))
        q=U(v,41.0,41.5);K.Q('rajr',-.80,7.22,176,z=.42*min(1,q*1.6)+hopz(q,.35),expr='happy' if v<41.5 else 'joy',arms=cheer(t,1),jump=.05*abs(wob_(v*8))*(q>=1),seed=1,tol=.6);K.Q('trd',.80,7.22,184,z=.30,expr='sad' if v<43 else 'shock',arms={'l':(.36,.1,.85),'r':(.36,.1,.85)},seed=5,tol=.6)
        if b:q=U(v,43.7,44.15);K.Q('oil',.12,7.22,180,z=.66*min(1,q*1.6)+hopz(q,.30),expr='smug' if v<44.8 else 'happy',arms={'l':(.36,.12,.9),'r':(.36,.12,1.45+.07*wob_(v*9))},seed=6,tol=.8);K.X(-.30,7.05,.66*min(1,q*1.6)+hopz(q,.30),lambda c:odrum(c,.86),tol=1.)
        rain(K,v,42.0,18,6.5,2.0,3.2,'coin');[K.X(-1.9+.42*j,6.4,3.0-((v*.8+j*.37)%1)*2.4,lambda c,j=j:(c.rotate(j*40+v*200),Cv(c).path([(-.05,-.03),(.05,-.03),(.05,.03),(-.05,.03)],('#ff5a6a','#5fc0f0','#7fd84a')[j%3],.013,True,False)),tol=3.) for j in range(10) if v>41.6]
    elif i=='maza':
        w=wob_(v*8.5);K.Q('rajr',.10*w,6.7,180+14*w,lean=.05,head=12*w,jump=.07*abs(w),expr='joy' if v>46.8 else 'smug',arms={'l':(.36,.16,1.20+.25*w),'r':(.36,.16,1.20-.25*w)},seed=1,tol=.4)
        for j,sd in enumerate((-1,1)):K.Q(('isl','trd')[j],sd*.88,7.6,180-16*w,head=-10*w,jump=.06*abs(wob_(v*8.5+1)),expr='joy',arms={'l':(.30,.2,1.3+.2*wob_(v*8.5+j)),'r':(.30,.2,1.3-.2*wob_(v*8.5+j))},seed=j+3,tol=.4)
        [K.X(-1.15+.58*j,6.3,2.05+.12*wob_(v*5+j)+.10*(j%2),lambda c,j=j:note(c,1.0,('#ffd23f','#ff7a9a','#5fc0f0')[j%3]),tol=3.) for j in range(5)]
    elif i=='saat':
        P=[(-1.9,10.0,0,.50),(1.7,10.2,0,.50),(-.3,12.2,0,.52),(2.9,12.6,0,.52),(-3.0,12.8,0,.52)]
        for j,(x,y,z,s_) in enumerate(P):
            a=48.0+.42*j;q=sm(U(v,a,a+.75));q>0 and Pl(K,x+(1-q)*-4.5,y,2.6*(1-q),s_,ang=6*(1-q)*q*4*0-7*(1-q)*(q<1),sh=.7 if q>=1 else 0,col1=('#3f8fe0','#e8583a','#4fae5a','#a85ac8','#f0a82e')[j],prop=q<1)
        for j in range(2):x=-4.5+3.1*(v-49.3-.55*j);v>49.0 and Pl(K,x,13.5,4.6-.9*j,.62,col1=('#e85a8a','#3fb8b0')[j],tol=30.)
        K.Q('rajr',.35,7.0,172 if v<49.4 else 188,expr='joy',jump=.07*abs(wob_(v*8)),arms=cheer(t,1),seed=1,tol=.5)
    elif i=='khali':
        x=-2.4+1.75*(v-50.9);Pl(K,x*.55,8.6,2.0+.10*wob_(v*4),.92,ang=2*wob_(v*3),tol=30.,who={2:dict(seed=1,expr='sad',top='#ff7f3a',hair='#2a1d17')})
        for j in range(5):q=((v*1.4+j*.2)%1);K.X(1.8-3.8*q,8.9,1.9+.42*j,lambda c:Cv(c).line([(-.32,0),(.32,0)],.045,'#ffffff'),tol=30.)
        K.Q('cp1',.75,7.9,170,expr='happy',nod=-16,arms={'l':(.36,.1,.85),'r':(.34,.12,1.5+.08*wob_(v*10))},seed=4,tol=.4)
    elif i=='gaadi':
        x=float(np.interp(v,[53.0,54.7,60],[-3.6,.30,.30]));mv=v<54.7;Cr(K,x,7.75,.88,roll=-x*4,bow=1);mv and K.X(x-1.5,7.5,.0,lambda c:dustc(c,K.t,.9,1,6,.8),tol=.8,ext=(-1,1,-.1,1.2))
        K.Q('chf',-.80,6.75,150 if v<54.8 else 158,expr='happy' if v<54.5 else 'joy',jump=.07*abs(wob_(v*8))*(v>54.5),arms={'l':(.16,.32,1.1+.09*wob_(v*16)),'r':(.16,.32,1.1-.09*wob_(v*16))},seed=2,tol=.4)
        K.Q('cp2',1.45,8.5,205,expr='joy' if v>54.6 else 'shock',arms={'l':(.36,.1,.9),'r':(.34,.12,1.5)},seed=5,tol=.4);v>54.7 and twk(K,.35,6.9,.85,1.0,5,1.7)
    elif i=='ghusna':
        sq=.05*abs(wob_(v*13));t_=K.t;Cr(K,.06,7.2,.98,z=.03*abs(wob_(v*17)),sq=sq,fn=lambda c:(c.translate(-.06,.86),stuck(c,t_,.90)))
        [K.X(sd*.55-.0,6.6,1.55+.12*j,lambda c,sd=sd,j=j:Cv(c).line([(0,0),(sd*.14,.08+.03*j)],.045,'#ffffff'),tol=3.) for sd in(-1,1) for j in range(2) if (v*4)%1<.6]
        for j,(lk,x,d) in enumerate((('cp1',-1.12,140),('cp2',1.16,220))):K.Q(lk,x,8.4,d,expr='shock',arms={'l':(.16,.16,1.42),'r':(.16,.16,1.42)},seed=4+j,tol=.4)
    elif i=='dhakka':
        tk=TK(v,57.66,59.15);p_=abs(wob_(v*9));K.Q('chf',.0,7.45,180,z=.06+.03*p_,expr='sad' if v<58.9 else 'angry',talk=tk,lean=.03*wob_(v*9),nod=2,arms={'l':(.46,.16,1.02+.05*wob_(v*18)),'r':(.46,.16,1.02-.05*wob_(v*18))},seed=2,tol=.6);Cr(K,.0,7.0,1.08,z=.02*p_,sq=.04+.05*p_)
        for j,sd in enumerate((-1,1)):K.Q(('cp1','cp2')[j],sd*(1.08-.05*p_),7.25,180+sd*-1*-62 if False else (100 if sd<0 else 260),lean=.34+.07*p_,expr='angry',ph=v*6,w=.4,arms={'l':(.12,.44,1.15),'r':(.12,.44,1.15)},seed=4+j,tol=.4);sweaty(K,sd*.95,7.,1.62,1,j)
        sweaty(K,.10,6.9,1.86,2)
    elif i=='natak':
        K.X(.85,8.4,0,lambda c:flysk(c,1.12),tol=.6,ext=(-.8,.8,-.1,1.8));K.Q('leo',-.25,7.7,170 if v<60.6 else 180+20*wob_(v*3),expr='smug' if v<60.6 else 'joy',lean=.04*wob_(v*4),arms={'l':(.36,.12,.95),'r':(.36,.24,1.35+.18*wob_(v*7))},hold={'r':lambda k,u,w,S:pbrush(k,u,w,-20+20*wob_(v*7),.9)} ,seed=6,tol=.4)
        v>60.5 and rain(K,v,60.4,20,7.0,1.7,3.0,'mix')
    elif i=='mehman':
        x=1.9-1.25*(v-61.9);W=[('happy','#ff7f3a','#2a1d17'),('joy','#ffd23f','#5a351f'),('shock','#4fae5a','#2a1d17'),('joy','#e85a78','#6b3a22'),('smug','#3f7fd8','#c4752e'),('happy','#b06ad0','#2a1d17')]
        Pl(K,x*.5,8.6,1.95+.12*wob_(v*7),.98,face=-1,ang=3*wob_(v*7),tol=30.,who={j:dict(seed=j,expr=e,top=a,hair=h,dy=.02+.05*abs(wob_(v*8+j))) for j,(e,a,h) in enumerate(W)})
        t_=K.t;[K.X(x*.5-.75+.62*j,8.5,3.12+.12*wob_(v*7)-.05*j,lambda c,j=j:(c.scale(-1,1) if False else None,bust(c,.62,t_,j+7,'joy' if j else 'shock',0,0,None,('#ff9a3a','#5fc0f0','#7fd84a')[j],0,('#2a1d17','#5a351f','#c4752e')[j])),tol=30.) for j in range(3) if v>62.4]
        for j in range(5):q=((v*1.4+j*.2)%1);K.X(-1.8+3.8*q,8.9,1.9+.42*j,lambda c:Cv(c).line([(-.32,0),(.32,0)],.045,'#ffffff'),tol=30.)
        K.Q('isl',-.75,7.9,184,expr='joy',nod=-14,arms={'l':(.36,.1,.85),'r':(.34,.12,1.5+.08*wob_(v*10))},seed=3,tol=.4)
    elif i=='band':
        hit=v>65.35;cl=sm(U(v,65.9,66.65));K.Q('leo',.0,7.8,180,expr='joy' if not hit else 'shock' if v<65.9 else 'sad',arms={'l':(.44,.14,1.25),'r':(.44,.14,1.25)} if v<65.9 else {'l':(.36,.1,.85),'r':(.36,.1,.85)},seed=6,tol=.4)
        q=U(v,64.95,65.35);0<q<1 and K.X(1.2*(1-q)+.05,7.3-1.6*(1-q),1.1+.62*q+.35*hopz(q,1),lambda c:Cv(c).oval(0,0,.12,.11,'#f0412e',.036),tol=5.);hit and K.X(.02,7.35,1.74,lambda c:Cv(c).path([((.17 if j%2 else .09)*math.cos(j*.63),(.15 if j%2 else .08)*math.sin(j*.63)-.03) for j in range(10)],'#f0412e',.026),tol=2.)
        t_=K.t;[K.L.append(It(0,7.2,lambda c,sd=sd:drape(c,2.95*cl,3.6,sd,t_),z=0,ext=(-3.,3.,-.1,3.8),tol=3.,sh=0,big=1.5)) for sd in(-1,1)] if cl>0 else None
        if v>66.62:K.X(.0,6.8,1.55,lambda c:(c.scale(pop(66.6,v),pop(66.6,v)),cross(c,1.9)),tol=5.)
    elif i=='khatm':
        dg=v<68.6;w=wob_(v*7);K.Q('raj',-.15,6.9,160 if dg else 178,lean=.30+.14*w if dg else 0,expr='happy' if v<68 else 'sad' if v>69.0 else 'shock',arms={'l':(.10,.42,.95+.1*w),'r':(.10,.40,.72+.1*w)} if dg else {'l':(.44,.14,1.15),'r':(.44,.14,1.15)},seed=1,tol=.4)
        dg and K.X(.25,6.55,.62+.10*w,lambda c:spade(Cv(c),0,0,28+10*w,.95),tol=2.);not dg and K.X(.62,7.0,.72,lambda c:spade(Cv(c),0,0,0,.95),tol=2.)
        dg and [K.X(.62+.12*j+.3*((v*2+j*.3)%1),6.5,.15+.8*hopz((v*2+j*.3)%1,1),lambda c,j=j:Cv(c).oval(0,0,.05,.045,'#e8dabc',.020),tol=3.) for j in range(4)]
        K.X(.55,6.6,.0,lambda c:Cv(c).path([(-.42,0),(-.25,.10),(.0,.04),(.25,.10),(.42,0),(.0,-.05)],'#8a765a',.036),tol=.6)
        sweaty(K,-.10,6.6,1.74,2);v>68.9 and K.X(.0,6.4,2.12,lambda c:qmark(c,1.5*pop(68.9,v)),tol=3.);Bird(K,-1.02,7.6,0,.52,3,fly=0,expr='sad' if False else 'shock',tol=.5,sh=1)
    elif i=='saaf':
        K.Q('rajr' if v<72.35 else 'raj',.0,6.7,180,expr='shock' if v<72.8 else 'sad',nod=8,arms={'l':(.10,.36,1.02),'r':(.10,.36,1.02)},seed=1,tol=.4);poof(K,.0,6.3,1.0,72.35,v,.8);K.X(.0,6.3,.84,lambda c:(c.rotate(180*sm(U(v,72.45,72.75))),mbag(Cv(c),0,0,.82)),tol=3.)
        for j in range(3):q=max(0,v-72.8-.15*j);q>0 and K.X(.25*wob_(v*4+j*2)+.2*(j-1),6.1,.9+.8*q,lambda c,j=j:moth(c,.11,K.t,j),tol=3.)
        [K.X((-1)**j*(.5+1.3*((v-71.8)*.9+j*.1)%2),6.6,1.6+.7*((v-71.8)*.8+j*.13)%1.6,lambda c,j=j:cash(Cv(c),0,0,.55,20*wob_(v*6+j)),tol=4.) for j in range(6) if v<72.9]
    elif i=='karz':
        go=max(0,v-74.6);x=.30-.24*go;Pl(K,x,8.9,.0,.92,face=-1,prop=0,tol=1.5,sh=1,ang=.8*wob_(v*9)*(go>0))
        hx=x-1.85
        for j,(lk,dx) in enumerate((('bnk',-.42),('bnk2',-1.0))):K.Q(lk,x-1.55*.62+dx*.75-.05,7.7+.15*j,258 if v>74.4 else 200,lean=.30*(go>0),ph=v*6+j*2,w=.7*(go>0),expr='smug' if v<76 else 'happy',arms={'l':(.10,.42,1.0),'r':(.10,.42,.95)} if v>74.4 else {'l':(.36,.1,.9),'r':(.36,.1,.9)},seed=j+5,tol=.4)
        go>0 and K.X(x-1.2,7.6,1.02,lambda c:(Cv(c).line([(-.75,.0),(.0,-.05),(.52,-.10)],.075),Cv(c).line([(-.75,.0),(.0,-.05),(.52,-.10)],.036,'#e0b46a')),tol=3.)
        cr=v>75.2;K.Q('raj',x+1.62 if v>74.9 else 1.35,7.8,262 if cr else 220,lean=.42*cr,ph=v*5,w=.6*cr,expr='shock' if v<75.2 else 'sad',arms={'l':(.10,.46,1.18),'r':(.10,.46,1.10)} if cr else {'l':(.16,.16,1.42),'r':(.16,.16,1.42)},seed=1,tol=.4)
        cr and [K.X(x+1.5+.3*((v*1.6+j*.33)%1),7.3,1.72+.12*wob_(j)-.5*((v*1.6+j*.33)%1)**2,lambda c,j=j:Cv(c).oval(0,0,.045,.065,'#7fd0ff',.018),tol=3.) for j in range(4)]
        Bird(K,x+.55,8.6,1.18,.46,2,fly=0,face=-1,expr='shock' if v<76 else 'smug',tol=4.) if False else None
    elif i=='hunar':
        b=v>80.3;q=sm(U(v,80.4,81.2));s_=.72+.48*q;t_=K.t;K.X(.42-.02*q,6.75,0,lambda c:piggy(c,s_,t_,'happy' if v<79.4 else 'joy',0,.05*abs(wob_(v*7))),tol=.5,sh=1,ext=(-1.1,1.1,-.1,1.5))
        K.Q('raj',-.52-.18*q,6.8,140 if not b else 160,expr='happy' if v<81.3 else 'joy',lean=.12 if not b else 0,arms={'l':(.36,.12,.85),'r':(.08,.48,1.12)} if not b else {'l':(.36,.12,1.42+.08*wob_(v*9)),'r':(.10,.44,1.15)},seed=1,tol=.4)
        for j in range(5):a=78.7+.5*j;r_=U(v,a,a+.4);0<r_<1 and K.X(-.06+(.46)*r_,6.4,1.12+.42*hopz(r_,1)-(1.12-.62*s_-.10)*r_*r_,lambda c,j=j:coin(c,.10,v*9),tol=4.)
        v>81.3 and twk(K,.3,6.3,.95,.95,5,1.6);K.X(1.12,7.6,0,lambda c:tplant(c,.8,t_,2),tol=.7,sh=1,ext=(-1,1,-.1,2.2));Bird(K,-1.25,7.6,0,.52,5,fly=0,expr='happy',tol=.5,sh=1)
    elif i=='end':
        b=lambda j:.06*abs(wob_(t*8+j));K.Q('raj',.0,6.7,180,expr='joy',jump=b(0),arms=cheer(t,1),seed=1,tol=.4);K.Q('chf',-.92,7.3,166,expr='joy',jump=b(1),arms=cheer(t,2),seed=2,tol=.4);K.Q('ell',.92,7.3,194,expr='joy',jump=b(2),arms=cheer(t,3),seed=3,tol=.4);rk(K,.46,6.25,.70,expr='joy',seed=2,crown_=1);Bird(K,-.48,6.3,0,.46,4,fly=0,expr='joy',tol=.5,sh=1);flock(K,3,.0,9.4,3.0,1.8,.2,.26,2,.7)
        w_=pop(82.7,v);w_>0 and K.X(.0,5.3,2.14,lambda c:(c.scale(w_*.74,w_*.74),c.rotate(3*wob_(t*7)),subs(c)),tol=3.)
    return L
_d=('day',420,(1.04,1.02,.95),1.,.42,1)
CFG={s.id:_d for s in SH}
CFG.update({'khazana':_d+((3.4,.5),),'jaanch':_d+((3.4,.5),),'hunar':_d+((3.4,.5),),'maza':_d+((3.4,.5),)})
for q in('natak','band'):CFG[q]=('dark',120,(1.05,1.0,.97),1.05,0,0)
BLOB=set(('natak','band'))
