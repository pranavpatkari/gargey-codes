// 🏗️ Build Gargey Codes: shared test logic, used by the in-app Web Worker AND by verify26.py (Node), so both judge alike.
const BGC_SP={OK:{setItem(){}},THROW:{setItem(){throw new Error('storage blocked')}},SCREENS:{home:()=>'<h1>Home</h1>',lesson:a=>'<h1>Lesson '+a+'</h1>'}};
function bgcCanon(x){if(Array.isArray(x))return '['+x.map(bgcCanon).join(',')+']';if(x&&typeof x==='object')return '{'+Object.keys(x).sort().map(k=>JSON.stringify(k)+':'+bgcCanon(x[k])).join(',')+'}';return JSON.stringify(x===undefined?null:x)}
function bgcRun(code,fn,tests,special){
  let f;try{f=new Function(code+'\n;return typeof '+fn+'==="function"?'+fn+':null;')()}catch(e){return {fatal:String(e&&e.message||e)}}
  if(!f)return {fatal:'No function named '+fn+' was found. Keep the first line: function '+fn+'(...) {'};
  return tests.map(([args,want])=>{let got,err=null;
    try{const a=JSON.parse(JSON.stringify(args)).map(x=>special&&typeof x==='string'&&BGC_SP[x]?BGC_SP[x]:x);got=f(...a)}catch(e){err=String(e&&e.message||e)}
    return {got:err?null:bgcCanon(got),want:bgcCanon(want),err,ok:!err&&bgcCanon(got)===bgcCanon(want)}})}
if(typeof module!=='undefined')module.exports={bgcRun,bgcCanon};
