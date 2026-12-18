"""Shared engine for the msnd video ads: HTML scenes -> frames (animations seeked, sped up) -> voice+music+sfx -> MP4.

Env: PIPER_PY, PIPER_MODEL (Arabic voice), AD_WORK (temp dir), AD_SPEED (default 1.2), NODE_PATH with playwright.
A scene is a dict: name, html (body markup), css, text (voice, with tashkeel), vo (voice start s), min_dur (s),
fadeout (bool), sfx [(page_time_s, 'pop'|'ding'|'whoosh', f0, gain)].
"""
import base64, json, os, pathlib, subprocess, wave
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORK = pathlib.Path(os.environ.get('AD_WORK', '/tmp/ad_work')); WORK.mkdir(parents=True, exist_ok=True)
PIPER_PY = os.environ['PIPER_PY']; PIPER_MODEL = os.environ['PIPER_MODEL']
FPS, SR = 30, 44100
SPEED = float(os.environ.get('AD_SPEED', '1.2'))
ANIM = ROOT/'msnd-brand/3-store/animation'
ICONS = ROOT/'msnd-brand/2-icons'


def b64(p, mime):
    return f'data:{mime};base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


FONT_CSS = ('@font-face{font-family:Cairo;font-weight:700;src:url(' + b64(ROOT/'sources/cairo-arabic-700.woff2', 'font/woff2') +
            ') format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF}'
            '@font-face{font-family:Cairo;font-weight:700;src:url(' + b64(ROOT/'sources/cairo-latin-700.woff2', 'font/woff2') +
            ') format("woff2");unicode-range:U+0000-00FF}')

BASE_CSS = FONT_CSS + '''
html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 38%,#16223d 0%,#0b1220 62%);font-family:Cairo,sans-serif;color:#fff;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:64px;direction:rtl;
 animation:fin .3s linear both,fout .3s linear @@FOUT@@s backwards}
@keyframes fin{from{opacity:0}to{opacity:1}}
@keyframes fout{from{opacity:1}to{opacity:0}}
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.7)}70%{opacity:1;transform:scale(1.06)}100%{opacity:1;transform:none}}
@keyframes grow{from{width:0}to{width:100%}}
.rose{color:#ff6b8b}.blue{color:#2e86eb}
'''


def voices(scenes):
    for s in scenes:
        wavp = WORK/f"{s['name']}.wav"
        subprocess.run([PIPER_PY, '-m', 'piper', '-m', PIPER_MODEL, '--length-scale', '0.9', '-f', str(wavp)], input=s['text'].encode(), check=True, capture_output=True)
        with wave.open(str(wavp)) as w:
            s['voice_len'] = w.getnframes()/w.getframerate()
        s['dur'] = round(max(s['min_dur'], s['vo']+s['voice_len']+0.45), 2)


def render_frames(scenes):
    cfg = []; n0 = 0
    for s in scenes:
        fout = (s['dur']-0.3)*SPEED if s.get('fadeout', True) else 999
        css = BASE_CSS.replace('@@FOUT@@', f'{fout:.2f}') + s['css']
        (WORK/f"{s['name']}.html").write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style><body>{s["html"]}</body>')
        n = round(s['dur']*FPS); cfg.append({'name': s['name'], 'n': n, 'start': n0}); n0 += n
    (WORK/'cfg.json').write_text(json.dumps(cfg))
    fr = WORK/'frames'; fr.mkdir(exist_ok=True)
    for f in fr.glob('*.jpg'): f.unlink()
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
    return np.interp(np.arange(int(len(x)*SR/sr))/SR, np.arange(len(x))/sr, x)


def env(n, a, r):
    e = np.ones(n); a = int(a*SR); r = int(r*SR)
    e[:a] = np.linspace(0, 1, a); e[-r:] = np.minimum(e[-r:], np.linspace(1, 0, r)); return e


def audio(scenes, total):
    N = int(total*SR); mix = np.zeros(N); music = np.zeros(N)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
    L = 3.85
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
        if n > 0 and s >= 0: mix[s:s+n] += sig[:n]*g

    def pop(at, f0=700, g=0.35):
        tt = np.arange(int(0.18*SR))/SR; add(np.sin(2*np.pi*(f0*np.exp(-tt*9))*tt)*np.exp(-tt*22), at, g)

    def ding(at, f0=0, g=0.4):
        tt = np.arange(int(1.6*SR))/SR
        add((np.sin(2*np.pi*1318.5*tt)+0.5*np.sin(2*np.pi*2637*tt)+0.25*np.sin(2*np.pi*3951*tt))*np.exp(-tt*3.2), at, g)

    def whoosh(at, f0=0, g=0.18):
        rng = np.random.default_rng(3); tt = np.arange(int(0.5*SR))/SR; nz = rng.standard_normal(len(tt))
        lp = np.convolve(nz, np.ones(60)/60, mode='same'); add(lp*np.sin(np.pi*tt/0.5)**2*6, at, g)
    kinds = {'pop': pop, 'ding': ding, 'whoosh': whoosh}
    off = 0.0
    for i, s in enumerate(scenes):
        for (t, kind, f0, g) in s.get('sfx', []): kinds[kind](off+t/SPEED, f0, g)
        if i > 0: whoosh(off-0.15)
        wavp = WORK/f"{s['name']}.wav"
        v = read_wav(wavp); v = v/max(np.abs(v).max(), 1e-6)*0.9
        st = int((off+s['vo'])*SR); n = min(len(v), N-st)
        duck = np.ones(N); duck[st:st+n] = 0.45; k = int(0.2*SR); duck = np.convolve(duck, np.ones(k)/k, mode='same')
        mix = mix - music*(1-duck); mix[st:st+n] += v[:n]
        off += s['dur']
    mix /= max(np.abs(mix).max(), 1e-6)/0.92
    out = WORK/'mix.wav'
    with wave.open(str(out), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    return out


def build(scenes, outp):
    voices(scenes)
    frames = render_frames(scenes)
    mix = audio(scenes, frames/FPS)
    pathlib.Path(outp).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(WORK/'frames/f%04d.jpg'), '-i', str(mix),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-shortest', str(outp)], check=True)
    print(outp, frames/FPS, [(s['name'], s['dur'], round(s['voice_len'], 2)) for s in scenes])
