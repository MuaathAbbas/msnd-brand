"""Logistics icon v2: a map location pin with the mark inside (user's idea, 2026-11-24).
أ navy pin on white, ب white pin on navy, ج teal pin with a white disc holding the mark."""
import sys,math;sys.path.insert(0,'/root/designer/logo10')
from store import mark_at,box,O,NAVY
T1,T2='#00B4C8','#0592a9'
K=35;cx,cy=512,402;R=7*K;ty=cy+13*K   # classic map-pin proportions: head radius 7, tip 13 below the centre
def pin_d():
    """Classic pin: round head whose sides leave the circle's widest points vertically and curve smoothly into the tip."""
    c=3.87*K;r=R;b=5.25*K
    return (f'M{cx} {cy-r}C{cx-c:.1f} {cy-r} {cx-r} {cy-c:.1f} {cx-r} {cy}C{cx-r} {cy+b:.1f} {cx} {ty} {cx} {ty}'
            f'C{cx} {ty} {cx+r} {cy+b:.1f} {cx+r} {cy}C{cx+r} {cy-c:.1f} {cx+c:.1f} {cy-r} {cx} {cy-r}Z')
def pin(icon_bg,fill,mark_dark,disc=None,shadow='#00B4C8'):
    o=f'<ellipse cx="{cx}" cy="{ty+6}" rx="104" ry="18" fill="{shadow}" opacity=".35"/>'
    o+=f'<path d="{pin_d()}" fill="{fill}" stroke="{fill}" stroke-width="22" stroke-linejoin="round"/>'
    if disc: o+=f'<circle cx="{cx}" cy="{cy}" r="{R-34}" fill="{disc}"/>';m,_=mark_at(mark_dark,cx,cy+10,365)
    else: m,_=mark_at(mark_dark,cx,cy+6,370)
    return box(icon_bg,o+m)
if __name__=='__main__':
    O.joinpath('log2-a.svg').write_text(pin('#ffffff',NAVY,1))
    O.joinpath('log2-b.svg').write_text(pin(NAVY,'#ffffff',0))
    O.joinpath('log2-c.svg').write_text(pin('#ffffff',f'url(#none)',0).replace('url(#none)',T1).replace('<rect width','<defs/><rect width',1) if False else pin('#ffffff',T1,0,disc='#ffffff',shadow=NAVY))
    O.joinpath('log2-d.svg').write_text(pin(NAVY,T1,0,disc='#ffffff',shadow='#ffffff'))
    print('ok')
