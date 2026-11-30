"""Lockups with the approved mark (W=135, nib6):
 ye-*  : rotated mark = Musnad mem (closed by a thin teal stem on its open side) + thin s-n-d at 2/3 height.
 en-*  : upright mark + msndApp (Cairo Latin)."""
import sys,re,json;sys.path.insert(0,'/root/designer/logo10')
from final import build,O
from musnad import rot_of
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
G=json.load(open('/root/designer/logo4/glyphs.json'));WT=135
f=TTFont('/root/designer/cairo-latin-700.woff2');gs,cm,hm=f.getGlyphSet(),f.getBestCmap(),f['hmtx']
def latin(s,x,base,size,fill,track=0):
    k=size/f['head'].unitsPerEm;o=''
    for ch in s:
        p=SVGPathPen(gs);g=cm[ord(ch)];gs[g].draw(TransformPen(p,(k,0,0,-k,x,base)));x+=hm[g][0]*k+track
        o+=f'<path d="{p.getCommands()}" fill="{fill}"/>'
    return o,x
inner=lambda s:s[s.index('>')+1:s.rindex('</svg>')]
def ye(dark,thin=25,ratio=2/3,stem=True):
    bg='#071c3a' if dark else '#ffffff';ink='#ffffff' if dark else '#0B2D5B'
    rot,rw,rh=rot_of(build(WT,dark));H=300;mw=H*rw/rh;Wt=1000
    xm=Wt-mw-(22 if stem else 4)
    o=f'<svg x="{xm:.1f}" y="0" width="{mw:.1f}" height="{H}" viewBox="0 0 {rw:.0f} {rh:.0f}">{inner(rot)}</svg>'
    if stem: o+=f'<rect x="{xm+mw+8:.1f}" y="2" width="5" height="{H-4}" rx="2.5" fill="#00B4C8"/>'
    lh=H*ratio;z=lh/859;y0=(H-lh)/2;x=xm-H*.17;gap=95*z
    for c in 'snd':
        w=G[c]['w']*z;x-=w
        o+=f'<path transform="translate({x:.1f} {y0:.1f}) scale({z:.5f})" d="{G[c]["d"]}" fill="{ink}" stroke="{bg}" stroke-width="{thin}" paint-order="normal"/>';x-=gap
    x0=x+gap-6
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} 0 {Wt-x0:.0f} {H}" width="{Wt-x0:.0f}" height="{H}">{o}</svg>'
def en(dark):
    up=build(WT,dark);m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);vw,vh=float(m.group(2)),float(m.group(3))
    ink='#ffffff' if dark else '#0B2D5B';acc='#00c2dc' if dark else '#0592a9'
    h=200;mw=h*vw/vh
    o=f'<svg x="0" y="0" width="{mw:.1f}" height="{h}" viewBox="0 {m.group(1)} {vw:.0f} {vh:.0f}">{inner(up)}</svg>'
    t,x=latin('msnd',mw+34,h*.80,150,ink);t2,x2=latin('App',x+4,h*.80,150,acc)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x2+10:.0f} {h}" width="{x2+10:.0f}" height="{h}">{o}{t}{t2}</svg>'
if __name__=='__main__':
    for dark,v in ((0,'color'),(1,'dark')):
        O.joinpath(f'ye-{v}.svg').write_text(ye(dark))
        O.joinpath(f'ye-nostem-{v}.svg').write_text(ye(dark,stem=False))
        O.joinpath(f'en-{v}.svg').write_text(en(dark))
    print('ok')
