from pen import *
from shapely.geometry import Polygon as _P
S=stroke;SL=.1228                       # every join runs on ONE slope (7 degrees), right to left
def nd(x,y,**k): return (x,y,k)
def L(x): return x*SL
def line(x0,x1=-14): return S(nd(x0,L(x0),d=187),nd(x1,L(x1),d=187))
def run(x0,y0,x1): return S(nd(x0,y0,d=187),nd(x1,y0+(x1-x0)*SL,d=187))
def solid(g): return union(*[_P(p.exterior) for p in ([g] if g.geom_type=='Polygon' else g.geoms)])
AL=400
def R(g,W,e=None,top=0,bot=0,**k): return dict(g=g,W=W,e=L(W) if e is None else e,tx=top,bx=bot,**k)
J=4                                       # overlap at joins
def EN(W,e): return nd(W+J,e+J*SL,d=187)
def OUT(): return nd(-J,-J*SL,d=187)
C=0                                       # a calm line: the life is in the pen, not in the baseline
K=0
def flow(xs,W=None,c=C,start=None):
    """garland base: crests at xs (right to left), troughs between them and at the joins"""
    n=[EN(W,L(W))] if W else [];xs=list(xs)
    for i,x in enumerate(xs):
        n.append(nd(x,L(x)+c))
        if i<len(xs)-1: m=(x+xs[i+1])/2;n.append(nd(m,L(m)))
    return S(*n,OUT())
def run(x0,y0,x1): return S(nd(x0,y0,d=187),nd(x1,y0+(x1-x0)*SL,d=187))
TIP=[nd(82,-8,w=.98),nd(16,42,w=.74),nd(-16,142,d=99,w=.07)]
TIPN=[nd(50,12,w=.97),nd(4,72,w=.72),nd(-10,164,d=94,w=.07)]
FL=[]                                     # where a down-stroke turns left into the line: (x, y, radius)
def stem(x,y,top=AL,lean=28,bow=9,turn=46):
    if turn: FL.append((x,y,turn))
    return S(nd(x-lean,top,d=-79,w=1),nd(x-lean*.5+bow,y+(top-y)*.52,w=.86),nd(x,y,d=-93,w=1))
def tooth(x,h,y,turn=34):
    if turn: FL.append((x,y,turn))
    return S(nd(x+13,h,d=-112,w=.8),nd(x,y,d=-86,w=1))
def sweep(g):
    """turn the inner corner on the left of each down-stroke into a true arc, then let the ink soften every other crotch"""
    from shapely.geometry import box
    hw,hh=NIB['W']/2*.6157,NIB['W']/2*.788
    for x,y,r in FL:
        add=g.buffer(r,quad_segs=24).buffer(-r,quad_segs=24).difference(g)
        g=union(g,add.intersection(box(x-hw-r*1.7,y+hh*.45,x-hw+r*.42,y+hh+r*1.45)).buffer(.04))
    return g.buffer(5,quad_segs=8).buffer(-5,quad_segs=8)
def alef(r,l):
    if r: W=146;e=16;return R(S(nd(12,AL+2,d=-80),nd(33,200,w=.9),nd(42,62,w=.97),nd(80,10),nd(W+J,e+J*SL,d=7)),W,e,12,46)
    return R(S(nd(40,AL+2,d=-78),nd(66,190,w=.9),nd(66,2,d=-98,w=.97)),112,0,42,58)
def beh(r,l):
    if l and r: W=184;x=94;return R(union(flow([x],W),tooth(x,L(x)+122,L(x)+C)),W,None,94,78)
    if l: x=106;return R(union(flow([x]),tooth(x,L(x)+134,L(x)+C)),152,0,104,70)
    b=[nd(200,-15)]+TIP
    if r: W=426;y=22;e=y-C+(W-330)*SL;return R(union(S(EN(W,e),nd(330,y),*b),tooth(330,130,y)),W,e,170,170)
    return R(union(S(nd(332,20,d=196),*b),tooth(332,150,20)),382,0,168,168)
