"""Build the 15s msndStore dark ad (1080x1920, MP4 with voice, music and sfx).

Needs: Node + Playwright (NODE_PATH), ffmpeg, numpy, and Piper with an Arabic voice.
  PIPER_PY    python with piper-tts installed
  PIPER_MODEL path to ar_JO-kareem-medium.onnx
Output: msnd-brand/5-ads/msndStore-15s-dark.mp4
"""
import base64, json, os, pathlib, subprocess, sys, wave
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORK = pathlib.Path(os.environ.get('AD_WORK', '/tmp/ad_work')); WORK.mkdir(parents=True, exist_ok=True)
PIPER_PY = os.environ['PIPER_PY']; PIPER_MODEL = os.environ['PIPER_MODEL']
FPS, SR = 30, 44100
SPEED = float(os.environ.get('AD_SPEED', '1.2'))  # animation speed-up; scene durations below are real seconds
ANIM = ROOT/'msnd-brand/3-store/animation'
ICONS = ROOT/'msnd-brand/2-icons'

# (name, duration s, voice text, voice offset inside scene)
SCENES = [
    ('s1', 3.8, 'مَتْجَرُكَ جَاهِزٌ بِدَقَائِق.', 0.7),
    ('s2', 5.0, 'بِعْ، وَحَاسِبْ، وَأَوْصِلْ، مِنْ مَكَانٍ وَاحِد.', 0.3),
    ('s3', 4.6, 'مُسْنَد سْتُور. ابْدَأِ الْآن.', 1.0),
]


def b64(p, mime):
    return f'data:{mime};base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


FONT_CSS = '''
@font-face{font-family:Cairo;font-weight:700;src:url(@@AR@@) format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:Cairo;font-weight:700;src:url(@@LA@@) format("woff2");unicode-range:U+0000-00FF}
'''.replace('@@AR@@', b64(ROOT/'sources/cairo-arabic-700.woff2', 'font/woff2')).replace('@@LA@@', b64(ROOT/'sources/cairo-latin-700.woff2', 'font/woff2'))

BASE_CSS = FONT_CSS + '''
html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 38%,#16223d 0%,#0b1220 62%);font-family:Cairo,sans-serif;color:#fff;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:70px;direction:rtl;
 animation:fin .3s linear both,fout .3s linear @@FOUTDELAY@@s backwards}
@keyframes fin{from{opacity:0}to{opacity:1}}
@keyframes fout{from{opacity:1}to{opacity:0}}
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.7)}70%{opacity:1;transform:scale(1.06)}100%{opacity:1;transform:none}}
.rose{color:#ff6b8b}
'''


def page(name, dur, body, css, fadeout=True):
    delay = (dur - 0.3)*SPEED if fadeout else 999
    css_all = BASE_CSS.replace('@@FOUTDELAY@@', f'{delay:.2f}') + css
    return f'<!doctype html><meta charset="utf-8"><style>{css_all}</style><body>{body}</body>'


def scene_pages():
    out = {}
    bag = (ANIM/'msndStore-bag-intro-dark.svg').read_text()
    out['s1'] = page('s1', SCENES[0][1],
        f'<div class="hero">{bag}</div><div class="t">متجرك جاهز <span class="rose">بدقائق</span></div>',
        '.hero svg{width:640px;height:640px;display:block}'
        '.t{font-size:104px;font-weight:700;line-height:1.3;animation:up .6s cubic-bezier(.2,.9,.3,1) 1.5s both}')
    rows = [('بِعْ', 'store/bag-white.svg', 0.35), ('حَاسِبْ', 'app/mem-white.svg', 1.15), ('أَوْصِلْ', 'logistics/pin-white.svg', 1.95)]
    rh = ''.join(
        f'<div class="row" style="animation-delay:{d}s"><img src="{b64(ICONS/ic, "image/svg+xml")}"><span>{w}</span></div>'
        for w, ic, d in rows)
    out['s2'] = page('s2', SCENES[1][1], f'<div class="rows">{rh}</div><div class="t rose">مِنْ مَكَانٍ وَاحِد</div>',
        '.rows{display:flex;flex-direction:column;gap:56px;align-items:flex-start;width:640px}'
        '.row{display:flex;align-items:center;gap:48px;animation:pop .5s cubic-bezier(.2,1.2,.4,1) both}'
        '.row img{width:210px;height:210px}.row span{font-size:128px;font-weight:700}'
        '.t{font-size:84px;font-weight:700;animation:up .6s cubic-bezier(.2,.9,.3,1) 3.4s both}')
    mark = (ANIM/'msndMark-draw-dark.svg').read_text()
    out['s3'] = page('s3', SCENES[2][1],
        f'<div class="mk">{mark}</div><div class="wm" dir="ltr">msnd<span class="rose">Store</span></div><div class="btn">ابدأ الآن</div>',
        '.mk svg{width:860px;height:auto;display:block}'
        '.wm{font-size:150px;font-weight:700;line-height:1;animation:up .6s cubic-bezier(.2,.9,.3,1) 2.7s both}'
        '.btn{background:#ff6b8b;color:#3a0714;font-size:68px;font-weight:700;padding:30px 110px;border-radius:999px;'
        'animation:pop .5s cubic-bezier(.2,1.2,.4,1) 3.5s both}', fadeout=False)
    return out


