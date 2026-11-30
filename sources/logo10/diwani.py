"""«مسند» in Layla Diwani (OFL), shaped by hand: meeminitial, seenmedial, noonmedial, dalfinal (right to left)."""
import sys;sys.path.insert(0,'/root/designer/logo10')
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont('/root/designer/fonts-dl/ldw/LaylaDiwani/LaylaDiwani.ttf');G=F.getGlyphSet();HM=F['hmtx']
SEQ=['meeminitial','seenmedial','noonmedial','dalfinal']
def word(seq=SEQ,size=200,fill='#000',xr=0,base=0,extra=None):
    """Return (svg paths, bounds) drawing glyph names right-to-left; extra = list of (glyph, dx, dy) marks in em units relative to a glyph index."""
    k=size/F['head'].unitsPerEm;o='';x=xr;pos=[]
    for g in seq:
        x-=HM[g][0]*k;pos.append(x)
        p=SVGPathPen(G);G[g].draw(TransformPen(p,(k,0,0,-k,x,base)));o+=f'<path d="{p.getCommands()}" fill="{fill}"/>'
    for g,i,dx,dy in (extra or []):
        p=SVGPathPen(G);G[g].draw(TransformPen(p,(k,0,0,-k,pos[i]+dx*k,base-dy*k)));o+=f'<path d="{p.getCommands()}" fill="{fill}"/>'
    return o,x
if __name__=='__main__':
    print([g for g in F.getGlyphOrder() if any(s in g.lower() for s in ('dot','fatha','damma','sukun','uni064','uni0652'))][:40])
    o,x=word(size=300,xr=900,base=300)
    open('/tmp/dw.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" width="1000" height="500"><rect width="1000" height="500" fill="#fff"/>{o}</svg>')