def bowl(x,top,ny=None,s=1):
    return S(nd(x+5,top,d=-99),*([nd(x-1,ny)] if ny else []),nd(x-6,66),nd(x-42,8),nd(x-122,-15),*TIPN)
def noon(r,l):
    if l: return beh(r,l)
    if r: W=352;x=268;y=104;e=y+(W-x)*SL;return R(union(S(nd(x,y,d=-127),nd(x-17,66),nd(x-50,8),nd(x-126,-15),*TIPN),run(W+J,e+J*SL,x)),W,e,126,126)
    return R(bowl(268,196),322,0,128,126)
def yeh(r,l):
    if l: return beh(r,l)
    if r: W=372;x=284;y=136;e=y+(W-x)*SL;return R(S(EN(W,e),nd(x,y,d=190,k=1),nd(216,108,w=.76),nd(262,54,w=.86),nd(232,-10,w=.97),nd(134,-36),nd(46,-6,w=.95),nd(2,58,w=.7),nd(-10,148,d=94,w=.07)),W,e,180,130)
    return R(S(nd(330,244,d=122,w=.14),nd(254,298,w=.8),nd(188,226,w=.94),nd(256,140,w=.94),nd(260,42),nd(160,-16),*TIPN),350,0,248,138)
def hah(r,l):
    def head(x,y): return S(nd(x-184,y+102,d=66,w=.14,a=70),nd(x-122,y+176,w=.82),nd(x-48,y+116),nd(x,y,d=-60))
    if l:
        x=216;W=278 if r else None;return R(union(head(x,L(x)+K),flow([x],W,K) if r else S(nd(x,L(x)+K,d=196),nd(110,L(110)),OUT())),W or x+46,None if r else 0,100,100)
    body=[nd(44,-84),nd(76,-154,w=1),nd(160,-184,w=.9),nd(312,-118,d=44,w=.07,a=40)]
    if r: W=306;x=212;y=56;e=y+(W-x)*SL;return R(union(S(EN(W,e),nd(x,y,d=189,k=1),nd(104,18),*body),head(x,y)),W,e,116,188)
    return R(union(S(nd(38,120,d=72,w=.14,a=70),nd(94,196,w=.84),nd(176,188),nd(262,196,d=14,w=.9)),S(nd(262,196,d=214),nd(122,94),*body)),318,0,152,182)
DB=lambda y:[nd(120,y-22),nd(58,-13),nd(-8,-3,d=166,w=.66)]
def dal(r,l):
    p=lambda t:[nd(104,t,d=-30,w=.84),nd(162,t*.6)]
    if r: W=254;y=26;x=174;e=y+(W-x)*SL-4;return R(union(S(*p(226),nd(x,y,d=-104,k=1),*DB(y)),S(EN(W,e),nd(x,y,d=189))),W,e,106,86)
    return R(S(*p(250),nd(176,34),*DB(26)),222,0,106,86)
RT=lambda x,s=0:[nd(x-62,-46,w=.8),nd(x-132,-70,d=184,w=.1)] if s else [nd(x-78,-58,w=.82),nd(x-204,-84,d=172,w=.07)]
def reh(r,l,s=0):
    if r: W=226;x=154;y=76;e=y+(W-x)*SL;return R(union(S(nd(x+10,y+58,d=-106,w=.86),nd(x,y),nd(x-24,8),*RT(x,s)),run(W+J,e+J*SL,x)),W,e,136,60)
    return R(S(nd(168,186,d=-84,w=.96),nd(170,92),nd(140,6),*RT(166,s)),218,0,154,70)
