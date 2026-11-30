import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const b64=f=>fs.readFileSync(f).toString('base64');
const av=(k)=>`data:image/png;base64,${b64(`profile-${k}.png`)}`;
const wm=fs.readFileSync('/root/designer/msnd-brand/3-store/msndStore-dark.svg','utf8');
const wml=fs.readFileSync('/root/designer/msnd-brand/3-store/msndStore.svg','utf8');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:500}});
const cover=async(name,w,h,bg,svg,lw,pad)=>{await p.setViewportSize({width:w,height:h});
 await p.setContent(`<body style="margin:0"><div style="width:${w}px;height:${h}px;background:${bg};display:flex;align-items:center;justify-content:center">${svg.replace(/ width="[^"]*" height="[^"]*"/,` width="${lw}" height="${lw*200/1226}"`)}</div></body>`);await p.waitForTimeout(150);await p.screenshot({path:name});};
await cover('cover-x-1500x500.png',1500,500,'#071c3a',wm,880);
await cover('cover-facebook-1702x630.png',1702,630,'#071c3a',wm,720);          // logo inside the central ~75% (mobile crops the sides)
await cover('cover-x-rose-1500x500.png',1500,500,'#d6264f',wm.replace(/#0B2D5B/g,'#ffffff'),880);
// exact-size avatars
for(const [n,s] of [['whatsapp-640',640],['telegram-512',512],['x-400',400],['facebook-320',320],['tiktok-200',200]]){
 await p.setViewportSize({width:s,height:s});await p.setContent(`<body style="margin:0"><img src="${av('rose')}" style="width:${s}px;height:${s}px;display:block"></body>`);await p.waitForTimeout(100);await p.screenshot({path:`avatar-${n}.png`});}
// sheet: avatar on each platform's typical surface + sizes
const font=`@font-face{font-family:C;src:url(data:font/woff2;base64,${b64('/root/designer/cairo-arabic-700.woff2')});font-weight:700}`;
const P=[['واتساب','#075E54','#fff','640×640'],['واتساب (الداكن)','#0b141a','#fff','640×640'],['فيسبوك','#ffffff','#0B2D5B','320×320 (يظهر دائرة)'],['إكس (تويتر)','#000000','#fff','400×400'],['تيليجرام','#2AABEE','#fff','512×512'],['تيك توك','#000000','#fff','200×200 أو أكثر'],['سناب شات','#FFFC00','#000','مربع كبير (1080)']];
const cells=P.map(([n,bg,fg,s])=>`<div class="c" style="background:${bg};color:${fg}"><img src="${av('rose')}" style="width:110px;border-radius:50%"><div>${n}<small>${s}</small></div></div>`).join('');
const ci=n=>`data:image/png;base64,${b64(n)}`;
await p.setViewportSize({width:540,height:200});
await p.setContent(`<html dir="rtl"><style>${font}body{margin:0;padding:14px;background:#F4F6F8;color:#0B2D5B;font:700 22px C}h2{font-size:26px;margin:6px 4px 10px}.c{display:flex;align-items:center;gap:18px;border-radius:16px;padding:12px 18px;margin-bottom:8px;border:1px solid #0001}small{display:block;font-size:15px;opacity:.8}.k{background:#fff;border-radius:16px;padding:10px;margin-top:10px;text-align:center}.k p{margin:6px 0 0;font-size:18px}</style><h2>الصورة الشخصية على خلفية كل منصة</h2>${cells}<div class="k"><img src="${ci('cover-x-1500x500.png')}" style="width:100%;border-radius:8px"><p>غلاف إكس: 1500×500</p></div><div class="k"><img src="${ci('cover-facebook-1702x630.png')}" style="width:100%;border-radius:8px"><p>غلاف فيسبوك: 1702×630 (ضعف 851×315)</p></div><div class="k"><img src="${ci('cover-x-rose-1500x500.png')}" style="width:100%;border-radius:8px"><p>غلاف توتي بديل (1500×500)</p></div></html>`);
await p.waitForTimeout(500);await p.screenshot({path:'platforms-sheet.png',fullPage:true});await b.close();
