"""Six further ideas on the same woven mark."""
import sys,math,re
sys.path.insert(0,'/root/designer/logo8')
import pen
from musnad import tri,rot_of,counter
from pathlib import Path
O=Path('/root/designer/logo9/svg')
S,H,W,GAP,BASE=pen.S,pen.H,pen.W,pen.GAP,pen.BASE
k=math.sqrt(1+S*S);hw=W*k/2;top=BASE-H;half=S*H;cA=half+W;cB=cA+1.21*half
BRZ={'#00d2ec':'#e2b07a','#0592a9':'#9a5b2a','#003a48':'#4a2408'}
def recolor(s,m):
    for a,b in m.items(): s=s.replace(a,b)
    return s
def nib(bg):
    P,I,r=tri();ap=P[0];hy=I[1]-r*.15
    return (f'<path d="M{ap[0]:.1f} {ap[1]+6:.1f}L{ap[0]+(I[0]-ap[0])*(hy-ap[1])/(I[1]-ap[1]):.1f} {hy:.1f}" stroke="{bg}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{ap[0]+(I[0]-ap[0])*(hy-ap[1])/(I[1]-ap[1]):.1f}" cy="{hy:.1f}" r="{r*.26:.1f}" fill="{bg}"/>')
def nib2(bg,fill='url(#gB)'):
    """Realistic fountain-pen nib filling the small triangle (tip up, median as axis)."""
    P,I,r=tri();ap,br,bl=P;Mx=(br[0]+bl[0])/2;ty=ap[1]+4;L=BASE-ty;Wb=br[0]-bl[0]
    c=lambda y:ap[0]+(Mx-ap[0])*(y-ap[1])/(BASE-ap[1])
    def hw(t):
        if t<.70: return .50*Wb/2*math.sin(math.pi/2*t/.70)**.75
        return .50*Wb/2*(1-.10*(t-.70)/.30)
    ys=[ty+L*(i/40)**1.3 for i in range(41)]+[BASE+20]
    R=[(c(y)+hw(min((y-ty)/L,1)),y) for y in ys];Lf=[(c(y)-hw(min((y-ty)/L,1)),y) for y in ys]
    pts=lambda a:'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)
    h0=W*k/2;xa=lambda y:cA+S*(y-top)-h0-GAP*k; xl=lambda y:cA-S*(y-top)+h0-1
    y1,y2=ap[1]-2,BASE+60
    global HOLE;HOLE=f'M{xl(y1):.1f} {y1:.1f}L{xa(y1)+.5:.1f} {y1:.1f}L{xa(y2)+.5:.1f} {y2}L{xl(y2):.1f} {y2}Z'
    out=''
    out+=f'<path d="M{pts(R)}L{pts(Lf[::-1])}Z" fill="{fill}"/>'
    axis=[(c(y),y) for y in ys]
    out+=f'<path d="M{pts(R)}L{pts(axis[::-1])}Z" fill="#000" opacity=".22"/>'
    yh=ty+.50*L;yc=ty+.80*L
    out+=f'<path d="M{c(ty+3):.1f} {ty+3:.1f}L{c(yh):.1f} {yh:.1f}" stroke="{bg}" stroke-width="4.5" stroke-linecap="round"/>'
    out+=f'<circle cx="{c(yh):.1f}" cy="{yh:.1f}" r="{L*.055:.1f}" fill="{bg}"/>'
    w=hw(.80)
    out+=f'<path d="M{c(yc)-w*.85:.1f} {yc+6:.1f}Q{c(yc):.1f} {yc-10:.1f} {c(yc)+w*.85:.1f} {yc+6:.1f}" stroke="{bg}" stroke-width="3" fill="none" opacity=".75"/>'
    return out
