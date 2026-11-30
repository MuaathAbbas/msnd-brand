"""Mark only (no text), dark store version: arches are drawn like a pen stroke, navy first then rose, then the nib."""
import re, pathlib
import sys
V = sys.argv[1] if len(sys.argv) > 1 else 'dark'  # 'dark' or 'light'
SRC = 'msndStore-dark.svg' if V == 'dark' else 'msndStore.svg'
root = pathlib.Path(__file__).resolve().parents[2]
s = (root/'msnd-brand/3-store'/SRC).read_text()
inner = re.match(r'<svg[^>]*><svg[^>]*viewBox="([^"]*)">(.*?)</svg><path', s, re.S)
vb, g = inner.group(1), inner.group(2)
NAVY, ROSE = 'M94.8 860L449.9 330.0', 'M613.6 860L968.7 330.0'
def tag(m, cls):
    return m.group(0).replace('<path ', f'<path class="{cls}" pathLength="1" ', 1)
g = re.sub(r'<path d="M94\.8 860[^>]*/>', lambda m: tag(m, 'a'), g)
g = re.sub(r'<path d="M613\.6 860[^>]*/>', lambda m: tag(m, 'b'), g)
# patch where rose crosses over navy: filled gB path + dark overlay
g = re.sub(r'(<path d="[^"]*" fill="url\(#gB\)"/><path d="[^"]*" fill="#000" opacity="\.22"/>)', r'<g class="pt">\1</g>', g, count=1)
# nib: line + circle
g = re.sub(r'(<path d="M656\.2[^>]*/><circle[^>]*/>)', r'<g class="nb">\1</g>', g, count=1)
assert g.count('class="a"') == 4 and g.count('class="b"') == 3 and 'class="pt"' in g and 'class="nb"' in g
x, y, w, h = vb.split()
css = '''.a,.b{stroke-dasharray:1 1;stroke-dashoffset:1}
.a{animation:dr .95s cubic-bezier(.5,0,.3,1) .15s forwards}
.b{animation:dr .95s cubic-bezier(.5,0,.3,1) 1.0s forwards}
.pt{animation:fi .3s ease-out 1.35s both}
.nb{animation:fi .35s ease-out 2.0s both}
@keyframes dr{to{stroke-dashoffset:0}}
@keyframes fi{from{opacity:0}to{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.a,.b{stroke-dashoffset:0}}'''
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{float(w)/4:.0f}" height="{float(h)/4:.0f}"><style>{css}</style>{g}</svg>'
out = root/'msnd-brand/3-store/animation'
(out/f'msndMark-draw-{V}.svg').write_text(svg); print(len(svg))
