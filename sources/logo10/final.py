"""Approved mark (2026-11-24): woven arches + shaded legs + classic nib (nib6) on B's left leg.
Builds the thickness options 160/135/115 with the nib. Colours stay as-is for now (to be changed later)."""
import sys,math;sys.path.insert(0,'/root/designer/logo9');sys.path.insert(0,'/root/designer/logo8')
import pen,ideas
from musnad import rot_of
from pathlib import Path
O=Path('/root/designer/logo10/svg')
def build(w,dark):
    pen.W=w;pen.GAP=round(22*w/160)
    ideas.W,ideas.GAP=w,pen.GAP;ideas.hw=w*ideas.k/2;ideas.cA=ideas.half+w;ideas.cB=ideas.cA+1.21*ideas.half
    bg='#071c3a' if dark else '#ffffff'
    o,d=ideas.nib6(bg)
    return pen.mark('shade',dark,legB=True,holeB=ideas.HOLE,under=o,under_mask=d)[0]
if __name__=='__main__':
    for w in (160,135,115):
        for dark,v in ((0,'color'),(1,'dark')):
            up=build(w,dark);O.joinpath(f'm{w}-{v}.svg').write_text(up);O.joinpath(f'm{w}-{v}-rot.svg').write_text(rot_of(up)[0])
    print('ok')
