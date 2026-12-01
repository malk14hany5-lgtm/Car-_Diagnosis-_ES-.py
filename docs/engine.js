/* engine.js: محرك الاستدلال (Inference Engine)
   Forward chaining + Certainty Factors */
function infer(input){
 var facts=Object.assign({},input),fired={},trace=[],changed=true;
 while(changed){
  changed=false;
  R.forEach(function(r){
   if(fired[r[0]])return;
   if(!r[1].every(function(c){return (facts[c]||0)>=THRESHOLD;}))return;
   var p=Math.min.apply(null,r[1].map(function(c){return facts[c];}));
   var res=p*r[3],old=facts[r[2]]||0;
   facts[r[2]]=old+res*(1-old);
   fired[r[0]]=1;trace.push({r:r,p:p,res:res});changed=true;
  });
 }
 return {facts:facts,trace:trace};
}
