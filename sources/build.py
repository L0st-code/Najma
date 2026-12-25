import sys,math,pen
WT=sys.argv[1] if len(sys.argv)>1 else 'Bold'
if WT=='Regular': pen.NIB.update(W=82.,t=16.)
from letters import *
import letters
from shapely import affinity
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
NAME='Najma';PS='Najma-'+WT;OUT='out/Najma-'+WT
SC=3.12;DY=47 if WT=='Bold' else 36            # optical size, and lift so the thick strokes sit on the line
G={};cm={}
FORM={'':(0,0),'.init':(0,1),'.medi':(1,1),'.fina':(1,0)}
for c,(fn,u,d,j) in LT.items():
    n='uni%04X'%c;cm[c]=n
    for s,(r,l) in FORM.items():
        if l and not j: continue
        G[n+s]=glyph(fn,u,d,r,l);G[n+s]['fam']=fn.__name__
for a,u,d in((0x627,'',''),(0x623,'h',''),(0x625,'','h'),(0x622,'m','')):
    for s in('','.fina'):
        r=1 if s else 0;G['la%04X%s'%(a,s)]=glyph(lamalef,u,d,r,0);G['la%04X%s'%(a,s)]['fam']='lamalef'
SHORT=[]
for c,fn,u in((0x631,rehs,''),(0x632,rehs,'1'),(0x648,waws,''),(0x624,waws,'h')):
    for s in('','.fina'):
        n='uni%04Xs%s'%(c,s);G[n]=glyph(fn,u,'',1 if s else 0,0);G[n]['fam']=fn.__name__;SHORT.append(('uni%04X%s'%(c,s),n))
