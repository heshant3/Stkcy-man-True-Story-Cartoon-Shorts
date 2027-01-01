"""Compiled pixel loops for comp.py: the same formulas as the numpy lines they replace, in one pass each."""
import numpy as np,math,numba as nb
J=nb.njit(fastmath=True,cache=True,nogil=True)
@J
def shadow(M,z,C,R,ft,A,x0,y1,S,x,y,gz,ex,sd,NV,SUN,g,bk):
    H,W=z.shape;h,w=A.shape;ns=NV[0]*SUN[0]+NV[1]*SUN[1]+NV[2]*SUN[2]
    for j in range(H):
        b=-(j+.5-H/2)/ft
        for i in range(W):
            d=z[j,i]
            if d>=60:continue
            a=(i+.5-W/2)/ft
            X=C[0]+(a*R[0,0]+b*R[1,0]+R[2,0])*d
            if abs(X-x)>=6:continue
            Y=C[1]+(a*R[0,1]+b*R[1,1]+R[2,1])*d
            if abs(Y-y)>=6:continue
            Z=C[2]+(a*R[0,2]+b*R[1,2]+R[2,2])*d
            if Z>=gz+2.2:continue
            k=((x-X)*NV[0]+(y-Y)*NV[1]+(gz-Z)*NV[2])/ns;sm=0.
            if k>.03:
                u=((X+k*SUN[0]-x)*sd[0]+(Y+k*SUN[1]-y)*sd[1]+(Z+k*SUN[2]-gz)*sd[2]-x0)*S;v=(y1-(Z+k*SUN[2]-gz))*S
                if 0<=u<=w-1 and 0<=v<=h-1:
                    p=min(int(u),w-2);q=min(int(v),h-2);fu=u-p;fv=v-q
                    sm=(A[q,p]*(1-fu)+A[q,p+1]*fu)*(1-fv)+(A[q+1,p]*(1-fu)+A[q+1,p+1]*fu)*fv
            bl=math.exp(-(((X-x)/ex)**2+((Y-y)/.28)**2)*1.3)*.55*bk if Z<gz+.5 else 0.
            t=1-max(sm*g,bl)
            if t<M[j,i]:M[j,i]=t
@J
def base(col,z,M,sk,tint,hor,hz,out):
    H,W=z.shape;s0,s1,s2=.0,.02,.10
    for j in range(H):
        for i in range(W):
            m=M[j,i];d=z[j,i];a=col[j,i,3];h=0. if d>2500 else (1-math.exp(-(d/hz)**1.25))*.85
            for c,s in((0,s0),(1,s1),(2,s2)):
                v=col[j,i,c]*(m+(1-m)*s)*tint[c]
                out[j,i,c]=(v*(1-h)+hor[c]*h)*a+sk[j,i,c]*(1-a)
@J
def windmap(z,C,R,ft,t,mx,my):
    H,W=z.shape;s1=t*2.1;s2=t*4.7
    for j in range(H):
        b=-(j+.5-H/2)/ft
        for i in range(W):
            mx[j,i]=i;my[j,i]=j;d=z[j,i]
            if d>=60:continue
            a=(i+.5-W/2)/ft;Z=C[2]+(a*R[0,2]+b*R[1,2]+R[2,2])*d
            if Z<=0:continue
            ph=(C[0]+(a*R[0,0]+b*R[1,0]+R[2,0])*d)*1.3+(C[1]+(a*R[0,1]+b*R[1,1]+R[2,1])*d)*.9
            mx[j,i]=i+ft/d*.030*min(Z,1.2)*(math.sin(s1+ph)+.5*math.sin(s2+ph*2.7))
@J
def skymap(R,ft,t,SW,SH,H,W,u,v,k):
    for j in range(H):
        b=-(j+.5-H/2)/ft
        for i in range(W):
            a=(i+.5-W/2)/ft;x=a*R[0,0]+b*R[1,0]+R[2,0];y=a*R[0,1]+b*R[1,1]+R[2,1];w=a*R[0,2]+b*R[1,2]+R[2,2]
            e=math.atan2(w,math.sqrt(x*x+y*y));u[j,i]=((math.atan2(x,y)/(2*math.pi)+.5)*SW*1.6+t*7)%SW
            v[j,i]=min(max((1-e/(math.pi/2)*1.25)*SH,0),SH-1);q=min(max((e+.005)/.06,0),1);k[j,i]=q*q*(3-2*q)
