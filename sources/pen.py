"""A digital reed pen: sweeps a flat nib along a spline and returns clean Bezier outlines."""
import math,numpy as np
from shapely.geometry import MultiPoint,Polygon
from shapely.ops import unary_union
from shapely import affinity
NIB=dict(W=110.,t=19.,a=52.)
def hobby(pts):
    """true Hobby splines: directions solved for matching curvature; only ends, straight joins (d=187) and k=1 nodes keep a fixed direction"""
    n=len(pts);P=[complex(p['x'],p['y']) for p in pts];arg=lambda z:math.atan2(z.imag,z.real);w=lambda x:(x+math.pi)%(2*math.pi)-math.pi
    if n==1: return []
    l=[abs(P[i+1]-P[i]) for i in range(n-1)];c=[arg(P[1]-P[0])]
    for i in range(1,n-1): c.append(c[-1]+w(arg(P[i+1]-P[i])-c[-1]))
    A=np.zeros((n,n));B=np.zeros(n)
    for i,p in enumerate(pts):
        ref=c[0] if i==0 else c[-1] if i==n-1 else (c[i-1]+c[i])/2;d=p.get('d')
        fixed=d is not None and (i in(0,n-1) or d==187 or p.get('k'))
        if fixed: A[i,i]=1;B[i]=ref+w(math.radians(d)-ref)
        elif i==0: A[0,0]=1;A[0,1]=1;B[0]=2*c[0]
        elif i==n-1: A[i,i]=1;A[i,i-1]=1;B[i]=2*c[-1]
        else:
            u,v=1/l[i-1],1/l[i]          # (th[i-1]-c[i-1]-2(c[i-1]-th[i]))*u = (c[i]-th[i+1]-2(th[i]-c[i]))*v
            A[i,i-1]=u;A[i,i]=2*u+2*v;A[i,i+1]=v;B[i]=3*c[i-1]*u+3*c[i]*v
    th=np.linalg.solve(A,B)
    def f(t,p):
        s2=math.sqrt(2);return (2+s2*(math.sin(t)-math.sin(p)/16)*(math.sin(p)-math.sin(t)/16)*(math.cos(t)-math.cos(p)))/(1+.5*(math.sqrt(5)-1)*math.cos(t)+.5*(3-math.sqrt(5))*math.cos(p))/3
    out=[]
    for i in range(n-1):
        t=w(th[i]-c[i]);p=w(c[i]-th[i+1]);r=max(.1,min(1.4,f(t,p)));q=max(.1,min(1.4,f(p,t)))
        out.append((P[i],P[i]+l[i]*r*complex(math.cos(th[i]),math.sin(th[i])),P[i+1]-l[i]*q*complex(math.cos(th[i+1]),math.sin(th[i+1])),P[i+1]))
    return out
def pchip(x,y):
    n=len(x);h=np.diff(x);d=np.diff(y)/np.maximum(h,1e-9);m=np.zeros(n)
    if n==2: m[:]=d[0]
    else:
        for i in range(1,n-1):
            if d[i-1]*d[i]>0: a,b=2*h[i]+h[i-1],h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])
        m[0],m[-1]=d[0],d[-1]
    def f(q):
        i=min(max(np.searchsorted(x,q,side='right')-1,0),n-2);t=(q-x[i])/max(h[i],1e-9);t2,t3=t*t,t*t*t
        return (2*t3-3*t2+1)*y[i]+(t3-2*t2+t)*h[i]*m[i]+(3*t2-2*t3)*y[i+1]+(t3-t2)*h[i]*m[i+1]
    return f
def node(q,dw,da):
    if isinstance(q,dict): return q
    o=q[2] if len(q)>2 else {}
    return dict(x=q[0],y=q[1],d=o.get('d'),w=o.get('w'),a=o.get('a'),c=o.get('c',False),k=o.get('k'))
