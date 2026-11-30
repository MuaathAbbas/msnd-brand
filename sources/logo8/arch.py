"""Method the user asked for: draw ONE arch (the right curve), copy-paste it as the second, then combine at the crossing."""
from pathlib import Path
O=Path('/root/designer/logo8/svg')
H,BASE,S=720,800,0.55          # arch height, baseline, leg slant (dx per dy)
def arch(cx,r=150):
    """One ribbon arch (Λ): two slanted legs meeting at a rounded apex; r = how far down each leg the rounding starts."""
    top=BASE-H
    L=(cx-S*(H+60),BASE+60);R=(cx+S*(H+60),BASE+60)          # feet, extended below the baseline (clipped later)
    a=(cx-S*r,top+r);b=(cx+S*r,top+r)                          # where the rounding starts on each leg
    return f'M{L[0]:.1f} {L[1]}L{a[0]:.1f} {a[1]:.1f}Q{cx} {top} {b[0]:.1f} {b[1]:.1f}L{R[0]:.1f} {R[1]}'
def svg(body,vb='60 40 1480 800',w=1480,h=800):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{body}</svg>'
def defs(dark):
    a,b,c=('#3f86f0','#1e56b8','#163f8f') if dark else ('#0a4aae','#0B2D5B','#061a45')
    return (f'<linearGradient id="gA" gradientUnits="userSpaceOnUse" x1="200" y1="80" x2="900" y2="800"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
            '<linearGradient id="gB" gradientUnits="userSpaceOnUse" x1="700" y1="80" x2="1400" y2="800"><stop offset="0" stop-color="#00d2ec"/><stop offset="1" stop-color="#0592a9"/></linearGradient>'
            '<linearGradient id="gC" gradientUnits="userSpaceOnUse" x1="700" y1="700" x2="900" y2="400"><stop offset="0" stop-color="#3aa2ff"/><stop offset="1" stop-color="#1172f0"/></linearGradient>'
            f'<clipPath id="base"><rect x="0" y="0" width="1600" height="{BASE}"/></clipPath>')
def mark(mode,w=170,gap=22,shift=480,dark=False,only=None):
    bg='#071c3a' if dark else '#ffffff';A,B=arch(560),arch(560+shift)
    st=lambda d,c,ww=w,extra='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{ww}" stroke-linejoin="round"{extra}/>'
    m=f'<defs>{defs(dark)}'
    if mode=='one':   body=st(B,'url(#gB)')
    elif mode=='copy':body=st(A,'url(#gB)',extra=' opacity=".45"')+st(B,'url(#gB)')
    elif mode=='weave': body=st(B,'url(#gB)')+st(A,bg,w+2*gap)+st(A,'url(#gA)')
    elif mode in('exclude','divide'):
        m+=(f'<mask id="mA" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="#fff"/>{st(B,"#000",w+2*gap)}</mask>'
            f'<mask id="mB" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="#fff"/>{st(A,"#000",w+2*gap)}</mask>'
            f'<mask id="iB" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="#000"/>{st(B,"#fff",w-2*gap)}</mask>')
        body=f'<g mask="url(#mA)">{st(A,"url(#gA)")}</g><g mask="url(#mB)">{st(B,"url(#gB)")}</g>'
        if mode=='divide': body+=f'<g mask="url(#iB)">{st(A,"url(#gC)",w-2*gap)}</g>'
    m+='</defs>'
    return m+f'<g clip-path="url(#base)">{body}</g>'
def rot(body):  # quarter turn counter-clockwise: the M becomes the Musnad mem
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1480" width="800" height="1480"><g transform="translate(0 1480) rotate(-90)"><svg width="1480" height="800" viewBox="60 40 1480 800">{body}</svg></g></svg>'
if __name__=='__main__':
    for dark,v in ((0,'color'),(1,'dark')):
        for mode in ('one','copy','weave','exclude','divide'):
            b=mark(mode,dark=dark);O.joinpath(f'{mode}-{v}.svg').write_text(svg(b));O.joinpath(f'{mode}-{v}-rot.svg').write_text(rot(b))
    print('ok')
