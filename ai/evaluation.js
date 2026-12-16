/* Pure transcript evaluation utilities. No browser APIs or network. */
(function(root,factory){
  const api=factory();
  if(typeof module==='object'&&module.exports)module.exports=api;
  else root.ArabicEvaluation=api;
})(typeof globalThis!=='undefined'?globalThis:this,function(){
  'use strict';
  function normalize(value,options={}){
    let s=String(value??'').normalize('NFC');
    if(options.arabic)s=s.replace(/[\u064B-\u065F\u0670\u0640]/gu,'').replace(/[أإآٱ]/gu,'ا');
    if(options.punctuation)s=s.replace(/[\p{P}]/gu,' ');
    return s.trim().replace(/\s+/gu,' ');
  }
  const words=s=>s?s.split(' '):[];
  const chars=s=>Array.from(s.replace(/\s/gu,''));
  function align(a,b){
    const n=a.length,m=b.length;
    const d=Array.from({length:n+1},()=>new Uint32Array(m+1));
    for(let i=0;i<=n;i++)d[i][0]=i;
    for(let j=0;j<=m;j++)d[0][j]=j;
    for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)
      d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+Number(a[i-1]!==b[j-1]));
    let i=n,j=m,operations=[],counts={equal:0,substitution:0,deletion:0,insertion:0};
    while(i||j){
      let op;
      if(i&&j&&a[i-1]===b[j-1]&&d[i][j]===d[i-1][j-1])op={type:'equal',reference:a[--i],hypothesis:b[--j]};
      else if(i&&j&&d[i][j]===d[i-1][j-1]+1)op={type:'substitution',reference:a[--i],hypothesis:b[--j]};
      else if(i&&d[i][j]===d[i-1][j]+1)op={type:'deletion',reference:a[--i],hypothesis:null};
      else op={type:'insertion',reference:null,hypothesis:b[--j]};
      operations.push(op);counts[op.type]++;
    }
    const edits=d[n][m];
    return {referenceUnits:n,hypothesisUnits:m,edits,rate:n?edits/n:null,counts,operations:operations.reverse()};
  }
  function evaluate(reference,hypothesis,options={}){
    const r=normalize(reference,options),h=normalize(hypothesis,options);
    return {reference:r,hypothesis:h,word:align(words(r),words(h)),character:align(chars(r),chars(h))};
  }
  return {normalize,align,evaluate};
});