def seen(r,l):
    g=106
    if l:
        xs=[110+i*g for i in range(3)][::-1];W=xs[0]+72 if r else None;c=K
        return R(union(flow(xs,W,c),*[tooth(x,L(x)+h,L(x)+c,f) for x,h,f in zip(xs,(110,88,92),(13,13,36))]),W or xs[0]+46,None if r else 0,xs[1]+6,xs[1])
    x0=246;y0=64;xs=[x0+2*g,x0+g];Y=lambda x:y0+(x-x0)*SL;W=xs[0]+(72 if r else 46);c=K;n=[]
    if r:n.append(EN(W,Y(W)))
    for x in xs: n+=[nd(x,Y(x)+c),nd(x-g/2,Y(x-g/2))]
    n.append(nd(x0-1,y0+4))
    return R(union(bowl(x0,y0+100,y0+4),S(*n),*[tooth(x,Y(x)+h,Y(x)+c,13) for x,h in zip(xs,(112,90))]),W,Y(W) if r else 0,xs[1]+2,126)
def eye(x,B,w=258,h=172):
    y=B(x)+K;return S(nd(x,y,d=40,w=.74),nd(x+w*.32,y+h*.7,w=.76),nd(x+w*.68,y+h+2,w=.82),nd(x+w,B(x+w)+h*.46,w=.92),nd(x+w*.6,B(x+w*.6),d=187,k=1),nd(x,y,d=187))
def ebase(x,B,w,W=None,out=True):       # line under the almond
    n=[nd(W+J,B(W+J),d=187)] if W else []
    return S(*n,nd(x+w*.6,B(x+w*.6),d=187,k=1),nd(x,B(x)+K),*([OUT()] if out else []))
def sad(r,l):
    if l: W=402 if r else None;return R(union(eye(80,L),ebase(80,L,258,W)),W or 372,None if r else 0,228,160)
    x=248;y0=58;Y=lambda q:y0+(q-x)*SL;W=x+314 if r else x+280;g=union(bowl(x-2,y0+12,y0+4),eye(x-4,Y,250,166))
    if r: g=union(g,ebase(x-4,Y,250,W,False))
    return R(g,W,Y(W) if r else 0,x+142,126)
def tah(r,l):
    x=104 if l else 116;k=L if l else (lambda q:(q-20)*SL*.6-6);W=x+(308 if r else 276)
    g=union(eye(x-2,k,246,168),stem(x,k(x)+K,AL+10,28,turn=34 if l else 0));n=[nd(W+J,k(W+J),d=187 if l else 184)] if r else []
    n+=[nd(x-2+246*.6,k(x-2+246*.6),d=187,k=1),nd(x-2,k(x-2)+K)]+([OUT()] if l else [nd(48,-4),nd(4,8,d=162,w=.8)])
    return R(union(g,S(*n)),W,k(W) if r else 0,x+162,150)
def ain(r,l):
    c=lambda x,y:[nd(x+146,y+178,d=122,w=.08),nd(x+72,y+232,w=.7),nd(x,y+160,w=.9),nd(x+66,y+88,w=.84),nd(x+192,y+112,d=26,w=.2)]
    def wed(x,y): return union(S(nd(x-92,y+122,d=36,w=.6),nd(x-4,y+162,w=.78),nd(x+92,y+128,d=-30,w=.82)),S(nd(x+92,y+128,d=-134,w=.82),nd(x+38,y+66),nd(x,y,d=-120,w=.98)),S(nd(x-92,y+122,d=-46,w=.6),nd(x-34,y+66),nd(x,y,d=-60,w=.98)))
    if l:
        if r: W=246;x=120;return R(union(wed(x,L(x)+C),flow([x],W)),W,None,118,100)
        return R(union(S(*c(68,-38)),S(nd(252,78,d=226,w=.2),nd(170,L(170)+2,w=.92),nd(92,L(92)),OUT())),262,0,146,104)
    body=[nd(40,-82),nd(72,-152,w=1),nd(156,-182,w=.9),nd(308,-116,d=44,w=.07,a=40)]
    if r: W=312;x=180;y=60;e=y+(W-x)*SL;return R(union(wed(x,y),S(EN(W,e),nd(x,y,d=189,k=1),nd(102,24),*body)),W,e,176,186)
    return R(union(S(*c(84,34)),S(nd(266,146,d=214,w=.2),nd(114,54),*body)),298,0,156,186)