def render_frames():
    pages = scene_pages()
    cfg = []
    n0 = 0
    for name, dur, _, _ in SCENES:
        (WORK/f'{name}.html').write_text(pages[name])
        n = round(dur*FPS); cfg.append({'name': name, 'n': n, 'start': n0}); n0 += n
    (WORK/'cfg.json').write_text(json.dumps(cfg))
    (WORK/'frames').mkdir(exist_ok=True)
    js = r'''
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const W=process.argv[2];const SPEED=parseFloat(process.argv[3]);const cfg=JSON.parse(fs.readFileSync(W+'/cfg.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const s of cfg){await p.goto('file://'+W+'/'+s.name+'.html');await p.waitForTimeout(600);
 for(let i=0;i<s.n;i++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),i*1000/30*SPEED);
  await p.screenshot({path:W+'/frames/f'+String(s.start+i).padStart(4,'0')+'.jpg',type:'jpeg',quality:94});}}
await b.close()})()'''
    (WORK/'render.js').write_text(js)
    subprocess.run(['node', str(WORK/'render.js'), str(WORK), str(SPEED)], check=True)
    return n0


def read_wav(p):
    with wave.open(str(p)) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
    t = np.arange(int(len(x)*SR/sr))/SR
    return np.interp(t, np.arange(len(x))/sr, x)


def env(n, a, r):
    e = np.ones(n); a = int(a*SR); r = int(r*SR)
    e[:a] = np.linspace(0, 1, a); e[-r:] = np.minimum(e[-r:], np.linspace(1, 0, r)); return e


def audio(total):
    N = int(total*SR); mix = np.zeros(N); t = np.arange(N)/SR
    # music bed: soft pad + gentle pluck
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
    L = 3.85; music = np.zeros(N)
    for i in range(int(total/L)+2):
        s = int(i*L*SR); ch = chords[i % 4]; n = min(int((L+0.8)*SR), N-s)
        if n <= 0: break
        tt = np.arange(n)/SR; seg = sum(np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*2*f*tt) for f in ch)/6
        music[s:s+n] += seg*env(n, 0.9, 0.9)*0.5
        for k in range(8):
            f = ch[k % 3]*2; ps = s+int(k*0.48*SR); pn = min(int(0.7*SR), N-ps)
            if pn <= 0: break
            pt = np.arange(pn)/SR; music[ps:ps+pn] += np.sin(2*np.pi*f*pt)*np.exp(-pt*6)*0.18
    music *= env(N, 0.6, 1.2)*0.35
    mix += music
    def add(sig, at, g):
        s = int(at*SR); n = min(len(sig), N-s)
        if n > 0: mix[s:s+n] += sig[:n]*g
    def pop(at, f0=700, g=0.35):
        tt = np.arange(int(0.18*SR))/SR; add(np.sin(2*np.pi*(f0*np.exp(-tt*9))*tt)*np.exp(-tt*22), at, g)
    def ding(at, g=0.4):
        tt = np.arange(int(1.6*SR))/SR
        add((np.sin(2*np.pi*1318.5*tt)+0.5*np.sin(2*np.pi*2637*tt)+0.25*np.sin(2*np.pi*3951*tt))*np.exp(-tt*3.2), at, g)
    def whoosh(at, g=0.18):
        rng = np.random.default_rng(3); tt = np.arange(int(0.5*SR))/SR; nz = rng.standard_normal(len(tt))
        k = 60; lp = np.convolve(nz, np.ones(k)/k, mode='same'); add(lp*np.sin(np.pi*tt/0.5)**2*6, at, g)
    off = [0.0]
    for _, d, _, _ in SCENES: off.append(off[-1]+d)
    pop(off[0]+0.75/SPEED, 220, .5); pop(off[0]+1.07/SPEED, 330, .35); pop(off[0]+1.9/SPEED, 900, .2)   # bag landing + bounce + text
    for d in (0.35, 1.15, 1.95): pop(off[1]+d/SPEED, 760, .35)
    pop(off[1]+3.4/SPEED, 900, .2); whoosh(off[1]-0.15); whoosh(off[2]-0.15)
    ding(off[2]+2.35/SPEED); pop(off[2]+2.7/SPEED, 800, .25); pop(off[2]+3.5/SPEED, 700, .35)
    # voice
    for i, (name, d, text, vo) in enumerate(SCENES):
        wavp = WORK/f'{name}.wav'
        subprocess.run([PIPER_PY, '-m', 'piper', '-m', PIPER_MODEL, '-f', str(wavp)], input=text.encode(), check=True, capture_output=True)
        v = read_wav(wavp); v = v/max(np.abs(v).max(), 1e-6)*0.9
        s = int((off[i]+vo)*SR); n = min(len(v), N-s)
        # duck music under the voice
        duck = np.ones(N); duck[s:s+n] = 0.45; k = int(0.2*SR); duck = np.convolve(duck, np.ones(k)/k, mode='same')
        mix = mix - music*(1-duck)
        mix[s:s+n] += v[:n]
    mix /= max(np.abs(mix).max(), 1e-6)/0.92
    out = WORK/'mix.wav'
    with wave.open(str(out), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    return out


if __name__ == '__main__':
    total_frames = render_frames()
    mix = audio(total_frames/FPS)
    outdir = ROOT/'msnd-brand/5-ads'; outdir.mkdir(exist_ok=True)
    outp = outdir/'msndStore-15s-dark.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(WORK/'frames/f%04d.jpg'), '-i', str(mix),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(outp)], check=True)
    print(outp, total_frames/FPS)
