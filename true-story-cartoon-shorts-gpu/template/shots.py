# scenes and cameras. times are seconds of the ORIGINAL voice (vo.mp3); SP speeds the voice up in the final mix (1.0 - 1.15)
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','eng'))
from shotlib import *
SP=1.0
# (scene id, set name, start, end, [(0,(camera x,y,z),(look at x,y,z),field of view), ... (1,...)], dict(step=frames between 3D pictures))
S=[
('hook','lawn',0,3.75,[(0,(1.1,2.0,.70),(.0,7.0,.80),52),(1,(-.1,2.6,1.10),(.0,7.0,.95),48)],dict(step=10)),
('salami','lawn',3.75,7.25,[(0,(-1.7,1.4,1.7),(.0,8.0,1.0),56),(1,(.1,1.9,1.25),(.0,7.4,1.0),54)],dict(step=10)),
('end','street',7.25,12.0,[(0,(.5,2.0,1.2),(.0,7.0,1.15),56),(1,(.0,2.2,1.35),(.0,7.0,1.20),54)],dict(step=12)),
]
SH=build(S,SP);NF=SH[-1].f1
GREEN=('lawn',)                                   # sets with grass (only used by the draft sheet)
SUN=np.array([-.52,-.60,.66]);SUN/=np.linalg.norm(SUN)   # direction to the sun, same for 3D and character shadows
if __name__=='__main__':print('frames',NF,'seconds',round(NF/FPS,1),'3D pictures',sum(len(keys(s)) for s in SH))
