"""Option A (weave) with lower, wider, softer arches: two little hills."""
from pathlib import Path
O=Path('/root/designer/logo8/svg2');O.mkdir(exist_ok=True)
BASE=800
def arch(cx,H,S,r,kind):
    top=BASE-H;half=S*H
    if kind=='line':                       # straight legs, rounded apex
        a=(cx-S*r,top+r);b=(cx+S*r,top+r);ext=S*60
        return f'M{cx-half-ext:.1f} {BASE+60}L{a[0]:.1f} {a[1]:.1f}Q{cx} {top} {b[0]:.1f} {b[1]:.1f}L{cx+half+ext:.1f} {BASE+60}'
    # 'hill': smooth bell, horizontal at the top, steady slope near the feet
    x0,x1=cx-half,cx+half;k=r                # k: how flat/broad the top is (0..1)
    t=60/(H*0.62);ex=half*0.32*t
    return (f'M{x0-ex:.1f} {BASE+60}L{x0:.1f} {BASE}'
            f'C{x0+half*0.32:.1f} {BASE-H*0.62:.1f} {cx-half*k:.1f} {top:.1f} {cx:.1f} {top:.1f}'
            f'C{cx+half*k:.1f} {top:.1f} {x1-half*0.32:.1f} {BASE-H*0.62:.1f} {x1:.1f} {BASE}L{x1+ex:.1f} {BASE+60}')
def mark(H,S,r,kind='line',w=160,gap=22,dark=False):
    bg='#071c3a' if dark else '#ffffff';half=S*H;shift=1.21*half;cA=half+w;cB=cA+shift
    A,B=arch(cA,H,S,r,kind),arch(cB,H,S,r,kind)
    W=cB+half+w;top=BASE-H-w/2-6
    a,b,c=('#3f86f0','#1e56b8','#163f8f') if dark else ('#0a4aae','#0B2D5B','#061a45')
    st=lambda d,col,ww=w:f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{ww}" stroke-linejoin="round"/>'
    body=(f'<defs><linearGradient id="gA" gradientUnits="userSpaceOnUse" x1="{cA-half}" y1="{top}" x2="{cA+half}" y2="{BASE}"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
          f'<linearGradient id="gB" gradientUnits="userSpaceOnUse" x1="{cB-half}" y1="{top}" x2="{cB+half}" y2="{BASE}"><stop offset="0" stop-color="#00d2ec"/><stop offset="1" stop-color="#0592a9"/></linearGradient>'
          f'<clipPath id="base"><rect x="-500" y="-500" width="{W+1000}" height="{BASE+500}"/></clipPath></defs>'
          f'<g clip-path="url(#base)">{st(B,"url(#gB)")}{st(A,bg,w+2*gap)}{st(A,"url(#gA)")}</g>')
    vb=(0,top,W,BASE-top)
    up=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" width="{vb[2]:.0f}" height="{vb[3]:.0f}">{body}</svg>'
    rot=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb[3]:.0f} {vb[2]:.0f}" width="{vb[3]:.0f}" height="{vb[2]:.0f}"><g transform="translate(0 {vb[2]:.0f}) rotate(-90)">{up}</g></svg>'
    return up,rot
P={'p1':(720,.55,150,'line'),'p2':(560,.80,190,'line'),'p3':(460,1.00,240,'line'),'p4':(380,1.25,260,'line'),'p5':(470,1.00,.55,'hill'),'p6':(380,1.30,.70,'hill')}
for n,(H,S,r,k) in P.items():
    for dark,v in ((0,'color'),(1,'dark')):
        up,rot=mark(H,S,r,k,dark=dark);O.joinpath(f'{n}-{v}.svg').write_text(up);O.joinpath(f'{n}-{v}-rot.svg').write_text(rot)
print('ok')
