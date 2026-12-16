#!/usr/bin/env python3
"""Build explainers 15-18 from one shared template (engine + widgets)."""
import pathlib

OUT = pathlib.Path('/Users/molbei/Documents/Teaching/CBM/Module_3/Week1/docs')

TPL = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@</title>
<style>
:root{--bg:#fff;--ink:#1f2937;--muted:#6b7280;--line:#e5e7eb;--panel:#F5F5F5;--accent:#0000CD}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:12px 14px}
header h1{font-size:20px;margin:0}
header p{margin:2px 0 10px;color:var(--muted);font-size:14px}
.embed header{display:none}
.stage{background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.stage svg{display:block;width:100%;height:auto}
svg text{font-family:inherit;fill:var(--ink)}
.controls{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:10px}
button{font:inherit;font-size:14px;border:1px solid #d1d5db;background:#fff;color:var(--ink);border-radius:8px;padding:5px 12px;cursor:pointer}
button:hover:not(:disabled){border-color:var(--accent)}
button:disabled{opacity:.4;cursor:default}
button.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
.dots{display:flex;gap:6px;margin-left:auto}
.dot{width:12px;height:12px;padding:0;border-radius:50%;background:var(--line);border:none}
.dot.on{background:var(--accent)}
#cap{min-height:7em;margin-top:8px}
#cap .stepno{font-size:12px;color:var(--accent);font-weight:600;text-transform:uppercase;letter-spacing:.04em}
#cap h2{font-size:17px;margin:0 0 2px}
#cap p{margin:0}
#cap b{color:var(--accent)}
.hint{font-size:12.5px;color:var(--accent);margin-top:6px;font-weight:600}
.src{font-size:12px;color:var(--muted);margin-top:8px}
</style>
</head>
<body>
<div class="wrap">
<header><h1>@@TITLE@@</h1><p>@@SUB@@</p></header>
<div class="stage"><svg id="svg" viewBox="0 0 960 @@VH@@" role="img" aria-label="@@ARIA@@"></svg></div>
<div class="controls"><button id="prev">&#9664; Back</button><button id="play" class="primary">&#9654; Play</button><button id="next">Next &#9654;</button><button id="replay" title="Replay this step" aria-label="Replay this step">&#8635;</button><div id="dots" class="dots"></div></div>
<div id="cap" aria-live="polite"></div>
<div id="hint" class="hint"></div>
<div class="src">@@SRC@@</div>
</div>
<script>
/* ---------- tiny animation engine (shared by all explainers) ---------- */
const NS='http://www.w3.org/2000/svg',$=id=>document.getElementById(id);
if(new URLSearchParams(location.search).has('embed'))document.body.classList.add('embed');
function el(t,a={},p){const e=document.createElementNS(NS,t);for(const k in a){k==='text'?e.textContent=a[k]:e.setAttribute(k,a[k])}if(p)p.appendChild(e);return e}
const REDUCED=matchMedia('(prefers-reduced-motion: reduce)').matches;
let GEN=0;const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
function tween(ms,fn,delay=0){const g=GEN;return new Promise(res=>{let s=null;function f(now){if(g!==GEN)return;if(s===null)s=now+delay;let t=REDUCED?1:(now-s)/ms;if(t<0)return requestAnimationFrame(f);t=Math.min(1,t);fn(ease(t),t);t<1?requestAnimationFrame(f):res(true)}requestAnimationFrame(f)})}
const sleep=ms=>tween(ms,()=>{});
function fade(n,ms=500,d=0){n.style.opacity=0;return tween(ms,t=>n.style.opacity=t,d)}
function grow(p,ms=700,d=0){const L=p.getTotalLength(),m=p.getAttribute('marker-end');p.removeAttribute('marker-end');p.style.strokeDasharray=L;p.style.strokeDashoffset=L;return tween(ms,t=>p.style.strokeDashoffset=L*(1-t),d).then(ok=>{if(ok){p.style.strokeDasharray=p.dataset.dash||'';if(m)p.setAttribute('marker-end',m)}return ok})}
function player(steps,draw,{dur=7000}={}){let i=0,playing=false,timer;const dots=$('dots'),play=$('play');
 steps.forEach((s,k)=>{const d=document.createElement('button');d.className='dot';d.title=s.title;d.setAttribute('aria-label','Step '+(k+1)+': '+s.title);d.onclick=()=>{stop();go(k)};dots.appendChild(d)});
 function go(k){i=Math.max(0,Math.min(steps.length-1,k));GEN++;clearTimeout(timer);const s=steps[i];
  $('cap').innerHTML=`<div class="stepno">Step ${i+1} of ${steps.length}</div><h2>${s.title}</h2><p>${s.text}</p>`;
  $('hint').textContent=s.hint||'';
  [...dots.children].forEach((d,j)=>d.classList.toggle('on',j===i));$('prev').disabled=i===0;$('next').disabled=i===steps.length-1;
  draw(i,s);if(playing)timer=setTimeout(()=>i<steps.length-1?go(i+1):stop(),s.dur||dur)}
 function stop(){playing=false;clearTimeout(timer);play.textContent='▶ Play'}
 play.onclick=()=>{if(playing)return stop();playing=true;play.textContent='❚❚ Pause';go(i===steps.length-1?0:i)};
 $('prev').onclick=()=>{stop();go(i-1)};$('next').onclick=()=>{stop();go(i+1)};$('replay').onclick=()=>go(i);
 addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,select,textarea'))return;if(e.key==='ArrowRight')$('next').click();if(e.key==='ArrowLeft')$('prev').click()});
 go(0);return{go}}
/* ---------------------------------------------------------------------- */

/* ---------- shared drawing widgets ---------- */
const svg=$('svg'),IB='#0000CD',VIO='#7B68EE',RED='#FF0000',GRN='#006400',AMB='#FF4500',TEAL='#000080',PINK='#C71585',GREY='#64748b';
function defs(){const d=el('defs',{},svg);
 for(const [id,c] of [['ag','#4b5563'],['ab',IB],['ar',RED],['av',VIO],['agr',GRN],['aa',AMB]]){
  const m=el('marker',{id,viewBox:'0 0 10 10',refX:8.5,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'},d);
  el('path',{d:'M0,0 L10,5 L0,10 z',fill:c},m)}}
function base(){svg.replaceChildren();defs();svg.style.cursor='default'}
function lab(x,y,t,{col='#374151',anchor='middle',size=11.5,weight=600,italic=false}={}){
 return el('text',{x,y,'text-anchor':anchor,'font-size':size,'font-weight':weight,'font-style':italic?'italic':'normal',fill:col,text:t},svg)}
function note(x,y,w,lines,col=IB){const g=el('g',{},svg);
 el('rect',{x,y,width:w,height:22+lines.length*15,rx:8,fill:'#fff',stroke:col,'stroke-opacity':.5},g);
 lines.forEach((l,j)=>el('text',{x:x+10,y:y+20+j*15,'font-size':11.5,'font-weight':j?400:700,fill:j?'#1f2937':col,text:l},g));
 return g}
function card(x,y,w,h,lines,col=IB,p=svg){const g=el('g',{},p);
 el('rect',{x,y,width:w,height:h,rx:10,fill:'#fff',stroke:col,'stroke-opacity':.55},g);
 el('rect',{x,y,width:w,height:4,rx:2,fill:col},g);
 el('text',{x:x+w/2,y:y+24,'text-anchor':'middle','font-size':10.5,'font-weight':700,fill:col,text:lines[0]},g);
 lines.slice(1).forEach((l,j)=>el('text',{x:x+w/2,y:y+42+j*15,'text-anchor':'middle','font-size':11.5,text:l},g));
 return g}
function row(items,{y=340,h=110,col=IB,x0=20,tot=920,gap=16,arrows=false}={}){
 const n=items.length,w=(tot-gap*(n-1))/n,out=[];
 items.forEach((it,j)=>{const x=x0+j*(w+gap);out.push(card(x,y,w,h,it,it.col||col));
  if(arrows&&j<n-1)el('path',{d:`M${x+w+2},${y+h/2} L${x+w+gap-4},${y+h/2}`,fill:'none',stroke:col,'stroke-width':2,'marker-end':'url(#ab)'},svg)});
 return out}
async function seq(gs,ms=330){for(const g of gs){if(!await fade(g,ms))return false}return true}
function bar(x,y,w,h,col,op=1,p=svg){return el('rect',{x,y:y-h,width:w,height:h,rx:3,fill:col,'fill-opacity':op},p)}
function axis(x1,y,x2){return el('line',{x1,y1:y,x2,y2:y,stroke:'#94a3b8','stroke-width':1.5},svg)}
/* -------------------------------------------- */

@@JS@@
</script>
</body>
</html>
'''

FILES = {}

# ===========================================================================
FILES['15-transcriptomics.html'] = dict(
 title='Transcriptomics: measuring the transcriptome',
 sub='One genome, many transcriptomes: what RNA-Seq measures, what the data looks like and where to find it.',
 aria='Gene expression across tissues, sequencing technologies and count matrices',
 vh=520,
 src='Database list follows the Week 1 notes: GEO, ArrayExpress, SRA, GTEx, TCGA, Human Cell Atlas, CellxGene and the Single Cell Expression Atlas.',
 js=r'''
const TIS=[['Liver',AMB,[8,9,1,1,2,3]],['Brain',VIO,[7,1,9,1,1,2]],['T cell',TEAL,[7,1,1,9,2,1]]];
const GN=['A','B','C','D','E','F'];

const steps=[
{title:'One genome, many transcriptomes',
 text:'Every cell in your body carries the <b>same genome</b>, but each one transcribes a different subset of it, in different amounts. Transcriptomics measures that readout: which genes are on, and how strongly, in this sample, at this moment. It is the most popular omics layer after genomics because RNA is easy to capture, cheap to process at scale, and a reasonable proxy for what the cell is actually doing.',
 async run(){base();
  const gg=el('g',{},svg);
  el('rect',{x:300,y:40,width:360,height:30,rx:6,fill:IB,'fill-opacity':.12,stroke:IB},gg);
  el('text',{x:480,y:60,'text-anchor':'middle','font-size':13,'font-weight':700,fill:IB,text:'the same genome in every cell'},gg);
  if(!await fade(gg,400))return;
  const panels=[];
  TIS.forEach((t,k)=>{const x0=40+k*310,g=el('g',{},svg);panels.push(g);
   el('rect',{x:x0,y:110,width:280,height:210,rx:12,fill:'#fff',stroke:t[1],'stroke-opacity':.5},g);
   el('text',{x:x0+140,y:136,'text-anchor':'middle','font-size':13,'font-weight':700,fill:t[1],text:t[0]},g);
   el('line',{x1:x0+30,y1:300,x2:x0+250,y2:300,stroke:'#94a3b8','stroke-width':1.5},g);
   t[2].forEach((v,j)=>{const x=x0+36+j*35;
    el('rect',{x,y:300-v*15,width:24,height:v*15,rx:3,fill:t[1],'fill-opacity':.75},g);
    el('text',{x:x+12,y:314,'text-anchor':'middle','font-size':10,fill:GREY,text:GN[j]},g)});
   el('path',{d:`M480,76 L${x0+140},104`,fill:'none',stroke:t[1],'stroke-width':1.6,'stroke-dasharray':'4 3','marker-end':'url(#ab)'},svg)});
  if(!await seq(panels,380))return;
  fade(note(40,350,880,['Same DNA, different RNA','Gene A is housekeeping: on everywhere. Genes B, C and D are cell-type markers, each switched on in one place.','A transcriptome is therefore a snapshot of a particular tissue, at a particular time, under particular conditions.'],IB),350)}},

{title:'How we measure it has changed fast',
 text:'Twenty years ago you measured a handful of transcripts with <b>qPCR</b>. Microarrays made it genome-wide but limited to the probes on the chip. <b>Bulk RNA-Seq</b> removed that limit. Single-cell methods broke the tissue average apart into individual cells, spatial methods put those cells back on the slide, and long reads finally show whole isoforms rather than fragments.',
 hint:'Each step up in resolution costs more per sample and produces sparser data. Bulk RNA-Seq is still the right choice for many questions.',
 async run(){base();
  fade(lab(480,44,'increasing resolution, increasing cost',{col:GREY,size:12.5,weight:500,italic:true}),300);
  const items=[['qPCR','a handful of','genes at a time','absolute, precise'],
   ['MICROARRAY','fixed probe set','genome-wide but','only known genes'],
   ['BULK RNA-Seq','all RNA in the','sample, averaged','over every cell'],
   ['SINGLE-CELL','one profile per','cell: cell types','and proportions'],
   ['SPATIAL','expression kept','in place on the','tissue section'],
   ['LONG READS','full-length reads','resolve whole','isoforms']];
  const gs=row(items,{y:90,h:112,col:IB,arrows:true});
  if(!await seq(gs,300))return;
  const ar=el('path',{d:'M30,250 L930,250',fill:'none',stroke:IB,'stroke-width':2.5,'marker-end':'url(#ab)'},svg);
  if(!await grow(ar,900))return;
  fade(lab(30,272,'~2000',{col:GREY,anchor:'start',size:11}),100);
  fade(lab(930,272,'today',{col:GREY,anchor:'end',size:11}),100);
  fade(note(40,300,880,['What stayed the same','All of these answer the same question, how much of each transcript is there, and all of them end up as a table of numbers.','What changes is the unit you are measuring: a tube of tissue, one cell, or one spot on a slide.'],IB),350)}},

{title:'The data is a matrix of counts',
 text:'Whatever the platform, the result is a table: <b>features down the side, samples across the top</b>. For bulk RNA-Seq a column is one tissue sample and the number is how many reads fell on that gene. For single-cell a column is one cell, there are tens of thousands of them, and most entries are <b>zero</b> because only a fraction of each cell’s RNA is captured.',
 async run(){base();
  const g1=el('g',{},svg);
  el('text',{x:40,y:56,'font-size':13,'font-weight':700,fill:IB,text:'Bulk: genes × samples'},g1);
  el('text',{x:40,y:74,'font-size':11,fill:GREY,text:'each column is one tissue sample, averaged over millions of cells'},g1);
  const B=[[1204,1388,1150,1301],[12,9,844,902],[0,3,1,0],[523,498,540,515],[88,2100,95,2250]];
  B.forEach((r,i)=>{el('text',{x:48,y:112+i*30,'font-size':11,'font-weight':600,fill:GREY,text:'Gene '+GN[i]},g1);
   r.forEach((v,j)=>{el('rect',{x:120+j*58,y:98+i*30,width:52,height:22,rx:3,fill:IB,'fill-opacity':Math.min(.5,v/4000+.04)},g1);
    el('text',{x:146+j*58,y:114+i*30,'text-anchor':'middle','font-size':11,text:v},g1)})});
  ['S1','S2','S3','S4'].forEach((s,j)=>el('text',{x:146+j*58,y:92,'text-anchor':'middle','font-size':11,'font-weight':700,fill:IB,text:s},g1));
  if(!await fade(g1,450))return;
  const g2=el('g',{},svg);
  el('text',{x:430,y:56,'font-size':13,'font-weight':700,fill:VIO,text:'Single-cell: genes × cells'},g2);
  el('text',{x:430,y:74,'font-size':11,fill:GREY,text:'each column is one cell, and most of the matrix is zero'},g2);
  const rng=[[0,2,0,0,5,0,0,1,0,0,3,0,0,0,7,0],[0,0,0,1,0,0,0,0,2,0,0,0,0,4,0,0],[1,0,0,0,0,3,0,0,0,0,0,1,0,0,0,0],[0,0,6,0,0,0,0,2,0,0,0,0,0,0,0,5],[0,1,0,0,0,0,4,0,0,1,0,0,2,0,0,0]];
  rng.forEach((r,i)=>{el('text',{x:438,y:112+i*30,'font-size':11,'font-weight':600,fill:GREY,text:'Gene '+GN[i]},g2);
   r.forEach((v,j)=>{el('rect',{x:500+j*26,y:98+i*30,width:22,height:22,rx:3,fill:v?VIO:'#e2e8f0','fill-opacity':v?Math.min(.6,v/8+.15):.6},g2);
    el('text',{x:511+j*26,y:114+i*30,'text-anchor':'middle','font-size':10,fill:v?'#1f2937':'#94a3b8',text:v},g2)})});
  if(!await fade(g2,450))return;
  fade(note(40,270,420,['Before you compare anything','Counts depend on library size and gene length, so they are normalised first','(CPM, TPM, or a model-based method such as DESeq2’s size factors).'],IB),300);
  fade(note(500,270,420,['Why single-cell is different','Zeros may mean “not expressed” or “not captured”. The methods are built','around that sparsity: you cannot treat the matrix like a bulk one.'],VIO),380);
  fade(note(40,370,880,['The same shape, every layer','Proteomics, metabolomics and microbiome data arrive in this shape too: features × samples.','That is exactly what makes integration methods such as MOFA possible.'],IB),450)}},

{title:'What you can ask of it',
 text:'Four questions cover most transcriptomics in biomedicine: <b>which genes change</b> between conditions, <b>which isoform</b> is being made, what the <b>non-coding</b> RNAs are doing, and how a variant in the genome changes expression, an <b>eQTL</b>, which is the main bridge from a GWAS hit to a mechanism.',
 async run(){base();
  const items=[['DIFFERENTIAL EXPRESSION','Which genes differ between','tumour and normal, treated','and untreated, before and after?'],
   ['SPLICING AND ISOFORMS','Which transcript of the gene','is made here? Needs an annotation','or, better, long reads.'],
   ['NON-CODING RNA','miRNA, lncRNA, circRNA and','the rest: another regulatory','layer on top of the genome.'],
   ['eQTL','Does this genetic variant change','expression of that gene? The link','from a GWAS locus to a mechanism.']];
  const gs=row(items,{y:70,h:120,col:IB});
  if(!await seq(gs,350))return;
  const g=el('g',{},svg);
  el('rect',{x:120,y:240,width:160,height:46,rx:10,fill:IB,'fill-opacity':.1,stroke:IB},g);
  el('text',{x:200,y:268,'text-anchor':'middle','font-size':13,'font-weight':700,fill:IB,text:'Genome variant'},g);
  el('rect',{x:400,y:240,width:160,height:46,rx:10,fill:IB,'fill-opacity':.1,stroke:IB},g);
  el('text',{x:480,y:268,'text-anchor':'middle','font-size':13,'font-weight':700,fill:IB,text:'Expression'},g);
  el('rect',{x:680,y:240,width:160,height:46,rx:10,fill:IB,'fill-opacity':.1,stroke:IB},g);
  el('text',{x:760,y:268,'text-anchor':'middle','font-size':13,'font-weight':700,fill:IB,text:'Phenotype'},g);
  if(!await fade(g,400))return;
  const a1=el('path',{d:'M284,263 L394,263',fill:'none',stroke:IB,'stroke-width':2.4,'marker-end':'url(#ab)'},svg);
  if(!await grow(a1,450))return;fade(lab(339,254,'eQTL',{col:IB,size:11}),150);
  const a2=el('path',{d:'M564,263 L674,263',fill:'none',stroke:IB,'stroke-width':2.4,'marker-end':'url(#ab)'},svg);
  if(!await grow(a2,450))return;
  fade(note(40,320,880,['Why transcriptomics sits in the middle','It is dynamic enough to respond to the condition you care about, but close enough to the genome that you can trace a variant’s effect through it.','That is the whole idea behind the genome-first approach in explainer 01.'],IB),350)}},

{title:'Where the data already is',
 text:'Most transcriptomics projects start by reusing someone else’s data. These are the repositories worth knowing by name: raw reads live in <b>SRA</b>, processed datasets in <b>GEO</b> and <b>ArrayExpress</b>, and the big curated atlases each cover a particular domain.',
 hint:'GEO’s built-in GEO2R will run a differential expression analysis in the browser. It is convenient, with caveats we come back to in the RNA-Seq practical.',
 async run(){base();
  fade(lab(40,44,'Repositories',{col:IB,size:13,anchor:'start'}),300);
  const r1=row([['GEO','Gene Expression Omnibus:','microarray, bulk, single-cell','and spatial, going back decades'],
   ['ArrayExpress','The EBI’s European','counterpart to GEO'],
   ['SRA','Sequence Read Archive:','the raw FASTQ files, for when','you want to reprocess from scratch']],{y:60,h:104,col:IB});
  if(!await seq(r1,320))return;
  fade(lab(40,210,'Curated atlases',{col:VIO,size:13,anchor:'start'}),300);
  const r2=row([['GTEx','Paired genome and bulk','RNA-Seq from healthy','donors across tissues'],
   ['TCGA','>20,000 primary tumours','with matched normals, and','other layers for a subset'],
   ['Human Cell Atlas','Large-scale single-cell','atlases: whole organs and','reference cell types'],
   ['CellxGene','Uniformly processed','single-cell datasets','(“cell by gene” matrices)'],
   ['Single Cell Expression Atlas','The EBI’s single-cell','equivalent']],{y:226,h:104,col:VIO});
  if(!await seq(r2,300))return;
  fade(note(40,360,880,['Two things to check before you reuse a dataset','Is the processing comparable with yours (same reference, same pipeline, same normalisation)?','And is the metadata good enough to model the confounders: batch, sex, age, tissue, storage?'],IB),350)}},
];
player(steps,(i,s)=>s.run(),{dur:10000});
''')

# ===========================================================================
FILES['16-proteomics.html'] = dict(
 title='Proteomics: measuring the proteome',
 sub='The functional layer: why it is hard to measure, how mass spectrometry does it, and what the data looks like.',
 aria='Protein abundance, dynamic range, mass spectrometry workflow and post-translational modifications',
 vh=520,
 src='Method overview follows Suhre et al., 2020. Dynamic range figures for plasma are order-of-magnitude illustrations.',
 js=r'''
const GN=['A','B','C','D','E','F','G'];
const MRNA=[8,6,7,3,5,2,6], PROT=[7,2,8,4,1,3,6];

const steps=[
{title:'Proteins are what the cell actually does',
 text:'Transcriptomics is a proxy; proteomics measures the thing itself. Proteins are the <b>functional units</b> of the cell, the layer that almost every drug acts on, and where most clinical <b>biomarkers</b> are found. The correlation between mRNA and protein is real but far from perfect, because translation rate, protein half-life and degradation all intervene. Measuring RNA and assuming protein can mislead you.',
 async run(){base();
  const g=el('g',{},svg);
  el('text',{x:60,y:60,'font-size':13,'font-weight':700,fill:IB,text:'mRNA level'},g);
  el('text',{x:60,y:230,'font-size':13,'font-weight':700,fill:GRN,text:'Protein level'},g);
  el('line',{x1:160,y1:160,x2:900,y2:160,stroke:'#94a3b8','stroke-width':1.5},g);
  el('line',{x1:160,y1:330,x2:900,y2:330,stroke:'#94a3b8','stroke-width':1.5},g);
  if(!await fade(g,350))return;
  for(let j=0;j<7;j++){const x=190+j*100;
   const b1=bar(x,160,52,MRNA[j]*13,IB,.7),b2=bar(x,330,52,PROT[j]*13,GRN,.7);
   b1.style.opacity=0;b2.style.opacity=0;
   el('text',{x:x+26,y:176,'text-anchor':'middle','font-size':11,fill:GREY,text:'Gene '+GN[j]},svg);
   el('text',{x:x+26,y:346,'text-anchor':'middle','font-size':11,fill:GREY,text:'Gene '+GN[j]},svg);
   if(!await tween(220,t=>{b1.style.opacity=t;b2.style.opacity=t}))return}
  for(const j of [1,4]){const x=190+j*100;
   const c=el('rect',{x:x-6,y:40,width:64,height:310,rx:8,fill:'none',stroke:RED,'stroke-width':2,'stroke-dasharray':'5 4'},svg);
   if(!await fade(c,300))return}
  fade(lab(480,384,'high mRNA, little protein, and the reverse',{col:RED,size:12.5}),200);
  fade(note(40,406,880,['Why measure protein directly','Because the thing you want to perturb, detect or dose against is the protein, not the transcript.','Typical mRNA–protein correlation across a proteome is moderate: useful for ranking, unreliable for any single gene.'],IB),350)}},

{title:'The problem: dynamic range',
 text:'In a tissue or a plasma sample, protein abundances span something like <b>ten orders of magnitude</b>. A handful of very abundant proteins, albumin above all, make up most of the material, while the cytokines and signalling proteins you usually care about sit at the very bottom. A method that simply measures what is most abundant will keep rediscovering albumin.',
 async run(){base();
  const g=el('g',{},svg);
  el('rect',{x:120,y:60,width:70,height:380,rx:8,fill:IB,'fill-opacity':.08,stroke:IB,'stroke-opacity':.4},g);
  el('text',{x:155,y:52,'text-anchor':'middle','font-size':11.5,'font-weight':700,fill:IB,text:'abundance'},g);
  for(let k=0;k<=10;k+=2){const y=440-k*38;
   el('line',{x1:120,y1:y,x2:190,y2:y,stroke:IB,'stroke-opacity':.25},g);
   el('text',{x:112,y:y+4,'text-anchor':'end','font-size':10.5,fill:GREY,text:'10'},g);
   el('text',{x:118,y:y-2,'text-anchor':'end','font-size':8,fill:GREY,text:''+k},g)}
  if(!await fade(g,400))return;
  const P=[[10,'Albumin','about half of all plasma protein by mass',RED],
   [8,'Immunoglobulins','abundant, and variable between people',AMB],
   [6,'Enzymes, transport proteins','the comfortable middle of the range',IB],
   [3,'Tissue leakage proteins','the useful disease biomarkers',GRN],
   [1,'Cytokines and signalling proteins','what you usually want, hardest to see',VIO]];
  for(const [k,n,d,c] of P){const y=440-k*38,gg=el('g',{},svg);
   el('circle',{cx:155,cy:y,r:9,fill:c},gg);
   el('path',{d:`M168,${y} L230,${y}`,stroke:c,'stroke-width':1.6},gg);
   el('text',{x:240,y:y-2,'font-size':13,'font-weight':700,fill:c,text:n},gg);
   el('text',{x:240,y:y+14,'font-size':11.5,fill:GREY,text:d},gg);
   if(!await fade(gg,330))return}
  fade(note(620,330,300,['The practical consequence','Plasma workflows often deplete','albumin and immunoglobulins first,','just to see anything underneath.'],RED),350)}},

{title:'How mass spectrometry does it',
 text:'The standard workflow is <b>bottom-up</b>: proteins are cut into peptides with trypsin, the peptides are separated by liquid chromatography, and the mass spectrometer weighs them and fragments them. Software then matches those fragment spectra back to peptide sequences from a database, and peptides are assembled into protein identifications and abundances.',
 hint:'Bottom-up means you never see the whole protein. You infer it from its peptides, and that makes protein inference and shared peptides a real analytical problem.',
 async run(){base();
  const items=[['1 · DIGEST','Trypsin cuts proteins','into peptides at','predictable sites'],
   ['2 · SEPARATE','Liquid chromatography','spreads the peptides','out over time'],
   ['3 · WEIGH','The mass spectrometer','measures mass-to-charge','for each peptide'],
   ['4 · FRAGMENT','Selected peptides are','smashed; the fragment','pattern spells the sequence'],
   ['5 · MATCH','Spectra are matched to','a sequence database,','peptides rolled up to proteins']];
  const gs=row(items,{y:60,h:116,col:IB,arrows:true});
  if(!await seq(gs,330))return;
  const sp=el('g',{},svg);
  el('line',{x1:120,y1:340,x2:840,y2:340,stroke:'#94a3b8','stroke-width':1.5},sp);
  el('text',{x:480,y:364,'text-anchor':'middle','font-size':11.5,fill:GREY,text:'m/z'},sp);
  const H=[18,52,30,88,24,61,15,40,74,22,35,12,48,28];
  H.forEach((h,j)=>el('line',{x1:150+j*50,y1:340,x2:150+j*50,y2:340-h*2.2,stroke:IB,'stroke-width':2.4},sp));
  el('text',{x:120,y:230,'font-size':12.5,'font-weight':700,fill:IB,text:'a fragment spectrum: the peptide’s fingerprint'},sp);
  if(!await fade(sp,500))return;
  fade(note(40,390,880,['Two flavours you will see in method sections','DDA (data-dependent): the instrument picks the most intense peptides to fragment. Fast, but what it picks varies between runs.','DIA (data-independent): it fragments everything in fixed windows. More consistent across samples, more complex to analyse.'],IB),350)}},

{title:'Mass spec is not the only option',
 text:'<b>Affinity panels</b> such as Olink and SomaScan use binders (antibodies or aptamers) against a fixed list of a few thousand proteins. They reach much lower abundances than mass spectrometry and are highly reproducible, but you only ever see what is on the panel. <b>Imaging</b> methods such as imaging mass cytometry and multiplexed immunofluorescence give fewer proteins still, but tell you which cell each one was in.',
 async run(){base();
  const items=[['MASS SPECTROMETRY','Thousands of proteins,','no fixed target list.','','Discovery-friendly, but','struggles at low abundance','and leaves gaps between runs.'],
   ['AFFINITY PANELS','Olink, SomaScan: binders','against a fixed set of','~1,000–11,000 proteins.','','Very sensitive and consistent,','but blind to anything off-panel.'],
   ['IMAGING','IMC and multiplexed','immunofluorescence:','tens of markers, kept','in place in the tissue.','','Fewer proteins, but single-cell','and spatial context.']];
  const cols=[IB,GRN,VIO],gs=[];
  items.forEach((it,j)=>gs.push(card(20+j*312,60,288,200,it,cols[j])));
  if(!await seq(gs,380))return;
  fade(note(40,290,880,['Choosing between them','If you do not know what you are looking for, start with mass spectrometry. If you have a hypothesis and need low-abundance','plasma proteins across many samples, use a panel. If the question is which cells express it, you need imaging.'],IB),350)}},

{title:'Post-translational modifications',
 text:'Abundance is only half the story. A protein can be present at exactly the same level and still be switched on or off by a <b>post-translational modification</b>: a phosphate added or removed, a sugar chain attached, a ubiquitin tag marking it for destruction. Signalling runs on these, so for many questions the modification state matters more than the amount of protein.',
 async run(){base();
  const g=el('g',{},svg);
  el('rect',{x:160,y:150,width:640,height:44,rx:22,fill:IB,'fill-opacity':.14,stroke:IB,'stroke-width':1.8},g);
  el('text',{x:480,y:178,'text-anchor':'middle','font-size':14,'font-weight':700,fill:IB,text:'one protein, same abundance'},g);
  if(!await fade(g,400))return;
  const M=[[280,'P','Phosphorylation',GRN,'switches activity on or off in seconds: the currency of signalling'],
   [480,'G','Glycosylation',AMB,'sugar chains that affect folding, stability and cell–cell recognition'],
   [680,'Ub','Ubiquitination',VIO,'tags the protein for degradation: it sets the protein’s lifetime']];
  let i=0;
  for(const [x,sym,name,c,d] of M){const gg=el('g',{},svg);
   el('line',{x1:x,y1:150,x2:x,y2:118,stroke:c,'stroke-width':2},gg);
   el('circle',{cx:x,cy:106,r:15,fill:c,'fill-opacity':.2,stroke:c,'stroke-width':1.8},gg);
   el('text',{x,y:111,'text-anchor':'middle','font-size':11,'font-weight':700,fill:c,text:sym},gg);
   el('text',{x,y:76,'text-anchor':'middle','font-size':12.5,'font-weight':700,fill:c,text:name},gg);
   el('text',{x:40,y:250+i*44,'font-size':12.5,'font-weight':700,fill:c,text:name},gg);
   el('text',{x:40,y:268+i*44,'font-size':11.5,fill:'#1f2937',text:d},gg);
   i++;
   if(!await fade(gg,380))return}
  fade(note(40,400,880,['How this shows up in the data','Mass spectrometry can measure many modifications directly, as a mass shift on the peptide that carries the site.','A phosphoproteomics experiment is reported per site, for example S473 of AKT1, not per protein, exactly like the histone marks in explainer 02.'],IB),350)}},

{title:'How the data differs from RNA-Seq',
 text:'Computationally, proteomics looks like RNA-Seq: a features × samples matrix, normalisation, then differential testing. Three differences matter. There are <b>far fewer features</b> (thousands, not tens of thousands), the values span a <b>much wider range</b>, and there are <b>many more missing values</b>. A missing value here often means “too low to detect” rather than “not measured”, which is a different statistical problem.',
 async run(){base();
  const items=[['FEWER FEATURES','A good mass spec run','quantifies a few thousand','proteins, against 20,000+','genes in an RNA-Seq run.'],
   ['WIDER RANGE','Abundances span orders','of magnitude, so values','are log-transformed before','almost anything else.'],
   ['MORE MISSINGNESS','Gaps are common, and','are often missing not at','random: low abundance','is why they are missing.']];
  const gs=row(items,{y:60,h:150,col:IB});
  if(!await seq(gs,380))return;
  const g=el('g',{},svg);
  el('text',{x:40,y:252,'font-size':13,'font-weight':700,fill:IB,text:'A proteomics matrix, schematically'},g);
  const R=[[1,1,1,1,1,1,1,1],[1,1,0,1,1,0,1,1],[1,0,0,1,0,0,1,0],[1,1,1,1,1,1,1,1],[0,1,0,0,1,0,0,1],[1,1,1,0,1,1,1,1]];
  R.forEach((r,i)=>{el('text',{x:48,y:290+i*26,'font-size':11,'font-weight':600,fill:GREY,text:'Protein '+GN[i]},g);
   r.forEach((v,j)=>{el('rect',{x:140+j*34,y:276+i*26,width:30,height:19,rx:3,fill:v?IB:'#fff','fill-opacity':v?.25+ (i%3)*.2:1,stroke:v?'none':RED,'stroke-dasharray':v?'':'3 2'},g);
    if(!v)el('text',{x:155+j*34,y:290+i*26,'text-anchor':'middle','font-size':10,fill:RED,text:'NA'},g)})});
  if(!await fade(g,450))return;
  fade(note(460,250,460,['What to do about the gaps','Filter on how often a protein was detected before you impute anything.','Imputing a missing-not-at-random value with the row mean invents','signal exactly where you have least evidence, so use a low-value or','model-based method, and say which you used.'],RED),350)}},
];
player(steps,(i,s)=>s.run(),{dur:10000});
''')

# ===========================================================================
FILES['17-metabolomics-lipidomics.html'] = dict(
 title='Metabolomics and lipidomics',
 sub='The small molecules: the layer that sits closest to the phenotype, and the hardest one to pin down.',
 aria='Metabolite classes, mass spectrometry, targeted versus untargeted analysis and metabolic modelling',
 vh=520,
 src='Metabolic modelling frameworks named in the Week 1 notes: genome-scale metabolic models (GEMs), COBRA and Escher.',
 js=r'''
const steps=[
{title:'The small molecules',
 text:'Metabolomics measures the <b>small molecules</b> in a sample: amino acids, organic acids, nucleotides, sugars, and lipids. <b>Lipidomics</b> is the part of this that concentrates on lipids, which are numerous, structurally similar and need their own methods. These molecules are the substrates and products of metabolism, so their levels are a direct readout of what the cell’s enzymes have been doing.',
 async run(){base();
  const C=[[170,150,62,'Amino acids','alanine, glycine,','glutamate',IB],
   [330,150,58,'Organic acids','lactate, citrate,','succinate',TEAL],
   [490,150,54,'Nucleotides','ATP, ADP,','AMP',VIO],
   [650,150,52,'Sugars','glucose,','fructose',AMB],
   [810,150,70,'Lipids','fatty acids, sterols,','phospholipids',PINK]];
  for(const [x,y,r,n,d1,d2,c] of C){const g=el('g',{},svg);
   el('circle',{cx:x,cy:y,r,fill:c,'fill-opacity':.14,stroke:c,'stroke-width':1.8},g);
   el('text',{x,y:y+4,'text-anchor':'middle','font-size':13,'font-weight':700,fill:c,text:n},g);
   const co=n==='Lipids'?r+42:r+22;  /* lipids sit inside the dashed lipidomics ring */
   el('text',{x,y:y+co,'text-anchor':'middle','font-size':11,fill:GREY,text:d1},g);
   el('text',{x,y:y+co+14,'text-anchor':'middle','font-size':11,fill:GREY,text:d2},g);
   if(!await fade(g,320))return}
  const lp=el('g',{},svg);
  el('circle',{cx:810,cy:150,r:84,fill:'none',stroke:PINK,'stroke-width':2.4,'stroke-dasharray':'6 4'},lp);
  el('text',{x:810,y:40,'text-anchor':'middle','font-size':13,'font-weight':700,fill:PINK,text:'lipidomics'},lp);
  el('text',{x:810,y:56,'text-anchor':'middle','font-size':11,fill:PINK,text:'the same methods, aimed at lipids'},lp);
  if(!await fade(lp,400))return;
  fade(note(40,300,420,['Closest to the phenotype','These levels change within minutes of a meal, a dose','or a change in oxygen. That makes them sensitive, and','means a result can reflect the sampling, not the biology.'],IB),300);
  fade(note(500,300,420,['Closest to the environment','This is where the exposome enters: diet, pollutants,','drugs and the metabolites your gut microbes make','all show up in the same measurement.'],AMB),380);
  fade(note(40,420,880,['Scale','A human metabolome is thousands of molecules, not tens of thousands of genes, but far more chemically varied,','which is why no single method sees all of it.'],IB),450)}},

{title:'Separate, then weigh',
 text:'Nearly all of this is <b>mass spectrometry</b> with a separation step in front. <b>LC-MS</b> (liquid chromatography) is the workhorse; <b>GC-MS</b> suits small volatile molecules; <b>NMR</b> works on a different principle altogether: less sensitive, but highly reproducible, and it leaves the sample intact. Chromatography spreads molecules out in time, so the mass spectrometer sees a few at once rather than all of them.',
 async run(){base();
  const col=el('g',{},svg);
  el('rect',{x:60,y:70,width:70,height:230,rx:10,fill:IB,'fill-opacity':.08,stroke:IB},col);
  el('text',{x:95,y:60,'text-anchor':'middle','font-size':12,'font-weight':700,fill:IB,text:'column'},col);
  if(!await fade(col,350))return;
  const CL=[[TEAL,0],[PINK,1],[AMB,2],[VIO,3]];
  const dots=CL.map(([c])=>el('circle',{cx:95,cy:90,r:8,fill:c},svg));
  if(!await tween(1400,t=>dots.forEach((d,j)=>d.setAttribute('cy',90+t*(140+j*42)))))return;
  const tr=el('g',{},svg);
  el('line',{x1:180,y1:300,x2:900,y2:300,stroke:'#94a3b8','stroke-width':1.5},tr);
  el('text',{x:540,y:326,'text-anchor':'middle','font-size':11.5,fill:GREY,text:'retention time: when each molecule comes off the column'},tr);
  CL.forEach(([c],j)=>{const x=250+j*170;
   el('path',{d:`M${x-26},300 Q${x},${300-70-j*8} ${x+26},300`,fill:c,'fill-opacity':.25,stroke:c,'stroke-width':2},tr)});
  if(!await fade(tr,450))return;
  const ms=el('g',{},svg);
  el('line',{x1:180,y1:430,x2:900,y2:430,stroke:'#94a3b8','stroke-width':1.5},ms);
  el('text',{x:540,y:452,'text-anchor':'middle','font-size':11.5,fill:GREY,text:'m/z: the mass spectrum of one of those peaks'},ms);
  [14,40,22,66,18,52,30,12,44,20].forEach((h,j)=>el('line',{x1:230+j*70,y1:430,x2:230+j*70,y2:430-h*2.6,stroke:IB,'stroke-width':2.4},ms));
  el('text',{x:180,y:356,'font-size':12.5,'font-weight':700,fill:IB,text:'A metabolite is identified by both: retention time AND accurate mass.'},ms);
  if(!await fade(ms,450))return;
  fade(note(620,56,300,['Three platforms','LC-MS: the default, broadest coverage','GC-MS: volatile and derivatised molecules','NMR: lower sensitivity, highly reproducible,','non-destructive, good for biofluids'],IB),350)}},

{title:'Targeted or untargeted',
 text:'A <b>targeted</b> assay measures a defined panel of known metabolites, with standards, and gives you real concentrations you can compare between studies. An <b>untargeted</b> run measures everything it can detect and asks what differs. That is how you find the unexpected, at the cost that many of the significant features cannot be identified at all.',
 hint:'Reported identification confidence matters: a matched standard is not the same as a formula guessed from accurate mass alone. Check which level a paper is claiming.',
 async run(){base();
  const A=el('g',{},svg);
  el('rect',{x:40,y:60,width:420,height:330,rx:12,fill:'#fff',stroke:GRN,'stroke-width':1.8},A);
  el('rect',{x:40,y:60,width:420,height:5,rx:2,fill:GRN},A);
  el('text',{x:250,y:92,'text-anchor':'middle','font-size':15,'font-weight':700,fill:GRN,text:'Targeted'},A);
  ['A defined panel of known metabolites,','measured against authentic standards.','','✓ real concentrations, comparable','✓ sensitive and reproducible','✓ straightforward to interpret','','✗ you only find what you looked for'].forEach((l,j)=>
   el('text',{x:70,y:124+j*26,'font-size':12.5,fill:l[0]==='✗'?RED:'#1f2937',text:l},A));
  if(!await fade(A,400))return;
  const B=el('g',{},svg);
  el('rect',{x:500,y:60,width:420,height:330,rx:12,fill:'#fff',stroke:VIO,'stroke-width':1.8},B);
  el('rect',{x:500,y:60,width:420,height:5,rx:2,fill:VIO},B);
  el('text',{x:710,y:92,'text-anchor':'middle','font-size':15,'font-weight':700,fill:VIO,text:'Untargeted'},B);
  ['Measure every feature the instrument sees,','then ask which ones differ.','','✓ discovery: finds the unexpected','✓ broad coverage in one run','','✗ many features never get identified','✗ semi-quantitative, hard to compare across labs'].forEach((l,j)=>
   el('text',{x:530,y:124+j*26,'font-size':12.5,fill:l[0]==='✗'?RED:'#1f2937',text:l},B));
  if(!await fade(B,400))return;
  fade(note(40,410,880,['In practice','Many studies do both: untargeted to generate the hypothesis, then a targeted assay on the handful of metabolites that survived,','in a fresh set of samples. That second step is what turns a feature into a result.'],IB),350)}},

{title:'Why it is hard: everything moves',
 text:'The metabolome is the most <b>volatile</b> layer. It responds within minutes to your last meal, the time of day, exercise, medication and stress, and some metabolites degrade in the tube before you ever measure them. None of that is noise in a technical sense. It is real biology. But it will swamp your effect if the sampling is not controlled.',
 async run(){base();
  const g=el('g',{},svg);
  el('line',{x1:60,y1:236,x2:900,y2:236,stroke:'#94a3b8','stroke-width':1.5},g);
  el('text',{x:480,y:314,'text-anchor':'middle','font-size':11.5,fill:GREY,text:'time of day'},g);
  if(!await fade(g,300))return;
  const pts=[];for(let j=0;j<=84;j++){const x=60+j*10;
   const y=236-(40*Math.sin(j/8)+26*Math.sin(j/2.6)+(j>28&&j<40?60:0)+(j>58&&j<66?-40:0))*.7;pts.push(`${x},${y}`)}
  const ln=el('path',{d:'M'+pts.join(' L'),fill:'none',stroke:IB,'stroke-width':2.6},svg);
  if(!await grow(ln,1600))return;
  const E=[[340,'meal',AMB,100],[640,'drug dose',VIO,320]];
  for(const [x,t,c,y0] of E){const gg=el('g',{},svg);
   el('line',{x1:x,y1:64,x2:x,y2:258,stroke:c,'stroke-width':1.8,'stroke-dasharray':'5 4'},gg);
   el('text',{x,y:54,'text-anchor':'middle','font-size':12,'font-weight':700,fill:c,text:t},gg);
   if(!await fade(gg,300))return}
  fade(note(40,330,420,['Control the sampling, or model it','Fasting state, time of day, medication and storage time','belong in your metadata and in your model. If they were','not recorded, you cannot separate them from the effect.'],RED),300);
  fade(note(500,330,420,['The exposome arrives here','Diet, pollutants, drugs and microbial metabolites all enter','the body as small molecules. Some of your strongest','signals will not be human metabolism at all.'],AMB),380)}},

{title:'From levels to flux',
 text:'A concentration is a snapshot. What you usually want to know is the <b>flux</b>: how fast material is moving through a pathway. That is what <b>genome-scale metabolic models</b> are for: a reconstruction of every reaction an organism can catalyse, with the genes encoding each enzyme attached, so you can ask which routes are consistent with the levels you measured. <b>COBRA</b> is the standard modelling framework and <b>Escher</b> the standard way to draw the result.',
 async run(){base();
  const N={a:[120,130],b:[300,90],c:[300,200],d:[480,140],e:[660,90],f:[660,200],g:[840,140]};
  const E=[['a','b',3],['a','c',6],['b','d',2],['c','d',7],['d','e',8],['d','f',2],['e','g',7],['f','g',2]];
  const gl=el('g',{},svg);
  for(const [u,v,w] of E){const [x1,y1]=N[u],[x2,y2]=N[v];
   el('line',{x1,y1,x2,y2,stroke:IB,'stroke-width':w,'stroke-opacity':.35+w*.06,'marker-end':'url(#ab)'},gl)}
  for(const k in N){const [x,y]=N[k];
   el('circle',{cx:x,cy:y,r:17,fill:'#fff',stroke:IB,'stroke-width':2},gl);
   el('text',{x,y:y+5,'text-anchor':'middle','font-size':12,'font-weight':700,fill:IB,text:k.toUpperCase()},gl)}
  if(!await fade(gl,600))return;
  fade(lab(480,250,'thicker arrow = more flux through that reaction',{col:GREY,size:12,italic:true}),200);
  const items=[['THE MODEL','A genome-scale metabolic model lists','every reaction the organism can run,','with the gene for each enzyme attached.'],
   ['THE CONSTRAINTS','Measured metabolite levels, uptake rates','and gene expression narrow down which','flux distributions are actually possible.'],
   ['THE TOOLS','COBRA for the modelling, Escher for','drawing pathway maps, both standard,','both with well-established human models.']];
  const gs=row(items,{y:300,h:110,col:IB});
  if(!await seq(gs,350))return;
  fade(note(40,428,880,['Why this layer rewards modelling','Metabolites are shared between pathways, so a single changed level rarely points at one cause on its own.','Putting the measurements onto a network is often the only way to turn them into a mechanism.'],IB),350)}},
];
player(steps,(i,s)=>s.run(),{dur:10000});
''')

# ===========================================================================
FILES['18-microbiome.html'] = dict(
 title='The microbiome',
 sub='Who is there, what they are doing, and why compositional data needs care.',
 aria='Microbial communities, 16S and shotgun metagenomics, and compositional data',
 vh=520,
 src='Tools and resources named in the Week 1 notes: QIIME, MGnify (EBI) and the Human Microbiome Project.',
 js=r'''
const TAXA=[['Bacteroides',IB],['Firmicutes',AMB],['Proteobacteria',TEAL],['Actinobacteria',VIO],['other',GREY]];

const steps=[
{title:'Communities, not organisms',
 text:'The microbiome is the community of microbes living in and on us: gut, skin, mouth, airways and more. Each site has its own characteristic mix. The catch is that <b>most of these organisms cannot be cultured</b>, so we do not grow them and identify them one at a time. We sequence the whole community at once and work out who was in it from the DNA.',
 async run(){base();
  /* each site: x, caption lines, how many organisms to draw, and the mix of taxa */
  const S=[['Gut',140,['by far the densest:','thousands of species'],34,[9,8,2,2,1],3],
   ['Skin',330,['dry, oily and moist','sites differ sharply'],22,[1,3,4,8,2],5],
   ['Oral',520,['distinct communities on','teeth, tongue, cheek'],28,[3,5,6,2,2],7],
   ['Airway',710,['sparse, and contested','for a long time'],12,[2,2,5,1,1],11],
   ['Vaginal',880,['often dominated by','a single genus'],24,[1,11,1,1,1],13]];
  for(const [n,x,dd,cnt,mix,seed] of S){const g=el('g',{},svg);
   el('text',{x,y:60,'text-anchor':'middle','font-size':14,'font-weight':700,fill:IB,text:n},g);
   const pool=[];mix.forEach((w,t)=>{for(let q=0;q<w;q++)pool.push(t)});
   for(let j=0;j<cnt;j++){const a=j*2.39996+seed,r=8+Math.sqrt(j/cnt)*46;
    el('circle',{cx:x+Math.cos(a)*r*1.35,cy:150+Math.sin(a)*r*.85,r:3+((j*7)%4),
     fill:TAXA[pool[(j*7)%pool.length]][1],'fill-opacity':.65},g)}
   el('text',{x,y:250,'text-anchor':'middle','font-size':11,fill:GREY,text:dd[0]},g);
   el('text',{x,y:264,'text-anchor':'middle','font-size':11,fill:GREY,text:dd[1]},g);
   if(!await fade(g,330))return}
  fade(note(40,300,420,['Why not just culture them','Most gut organisms are anaerobes with unknown growth','requirements. Culturing even one sample’s community','would be a research project in itself.'],IB),300);
  fade(note(500,300,420,['So we sequence instead','Extract all the DNA in the sample, sequence it, and','identify who was there from the sequences. Two','standard ways to do that: the next two steps.'],IB),380)}},

{title:'16S: a barcode for bacteria',
 text:'The 16S rRNA gene is present in every bacterium and has a useful structure: stretches that are <b>almost identical</b> in all bacteria, alternating with <b>hypervariable regions</b> (V1–V9) that differ between taxa. You put primers in the conserved stretches, amplify one variable region, and sequence just that. It is cheap and fast, and it typically resolves the community down to <b>genus</b> level.',
 async run(){base();
  const g=el('g',{},svg);
  el('rect',{x:60,y:120,width:840,height:40,rx:6,fill:'#e2e8f0'},g);
  el('text',{x:60,y:106,'font-size':13,'font-weight':700,fill:IB,text:'the 16S rRNA gene'},g);
  el('text',{x:900,y:106,'text-anchor':'end','font-size':11.5,fill:GREY,text:'grey = conserved in nearly all bacteria'},g);
  for(let v=0;v<9;v++){const x=92+v*92;
   el('rect',{x,y:120,width:56,height:40,rx:4,fill:IB,'fill-opacity':.55},g);
   el('text',{x:x+28,y:145,'text-anchor':'middle','font-size':11.5,'font-weight':700,fill:'#fff',text:'V'+(v+1)},g)}
  if(!await fade(g,450))return;
  const p=el('g',{},svg);
  for(const x of [330,432]){el('path',{d:`M${x},186 L${x},166`,stroke:GRN,'stroke-width':2.4,'marker-end':'url(#agr)'},p)}
  el('text',{x:381,y:206,'text-anchor':'middle','font-size':12.5,'font-weight':700,fill:GRN,text:'primers sit in the conserved regions'},p);
  el('rect',{x:324,y:114,width:114,height:52,rx:6,fill:'none',stroke:GRN,'stroke-width':2.4},p);
  if(!await fade(p,450))return;
  const amp=el('g',{},svg);
  el('text',{x:60,y:250,'font-size':12.5,'font-weight':700,fill:IB,text:'amplify and sequence just that region, in every organism at once:'},amp);
  for(let j=0;j<5;j++){const y=272+j*26;
   el('rect',{x:60,y,width:150,height:18,rx:3,fill:TAXA[j][1],'fill-opacity':.5},amp);
   el('text',{x:224,y:y+14,'font-size':11.5,fill:'#1f2937',text:TAXA[j][0]},amp)}
  if(!await fade(amp,450))return;
  fade(note(420,250,500,['What you get, and what you do not','✓ cheap, fast, works on low-biomass samples','✓ enough to compare communities between groups','✗ usually only genus level: species and strain are out of reach','✗ copy number of the 16S gene varies between organisms, which','   distorts the apparent abundances','✗ bacteria and archaea only: no viruses, no fungi'],IB),350)}},

{title:'Shotgun metagenomics: sequence everything',
 text:'Instead of amplifying one gene, fragment and sequence <b>all</b> the DNA in the sample. You get much finer taxonomic resolution, down to species and often strain, and because you are reading whole genomes you also see the <b>genes</b> the community carries: antibiotic resistance, metabolic capability, virulence factors. It costs more, needs more biomass, and the host DNA has to be filtered out.',
 async run(){base();
  const items=[['THE SAMPLE','All DNA from every','organism present, plus','a lot of human DNA'],
   ['FRAGMENT & SEQUENCE','No amplicon, no primers:','short reads from across','every genome in the tube'],
   ['WHO IS THERE','Reads matched to reference','genomes give species and','often strain-level calls'],
   ['WHAT THEY CAN DO','Genes are annotated too:','resistance, metabolism,','virulence: the gene catalogue']];
  const gs=row(items,{y:60,h:116,col:IB,arrows:true});
  if(!await seq(gs,340))return;
  const cmp=el('g',{},svg);
  el('text',{x:40,y:230,'font-size':13,'font-weight':700,fill:IB,text:'Resolution'},cmp);
  const L=['Phylum','Class','Order','Family','Genus','Species','Strain'];
  L.forEach((l,j)=>{const x=60+j*125;
   el('rect',{x,y:250,width:110,height:34,rx:6,fill:j<5?IB:'#fff','fill-opacity':j<5?.18:1,stroke:IB,'stroke-opacity':.5},cmp);
   el('text',{x:x+55,y:272,'text-anchor':'middle','font-size':11.5,'font-weight':600,fill:IB,text:l},cmp)});
  el('path',{d:'M60,304 L685,304',stroke:IB,'stroke-width':2.4},cmp);
  el('text',{x:372,y:324,'text-anchor':'middle','font-size':12,'font-weight':700,fill:IB,text:'16S typically reaches about here'},cmp);
  el('path',{d:'M60,342 L935,342',stroke:GRN,'stroke-width':2.4},cmp);
  el('text',{x:497,y:362,'text-anchor':'middle','font-size':12,'font-weight':700,fill:GRN,text:'shotgun metagenomics'},cmp);
  if(!await fade(cmp,500))return;
  fade(note(40,386,880,['Choosing between them','16S for many samples on a budget, or for low-biomass sites where there is barely any DNA to begin with.','Shotgun when you need species or strain resolution, or when the question is about function rather than composition.'],IB),350)}},

{title:'Beyond who is there',
 text:'DNA tells you who is present and what they <b>could</b> do. To find out what they are actually doing you need the other layers, applied to the community: <b>metatranscriptomics</b> for the genes being expressed, <b>metaproteomics</b> for the proteins made, and <b>microbial metabolomics</b> for the molecules they release. Those molecules are how the microbiome reaches the rest of the body.',
 async run(){base();
  const L=[['METAGENOMICS','DNA','who is there, and','what they could do',IB],
   ['METATRANSCRIPTOMICS','RNA','which genes they are','actually expressing',TEAL],
   ['METAPROTEOMICS','Protein','which proteins are','present in the community',GRN],
   ['MICROBIAL METABOLOMICS','Metabolites','what they release, the','molecules that reach us',AMB]];
  const w=215,gap=20;
  for(let j=0;j<4;j++){const [t,mol,d1,d2,c]=L[j],x=20+j*(w+gap),g=el('g',{},svg);
   el('rect',{x,y:70,width:w,height:150,rx:12,fill:'#fff',stroke:c,'stroke-width':1.6},g);
   el('rect',{x,y:70,width:w,height:5,rx:2,fill:c},g);
   el('text',{x:x+w/2,y:98,'text-anchor':'middle','font-size':10.5,'font-weight':700,fill:c,text:t},g);
   el('text',{x:x+w/2,y:134,'text-anchor':'middle','font-size':19,'font-weight':700,fill:c,text:mol},g);
   el('text',{x:x+w/2,y:168,'text-anchor':'middle','font-size':11.5,text:d1},g);
   el('text',{x:x+w/2,y:184,'text-anchor':'middle','font-size':11.5,text:d2},g);
   if(j<3)el('path',{d:`M${x+w+2},145 L${x+w+gap-4},145`,stroke:c,'stroke-width':2,'marker-end':'url(#ab)'},svg);
   if(!await fade(g,340))return}
  fade(lab(480,250,'the same omics layers as explainer 01, applied to a community instead of one organism',{col:GREY,size:12.5,italic:true}),200);
  const g2=el('g',{},svg);
  el('rect',{x:260,y:290,width:440,height:50,rx:10,fill:AMB,'fill-opacity':.12,stroke:AMB,'stroke-width':1.8},g2);
  el('text',{x:480,y:320,'text-anchor':'middle','font-size':13.5,'font-weight':700,fill:AMB,text:'microbial metabolites enter your metabolome'},g2);
  el('path',{d:'M480,346 L480,378',stroke:AMB,'stroke-width':2.4,'marker-end':'url(#aa)'},g2);
  if(!await fade(g2,400))return;
  fade(note(40,386,880,['Why this matters for multi-omics','Short-chain fatty acids, bile acid derivatives and other microbial products are measured as part of your host metabolomics,','whether or not you planned for them. The microbiome is one of the largest single sources of variation in a human metabolome.'],AMB),350)}},

{title:'The data is compositional',
 text:'A sequencing run gives you <b>proportions</b>, not absolute counts: the totals are set by how much you sequenced, not by how many microbes were in the gut. So the values are constrained to sum to one, and if one taxon genuinely increases, every other taxon <b>appears</b> to decrease even when nothing happened to it. Standard tests assume independent features and will happily report those apparent drops as findings.',
 hint:'This is why microbiome papers use methods built for compositional data, such as CLR transforms, ALDEx2 and ANCOM-BC, rather than treating relative abundances as ordinary measurements.',
 async run(){base();
  const A=[34,26,18,12,10],B=[58,17,12,8,5],SC=2.6,TOP=100;
  function stack(x,vals,title){const g=el('g',{},svg);let y=TOP;
   el('text',{x:x+70,y:TOP-18,'text-anchor':'middle','font-size':13,'font-weight':700,fill:IB,text:title},g);
   vals.forEach((v,j)=>{const h=v*SC;
    el('rect',{x,y,width:140,height:h,fill:TAXA[j][1],'fill-opacity':.65},g);
    if(h>22)el('text',{x:x+70,y:y+h/2+4,'text-anchor':'middle','font-size':11,'font-weight':700,fill:'#fff',text:v+'%'},g);
    y+=h});
   el('rect',{x,y:TOP,width:140,height:100*SC,rx:4,fill:'none',stroke:'#94a3b8'},g);
   return g}
  const s1=stack(140,A,'Healthy');
  if(!await fade(s1,450))return;
  const s2=stack(380,B,'Patient');
  if(!await fade(s2,450))return;
  const ann=el('g',{},svg);
  el('path',{d:'M536,145 L596,145',stroke:RED,'stroke-width':2.2,'marker-end':'url(#ar)'},ann);
  el('text',{x:606,y:141,'font-size':12.5,'font-weight':700,fill:RED,text:'this one really did increase'},ann);
  el('path',{d:'M536,290 L596,290',stroke:AMB,'stroke-width':2.2,'stroke-dasharray':'5 4','marker-end':'url(#aa)'},ann);
  el('text',{x:606,y:278,'font-size':12.5,'font-weight':700,fill:AMB,text:'these only look smaller'},ann);
  el('text',{x:606,y:296,'font-size':11.5,fill:'#1f2937',text:'because the first one grew \u2014 the bar'},ann);
  el('text',{x:606,y:312,'font-size':11.5,fill:'#1f2937',text:'has to add up to 100% either way'},ann);
  if(!await fade(ann,450))return;
  const lg=el('g',{},svg);
  TAXA.forEach((t,j)=>{const x=40+j*182;
   el('rect',{x,y:378,width:14,height:14,rx:3,fill:t[1],'fill-opacity':.65},lg);
   el('text',{x:x+22,y:390,'font-size':11.5,fill:'#1f2937',text:t[0]},lg)});
  if(!await fade(lg,350))return;
  fade(note(40,412,440,['Tools and resources','QIIME for the analysis pipeline \u00b7 MGnify (EBI) for public','metagenomes \u00b7 Human Microbiome Project for reference data'],IB),350);
  fade(note(500,412,440,['Also remember','Healthy people differ enormously from one another, and diet,','smoking and medication all shift the community \u2014 match your groups.'],AMB),420)}},
];
player(steps,(i,s)=>s.run(),{dur:10000});
''')

for name, d in FILES.items():
    html = (TPL.replace('@@TITLE@@', d['title']).replace('@@SUB@@', d['sub'])
               .replace('@@ARIA@@', d['aria']).replace('@@VH@@', str(d['vh']))
               .replace('@@SRC@@', d['src']).replace('@@JS@@', d['js']))
    (OUT / name).write_text(html)
    print('wrote', name, len(html))
