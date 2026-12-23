"""Latin companion: the same reed pen, turned to 36 degrees so uprights carry the weight; same star dots, same tapered tails."""
from pen import *
import pen,math
from shapely.geometry import box
SH=math.tan(math.radians(4.5));A=36.;LW=.80;CW=.86
def H(w=LW,a=A): return NIB['W']*w/2*math.sin(math.radians(a))+NIB['t']*.45*math.cos(math.radians(a))
X=262;CAP=404;ASC=430;DSC=-168
def n(x,y,d=None,w=1.,a=None,k=None): return (x,y,d,w,a,k)
def P(*ns,lw=None,a=A):
    lw=LW if lw is None else lw;q=[]
    for x,y,d,w,an,k in ns:
        if d is not None: r=math.radians(d);d=math.degrees(math.atan2(math.sin(r),math.cos(r)+math.sin(r)*SH))
        q.append((x+y*SH,y,dict(d=d,w=w*lw,a=an if an is not None else a,k=k)))
    return stroke(*q,a=a)
def cl(g,r=9): return g.buffer(r,quad_segs=8).buffer(-r,quad_segs=8)
def st(x,y,R=76): return star(x+y*SH,y,R,.52)
b=H();T=X-H();TA=ASC-H()
def flick(x,y1,lw=None): # down-stroke that turns out of the line with a thin exit
    B=H(lw or LW);return [n(x,B+62),n(x+26,B+1,w=.92),n(x+74,B+44,d=46,w=.5)]
def stm(x,top,out=True,lw=None,entry=True):
    e=[n(x-34,top-22,d=36,w=.55),n(x-4,top,w=.9)] if entry else [n(x,top,d=-88)]
    g=P(n(x-2,top,d=-86),n(x+3,top*.5,w=.94),*(flick(x,0) if out else [n(x,b,d=-92)]))
    return union(g,P(n(x-36,top-26,d=40,w=.5),n(x-2,top,d=38,w=.72))) if entry else g
def arch(x0,x1,out=True): # springs from inside the stem, broad shoulder, down
    return P(n(x0,T-116,d=74,w=.62),n(x0+58,T-20,w=.8),n(x0+118,T+3,w=.96),n(x1,T-74),*(flick(x1,0) if out else [n(x1,b,d=-92)]))
def bowlL(x,h=0): # a d g q : open top, pointed foot
    return union(P(n(x,T-1,d=176,w=.9),n(x-78,T,w=.9),n(x-158,120,w=1.02),n(x-104,b,w=.98),n(x-34,b+44,w=.8),n(x,T-96,d=72,w=.6)))