def nib3(bg,fill='url(#gB)'):
    """Nib as the end of B's left leg: axis on the leg centreline, full leg width at the shoulder."""
    global HOLE
    h0=W*k/2;ux,uy=-S/k,1/k;nx,ny=1/k,S/k
    xa=lambda y:cA+S*(y-top)-h0-GAP*k; xl=lambda y:cA-S*(y-top)+h0-1
    t0=(cB-cA+h0+GAP*k)/(2*S)+14;tip=(cB-S*t0,top+t0)
    # perpendicular distance from a centreline point to the halo line, to place the shoulder
    def room(sd):
        px,py=tip[0]+ux*sd,tip[1]+uy*sd;return (xa(py)-px)/k
    Ls=next(sd for sd in range(5,800) if room(sd)>=W/2+10)
    Lt=(BASE+80-tip[1])/uy
    P=lambda sd,v:(tip[0]+ux*sd+nx*v,tip[1]+uy*sd+ny*v)
    def hw(sd):
        if sd>=Ls: return W/2
        return W/2*math.sin(math.pi/2*sd/Ls)**.72
    ss=[Ls*(i/40)**1.25 for i in range(41)]+[Lt]
    pts=lambda a:'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)
    Rt=[P(sd,hw(sd)) for sd in ss];Lf=[P(sd,-hw(sd)) for sd in ss];ax=[P(sd,0) for sd in ss]
    y1,y2=tip[1]-40,BASE+60
    HOLE=f'M{xl(y1):.1f} {y1:.1f}L{xa(y1)+.5:.1f} {y1:.1f}L{xa(y2)+.5:.1f} {y2}L{xl(y2):.1f} {y2}Z'
    o=f'<path d="M{pts(Rt)}L{pts(Lf[::-1])}Z" fill="{fill}"/>'
    o+=f'<path d="M{pts(Rt)}L{pts(ax[::-1])}Z" fill="#000" opacity=".22"/>'
    hs=Ls*.62;H_=P(hs,0);T_=P(3,0)
    o+=f'<path d="M{T_[0]:.1f} {T_[1]:.1f}L{H_[0]:.1f} {H_[1]:.1f}" stroke="{bg}" stroke-width="5" stroke-linecap="round"/>'
    o+=f'<circle cx="{H_[0]:.1f}" cy="{H_[1]:.1f}" r="{W*.085:.1f}" fill="{bg}"/>'
    c1,c2,cm=P(Ls*1.08,-W/2*.86),P(Ls*1.08,W/2*.86),P(Ls*1.08-16,0)
    o+=f'<path d="M{c1[0]:.1f} {c1[1]:.1f}Q{cm[0]:.1f} {cm[1]:.1f} {c2[0]:.1f} {c2[1]:.1f}" stroke="{bg}" stroke-width="3.5" fill="none" opacity=".75"/>'
    return o
def nib4(bg,fill='url(#gB)',ys=650,bulge=.30,vt=-.36):
    """Pen body = B's left leg; the nib's outer edge arches up in the middle (like a real nib), inner edge near straight."""
    global HOLE
    ux,uy=-S/k,1/k;nx,ny=1/k,S/k
    Sp=(cB-S*(ys-top),ys);v_tip=vt*W;L=(BASE-1-ys-S/k*v_tip)*k
    P=lambda sd,v:(Sp[0]+ux*sd+nx*v,Sp[1]+uy*sd+ny*v)
    q=lambda p0,p1,p2,t:((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1])
    N=48
    cb=lambda p0,p1,p2,p3,t:tuple((1-t)**3*p0[j]+3*(1-t)**2*t*p1[j]+3*(1-t)*t*t*p2[j]+t**3*p3[j] for j in (0,1))
    outer=[cb((0,-W/2),(.32*L,-W/2),(.72*L,-W/2-bulge*W),(L,v_tip),i/N) for i in range(N+1)]
    inner=[q((0,W/2),(.62*L,.10*W),(L,v_tip),i/N) for i in range(N+1)]
    mid=[(L*i/N,v_tip) for i in range(N+1)]  # slit runs parallel to the leg, on the tip's line (outer side)
    pts=lambda a:'L'.join(f'{x:.1f} {y:.1f}' for x,y in (P(*p) for p in a))
    a_,b_=P(0,-500),P(0,500)
    HOLE=f'M{a_[0]:.1f} {a_[1]:.1f}L{b_[0]:.1f} {b_[1]:.1f}L{b_[0]:.1f} {b_[1]+900:.1f}L{a_[0]:.1f} {a_[1]+900:.1f}Z'
    o=f'<path d="M{pts(outer)}L{pts(inner[::-1])}Z" fill="{fill}"/>'
    o+=f'<path d="M{pts(mid)}L{pts(inner[::-1])}Z" fill="#000" opacity=".22"/>'
    i=int(N*.50);H_=P(*mid[i]);T_=P(L-4,v_tip)
    o+=f'<path d="M{T_[0]:.1f} {T_[1]:.1f}L{H_[0]:.1f} {H_[1]:.1f}" stroke="{bg}" stroke-width="5" stroke-linecap="round"/>'
    o+=f'<circle cx="{H_[0]:.1f}" cy="{H_[1]:.1f}" r="{W*.075:.1f}" fill="{bg}"/>'
    j=int(N*.14);c1,c2=P(outer[j][0],outer[j][1]+7),P(inner[j][0],inner[j][1]-7);cm=P(mid[j][0]+16,mid[j][1])
    o+=f'<path d="M{c1[0]:.1f} {c1[1]:.1f}Q{cm[0]:.1f} {cm[1]:.1f} {c2[0]:.1f} {c2[1]:.1f}" stroke="{bg}" stroke-width="3.5" fill="none" opacity=".75"/>'
    return o