def sym(c,n,g,W): cm[c]=n;G[n]=dict(g=soften(g,5) if g is not None else None,W=W,sym=1)
sym(0x20,'space',None,185);cm[0xA0]='space'
sym(0x621,'uni0621',affinity.translate(hamza(0,0,1.55),130,60),250)
G['uni0621']['fam']='hamza'
sym(0x640,'uni0640',S(nd(210,18,d=187),nd(-9,-1,d=187)),200)
sq=lambda x,y,s=1:S(nd(x+3,y+4,d=-45,w=.86*s),nd(x-3,y-4,d=-45,w=.86*s),t=66*s)
sym(0x2E,'period',star(100,0,72,.56),200)
sym(0x3A,'colon',union(star(100,0,66,.56),star(100,180,66,.56)),200)
com=lambda x,y:S(nd(x+34,y+70,d=200,w=.5),nd(x-14,y+36,d=-100,w=.8),nd(x+22,y-26,d=-60,w=.86))
sym(0x60C,'uni060C',com(96,-4),200);sym(0x61B,'uni061B',union(com(96,-20),star(108,170,64,.56)),210)
sym(0x21,'exclam',union(S(nd(104,AL+20,d=-88,w=1),nd(112,130,d=-88,w=.62)),star(112,0,70,.56)),220)
sym(0x61F,'uni061F',union(S(nd(262,300,d=80,w=.5),nd(190,410,d=180,w=.85),nd(84,320,d=-88,w=.98),nd(150,220,d=-40),nd(176,136,d=-100,w=.7)),star(168,0,70,.56)),310)
sym(0x2D,'hyphen',S(nd(210,128,d=184),nd(40,118,d=184)),250)
sym(0x2013,'endash',S(nd(296,130,d=184,w=.86),nd(40,117,d=184,w=.86)),336)
sym(0x2014,'emdash',S(nd(420,130,d=183),nd(40,116,d=183)),460)
sym(0x28,'parenleft',S(nd(196,470,d=235,w=.6,a=0),nd(76,180,d=-90,w=.8,a=0),nd(196,-110,d=-55,w=.6,a=0)),230)
sym(0x29,'parenright',S(nd(34,470,d=-55,w=.6,a=0),nd(154,180,d=-90,w=.8,a=0),nd(34,-110,d=235,w=.6,a=0)),230)
ch=lambda x:union(S(nd(x+110,260,d=222,w=.6,a=90),nd(x,150,d=222,w=.6,a=90)),S(nd(x,150,d=-42,w=.6,a=90),nd(x+110,40,d=-42,w=.6,a=90)))
rv=lambda x:affinity.scale(ch(x),-1,1,origin=(x+55,150))
sym(0xAB,'guillemotleft',union(ch(50),ch(190)),350);sym(0xBB,'guillemotright',union(rv(50),rv(190)),350)
sym(0x2026,'ellipsis',union(*[star(90+i*170,0,66,.56) for i in range(3)]),520)
sym(0x2F,'slash',S(nd(240,450,d=240,w=.8,a=0),nd(40,-60,d=240,w=.8,a=0)),270)
# ruqaa figures
D=[(star(120,170,84,.56),240),(S(nd(96,AL+6,d=-78),nd(123,195,w=.91),nd(122,2,d=-98,w=.97)),220),
(union(S(nd(100,AL+10,d=-78),nd(133,195,w=.92),nd(136,2,d=-96,w=.97)),S(nd(120,310,d=30,w=.6),nd(210,330,d=10,w=.9),nd(300,420,d=70,w=.5))),340),
(union(S(nd(100,AL+10,d=-78),nd(133,195,w=.92),nd(136,2,d=-96,w=.97)),S(nd(120,300,d=20,w=.6),nd(196,320,d=10,w=.9),nd(238,420,d=88,w=.5)),S(nd(236,340,d=-40,w=.7),nd(306,322,d=20,w=.9),nd(370,424,d=78,w=.5))),410),
(union(S(nd(270,400,d=196,w=.6),nd(120,330,d=-100,w=.95),nd(210,226,d=-6,w=.9)),S(nd(226,232,d=200,w=.8),nd(76,110,d=-96),nd(170,4,d=-4,w=.95),nd(286,44,d=32,w=.4))),320),
(S(nd(170,330,d=206,w=.8),nd(72,150,d=-92,w=.95),nd(166,8,d=2,w=.95),nd(280,140,d=92,w=.95),nd(166,326,d=140,w=.8)),340),
(union(S(nd(46,392,d=-32,w=.7),nd(130,362,w=.95),nd(234,392,d=22,w=.95)),S(nd(232,404,d=-80),nd(258,195,w=.92),nd(260,2,d=-96,w=.97))),350),
(union(S(nd(56,412,d=-52,w=.94),nd(142,210,w=.97),nd(196,2,d=-82,w=.98)),S(nd(330,418,d=250,w=.8,a=20),nd(196,2,d=248,w=.8,a=20))),390),
(union(S(nd(196,410,d=-82,w=.98),nd(248,196,w=.97),nd(342,6,d=-46,w=.9)),S(nd(200,400,d=250,w=.8,a=20),nd(62,-2,d=248,w=.8,a=20))),390),
(union(ring(130,310,66,76,.88),S(nd(194,330,d=-84),nd(212,170,w=.92),nd(206,2,d=-100,w=.97))),310)]
for i,(g,w) in enumerate(D): sym(0x660+i,'uni%04X'%(0x660+i),g,w)
# ---- Latin, western figures, symbols, accents
import latin,glyphsets
from pathlib import Path
from fontTools.agl import UV2AGL,toUnicode
LAT={**latin.lower(),**latin.upper(),**latin.digits()};LAT.update(latin.symbols(LAT))
CORE=set(glyphsets.unicodes_per_glyphset('GF_Latin_Core'))
for glyph_name in (Path(__file__).resolve().parents[1]/'GF_Latin_Core.txt').read_text(encoding='utf-8').splitlines():
    unicode_char=toUnicode(glyph_name.strip())
    if len(unicode_char)==1: CORE.add(ord(unicode_char))
