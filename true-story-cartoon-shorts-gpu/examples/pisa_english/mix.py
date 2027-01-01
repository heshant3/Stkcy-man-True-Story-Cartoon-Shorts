import sys,os;sys.path.insert(0,'../eng')
from mixlib import *
music('sneaky',-23.5)
for s in SH:seg(S_['meadow'],s.v0,s.v1,-20,2)
for s in SH[1:]:add(whoosh(.5),v(s.v0)-.12,-10)
ding=lambda a,n=4,g=-4,b=1046:[add(bell(b+165*j),v(a+.08*j),g,.002,.4) for j in range(n)]
creak=lambda a,L=.5,f=110,g=0:add(tone([(f,1),(f*1.03,.8),(f*2.1,.4)],L,3,.16),v(a),g,.05,.15)
sq=lambda a,f=90,g=0:add(tone([(f,1),(f*1.6,.5)],.22,9,.32),v(a),g)
bells=lambda a,g=-6:[add(tone([(f,1),(f*2.4,.5),(f*3.1,.3)],1.6,2.2,.12),v(a+.22*j),g) for j,f in enumerate((523,659,784))]
creak(.5,.6);creak(1.9,.4);ding(4.05,5,-4);bells(.05,-10)
[add(clank(1500+90*(j%3)),v(5.6+.42*j),-8,.001,.03) for j in range(10)];add(thud(80,.9),v(6.9),2);add(thud(90,.9),v(9.05),2);ding(9.3,3,-8)
[sq(10.4+.55*j,80+14*(j%3)) for j in range(6)];[add(pop(300+60*(j%4)),v(10.8+.42*j),-5,.001,.03) for j in range(7)];add(pop(560),v(12.35),0,.001,.04)
add(thud(80,.9),v(15.1),3);[sq(15.75+.16*j,100-9*j,2) for j in range(4)];creak(15.8,.8,98,2);add(tone([(300,1),(290,.5)],.6,3,.12),v(16.0),-2)
seg(S_['brass'],16.9,18.4,-16);[add(thud(95,.6),v(16.9+.24*j),-2) for j in range(7)];[add(clank(1900),v(17.0+.48*j),-10,.001,.03) for j in range(4)]
[add(tone([(130,1),(195,.5),(262,.2)],.55,3,.12),v(a),0,.2,.2) for a in(19.6,20.4)];cut('hens',18.7,1.6,-12)
[sq(21.5+.4*j,70+6*j,-1) for j in range(4)];[add(pop(900-50*j),v(21.7+.22*j),-7,.001,.02) for j in range(6)]
creak(23.7,1.,92,2);add(swish(.6),v(24.2),1);add(thud(52,1.3),v(24.85),6);add(puffs(),v(24.9),4);add(swish(.3),v(25.25),1)
add(clank(1600),v(26.4),-7);ding(27.9,4,-4,1318)
[(add(thud(95-6*j,.8),v(28.98+.42*j),2),add(pop(420+60*j),v(28.98+.42*j),-3,.001,.03)) for j in range(5)];ding(30.7,3,-7)
creak(32.5,.7,120,1);add(swish(.4),v(32.7),0);add(pop(520),v(33.2),0,.001,.04)
[creak(34.3+.6*j,.4,110-9*j,1) for j in range(3)]
add(swish(.4),v(37.3),0);add(thud(110,.7),v(37.9),2);add(clank(520),v(38.35),4);add(thud(70,1.),v(38.35),3)
[(add(thud(62+3*(j%3),1.),v(39.9+.27*j+.20),2),add(clank(420+30*(j%3)),v(39.9+.27*j+.20),-6)) for j in range(9)]
creak(42.8,.5,88,1);creak(43.7,.5,82,1)
ding(45.0,3,-6,1318)
def drill(a,b,g=-6):
    L=(b-a)/1.13;t_=np.arange(int(L*SR))/SR;n=np.random.RandomState(5).randn(len(t_));y=(np.sign(np.sin(2*np.pi*78*t_))*.35+.35*np.convolve(n,np.ones(6)/6,'same'))*.10*(.8+.2*np.sin(2*np.pi*11*t_))*np.clip(t_/.1,0,1);add(np.stack([y,y],1).astype(np.float32),v(a),g,.05,.2)
drill(45.9,47.6,-5);drill(47.8,50.9,-13)
[add(pop(300+20*(j%3)),v(48.3+.40*j),-6,.001,.03) for j in range(7)];[add(tone([(196*(1+.2*(j%2)),1)],.16,10,.14),v(48.5+.38*j),-2) for j in range(6)]
creak(51.4,1.2,105,1);add(thud(60,.8),v(53.0),2);ding(53.1,6,-3);seg(S_['crowd'],53.1,54.8,-17)
add(pop(520),v(55.75),0,.001,.04);add(pop(420),v(56.35),0,.001,.04)
creak(57.5,.3,130,-1);ding(59.0,3,-9)
[(add(clank(3200),v(a),-6)) for a in(60.05,60.75,61.45)];ding(61.45,3,-4,1318)
ding(62.6,5,-6);bells(63.0,-9)
def rum(a,b,g=0):
    L=(b-a)/1.13;t_=np.arange(int(L*SR))/SR;n=np.random.RandomState(8).randn(len(t_));y=np.convolve(n,np.ones(260)/260,'same')*3.0*(.7+.3*np.sin(2*np.pi*7*t_))*np.clip(t_/.1,0,1);add(np.stack([y,y],1).astype(np.float32),v(a),g,.05,.3)
rum(64.2,66.35,-3);[add(thud(58,1.),v(a),4) for a in(64.4,64.85,65.3,65.75)];[add(clank(2400),v(a+.05),-9,.001,.03) for a in(64.4,64.85,65.3,65.75)]
[sq(66.6+.4*j,100+12*j,-3) for j in range(4)];ding(67.3,3,-8,784)
creak(69.1,.4,115,-1);rum(69.8,72.8,-9);[sq(69.9+.36*j,84+10*(j%2),-4) for j in range(8)]
add(swish(.3),v(74.3),1);ding(74.6,3,-3,1568);seg(S_['brass'],74.3,75.4,-13)
bells(75.6,-7);seg(S_['crowd'],75.7,79.0,-23);add(pop(600),v(75.8),-3,.001,.03);add(bell(1568),v(75.85),-6,.002,.3)
finish()