def ring(cx,cy,rx=63,ry=64,w=.8): return S(nd(cx+rx*.2,cy+ry,d=184,w=w*.94),nd(cx-rx,cy+ry*.05,w=w),nd(cx,cy-ry,w=w*1.04),nd(cx+rx,cy,w=w),nd(cx+rx*.2,cy+ry,d=184,w=w*.94))
def feh(r,l,deep=False):
    if l:
        if r: W=250;x=116;return R(union(ring(x,L(x)+K+65,63,65),flow([x],W,K)),W,None,x+2,100)
        cx=118;cy=118;return R(union(ring(cx,cy),S(nd(cx+63,cy,d=-88,w=.8),nd(cx+44,42),nd(84,L(84)+2),OUT())),228,0,cx+2,90)
    if deep:
        cx=240;cy=136;g=union(ring(cx,cy),S(nd(cx+63,cy,d=-88,w=.8),nd(cx+48,54),nd(cx+4,2),nd(cx-74,-16),*TIPN))
        if r: W=cx+142;y=80;e=y+(W-cx-56)*SL;return R(union(g,run(W+J,e+J*SL,cx+56)),W,e,cx+2,126)
        return R(g,cx+108,0,cx+2,126)
    b=[nd(196,-15)]+TIP
    if r: cx=320;W=cx+138;y=18;e=y-8+(W-cx)*SL;return R(union(ring(cx,y+65,63,65),S(EN(W,e),nd(cx,y),*b)),W,e,cx+2,170)
    cx=320;cy=112;return R(union(ring(cx,cy),S(nd(cx+63,cy,d=-88,w=.8),nd(cx+40,34),nd(cx-36,2),*b)),cx+110,0,cx+2,170)
def qaf(r,l): return feh(r,l,True)
def waw(r,l,s=0):
    cx=156;cy=92;g=union(ring(cx,cy),S(nd(cx+63,cy,d=-88,w=.8),nd(cx+40,10,w=.96),*([nd(cx-18,-48,w=.82),nd(cx-88,-72,d=184,w=.1)] if s else [nd(cx-32,-58,w=.84),nd(cx-158,-84,d=172,w=.07)])))
    if r: W=cx+142;y=42;e=y+(W-cx-53)*SL;return R(union(g,run(W+J,e+J*SL,cx+53)),W,e,cx+4,66)
    return R(g,cx+110,0,cx+4,66)
def rehs(r,l): return reh(r,l,1)
def waws(r,l): return waw(r,l,1)
rehs.__name__='reh';waws.__name__='waw'
def meem(r,l):
    if l:
        x=110
        if r: W=242;return R(union(solid(ring(x+2,L(x)+34,57,50,.86)),flow([x],W,2)),W,None,x,96)
        cy=76;return R(union(solid(ring(x+2,cy,60,54,.84)),S(nd(x+62,cy,d=-90,w=.84),nd(x+32,22),nd(58,L(58)-1),OUT())),220,0,x+6,96)
    cx=132;cy=88;g=union(solid(ring(cx,cy,60,54,.84)),S(nd(cx+6,cy-46,d=192),nd(52,14),nd(20,-104,w=.9),nd(56,-262,d=-58,w=.07,a=60)))
    if r: W=cx+130;y=42;e=y+(W-cx-20)*SL;return R(union(g,run(W+J,e+J*SL,cx+4)),W,e,cx,60)
    return R(g,cx+102,0,cx,60)
