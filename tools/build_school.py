"""產生 data/school.js：里界來自 tools/map-data/villages.geojson（內政部國土測繪中心 2026-11-26 版），
學區來自新北市 115 學年度國小／國中學區一覽表、桃園市 115 學年度龜山區國中小學區一覽表。
執行：python3 tools/build_school.py"""
import json,math,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=json.load(open(os.path.join(ROOT,'tools/map-data/villages.geojson')))
def dp(pts,eps):
    if len(pts)<4:return pts
    a,b=pts[0],pts[-1]
    def d(p):
        x0,y0=p;x1,y1=a;x2,y2=b
        den=math.hypot(x2-x1,y2-y1) or 1e-12
        return abs((y2-y1)*x0-(x2-x1)*y0+x2*y1-y2*x1)/den
    i,m=max(((i,d(p)) for i,p in enumerate(pts[1:-1],1)),key=lambda t:t[1])
    if m>eps:return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps)
    return [a,b]
def simp(r,eps=0.00002):
    h=len(r)//2
    s=dp(r[:h+1],eps)[:-1]+dp(r[h:],eps)
    return [[round(y,6),round(x,6)] for x,y in s]
from school_table import R,NEWNOTE,SRC
V=[]
for f in G['features']:
    p=f['properties'];t=p['TOWNNAME'][:2];n=p['VILLNAME']
    if not n or (t,n) not in R:continue
    g=f['geometry'];polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    es,jh,esd,jhd=R[(t,n)]
    V.append({'n':n,'t':t,'es':es,'jh':jh,'esd':esd,'jhd':jhd,'p':[simp(poly[0]) for poly in polys]})
miss=[k for k in R if not any(v['t']==k[0] and v['n']==k[1] for v in V)]
assert not miss,miss
head='/* 學區：自動產生，請改 tools/school_table.py 後執行 python3 tools/build_school.py */\n'
open(os.path.join(ROOT,'data/school.js'),'w').write(head+'window.SCHOOL='+json.dumps({'updated':'2026-12-10','v':V,'note':NEWNOTE,'src':SRC},ensure_ascii=False,separators=(',',':'))+';\n')
print(len(V),'villages', os.path.getsize(os.path.join(ROOT,'data/school.js')))