CORE=sorted(CORE);AN={k:latin.anchors(k,g) for k,g in LAT.items() if (len(k)==1 or k in('dotlessi','dotlessj'))}
COMP=latin.composites(LAT,CORE);NM={}
for c in CORE:
    if c in cm or c in latin.CMB: continue
    u=UV2AGL.get(c) or 'uni%04X'%c;u={'germandbls':u}.get(u,u)
    alt={'uni00AD':'hyphen','uni00B5':'mu'}.get(u,u);g=COMP.get(c) if c in COMP else LAT.get(u)
    if c==0x2212: u='minus';g=LAT['minus']
    if c==0x237: u='dotlessj';g=LAT[u]
    if c==0x20AC: u='Euro';g=LAT[u]
    if c in latin.SPC: g=latin.marks()[latin.SPC[c]];g=affinity.translate(g,0,latin.X+20 if g.bounds[1]>-20 else 0)
    if g is None: print('no drawing for U+%04X %s'%(c,u));continue
    base=None
    if c in COMP: import unicodedata as ud;base=ud.normalize('NFD',chr(c))[0]
    NM[c]=u;cm[c]=u;g=latin.cl(g)
    if c in latin.SPC: x0,_,x1,_=latin.desk(g).bounds;g,W=affinity.translate(g,30-x0,0),x1-x0+60
    elif base:
        b0=latin.cl(LAT[base]);g1,W=latin.space(b0,base);dx=g1.bounds[0]-b0.bounds[0];g=affinity.translate(g,dx,0)
        q0=latin.desk(g).bounds
        if ud.normalize('NFD',chr(c))[1]==chr(0x30C) and base in 'dltL': W=max(W,q0[2]+16)
        elif base in 'ijI': pl,pr=max(0,8-q0[0]),max(0,q0[2]+8-W);g=affinity.translate(g,pl,0);W+=pl+pr
    else: g,W=latin.space(g,u)
    G[u]=dict(g=g,W=W,sym=1,lat=1,base=base)
    if u in AN: b0=latin.cl(LAT[u]);G[u]['an']=[(x+g.bounds[0]-b0.bounds[0],y) for x,y in AN[u]]
g,W=latin.space(latin.cl(LAT['dotlessj']),'dotlessj');cm[0x237]='dotlessj'
MK=latin.marks()
for c,k in latin.CMB.items(): G['uni%04X'%c]=dict(g=latin.cl(MK[k],5),W=0,lmark=1 if c<0x320 else 0,lat=1);cm[c]='uni%04X'%c
# vowel marks
MKS={0x64E:(S(nd(56,14,d=208,w=.55),nd(-56,-22,d=208,w=.55)),1),0x650:(S(nd(56,14,d=208,w=.55),nd(-56,-22,d=208,w=.55)),0),
0x651:(union(S(nd(64,40,d=-100,w=.42),nd(40,-14,d=195,w=.46),nd(10,6,d=95,w=.4)),S(nd(10,24,d=-95,w=.42),nd(-22,-18,d=185,w=.46),nd(-52,14,d=100,w=.4))),1),
0x652:(ring(0,0,28,28,.42),1),0x64F:(S(nd(6,44,d=170,w=.42),nd(-20,18,d=-70,w=.42),nd(22,20,d=80,w=.42),nd(10,40,d=170,w=.42),nd(26,0,d=-100,w=.42),nd(-46,-46,d=215,w=.36)),1)}
MKS[0x64B]=(union(*[affinity.translate(MKS[0x64E][0],0,k) for k in(-22,34)]),1);MKS[0x64D]=(MKS[0x64B][0],0);MKS[0x64C]=(union(MKS[0x64F][0],affinity.translate(affinity.scale(MKS[0x64F][0],.8,.8),-66,6)),1)
for c,(g,t) in MKS.items(): n='uni%04X'%c;cm[c]=n;G[n]=dict(g=soften(g,3),W=0,mark=t)
nd_=union(S(nd(90,-40),nd(90,400),nd(360,400),nd(360,-40),nd(90,-40),w=.3,a=45));G['.notdef']=dict(g=nd_,W=450,sym=1)
# ---- transform to font space
F={}
for n,q in G.items():
    F[n]=affinity.affine_transform(q['g'],[SC,0,0,SC,0,0 if 'mark' in q or 'lat' in q else DY*SC]) if q['g'] is not None else None
