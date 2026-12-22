"""Shape between proposals 1 and 2, weave kept; each arch's left leg drawn as a separate 'pen stroke' in another tone."""
import math
from pathlib import Path
from hills import BASE
O=Path('/root/designer/logo8/svg3');O.mkdir(exist_ok=True)
H,S,R,W,GAP=640,.67,170,160,22

from hills import arch

RC=26   # outer foot corners (kept)
RI=80   # inner foot corners (rounder)
def feet_clip(cxs,top,Wd,F=90):
    k=math.sqrt(1+S*S);hw=W*k/2;y0=BASE-F
    out=f'M-900 -900H{Wd+900}V{y0}H-900Z'
    for cx,sg in cxs:
        xc=lambda y:cx+sg*S*(y-top)
        xl0,xr0=xc(y0)-hw,xc(y0)+hw;xlb,xrb=xc(BASE)-hw,xc(BASE)+hw
        dl,dr=(RC,RI) if sg<0 else (RI,RC)   # left leg: outer=left; right leg: outer=right
        # left bottom corner, right bottom corner (edges slope sg*S per unit y)
        out+=(f'M{xl0:.1f} {y0}L{xr0:.1f} {y0}L{xc(BASE-dr)+hw:.1f} {BASE-dr}'
              f'Q{xrb:.1f} {BASE} {xrb-dr:.1f} {BASE}L{xlb+dl:.1f} {BASE}'
              f'Q{xlb:.1f} {BASE} {xc(BASE-dl)-hw:.1f} {BASE-dl}Z')
    return out

def leg_region(cx,top):
    """Area under a curve that rises from the left leg's outer edge to just below the inner peak: the 'pen stroke'."""
    k=math.sqrt(1+S*S);nx,ny=-1/k,-S/k
    y1=top+0.48*H;P1=(cx-S*(y1-top)+nx*W/2,y1+ny*W/2)
    yip=top+W/(2*S*k)+28;dx=cx-P1[0]
    # End ON the other leg's inner edge, arriving along that edge's own direction (S,1),
    # so the boundary flows out of the ribbon instead of being cut by a straight line.
    yE=top+W*k/(2*S)+70;E=(cx+S*(yE-top)-W*k/2,yE);Lc=0.55*W
    d=(f'M-900 {BASE+200}L-900 {P1[1]:.1f}L{P1[0]:.1f} {P1[1]:.1f}'
       f'C{P1[0]-S*0.9*W:.1f} {P1[1]-0.9*W:.1f} {E[0]-S*Lc-0.25*dx:.1f} {E[1]-Lc-0.35*W:.1f} {E[0]:.1f} {E[1]:.1f}'
       f'L{E[0]+S*900:.1f} {E[1]+900:.1f}L-900 {E[1]+900:.1f}Z')
    return d,yip

def weave_clip(cx,top,width):
    """Keep both sides of A's descending leg. Only this straight section crosses B."""
    # Convert the perpendicular half-width and gap to horizontal offsets.
    dx=(W/2+GAP)*math.hypot(1,S)
    bottom=BASE+W
    x0=cx-S*top
    x1=cx+S*(bottom-top)
    return (f'M0 0H{x0-dx:.3f}L{x1-dx:.3f} {bottom}H0Z'
            f'M{width} 0H{x0+dx:.3f}L{x1+dx:.3f} {bottom}H{width}Z')

