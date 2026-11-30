"""Compare nib5 variants (zoomed) before switching the ideas over."""
import sys;sys.argv=['x'];sys.path.insert(0,'/root/designer/logo9')
import ideas,pen
from ideas import nib5,O
V=[('a',dict(ys=600,vt=-.30,hole=.50)),('b',dict(ys=600,vt=-.22,hole=.50)),('c',dict(ys=600,vt=-.14,hole=.50))]
for n,kw in V:
    for dark,v in ((0,'color'),(1,'dark')):
        bg='#071c3a' if dark else '#ffffff'
        o,d=nib5(bg,**kw)
        up=pen.mark('shade',dark,legB=True,holeB=ideas.HOLE,under=o,under_mask=d)[0]
        ideas.save(f'n5{n}-{v}',up);ideas.save(f'n5{n}b-{v}',ideas.recolor(up,ideas.BRZ))
print('ok')
