/* Two sparks trace the actual outer and inner contours from edge-motion.cjs.
 * The cyan spark crosses the hidden part of the weave without drawing a bridge.
 * Only after the loops close does the original artwork fill in from both edges.
 * Run node trace.cjs <brand folder> [output folder]. No browser JS needed. */
const fs=require('node:fs'),path=require('node:path');
const {source,stage,flows,measure}=require('./edge-motion.cjs');
const round=(v,n=3)=>Number(v.toFixed(n));
const lerp=(a,b,u)=>a+(b-a)*u;
const mix=(p,q,u)=>p.map((v,i)=>lerp(v,q[i],u));
const clamp=x=>Math.min(1,Math.max(0,x));
const smooth=x=>clamp(x)**2*(3-2*clamp(x));
const ramp=(t,a,b)=>smooth((t-a)/(b-a));
const xy=p=>p.map(x=>round(x,2)).join(' ');
function line(t,keys){
 if(t<=keys[0][0])return keys[0][1];
 for(let i=1;i<keys.length;i++){
  const [a,v]=keys[i-1],[b,w]=keys[i];
  if(t<=b)return lerp(v,w,(t-a)/(b-a));
 }
 return keys.at(-1)[1];
}
function rotate(d,point){
 const i=d.indexOf('L'+point);if(i<0)throw Error('Missing start point '+point);
 return 'M'+d.slice(i+1,-1)+d.slice(d.indexOf('L'),i)+'Z';
}
function route(id,d){
 const {length:L,samples}=measure(d);
 const locate=s=>{
  if(s<=0)return samples[0].slice(1);
  if(s>=L)return samples.at(-1).slice(1);
  let a=0,b=samples.length-1;
  while(b>a+1){const i=(a+b)>>1;if(samples[i][0]<s)a=i;else b=i}
  const [s0,...p]=samples[a],[s1,...q]=samples[b];return mix(p,q,(s-s0)/(s1-s0));
 };
 return {id,d,L,locate};
}
const front=route('blue',rotate(flows[0].d,'79.8 800'));
const back=route('teal',rotate(flows[1].d,'1566.7 800'));
const tip=flows[2].d.slice(1,-1).replace('L662.53 791.56L658.43 788.6','L662.53 791.56L654.5 799L658.43 788.6').split('L').reverse();
const nib=route('nib','M'+tip.join('L')+'Z');
const rims=[front,back,nib];
const toCross=measure(back.d.split('L915.88 530.1')[0]).length;
const toInside=measure(back.d.split('L1024.78 367.57')[0]).length;
const exit=back.locate(toCross),nibStart=nib.locate(0);
const duration=8.2,once=8,F=50;
const time={start:.24,cross:2.08,pen:2.30,leave:3.14,rejoin:3.36,inside:3.58,end:5.16};
const {start,cross,pen,leave,rejoin,inside,end}=time;
// Symmetric travel to the crowns, then the blue ribbon takes the shorter route.
function run(t,span,easeTime){
 const v=clamp(t/span)*span;
 return (v<easeTime?v*v/(2*easeTime):v-easeTime*.5)/(span-easeTime*.5);
}
function distance(t,frontSide){
 const total=frontSide?front.L:back.L;
 if(t<=cross)return toCross*run(t-start,cross-start,.24);
 if(t>=inside)return total-(back.L-toInside)*run(end-t,end-inside,.24);
 if(frontSide)return lerp(toCross,total-(back.L-toInside),(t-cross)/(inside-cross));
 return lerp(toCross,toInside,clamp((t-rejoin)/(inside-rejoin)));
}
function state(t,loop=true){
 const a=distance(t,true),b=distance(t,false),n=nib.L*clamp((t-pen)/(leave-pen));
 const transit=t>=cross&&t<=rejoin;
 let right=back.locate(b),emission=1;
 if(transit){
  if(t<pen||t>leave){
   const u=t<pen?(t-cross)/(pen-cross):(rejoin-t)/(rejoin-leave);
   right=mix(exit,nibStart,u);emission=.26+.74*Math.abs(2*u-1)**1.5;
  }else right=nib.locate(n);
 }
 const written=[a,b,n];
 const light=ramp(t,.07,.29)*(1-ramp(t,end+.016,end+.34));
 const outline=ramp(t,start,start+.038)*(1-ramp(t,5.48,6.12));
 const fillWidth=184*ramp(t,5.31,6.13);
 return {
  t,written,trail:[a,b,n],pos:[front.locate(a),right],intensity:[light,light*emission],
  outline,fillWidth,finish:loop?1-ramp(t,7.53,8.11):1,
  lines:[1,1,ramp(t,pen,pen+.035)],
  tails:[light,light*(1-ramp(t,cross,cross+.16)+ramp(t,rejoin,rejoin+.11)),light*ramp(t,pen,pen+.04)*(1-ramp(t,leave,leave+.16))]
 };
}
const modes={
 night:{name:'Msnd-Trace',width:1600,height:900,viewBox:'-233 -105 2112 1188',dark:true,stage:true},
 light:{name:'Msnd-Trace-Light',width:1600,height:800,viewBox:'-17 68 1680 840',dark:false,stage:false},
 dark:{name:'Msnd-Trace-Dark',width:1600,height:800,viewBox:'-17 68 1680 840',dark:true,stage:false}
};
const tones=(blue,dark)=>blue?
 (dark?['#237CFF','#2199FF','#4BC5FF','#96E9FF','#F9FFFF']:['#0A4BAE','#0C69D5','#039CEB','#2CC8FF','#E4FCFF']):
 (dark?['#00C8D6','#03EDFF','#40F8FF','#A0FFFE','#FAFFFF']:['#008C9E','#009DAE','#00BAC8','#21E4F6','#EEFFFF']);
