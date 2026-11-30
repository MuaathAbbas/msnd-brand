"""«مُسْنَد» in Layla Thuluth (OFL), outlined: contextual forms by hand (font has GSUB only, no GPOS),
harakat centred over their letters. Thickened by a same-colour stroke (2.2% of the size) as approved (option أ)."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen as _SP
F=TTFont('/root/designer/fonts-dl/layla/LaylaThuluth/LaylaThuluth.ttf');G=F.getGlyphSet();HM=F['hmtx'];UPM=F['head'].unitsPerEm
SEQ=[('meeminitial','damma'),('seenmedial','sukun'),('noonmedial','fatha'),('dalfinal',None)]
def _dot():
    """The diamond dot: the smaller contour of behmedial (its dot below), returned as (recording, bounds)."""
    r=RecordingPen();G['behmedial'].draw(r);cs=[];cur=[]
    for op,a in r.value:
        cur.append((op,a))
        if op in('closePath','endPath'): cs.append(cur);cur=[]
    def bb(c):
        pts=[pt for op,a in c for pt in a];xs=[x for x,y in pts];ys=[y for x,y in pts];return min(xs),min(ys),max(xs),max(ys)
    c=min(cs,key=lambda c:(bb(c)[2]-bb(c)[0])*(bb(c)[3]-bb(c)[1]));return c,bb(c)
DOT,DOTB=_dot()
def bounds(g):
    p=BoundsPen(G);G[g].draw(p);return p.bounds
def word(size,fill,xr=0,base=0,gap=60):
    """Draw right-to-left from xr on baseline `base`. Returns (svg group, left x, top y, bottom y)."""
    k=size/UPM;d='';x=xr;ys=[]
    def put(g,tx,ty):
        nonlocal d
        p=SVGPathPen(G);G[g].draw(TransformPen(p,(k,0,0,-k,tx,ty)));d+=p.getCommands()
    for g,mk in SEQ:
        x-=HM[g][0]*k;put(g,x,base);b=bounds(g);ys+=[base-b[3]*k,base-b[1]*k]
        top=b[3]
        if g=='noonmedial':   # the font's medial noon has no dot: add the diamond dot above its tooth
            dw=DOTB[2]-DOTB[0];ddx=(b[0]+b[2])/2-(DOTB[0]+DOTB[2])/2;ddy=b[3]+70-DOTB[1]
            sp=SVGPathPen(G);tp=TransformPen(sp,(k,0,0,-k,x+ddx*k,base-ddy*k))
            for op,a in DOT: getattr(tp,op)(*a)
            d+=sp.getCommands();top=ddy+DOTB[3]-DOTB[1]+DOTB[1]
        if mk:
            mb=bounds(mk);cx=(b[0]+b[2])/2;my=top+gap-mb[1]   # sit `gap` units above the letter (or its dot)
            put(mk,x+(cx-(mb[0]+mb[2])/2)*k,base-(my-0)*k+0);ys.append(base-(my+mb[3]-mb[1])*k)
    sw=size*.022
    return f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>',x,min(ys),max(ys)
if __name__=='__main__':
    o,x,t,b=word(300,'#000',xr=950,base=330)
    open('/tmp/tl.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" width="1000" height="500"><rect width="1000" height="500" fill="#fff"/>{o}</svg>')
    print(x,t,b)