def o_(cx,cy,rx,ry,lw=None,w=1.): return P(n(cx,cy+ry,d=180,w=w*.94),n(cx-rx,cy+4,w=w*1.02),n(cx,cy-ry,d=0,w=w*.94,k=1),n(cx+rx,cy-4,w=w*1.02),n(cx,cy+ry,d=180,w=w*.94),lw=lw)
G={}
def lower():
    m=(b+T)/2
    g={}
    g['a']=union(bowlL(206),stm(206,T,entry=False))
    g['b']=union(stm(60,TA,False),P(n(60,T-104,d=70,w=.6),n(142,T+1,w=.94),n(224,m+6),n(150,b,w=.96),n(60,b+8,d=170,w=.8)))
    g['c']=P(n(204,T-22,d=140,w=.9),n(146,T+2,w=.86),n(52,m-4,w=1.02),n(136,b,w=.94),n(212,b+42,d=42,w=.42))
    g['d']=union(bowlL(206),stm(206,TA))
    g['e']=P(n(58,m-18,d=14,w=.72),n(194,m+42,w=.8),n(136,T+2,w=.86),n(50,m-6,w=1.02),n(136,b,w=.94),n(212,b+44,d=42,w=.42))
    g['f']=union(P(n(214,TA-18,d=140,w=.8),n(160,TA+2,w=.8),n(96,TA-86,w=.94),n(88,b,d=-92)),P(n(22,T-2,d=6,w=.9),n(178,T+8,d=6,w=.9)))
    g['g']=union(bowlL(206),P(n(204,T,d=-86),n(208,40,w=.96),n(158,-84,w=.94),n(82,-104,w=.9),n(-6,-74,d=150,w=.3)))
    g['h']=union(stm(60,TA,False),arch(60,216))
    g['i']=stm(60,T)
    g['j']=union(P(n(58,T,d=-86),n(64,30,w=.96),n(18,-86,w=.9),n(-78,-104,d=168,w=.2)),P(n(24,T-26,d=40,w=.5),n(58,T,d=38,w=.72)))
    g['dotlessj']=g['j'];g['dotlessi']=g['i']
    g['i']=union(g['i'],st(62,X+82,72));g['j']=union(g['j'],st(62,X+82,72))
    g['k']=union(stm(60,TA,False),P(n(196,T-8,d=200,w=.9),n(130,m+18,w=.7),n(70,m-22,d=216,w=.55)),P(n(100,m+4,d=-20,w=.7),n(150,m-34,w=.96),n(192,b+4,w=.94),n(244,b+42,d=46,w=.5)))
    g['l']=stm(60,TA)
    g['m']=union(stm(60,T,False),arch(60,204,False),arch(204,350))
    g['n']=union(stm(60,T,False),arch(60,216))
    g['o']=o_(136,m,86,(T-b)/2+3)
    g['p']=union(P(n(58,T,d=-86),n(62,60,w=.96),n(58,DSC+30,d=-94)),P(n(24,T-26,d=40,w=.5),n(58,T,d=38,w=.72)),P(n(60,T-104,d=70,w=.6),n(142,T+1,w=.94),n(224,m+6),n(150,b,w=.96),n(60,b+8,d=170,w=.8)))
    g['q']=union(bowlL(206),P(n(206,T,d=-88),n(206,DSC+30,d=-92)))
    g['r']=union(stm(60,T,False),P(n(60,T-112,d=72,w=.6),n(112,T-18,w=.78),n(158,T,w=.9),n(192,T-26,d=-40,w=1.)))
    g['s']=P(n(188,T-24,d=140,w=.86),n(128,T+2,w=.86),n(64,T-48,w=.92),n(126,m,w=1.04),n(188,b+48,w=.94),n(116,b,w=.9),n(40,b+26,d=140,w=.84))
    g['t']=union(P(n(84,X+42,d=-92,w=.9),n(82,120),n(84,b+58),n(116,b,w=.92),n(172,b+44,d=46,w=.45)),P(n(22,T-2,d=6,w=.9),n(166,T+6,d=6,w=.9)))
    g['u']=union(P(n(58,T,d=-86),n(56,b+66),n(98,b,w=.92),n(160,b+38,w=.7),n(206,T-94,d=72,w=.6)),P(n(24,T-26,d=40,w=.5),n(58,T,d=38,w=.72)),stm(206,T,entry=False))
    g['v']=union(P(n(48,T,d=-72),n(84,m),n(126,b,d=-66,w=.96)),P(n(214,T-6,d=-110,w=.86),n(182,m,w=.7),n(139,b+10,d=-128,w=.6)),P(n(18,T-24,d=40,w=.5),n(48,T,d=38,w=.72)))
    g['w']=union(P(n(48,T,d=-74),n(76,m),n(108,b,d=-70,w=.96)),P(n(184,T-16,d=-110,w=.6),n(160,m,w=.66),n(121,b+10,d=-122,w=.6)),P(n(190,T-10,d=-74),n(214,m),n(242,b,d=-70,w=.96)),P(n(330,T-6,d=-110,w=.86),n(298,m,w=.7),n(255,b+10,d=-128,w=.6)),P(n(18,T-24,d=40,w=.5),n(48,T,d=38,w=.72)))
    g['x']=union(P(n(30,T-22,d=44,w=.5),n(66,T-6,w=.92),n(124,m),n(184,b+4,w=.92),n(228,b+36,d=46,w=.5)),P(n(208,T-6,d=206,w=.86,a=22),n(124,m,w=.62,a=24),n(38,b+6,d=212,w=.86,a=22)))
    g['y']=union(P(n(58,T,d=-86),n(56,b+66),n(98,b,w=.92),n(160,b+38,w=.7),n(206,T-94,d=72,w=.6)),P(n(24,T-26,d=40,w=.5),n(58,T,d=38,w=.72)),P(n(206,T,d=-88),n(206,40,w=.96),n(154,-84,w=.94),n(80,-104,w=.9),n(-6,-74,d=150,w=.3)))
    g['z']=union(P(n(36,T-6,d=8,w=.92),n(194,T,d=2,w=.92)),P(n(194,T,d=-128,w=.62,a=16),n(38,b,d=-128,w=.62,a=16)),P(n(38,b,d=4,w=.92),n(140,b-2,w=.92),n(204,b+20,d=38,w=.6)))
    return g
