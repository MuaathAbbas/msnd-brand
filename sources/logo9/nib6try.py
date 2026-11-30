"""Classic symmetric nib variants (n6a on the leg's centreline, n6b narrower and shifted outward)."""
import sys;sys.path.insert(0,'/root/designer/logo9')
import ideas,pen
from ideas import nib6,save,recolor,BRZ
V=[('a',dict()),('b',dict(w0=.40,va=-.10))]
for n,kw in V:
    for dark,v in ((0,'color'),(1,'dark')):
        bg='#071c3a' if dark else '#ffffff'
        o,d=nib6(bg,**kw)
        up=pen.mark('shade',dark,legB=True,holeB=ideas.HOLE,under=o,under_mask=d)[0]
        save(f'n6{n}-{v}',up);save(f'n6{n}b-{v}',recolor(up,BRZ))
print('ok')
