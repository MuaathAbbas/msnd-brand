import { chromium } from '../pw/node_modules/playwright/index.mjs';
import fs from 'fs';
const R='/root/designer/msnd-brand/4-motion/';
const b=await chromium.launch(),p=await b.newPage({viewport:{width:300,height:540}});
for (const [n,ts] of [['loading.svg',[.3,.6,1.2,1.65]],['splash.svg',[.5,.9,1.4,2.4]]]){
 const s=fs.readFileSync(R+n,'utf8');let i=0;
 for(const t of ts){await p.setContent(`<body style="margin:0;background:#ddd">${s.replace('<svg ','<svg style="width:300px;height:auto;display:block" ')}</body>`);
  await p.evaluate(t=>{const s=document.querySelector('svg');s.pauseAnimations();s.setCurrentTime(t)},t);await p.waitForTimeout(150);
  await p.screenshot({path:`/tmp/m-${n}-${i++}.png`});}
}
await b.close();