def nm(n): return n in G
# ---- optical spacing between letters that do not join
NJ=[n for n,q in G.items() if q.get('fam') in('alef','dal','reh','waw','lamalef') and not n.endswith(('.init','.medi'))]
NX=[n for n,q in G.items() if q.get('fam') and not n.endswith(('.fina','.medi'))]
def simple(g): return g.simplify(6)
sf={n:simple(F[n]) for n in set(NJ+NX)}
rules=[]
def spacing(a,b,target,lift):
    A=sf[a];Bq=affinity.translate(sf[b],0,lift*SC);best=None
    lo,hi=-460,340
    def d(k): return affinity.translate(Bq,-(G[b]['W']*SC+k),0).distance(A)
    for _ in range(12):
        m=(lo+hi)/2
        if d(m)<target: lo=m
        else: hi=m
    return hi
TG=120 if WT=='Bold' else 132
for b in NX:
    by={}
    for a in NJ:
        k=spacing(a,b,TG,0) if not b.endswith('.init') else max(spacing(a,b,TG,24),*[spacing(a,b,60,z) for z in(8,48,72,96,125)])
        k=max(-380,min(300,k));by.setdefault(int(math.ceil(k/16)*16),[]).append(a)
    for k,al in by.items():
        if k: rules.append(f"pos [{' '.join(al)}] {b}' {k};")
fea='languagesystem DFLT dflt;languagesystem latn dflt;languagesystem arab dflt;\n'
for s in('init','medi','fina'): fea+=f'feature {s} {{ '+' '.join(f'sub {n} by {n}.{s};' for n in cm.values() if f'{n}.{s}' in G)+f' }} {s};\n'
fea+='feature rlig {'+' '.join(f"sub uni0644.init uni{a:04X}.fina by la{a:04X};sub uni0644.medi uni{a:04X}.fina by la{a:04X}.fina;" for a in(0x627,0x623,0x625,0x622))+'} rlig;\n'
BL=[n for c in(0x628,0x67E,0x64A,0x62C,0x686) for n in('uni%04X.init'%c,) if n in G]+['uni0628','uni067E','uni064A']
fea+='@BL=['+' '.join(BL)+'];feature calt { lookupflag IgnoreMarks; '+' '.join(f"sub {a}' @BL by {z};" for a,z in SHORT)+' } calt;\n'
an=lambda x,y:f'<anchor {round(x*SC)} {round((y+DY)*SC)}>'
fea+='feature curs { lookup C { lookupflag RightToLeft;\n'
for n,q in G.items():
    if 'fam' not in q: continue
    r=n.endswith(('.medi','.fina'));l=n.endswith(('.init','.medi'))
    if r or l: fea+=f"pos cursive {n} {an(q['W'],q['e']) if r else '<anchor NULL>'} {an(0,0) if l else '<anchor NULL>'};\n"
fea+='} C; } curs;\n'
# long words: the more letters climb behind a high-entry final, the deeper that final settles
I=[n for n in G if n.endswith('.init')];M=[n for n in G if n.endswith('.medi')]
dr=[]
for n,q in G.items():
    if n.endswith('.fina') and q.get('fam') in('yeh','noon','qaf','seen','sad','lam','ain','hah','meem','reh','waw'):
        for k in range(5,-1,-1):
            E=q['e']+letters.SL*(215+225*k);a=max(0,min(60,.6*(E-88)))
            if a>6: dr.append((k,f"pos @INI {'@MED '*k}{n}' <0 {-round(a*SC)} 0 0>;"))
dr.sort(key=lambda z:-z[0])
fea+='@INI=['+' '.join(I)+'];@MED=['+' '.join(M)+'];\nfeature dist { lookup SETTLE { lookupflag IgnoreMarks;\n'+'\n'.join(z[1] for z in dr)+'\n} SETTLE; } dist;\n'
KI={n:(q['g'],q['W']) for n,q in G.items() if q.get('lat') and not q.get('base') and 'lmark' not in q and (len(n)==1 or n in latin.SMALL or n in 'zero one two three four five six seven eight nine germandbls ae oe AE OE oslash Oslash ampersand question'.split())}
for n in latin.SPUN: KI[n]=(affinity.translate(G[n]['g'],0,DY),G[n]['W'])
KP=latin.kern(KI);CL={}
for n,q in G.items():
    if q.get('base'): CL.setdefault(q['base'],[]).append(n)
