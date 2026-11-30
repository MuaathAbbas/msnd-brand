import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const R='/root/designer/logo10/',b64=f=>fs.readFileSync(f).toString('base64');
const im=(n,css)=>`<img src="data:image/svg+xml;base64,${b64(`${R}svg/${n}.svg`)}" style="${css}">`;
const font=[['arabic','U+0600-06FF,U+200C-200F'],['latin','U+0020-00FF']].map(([s,u])=>`@font-face{font-family:C;src:url(data:font/woff2;base64,${b64(`/root/designer/cairo-${s}-700.woff2`)});font-weight:700;unicode-range:${u}}`).join('')
 +`@font-face{font-family:L;src:url(data:font/ttf;base64,${b64('/root/designer/fonts-dl/layla/LaylaThuluth/LaylaThuluth.ttf')})}@font-face{font-family:K;src:url(data:font/ttf;base64,${b64('/root/designer/fonts-dl/katibeh/Katibeh-Regular.ttf')})}`;
const O=[['أ  ثلث بالحركات','L','مُسْنَد','2.6px',118],['ب  ثلث ممدود بالحركات','L','مُسْـنَد','2.6px',118],['ج  ثلث عريض','K','مُسْنَد','0px',112]];
const lk=(f,t,st,sz,dark)=>`<div class="lk ${dark?'blk':''}">${im(dark?'white-mark':'black-mark','width:170px')}<span style="font-family:${f};font-size:${sz}px;-webkit-text-stroke:${st} ${dark?'#fff':'#000'};color:${dark?'#fff':'#000'};position:relative;top:${f=='K'?34:0}px">${t}</span></div>`;
const ar=O.map(([l,f,t,st,sz])=>`<div class="c"><p>${l}</p>${lk(f,t,st,sz,0)}${lk(f,t,st,sz,1)}</div>`).join('');
const wh=`<div class="c"><p>النسخة البيضاء</p><div class="blk pad">${im('white-en','width:400px')}</div><div class="blk pad">${im('white-ye','width:380px')}</div><div class="blk pad">${im('white-ye-nostem','width:360px')}</div><div class="blk pad r">${im('white-mark','width:200px')}${im('white-mark-rot','height:140px')}${im('white-mark','width:56px')}</div></div>`;
const body=`<h2>«مسند» بخط الثلث</h2>${ar}${wh}`;
const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:200},deviceScaleFactor:2});
await p.setContent(`<html dir="rtl"><style>${font}body{margin:0;padding:14px;background:#F4F6F8;color:#0B2D5B;font:700 22px C}h2{font-size:28px;margin:6px 4px 10px}.c{background:#fff;border-radius:18px;padding:14px 10px;margin-bottom:9px;text-align:center}.c p{margin:0 0 8px}.lk{display:flex;align-items:center;justify-content:center;gap:26px;padding:6px 10px 14px;border-radius:12px;line-height:1.5}.blk{background:#000;margin-top:8px}.pad{padding:16px 8px;border-radius:12px}.r{display:flex;justify-content:space-around;align-items:center;direction:ltr}</style>${body}</html>`);
await p.waitForTimeout(800);await p.screenshot({path:`${R}phone/11-thuluth.png`,fullPage:true});await b.close();
