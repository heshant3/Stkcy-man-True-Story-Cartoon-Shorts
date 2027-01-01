import sys,os;sys.path.insert(0,'../eng')
from mixlib import *
music('fun',-23.5)
for s in SH:
    if s.set in('tat','dweep','dweep2'):seg(S_['sea'],s.v0,s.v1,-22,2)
    elif s.set!='manch':seg(S_['meadow'],s.v0,s.v1,-20,2)
for s in SH[1:]:add(whoosh(.5),v(s.v0)-.12,-10)
ding=lambda a,n=4,g=-4,b=1046:[add(bell(b+165*j),v(a+.08*j),g,.002,.4) for j in range(n)]
def run(a,b,p=.30,g=-6):[add(thud(105+12*(j%2),.35),v(q),g) for j,q in enumerate(np.arange(a,b,p))]
chirp=lambda a,g=-6,n=3:[add(tone([(1900+260*(j%2),1),(2900,.3)],.12,16,.10),v(a+.11*j),g,.004,.05) for j in range(n)]
splat=lambda a,g=0:(add(pop(260),v(a),g,.001,.05),add(swish(.16),v(a),g-3))
horn=lambda a,g=-2:[add(tone([(392,1),(494,.7),(784,.3)],.26,5,.15),v(a+.3*j),g,.01,.08) for j in range(2)]
chirp(.2);splat(1.0,1);splat(1.94,3);ding(2.5,3,-6,1318)
ding(3.75,6,-4);[add(clank(2300+130*(j%4)),v(4.2+.17*j),-10,.001,.05) for j in range(13)];seg(S_['brass'],4.3,6.3,-15)
add(tone([(196,1),(185,.8)],.8,2.4,.14),v(6.9),0);add(tone([(147,1),(139,.8)],1.0,2.0,.14),v(7.6),0);cut('flies',7.0,1.7,-14)
add(pop(620),v(9.68),1,.001,.04);add(swish(.5),v(12.45),1);add(pop(500),v(13.0),0,.001,.04);chirp(9.2,-10)
run(14.4,16.2,.34,-8);add(pop(420),v(16.9),0,.001,.04);ding(17.5,4,-7,1318)
[add(tone([(130+20*(j%2),1),(270,.4)],.45,4,.10),v(18.8+.75*j),-3,.1,.2) for j in range(2)];add(thud(90,.9),v(20.38),3);add(thud(120,.6),v(20.5),1)
[add(clank(1500 if j%2 else 1250),v(21.95+.35*j),-10,.001,.03) for j in range(9)];add(tone([(233,1),(220,.8)],.6,3,.10),v(24.4),-2)
add(pop(700),v(26.1),1,.001,.04);ding(26.15,2,-8,1568)
add(thud(150,1.),v(27.1),3);ding(27.5,7,-3);[add(tone([(880+220*j,.5)],.5,4,.06),v(28.8+.07*j),-4) for j in range(4)]
ding(30.35,4,-4,1174);seg(S_['brass'],30.3,31.2,-14)
[splat(31.65+.42*j,-1) for j in range(8)];chirp(32.0,-9,4);chirp(33.4,-9,4);add(pop(380),v(34.05),0,.001,.04)
[add(swish(.2),v(35.6+.3*j),-6) for j in range(4)];add(tone([(260,1),(390,.5)],1.0,1.2,.10),v(36.6),0,.4,.2);[add(pop(520+70*j),v(37.05+.12*j),-2,.001,.03) for j in range(6)];ding(37.7,4,-6)
run(38.5,40.85,.12,-6);seg(S_['crowd'],38.4,40.9,-17)
add(thud(110,.7),v(41.5),1);seg(S_['brass'],41.6,43.6,-15);add(thud(80,.9),v(44.15),3);ding(44.3,3,-7,784);seg(S_['crowd'],42.0,45.6,-19)
[add(clank(900 if j%2 else 1300),v(45.8+.36*j),-8,.001,.05) for j in range(6)];seg(S_['laugh'],46.7,47.8,-18)
seg(S_['rocket'],47.9,53.0,-26,1)
[add(thud(120,.6),v(48.75+.42*j),0) for j in range(5)];[add(pop(600+80*j),v(48.75+.42*j),-3,.001,.03) for j in range(5)];ding(50.8,3,-9)
add(tone([(196,1),(185,.8)],.7,2.4,.12),v(52.2),-1)
seg(S_['mower'],53.05,54.7,-12,1);horn(53.9);ding(54.75,5,-5)
[add(clank(480+60*(j%2)),v(56.1+.24*j),-7,.001,.05) for j in range(6)];[add(tone([(240-14*j,1),(480,.3)],.18,8,.12),v(56.2+.28*j),-3) for j in range(5)]
[add(thud(95,.8),v(57.7+.35*j),1) for j in range(5)];[add(tone([(120+15*j,1),(240,.4)],.3,4,.12),v(57.75+.35*j),-2,.05,.1) for j in range(4)]
seg(S_['crowd'],59.4,61.9,-20);ding(60.6,3,-7,1318);[add(clank(2300+130*(j%4)),v(60.9+.13*j),-11,.001,.05) for j in range(8)]
seg(S_['rocket'],62.0,64.7,-25,1);seg(S_['laugh'],62.6,64.6,-19);[add(pop(520+60*j),v(62.4+.12*j),-3,.001,.03) for j in range(3)]
splat(65.35,4);add(swish(.8),v(65.9),2);add(thud(66,1.),v(66.6),4)
[add(clank(700),v(67.35+.42*j),-6,.001,.05) for j in range(3)];[add(swish(.22),v(67.4+.42*j),-4) for j in range(3)];add(tone([(220,1),(207,.8)],.7,2.6,.14),v(68.75),0)
[add(clank(520+50*(j%3)),v(69.95+.17*j),-9,.001,.05) for j in range(11)];add(thud(70,.8),v(70.1),1)
add(pop(420),v(72.35),1,.001,.05);cut('flies',72.8,.7,-12);add(tone([(165,1),(155,.8)],.8,2.2,.14),v(72.85),0)
[add(tone([(150-10*(j%2),1),(300,.4)],.5,3,.10),v(74.7+.6*j),-3,.1,.2) for j in range(6)];run(74.7,78.2,.36,-8);add(tone([(262,1),(247,.8)],.9,2.0,.12),v(76.3),-1)
[(add(clank(2600+120*j),v(79.08+.5*j),-5,.001,.05),add(pop(700+50*j),v(79.08+.5*j),-4,.001,.03)) for j in range(5)];cut('pig',80.5,1.0,-12);ding(81.3,5,-5)
add(pop(600),v(82.7),-3,.001,.03);add(bell(1568),v(82.75),-6,.002,.3);seg(S_['crowd'],82.4,85.2,-22);chirp(83.4,-9)
finish()