def grp(n): return [n]+CL.get(n,[])
lk=[]
for (a,c),k in KP.items():
    A_,C_=grp(a),grp(c);v=round(k*SC)
    if len(A_)==len(C_)==1: lk.append(f'pos {a} {c} {v};')
    else: lk.append(f"enum pos [{' '.join(A_)}] [{' '.join(C_)}] {v};")
LET=[x for n in KI if len(n)==1 for x in grp(n)]
lk.append(f"enum pos [{' '.join(LET)}] space {-round(56*SC)};")
print(len(KP),'latin pairs')
fea+='feature kern { lookup ARAB {'+'\n'.join(rules)+'} ARAB;\nlookup LATN {'+'\n'.join(lk)+'} LATN;} kern;\n'
mt=[n for n,q in G.items() if q.get('mark')==1];mb=[n for n,q in G.items() if q.get('mark')==0]
def b_(g): return g.bounds
fea+=''.join(f"markClass {n} <anchor 0 {round(F[n].bounds[1])}> @T;\n" for n in mt)+''.join(f"markClass {n} <anchor 0 {round(F[n].bounds[3])}> @B;\n" for n in mb)
ml=[n for n,q in G.items() if 'lmark' in q]
fea+=''.join(f"markClass {n} <anchor 0 0> @L{'T' if G[n]['lmark'] else 'B'};\n" for n in ml)
fea+='feature ccmp { lookup DOT { sub i\' @LT by dotlessi;sub j\' @LT by dotlessj; } DOT; } ccmp;\n'
fea+='feature mark {\n'
for n,q in G.items():
    if 'an' in q: (tx,ty),(bx,by)=q['an'];fea+=f"pos base {n} <anchor {round(tx*SC)} {round(ty*SC)}> mark @LT <anchor {round(bx*SC)} {round(by*SC)}> mark @LB;\n"
for n,q in G.items():
    if 'fam' in q:
        x0,y0,x1,y1=F[n].bounds;tx=(q.get('top') or ((x0+x1)/2/SC,0))[0]*SC;bx=(q.get('bot') or ((x0+x1)/2/SC,0))[0]*SC
        fea+=f"pos base {n} <anchor {round(tx)} {round(y1+44)}> mark @T <anchor {round(bx)} {round(min(y0,0)-44)}> mark @B;\n"
