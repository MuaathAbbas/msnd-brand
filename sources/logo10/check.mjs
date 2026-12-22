import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';import path from 'path';
const R='/root/designer/msnd-brand/';const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);
const files=walk(R).filter(f=>f.endsWith('.svg')&&!f.includes('4-motion'));
const bg=f=>f.includes('/dark/')?'#071c3a':f.includes('/white/')?'#000':'#fff';
const cells=files.map(f=>`<div style="background:${bg(f)};border:1px solid #ccc;padding:6px;display:flex;flex-direction:column;align-items:center;justify-content:center"><img src="data:image/svg+xml;base64,${fs.readFileSync(f).toString('base64')}" style="max-width:150px;max-height:110px"><span style="font:9px sans-serif;color:#888">${f.replace(R,'')}</span></div>`).join('');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:200},deviceScaleFactor:2});
// A white canvas hides an accidental white outline. Check the actual alpha at
// the approved mark's native coordinates, including both sides of the weave.
async function checkTransparency(src) {
    const img = new Image();
    img.src = src;
    await img.decode();
    const canvas = document.createElement('canvas');
    canvas.width = img.naturalWidth;
    canvas.height = img.naturalHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0);
    const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
    const alpha = (x, y) => pixels[4 * ((y - 86) * canvas.width + x) + 3]; // viewBox starts at y=86
    for (const [x, y] of [[564,168], [244,500], [429,500], [885,500], [766,600], [730,687], [709,717]]) {
        if (alpha(x, y) !== 0) throw new Error(`Expected transparency at ${x},${y}`);
    }
    for (const [x, y] of [[336,500], [792,500], [920,485], [742,657]]) {
        if (alpha(x, y) !== 255) throw new Error(`Missing ink at ${x},${y}`);
    }
}
for (const variant of ['color', 'dark', 'black', 'white']) {
    const svg = fs.readFileSync(path.join(R, '1-logo', variant, 'mark.svg'));
    await p.evaluate(checkTransparency, 'data:image/svg+xml;base64,' + svg.toString('base64'));
}
await p.setContent(`<body style="margin:6px;display:grid;grid-template-columns:repeat(3,1fr);gap:4px">${cells}</body>`);
await p.waitForTimeout(500);await p.screenshot({path:'/root/designer/logo10/phone/12-package.png',fullPage:true});
// motion frames
const fr=async(n,times,w)=>{const s=fs.readFileSync(R+'4-motion/'+n,'utf8');await p.setContent(`<body style="margin:0;display:flex;gap:6px;flex-wrap:wrap;background:#ddd">${times.map(t=>`<div style="width:${w}px">${s.replace('<svg ','<svg style="width:100%;height:auto;display:block" ')}<p style="font:12px sans-serif;margin:2px">${t}s</p></div>`).join('')}</body>`);
 await p.evaluate(ts=>{document.querySelectorAll('body>div>svg').forEach((s,i)=>{s.pauseAnimations();s.setCurrentTime(ts[i])})},times);await p.waitForTimeout(300);};
await fr('loading.svg',[.2,.5,.9,1.4,1.7],100);await p.screenshot({path:'/tmp/f1.png',fullPage:true});
await fr('splash.svg',[.4,.8,1.3,1.8,2.5],100);await p.screenshot({path:'/tmp/f2.png',fullPage:true});
await b.close();
