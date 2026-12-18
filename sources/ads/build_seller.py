"""Seller ad (dark): easy sign-up, import products from Excel or Telegram, then all msnd modules.
Output: msnd-brand/5-ads/msndApp-seller-dark.mp4   (env: see adlib.py)
"""
from adlib import *

def img(p, mime='image/svg+xml'):
    return b64(p, mime)

# ---- scene 1: easy sign-up ----
s1_html = '''
<div class="stage"><div class="card">
  <div class="ttl">إنشاء حساب</div>
  <div class="f"><i style="animation-delay:.4s"></i></div>
  <div class="f"><i style="animation-delay:.95s"></i></div>
  <div class="f"><i style="animation-delay:1.5s"></i></div>
  <div class="go">إنشاء حساب</div>
</div>
  <div class="ok"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#ff6b8b"/><path d="M28 52l16 16 30-34" fill="none" stroke="#3a0714" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
</div>
<div class="t">تم فتح <span class="rose">حسابك</span></div>'''
s1_css = '''
.stage{position:relative}.card{animation:dim .4s ease 2.3s both;width:780px;background:#111a2e;border:2px solid #22304d;border-radius:36px;padding:56px 56px 64px;display:flex;flex-direction:column;gap:34px;box-sizing:border-box}
.ttl{font-size:72px;font-weight:700}
.f{height:96px;border-radius:20px;background:#0b1220;border:2px solid #22304d;padding:0 28px;display:flex;align-items:center;box-sizing:border-box}
.f i{display:block;height:22px;border-radius:11px;background:#5b6b8c;width:0;animation:grow .5s ease-out both;max-width:100%}
.f:nth-of-type(2) i{max-width:72%}.f:nth-of-type(3) i{max-width:60%}.f:nth-of-type(4) i{max-width:80%}
.go{margin-top:12px;background:#ff6b8b;color:#3a0714;font-size:60px;font-weight:700;text-align:center;border-radius:26px;padding:26px 0;animation:press .4s ease-in-out 2.0s both}
@keyframes press{0%{transform:none}50%{transform:scale(.94)}100%{transform:none}}
.ok{position:absolute;left:50%;top:50%;width:230px;height:230px;margin:-115px 0 0 -115px;animation:pop .5s cubic-bezier(.2,1.2,.4,1) 2.3s both}
@keyframes dim{to{opacity:.12}}
.t{font-size:92px;font-weight:700;animation:up .6s cubic-bezier(.2,.9,.3,1) 2.7s both}
'''

# ---- scene 2: import from Excel or Telegram ----
xl = ('<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#1f9d55"/>'
      '<rect x="24" y="30" width="72" height="60" rx="6" fill="#fff"/><path d="M24 50h72M24 70h72M48 30v60M72 30v60" stroke="#1f9d55" stroke-width="5"/></svg>')
tg = ('<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#2a9fe0"/>'
      '<path d="M28 58l62-24-12 54-20-14-10 12-2-17 30-26-38 22z" fill="#fff"/></svg>')
bag = img(ICONS/'store/bag-white.svg')
cards = ''.join(f'<div class="pc" style="animation-delay:{d}s"><b style="background:{c}"></b><u></u><u class="s"></u></div>'
                for d, c in ((2.0, '#ff6b8b'), (2.3, '#2e86eb'), (2.6, '#ffc94d')))
s2_html = f'''
<div class="src"><div class="tile" style="animation-delay:.3s">{xl}<span>Excel</span></div>
<div class="tile" style="animation-delay:.7s">{tg}<span dir="ltr">Telegram</span></div></div>
<svg class="ar" viewBox="0 0 100 160"><path d="M50 10v120M20 100l30 40 30-40" fill="none" stroke="#ff6b8b" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
<img class="bag" src="{bag}">
<div class="pcs">{cards}</div>
<div class="t">انقل منتجاتك <span class="rose">بسهولة</span></div>'''
s2_css = '''
.src{display:flex;gap:70px}
.tile{display:flex;flex-direction:column;align-items:center;gap:18px;animation:pop .5s cubic-bezier(.2,1.2,.4,1) both}
.tile svg{width:230px;height:230px}.tile span{font-size:60px;font-weight:700}
.ar{width:70px;height:112px;animation:up .5s ease-out 1.1s both;margin:-20px 0}
.bag{width:260px;height:260px;animation:pop .5s cubic-bezier(.2,1.2,.4,1) 1.4s both}
.pcs{display:flex;gap:36px;margin-top:-20px}
.pc{width:200px;height:230px;background:#fff;border-radius:24px;padding:22px;box-sizing:border-box;display:flex;flex-direction:column;gap:16px;animation:pop .45s cubic-bezier(.2,1.2,.4,1) both}
.pc b{display:block;height:90px;border-radius:14px}.pc u{display:block;height:16px;border-radius:8px;background:#c9d2e3}.pc u.s{width:55%}
.t{font-size:88px;font-weight:700;animation:up .6s cubic-bezier(.2,.9,.3,1) 3.0s both}
'''