def upper():
    global LW
    s=LW;LW=CW;B=H(CW);U=CAP-H(CW);m=(B+U)/2;g={}
    V=lambda x,y1=None,y0=None:P(n(x-4,U if y1 is None else y1,d=-86),n(x+3,m,w=.94),n(x,B if y0 is None else y0,d=-92))
    E=lambda x,y=None:P(n(x-40,(U if y is None else y)-26,d=40,w=.5),n(x-4,U if y is None else y,d=38,w=.7))
    bar=lambda x0,x1,y,w=.9:P(n(x0,y-3,d=6,w=w),n(x1,y+5,d=6,w=w))
    g['A']=union(P(n(134,U,d=-68,w=.94),n(196,m-10),n(262,B,d=-70)),P(n(122,U-9,d=-108,w=.6),n(100,m,w=.62),n(30,B-2,d=-124,w=.7)),bar(78,206,B+84,.78))
    g['B']=union(V(64,U-16),P(n(24,U-22,d=30,w=.62),n(72,U-3,w=.86),n(140,U,w=.9),n(206,U-70,w=.96),n(88,m+8,d=190,w=.7)),P(n(100,m+10,d=8,w=.72),n(232,m-86,w=1.02),n(146,B-1,w=.92),n(62,B+4,d=176,w=.85)))
    g['C']=P(n(276,U-42,d=130,w=.9),n(190,U+2,w=.88),n(56,m-6,w=1.06),n(180,B-2,w=.94),n(290,B+56,d=48,w=.4))
    g['D']=union(V(64,U-16),P(n(24,U-22,d=30,w=.62),n(72,U-3,w=.86),n(136,U,w=.9),n(290,m+10,w=1.06),n(150,B-2,w=.92),n(62,B+2,d=176,w=.85)))
    g['E']=union(V(64),E(64),bar(64,226,U-2),bar(64,196,m+8,.8),P(n(64,B,d=0,w=.92),n(168,B-2,w=.92),n(240,B+26,d=40,w=.55)))
    g['F']=union(V(64),E(64),bar(64,222,U-2),bar(64,190,m+2,.8))
    g['G']=union(P(n(276,U-42,d=130,w=.9),n(190,U+2,w=.88),n(56,m-6,w=1.06),n(178,B-2,w=.94),n(272,B+50,d=62,w=.8)),P(n(272,m-22,d=-90,w=.98),n(270,B+46,d=-94,w=.8)),P(n(190,m-26,d=6,w=.75),n(280,m-20,d=6,w=.75)))
    g['H']=union(V(64),E(64),V(270),bar(64,270,m+4,.8))
    g['I']=union(V(64),E(64))
    g['J']=union(P(n(122,U,d=-86),n(130,120,w=.96),n(82,-4,w=.94),n(-30,-20,d=164,w=.2)),E(126))
    g['K']=union(V(64),E(64),P(n(248,U-6,d=208,w=.88),n(166,m+44,w=.74),n(74,m-10,d=216,w=.6)),P(n(112,m+4,d=-24,w=.7),n(192,m-54,w=1.),n(256,B+4,w=.94),n(310,B+38,d=44,w=.5)))
    g['L']=union(V(64),E(64),P(n(64,B,d=0,w=.92),n(164,B-2,w=.92),n(238,B+30,d=42,w=.5)))
    g['M']=union(P(n(74,U-10,d=-94,w=.8),n(68,m,w=.86),n(44,B,d=-98,w=.86)),P(n(82,U,d=-66,w=.96),n(182,B+26,d=-66,w=.92)),P(n(286,U-14,d=-114,w=.6),n(195,B+36,d=-114,w=.6)),P(n(300,U,d=-86),n(312,m,w=.96),n(322,B,d=-88)))
    g['N']=union(P(n(64,U,d=-90,w=.78),n(66,m,w=.8),n(62,B,d=-92,w=.84)),P(n(62,U,d=-54,w=.96),n(268,B+4,d=-58,w=.9)),P(n(270,U,d=-88,w=.78),n(272,m,w=.76),n(279,B+13,d=-92,w=.62)),E(60))
    g['O']=o_(184,m,130,(U-B)/2+3)
    g['P']=union(V(64,U-16),P(n(24,U-22,d=30,w=.62),n(72,U-3,w=.86),n(136,U,w=.9),n(234,m+74,w=1.02),n(146,m-26,w=.86),n(70,m-20,d=170,w=.6)))
    g['Q']=union(o_(184,m,130,(U-B)/2+3),P(n(170,B+30,d=-20,w=.6),n(246,B-34,w=.95),n(340,B-60,d=10,w=.3)))
    g['R']=union(V(64,U-16),P(n(24,U-22,d=30,w=.62),n(72,U-3,w=.86),n(136,U,w=.9),n(226,m+82,w=1.),n(146,m-8,w=.82),n(70,m-8,d=180,w=.6)),P(n(122,m-22,d=-24,w=.7),n(200,m-74,w=1.),n(256,B+4,w=.94),n(312,B+38,d=44,w=.5)))
    g['S']=P(n(222,U-36,d=132,w=.88),n(146,U+2,w=.88),n(66,U-74,w=.96),n(148,m+4,w=1.08),n(226,B+72,w=.98),n(134,B-2,w=.92),n(38,B+34,d=136,w=.88))
    g['T']=union(V(140,U-16),P(n(4,U-22,d=52,w=.5),n(60,U,w=.92),n(180,U-4,w=.92),n(270,U+18,d=30,w=.6)))
    g['U']=union(P(n(62,U,d=-88),n(60,B+94),n(154,B-2,w=.94),n(254,B+104,w=.86),n(262,U,d=88,w=.8)),E(66))
    g['V']=union(P(n(44,U,d=-70),n(100,m),n(160,B,d=-68,w=.94)),P(n(278,U-4,d=-108,w=.8),n(226,m,w=.66),n(173,B+10,d=-116,w=.6)),E(46))
    g['W']=union(P(n(44,U,d=-74),n(84,m),n(130,B,d=-72,w=.94)),P(n(222,U-18,d=-108,w=.6),n(188,m,w=.62),n(143,B+10,d=-114,w=.6)),P(n(230,U-8,d=-74),n(268,m),n(312,B,d=-72,w=.94)),P(n(422,U-4,d=-108,w=.8),n(374,m,w=.66),n(325,B+10,d=-116,w=.6)),E(46))
    g['X']=union(P(n(40,U-4,d=-50,w=.96),n(150,m),n(256,B+4,d=-48,w=.96)),P(n(262,U-4,d=226,w=.8,a=20),n(148,m,w=.64,a=20),n(28,B+2,d=228,w=.8,a=20)))
    g['Y']=union(P(n(40,U,d=-62),n(92,m+50),n(146,m-26,d=-54,w=.9)),P(n(262,U-4,d=-114,w=.8),n(208,m+50,w=.66),n(148,m-30,d=-122,w=.6)),P(n(146,m-10,d=-88),n(146,B,d=-92)),E(42))
    g['Z']=union(P(n(38,U-12,d=16,w=.9),n(130,U-2,w=.92),n(252,U,d=2,w=.92)),P(n(252,U,d=-126,w=.62,a=16),n(38,B,d=-126,w=.62,a=16)),P(n(38,B,d=2,w=.92),n(180,B-2,w=.92),n(270,B+28,d=40,w=.55)))
    LW=s;return g
