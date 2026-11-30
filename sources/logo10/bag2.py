"""Store icon v2: a real paper shopping bag in 3/4 view (front panel, side gusset with V fold, visible inside,
two rope handles through grommets) so it no longer reads as a padlock. أ navy bag on white, ب white bag on navy."""
import sys;sys.path.insert(0,'/root/designer/logo10')
from store import mark_at,box,O,NAVY
def bag(icon_bg,dark):
    if dark: front,band,side,inside,hole,fold,gin=NAVY,'#0c2748','#031026','#030f22','#020b18','#ffffff22','#0a2142'
    else:    front,band,side,inside,hole,fold,gin='#ffffff','#f1f4f8','#d9e1ea','#b7c3d0','#8796a8','#0B2D5B22','#c7d2de'
    T1,T2='#00B4C8','#0592a9'
    xl,xr,xs,yt,yb,yb2,ytb=232,732,812,352,880,846,318   # front left/right, side far edge, front top/bottom, side bottom, back top
    o=f'<path d="M{xl} {yt}L{xl+58} {ytb}H{xs}L{xr} {yt}Z" fill="{inside}"/>'                       # inside of the bag
    o+=f'<path d="M466 {ytb+14}C466 150 690 150 690 {ytb+14}" fill="none" stroke="{T2}" stroke-width="30" stroke-linecap="round"/>'  # back handle
    o+=f'<path d="M{xr} {yt}L{(xr+xs)/2:.0f} {yt+44}L{xs} {ytb}V{yb2}L{xr} {yb}Z" fill="{side}"/>'    # side gusset, V fold at top
    o+=f'<path d="M{xr} {yt}L{xs} {ytb}L{(xr+xs)/2:.0f} {yt+44}Z" fill="{gin}"/>'   # inner face of the gusset fold
    o+=f'<path d="M{(xr+xs)/2:.0f} {yt+44}L{(xr+xs)/2:.0f} {yb-17}" stroke="{fold}" stroke-width="4"/>'
    o+=f'<path d="M{xl} {yt}H{xr}V{yb-26}Q{xr} {yb} {xr-26} {yb}H{xl+26}Q{xl} {yb} {xl} {yb-26}Z" fill="{front}"/>'  # front panel
    o+=f'<rect x="{xl}" y="{yt}" width="{xr-xl}" height="78" fill="{band}"/><rect x="{xl}" y="{yt+78}" width="{xr-xl}" height="4" fill="{fold}"/>'
    for x in (372,592): o+=f'<circle cx="{x}" cy="{yt+40}" r="17" fill="{hole}"/>'
    o+=f'<path d="M372 {yt+40}C372 168 592 168 592 {yt+40}" fill="none" stroke="{T1}" stroke-width="30" stroke-linecap="round"/>'   # front handle
    m,_=mark_at(dark,(xl+xr)/2,(yt+82+yb)/2+6,400)
    return box(icon_bg,o+m)
if __name__=='__main__':
    O.joinpath('store2-a.svg').write_text(bag('#ffffff',1));O.joinpath('store2-b.svg').write_text(bag(NAVY,0))
    print('ok')