fea+='} mark;\nfeature mkmk {'+' '.join(f"pos mark {n} <anchor 0 {round(F[n].bounds[3]+32)}> mark @T;" for n in mt)+'} mkmk;\n'
fea+='table GDEF { GlyphClassDef ['+' '.join(n for n in G if 'mark' not in G[n] and 'lmark' not in G[n])+'],,['+' '.join(mt+mb+ml)+'],; } GDEF;\n'
# Keep the feature source beside the editable UFO export so the standard
# Google Fonts builder can reproduce the shaping rules.
from pathlib import Path
from defcon import Font as UFOFont
order=['.notdef','space']+[n for n in G if n not in('.notdef','space')]
fb=FontBuilder(2000,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap(cm);gl={};npt=0
for n in order:
    t=TTGlyphPen(None)
    if F[n] is not None:
        pn=Cu2QuPen(t,.6,all_quadratic=True)
        q=G[n];kp=[]
        if 'fam' in q:                   # joins stay square so neighbours interlock without a notch
            hx,hy=pen.NIB['W']/2*math.cos(math.radians(52)),pen.NIB['W']/2*math.sin(math.radians(52));ends=[]
            if n.endswith(('.init','.medi')): ends.append((-letters.J,-letters.J*letters.SL))
            if n.endswith(('.medi','.fina')): ends.append((q['W']+letters.J,q['e']+letters.J*letters.SL))
            kp=[((x+s*hx)*SC,(y+s*hy+DY)*SC) for x,y in ends for s in(1,-1)]
        for c in outline(F[n],keep=kp):
            f=lambda p:(float(p[0]),float(p[1]))
            pn.moveTo(f(c[0][0]))
            for s in c: pn.curveTo(f(s[1]),f(s[2]),f(s[3]))
            pn.closePath()
    gl[n]=t.glyph()
fb.setupGlyf(gl)
ufo=UFOFont()
ufo.info.unitsPerEm=2000
ufo.info.familyName=NAME
ufo.info.styleName=WT
ufo.info.fullName=NAME+' '+WT
ufo.info.postscriptFontName=PS
ufo.info.copyright='Copyright 2026 The Najma Project Authors (https://github.com/L0st-code/Najma)'
ufo.info.openTypeOS2WeightClass=700 if WT=='Bold' else 400
ufo.info.ascender=2360
ufo.info.descender=-1040
reverse_cmap={}
for codepoint,glyph_name in cm.items(): reverse_cmap.setdefault(glyph_name,[]).append(codepoint)
for n in order:
    ug=ufo.newGlyph(n)
    ug.width=round(G[n]['W']*SC)
    ug.unicodes=reverse_cmap.get(n,[])
    gl[n].draw(ug.getPen(),fb.font['glyf'])
ufo.features.text=fea
ufo_path=Path(__file__).resolve().parent/f'Najma-{WT}.ufo'
ufo.save(ufo_path)
print('Wrote source-derived',ufo_path.name,len(ufo),'glyphs')
g_=fb.font['glyf'];fb.setupHorizontalMetrics({n:(round(G[n]['W']*SC),getattr(g_[n],'xMin',0) or 0) for n in order})
fb.setupHorizontalHeader(ascent=2360,descent=-1040)
fb.setupNameTable(dict(copyright='Copyright 2026 The Najma Project Authors (https://github.com/L0st-code/Najma)',familyName=NAME,styleName=WT,uniqueFontIdentifier='1.000;NJMA;'+PS,fullName=NAME+' '+WT,psName=PS,version='Version 1.000',manufacturer='Atlanta',designer='Atlanta',description='Original Arabic Ruqaa and Latin display typeface written with a digital reed pen.',licenseDescription='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',licenseInfoURL='https://openfontlicense.org'))
fb.setupOS2(sTypoAscender=2360,sTypoDescender=-1040,sTypoLineGap=0,usWinAscent=2520,usWinDescent=1120,usWeightClass=700 if WT=='Bold' else 400,achVendID='NJMA',sxHeight=round(latin.X*SC),sCapHeight=round(latin.CAP*SC),fsSelection=0x20 if WT=='Bold' else 0x40);fb.font['head'].macStyle=int(WT=='Bold');fb.setupPost(underlinePosition=-260,underlineThickness=130)
addOpenTypeFeaturesFromString(fb.font,fea)
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.ttProgram import Program
o2=fb.font['OS/2'];o2.version=4;o2.fsType=0;o2.fsSelection|=1<<7;o2.recalcUnicodeRanges(fb.font);o2.ulCodePageRange1=(1<<6)|(1<<4)|(1<<1)|1;o2.ulCodePageRange2=0
fb.font['head'].fontRevision=1.0;fb.font['name'].names=[r for r in fb.font['name'].names if r.platformID==3]
g=newTable('gasp');g.version=1;g.gaspRange={65535:15};fb.font['gasp']=g
p=newTable('prep');p.program=Program();p.program.fromBytecode([0xb8,1,0xff,0x85,0xb0,4,0x8d]);fb.font['prep']=p
m=newTable('meta');m.data={'dlng':'Arab','slng':'Arab,Latn'};fb.font['meta']=m
fb.save(OUT+'.ttf');fb.font.flavor='woff2';fb.font.save(OUT+'.woff2')
print(len(order),'glyphs',len(rules),'kern rules')

import pickle;pickle.dump((F,order,{n:(q.get('fam'),n) for n,q in G.items()}),open('shapes-%s.pkl'%WT,'wb'))