def stroke(*nodes,w=1.,a=None,t=None,step=3.5):
    """nodes: (x,y[,dict(d=direction,w=width scale,a=nib angle,c=corner)])"""
    fl=[]
    for q in nodes: fl+=q if isinstance(q,list) else [q]
    N=[node(q,w,a) for q in fl];A0=NIB['a'] if a is None else a;tt=NIB['t'] if t is None else t
    # fill widths/angles by interpolation
    for k,dflt in(('w',w),('a',A0)):
        idx=[i for i,q in enumerate(N) if q[k] is not None]
        if not idx: 
            for q in N:q[k]=dflt
        else:
            for i,q in enumerate(N):
                if q[k] is None:
                    l=[j for j in idx if j<i];r=[j for j in idx if j>i]
                    q['_'+k]=dflt
            for q in N:
                if q[k] is None:q[k]=q.pop('_'+k)
    # split at corners
    runs=[];cur=[N[0]]
    for q in N[1:]:
        cur.append(q)
        if q['c'] and q is not N[-1]: runs.append(cur);cur=[dict(q,d=q.get('d2'))]
    runs.append(cur);hulls=[]
    def nib(z,wd,an):
        hw,ht=NIB['W']*wd/2,max(tt*min(1,.3+wd*.75),9)/2;c,s=math.cos(math.radians(an)),math.sin(math.radians(an))
        rr=min(ht*.8,hw*.5);pp=[]
        for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for k in range(6): q=math.radians(a0+18*k);pp.append((sx*(hw-rr)+rr*math.cos(q),sy*(ht-rr)+rr*math.sin(q)))
        return [(z.real+x*c-y*s,z.imag+x*s+y*c) for x,y in pp]
    for r in runs:
        r=[dict(q) for q in r]
        if len(r)>1:
            if r[0]['c'] : r[0]['d']=None if r[0].get('d2') is None else r[0]['d2']
        cs=hobby(r);ps=[];kn=[0.];z0=None
        for i,(p0,p1,p2,p3) in enumerate(cs):
            m=max(6,int((abs(p1-p0)+abs(p2-p1)+abs(p3-p2))/step))
            for j in range(0 if i==0 else 1,m+1):
                u=j/m;z=(1-u)**3*p0+3*(1-u)**2*u*p1+3*(1-u)*u*u*p2+u**3*p3;ps.append((ps[-1][0]+abs(z-z0) if ps else 0.,z));z0=z
            kn.append(ps[-1][0])
        fw=pchip(np.array(kn),np.array([q['w'] for q in r],float));fa=pchip(np.array(kn),np.array([q['a'] for q in r],float));prev=None
        for sv,z in ps:
            nb=nib(z,float(fw(sv)),float(fa(sv)))
            if prev: hulls.append(MultiPoint(prev+nb).convex_hull)
            prev=nb
    return unary_union(hulls)
def union(*g): return unary_union([x for x in g if x is not None])
def soften(g,r=5): # heal hairline cracks only; corners stay crisp until they are rounded as curves
    return g.buffer(1.2,join_style=2).buffer(-1.2,join_style=2)
def star(cx,cy,R=78,q=.5,rot=0):
    k=[];V=[(R,0),(0,R*1.04),(-R,0),(0,-R*1.04)]
    for i in range(4):
        a,b=np.array(V[i]),np.array(V[(i+1)%4]);m=(a+b)/2*q*1.0;c1=a*.42+m*.58;c2=b*.42+m*.58
        for j in range(14):
            u=j/14;k.append(tuple((1-u)**3*a+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*b))
    return affinity.translate(affinity.rotate(Polygon(k),rot,origin=(0,0)),cx,cy)
