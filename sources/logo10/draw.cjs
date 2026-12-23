/* One light draws the two original MSND ribbons. No outline at rest.
   Build the self-contained SMIL files with node draw.cjs <brand package> [output dir]. */
const fs=require('node:fs'),path=require('node:path');
const T=7.2,F=30;
const phase={a0:.6,a1:2.6,b0:3.3,b1:5.3};
const modes={
 night:{name:'Msnd-Draw',viewBox:'-233 -105 2112 1188',width:1600,height:900,dark:true,stage:true},
 dark:{name:'Msnd-Draw-Dark',viewBox:'-145 -55 1936 1089',width:1600,height:900,dark:true,stage:false},
 light:{name:'Msnd-Draw-Light',viewBox:'-145 -55 1936 1089',width:1600,height:900,dark:false,stage:false}
};
const stage='<defs><radialGradient id="stage" gradientUnits="userSpaceOnUse" cx="868" cy="452" r="1150"><stop stop-color="#102c58"/><stop offset=".58" stop-color="#081b3a"/><stop offset="1" stop-color="#040d20"/></radialGradient></defs><rect x="-233" y="-105" width="2112" height="1188" fill="url(#stage)"/>';
const rounded=(x,n=1)=>Number(x.toFixed(n));
const clamp=n=>Math.min(1,Math.max(0,n)), mix=(a,b,u)=>a+(b-a)*u;
const lerp=(a,b,u)=>[mix(a[0],b[0],u),mix(a[1],b[1],u)];
const ease=(t,bias)=>{const u=clamp(t);return mix(u,u*u*(3-2*u),bias)};
const series=(list,t)=>{
 if(t<=list[0][0])return list[0][1];
 for(let i=1;i<list.length;i++)if(t<=list[i][0]){
  const [a,v]=list[i-1],[b,w]=list[i];return mix(v,w,(t-a)/(b-a));
 }
 return list.at(-1)[1];
};
function bezier(points,t){
 let pts=points;
 while(pts.length>1)pts=pts.slice(1).map((b,i)=>lerp(pts[i],b,t));
 return pts[0];
}
// Coordinates sampled by distance, keeping the spark's speed steady around the crests.
function track(origin,...pieces){
 let last=origin,len=0; const table=[[0,origin]];
 for(const controls of pieces){
  const pts=[last,...controls],n=controls.length===1?1:256;
  for(let i=1;i<=n;i++){
   let point=bezier(pts,i/n);
   len+=Math.hypot(point[0]-last[0],point[1]-last[1]);
   table.push([len,point]);last=point;
  }
 }
 function at(s){
  let l=0,h=table.length-1;
  while(h>l+1){const m=(l+h)>>1;if(table[m][0]<=s)l=m;else h=m}
  const [s0,p0]=table[l],[s1,p1]=table[h];
  return lerp(p0,p1,(s-s0)/(s1-s0));
 }
 return {at,len};
}
const entry=track([-113,871],[[-58,868],[-37,795],[65,794]]);
const blue=track([65,794],[[118,793],[151,776],[195.28,710]],[[449.9,330]],[[563.8,160],[677.7,330]],[[932.32,710]],[[976.6,776],[1009.6,793],[1063,794]]);
const sweep=track([1063,794],[[1175,801],[1048,934],[855,934]],[[717,934],[598,888],[654.5,799]]);
const cyan=track([654.5,799],[[968.7,330]],[[1082.648,160],[1196.5,330]],[[1451.15,710]],[[1495.4,776],[1528.45,793],[1581.5,794]]);
function travelled(t,start,end,line){
 const p=(t-start)/(end-start);
 if(p<0)return -Math.min(400,-p*line.len);
 if(p>1)return line.len+Math.min(400,p*line.len*1.52);
 return line.len*ease(p,.39);
}
function head(t){
 const {a0,a1,b0,b1}=phase;
 if(t<a0)return entry.at(entry.len*ease((t-.1)/.5,.15));
 if(t<a1)return blue.at(travelled(t,a0,a1,blue));
 if(t<b0)return sweep.at(sweep.len*ease((t-a1)/(b0-a1),.45));
 if(t<b1)return cyan.at(travelled(t,b0,b1,cyan));
 return cyan.at(cyan.len);
}
const xy=(p)=>p.map(x=>rounded(x)).join(' ');
function offset(line,s,dist){
 const a=line.at(s-1),b=line.at(s+1),p=line.at(s),dx=b[0]-a[0],dy=b[1]-a[1],k=dist/Math.hypot(dx,dy);
 return [p[0]-dy*k,p[1]+dx*k];
}
// A curved writing edge narrows towards the light. The path only reveals the
// existing artwork. All over-under gaps, original shading and slit remain intact.
function reveal(line,s){
 const p=line.at(s),e=(d,w)=>offset(line,s-d,w);
 const lo=e(103,98),hi=e(103,-98);
 return 'M-700 -800L'+rounded(hi[0])+' -800L'+xy(hi)+
   'C'+xy(e(58,-84))+' '+xy(e(6,-32))+' '+xy(p)+
   'C'+xy(e(6,32))+' '+xy(e(58,84))+' '+xy(lo)+
   'L'+rounded(lo[0])+' 1800H-700Z';
}
const lightLevels=[[0,0],[.10,0],[.24,.8],[.44,.95],[.6,1],[2.6,1],[2.77,.76],[2.96,.68],[3.3,1],[3.615,1],[3.77,.5],[3.865,.82],[3.96,1],[5.3,1],[5.39,.94],[5.53,.29],[5.68,0],[T,0]];
const opacity=[[0,1],[6.68,1],[6.8,.93],[7.04,.12],[7.13,0],[T,0]];
const sizeLevels=[[0,.18],[.12,.25],[.38,.95],[.6,1],[2.6,1],[2.88,.75],[3.3,1],[3.77,.71],[3.96,1],[5.3,1],[5.38,1.22],[5.52,.68],[5.68,.06],[T,.06]];
function trace(t,seconds){
 const pts=Array.from({length:10},(_,i)=>xy(head(t-seconds*i/9)));
 return 'M'+pts.join('L');
}
const tail=[[.157,18,.052],[.117,12,.12],[.088,8,.23],[.062,6,.47],[.034,4,.78]];
const stops=[[0,1],[.073,.99],[.108,.89],[.17,.66],[.255,.42],[.4,.22],[.56,.116],[.78,.036],[1,0]];
function frame(t,repeat=true){
 const {a0,a1,b0,b1}=phase;
 const s=travelled(t,a0,a1,blue),r=travelled(t,b0,b1,cyan);
 return {t,a:reveal(blue,s),b:reveal(cyan,r),head:head(t),tail:tail.map(e=>trace(t,e[0])),brightness:series(lightLevels,t),size:series(sizeLevels,t),opacity:repeat?series(opacity,t):1};
}
function parts(root,mode){
 const src=fs.readFileSync(path.join(root,'1-logo',mode.dark?'dark':'color','mark.svg'),'utf8');
 const defs=src.slice(src.indexOf('<defs>'),src.lastIndexOf('</defs>')+7);
 const body=src.slice(src.lastIndexOf('</defs>')+7,src.lastIndexOf('</svg>')).trim();
 const cut=body.lastIndexOf('<path ',body.indexOf('stroke="url(#gA)"'));
 if(cut<0||!body.startsWith('<g clip-path="url(#base)">')||!body.includes('url(#weave)'))throw Error('Unexpected mark layers');
 return {defs,orig:body,a:'<g clip-path="url(#base)">'+body.slice(cut),b:body.slice(0,cut)+'</g>'};
}
module.exports={T,F,phase,modes,stage,rounded,head,tail,stops,parts,frame,xy,blue,cyan,lightLevels,sizeLevels,opacity};
function compile(root,mode,repeat){
 const p=parts(root,mode),duration=repeat?T:7;
 const samples=Array.from({length:Math.round(duration*F)+1},(_,i)=>frame(i/F,repeat));
 const timing='dur="'+duration+'s" '+(repeat?'repeatCount="indefinite"':'repeatCount="1" fill="freeze"');
 // Retain endpoints of holds so timing stays identical while nothing moves.
 function anim(attr,get,type){
  const values=samples.map(get);
  const frames=samples.filter((f,i)=>i===0||i===samples.length-1||values[i-1]!==values[i]||values[i+1]!==values[i]);
  if(frames.length===2&&values[0]===values.at(-1))return '';
  const tag=type?'animateTransform type="'+type+'"':'animate';
  return '<'+tag+' attributeName="'+attr+'" '+timing+' calcMode="linear" keyTimes="'+frames.map(f=>rounded(f.t/duration,6)).join(';')+'" values="'+frames.map(get).join(';')+'"/>';
 }
 const markup=[];
 const start=samples[0];
 markup.push('<svg xmlns="http://www.w3.org/2000/svg" width="'+mode.width+'" height="'+mode.height+'" viewBox="'+mode.viewBox+'" role="img" aria-labelledby="name summary">');
 markup.push('<title id="name">مسند — كتابة الشعار بالضوء</title>');
 markup.push('<desc id="summary">ترسم نقطة مضيئة القوس الأزرق، ثم تنتقل إلى سنّ القلم وتكمل القوس الفيروزي.</desc>');
 markup.push('<style>@media(prefers-reduced-motion:reduce){.msnd-ink{clip-path:none!important}.msnd-draw{opacity:1!important}.msnd-point{display:none!important}}</style>');
 if(mode.stage)markup.push(stage);
 markup.push(p.defs,'<defs>');
 for(const key of ['a','b'])markup.push('<clipPath id="paint-'+key+'" clipPathUnits="userSpaceOnUse"><path d="'+start[key]+'">'+anim('d',f=>f[key])+'</path></clipPath>');
 const halo=mode.dark?['#ffffff','#ffffff','#bdf8ff','#5feafd','#29caff','#12a8ff','#0090f6','#007efa','#0076ff']:['#ffffff','#ffffff','#9ef9ff','#42daff','#079ef5','#0075db','#0057bb','#0153ad','#0053aa'];
 markup.push('<radialGradient id="lumen">'+stops.map(([offset,a],i)=>'<stop offset="'+offset+'" stop-color="'+halo[i]+'" stop-opacity="'+a+'"/>').join('')+'</radialGradient></defs>');
 markup.push('<g class="msnd-draw" opacity="1">'+anim('opacity',f=>rounded(f.opacity,4)));
 for(const key of ['b','a'])markup.push('<g class="msnd-ink" clip-path="url(#paint-'+key+')">'+p[key]+'</g>');
 markup.push('</g>');
 markup.push('<g class="msnd-point" opacity="0">'+anim('opacity',f=>rounded(f.brightness,4)));
 const colors=mode.dark?['#099ffb','#14cdff','#61f5ff','#b3faff','#f0ffff']:['#0468c4','#008ce1','#30ccf8','#60e6ff','#deffff'];
 tail.forEach((vals,i)=>{
  markup.push('<path fill="none" stroke="'+colors[i]+'" stroke-linecap="round" stroke-linejoin="round" stroke-width="'+vals[1]+'" opacity="'+vals[2]+'" d="'+start.tail[i]+'">'+anim('d',f=>f.tail[i])+'</path>');
 });
 markup.push('<g transform="translate('+xy(start.head)+')">'+anim('transform',f=>xy(f.head),'translate'));
 markup.push('<g transform="scale('+start.size+')">'+anim('transform',f=>rounded(f.size,4),'scale'));
 markup.push('<circle r="113" fill="url(#lumen)"/><circle r="15" fill="#99f6ff" opacity=".51"/><circle r="10.3" fill="#fff"/></g></g></g></svg>');
 return markup.join('\n')+'\n';
}
module.exports.compile=compile;
if(require.main===module){
 const [root,output]=process.argv.slice(2);
 if(!root)throw Error('Usage: node draw.cjs <brand folder> [output folder]');
 const out=output||path.join(root,'4-motion/one-point');
 fs.mkdirSync(out,{recursive:true});
 for(const mode of Object.values(modes)){
  for(const repeat of [true,false]){
   const file=mode.name+(repeat?'-Loop':'')+'.svg';
   fs.writeFileSync(path.join(out,file),compile(root,mode,repeat));
  }
 }
}
