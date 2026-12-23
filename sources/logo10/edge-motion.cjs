/* Compile the MSND edge light SVGs. No runtime JS or font dependencies.
   Usage: node edge-motion.cjs /path/to/msnd-brand
   The contours below follow the 135-unit mark, after foot and weave clipping.
   Recalculate if its silhouette changes. */
const fs = require('node:fs');
const path = require('node:path');
const contours = {
  front: 'M71.2 774L114.05 710L393.82 292.43Q470.83 177.5 563.8 177.5Q656.77 177.5 733.78 292.43L1013.55 710L1056.4 774Q1066.13 788.54 1062.29 794.95Q1059.26 800 1047.8 800L991.4 800Q911.4 800 857.8 720L851.05 710L621.62 367.57Q599.59 334.68 580.38 320.35Q569.86 312.5 563.8 312.5Q557.74 312.5 547.22 320.35Q528.01 334.68 505.98 367.57L276.55 710L269.8 720Q216.2 800 136.2 800L79.8 800Q68.34 800 65.31 794.95Q61.47 788.54 71.2 774Z',
  back: 'M1576.97 776.59L1532.35 710L1252.58 292.44Q1175.61 177.5 1082.62 177.5Q989.66 177.5 912.62 292.43L834.64 408.83L915.88 530.1L1024.78 367.57Q1046.82 334.69 1066.03 320.35Q1076.56 312.5 1082.62 312.5Q1088.68 312.5 1099.19 320.34Q1118.39 334.67 1140.42 367.56L1369.85 710L1376.6 720Q1430.2 800 1510.2 800L1566.7 800Q1578.16 800 1581.19 794.95Q1584.68 789.12 1576.97 776.59Z',
  pen: 'M731.56 565.8L805.64 676.35L799 682.5L787.9 692.3L773.3 704.5L755 718.9L736.4 733.1L707.4 754.9L693.4 765.7L679.8 776.6L666.8 787.7L662.53 791.56L658.43 788.6L665.6 767.1L671.7 746.2L678.6 720.3L685.5 693.7L694.1 662.2L701 639.6L708.8 616.9L715.9 598.9L723.9 581L731.56 565.8Z'
};
// Arc lengths in SVG user units, evaluated from the segments at build time.
function measure(d){
  const coords=d.match(/[MLQZ]|-?[0-9.]+/g);
  let length=0, p, initial;
  const samples=[];
  const point=()=>[+coords.shift(),+coords.shift()];
  function append(q){
    if(p)length+=Math.hypot(p[0]-q[0],p[1]-q[1]);
    p=q;samples.push([length,...p]);
  }
  while(coords.length){
    const command=coords.shift();
    if(command==='M'){initial=point();append(initial);}
    else if(command==='Q'){
      const a=p,b=point(),c=point();
      for(let j=1;j<=96;j++){
        const t=j/96,s=1-t;
        append([0,1].map(k=>s*s*a[k]+2*s*t*b[k]+t*t*c[k]));
      }
    }else if(command==='L')append(point());
    else if(command==='Z')append(initial);
    else throw Error('Unsupported path segment '+command);
  }
  return {length,samples};
}
const duration=4.8;
const round=n=>+n.toFixed(3);
const blue=['#0969fe','#148dff','#3eb7ff','#8ce4ff','#edffff'];
const mint=['#009fca','#00e6ff','#4af6ff','#acfffc','#f4ffff'];
const modes={
  night:{file:'edge-night.svg',viewBox:'-233 -105 2112 1188',width:1600,height:900,dark:true,stage:true},
  dark:{file:'edge-dark.svg',viewBox:'-17 68 1680 840',width:1600,height:800,dark:true},
  clear:{file:'edge.svg',viewBox:'-17 68 1680 840',width:1600,height:800,dark:false}
};
const flows = [
  {id:'front',begin:-.52,span:735,size:1,colors:blue},
  {id:'back',begin:-.10,span:576,size:.88,colors:mint},
  {id:'pen',begin:-.25,span:195,size:.65,colors:mint}
].map(x=>({...x,d:contours[x.id],...measure(contours[x.id])}));
// A graduated trail, made of concentric, round-ended dashes sharing one head.
function passes(s,dark){
  const palette=dark?s.colors:(s.id==='front'?['#0086ec','#0084e7','#04c4f6','#3cefff','#ecffff']:['#043b93','#0d5fca','#0e8eea','#75e4ff','#eeffff']);
  const rows=[
   [1,     4,.24,0], [.88,5.5,.38,0], [.78,6,.45,1],
   [.66,7,.6,1],[.56,8,.74,1],[.45,8.5,.82,2],[.34,8.9,.9,2],
   [.25,8.4,.94,3],[.17,7.2,.92,3],[.11,5.9,1,4],[.056,4.7,1,4],
   [.45,24,.12,1],[.28,17,.19,2],[.13,11,.25,3]
  ];
  return rows.map(([frac,w,opacity,i])=>({len:round(s.span*frac),width:round(s.size*w),opacity,color:palette[i]}));
}
const penEnvelope=[[0,0],[.22,0],[.29,.2],[.37,.96],[.58,1],[.71,.9],[.79,0],[1,0]];
const pulse=[[0,0],[.41,0],[.475,.86],[.50,1],[.60,0],[1,0]];
const stage='<defs><radialGradient id="stage" gradientUnits="userSpaceOnUse" cx="868" cy="452" r="1150"><stop stop-color="#102c58"/><stop offset=".58" stop-color="#081b3a"/><stop offset="1" stop-color="#040d20"/></radialGradient></defs><rect x="-233" y="-105" width="2112" height="1188" fill="url(#stage)"/>';
function gradient(id,col){
 return '<radialGradient id="bloom-'+id+'">'+[[0,.96],[.09,.77],[.23,.43],[.46,.17],[.72,.05],[1,0]].map(([v,a])=>'<stop offset="'+v+'" stop-color="'+col+'" stop-opacity="'+a+'"/>').join('')+'</radialGradient>';
}
function fade(points){
  return '<animate attributeName="opacity" dur="'+duration+'s" values="'+points.map(x=>x[1]).join(';')+'" keyTimes="'+points.map(x=>x[0]).join(';')+'" repeatCount="indefinite"/>';
}
function source(root,mode){
  const raw=fs.readFileSync(path.join(root,'1-logo',mode.dark?'dark':'color','mark.svg'),'utf8');
  if(!raw.includes('id="weave"')||!raw.includes('stroke-width="135"'))throw Error('Use the transparent 135-unit mark.');
  return raw.slice(raw.indexOf('>')+1,raw.lastIndexOf('</svg>'));
}
function compile(root,mode){
  const svg=[];
  svg.push('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-labelledby="name" viewBox="'+mode.viewBox+'" width="'+mode.width+'" height="'+mode.height+'">');
  svg.push('<title id="name">مسند — ضوء يتتبّع حواف القوسين وسنّ القلم</title>');
  svg.push('<style>@media (prefers-reduced-motion: reduce){.msnd-light{display:none}}</style>');
  if(mode.stage)svg.push(stage);
  svg.push(source(root,mode));
  svg.push('<defs>');
  for(const s of flows){
    svg.push('<path id="rim-'+s.id+'" d="'+s.d+'"/>');
    svg.push(gradient(s.id,s.id==='front'?'#38baff':mode.dark?'#33f5fc':'#007dbe'));
  }
  svg.push('</defs>');
  svg.push('<g class="msnd-light" opacity="0" fill="none" stroke-linecap="round" stroke-linejoin="round">'+fade([[0,1],[1,1]]));
  for(const s of flows){
    const L=round(s.length);
    svg.push('<g id="light-'+s.id+'">'+(s.id==='pen'?fade(penEnvelope):''));
    for(const a of passes(s,mode.dark)){
      svg.push('  <use xlink:href="#rim-'+s.id+'" stroke="'+a.color+'" stroke-width="'+a.width+'" opacity="'+a.opacity+'" stroke-dasharray="'+a.len+' '+round(L-a.len)+'" stroke-dashoffset="'+a.len+'">'+
       '<animate attributeName="stroke-dashoffset" from="'+a.len+'" to="'+round(a.len-L)+'" dur="'+duration+'s" begin="'+s.begin+'s" repeatCount="indefinite"/></use>');
    }
    const radius=round(84*s.size);
    svg.push('  <g><animateMotion dur="'+duration+'s" begin="'+s.begin+'s" repeatCount="indefinite" calcMode="paced"><mpath xlink:href="#rim-'+s.id+'"/></animateMotion>'+
      '<circle r="'+radius+'" opacity="'+(mode.dark?.8:.52)+'" fill="url(#bloom-'+s.id+')"/>'+
      '<circle r="'+round(14*s.size)+'" fill="'+s.colors[3]+'" opacity=".43"/><circle r="'+round(7.5*s.size)+'" fill="#f3ffff"/></g></g>');
  }
  svg.push('<g transform="translate(729.6 687)" opacity="0">'+fade(pulse)+'<circle r="58" fill="url(#bloom-pen)"/><circle r="8" fill="#f2ffff"/></g>');
  svg.push('</g></svg>');
  return svg.join('\n')+'\n';
}
if(require.main===module){
 const root=process.argv[2];if(!root)throw Error('Pass the brand package path');
 const dir=path.join(root,'4-motion');fs.mkdirSync(dir,{recursive:true});
 for(const mode of Object.values(modes))fs.writeFileSync(path.join(dir,mode.file),compile(root,mode));
}
module.exports={compile,modes,flows,duration,passes,penEnvelope,pulse,stage,source,measure};
