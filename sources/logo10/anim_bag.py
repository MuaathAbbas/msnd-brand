"""Animated store bag icon (dark tile, no text): intro (once) and loader (loops)."""
import re, pathlib, sys
V = sys.argv[1] if len(sys.argv) > 1 else 'dark'  # 'dark' (white bag on navy) or 'light' (navy bag on white)
SRC = 'bag-white.svg' if V == 'dark' else 'bag-navy.svg'
root = pathlib.Path(__file__).resolve().parents[2]
s = (root/'msnd-brand/2-icons/store'/SRC).read_text()
head = re.match(r'(<svg[^>]*>)', s).group(1)
rect = re.search(r'<rect[^>]*/>', s).group(0)
paths = re.findall(r'<path [^>]*/>', s[:s.index('<svg x="302')])
circles = re.findall(r'<circle[^>]*/>', s[:s.index('<svg x="302')])
assert len(paths) == 5 and len(circles) == 2
mark = s[s.index('<svg x="302'):-len('</svg>')]
back, body, band, line, front = paths
back = back.replace('<path ', '<path pathLength="1" ')
front = front.replace('<path ', '<path pathLength="1" ')
bag = (f'<g class="bag">{body}{band}{line}{circles[0]}{circles[1]}'
       f'<g class="mk">{mark}</g></g>')
shape = f'{rect.replace("<rect","<rect class=\"tile\"")}<g class="bagwrap"><g class="h1">{back}</g>{bag}<g class="h2">{front}</g></g>'
base = '.tile,.bag,.bagwrap,.mk,.h1,.h2{transform-box:fill-box;transform-origin:50% 100%}.tile,.mk{transform-origin:center}'
rm = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
intro = base + '''
.tile{animation:tile .5s cubic-bezier(.2,1.3,.4,1) both}
.bag{animation:drop .9s cubic-bezier(.3,0,.4,1) .35s both}
.h1,.h2{stroke-dasharray:1 1;animation:draw .55s ease-out 1.15s both}
.mk{animation:mk .5s cubic-bezier(.2,1.4,.4,1) 1.1s both}
@keyframes tile{from{opacity:0;transform:scale(.7)}to{opacity:1;transform:none}}
@keyframes drop{0%{opacity:0;transform:translateY(-420px) scaleY(1.08)}45%{opacity:1;transform:translateY(0) scale(1.1,.88)}62%{transform:translateY(-70px) scale(.97,1.04)}80%{transform:translateY(0) scale(1.04,.96)}100%{opacity:1;transform:none}}
@keyframes draw{from{opacity:0;stroke-dashoffset:1}to{opacity:1;stroke-dashoffset:0}}
@keyframes mk{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:none}}
''' + rm
loop = base + '''
.bag{animation:hop 1.6s ease-in-out infinite}
.h1,.h2{animation:sway 1.6s ease-in-out infinite}
.tile{animation:glow 1.6s ease-in-out infinite}
@keyframes hop{0%,100%{transform:scale(1.06,.93)}18%{transform:scale(.97,1.04)}50%{transform:translateY(-90px)}82%{transform:scale(1.06,.93)}}
@keyframes sway{0%,100%{transform:translateY(0)}50%{transform:translateY(-90px)}}
@keyframes glow{0%,100%{opacity:1}50%{opacity:.92}}
''' + rm
out = root/'msnd-brand/3-store/animation'
for n, css in ((f'msndStore-bag-intro-{V}', intro), (f'msndStore-bag-loader-{V}', loop)):
    (out/f'{n}.svg').write_text(f'{head}<style>{css}</style>{shape}</svg>')
    print(n)
