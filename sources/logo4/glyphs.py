from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import json
f=TTFont('/usr/share/fonts/truetype/noto/NotoSansOldSouthArabian-Regular.ttf')
g=f.getGlyphSet();m=f.getBestCmap();o={}
for k,c in dict(m=0x10a63,s=0x10a6f,n=0x10a6c,d=0x10a75,sep=0x10a7d,s1=0x10a6a).items():
    b=BoundsPen(g);g[m[c]].draw(b);x,y,X,Y=b.bounds
    p=SVGPathPen(g);g[m[c]].draw(TransformPen(p,(1,0,0,-1,-x,Y)))
    o[k]=dict(d=p.getCommands(),w=X-x,h=Y-y,top=Y,adv=f['hmtx'][m[c]][0])
json.dump(o,open('glyphs.json','w'))
print({k:{a:b for a,b in v.items() if a!='d'} for k,v in o.items()},f['name'].getDebugName(13))
x=20;s=''
for k in ['d','n','s','m','sep','s1']:
    v=o[k];s+=f'<g transform="translate({x} {900-v["top"]})"><path d="{v["d"]}"/></g>';x+=v['w']+140
open('raw.html','w').write(f'<body style="margin:0"><svg width="1000" height="300" viewBox="0 0 {x} 1050">{s}</svg>')
