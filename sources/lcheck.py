import pickle,sys,uharfbuzz as hb
from shapely import affinity
WT=sys.argv[1];F,order,_=pickle.load(open(f'shapes-{WT}.pkl','rb'));face=hb.Face(hb.Blob.from_file_path(f'out/FagrAtlanta-{WT}.ttf'));font=hb.Font(face)
S={n:(g.simplify(3) if g is not None else None) for n,g in F.items()}
def gap(t):
    b=hb.Buffer();b.add_str(t);b.guess_segment_properties();hb.shape(font,b);x=0;P=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        g=S[order[i.codepoint]];P.append(affinity.translate(g,x+p.x_offset,p.y_offset) if g is not None else None);x+=p.x_advance
    return min((P[i].distance(P[i+1]) for i in range(len(P)-1) if P[i] is not None and P[i+1] is not None),default=9e9)
az='abcdefghijklmnopqrstuvwxyz';AZ=az.upper();acc='äöüéèêëíìîïñçşßåøæœčšžěřťďľłąęőűğıÄÖÜÉÇŠŽÅØ'
L=[a+c for a in az+AZ+'0123456789' for c in az+AZ+'0123456789.,-’”?!)']+[a+c for a in acc for c in az+acc]+[a+c for a in az+AZ for c in acc]
r=sorted((gap(t),t) for t in L);print(WT,len(r),'pairs; touching',[t for d,t in r if d<=0],'\ntight<45',[(t,round(d)) for d,t in r if 0<d<45][:60])