def nib5(bg,fill='url(#gB)',ys=600,vt=-.32,hole=.52,shade=True):
    """Nib = end of B's left leg, emerging from UNDER A (A hides the shoulder). Outer edge continues the
    leg's outer line straight, then turns in to a tip on the outer side; inner edge is a convex sweep.
    Slit parallel to the leg on the tip's line, ending in a breather hole. Returns (svg, outline_d)."""
    global HOLE
    ux,uy=-S/k,1/k;nx,ny=1/k,S/k
    Sp=(cB-S*(ys-top),ys);v_tip=vt*W;L=(BASE-1-ys-S/k*v_tip)*k
    P=lambda sd,v:(Sp[0]+ux*sd+nx*v,Sp[1]+uy*sd+ny*v)
    cb=lambda p0,p1,p2,p3,t:tuple((1-t)**3*p0[j]+3*(1-t)**2*t*p1[j]+3*(1-t)*t*t*p2[j]+t**3*p3[j] for j in (0,1))
    N=60
    outer=[cb((0,-W/2),(.55*L,-W/2),(.86*L,-W/2),(L,v_tip),i/N) for i in range(N+1)]
    inner=[cb((0,W/2),(.30*L,W/2),(.60*L,.18*W),(L,v_tip),i/N) for i in range(N+1)]
    pts=lambda a:'L'.join(f'{x:.1f} {y:.1f}' for x,y in (P(*p) for p in a))
    a_,b_=P(0,-500),P(0,500)
    HOLE=f'M{a_[0]:.1f} {a_[1]:.1f}L{b_[0]:.1f} {b_[1]:.1f}L{b_[0]:.1f} {b_[1]+900:.1f}L{a_[0]:.1f} {a_[1]+900:.1f}Z'
    ext=[(-30,-W/2)]+outer;exi=[(-30,W/2)]+inner   # overlap into the remaining leg: no seam
    d=f'M{pts(ext)}L{pts(exi[::-1])}Z'
    o=f'<path d="{d}" fill="{fill}"/>'
    sh=hole*L;slit=[(x,v_tip) for x in (sh,L)]
    if shade:
        # outer tine (the narrow side falling away) a touch darker; ridge highlight just inside the slit
        ot=[(x,v) for x,v in ext if x<=sh]+[(sh,v_tip),(L,v_tip)]
        o+=f'<path d="M{pts(ext)}L{pts([(L,v_tip),(sh,v_tip),(-30,v_tip)])}Z" fill="#000" opacity=".24"/>'
    H_=P(sh,v_tip);T_=P(L-3,v_tip)
    o+=f'<path d="M{T_[0]:.1f} {T_[1]:.1f}L{H_[0]:.1f} {H_[1]:.1f}" stroke="{bg}" stroke-width="4" stroke-linecap="round"/>'
    o+=f'<circle cx="{H_[0]:.1f}" cy="{H_[1]:.1f}" r="{W*.055:.1f}" fill="{bg}"/>'
    return o,d
