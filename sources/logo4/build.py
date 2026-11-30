import json,re
from pathlib import Path
R=Path('/root/designer/logo4');G=json.load(open(R/'glyphs.json'))
T,D,L,Y,O,S='#0f766e','#0b3f3b','#2dd4bf','#f6c453','#e0a526','#efe4cf'
def rr(x,y,w,h,r,f):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def glyph(k,x,base,h,f,bold=16):
    v=G[k];z=h/859
    return f'<path transform="translate({x:.2f} {base-v["top"]*z:.2f}) scale({z:.5f})" d="{v["d"]}" fill="{f}" stroke="{f}" stroke-width="{bold}"/>'
def word(cx,base,h,f,gap=150,first=None):
    ks='dnsm';z=h/859;x=cx-(sum(G[k]['w'] for k in ks)+3*gap)*z/2;o=''
    for k in ks:
        o+=glyph(k,x,base,h,first if first and k=='m' else f);x+=(G[k]['w']+gap)*z
    return o
def awn(x,y,w,h,a,b,n,fl):
    o='';s=w/n;t=(w-2*fl)/n
    for i in range(n):
        p,q=x+i*s,x+(i+1)*s;f=b if i%2 else a
        o+=f'<path d="M{x+fl+i*t} {y}H{x+fl+(i+1)*t}L{q} {y+h}A{s/2} {s/2} 0 0 1 {p} {y+h}Z" fill="{f}" stroke="{f}" stroke-width=".35"/>'
    return o
def save(n,w,h,b):(R/f'svg/{n}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>')

for d,v in ((0,'color'),(1,'dark')):
    ink=L if d else T;base='#fff' if d else D;gold=Y if d else O
    roof=awn(8,4,184,30,Y,'#fff' if d else O,6,14)
    floor=rr(24,142,152,9,3,base)+rr(12,155,176,9,3,base)
    save('z-store-ye-'+v,200,168,roof+word(100,133,74,ink,130,gold)+floor)
    bars=''.join(rr(29+i*38,134-h,28,h,3,gold if i==3 else ink) for i,h in enumerate((28,42,56,70)))
    save('z-store-world-'+v,200,168,roof+bars+floor)
    save('z-small-'+v,100,100,rr(8,12,84,86,15,L if d else T)+awn(3,2,94,20,Y,'#fff' if d else O,4,9)+glyph('m',37,90,52,D if d else '#fff',45))

    bg,fg=(L,D) if d else (D,S)
    fr=rr(2,2,236,164,18,bg)+rr(16,20,208,5,2,O)+rr(16,143,208,5,2,O)
    inner=word(120,123,76,fg,120)+glyph('sep',22,123,76,O,4)+glyph('sep',211,123,76,O,4)
    save('h-plaque-ye-'+v,240,168,fr+inner)
    save('h-plaque-world-'+v,240,168,fr+glyph('m',93,129,90,fg,30)+glyph('sep',22,129,90,O,4)+glyph('sep',209,129,90,O,4))

    sp=''.join(rr(x,y,w,9,4.5,gold if i==1 else ink) for i,(x,y,w) in enumerate(((8,66,30),(0,86,38),(12,106,26))))
    body=rr(54,42,178,88,12,ink)+awn(46,4,194,36,Y,'#fff' if d else O,6,14)
    wh=''.join(f'<circle cx="{x}" cy="142" r="21" fill="{base}" stroke="{"#111615" if d else "#fff"}" stroke-width="5"/><circle cx="{x}" cy="142" r="7" fill="{Y}"/>' for x in (90,196))
    f=D if d else '#fff'
    save('t-van-ye-'+v,244,168,sp+body+word(143,117,53,f,130)+wh)
    save('t-van-world-'+v,244,168,sp+body+''.join(rr(80+i*24,116-h,15,h,3,f) for i,h in enumerate((20,32,45)))+rr(160,78,56,38,6,Y)+rr(160,86,56,8,0,f)+rr(168,104,18,5,2.5,f)+wh)