const bloom=[[0,1],[.09,.96],[.15,.72],[.29,.37],[.5,.15],[.75,.043],[1,0]];
function strokes(i,mode){
 const colors=tones(i===0,mode.dark),k=i===2?.66:1;
 return [
  [0,24,.115,0],[0,11,.20,0],[0,6.5,.94,0],
  [302,11,.20,1],[236,10,.4,1],[188,23,.115,1],
  [158,8,.74,2],[97,9,.83,3],[56,6.3,1,4],[22,4,1,4]
 ].map(([len,width,alpha,j])=>({len:len*k,width:round(width*k),alpha,color:colors[j]}));
}
module.exports={state,rims,front,back,nib,modes,strokes,tones,bloom,stage,duration,once,F,time,source};

// Keep straight runs linear, retaining extra samples only on curves and fades.
function keyframes(samples,extract,tolerance){
 const data=samples.map(s=>[s.t,[extract(s)].flat()]);
 const keys=[data[0]];
 function between(a,b){
  const [ta,va]=data[a],[tb,vb]=data[b];
  let err=tolerance,cut=0;
  for(let i=a+1;i<b;i++){
   const [ti,vi]=data[i],u=(ti-ta)/(tb-ta);
   const d=Math.max(...vi.map((x,k)=>Math.abs(x-lerp(va[k],vb[k],u))));
   if(d>err){err=d;cut=i}
  }
  if(cut){between(a,cut);between(cut,b)}
  else keys.push(data[b]);
 }
 between(0,data.length-1);
 return keys;
}
function compile(root,mode,loop){
 const seconds=loop?duration:once,count=Math.round(seconds*F);
 const samples=Array.from({length:count+1},(_,i)=>state(i/F,loop));
 const timing='dur="'+seconds+'s" '+(loop?'repeatCount="indefinite"':'repeatCount="1" fill="freeze"');
 function anim(name,fn,eps=.001){
  const move=name==='transform',k=keyframes(samples,fn,eps);
  if(k.length===2&&k[0][1].join()===k[1][1].join())return '';
  const tag=move?'animateTransform type="translate"':'animate';
  const times=k.map(([t])=>round(t/seconds,7)).join(';');
  const values=k.map(([,v])=>move?xy(v):round(v[0],4)).join(';');
  return '<'+tag+' attributeName="'+name+'" '+timing+' calcMode="linear" keyTimes="'+times+'" values="'+values+'"/>';
 }
 const out=[];
 out.push('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-labelledby="name summary" viewBox="'+mode.viewBox+'" width="'+mode.width+'" height="'+mode.height+'">');
 out.push('<title id="name">مسند — رسم الحواف بنقطتين مضيئتين</title>');
 out.push('<desc id="summary">ترسم نقطة زرقاء ونقطة فيروزية حدود القوسين وسنّ القلم، ثم يكتمل اللون من الحواف إلى الداخل.</desc>');
 out.push('<style>@media(prefers-reduced-motion:reduce){.msnd-ink{mask:none!important;opacity:1!important}.msnd-beams,.msnd-edges{display:none!important}}</style>');
 if(mode.stage)out.push(stage);
 out.push('<defs>');
 for(const r of rims)out.push('<path id="edge-'+r.id+'" d="'+r.d+'"/>');
 for(let i=0;i<2;i++){
  const c=tones(i===0,mode.dark),glow=[4,3,2,1,1,0,0];
  out.push('<radialGradient id="spark-'+i+'">'+bloom.map(([r,a],j)=>'<stop offset="'+r+'" stop-color="'+c[glow[j]]+'" stop-opacity="'+a+'"/>').join('')+'</radialGradient>');
 }
 out.push('<mask id="from-edges" maskUnits="userSpaceOnUse" x="-60" y="35" width="1770" height="900">');
 out.push('<g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round" stroke-width="0">'+anim('stroke-width',s=>s.fillWidth,.04));
 for(const r of rims)out.push('<use xlink:href="#edge-'+r.id+'"/>');
 out.push('</g></mask></defs>');
 out.push('<g class="msnd-ink" mask="url(#from-edges)" opacity="1">'+anim('opacity',s=>s.finish));
 out.push(source(root,mode),'</g>');
 out.push('<g class="msnd-edges" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0">'+anim('opacity',s=>s.outline));
 for(const [i,r] of rims.entries()){
  out.push('<g opacity="'+samples[0].lines[i]+'">'+anim('opacity',s=>s.lines[i]));
  for(const [j,a] of strokes(i,mode).entries()){
   if(j===3)out.push('<g opacity="0">'+anim('opacity',s=>s.tails[i]));
   const len=a.len||r.L+2;
   out.push('<use xlink:href="#edge-'+r.id+'" stroke="'+a.color+'" stroke-width="'+a.width+'" opacity="'+a.alpha+
    '" stroke-dasharray="'+round(len)+' '+round(r.L+8)+'" stroke-dashoffset="'+round(len)+'">'+anim('stroke-dashoffset',s=>len-s.written[i],.012)+'</use>');
  }
  out.push('</g></g>');
 }
 out.push('</g><g class="msnd-beams">');
 for(let i=0;i<2;i++){
  const c=tones(i===0,mode.dark);
  out.push('<g id="point-'+i+'" transform="translate('+xy(samples[0].pos[i])+')" opacity="0">');
  out.push(anim('opacity',s=>s.intensity[i]),anim('transform',s=>s.pos[i],.08));
  out.push('<circle r="103" fill="url(#spark-'+i+')"/><circle r="15" fill="'+c[3]+'" opacity=".48"/><circle r="9.8" fill="#ffffff"/></g>');
 }
 out.push('</g></svg>');
 return out.join('\n')+'\n';
}
module.exports.compile=compile;
if(require.main===module){
 const [root,output]=process.argv.slice(2);
 if(!root)throw Error('Usage: node trace.cjs <brand folder> [output folder]');
 const out=output||path.join(root,'4-motion/two-points');
 fs.mkdirSync(out,{recursive:true});
 for(const mode of Object.values(modes)){
  for(const loop of [true,false]){
   fs.writeFileSync(path.join(out,mode.name+(loop?'-Loop':'')+'.svg'),compile(root,mode,loop));
  }
 }
}