def nib6(fill='url(#gB)',ys=575,w0=.5,va=0.,ht=.50,hr=.07):
    """Classic symmetric fountain-pen nib on an axis parallel to B's left leg (offset va*W toward the
    outer side when negative), half-width w0*W at its base (hidden under A). Edges leave the base along
    the leg, then taper to a fine elongated point on the baseline. Slit on the axis to a round breather
    hole; the inner half is darker (the ridge). Returns (svg, outline_d, cutout_d)."""
    global HOLE
    ux,uy=-S/k,1/k;nx,ny=1/k,S/k;v0=va*W;w=w0*W
    Sp=(cB-S*(ys-top),ys);L=(BASE-1-ys-S/k*v0)*k
    P=lambda sd,v:(Sp[0]+ux*sd+nx*v,Sp[1]+uy*sd+ny*v)
    cb=lambda p0,p1,p2,p3,t:tuple((1-t)**3*p0[j]+3*(1-t)**2*t*p1[j]+3*(1-t)*t*t*p2[j]+t**3*p3[j] for j in (0,1))
    N=60
    side=lambda sg:[(-30,v0+sg*w)]+[cb((0,v0+sg*w),(.38*L,v0+sg*w),(.70*L,v0+sg*.26*w),(L,v0),i/N) for i in range(N+1)]
    lo,ri=side(-1),side(1);ax=[(-30,v0),(L,v0)]
    pts=lambda a:'L'.join(f'{x:.1f} {y:.1f}' for x,y in (P(*p) for p in a))
    a_,b_=P(0,-500),P(0,500)
    HOLE=f'M{a_[0]:.1f} {a_[1]:.1f}L{b_[0]:.1f} {b_[1]:.1f}L{b_[0]:.1f} {b_[1]+900:.1f}L{a_[0]:.1f} {a_[1]+900:.1f}Z'
    d=f'M{pts(lo)}L{pts(ri[::-1])}Z'
    o=f'<path d="{d}" fill="{fill}"/>'
    o+=f'<path d="M{pts(ri)}L{pts(ax[::-1])}Z" fill="#000" opacity=".22"/>'
    # One cutout for the slit and breather, so neither the ridge nor shadow fills it.
    r=hr*W
    half_slit=2.5
    join=ht*L+math.sqrt(r*r-half_slit*half_slit)
    cut=(f'M{pts([(L,v0+half_slit),(join,v0+half_slit)])}'
         f'A{r:.1f} {r:.1f} 0 1 0 {pts([(join,v0-half_slit),(L,v0-half_slit)])}Z')
    return o,d,cut
def sep_cut():
    xs=[]
    for a in (-hw,hw):
        for b in (-hw,hw):
            t=(cB+b-cA-a)/(2*S);xs.append(cA+a+S*t)
    return min(xs)-GAP,max(xs)+GAP
def road(bg):
    o='';y=BASE-10;h=70;w=34
    while h>8 and y-h>top+W*1.15:
        o+=f'<path d="M{cA-w/2:.1f} {y:.1f}L{cA+w/2:.1f} {y:.1f}L{cA+w*.35:.1f} {y-h:.1f}L{cA-w*.35:.1f} {y-h:.1f}Z" fill="#ffc94d"/>'
        y-=h+h*.55;h*=.78;w*=.8
    return o
def engrave(bg,dark):
    lines=''.join(f'<rect x="-900" y="{y}" width="5000" height="4" fill="{bg}" opacity="{.55 if dark else .6}"/>' for y in range(int(top-W),BASE,13))
    return lines
def save(n,up):
    O.joinpath(f'{n}.svg').write_text(up);O.joinpath(f'{n}-rot.svg').write_text(rot_of(up)[0])
for dark,v in ((0,'color'),(1,'dark')):
    bg='#071c3a' if dark else '#ffffff'
    base=lambda **kw:pen.mark('shade',dark,legB=True,**kw)[0]
    n2=nib4(bg);save(f'i1-{v}',base(over=n2,holeB=HOLE))
    save(f'i2-{v}',recolor(base(over=n2,holeB=HOLE),BRZ))
    save(f'i4-{v}',pen.mark('shade',dark,legB=True,shadow=False,cutB=sep_cut())[0])
    save(f'i5-{v}',recolor(base(extra=road(bg)),{'#00d2ec':'#ffc94d','#0592a9':'#f08c00','#003a48':'#5a2e00'}))
    eng=base(shadow=False,extra=engrave(bg,dark))
    eng=eng.replace('url(#sh)','none').replace('url(#shB)','none')
    eng=recolor(eng,{'#00d2ec':'#e2b07a','#0592a9':'#9a5b2a'} if True else {})
    save(f'i6-{v}',eng)
# 3: cartouche app icon around the rotated mark
for dark,v in ((0,'color'),(1,'dark')):
    bg='#071c3a' if dark else '#ffffff';ln='#c9965f' if dark else '#0B2D5B'
    rot,rw,rh=rot_of(pen.mark('shade',dark,legB=True,over=nib4(bg),holeB=HOLE)[0])
    inner=rot[rot.index('>')+1:-6];Wt,Ht=360,620;mw=200;mh=mw*rh/rw
    O.joinpath(f'i3-{v}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {Ht}" width="{Wt}" height="{Ht}"><rect x="4" y="4" width="{Wt-8}" height="{Ht-8}" rx="22" fill="{bg}" stroke="{ln}" stroke-width="6"/><rect x="22" y="22" width="{Wt-44}" height="{Ht-44}" rx="12" fill="none" stroke="{ln}" stroke-width="2"/><svg x="{(Wt-mw)/2:.1f}" y="{(Ht-mh)/2:.1f}" width="{mw}" height="{mh:.1f}" viewBox="0 0 {rw:.0f} {rh:.0f}">{inner}</svg></svg>')
print('ok',sep_cut())
