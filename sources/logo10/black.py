"""One-colour black versions: mark, Arabic lockup (مسند, Cairo Arabic shaped by hand: init/medi/medi/fina),
English lockup (msndApp), Musnad lockup (rotated mark = mem + س ن د), and a stacked bilingual lockup. All outlined."""
import sys,re;sys.path.insert(0,'/root/designer/logo10')
from final import build,O
from musnad import rot_of
import lockup
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
INK='#000000';WT=135
COLS=['#0a4aae','#0B2D5B','#061a45','#00d2ec','#0592a9','#003a48','#1f6fe0','#2E86EB','#00B4C8']
def mono(s,ink=INK):
    for c in COLS: s=s.replace(c,ink)
    return s
fa=TTFont('/root/designer/cairo-arabic-700.woff2');ga,ha=fa.getGlyphSet(),fa['hmtx']
def arabic(glyphs,xr,base,size,fill):
    """Draw already-shaped glyph names right-to-left starting at xr. Returns (svg, left x)."""
    k=size/fa['head'].unitsPerEm;o='';x=xr
    for g in glyphs:
        x-=ha[g][0]*k;p=SVGPathPen(ga);ga[g].draw(TransformPen(p,(k,0,0,-k,x,base)));o+=f'<path d="{p.getCommands()}" fill="{fill}"/>'
    return o,x
MSND=['uniFEE3','uniFEB4','uniFEE8','uniFEAA']   # م ـسـ ـنـ ـد
inner=lambda s:s[s.index('>')+1:s.rindex('</svg>')]
def upright(ink):
    up=mono(build(WT,0),ink);m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);return up,m.group(1),float(m.group(2)),float(m.group(3))
def mark_svg(ink=INK):
    up,_,_,_=upright(ink);return up
def ar(ink=INK):
    up,y0,vw,vh=upright(ink);h=200;mw=h*vw/vh;W=1100
    o=f'<svg x="{W-mw:.1f}" y="0" width="{mw:.1f}" height="{h}" viewBox="0 {y0} {vw:.0f} {vh:.0f}">{inner(up)}</svg>'
    t,xl=arabic(MSND,W-mw-40,h*.78,230,ink)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{xl-8:.0f} -40 {W-xl+8:.0f} {h+80}" width="{W-xl+8:.0f}" height="{h+80}">{o}{t}</svg>'
def en(ink=INK):
    up,y0,vw,vh=upright(ink);h=200;mw=h*vw/vh
    o=f'<svg x="0" y="0" width="{mw:.1f}" height="{h}" viewBox="0 {y0} {vw:.0f} {vh:.0f}">{inner(up)}</svg>'
    t,x=lockup.latin('msndApp',mw+34,h*.80,150,ink)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -10 {x+10:.0f} {h+20}" width="{x+10:.0f}" height="{h+20}">{o}{t}</svg>'
def stack(ink=INK):
    up,y0,vw,vh=upright(ink);W=900;mw=520;mh=mw*vh/vw
    o=f'<svg x="{(W-mw)/2:.1f}" y="0" width="{mw}" height="{mh:.1f}" viewBox="0 {y0} {vw:.0f} {vh:.0f}">{inner(up)}</svg>'
    # measure the Arabic word, then centre it
    _,xl=arabic(MSND,0,0,200,ink);aw=-xl;t,_=arabic(MSND,(W+aw)/2,mh+210,200,ink)
    _,lw=lockup.latin('msndApp',0,0,92,ink,6);t2,_=lockup.latin('msndApp',(W-lw)/2,mh+330,92,ink,6)
    H=mh+360
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -20 {W} {H+30:.0f}" width="{W}" height="{H+30:.0f}">{o}{t}{t2}</svg>'
def ye(stem=True,ink=INK):
    return mono(lockup.ye(0,stem=stem),ink).replace('fill="#ffffff" stroke="#ffffff"','fill="#ffffff" stroke="#ffffff"')
if __name__=='__main__':
    V={'mark':mark_svg(),'mark-rot':rot_of(mark_svg())[0],'ar':ar(),'en':en(),'stack':stack(),'ye':ye(),'ye-nostem':ye(False)}
    for n,s in V.items(): O.joinpath(f'black-{n}.svg').write_text(s)
    print('ok')

# ---- white (reverse) versions on black, 2026-11-24 ----
DARKCOLS=['#3f86f0','#1e56b8','#163f8f','#0d2a66','#00d2ec','#0592a9','#003a48','#00B4C8','#00c2dc','#2E86EB','#1f6fe0']
def white(s,bg='#000000'):
    """Turn a dark-mode SVG (bg #071c3a) into flat white on `bg`: no shading, no blur shadow, gaps in bg colour."""
    for c in DARKCOLS: s=s.replace(c,'#ffffff')
    s=s.replace('url(#sh)','none').replace('url(#shB)','none').replace('"#001018"','"none"').replace('fill="#000" opacity=".22"','fill="none"')
    return s.replace('#071c3a',bg)
def white_mark(): return white(build(WT,1))
def white_en(): return white(lockup.en(1))
def white_ye(stem=True): return white(lockup.ye(1,stem=stem))
if __name__=='__main__':
    for n,s in {'mark':white_mark(),'mark-rot':rot_of(white_mark())[0],'en':white_en(),'ye':white_ye(),'ye-nostem':white_ye(False)}.items():
        O.joinpath(f'white-{n}.svg').write_text(s)
    print('white ok')