def digits():
    global LW
    s=LW;LW=CW;B=H(CW);U=CAP-14-H(CW);m=(B+U)/2;g={}
    g['zero']=o_(142,m,92,(U-B)/2+3)
    g['one']=union(P(n(104,U,d=-88),n(108,m,w=.96),n(106,B,d=-92)),P(n(20,U-66,d=40,w=.6),n(102,U,d=40,w=.8)))
    g['two']=union(P(n(46,U-52,d=66,w=.82),n(126,U+2,w=.88),n(204,U-70,w=1.),n(152,m-32,w=.8),n(38,B,d=-132,w=.62)),P(n(38,B,d=4,w=.94),n(160,B-2,w=.94),n(236,B+26,d=40,w=.55)))
    g['three']=union(P(n(46,U-36,d=48,w=.8),n(122,U+2,w=.88),n(194,U-68,w=.94),n(96,m+10,d=196,w=.66)),P(n(96,m+10,d=6,w=.7),n(212,B+88,w=1.04),n(122,B-2,w=.92),n(28,B+36,d=134,w=.8)))
    g['four']=union(P(n(160,U,d=-124,w=.72),n(30,B+104,d=-122,w=.7)),P(n(30,B+100,d=0,w=.9),n(252,B+104,d=4,w=.9)),P(n(178,m+20,d=-90),n(178,B,d=-92)))
    g['five']=union(P(n(82,U-4,d=6,w=.9),n(216,U+6,d=10,w=.9)),P(n(80,U-6,d=-94,w=.72),n(64,m+22,d=-94,w=.72)),P(n(64,m+22,d=22,w=.6),n(132,m+44,w=.86),n(212,B+94,w=1.04),n(120,B-2,w=.92),n(26,B+34,d=136,w=.8)))
    g['six']=union(P(n(206,U-6,d=196,w=.7),n(88,U-104,w=.92),n(48,B+94,w=1.02),n(136,B-2,w=.94),n(222,B+92,w=1.),n(146,m+38,w=.84),n(56,B+118,d=226,w=.6)))
    g['seven']=union(P(n(30,U-14,d=16,w=.9),n(100,U-2,w=.92),n(222,U,d=2,w=.92)),P(n(222,U,d=-116,w=.68),n(146,m,w=.84),n(104,B,d=-98,w=1.)))
    g['eight']=union(P(n(196,U-52,d=112,w=.82),n(134,U+2,w=.86),n(66,U-70,w=.94),n(136,m+8,w=1.),n(218,B+80,w=1.),n(134,B-2,w=.92),n(46,B+78,w=.98),n(116,m+2,w=.74),n(196,U-52,d=70,w=.72)))
    g['nine']=union(P(n(216,U-104,d=228,w=.6),n(128,m-34,w=.84),n(48,U-92,w=1.),n(136,U+2,w=.92),n(222,U-102,w=1.02),n(178,B+90,w=.92),n(62,B,d=200,w=.6)))
    LW=s;return g