# ------------ curve fitting (Schneider) ------------
def _fit(P,t1,t2,err,out,depth=0):
    n=len(P)
    if n==2:
        d=np.linalg.norm(P[1]-P[0])/3;out.append((P[0],P[0]+t1*d,P[1]+t2*d,P[1]));return
    u=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);L=u[-1];u/=L
    for it in range(5):
        b0,b1,b2,b3=(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3
        A1,A2=np.outer(b1,t1),np.outer(b2,t2);T=P-np.outer(b0+b1,P[0])-np.outer(b2+b3,P[-1])
        c00,c01,c11=(A1*A1).sum(),(A1*A2).sum(),(A2*A2).sum();x0,x1=(A1*T).sum(),(A2*T).sum();dt=c00*c11-c01*c01
        a1=(x0*c11-x1*c01)/dt if abs(dt)>1e-9 else 0;a2=(c00*x1-c01*x0)/dt if abs(dt)>1e-9 else 0
        if a1<L*.02 or a2<L*.02 or a1>L*1.5 or a2>L*1.5:a1=a2=L/3
        c=(P[0],P[0]+t1*a1,P[-1]+t2*a2,P[-1]);Q=np.outer(b0,c[0])+np.outer(b1,c[1])+np.outer(b2,c[2])+np.outer(b3,c[3])
        e=((Q-P)**2).sum(1);k=int(e.argmax())
        if e[k]<err*err: out.append(c);return
        d1=3*(np.outer((1-u)**2,c[1]-c[0])+np.outer(2*u*(1-u),c[2]-c[1])+np.outer(u*u,c[3]-c[2]))
        d2=6*(np.outer(1-u,c[2]-2*c[1]+c[0])+np.outer(u,c[3]-2*c[2]+c[1]))
        den=(d1*d1).sum(1)+((Q-P)*d2).sum(1);den[abs(den)<1e-9]=1e-9;u=np.clip(u-((Q-P)*d1).sum(1)/den,0,1);u[0],u[-1]=0,1
        if (np.diff(u)<0).any(): break
    k=min(max(k,1),n-2);h=max(2,min(5,n//6));a,b=max(0,k-h),min(n-1,k+h);t=P[a]-P[b];t=t/(np.linalg.norm(t)+1e-9)
    _fit(P[:k+1],t1,t,err,out,depth+1);_fit(P[k:],-t,t2,err,out,depth+1)
def _split(c,t):
    a,b,d,e=[np.asarray(p,float) for p in c];l=lambda p,q:p+(q-p)*t
    p1,p2,p3=l(a,b),l(b,d),l(d,e);q1,q2=l(p1,p2),l(p2,p3);m=l(q1,q2);return (a,p1,q1,m),(m,q2,p3,e)
def _len(c): return sum(np.linalg.norm(np.asarray(c[i+1])-np.asarray(c[i])) for i in range(3))
def _round(cs,flags,r):
    """replace flagged joints (end of curve i) with a small tangent curve"""
    n=len(cs);cs=[tuple(np.asarray(p,float) for p in c) for c in cs];ins={}
    for i in range(n):
        if not flags[i]: continue
        j=(i+1)%n;la,lb=_len(cs[i]),_len(cs[j]);ra,rb=min(r,la*.4),min(r,lb*.4)
        k=cs[i][3];cs[i]=_split(cs[i],1-ra/la)[0] if la else cs[i];cs[j]=_split(cs[j],rb/lb)[1] if lb else cs[j]
        a,b=cs[i][3],cs[j][0];ins[i]=(a,a+(k-a)*.6,b+(k-b)*.6,b)
    out=[]
    for i in range(n):
        out.append(cs[i])
        if i in ins: out.append(ins[i])
    return out
def outline(poly,err=.7,r=10.,keep=()):
    """polygon -> closed contours of cubics: true corners kept, smooth runs fitted, corners softened like ink"""
    cs=[];ps=[poly] if poly.geom_type=='Polygon' else list(poly.geoms)
    for p in ps:
        if p.area<60: continue
        for ring,cw in [(p.exterior,True)]+[(q,False) for q in p.interiors if Polygon(q).area>90]:
            q=np.array(ring.simplify(.06).coords[:-1])
            ar=np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1])
            if (ar>0)==cw: q=q[::-1]
            # dense resample that keeps every original vertex
            out=[]
            for i in range(len(q)):
                u,v=q[i],q[(i+1)%len(q)];m=max(1,int(np.linalg.norm(v-u)/4.))
                for j in range(m): out.append(u+(v-u)*j/m)
            pt=np.array(out);m=len(pt);seg=np.linalg.norm(np.roll(pt,-1,0)-pt,axis=1);cum=np.concatenate([[0],np.cumsum(seg)]);L=cum[-1]
            def at(sv):
                sv%=L;i=min(np.searchsorted(cum,sv,side='right')-1,m-1);return pt[i]+(pt[(i+1)%m]-pt[i])*((sv-cum[i])/(seg[i]+1e-9))
            K=10.;ang=np.zeros(m)
            for i in range(m):
                f,b=at(cum[i]+K)-pt[i],pt[i]-at(cum[i]-K);ang[i]=abs((math.atan2(f[1],f[0])-math.atan2(b[1],b[0])+math.pi)%(2*math.pi)-math.pi)
            cor=[]
            for i in range(m):
                if ang[i]<.5: continue
                near=[j for j in range(i-6,i+7) if min(abs(cum[j%m]-cum[i]),L-abs(cum[j%m]-cum[i]))<K*1.1]
                if ang[i]>=max(ang[j%m] for j in near)-1e-9 and not(cor and abs(cum[cor[-1]]-cum[i])<K): cor.append(i)
            g=lambda x:x/(np.linalg.norm(x)+1e-9);res=[];flags=[];smooth=not cor
            if smooth: cor=[int(np.argmax(ang))]
            for a,b in zip(cor,cor[1:]+[cor[0]+m]):
                sg=pt[[i%m for i in range(a,b+1)]]
                if len(sg)<2: continue
                loc=[]
                if smooth: t=g(at(cum[a]+4)-at(cum[a]-4));_fit(sg,t,-t,err,loc)
                else:
                    ln=np.linalg.norm(np.diff(sg,axis=0),axis=1).sum();h=min(13,ln*.35);ca=cum[a%m];cb=cum[b%m]
                    _fit(sg,g(at(ca+h)-sg[0]),g(at(cb-h)-sg[-1]),err,loc)
                ke=loc[-1][3];sharp=any(math.hypot(ke[0]-x,ke[1]-y)<46 for x,y in keep);res+=loc;flags+=[False]*(len(loc)-1)+[not smooth and not sharp]
            cs.append(_round(res,flags,r))
    return cs
