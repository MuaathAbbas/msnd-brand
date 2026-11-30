// Shape «مُسْنَد» with Chromium (full OpenType shaping in Layla Thuluth), measure ink bounds, print to PDF for outlining.
import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const b64=f=>fs.readFileSync(f).toString('base64');
const font=`@font-face{font-family:L;src:url(data:font/ttf;base64,${b64('/root/designer/fonts-dl/layla/LaylaThuluth/LaylaThuluth.ttf')})}`;
const T='مُسْنَد',S=400,X=900,Y=600;   // text-anchor end at X (RTL start), baseline Y, in px
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:900}});
await p.setContent(`<html><style>${font}body{margin:0}@page{size:1000px 900px;margin:0}</style><body><svg xmlns="http://www.w3.org/2000/svg" width="1000" height="900"><text x="${X}" y="${Y}" font-family="L" font-size="${S}" direction="rtl" text-anchor="start" fill="#000">${T}</text></svg><canvas id="c" width="10" height="10"></canvas></body></html>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const m=await p.evaluate(([T,S])=>{const c=document.getElementById('c').getContext('2d');c.font=`${S}px L`;c.direction='rtl';c.textAlign='start';const r=c.measureText(T);return {l:r.actualBoundingBoxLeft,r:r.actualBoundingBoxRight,a:r.actualBoundingBoxAscent,d:r.actualBoundingBoxDescent}},[T,S]);
const bb=await p.evaluate(()=>{const r=document.querySelector('text').getBBox();return {x:r.x,y:r.y,w:r.width,h:r.height}});
fs.writeFileSync('/root/designer/logo10/tl/metrics.json',JSON.stringify({X,Y,S,m,bb}));
await p.pdf({path:'/root/designer/logo10/tl/word.pdf',width:'1000px',height:'900px',printBackground:false});
await p.screenshot({path:'/root/designer/logo10/tl/word.png'});await b.close();console.log(JSON.stringify({m,bb}));