# ---------------------------------------------------------------- symbols, accents, composites
from shapely import affinity as AF
import unicodedata
def ln(x0,y0,x1,y1,w=.8,a=A):
    d=math.degrees(math.atan2(y1-y0,x1-x0));return P(n(x0,y0,d,w),n(x1,y1,d,w),a=a)
def mv(g,x,y=0): return AF.translate(g,x+y*SH,y)
def sc(g,s,x=0,y=0): return AF.translate(AF.scale(g,s,s,origin=(0,0)),x+y*SH,y)
def thick(g,k): return g.buffer(k,quad_segs=8)
def comma_(): return P(n(34,b+12,d=8,w=.7),n(66,b-8,d=-80,w=.72),n(14,-78,d=214,w=.2))
def eszett(top): return union(P(n(60,b,d=88),n(64,top-96),n(134,top,w=.9),n(196,top-64,w=.92),n(126,T-30,d=214,w=.66)),P(n(126,T-30,d=-16,w=.7),n(226,104,w=1.02),n(150,b,w=.92),n(104,b+16,d=150,w=.7)))
def symbols(g):
    M=CAP/2;f=lambda x,y,s=.56:sc(o_(0,0,86,(T-b)/2+3),s,x,y);c=comma_();U=CAP-H(CW);B=H(CW);o={}
    q=mv(c,0,CAP-96);qm=AF.rotate(c,180,origin=c.centroid);ql=mv(qm,0,CAP-96)
    o['comma']=c;o['semicolon']=union(c,st(50,X-52,66));o['quoteright']=q;o['quoteleft']=ql;o['quotesinglbase']=c
    o['quotedblright']=union(q,mv(q,104));o['quotedblleft']=union(ql,mv(ql,104));o['quotedblbase']=union(c,mv(c,104))
    o['quotesingle']=ln(52,CAP-24,46,CAP-128,.72);o['quotedbl']=union(o['quotesingle'],mv(o['quotesingle'],100))
    o['question']=union(P(n(38,U-50,d=66,w=.86),n(112,U+2,w=.92),n(186,U-72,w=1.04),n(120,m_:=M-10,w=.86),n(104,152,d=-96,w=.78)),st(104,28,70))
    o['questiondown']=AF.translate(AF.rotate(o['question'],180,origin=(0,0)),0,CAP-150)
    o['exclamdown']=AF.translate(AF.rotate(union(P(n(60,U,d=-90),n(60,136,d=-90,w=.7)),st(60,30,70)),180,origin=(0,0)),0,CAP-150)
    o['ampersand']=P(n(296,B+4,d=138,w=.9),n(98,U-94,w=.92),n(150,U+2,w=.88),n(200,U-72,w=.9),n(112,M-20,w=.84),n(50,B+76,w=1.06),n(138,B-2,w=.94),n(274,M-20,d=70,w=.5))
    o['at']=union(P(n(236,T-6,d=176,w=.62),n(172,T-14,w=.62),n(118,126,w=.74),n(162,66,w=.66),n(238,T-60,d=72,w=.46)),P(n(248,T,d=-92,w=.66),n(246,92,w=.66),n(290,64,w=.6),n(370,190,w=.7),n(226,346,w=.62),n(44,150,w=.74),n(196,-52,w=.64),n(318,-14,d=30,w=.4)))
    o['numbersign']=union(ln(120,U-6,86,B+4,.62),ln(228,U-6,194,B+4,.62),ln(38,M+58,290,M+64,.66),ln(26,M-68,278,M-62,.66))
    o['dollar']=union(g['S'],ln(150,CAP+34,146,-34,.42));o['cent']=union(mv(g['c'],0,60),ln(146,CAP-8,140,16,.42))
    o['percent']=union(ln(300,U,72,B,.6,20),f(86,CAP-86,.62),f(288,86,.62))
    o['asterisk']=union(star(0,0,92,.4),star(0,0,74,.4,45));o['asterisk']=mv(o['asterisk'],100,CAP-92)
    o['plus']=union(ln(34,M-24,246,M-20,.76),ln(142,M+84,138,M-128,.72));o['minus']=ln(34,M-24,246,M-20,.76);o['equal']=union(ln(34,M+26,246,M+30,.72),ln(34,M-74,246,M-70,.72))
    o['multiply']=union(ln(54,M+64,218,M-106,.72),ln(218,M+64,54,M-106,.62,26));o['divide']=union(o['minus'],st(140,M+76,54),st(140,M-120,54))
    o['less']=union(ln(232,M+92,46,M-20,.66,60),ln(46,M-20,236,M-122,.72));o['greater']=AF.rotate(o['less'],180,origin=(140,M-16))
    o['bracketleft']=union(ln(70,U+18,66,-40,.74),ln(66,U+16,150,U+20,.7),ln(62,-42,148,-38,.7));o['bracketright']=union(ln(134,U+18,130,-40,.74),ln(54,U+16,138,U+20,.7),ln(48,-42,130,-38,.7))
    o['braceleft']=union(P(n(168,U+24,d=190,w=.6),n(104,U-40,w=.8),n(104,M+50,w=.8),n(40,M-12,d=214,w=.5)),P(n(40,M-12,d=-20,w=.5),n(100,M-74,w=.8),n(98,20,w=.8),n(158,-46,d=-6,w=.6)));o['braceright']=AF.rotate(o['braceleft'],180,origin=(100+M*SH,M-10))
    o['bar']=ln(60,CAP+40,60,-90,.62);o['backslash']=ln(40,CAP+24,230,-40,.66);o['underscore']=ln(0,-70,270,-70,.6)
    o['asciicircum']=union(ln(52,M+10,132,U,.5,20),ln(128,U,218,M+6,.7));o['asciitilde']=P(n(38,M-46,d=62,w=.6),n(94,M+4,w=.72),n(188,M-44,w=.72),n(246,M+8,d=62,w=.6))
    o['sterling']=union(P(n(234,U-50,d=122,w=.88),n(168,U+2,w=.88),n(104,U-92,w=1.),n(108,M-60,w=.96),n(38,B,d=214,w=.6)),P(n(38,B,d=10,w=.86),n(170,B-2,w=.92),n(256,B+34,d=46,w=.5)),ln(40,M-10,206,M-4,.72))
    o['yen']=union(g['Y'],ln(60,M-26,236,M-20,.6),ln(60,M-100,236,M-94,.6));o['Euro']=union(g['C'],ln(6,M+36,206,M+42,.6),ln(0,M-40,192,M-34,.6))
    s=sc(g['s'],.86);o['section']=union(mv(s,0,CAP-X*.86+6),mv(s,0,14),P(n(178,M+30,d=-60,w=.5),n(190,M-30,d=-100,w=.6)),P(n(48,M+36,d=-100,w=.6),n(52,M-30,d=-70,w=.5)))
    rg=o_(212,M,176,M-14,lw=.42);ins=lambda k,s:(lambda z:AF.translate(z,212+M*SH-(z.bounds[0]+z.bounds[2])/2,M-(z.bounds[1]+z.bounds[3])/2))(sc(g[k],s))
    o['copyright']=union(rg,ins('C',.52));o['registered']=union(rg,ins('R',.5));o['trademark']=union(sc(g['T'],.46,0,CAP*.54),sc(g['M'],.46,140,CAP*.54))
    o['ordfeminine']=union(sc(g['a'],.6,0,CAP*.42),ln(10,CAP*.3,160,CAP*.3+3,.42));o['ordmasculine']=union(sc(g['o'],.6,0,CAP*.42),ln(10,CAP*.3,150,CAP*.3+3,.42))
    o['degree']=mv(o_(80,0,46,46,lw=.5),0,CAP-76);o['paragraph']=union(ln(170,U,166,-30,.62),ln(256,U,252,-30,.62),P(n(256,U,d=180,w=.8),n(130,U,w=.8),n(50,U-80,w=1.),n(120,M+6,w=.8),n(170,M+6,d=0,w=.8)),P(n(150,U-40,d=180,w=.9),n(110,M+70,d=-60,w=.9),n(190,M+40,d=0,w=.9)))
    o['bullet']=st(100,M-20,84);o['periodcentered']=st(70,M-20,62)

    an=lambda x,y,s:union(ln(x+s*62,y+88,x-s*30,y,.62,90),ln(x-s*30,y,x+s*62,y-88,.62,90))
    o['guilsinglleft']=an(70,146,1);o['guilsinglright']=an(100,146,-1)
    # letters
    e=mv(g['e'],160);o['ae']=union(bowlL(200),P(n(200,T,d=-88),n(204,b+30,d=-94)),e);o['oe']=union(g['o'],mv(g['e'],166))
    o['AE']=union(P(n(232,U,d=-118,w=.62),n(130,M,w=.62),n(26,B-2,d=-124,w=.7)),mv(g['E'],190),ln(100,B+84,250,B+88,.66));o['OE']=union(g['O'],mv(g['E'],216))
    o['oslash']=union(g['o'],ln(228,T+30,46,b-28,.46,18));o['Oslash']=union(g['O'],ln(330,U+24,40,B-26,.5,18))
    cx=136;o['eth']=union(o_(136,b+92,86,98),P(n(222,b+92,d=94),n(178,TA-84,w=.9),n(90,TA-12,d=150,w=.6)),ln(98,TA-92,222,TA-44,.6))
    o['Eth']=union(g['D'],ln(-6,M,150,M+5,.7));o['Dcroat']=o['Eth'];o['dcroat']=union(g['d'],ln(120,TA-76,270,TA-70,.62));o['hbar']=union(g['h'],ln(0,TA-76,150,TA-70,.62));o['Hbar']=union(g['H'],ln(4,U-84,330,U-76,.62))
    o['lslash']=union(g['l'],ln(-6,M-30,126,M+44,.62));o['Lslash']=union(g['L'],ln(0,M-44,146,M+34,.66))
    o['thorn']=union(P(n(58,TA,d=-86),n(62,60,w=.96),n(58,DSC+30,d=-94)),P(n(24,TA-26,d=40,w=.5),n(58,TA,d=38,w=.72)),P(n(60,T-104,d=70,w=.6),n(142,T+1,w=.94),n(224,(b+T)/2+6),n(150,b,w=.96),n(60,b+8,d=170,w=.8)))
    o['Thorn']=union(P(n(60,U,d=-86,w=CW/LW),n(64,B,d=-92,w=CW/LW)),P(n(28,U-26,d=40,w=.5),n(60,U,d=38,w=.72)),P(n(62,U-70,d=10,w=.86),n(150,U-74,w=.96),n(236,M+2,w=1.1),n(148,B+62,w=.94),n(66,B+68,d=172,w=.7)))
    o['germandbls']=eszett(TA);o['uni1E9E']=AF.scale(eszett(CAP-H()),1.12,1,origin=(0,0))
    return o
