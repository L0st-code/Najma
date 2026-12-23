import sys,pickle,re
import uharfbuzz as hb
# how high does the first letter of each joined group start above the line? (design units, 100 = about one stroke)
p=sys.argv[1];F=hb.Font(hb.Face(hb.Blob.from_file_path(p)))
W=re.search(r"words=set\('''(.*?)'''",open('/home/claude/font/col.py').read(),re.S)[1].split()+'موسيقى مستشفى إمتى معنى بيحكي يمشي فلسطين المصريين منتهى سعيد مجتمع تعليق طريق تلاتين نفسي كتبتلي بيستنى'.split()
r=[]
for w in sorted(set(W)):
    b=hb.Buffer();b.add_str(w);b.guess_segment_properties();hb.shape(F,b)
    r.append((round(max(q.y_offset for q in b.glyph_positions)/3.12),w))
r.sort(reverse=True);print('worst',r[:16]);print('over 180:',sum(a>180 for a,_ in r),'over 140:',sum(a>140 for a,_ in r),'of',len(r))
