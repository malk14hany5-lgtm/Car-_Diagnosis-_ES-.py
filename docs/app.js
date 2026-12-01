/* app.js: الواجهة (User Interface + Explanation)
   بناء قائمة الأعراض، قراءة اختيارات المستخدم، وعرض النتائج والشرح */
var L={};S.forEach(function(s){L[s[0]]=s[1];});
var G=[["أصوات","🔊",["knocking_noise","squeal_brake","grinding_brake","whine_steering","clicking_start"]],["لمبات الطبلون","🚨",["check_engine","oil_light","battery_light","brake_light"]],["الحرارة والدخان","🌡️",["overheating","coolant_low","steam_hood","white_smoke","blue_smoke","black_smoke"]],["التشغيل والكهربا","🔋",["engine_no_crank","slow_crank","dim_lights"]],["الأداء والقيادة","🛞",["soft_pedal","rough_idle","low_power","high_fuel","pulling_side","vibration_steering"]]];
var state={},qs=document.getElementById("qs");
function count(){var n=Object.keys(state).filter(function(k){return state[k]>0;}).length;document.getElementById("cnt").textContent=n+" أعراض مختارة";}
G.forEach(function(g){
 var sec=document.createElement("section");sec.className="grp";
 sec.innerHTML="<h2><i>"+g[1]+"</i>"+g[0]+"</h2>";
 g[2].forEach(function(k){
  state[k]=0;
  var d=document.createElement("div");d.className="row";
  d.innerHTML="<span>"+L[k]+'</span><div class="seg"><button class="on" data-v="0">لا</button><button class="m" data-v="0.5">أحياناً</button><button class="y" data-v="1">أيوه</button></div>';
  d.querySelectorAll("button").forEach(function(b){b.addEventListener("click",function(){
   d.querySelectorAll("button").forEach(function(x){x.classList.remove("on");});
   b.classList.add("on");state[k]=Number(b.dataset.v);d.className="row"+(state[k]?" act":"");count();
  });});
  sec.appendChild(d);
 });
 qs.appendChild(sec);
});
count();
function ring(p){var C=2*Math.PI*34;return '<svg viewBox="0 0 80 80" class="ring"><circle class="t" cx="40" cy="40" r="34"/><circle class="f" cx="40" cy="40" r="34" transform="rotate(-90 40 40)" stroke-dasharray="'+C.toFixed(1)+'" stroke-dashoffset="'+(C*(1-p/100)).toFixed(1)+'"/><text x="40" y="46" text-anchor="middle">'+p+'%</text></svg>';}
document.getElementById("reset").addEventListener("click",function(){
 document.querySelectorAll(".seg button:first-child").forEach(function(b){b.click();});
 document.getElementById("out").innerHTML="";window.scrollTo({top:0,behavior:"smooth"});
});
document.getElementById("go").addEventListener("click",function(){
 var o=infer(state),box=document.getElementById("out");
 var res=Object.keys(F).filter(function(f){return o.facts[f]!==undefined;}).map(function(f){return [f,o.facts[f]];}).sort(function(a,b){return b[1]-a[1];}).slice(0,3);
 if(!res.length){box.innerHTML='<div class="empty">مفيش تشخيص واضح من الأعراض دي، يفضل فحص في ورشة.</div>';return;}
 box.innerHTML='<h2 class="rt2">نتيجة التشخيص</h2>'+res.map(function(x,i){
  var f=x[0],pct=Math.round(Math.min(x[1],1)*100);
  var why=o.trace.filter(function(t){return t.r[2]===f;}).map(function(t){
   return "<p><b>"+t.r[0]+"</b>: IF "+t.r[1].join(" + ")+" THEN "+f+" (rule CF "+t.r[3]+", premise CF "+t.p.toFixed(2)+" = "+t.res.toFixed(2)+")</p>";
  }).join("");
  return '<div class="res'+(i===0?" first":"")+'">'+(i===0?'<div class="rank">الأرجح</div>':"")+'<div class="rh">'+ring(pct)+'<div><div class="lead">ده ممكن يكون</div><h3>'+F[f][0]+'</h3><div class="pct">بنسبة '+pct+' في المية</div></div></div>'+(F[f][3]?'<div class="badge bad">⚠️ عطل خطير: تجنب السواقة لحد الفحص</div>':'<div class="badge ok">✅ غير عاجل، بس متتأخرش في الفحص</div>')+'<div class="two"><div class="av"><b>تجنب</b>'+F[f][2]+'</div><div class="do"><b>اعمل</b>'+F[f][1]+'</div></div><details><summary>ليه رشحنا التشخيص ده؟</summary>'+why+'</details></div>';
 }).join("");
 box.scrollIntoView({behavior:"smooth"});
});