def heh(r,l):
    if l and r:
        W=246;return R(union(S(EN(W,L(W)),nd(188,L(188)+4),nd(122,-48,w=.94),nd(76,-164,d=-100,w=.1)),S(nd(76,-164,d=70,w=.1),nd(112,-26,w=.62),nd(106,88,d=108,w=.78)),S(nd(106,88,d=-96,w=.78),nd(80,L(80)+10),OUT())),W,None,124,90)
    if l: return R(union(S(nd(88,276,d=-14,w=.6),nd(208,204,w=.86),nd(264,92,w=.92),nd(186,L(186)-2,w=1),nd(84,L(84)+4),OUT()),S(nd(150,252,d=222,w=.5),nd(60,126,w=.74),nd(112,L(112),d=-24,w=.8)),S(nd(216,194,d=218,w=.24),nd(152,104,w=.6),nd(192,L(192)-3,d=-48,w=.6))),314,0,170,110)
    if r: W=258;x=172;y=8;e=y+(W-x)*SL;return R(union(S(nd(134,244,d=-74,w=.84),nd(164,130,w=.9),nd(x,y,d=-94,w=.94)),S(nd(148,196,d=214,w=.6),nd(64,140,w=.78),nd(26,62,w=.86),nd(86,-6,w=.92),nd(x,y,d=14,w=.94)),run(W+J,e+J*SL,x)),W,e,108,100)
    return R(S(nd(142,238,d=218,w=.56),nd(38,92,w=.86),nd(112,-4,w=.92),nd(196,92,w=.86),nd(142,238,d=132,w=.56)),238,0,124,110)
def kaf(r,l):
    if l:
        x=138;y=L(x)+C;W=264 if r else None
        flag=S(nd(264,AL+88,d=212,w=.26,a=118),nd(158,AL-44,w=.86,a=108),nd(74,236,d=240,w=.7,a=74))
        g=union(flag,S(nd(74,236,d=-34,w=.7,a=74),nd(122,182,w=.92,a=54),nd(x+3,104,w=1),nd(x,y,d=-100,w=1)));FL.append((x,y,48))
        return R(union(g,flow([x],W)),W or 238,None if r else 0,150,90)
    x=268;y=16;b=[nd(176,-14)]+TIP;W=x+(94 if r else 50);e=y-8+(W-x)*SL if r else 0
    m=S(nd(186,308,d=212,w=.1),nd(100,264,w=.5),nd(142,216,w=.5),nd(182,176,w=.52),nd(78,118,d=206,w=.1))
    return R(union(stem(x,y),S(*([EN(W,e)] if r else []),nd(x,y),*b)),W,e,x-30,160,ex=m)
def lam(r,l):
    if l:
        x=102;y=L(x)+C;W=186 if r else None;return R(union(stem(x,y),flow([x],W)),W or x+48,None if r else 0,x-24,70)
    x=260;g=S(nd(x-28,AL+2,d=-80),nd(x-6,210,w=.91),nd(x-4,82),nd(x-40,10),nd(x-118,-15),*TIPN)
    if r: W=x+92;y=54;q=x-12;e=y+(W-q)*SL;return R(union(g,run(W+J,e+J*SL,q)),W,e,x-26,126)
    return R(g,x+48,0,x-26,126)
def lamalef(r,l):
    x=270;g=union(S(nd(x-30,AL+2,d=-80),nd(x-6,210,w=.91),nd(x-6,78),nd(x-44,10),nd(126,-14),nd(0,-10,d=170,w=.4)),S(nd(66,AL-2,d=-76),nd(112,190,w=.9),nd(132,-14,d=-92,w=.98)))
    if r: W=x+92;y=52;q=x-14;e=y+(W-q)*SL;return R(union(g,run(W+J,e+J*SL,q)),W,e,68,110)
    return R(g,x+50,0,68,110)
