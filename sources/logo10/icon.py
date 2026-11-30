"""App icon options (1024 square; preview with iOS-like rounded mask). Colours will change later: code-driven."""
import sys,re;sys.path.insert(0,'/root/designer/logo10')
from final import build,O
from musnad import rot_of
WT=135;S_=1024
inner=lambda s:s[s.index('>')+1:s.rindex('</svg>')]
def box(dark,body,r=230):
    bg='#071c3a' if dark else '#ffffff'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S_} {S_}" width="{S_}" height="{S_}"><rect width="{S_}" height="{S_}" rx="{r}" fill="{bg}"/>{body}</svg>'
def upright(dark,fw=.80):
    up=build(WT,dark);m=re.search(r'viewBox="0 (\S+) (\S+) (\S+)"',up);vw,vh=float(m.group(2)),float(m.group(3))
    w=S_*fw;h=w*vh/vw
    return box(dark,f'<svg x="{(S_-w)/2:.1f}" y="{(S_-h)/2+10:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 {m.group(1)} {vw:.0f} {vh:.0f}">{inner(up)}</svg>')
def mem(dark,fh=.70):
    rot,rw,rh=rot_of(build(WT,dark));h=S_*fh;w=h*rw/rh;x=(S_-w)/2-14
    return box(dark,f'<svg x="{x:.1f}" y="{(S_-h)/2:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {rw:.0f} {rh:.0f}">{inner(rot)}</svg>'
                    f'<rect x="{x+w+22:.1f}" y="{(S_-h)/2:.1f}" width="12" height="{h:.1f}" rx="6" fill="#00B4C8"/>')
if __name__=='__main__':
    for dark,v in ((0,'color'),(1,'dark')):
        O.joinpath(f'icon-up-{v}.svg').write_text(upright(dark))
        O.joinpath(f'icon-mem-{v}.svg').write_text(mem(dark))
    print('ok')
