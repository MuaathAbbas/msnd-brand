"""Logistics/delivery icon ideas (flat, same language as the store bag): truck, moving box, parcel.
Each in two colourways: أ navy object on white, ب white object on navy. Moves to the left (Arabic reading direction)."""
import sys;sys.path.insert(0,'/root/designer/logo10')
from store import mark_at,box,O,NAVY
T1,T2='#00B4C8','#0592a9'
def theme(dark):   # dark=True: navy object on white icon
    return ('#ffffff',NAVY,'#0c2748') if dark else (NAVY,'#ffffff','#eef2f6')
def speed(x0,ys,lens,sw=18):
    return ''.join(f'<path d="M{x0} {y}H{x0+l}" stroke="{T1}" stroke-width="{sw}" stroke-linecap="round"/>' for y,l in zip(ys,lens))
def truck(dark):
    ib,ob,band=theme(dark);o=''
    o+=f'<rect x="372" y="300" width="500" height="400" rx="34" fill="{ob}"/>'                       # cargo box
    o+=f'<path d="M392 420H262Q244 420 234 436L172 540Q162 556 162 576V672Q162 700 190 700H392Z" fill="{ob}"/>'   # cab
    o+=f'<path d="M262 452H360V540H208L248 466Q255 452 262 452Z" fill="{T1}"/>'                        # window
    o+=f'<rect x="372" y="300" width="14" height="400" fill="{ib}"/>'                                  # seam cab/box
    for x in (290,742): o+=f'<circle cx="{x}" cy="736" r="74" fill="{ib}"/><circle cx="{x}" cy="736" r="60" fill="{ob}"/><circle cx="{x}" cy="736" r="22" fill="{T1}"/>'
    o+=speed(900,(390,480,570),(70,96,60))
    m,_=mark_at(dark,622,500,380)
    return box(ib,o+m)
def movebox(dark):
    ib,ob,band=theme(dark);o=''
    o+=f'<path d="M262 400H762V832Q762 860 734 860H290Q262 860 262 832Z" fill="{ob}"/>'
    o+=f'<rect x="236" y="300" width="552" height="112" rx="18" fill="{band}"/><rect x="236" y="300" width="552" height="112" rx="18" fill="none" stroke="{ob}" stroke-width="0"/>'
    o+=f'<rect x="472" y="300" width="80" height="250" fill="{T1}"/><rect x="472" y="412" width="80" height="6" fill="#00000022"/>'
    o+=speed(810,(560,650,740),(84,120,70))
    o+=speed(810-1000,(),())
    m,_=mark_at(dark,512,690,400)
    return box(ib,o+m)
def parcel(dark):
    """Parcel with a location pin: the mark sits on the parcel, a teal pin above marks the delivery point."""
    ib,ob,band=theme(dark);o=''
    o+=f'<rect x="232" y="420" width="560" height="440" rx="34" fill="{ob}"/>'
    o+=f'<rect x="232" y="420" width="560" height="96" rx="34" fill="{band}"/><rect x="232" y="480" width="560" height="36" fill="{band}"/>'
    o+=f'<path d="M512 400C420 400 372 334 372 270C372 192 436 132 512 132C588 132 652 192 652 270C652 334 604 400 512 400Z" fill="{T1}"/>'
    o+=f'<path d="M462 386L512 452L562 386Z" fill="{T1}"/><circle cx="512" cy="268" r="54" fill="{ib}"/>'
    m,_=mark_at(dark,512,700,420)
    return box(ib,o+m)
if __name__=='__main__':
    for n,f in (('truck',truck),('box',movebox),('pin',parcel)):
        O.joinpath(f'log-{n}-a.svg').write_text(f(1));O.joinpath(f'log-{n}-b.svg').write_text(f(0))
    print('ok')
