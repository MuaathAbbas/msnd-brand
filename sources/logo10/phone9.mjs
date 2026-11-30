import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const R='/root/designer/logo10/',b64=f=>fs.readFileSync(f).toString('base64');
const im=(n,css)=>`<img src="data:image/svg+xml;base64,${b64(`${R}svg/${n}.svg`)}" style="${css}">`;
const font=[['arabic','U+0600-06FF,U+200C-200F'],['latin','U+0020-00FF']].map(([s,u])=>`@font-face{font-family:C;src:url(data:font/woff2;base64,${b64(`/root/designer/cairo-${s}-700.woff2`)});font-weight:700;unicode-range:${u}}`).join('');
const card=(l,x)=>`<div class="c"><p>${l}</p>${x}</div>`;
const body=`<h2>الشعار باللون الأسود</h2>`+
 card('بالعربي',im('black-ar','width:420px'))+
 card('بالإنجليزي',im('black-en','width:440px'))+
 card('بخط المسند',im('black-ye','width:420px')+'<div style="height:18px"></div>'+im('black-ye-nostem','width:400px'))+
 card('عربي وإنجليزي معاً',im('black-stack','width:300px'))+
 card('الرمز وحده',`<div class="r">${im('black-mark','width:220px')}${im('black-mark-rot','height:150px')}${im('black-mark','width:60px')}</div>`);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:200},deviceScaleFactor:2});
await p.setContent(`<html dir="rtl"><style>${font}body{margin:0;padding:14px;background:#F4F6F8;color:#0B2D5B;font:700 22px C}h2{font-size:28px;margin:6px 4px 10px}.c{background:#fff;border-radius:18px;padding:16px 10px;margin-bottom:9px;text-align:center}.c p{margin:0 0 12px}.r{display:flex;justify-content:space-around;align-items:center;direction:ltr}</style>${body}</html>`);
await p.waitForTimeout(600);await p.screenshot({path:`${R}phone/9-black.png`,fullPage:true});await b.close();
