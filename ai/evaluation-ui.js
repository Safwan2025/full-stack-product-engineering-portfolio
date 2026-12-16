/* Evaluation dashboard: pure evaluation.js is loaded first. */
(()=>{
'use strict';
const $=id=>document.getElementById(id);
const {evaluate}=window.ArabicEvaluation;
const scenarios=[
  {name:'Arabic diacritics & spelling',ref:'تُساعِدُ التقنيةُ في تعلُّم اللغة العربية',hyp:'تساعد التقنية في تعلم اللغة العربيه'},
  {name:'Substitution & deletion',ref:'الذكاء الاصطناعي يساعد في تحليل البيانات العربية',hyp:'الذكاء الصناعي يساعد تحليل البيانات العربية'},
  {name:'Insertion & punctuation',ref:'مرحبا بكم في الدوحة',hyp:'مرحبا بكم جميعا، في الدوحة!'},
  {name:'Clean transcript',ref:'نعمل على تطوير تقنيات اللغة العربية',hyp:'نعمل على تطوير تقنيات اللغة العربية'}
];
let source='Illustrative example',latest=null;
const percent=v=>v===null?'N/A':(100*v).toFixed(1)+'%';
const options=()=>({arabic:$('norm').checked,punctuation:$('punctuation').checked});
function download(name,data){const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json;charset=utf-8'}));let a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
function update(){
  const ref=$('ref').value,hyp=$('hyp').value,opt=options(),v=evaluate(ref,hyp,opt),raw=evaluate(ref,hyp,{});
  latest={schemaVersion:1,source,normalization:opt,input:{reference:ref,hypothesis:hyp},raw,processed:v};
  for(const [m,id,count] of [[v.word,'wer','wc'],[v.character,'cer','cc']]){$(id).textContent=percent(m.rate);$(count).textContent=m.edits+' edits / '+m.referenceUnits+' reference units'}
  $('bar').style.width=(v.character.rate===null?0:Math.min(100,v.character.rate*100))+'%';
  $('output').textContent=v.hypothesis||'—';
  $('raw-wer').textContent=percent(raw.word.rate);$('raw-cer').textContent=percent(raw.character.rate);
  $('eval-source').textContent=source;
  const counts=v.word.counts,total=v.word.operations.length;
  for(const [key,id] of [['equal','match'],['substitution','sub'],['deletion','del'],['insertion','ins']]){
    $('count-'+id).textContent=counts[key];$('part-'+id).style.width=(total?counts[key]/total*100:0)+'%';
  }
  const alignment=$('alignment');alignment.replaceChildren();
  if(!total){alignment.textContent='No words to align.';return}
  for(const op of v.word.operations){
    const cell=document.createElement('div');cell.className='align-token '+op.type;
    const r=document.createElement('span'),h=document.createElement('span'),l=document.createElement('small');
    r.textContent=op.reference??'∅';h.textContent=op.hypothesis??'∅';l.textContent=op.type;
    r.dir=h.dir='auto';cell.append(r,h,l);alignment.append(cell);
  }
}
function importHyp(text,label){const s=String(text||'');if(!s.trim())return;source=label+(s.length>500?' (first 500 characters)':'');$('hyp').value=s.slice(0,500);$('scenario').value='custom';update();$('lab').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});$('ref').focus({preventScroll:true})}
window.importEvaluationHypothesis=importHyp;
const select=$('scenario');for(let i=0;i<scenarios.length;i++){let o=document.createElement('option');o.value=String(i);o.textContent=scenarios[i].name;select.append(o)}
function example(i){const v=scenarios[i];$('ref').value=v.ref;$('hyp').value=v.hyp;$('norm').checked=true;$('punctuation').checked=false;select.value=String(i);source='Illustrative example: '+v.name;update()}
select.addEventListener('change',()=>{if(select.value!=='custom')example(Number(select.value))});
for(const id of ['ref','hyp'])$(id).addEventListener('input',()=>{select.value='custom';source=id==='hyp'?'User-edited hypothesis':source;update()});
for(const id of ['norm','punctuation'])$(id).addEventListener('change',update);
$('reset').addEventListener('click',()=>example(0));
$('eval-export').addEventListener('click',()=>{if(latest)download('arabic-asr-evaluation.json',latest)});
example(0);
})();
