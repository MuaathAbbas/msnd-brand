"""Build the final SVG-only brand package (2026-11-24) into /root/designer/msnd-brand/ and zip it.
Everything is outlined paths (no font needed). Colours are provisional: the user will change them later."""
import sys,re,shutil,zipfile,subprocess;sys.path.insert(0,'/root/designer/logo10')
from pathlib import Path
from final import build
from musnad import rot_of
import lockup,icon,bag3,storecol,black,thuluth
from store import box
OUT=Path('/root/designer/msnd-brand');shutil.rmtree(OUT,ignore_errors=True)
NAVY,INKN='#071c3a','#0B2D5B';ROSE=storecol.PAL['rose']
def save(rel,s):
    p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
inner=lambda s:s[s.index('>')+1:s.rindex('</svg>')]
def vb(s):
    m=re.search(r'viewBox="(\S+) (\S+) (\S+) (\S+)"',s);return [float(v) for v in m.groups()]
def nest(s,x,y,w):
    a,b,c,d=vb(s);h=w*d/c;return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{a:g} {b:g} {c:g} {d:g}">{inner(s)}</svg>',h
def doc(w,h,body,x0=0,y0=0):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'
# ---- mark in four treatments ----
MARK={'color':build(135,0),'dark':build(135,1),'black':black.mark_svg(),'white':black.white_mark()}
TXT={'color':INKN,'dark':'#ffffff','black':'#000000','white':'#ffffff'}
def ar(mark,ink):
    """Mark on the right, «مُسْنَد» in Thuluth (outlined) on its left."""
    W=1200;m,h=nest(mark,W-460,0,460)
    t,xl,ty,by=thuluth.word(300,ink,xr=W-460-50,base=h*.86)
    return doc(W-xl+20,max(by,h)-min(ty,0)+20,'<title>مُسْنَد</title>'+m+t,xl-10,min(ty,0)-10)
def stack(mark,ink):
    W=1000;m,mh=nest(mark,(W-600)/2,0,600)
    t,xl,ty,by=thuluth.word(300,ink,xr=0,base=0);aw=-xl
    t,xl,ty,by=thuluth.word(300,ink,xr=(W+aw)/2,base=mh+60-ty)
    _,lw=lockup.latin('msndApp',0,0,96,ink,6);t2,_=lockup.latin('msndApp',(W-lw)/2,by+130,96,ink,6)
    return doc(W,by+170,'<title>مُسْنَد — msndApp</title>'+m+t+t2,0,-20)
for v,mk in MARK.items():
    save(f'1-logo/{v}/mark.svg',mk);save(f'1-logo/{v}/mark-rotated.svg',rot_of(mk)[0])
    save(f'1-logo/{v}/arabic-thuluth.svg',ar(mk,TXT[v]));save(f'1-logo/{v}/arabic-english-stacked.svg',stack(mk,TXT[v]))
save('1-logo/color/english.svg',lockup.en(0));save('1-logo/dark/english.svg',lockup.en(1))
save('1-logo/black/english.svg',black.en());save('1-logo/white/english.svg',black.white_en())
save('1-logo/color/musnad.svg',lockup.ye(0));save('1-logo/color/musnad-no-line.svg',lockup.ye(0,stem=False))
save('1-logo/dark/musnad.svg',lockup.ye(1));save('1-logo/dark/musnad-no-line.svg',lockup.ye(1,stem=False))
save('1-logo/black/musnad.svg',black.ye());save('1-logo/black/musnad-no-line.svg',black.ye(False))
save('1-logo/white/musnad.svg',black.white_ye());save('1-logo/white/musnad-no-line.svg',black.white_ye(False))
# ---- app icons ----
save('2-icons/app/upright-white.svg',icon.upright(0));save('2-icons/app/upright-navy.svg',icon.upright(1))
save('2-icons/app/mem-white.svg',icon.mem(0));save('2-icons/app/mem-navy.svg',icon.mem(1))
# ---- store (rose) ----
save('2-icons/store/bag-navy.svg',storecol.rc(bag3.bag('#ffffff',1),ROSE));save('2-icons/store/bag-white.svg',storecol.rc(bag3.bag(NAVY,0),ROSE))
save('3-store/msndStore.svg',storecol.store_lockup(0,ROSE));save('3-store/msndStore-dark.svg',storecol.store_lockup(1,ROSE))
def variant(icon_bg,body,band,hole,h1,h2,A,B,line='#ffffff22'):
    """Recolour the navy bag (dark mark): body is also the weave gap colour; A/B are solid arch colours."""
    s=bag3.bag('#ffffff',1)
    s=s.replace('<rect width="1024" height="1024" rx="230" fill="#ffffff"/>',f'<rect width="1024" height="1024" rx="230" fill="ICONBG"/>',1)
    s=s.replace('stroke="#00B4C8"',f'stroke="{h1}"').replace('stroke="#0592a9"',f'stroke="{h2}"')
    for c in ('#3f86f0','#1e56b8','#163f8f'): s=s.replace(f'stop-color="{c}"',f'stop-color="{A}"')
    for c in ('#00d2ec','#0592a9'): s=s.replace(f'stop-color="{c}"',f'stop-color="{B}"')
    s=s.replace('stop-color="#003a48"','stop-color="#000000"')
    return s.replace('#0c2748',band).replace('#020b18',hole).replace('#ffffff22',line).replace(NAVY,body).replace('ICONBG',icon_bg)
