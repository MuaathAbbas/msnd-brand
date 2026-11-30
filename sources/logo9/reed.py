"""Pen ideas that keep the mark's flat geometric language (no illustrated nib)."""
import sys,re,math;sys.path.insert(0,'/root/designer/logo9')
import ideas,pen
from ideas import S,W,BASE,top,cB,k,hw,nib5,save,recolor,BRZ
xo=lambda y:cB-S*(y-top)-hw   # B left leg outer edge
xi=lambda y:cB-S*(y-top)+hw   # inner edge
def reed(h=120):
    """Qalam cut: B's left foot sliced on a slant, tip at the outer corner on the baseline."""
    A=(xo(BASE),BASE);Bi=(xi(BASE-h),BASE-h);dx,dy=Bi[0]-A[0],Bi[1]-A[1];n=math.hypot(dx,dy);dx,dy=dx/n,dy/n
    p1=(A[0]-200*dx,A[1]-200*dy);p2=(Bi[0]+40*dx,Bi[1]+40*dy)
    return f'M{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}L{p2[0]:.1f} {BASE+300}L{p1[0]:.1f} {BASE+300}Z',A,Bi,(dx,dy)
def slit(A,Bi,bg,f=.30,ln=75):
    s=(A[0]+(Bi[0]-A[0])*f,A[1]+(Bi[1]-A[1])*f);u=(S/k,-1/k)   # up the leg
    e=(s[0]+u[0]*ln,s[1]+u[1]*ln)
    return f'<path d="M{s[0]:.1f} {s[1]+4:.1f}L{e[0]:.1f} {e[1]:.1f}" stroke="{bg}" stroke-width="5" stroke-linecap="round"/>'
for dark,v in ((0,'color'),(1,'dark')):
    bg='#071c3a' if dark else '#ffffff'
    hole,A,Bi,_=reed()
    up=pen.mark('shade',dark,legB=True,holeB=hole)[0];save(f'r1-{v}',up);save(f'r1b-{v}',recolor(up,BRZ))
    up=pen.mark('shade',dark,legB=True,holeB=hole,extra=slit(A,Bi,bg))[0];save(f'r2-{v}',up);save(f'r2b-{v}',recolor(up,BRZ))
    o,d=nib5(bg,vt=-.30,hole=.62,shade=False);o=re.sub(r'<circle[^>]*/>','',o)
    up=pen.mark('shade',dark,legB=True,holeB=ideas.HOLE,under=o,under_mask=d)[0];save(f'r3-{v}',up);save(f'r3b-{v}',recolor(up,BRZ))
    o,d=nib5(bg,vt=-.30,hole=.62,shade=False)   # ج as approved + slit line and breather hole
    up=pen.mark('shade',dark,legB=True,holeB=ideas.HOLE,under=o,under_mask=d)[0];save(f'r4-{v}',up);save(f'r4b-{v}',recolor(up,BRZ))
print('ok')