# ---- scene 3: all the modules ----
words = ['المتجر', 'المحاسبة', 'الموارد البشرية', 'التوصيل', 'المدفوعات']
chips = ''.join(f'<div class="ch" style="animation-delay:{0.3+k*1.0:.2f}s"><svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="#ff6b8b"/><path d="M11 21l7 7 12-14" fill="none" stroke="#3a0714" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>{w}</div>'
                for k, w in enumerate(words))
s3_html = f'<div class="h">وكل ما يحتاجه عملك</div><div class="chs">{chips}</div>'
s3_css = '''
.h{font-size:76px;font-weight:700;color:#93a1bd;animation:up .5s ease-out .1s both}
.chs{display:flex;flex-direction:column;gap:34px;align-items:flex-start;width:760px}
.ch{display:flex;align-items:center;gap:30px;white-space:nowrap;font-size:84px;font-weight:700;animation:pop .5s cubic-bezier(.2,1.2,.4,1) both}
.ch svg{width:92px;height:92px;flex:none}
'''

# ---- scene 4: brand + CTA ----
mark = (ANIM/'msndMark-draw-dark.svg').read_text()
s4_html = f'<div class="mk">{mark}</div><div class="wm" dir="ltr">msnd<span class="blue">App</span></div><div class="ar2">مُسْنَد</div><div class="btn">ابدأ الآن</div>'
s4_css = '''
.mk svg{width:860px;height:auto;display:block}
.wm{font-size:150px;font-weight:700;line-height:1;animation:up .6s cubic-bezier(.2,.9,.3,1) 2.7s both}
.ar2{font-size:96px;font-weight:700;color:#93a1bd;margin-top:-30px;animation:up .6s cubic-bezier(.2,.9,.3,1) 3.1s both}
.btn{background:#ff6b8b;color:#3a0714;font-size:68px;font-weight:700;padding:30px 110px;border-radius:999px;animation:pop .5s cubic-bezier(.2,1.2,.4,1) 3.6s both}
'''

SCENES = [
    dict(name='a1', html=s1_html, css=s1_css, vo=0.5, min_dur=3.4,
         text='التَّسْجِيلُ فِي مُسْنَد سَهْل. افْتَحْ حِسَابَكَ الْآن.',
         sfx=[(0.4, 'pop', 520, .2), (0.95, 'pop', 560, .2), (1.5, 'pop', 600, .2), (2.0, 'pop', 300, .4), (2.3, 'ding', 0, .35), (2.7, 'pop', 900, .2)]),
    dict(name='a2', html=s2_html, css=s2_css, vo=0.4, min_dur=4.0,
         text='وَانْقُلْ مُنْتَجَاتِكَ مِنْ إِكْسِل أَوْ تَلِيجْرَام.',
         sfx=[(0.3, 'pop', 760, .3), (0.7, 'pop', 820, .3), (1.4, 'pop', 400, .3), (2.0, 'pop', 700, .25), (2.3, 'pop', 740, .25), (2.6, 'pop', 780, .25), (3.0, 'pop', 900, .2)]),
    dict(name='a3', html=s3_html, css=s3_css, vo=0.35, min_dur=4.6,
         text='الْمَتْجَر، وَالْمُحَاسَبَة، وَالْمَوَارِد، وَالتَّوْصِيل، وَالدَّفْع.',
         sfx=[(0.3+k*1.0, 'pop', 700+40*k, .3) for k in range(5)]),
    dict(name='a4', html=s4_html, css=s4_css, vo=0.9, min_dur=4.4, fadeout=False,
         text='مُسْنَد. كُلُّ أَعْمَالِكَ فِي مَكَانٍ وَاحِد.',
         sfx=[(2.35, 'ding', 0, .4), (2.7, 'pop', 800, .25), (3.1, 'pop', 750, .2), (3.6, 'pop', 700, .35)]),
]

if __name__ == '__main__':
    build(SCENES, ROOT/'msnd-brand/5-ads/msndApp-seller-dark.mp4')