R,RB,RH='#d6264f','#c21f46','#7a0f2a'
V={'1-rose-bag-white-navy':('#ffffff',R,RB,RH,INKN,NAVY,'#ffffff',INKN),
   '2-rose-bag-navy-white':('#ffffff',R,RB,RH,INKN,NAVY,INKN,'#ffffff'),
   '3-rose-bag-all-white':(NAVY,R,RB,RH,'#ffffff','#e8edf3','#ffffff','#ffffff'),
   '4-white-bag-on-rose':(R,'#ffffff','#eef2f6','#9aa6b4',INKN,NAVY,INKN,R,'#0B2D5B26'),
   '5-navy-bag-on-rose':(R,NAVY,'#0c2748','#020b18','#ffffff','#e8edf3','#ffffff','#ff8fa6'),
   '6-rose-bag-on-white-rose-light':('#ffffff',R,RB,RH,'#ff8fa6',INKN,'#ffffff','#ffd1db')}
for n,a in V.items(): save(f'2-icons/store-variants/{n}.svg',variant(*a))
# Services (including both pin backgrounds), lettering alternatives and edge lights.
# Each compiler uses the approved marks above. No third-party npm modules needed.
for script in ('services.cjs','lettering.cjs','edge-motion.cjs','draw.cjs','trace.cjs'):
    subprocess.run(['node',str(Path(__file__).with_name(script)),str(OUT)],check=True)
# ---- motion (SMIL, plays in browsers and inside <img>) ----
def loading(mark,bg=None):
    a,b,c,d=vb(mark)
    return doc(c,d,(f'<rect x="{a}" y="{b}" width="{c}" height="{d}" fill="{bg}"/>' if bg else '')+
      f'<defs><mask id="wipe" maskUnits="userSpaceOnUse" x="{a}" y="{b}" width="{c}" height="{d}"><rect x="{a}" y="{b}" width="0" height="{d}" fill="#fff">'
      f'<animate attributeName="width" values="0;{c};{c};{c}" keyTimes="0;.55;.85;1" dur="1.8s" repeatCount="indefinite" calcMode="spline" keySplines=".6 0 .3 1;0 0 1 1;0 0 1 1"/></rect></mask></defs>'
      f'<g mask="url(#wipe)"><g><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.82;.97;1" dur="1.8s" repeatCount="indefinite"/>{inner(mark)}</g></g>',a,b)
save('4-motion/loading.svg',loading(MARK['color']));save('4-motion/loading-dark.svg',loading(MARK['dark'],NAVY))
def splash():
    W,H=1080,1920;mk=MARK['dark'];a,b,c,d=vb(mk);mw=620;mh=mw*d/c;mx,my=(W-mw)/2,H*.40-mh/2
    t,xl,ty,by=thuluth.word(240,'#ffffff',xr=0,base=0);aw=-xl;t,xl,ty,by=thuluth.word(240,'#ffffff',xr=(W+aw)/2,base=my+mh+80-ty)
    _,lw=lockup.latin('msndApp',0,0,72,'#9fc9ff',6);t2,_=lockup.latin('msndApp',(W-lw)/2,by+110,72,'#9fc9ff',6)
    fade=lambda beg:f'<animate attributeName="opacity" from="0" to="1" begin="{beg}s" dur=".5s" fill="freeze"/><animateTransform attributeName="transform" type="translate" from="0 24" to="0 0" begin="{beg}s" dur=".5s" fill="freeze"/>'
    return doc(W,H,f'<title>مُسْنَد — msndApp</title><rect width="{W}" height="{H}" fill="{NAVY}"/>'
      f'<defs><mask id="w" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect x="{mx}" y="0" width="0" height="{H}" fill="#fff"><animate attributeName="width" from="0" to="{mw}" begin=".2s" dur="1s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".6 0 .3 1"/></rect></mask></defs>'
      f'<g mask="url(#w)"><svg x="{mx:.1f}" y="{my:.1f}" width="{mw}" height="{mh:.1f}" viewBox="{a:g} {b:g} {c:g} {d:g}">{inner(mk)}</svg></g>'
      f'<g opacity="0">{fade(1.2)}{t}</g><g opacity="0">{fade(1.5)}{t2}</g>')
save('4-motion/splash.svg',splash())
shutil.copy('/root/designer/logo10/README-brand.md',OUT/'README.md')
z=Path('/root/designer/msnd-brand.zip');z.unlink(missing_ok=True)
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
    for p in sorted(OUT.rglob('*')):
        if p.is_file(): f.write(p,Path('msnd-brand')/p.relative_to(OUT))
print('files',sum(1 for p in OUT.rglob('*.svg')),'zip',z.stat().st_size)
