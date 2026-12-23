/* مسند — service icons. Build with node services.cjs <brand package>.
 * All sizes use the original mark.svg paths. Coordinates on a 1024-unit square.
 * Change the hex colours in one palette to recolour just that service. */
const fs = require('node:fs');
const path = require('node:path');
const palettes = {
 accounting: {bg:'#1556B9',base:'#072458',accent:'#00D2EC',shade:'#0592A9',detail:'#0B367D',paper:'#FFFFFF'},
 sellers:    {bg:'#EC315E',base:'#A40738',accent:'#FF6B8B',shade:'#D6264F',detail:'#A20B35',paper:'#FFFFFF'},
 studio:     {bg:'#9054F0',base:'#3D138E',accent:'#A067F8',shade:'#6227BE',detail:'#FFAE32',paper:'#FFFFFF'},
 delivery:   {bg:'#009B9D',base:'#005365',accent:'#00D2EC',shade:'#0592A9',detail:'#FFBC36',paper:'#FFFFFF'}
};
const titles={accounting:'المحاسبون',sellers:'البائعون',studio:'استديو التصميم',delivery:'التوصيل'};
const rect=(x,y,w,h,r,c,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"${extra}/>`;
const dot=(cx,cy,r,fill)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fill}"/>`;
const shape=(d,c,extra='')=>`<path d="${d}" fill="${c}"${extra}/>`;
const gradient=(id,a,b)=>`<linearGradient id="${id}" x1=".2" y1="0" x2=".8" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const A='url(#accent)', B='url(#tile)', D='url(#detail)';
function brand(source,colors,cx,cy,w) {
  // Centre on the painted area (x=823, y=488.75) rather than the padded viewBox.
  const k=w/1518;
  const inner=source.slice(source.indexOf('>')+1,source.lastIndexOf('</svg>'))
     .replaceAll('#00d2ec',colors.accent).replaceAll('#0592a9',colors.shade);
  return `<g id="msnd" transform="translate(${cx} ${cy}) scale(${k.toFixed(7)}) translate(-823 -488.75)">${inner}</g>`;
}
function calculator(c,mark){
  const parts=[
   rect(179,120,666,784,104,c.paper),
   rect(228,173,568,276,51,'none',` stroke="${c.detail}" stroke-width="24"`),
   mark(512,311,458)
  ];
  for (let row=0; row<3; row++)for(let col=0; col<4; col++){
    if(col===3&&row>0)continue;
    parts.push(rect(225+col*151,499+row*125,121,99,29,c.detail));
  }
  parts.push(rect(678,624,121,224,31,A));
  for (const y of [703,749]) parts.push(rect(700,y,77,21,10.5,c.paper));
  return parts.join('\n');
}
function shop(c,mark){
  // Five broad, individually folded awning panels stay legible at 48 px.
  const parts=[rect(174,324,676,482,41,c.paper),rect(134,831,756,60,30,c.paper)];
  const faces=[
  'M112 359Q112 345 120 331L222 167Q240 138 275 138H343L272 359Z',
  'M272 359L343 138H455L432 359Z',
  'M432 359L455 138H569L592 359Z',
  'M592 359L569 138H681L752 359Z',
  'M752 359L681 138H749Q784 138 802 167L904 331Q912 345 912 359Z'];
  const flap=i=>`M${112+i*160} 358v12a80 80 0 0 0 160 0v-12Z`;
  const seam='M112 359V370a80 80 0 0 0 160 0a80 80 0 0 0 160 0a80 80 0 0 0 160 0a80 80 0 0 0 160 0a80 80 0 0 0 160 0V359';
  parts.push(shape(seam,'none',` stroke="${c.detail}" stroke-width="36" stroke-linejoin="round"`));
  for(let i=0;i<5;i++){
   parts.push(shape(faces[i],i%2?c.accent:c.paper));
   parts.push(shape(flap(i),i%2?c.shade:c.paper));
   if(!(i%2))parts.push(shape(flap(i),c.shade,' opacity=".12"'));
  }
  parts.push(mark(512,633,553));
  return parts.join('\n');
}
function studio(c,mark){
  const parts=['<g transform="translate(-14 0)">',rect(126,161,694,697,90,c.paper)];
  for(const x of [206,272,338])parts.push(dot(x,228,19,c.shade));
  parts.push(rect(126,281,694,22,0,c.shade));
  parts.push(rect(217,390,510,336,6,'none',` stroke="${c.shade}" stroke-width="15"`));
  for(const [x,y] of [[217,390],[727,390],[217,726]]){
    parts.push(rect(x-26,y-26,52,52,8,c.paper,` stroke="${c.shade}" stroke-width="16"`));
  }
  parts.push(mark(472,552,421));
  // A cut-paper gap around the pencil separates it from the canvas.
  const pencil='M-60 -421Q-60 -461 -20 -461H20Q60 -461 60 -421V-115L13 -12Q0 10 -13 -12L-60 -115Z';
  parts.push('<g transform="translate(658 838) rotate(33)">');
  parts.push(shape(pencil,c.detail,` stroke="${c.base}" stroke-width="38" stroke-linejoin="round" paint-order="stroke"`));
  parts.push(shape('M-60 -115L-14 -12Q0 10 14 -12L60 -115Z','#FFF1D1'));
  parts.push(shape('M-25 -45L-13 -12Q0 10 13 -12L25 -45Z',c.base));
  parts.push(rect(-60,-386,120,23,0,c.paper));
  parts.push(shape('M17 -363H60V-115H17Z','#BF4200',' opacity=".25"'));
  parts.push('</g></g>');
  return parts.join('\n');
}
// A tapered calligraphic stroke crosses the writing point at (512,842).
const flourish='M128 889C206 800 313 781 451 818C509 834 556 850 616 831C676 812 738 757 716 733C696 711 630 758 647 819C663 876 767 866 898 791C820 868 667 926 630 834C597 750 688 671 734 716C778 762 695 831 625 854C553 878 494 853 437 840C331 816 230 830 128 889Z';
function pin(c,mark,alt){
 const surface=alt?A:c.paper,ink=alt==='white'?c.base:c.paper,cut=c.base;
 const parts=[shape(flourish,ink)];
 parts.push(shape('M512 86C349 86 224 207 224 366C224 492 302 561 411 653Q418 659 432 659H592Q606 659 613 653C722 561 800 492 800 366C800 207 675 86 512 86Z',surface));
 if(alt)parts.push(dot(512,366,235,c.paper));
 parts.push(mark(512,362,alt?401:455));
 // The nib is the tip of the pin. Its slit and breather hole use the local ink.
 parts.push(shape('M444 681H580L599 743Q601 750 593 756Q545 792 517 845Q512 853 507 845Q479 792 431 756Q423 750 425 743Z',D));
 parts.push(rect(410,649,204,36,17,c.detail));
 parts.push(shape('M503 745H521L515 840H509Z',cut));
 parts.push(dot(512,740,23,cut));
 return parts.join('\n');
}
function make(source,name,c=palettes[name],alt=''){
 const mark=(x,y,w)=>brand(source,c,x,y,w);
 const defs=[gradient('tile',c.bg,c.base),gradient('accent',c.accent,c.shade),gradient('detail','#FFE58F',c.detail)].join('');
 const tile=alt?(alt==='white'?'#ffffff':'#071c3a'):B;
 const body=({accounting:calculator,sellers:shop,studio,delivery:pin})[name](c,mark,alt);
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" role="img" aria-labelledby="name">
<title id="name">مسند — ${titles[name]}</title>
<defs>${defs}</defs>
${rect(0,0,1024,1024,230,tile)}
${body}
</svg>\n`;
}
function build(root){
 const source=fs.readFileSync(path.join(root,'1-logo/color/mark.svg'),'utf8');
 if(!source.includes('id="weave"'))throw Error('Missing transparent weave in source mark.');
 const icons=path.join(root,'2-icons');
 for(const dir of ['services','logistics'])fs.mkdirSync(path.join(icons,dir),{recursive:true});
 for(const name of Object.keys(palettes))fs.writeFileSync(path.join(icons,'services',name+'.svg'),make(source,name));
 for(const bg of ['white','navy'])fs.writeFileSync(path.join(icons,'logistics','pin-'+bg+'.svg'),make(source,'delivery',{...palettes.delivery,base:'#0B2D5B'},bg));
}
if(require.main===module)build(process.argv[2]);
module.exports={make,build,palettes,titles};