def marks():
    """accents drawn around x=0, sitting on y=0"""
    m={};h=30
    m['grave']=P(n(-44,86,d=-30,w=.8),n(40,24,d=-46,w=.36));m['acute']=P(n(52,92,d=222,w=.62,a=84),n(-42,24,d=212,w=.3,a=70))
    m['circumflex']=union(ln(-72,16,2,88,.5,20),ln(-2,88,72,22,.72));m['caron']=union(ln(-74,84,0,20,.72),ln(74,90,-2,20,.5,20))
    m['tilde']=P(n(-82,26,d=62,w=.55),n(-38,66,w=.7),n(36,32,w=.7),n(84,74,d=62,w=.55));m['macron']=ln(-74,46,74,50,.7)
    m['breve']=P(n(-70,88,d=-80,w=.5),n(0,24,w=.76),n(72,90,d=80,w=.5));m['dotaccent']=star(0,54,56,.52);m['dieresis']=union(star(-62,52,52,.52),star(62,52,52,.52))
    m['ring']=o_(0,58,34,34,lw=.42);m['hungarumlaut']=union(AF.translate(m['acute'],-46,0),AF.translate(m['acute'],62,0))
    m['commaabove']=AF.translate(AF.rotate(comma_(),180,origin='centroid'),-44,96)
    m['cedilla']=P(n(8,20,d=-110,w=.4),n(38,-46,w=.72),n(-50,-92,d=196,w=.3));m['ogonek']=P(n(26,24,d=226,w=.4),n(-14,-46,w=.7),n(58,-82,d=24,w=.4));m['commaaccent']=AF.translate(comma_(),-44,-78)
    m['apos']=mv(comma_(),0,ASC-110)
    return m
