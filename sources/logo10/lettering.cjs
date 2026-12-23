/* Two original outlined lettering studies for the one word مسند.
 * No external typeface, text shaping or live font required. */
const fs = require('node:fs');
const path = require('node:path');
const studies = {
 diwani: {
   title:'رسم مستوحى من الخط الديواني', box:[62,191,1066,438],
   // A single diamond over the noon, and a returning swash on the dal.
   dot:'M543 208L594 246L557 297L506 259Z',
   body:`M1045 248
    C1081 267 1109 283 1109 327
    C1109 365 1080 421 1054 421
    C1037 421 1021 410 1009 411
    C991 411 990 434 962 478
    C966 430 984 377 1012 356
    Q1031 341 1055 345
    C1039 330 1027 322 1020 322
    C1003 322 985 369 965 409
    C952 435 938 455 918 455
    C899 455 889 442 887 416
    C876 444 864 466 844 466
    C829 466 819 455 820 435
    C805 474 786 497 756 497
    Q709 497 715 430
    C682 480 643 510 602 510
    C561 510 541 480 544 432
    C521 474 502 509 466 509
    C426 509 416 473 417 407
    C390 488 339 550 278 576
    C412 587 610 537 703 476
    C624 569 440 611 331 611
    C216 611 79 564 79 476
    Q79 439 114 402
    C57 496 135 525 197 525
    C278 525 376 463 404 401
    C418 370 400 342 376 330
    Q387 300 407 251
    C440 281 433 320 437 356
    C441 406 453 433 486 433
    C523 433 544 386 578 336
    C587 324 590 328 585 343
    C564 396 576 424 617 432
    C657 440 702 410 746 355
    C756 343 759 346 755 358
    C739 395 739 412 763 419
    C800 429 816 388 840 351
    C848 338 851 342 848 354
    C840 381 841 394 858 394
    C881 394 886 363 905 333
    C913 320 917 324 913 338
    C903 368 916 381 937 380
    C974 378 994 311 1033 253
    Q1039 244 1045 248Z`
 },
 sanaa: {
   title:'رسم هندسي مستوحى من طابع صنعاء', box:[58,774,1066,392],
   dot:'M432 792L475 835L432 878L389 835Z',
   body:`M75 1097L125 1018Q132 1030 150 1030H247
   Q263 1030 263 1014C263 978 250 957 224 954
   L144 943L189 873C205 892 217 889 249 896
   C301 905 322 932 322 982V1012Q322 1030 341 1030H382
   Q408 1030 408 1004V996Q408 962 385 950L464 890V1003
   Q464 1030 492 1030H538Q565 1030 565 1004V982Q565 960 556 949L621 902
   V1004Q621 1030 651 1030H657Q687 1030 687 1003V982Q687 960 678 949L744 902
   V1004Q744 1030 772 1030Q800 1030 800 1004V980Q800 955 785 946L856 891
   V1004Q856 1030 884 1030H908Q927 1030 927 1016V983Q927 890 1026 890H1052
   Q1107 890 1107 946V1030L1054 1098H977C973 1114 962 1122 935 1149V1084
   Q922 1098 898 1098H859Q829 1098 817 1070Q805 1098 774 1098H749
   Q718 1098 706 1071Q692 1098 662 1098H626Q592 1098 582 1067Q572 1098 537 1098
   H470Q435 1098 427 1065Q414 1097 379 1097Z
   M973 1020V984Q973 953 1008 953H1033Q1043 953 1043 963V1020Z`
 }
};
const inks={color:'#0B2D5B',dark:'#ffffff',black:'#000000',white:'#ffffff'};
function create(root,style,variant,lockup){
 const study=studies[style], [x,y,w,h]=study.box;
 const text=`<path id="lettering" fill="${inks[variant]}" fill-rule="evenodd" d="${study.body.replace(/\s+/g,' ')}"/><path id="noon-dot" fill="${inks[variant]}" d="${study.dot}"/>`;
 const title='<title id="name">مسند — '+study.title+'</title>';
 const svg=(width,height,content)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="name">${title}${content}</svg>\n`;
 if(!lockup)return svg(w,h,`<g transform="translate(${-x} ${-y})">${text}</g>`);
 const src=fs.readFileSync(path.join(root,'1-logo',variant,'mark.svg'),'utf8');
 const mark=src.slice(src.indexOf('>')+1,src.lastIndexOf('</svg>'));
 const k=style==='diwani'?.87:.91;
 const tx=42+(980-k*w)/2-k*x;
 const ty=262-k*(y+h/2)+(style==='diwani'?0:13);
 return svg(2240,530,`<g transform="translate(${tx.toFixed(2)} ${ty.toFixed(2)}) scale(${k})">${text}</g>
   <g transform="translate(1654 265) scale(.71) translate(-823 -488.75)">${mark}</g>`);
}
function build(root){
 for(const style of Object.keys(studies)){
  const dir=path.join(root,'1-logo/lettering',style);
  fs.mkdirSync(dir,{recursive:true});
  for(const variant of Object.keys(inks)){
   fs.writeFileSync(path.join(dir,variant+'.svg'),create(root,style,variant,true));
  }
  for(const variant of ['color','white']){
   fs.writeFileSync(path.join(dir,'word-'+variant+'.svg'),create(root,style,variant,false));
  }
 }
}
if(require.main===module)build(process.argv[2]);
module.exports={build,create,studies};
