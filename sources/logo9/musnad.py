"""A: Musnad counter inside the small triangle. B: rotated mark (Musnad mem) as the primary lockup with thin s-n-d."""
import sys,json,math,re
sys.path.insert(0,'/root/designer/logo8');sys.path.insert(0,'/root/designer/logo7')
import pen
from pathlib import Path
O=Path('/root/designer/logo9/svg');G=json.load(open('/root/designer/logo4/glyphs.json'))
BASE=pen.BASE
def tri():
    S,H,W,GAP=pen.S,pen.H,pen.W,pen.GAP;k=math.sqrt(1+S*S);hw=W*k/2;top=BASE-H
    half=S*H;cA=half+W;cB=cA+1.21*half
    xb=lambda y:cB-S*(y-top)-hw; xa=lambda y:cA+S*(y-top)-hw-GAP*k
    t=(cB-cA+GAP*k)/(2*S);ap=(xb(top+t),top+t)
    r=min(xa(BASE),xb(BASE)+2*hw);P=[ap,(r,BASE),(xb(BASE),BASE)]
    a=math.dist(P[1],P[2]);b=math.dist(P[0],P[2]);c=math.dist(P[0],P[1]);s=a+b+c
    I=((a*P[0][0]+b*P[1][0]+c*P[2][0])/s,(a*P[0][1]+b*P[1][1]+c*P[2][1])/s)
    area=abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[2][0]-P[0][0])*(P[1][1]-P[0][1]))/2
    return P,I,2*area/s
def counter(kind,bg):
    P,I,r=tri()
    if kind=='tri':
        f=.42;Q=[(I[0]+(x-I[0])*f,I[1]+(y-I[1])*f) for x,y in P]
        d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Q)+'Z'
    else:
        v,h=r*.62,r*.40;d=f'M{I[0]:.1f} {I[1]-v:.1f}L{I[0]+h:.1f} {I[1]:.1f}L{I[0]:.1f} {I[1]+v:.1f}L{I[0]-h:.1f} {I[1]:.1f}Z'
    return f'<path d="{d}" fill="{bg}"/>'
def variant(kind,dark):
    bg='#071c3a' if dark else '#ffffff'
    up,_=pen.mark('shade',dark,legB=True)
    if kind: up=up[:up.rindex('</g></svg>')]+counter(kind,bg)+'</g></svg>'
    return up
def rot_of(up):
    m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);Wd,Hh=float(m.group(2)),float(m.group(3))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Hh:.0f} {Wd:.0f}" width="{Hh:.0f}" height="{Wd:.0f}"><g transform="translate(0 {Wd:.0f}) rotate(-90)">{up}</g></svg>',Hh,Wd
def lockup(kind,dark,thin=30,stem=True):
    bg='#071c3a' if dark else '#ffffff';ink='#ffffff' if dark else '#0B2D5B'
    rot,rw,rh=rot_of(variant(kind,dark));H=300;mw=H*rw/rh;Wt=900
    xm=Wt-mw-8;o=f'<svg x="{xm:.1f}" y="0" width="{mw:.1f}" height="{H}" viewBox="0 0 {rw:.0f} {rh:.0f}">{rot[rot.index(">")+1:-6]}</svg>'
    z=H*.86/859;x=xm-60;y0=(H-859*z)/2
    for k in 'snd':
        w=G[k]['w']*z;x-=w
        o+=f'<path transform="translate({x:.1f} {y0:.1f}) scale({z:.5f})" d="{G[k]["d"]}" fill="{ink}" stroke="{bg}" stroke-width="{thin}"/>';x-=48
    if stem: o+=f'<rect x="{xm-30:.1f}" y="{y0+10:.1f}" width="3" height="{859*z-20:.1f}" rx="1.5" fill="#00B4C8"/>'
    x0=x+30
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} 0 {Wt-x0:.0f} {H}" width="{Wt-x0:.0f}" height="{H}">{o}</svg>'
for kind in (None,'tri','dia'):
    for dark,v in ((0,'color'),(1,'dark')):
        up=variant(kind,dark);n=kind or 'plain'
        O.joinpath(f'{n}-{v}.svg').write_text(up);O.joinpath(f'{n}-{v}-rot.svg').write_text(rot_of(up)[0])
        O.joinpath(f'ye-{n}-{v}.svg').write_text(lockup(kind,dark))
print('ok',tri())
