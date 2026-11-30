"""Animated msndStore (dark): intro (plays once) and loader (loops). Reads the static dark SVG."""
import re, pathlib
import sys
V = sys.argv[1] if len(sys.argv) > 1 else 'dark'  # 'dark' or 'light'
SRC = 'msndStore-dark.svg' if V == 'dark' else 'msndStore.svg'
root = pathlib.Path(__file__).resolve().parents[2]
src = (root/'msnd-brand/3-store'/SRC).read_text()
out = root/'msnd-brand/3-store/animation'; out.mkdir(exist_ok=True)
head = re.match(r'(<svg[^>]*>)', src).group(1)
body = src[len(head):-len('</svg>')]
m = re.match(r'(<svg x="0".*?</svg>)(.*)', body, re.S)
mark, rest = m.group(1), m.group(2)
paths = re.findall(r'<path [^>]*/>', rest)
assert len(paths) == 9, len(paths)
letters = ''.join(f'<g class="l l{i}">{p}</g>' for i, p in enumerate(paths))
base = '.mk,.l{transform-box:fill-box;transform-origin:center}'
intro_css = base + '''
.mk{animation:pop .9s cubic-bezier(.2,1.3,.4,1) both}
.l{animation:rise .5s cubic-bezier(.2,.9,.3,1) both}
''' + ''.join(f'.l{i}{{animation-delay:{.55+.07*i:.2f}s}}' for i in range(9)) + '''
@keyframes pop{from{opacity:0;transform:translateY(40px) scale(.6)}to{opacity:1;transform:none}}
@keyframes rise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.mk,.l{animation:none}}'''
loop_css = base + '''
.mk{animation:beat 1.6s ease-in-out infinite}
.l{animation:wave 1.6s ease-in-out infinite}
''' + ''.join(f'.l{i}{{animation-delay:{.08*i:.2f}s}}' for i in range(9)) + '''
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes wave{0%,100%{opacity:1;transform:none}50%{opacity:.45;transform:translateY(-6px)}}
@media (prefers-reduced-motion:reduce){.mk,.l{animation:none}}'''
for name, css in ((f'msndStore-intro-{V}', intro_css), (f'msndStore-loader-{V}', loop_css)):
    (out/f'{name}.svg').write_text(f'{head}<style>{css}</style><g class="mk">{mark}</g>{letters}</svg>')
    print(name)