def dot1(x,y): return star(x,y,80,.5)
def dot2(x,y): return S(nd(x+50,y+18,d=212,w=.7),nd(x+4,y+1,w=.9),nd(x-52,y-12,d=200,w=.72))
def dot3(x,y): return S(nd(x-70,y-48,d=70,w=.4),nd(x-4,y+44,w=.66),nd(x+34,y+24,w=.8),nd(x+68,y-42,d=-66,w=.8))
def hamza(x,y,s=1.): return union(S(nd(x+56*s,y+104*s,d=136,w=.08*s),nd(x+4*s,y+124*s,w=.4*s),nd(x-38*s,y+76*s,w=.5*s),nd(x+6*s,y+32*s,w=.46*s),nd(x+72*s,y+50*s,d=26,w=.3*s)),S(nd(x+76*s,y+48*s,d=214,w=.3*s),nd(x+4*s,y+6*s,w=.46*s),nd(x-72*s,y-26*s,d=200,w=.22*s)))
def madda(x,y): return S(nd(x+90,y+32,d=-126,w=.1,a=80),nd(x+32,y-4,w=.6,a=80),nd(x-28,y+16,w=.6,a=80),nd(x-94,y-16,d=-126,w=.08,a=80))
LT={0x627:(alef,'','',0),0x623:(alef,'h','',0),0x625:(alef,'','h',0),0x622:(alef,'m','',0),0x628:(beh,'','1',1),0x67E:(beh,'','3',1),0x62A:(beh,'2','',1),0x62B:(beh,'3','',1),
0x62C:(hah,'','1',1),0x686:(hah,'','3',1),0x62D:(hah,'','',1),0x62E:(hah,'1','',1),0x62F:(dal,'','',0),0x630:(dal,'1','',0),0x631:(reh,'','',0),0x632:(reh,'1','',0),
0x633:(seen,'','',1),0x634:(seen,'3','',1),0x635:(sad,'','',1),0x636:(sad,'1','',1),0x637:(tah,'','',1),0x638:(tah,'1','',1),0x639:(ain,'','',1),0x63A:(ain,'1','',1),
0x641:(feh,'1','',1),0x6A4:(feh,'3','',1),0x642:(qaf,'2','',1),0x643:(kaf,'','',1),0x644:(lam,'','',1),0x645:(meem,'','',1),0x646:(noon,'1','',1),0x647:(heh,'','',1),0x629:(heh,'2','',0),
0x648:(waw,'','',0),0x624:(waw,'h','',0),0x64A:(yeh,'','2',1),0x649:(yeh,'','',0),0x626:(yeh,'h','',1)}
FN={'1':dot1,'2':dot2,'3':dot3,'h':hamza,'m':madda}
GAP=17
def place(g,f,x,sgn):                    # lower (or raise) a mark until it hangs GAP away from the letter
    a,b=(-420,900) if sgn>0 else (-900,420);d=f(0,0);from shapely import affinity as A
    for _ in range(16):
        m=(a+b)/2;ok=A.translate(d,x,m).distance(g)>=GAP and (sgn*m>sgn*(-60))
        if sgn>0: a,b=(a,m) if ok else (m,b)
        else: a,b=(m,b) if ok else (a,m)
    return A.translate(d,x,b if sgn>0 else a)
DROP=dict(yeh=58,noon=56,qaf=42,seen=40,sad=38,reh=22,lam=14,ain=18,hah=10)
ISO=dict(noon=20,yeh=16,qaf=16,seen=16,sad=16,lam=8)
def glyph(fn,u,d,r,l):
    from shapely import affinity as _A
    FL.clear();q=fn(r,l);g=union(sweep(q['g']),q.get('ex'))
    k=0 if l else (DROP if r else ISO).get(fn.__name__,0)
    if k: g=_A.translate(g,0,-k);q['e']-=k if r else 0
    ps=[g]
    if u: ps.append(place(g,FN[u],q['tx'],1))
    if d:
        if fn is hah and not l:
            from shapely import affinity as A
            ps.append(A.translate(A.scale(FN[d](0,0),.74,.74),190,(-62 if r else -40)-k))
        else: ps.append(place(g,FN[d],q['bx'],-1))
    q['top']=(q['tx'],0);q['bot']=(q['bx'],0);q['g']=soften(union(*ps));return q