CMB={0x300:'grave',0x301:'acute',0x302:'circumflex',0x303:'tilde',0x304:'macron',0x306:'breve',0x307:'dotaccent',0x308:'dieresis',0x30A:'ring',0x30B:'hungarumlaut',0x30C:'caron',0x326:'commaaccent',0x327:'cedilla',0x328:'ogonek'}
SPC={0x60:'grave',0xB4:'acute',0x2C6:'circumflex',0x2DC:'tilde',0xAF:'macron',0x2D8:'breve',0x2D9:'dotaccent',0xA8:'dieresis',0x2DA:'ring',0x2DD:'hungarumlaut',0x2C7:'caron',0xB8:'cedilla',0x2DB:'ogonek'}
def topx(g,top):
    top=min(top,g.bounds[3]);q=g.intersection(box(-500,top-66,1500,top+4));return (q.bounds[0]+q.bounds[2])/2
def botx(g):
    q=g.intersection(box(-500,-6,1500,70));q=g if q.is_empty else q;return (q.bounds[0]+q.bounds[2])/2
def anchors(name,g):
    cap=len(name)==1 and name.isupper();hi=name in 'bdfhklt' and len(name)==1
    top=CAP if cap else ASC if hi else X
    tx=topx(g,top)
    if name in('dotlessi','dotlessj','i','j'): tx=62+X*SH;top=X
    if name in 'CGOQSU' and cap: tx+=0
    if name=='L': tx=64+CAP*SH
    return (tx,max(top,g.bounds[3] if not(name in 'ij') else top)+20),(botx(g),0)
