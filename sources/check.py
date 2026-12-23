import pickle,sys,itertools,uharfbuzz as hb,re
from shapely import affinity as A
from shapely.ops import unary_union
F,order,fam=pickle.load(open('shapes-%s.pkl'%(sys.argv[1] if len(sys.argv)>1 else 'Bold'),'rb'))
font=hb.Font(hb.Face(hb.Blob.from_file_path('out/Najma-%s.ttf'%(sys.argv[1] if len(sys.argv)>1 else 'Bold'))))
D1=set('بنجخذزضظغف');D2=set('تيقة');D3=set('ثشپچڤ');HZ=set('أإآؤئ');NJ=set('اأإآدذرزوؤةىء')
def shape(w):
    b=hb.Buffer();b.add_str(w);b.guess_segment_properties();hb.shape(font,b);x=0;out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        g=F[order[i.codepoint]]
        if g is not None: out.append(A.translate(g,x+p.x_offset,p.y_offset))
        x+=p.x_advance
    return out
def test(w):
    u=unary_union([g.buffer(1) for g in shape(w)]);ps=list(u.geoms) if u.geom_type!='Polygon' else [u]
    exp=sum(c in D1|D2|D3|HZ for c in w)+1+sum(c in NJ for c in w[:-1])+(w[-1]=='ك')
    m=min((a.distance(b) for a,b in itertools.combinations(ps,2)),default=99)
    return len(ps),exp,round(m)
if __name__=='__main__':
    L='ابتثجحخدذرزسشصضطظعغفقكلمنهوي';bad=[];tight=[]
    for a in L:
        for b in L:
            for w in (a+b,'س'+a+b,a+b+'س','س'+a+b+'س'):
                if 'لا' in w and w.index('لا')>=0 and False: pass
                n,e,m=test(w)
                if n!=e: bad.append((w,n,e))
                elif m<18: tight.append((w,m))
    print('pairs bad',len(bad),bad[:70]);print('tight',len(tight),tight[:50])
    from pathlib import Path
    col=Path('sources/col.py')
    if col.exists():
        W=re.search(r"words=set\('''(.*?)'''",col.read_text(encoding='utf-8'),re.S)[1].split()
        B=[(w,)+test(w) for w in sorted(set(W))];print('words',[(w,n,e,m) for w,n,e,m in B if n!=e or m<18])
    else:
        print('word-list check skipped: sources/col.py is not in this project')
