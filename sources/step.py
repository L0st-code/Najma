# inside a word: how far does each new group start above the line, and how wide is the white gap before it?
import sys,pickle,re,uharfbuzz as hb
from shapely import affinity as A
from shapely.geometry import box
from shapely.ops import unary_union
w=sys.argv[1];wt=sys.argv[2] if len(sys.argv)>2 else 'Bold'
import os
F,order,fam=pickle.load(open(os.path.join(w,'shapes-%s.pkl'%wt),'rb'));font=hb.Font(hb.Face(hb.Blob.from_file_path(os.path.join(w,'out/FagrAtlanta-%s.ttf'%wt))))
W=re.search(r"words=set\('''(.*?)'''",open('/home/claude/font/col.py').read(),re.S)[1].split()+'موسيقى المصريين الفنانين مديرين طريقين كاتبين عربيات مدرسين جديدين ورجالة ضروري دورين وزيرين الراجل بحرية حرية تجريبي ترابيزة أوبرا كوبري غريبة'.split()
U=3.12;res=[]
for x in sorted(set(W)):
    b=hb.Buffer();b.add_str(x);b.guess_segment_properties();hb.shape(font,b);px=0;gl=[]
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        n=order[i.codepoint];gl.append((n,A.translate(F[n],px+q.x_offset,q.y_offset),q.y_offset));px+=q.x_advance
    gl=gl[::-1]   # reading order
    for a,c in zip(gl,gl[1:]):
        if c[0].endswith('.init') and not a[0].endswith(('.init','.medi')):
            # optical gap: mean horizontal white between them over the band of the teeth
            t=[]
            for y in range(40,520,40):
                s=box(-9999,y,9999,y+8);l,r=a[1].intersection(s),c[1].intersection(s)
                if not l.is_empty and not r.is_empty:t.append((l.bounds[0]-r.bounds[2])/U)
            res.append((round(c[2]/U),round(min(t)) if t else None,x,c[0]))
print('highest starts',sorted([(h,x) for h,_,x,_ in res],reverse=True)[:10]);print('widest gaps',sorted([(g,x) for _,g,x,_ in res if g is not None],reverse=True)[:12]);print('mean start %.0f'%(sum(r[0] for r in res)/len(res)))
