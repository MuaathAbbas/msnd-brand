import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const R='/root/designer/logo10/',b64=f=>fs.readFileSync(f).toString('base64');
const im=(n,css)=>`<img src="data:image/svg+xml;base64,${b64(`${R}svg/${n}.svg`)}" style="${css}">`;
const font=[['arabic','U+0600-06FF,U+200C-200F'],['latin','U+0020-00FF']].map(([s,u])=>`@font-face{font-family:C;src:url(data:font/woff2;base64,${b64(`/root/designer/cairo-${s}-700.woff2`)});font-weight:700;unicode-range:${u}}`).join('');
const body=`<h2>الشعار بسماكة 135 مع الكتابة</h2>
<div class="c"><p>بخط المسند: م (الشعار المُدار) + س ن د</p>${im('ye-color','width:440px')}<div class="dark">${im('ye-dark','width:420px')}</div>
<p class="s">بلا الخط الرفيع</p>${im('ye-nostem-color','width:420px')}</div>
<div class="c"><p>باللاتيني</p>${im('en-color','width:440px')}<div class="dark">${im('en-dark','width:420px')}</div>
<div class="r">${im('en-color','width:200px')}${im('ye-color','width:200px')}</div></div>`;
const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:200},deviceScaleFactor:2});
await p.setContent(`<html dir="rtl"><style>${font}body{margin:0;padding:14px;background:#F4F6F8;color:#0B2D5B;font:700 22px C}h2{font-size:28px;margin:6px 4px 10px}.c{background:#fff;border-radius:18px;padding:14px 10px;margin-bottom:9px;text-align:center}.c p{margin:0 0 10px}.s{margin-top:14px!important;font-size:18px}.dark{background:#071c3a;border-radius:12px;padding:14px 8px;margin-top:12px}.r{display:flex;justify-content:space-around;align-items:center;direction:ltr;margin:14px 0 4px}</style>${body}</html>`);
await p.waitForTimeout(600);await p.screenshot({path:`${R}phone/2-lockup.png`,fullPage:true});await b.close();
