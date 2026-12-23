/* Flat service icons. Run node services.cjs <brand package>.
 * The 135-unit mark contours are shared with the edge animation.
 * A narrow slit and the breather hole open the tip of the small logo nib. */
const fs=require('node:fs');
const {join}=require('node:path');
const {flows}=require('./edge-motion.cjs');
const paths=flows.map(f=>f.d);
const pen=paths[2].replace('L662.53 791.56L658.43 788.6','L656.6 800.4L726.6 696A9.5 9.5 0 1 0 722.4 693.2L652.4 797.6');
if(pen===paths[2])throw Error('Check the nib slit after updating the mark contours.');
const white='#FFFFFF',teal='#007F83',navy='#0B2D5B';
const brand=(cx,cy,w,color,secondary=color)=>`<g transform="translate(${cx} ${cy}) scale(${(w/1518).toFixed(7)}) translate(-823 -488.75)"><path fill="${color}" d="${paths[0]}"/><path fill="${secondary}" d="${paths[1]+pen}"/></g>`;
const path=(d,c=white)=>`<path fill="${c}" fill-rule="evenodd" d="${d}"/>`;
const rect=(x,y,w,h,r,c=white)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`;
const dot=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
function icon(name,color,body){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024" role="img" aria-labelledby="name">
<title id="name">مسند — ${name}</title>
${rect(0,0,1024,1024,230,color)}
${body}
</svg>\n`
}
function location(bg=teal,ink=white,twoTone=true){
 const body='M512 118C372 118 258 231 258 373C258 537 410 610 512 835C614 610 766 537 766 373C766 231 652 118 512 118Z';
 const slit='M512 835L501 694A29 29 0 1 1 523 694Z';
 const trace='M211 870C284 794 421 775 512 835C455 837 339 793 211 870Z';
 return icon('التوصيل',bg,path(body+slit,ink)+'\n'+path(trace,ink)+'\n'+brand(512,363,409,twoTone?'#092C5F':bg,twoTone?'#00A8BB':bg));
}
const blue='#0A439B',rose='#C61146',violet='#6730C9';
const variants={
 accounting:{bg:blue,title:'المحاسبون'},
 sellers:{bg:rose,title:'البائعون'},
 studio:{bg:violet,title:'استديو التصميم'},
 delivery:{bg:teal,title:'التوصيل'},
 canvas:{bg:violet,title:'استديو التصميم'}
};
function acct(c,p){
 const parts=[rect(196,140,632,744,107,p),rect(248,192,528,266,55,c),brand(512,325,407,p)];
 for(const x of [248,430])for(const y of [507,687])parts.push(rect(x,y,145,145,35,c));
 parts.push(rect(612,507,164,325,39,c));
 parts.push(rect(648,630,92,27,13.5,p),rect(648,682,92,27,13.5,p));
 return icon(variants.accounting.title,c,parts.join('\n'));
}
function sell(c,p){
 const house='M184 482Q259 487 296 435Q370 507 440 435Q512 507 584 435Q658 507 729 435Q764 487 840 482V791Q840 864 767 864H257Q184 864 184 791Z';
 const roof='M128 351Q128 329 141 306L237 167Q251 147 285 147H739Q773 147 787 167L883 306Q896 329 896 351V354A77 77 0 0 1 742 354L668 191H562L589 354A77 77 0 0 1 435 354L462 191H356L282 354A77 77 0 0 1 128 354Z';
 return icon(variants.sellers.title,c,[path(house,p),path(roof,p),brand(512,660,519,c)].join('\n'));
}
function studio(c,p){
 const palette='M511 129C295 129 123 295 123 510C123 716 299 895 507 895C573 895 604 865 604 816C604 732 649 697 748 697C854 697 901 629 901 516C901 300 729 129 511 129Z';
 return icon(variants.studio.title,c,[path(palette,p),dot(347,299,49,c),dot(512,247,49,c),dot(677,299,49,c),brand(512,514,535,c)].join('\n'));
}
function canvas(c,p){
 const paper=path('M241 175H713Q817 175 817 279V539L656 795L633 855H241Q137 855 137 751V279Q137 175 241 175Z',p);
 const pencil='M-53 -387Q-53 -420 -20 -420H20Q53 -420 53 -387V-108L10 -12Q0 7 -10 -12L-53 -108Z';
 const border=`<path d="${pencil}" fill="none" stroke="${c}" stroke-width="65" stroke-linejoin="round"/>`;
 return icon(variants.canvas.title,c,[paper,brand(461,474,471,c),'<g transform="translate(655 869) rotate(32)">',border,path(pencil,p),rect(-54,-353,108,27,0,c),'</g>'].join('\n'));
}
const art=(name,c=variants[name].bg,p=white)=>({accounting:acct,sellers:sell,studio,canvas,delivery:(bg,ink)=>location(bg,ink,false)})[name](c,p);

function build(root){
 const dest=join(root,'2-icons');
 for(const dir of ['services','logistics'])fs.mkdirSync(join(dest,dir),{recursive:true});
 for(const name of Object.keys(variants)){
  const file=name==='canvas'?'studio-pencil':name;
  fs.writeFileSync(join(dest,'services',file+'.svg'),art(name));
 }
 const pins={white:location(white,teal,false),navy:location(navy,white,false),color:location()};
 for(const [name,svg] of Object.entries(pins))fs.writeFileSync(join(dest,'logistics','pin-'+name+'.svg'),svg);
}
if(require.main===module)build(process.argv[2]);
module.exports={build,location,variants,art};
