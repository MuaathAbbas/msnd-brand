"""Store icon ideas: the approved mark inside a shopping bag or a cart. Strokes use the mark's own ribbon width."""
import sys,re;sys.path.insert(0,'/root/designer/logo10')
from final import build,O
WT=135;S_=1024;NAVY='#071c3a';TEAL='#00B4C8'
inner=lambda s:s[s.index('>')+1:s.rindex('</svg>')]
def mark_at(dark,cx,cy,w):
    up=build(WT,dark);m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);vw,vh=float(m.group(2)),float(m.group(3));h=w*vh/vw
    return f'<svg x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 {m.group(1)} {vw:.0f} {vh:.0f}">{inner(up)}</svg>',w/vw*WT
def box(bg,body,r=230):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S_} {S_}" width="{S_}" height="{S_}"><rect width="{S_}" height="{S_}" rx="{r}" fill="{bg}"/>{body}</svg>'
def bag(icon_bg,bag_fill,dark_mark,outline=False):
    m,sw=mark_at(dark_mark,512,628,470)
    x0,x1,y0,y1=222,802,360,868
    body=(f'<path d="M{x0+40} {y0}H{x1-40}L{x1} {y1-70}Q{x1} {y1} {x1-70} {y1}H{x0+70}Q{x0} {y1} {x0} {y1-70}Z" '
          +(f'fill="none" stroke="{bag_fill}" stroke-width="{sw:.0f}" stroke-linejoin="round"/>' if outline else f'fill="{bag_fill}"/>'))
    handle=f'<path d="M392 {y0-(sw/2 if outline else 0)+2}V270A120 120 0 0 1 632 270V{y0-(sw/2 if outline else 0)+2}" fill="none" stroke="{TEAL}" stroke-width="{sw:.0f}" stroke-linecap="round"/>'
    return box(icon_bg,handle+body+m)
def cart(icon_bg,ink,dark_mark):
    m,sw=mark_at(dark_mark,560,505,440)
    path=f'<path d="M110 250H205L300 720H800L878 330H232" fill="none" stroke="{ink}" stroke-width="{sw:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    wheels=''.join(f'<circle cx="{x}" cy="828" r="52" fill="{TEAL}"/>' for x in (355,745))
    return box(icon_bg,path+wheels+m)
if __name__=='__main__':
    V={'bag-solid':bag('#ffffff',NAVY,1),'bag-white':bag(NAVY,'#ffffff',0),'bag-line':bag('#ffffff',NAVY,0,outline=True),
       'cart':cart('#ffffff',NAVY,0),'cart-dark':cart(NAVY,'#ffffff',1)}
    for n,s in V.items(): O.joinpath(f'store-{n}.svg').write_text(s)
    print('ok')