@J
def skymix(o,k,h):
    for j in range(o.shape[0]):
        for i in range(o.shape[1]):
            for c in range(3):o[j,i,c]=o[j,i,c]*k[j,i]+h[c]*(1-k[j,i])
@J
def coc(Z,fd,st,out):
    for j in range(Z.shape[0]):
        for i in range(Z.shape[1]):out[j,i]=min(max(abs(1/max(Z[j,i],.2)-1/fd)*fd*st-.10,0),1)
@J
def dofmix(big,co,b1,b2):
    for j in range(co.shape[0]):
        for i in range(co.shape[1]):
            q=co[j,i]
            if q<=0:continue
            w1=min(q*2,1.);w2=min(max(q*2-1,0.),1.)
            for c in range(3):big[j,i,c]=(big[j,i,c]*(1-w1)+b1[j,i,c]*w1)*(1-w2)+b2[j,i,c]*w2
@J
def clip01(b):
    for j in range(b.shape[0]):
        for i in range(b.shape[1]):
            for c in range(3):b[j,i,c]=min(max(b[j,i,c],0.),1.)
@J
def abox(a):
    h,w=a.shape[:2];x0=w;y0=h;x1=y1=-1
    for j in range(h):
        for i in range(w):
            if a[j,i,3]:
                if i<x0:x0=i
                if i>x1:x1=i
                if j<y0:y0=j
                y1=j
    return x0,x1+1,y0,y1+1
@J
def occl(Z,x0,x1,y0,y1,d,out):
    for j in range(y0,y1):
        for i in range(x0,x1):out[j-y0,i-x0]=min(max((Z[j,i]-d)/.03+.5,0.),1.)
@J
def actor(big,ar,ax,ay,occ,x0,y0,ct,hor,hz):
    for j in range(occ.shape[0]):
        for i in range(occ.shape[1]):
            al=ar[j+ay,i+ax,3]
            if al==0:continue
            A=al/255.*occ[j,i]
            for c in range(3):
                cl=min(max(ar[j+ay,i+ax,c]/255.*ct[c],0.),1.)*(1-hz)+hor[c]*hz
                big[j+y0,i+x0,c]=big[j+y0,i+x0,c]*(1-A)+cl*A
@J
def soft(g):
    for j in range(g.shape[0]):
        for i in range(g.shape[1]):
            for c in range(3):g[j,i,c]=min(max(g[j,i,c]-.72,0.),1.)
@J
def grade(big,g,vig):
    for j in range(big.shape[0]):
        for i in range(big.shape[1]):
            r=min(max(big[j,i,0]+g[j,i,0]*.35,0.),1.);e=min(max(big[j,i,1]+g[j,i,1]*.35,0.),1.);b=min(max(big[j,i,2]+g[j,i,2]*.35,0.),1.)
            l=r*.3+e*.59+b*.11;q=(1-l)**3
            r=min(max(l+(r-l)*1.10,0.),1.);e=min(max(l+(e-l)*1.10,0.),1.);b=min(max(l+(b-l)*1.10,0.),1.);v=vig[j,i,0]
            r=r*.72+.28*(r*r*(3-2*r))+.010*q;e=e*.72+.28*(e*e*(3-2*e));b=b*.72+.28*(b*b*(3-2*b))+.022*q
            big[j,i,0]=min(max(r*v,0.),1.);big[j,i,1]=min(max(e*v,0.),1.);big[j,i,2]=min(max(b*v,0.),1.)
@J
def u8(im,out):
    for j in range(im.shape[0]):
        for i in range(im.shape[1]):
            for c in range(3):out[j,i,c]=int(min(max(im[j,i,c],0.),1.)*255+.5)