def composites(g,cps):
    m=marks();o={}
    for c in cps:
        d=unicodedata.normalize('NFD',chr(c))
        if len(d)<2: continue
        bs,ms=d[0],[ord(z) for z in d[1:]]
        if any(z not in CMB for z in ms): continue
        nm=bs;q=g[nm];top=any(z<0x320 or z==0x30C for z in ms)
        if bs in 'ij' and any(z<0x320 for z in ms): nm='dotless'+bs;q=g[nm]
        (tx,ty),(bx,by)=anchors(nm,q)
        for z in ms:
            k=CMB[z]
            if z==0x30C and bs in 'dltL': r=AF.translate(m['apos'],q.bounds[2]-(38 if bs in'dl' else 60 if bs=='L' else 26),(0 if bs!='t' else -40)-(26 if bs=='L' else 0));q=union(q,r);continue
            if z==0x327 and bs in 'GgKkLlNnRr': k='commaabove' if bs=='g' else 'commaaccent'
            if k in('cedilla','ogonek','commaaccent'):
                x=bx if k!='ogonek' else q.intersection(box(-500,-6,1500,60)).bounds[2]-34
                q=union(q,AF.translate(m[k],x,by))
            else:
                r=m[k]
                if bs in 'ij': r=union(star(-46,50,42,.52),star(46,50,42,.52)) if k=='dieresis' else AF.scale(r,.82,1,origin=(0,0))
                q=union(q,AF.translate(r,tx,ty))
        o[c]=q
    return o

# ---------------------------------------------------------------- spacing
from shapely.geometry import LineString
YS=list(range(-176,640,6));INF=1e6
def desk(g): return AF.affine_transform(g,[1,-SH,0,1,0,0])
def prof(g):
    g=desk(g);x0,y0,x1,y1=g.bounds;L=[];R=[]
    for y in YS:
        q=g.intersection(LineString([(x0-9,y+.3),(x1+9,y+.3)])) if y0<y<y1 else None
        if q is None or q.is_empty: L.append(INF);R.append(INF)
        else: L.append(q.bounds[0]);R.append(q.bounds[2])
    return L,R
def zone(g,name):
    h=g.bounds[3];return (0,X) if h<X+40 or (len(name)==1 and name.islower()) else (0,CAP)
def side(v,z,clip=62):
    q=[a for y,a in zip(YS,v) if z[0]+6<y<z[1]-6];q=[a for a in q if a<INF/2] and q;mn=min(q) if q else 0
    return mn,(sum(min(a-mn,clip) for a in q)/len(q) if q else 0)
def space(g,name,s=34):
    """-> shifted glyph, advance: equal average white on both sides"""
    if name in SMALL:
        x0,_,x1,_=desk(g).bounds;return AF.translate(g,SMALL[name]-x0,0),x1-x0+2*SMALL[name]
    L,R=prof(g);z=zone(g,name);l,al=side(L,z);r,ar=side([-v if v<INF/2 else INF for v in R],z)
    sl=max(12,s-al*.62) ;sr=max(12,s-ar*.62);dx=sl-l;return AF.translate(g,dx,0),-r+dx+sr
SMALL=dict(quoteright=24,quoteleft=24,quotesingle=28,quotedbl=28,quotedblright=24,quotedblleft=24,comma=26,semicolon=26,quotesinglbase=26,quotedblbase=26,asterisk=24,degree=24,trademark=24,ordfeminine=24,ordmasculine=24,underscore=0,bullet=40,periodcentered=40,asciicircum=26,guilsinglleft=28,guilsinglright=28,bar=44)
def kern(items,target=68):
    """items: name -> (glyph, advance). pairs -> design units"""
    pr={k:prof(g) for k,(g,w) in items.items()};out={};T1=62
    sm=lambda v:[min(v[max(0,i-4):i+5]) for i in range(len(v))]
    LL={k:sm(p[0]) for k,p in pr.items()};RR={k:sm([w-v if v<INF/2 else INF for v in pr[k][1]]) for k,(g,w) in items.items()}
    R0={k:[w-v if v<INF/2 else INF for v in pr[k][1]] for k,(g,w) in items.items()}
    for a,(ga,wa) in items.items():
        za=zone(ga,a)
        for c,(gc,wc) in items.items():
            zc=zone(gc,c);h=min(za[1],zc[1]);idx=[i for i,y in enumerate(YS) if 6<y<h-6]
            mean=sum(min(min(R0[a][i],T1)+min(pr[c][0][i],T1),T1*1.55) for i in idx)/len(idx)
            mn=min(x+y for x,y in zip(RR[a],LL[c]));k=(target+(9 if h>X+20 else 0)-mean)*.85
            if a in SMALL or c in SMALL or a in SPUN or c in SPUN: k=min(0,30-mn) if mn<INF/2 else -50
            k=max(-78,min(24,k));k=max(k,24-mn) if mn<INF/2 else k
            if abs(k)>=4: out[a,c]=k
    return out
SPUN=('period','endash','colon','hyphen','exclam','parenleft','parenright')
