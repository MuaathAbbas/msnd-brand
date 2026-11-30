"""Store sub-brand colour options (pink/red family): the teal half of the mark and the bag handles take the store colour;
navy stays the master-brand colour. Code-driven recolour of the approved SVGs."""
import sys,re;sys.path.insert(0,'/root/designer/logo10')
from final import build,O
import bag3,lockup
from fontTools.ttLib import TTFont
PAL={  # light, dark, deep (shadow), handle
 'rose':   ('#ff6b8b','#d6264f','#5a0a1e','#f0436a'),
 'crimson':('#ff5a5f','#c8102e','#4a0410','#e0283f'),
 'pink':   ('#ff8fb1','#e0457b','#5c1030','#f2659a')}
def rc(s,p):
    l,d,dp,h=p
    return s.replace('#00d2ec',l).replace('#0592a9',d).replace('#003a48',dp).replace('#00B4C8',h).replace('#00c2dc',h)
def store_lockup(dark,p):
    """Mark + 'msnd' + 'Store' in the store colour."""
    up=rc(build(135,dark),p);m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);vw,vh=float(m.group(2)),float(m.group(3))
    ink='#ffffff' if dark else '#0B2D5B';h=200;mw=h*vw/vh
    o=f'<svg x="0" y="0" width="{mw:.1f}" height="{h}" viewBox="0 {m.group(1)} {vw:.0f} {vh:.0f}">{up[up.index(">")+1:up.rindex("</svg>")]}</svg>'
    t,x=lockup.latin('msnd',mw+34,h*.80,150,ink);t2,x2=lockup.latin('Store',x+8,h*.80,150,p[1] if not dark else p[0])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x2+10:.0f} {h}" width="{x2+10:.0f}" height="{h}">{o}{t}{t2}</svg>'
if __name__=='__main__':
    a,b=bag3.bag('#ffffff',1),bag3.bag('#071c3a',0)
    for n,p in PAL.items():
        O.joinpath(f'sc-{n}-bag-a.svg').write_text(rc(a,p));O.joinpath(f'sc-{n}-bag-b.svg').write_text(rc(b,p))
        O.joinpath(f'sc-{n}-lock.svg').write_text(store_lockup(0,p));O.joinpath(f'sc-{n}-lock-dark.svg').write_text(store_lockup(1,p))
    print('ok')