def mark(leg='none',dark=False,shadow=True,legB=False,cutB=None,extra='',xdefs='',holeB=None,over='',under='',under_mask='',under_cutout=''):
    """cutB=(xl,xr): use a vertical gap instead of the weave; extra: drawn last inside the clip."""
    half=S*H;shift=1.21*half;cA=half+W;cB=cA+shift;top=BASE-H
    A,B=arch(cA,H,S,R,'line'),arch(cB,H,S,R,'line')
    regA,yip=leg_region(cA,top);regB,_=leg_region(cB,top)
    a,b,c=('#3f86f0','#1e56b8','#163f8f') if dark else ('#0a4aae','#0B2D5B','#061a45')
    st=lambda d,col,ww=W,extra='':f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{ww}" stroke-linejoin="round"{extra}/>'
    legfill={'shade':'url(#sh)','deep':('#0d2a66' if dark else '#04122e'),'bright':'url(#br)'}.get(leg)
    Wd=cB+half+W;vt=top-W/2-6;big=f'x="-900" y="-900" width="{Wd+1800}" height="{BASE+1800}"'
    defs=(f'<linearGradient id="gA" gradientUnits="userSpaceOnUse" x1="{cA-half}" y1="{top}" x2="{cA+half}" y2="{BASE}"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
          f'<linearGradient id="gB" gradientUnits="userSpaceOnUse" x1="{cB-half}" y1="{top}" x2="{cB+half}" y2="{BASE}"><stop offset="0" stop-color="#00d2ec"/><stop offset="1" stop-color="#0592a9"/></linearGradient>'
          f'<linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="0" y1="{yip-W}" x2="0" y2="{BASE}"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset=".6" stop-color="#000" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
          f'<linearGradient id="shB" gradientUnits="userSpaceOnUse" x1="0" y1="{yip-W}" x2="0" y2="{BASE}"><stop offset="0" stop-color="#003a48" stop-opacity=".6"/><stop offset=".6" stop-color="#003a48" stop-opacity=".15"/><stop offset="1" stop-color="#003a48" stop-opacity="0"/></linearGradient>'
          f'<linearGradient id="br" gradientUnits="userSpaceOnUse" x1="{cA-half}" y1="{BASE}" x2="{cA}" y2="{top}"><stop offset="0" stop-color="#1f6fe0"/><stop offset="1" stop-color="#2E86EB"/></linearGradient>'
          f'<clipPath id="legA"><path d="{regA}"/></clipPath><clipPath id="legB"><path d="{regB}"/></clipPath>'
          f'<clipPath id="base"><path d="{feet_clip([(cA,-1),(cA,1),(cB,-1),(cB,1)],top,Wd)}"/></clipPath>'
          '<filter id="blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="18"/></filter>'
          f'<mask id="onB" maskUnits="userSpaceOnUse" {big}><rect {big} fill="#000"/>'+(f'<g clip-path="url(#holeB)">{st(B,"#fff")}</g>' if holeB else st(B,"#fff"))+(f'<path d="{under_mask}" fill="#fff"/>' if under_mask else '')+'</mask>')
    body=st(B,'url(#gB)')
    if legB: body+=f'<g clip-path="url(#legB)">{st(B,"url(#shB)")}</g>'
    if cutB: body=f'<g clip-path="url(#cutB)">{body}</g>'
    if holeB:
        body=f'<g clip-path="url(#holeB)">{body}</g>'
        defs+=f'<clipPath id="holeB"><path clip-rule="evenodd" d="M-900 -900H5000V3000H-900Z{holeB}"/></clipPath>'
    body+=under   # e.g. a nib emerging from beneath A
    if shadow: body+=f'<g mask="url(#onB)"><g filter="url(#blur)" opacity="{.6 if dark else .45}">{st(A,"#001018",W+2*GAP+10)}</g></g>'
    if not cutB:
        # Clip B, its nib and the shadow together. Never paint a background around A.
        defs+=f'<clipPath id="weave"><path clip-rule="evenodd" d="{weave_clip(cA,top,Wd)}{under_cutout}"/></clipPath>'
        body=f'<g clip-path="url(#weave)">{body}</g>'
    body+=st(A,'url(#gA)')
    if legfill: body+=f'<g clip-path="url(#legA)">{st(A,legfill)}</g>'
    body+=extra
    if cutB: defs+=f'<clipPath id="cutB"><rect x="-900" y="-900" width="{cutB[0]+900:.1f}" height="3000"/><rect x="{cutB[1]:.1f}" y="-900" width="5000" height="3000"/></clipPath>'
    defs+=f'<clipPath id="flat"><rect x="-900" y="-900" width="{Wd+1800}" height="{BASE+900}"/></clipPath>'
    body=f'<defs>{defs}{xdefs}</defs><g clip-path="url(#base)">{body}</g>'+(f'<g clip-path="url(#flat)">{over}</g>' if over else '')
    up=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {vt:.0f} {Wd:.0f} {BASE-vt:.0f}" width="{Wd:.0f}" height="{BASE-vt:.0f}">{body}</svg>'
    rot=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BASE-vt:.0f} {Wd:.0f}" width="{BASE-vt:.0f}" height="{Wd:.0f}"><g transform="translate(0 {Wd:.0f}) rotate(-90)">{up}</g></svg>'
    return up,rot

if __name__=='__main__':
    for leg in ('none','shade','deep','bright'):
        for dark,v in ((0,'color'),(1,'dark')):
            up,rot=mark(leg,dark);O.joinpath(f'{leg}-{v}.svg').write_text(up);O.joinpath(f'{leg}-{v}-rot.svg').write_text(rot)
            if leg=='shade':
                up,rot=mark(leg,dark,legB=True);O.joinpath(f'both-{v}.svg').write_text(up);O.joinpath(f'both-{v}-rot.svg').write_text(rot)
    print('ok')
