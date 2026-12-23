"""«مُسْنَد» in Layla Thuluth (OFL), outlined: contextual forms by hand (font has GSUB only, no GPOS),
harakat centred over their letters. Thickened by a same-colour stroke (2.2% of the size) as approved (option أ)."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont('/root/designer/fonts-dl/layla/LaylaThuluth/LaylaThuluth.ttf');G=F.getGlyphSet();HM=F['hmtx'];UPM=F['head'].unitsPerEm
SEQ=[('meeminitial','damma'),('seenmedial','sukun'),('noonmedial','fatha'),('dalfinal',None)]
# The bundled Layla Thuluth noonmedial already outlines its diamond dot.
# The fatha is a separate, higher stroke. Never clone the dot from beh.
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
        if mk:
            mb=bounds(mk)
            cx=(b[0]+b[2])/2
            # Keep the fatha clear of the intrinsic dot, even after thickening.
            my=b[3]+gap+(70 if g=='noonmedial' else 32)-mb[1]
            put(mk,x+(cx-(mb[0]+mb[2])/2)*k,base-my*k)
            ys.append(base-(my+mb[3])*k)
    sw=size*.022
    return f'<path d="{d}" fill="{fill}" stroke="{fill}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>',x,min(ys),max(ys)
if __name__=='__main__':
    o,x,t,b=word(300,'#000',xr=950,base=330)
    open('/tmp/tl.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" width="1000" height="500"><rect width="1000" height="500" fill="#fff"/>{o}</svg>')
    print(x,t,b)
