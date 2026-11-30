import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const R='/root/designer/msnd-brand/2-icons/';
const SRC={navy:R+'store/bag-white.svg',white:R+'store/bag-navy.svg',rose:R+'store-variants/4-white-bag-on-rose.svg',rosenavy:R+'store-variants/5-navy-bag-on-rose.svg'};
// profile picture: full-bleed square (platforms crop to a circle), bag scaled to stay inside the circle-safe zone
const prof=f=>{const s=fs.readFileSync(f,'utf8').replace('rx="230"','rx="0"');const i=s.indexOf('>')+1,j=s.lastIndexOf('</svg>');
 return s.slice(0,i)+`<g transform="translate(512 512) scale(.86) translate(-512 -512)">`+s.slice(i,j).replace(/<rect width="1024" height="1024" rx="0" fill="([^"]+)"\/>/,'')+`</g>`+s.slice(j);};
const bgOf=f=>fs.readFileSync(f,'utf8').match(/<rect width="1024" height="1024" rx="230" fill="([^"]+)"/)[1];
const out={};
for(const [k,f] of Object.entries(SRC)){const bg=bgOf(f);let s=prof(f);s=s.replace('<svg ','<svg ').replace('>',`><rect width="1024" height="1024" fill="${bg}"/>`);out[k]=s;fs.writeFileSync(`profile-${k}.svg`,s);}
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
for(const k of Object.keys(out)){await p.setContent(`<body style="margin:0"><div style="width:1080px;height:1080px">${out[k].replace('width="1024" height="1024"','width="1080" height="1080"')}</div></body>`);await p.waitForTimeout(200);await p.screenshot({path:`profile-${k}.png`});}
// cover 1500x500 : navy, wordmark (dark variant) centred
const w=fs.readFileSync('/root/designer/msnd-brand/3-store/msndStore-dark.svg','utf8').replace(/ width="[^"]*" height="[^"]*"/,' width="900" height="147"');
const cover=bg=>`<body style="margin:0"><div style="width:1500px;height:500px;background:${bg};display:flex;align-items:center;justify-content:center">${w}</div></body>`;
await p.setViewportSize({width:1500,height:500});await p.setContent(cover('#071c3a'));await p.waitForTimeout(200);await p.screenshot({path:'cover-navy.png'});
// contact sheet (phone-sized) with circle previews
const im=n=>`data:image/png;base64,${fs.readFileSync(n).toString('base64')}`;
const font=`@font-face{font-family:C;src:url(data:font/woff2;base64,${fs.readFileSync('/root/designer/cairo-arabic-700.woff2').toString('base64')});font-weight:700}`;
const L={navy:'أ  حقيبة بيضاء على كحلي',white:'ب  حقيبة كحلية على أبيض',rose:'ج  حقيبة بيضاء على توتي',rosenavy:'د  حقيبة كحلية على توتي'};
const cells=Object.keys(L).map(k=>`<div class="c"><div class="r"><img src="${im(`profile-${k}.png`)}" style="width:260px;border-radius:50%"><img src="${im(`profile-${k}.png`)}" style="width:70px;border-radius:50%"></div><p>${L[k]}</p></div>`).join('');
await p.setViewportSize({width:540,height:200});
await p.setContent(`<html dir="rtl"><style>${font}body{margin:0;padding:14px;background:#F4F6F8;color:#0B2D5B;font:700 22px C}h2{font-size:26px;margin:6px 4px 10px}.c{background:#fff;border-radius:18px;padding:12px;margin-bottom:9px;text-align:center}.r{display:flex;align-items:center;justify-content:space-around}p{margin:8px 0 0}</style><h2>صورة المتجر للشبكات الاجتماعية</h2>${cells}<div class="c"><img src="${im('cover-navy.png')}" style="width:100%;border-radius:8px"><p>غلاف 1500×500</p></div></html>`);
await p.waitForTimeout(500);await p.screenshot({path:'sheet.png',fullPage:true});await b.close();
