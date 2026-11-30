"""Store icon v3 (flat): bag body is a trapezoid, narrower at the top and wider at the bottom, with a folded
top band and two long rope handles (back one darker). No 3D. أ navy bag on white, ب white bag on navy."""
import sys;sys.path.insert(0,'/root/designer/logo10')
from store import mark_at,box,O,NAVY
HW=12
FC,BC,SP=497,533,200   # front/back handle centres and span (closer to the bag's middle)
def bag(icon_bg,dark,handles=2):
    if dark: body,band,hole,line=NAVY,'#0c2748','#020b18','#ffffff22'
    else:    body,band,hole,line='#ffffff','#eef2f6','#8796a8','#0B2D5B26'
    T1,T2='#00B4C8','#0592a9'
    yt,yb,tl,tr,bl,br,r=392,884,292,732,206,818,46
    o=''
    if handles==2: o+=f'<path d="M{BC-SP/2} {yt+8}C{BC-SP/2-12} 92 {BC+SP/2+12} 92 {BC+SP/2} {yt+8}" fill="none" stroke="{T2}" stroke-width="{HW}" stroke-linecap="round"/>'
    sl=(bl-tl)/(yb-yt);sr=(br-tr)/(yb-yt)   # side slopes (x per y); left is negative (flares out)
    yr=yb-r;xl_r,xr_r=tl+sl*(yr-yt),tr+sr*(yr-yt)
    o+=(f'<path d="M{tl} {yt}H{tr}L{xr_r:.1f} {yr}Q{br} {yb} {br-r} {yb}H{bl+r}Q{bl} {yb} {xl_r:.1f} {yr}Z" fill="{body}"'
        + ('' if dark else ' stroke="#dfe5ec" stroke-width="3" stroke-linejoin="round"') + '/>')
    bh=74;x1,x2=tl+sl*bh,tr+sr*bh
    o+=f'<path d="M{tl} {yt}H{tr}L{x2:.1f} {yt+bh}H{x1:.1f}Z" fill="{band}"/>'
    o+=f'<path d="M{x1:.1f} {yt+bh}H{x2:.1f}" stroke="{line}" stroke-width="4"/>'
    for x in (FC-SP/2,FC+SP/2): o+=f'<circle cx="{x}" cy="{yt+38}" r="{HW*.55:.1f}" fill="{hole}"/>'
    o+=f'<path d="M{FC-SP/2} {yt+38}C{FC-SP/2-14} 70 {FC+SP/2+14} 70 {FC+SP/2} {yt+38}" fill="none" stroke="{T1}" stroke-width="{HW}" stroke-linecap="round"/>'
    m,_=mark_at(dark,512,(yt+bh+yb)/2+4,420)
    return box(icon_bg,o+m)
if __name__=='__main__':
    O.joinpath('store3-a.svg').write_text(bag('#ffffff',1));O.joinpath('store3-b.svg').write_text(bag(NAVY,0))
    print('ok')
