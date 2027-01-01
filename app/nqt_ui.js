// ---------- 🏢 TCS NQT prep: mocks with section timers, sectional tests, topic practice ----------
const NQ_SECS={
  num:{name:'Numerical Ability',n:20,mins:25},
  ver:{name:'Verbal Ability',n:25,mins:25},
  rea:{name:'Reasoning Ability',n:20,mins:25},
  adv:{name:'Advanced Quant & Reasoning',n:15,mins:25},
  cod:{name:'Advanced Coding',n:2,mins:90},
};
const NQ_MOCKS={
  full:{name:'Full NQT mock',sub:'Foundation + Advanced · 80 Q + 2 coding · 190 min',secs:['num','ver','rea','adv','cod']},
  found:{name:'Foundation mock',sub:'Numerical + Verbal + Reasoning · 65 Q · 75 min',secs:['num','ver','rea']},
  advm:{name:'Advanced mock',sub:'Adv Quant & Reasoning + Coding · 15 Q + 2 problems · 115 min',secs:['adv','cod']},
  mini:{name:'Mini mock',sub:'20 mixed questions · 25 min',secs:['mix']},
  s_num:{name:'Numerical sectional',sub:'20 Q · 25 min',secs:['num']},
  s_ver:{name:'Verbal sectional',sub:'25 Q · 25 min',secs:['ver']},
  s_rea:{name:'Reasoning sectional',sub:'20 Q · 25 min',secs:['rea']},
  s_adv:{name:'Advanced Quant & Reasoning',sub:'15 Q · 25 min',secs:['adv']},
};
const NQ_VTYPES=[...new Set(NQV.map(v=>v.t))];
let NQI=null,NQP=null;
function nqShuf(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function nqVerbal(v){
  if(v.t==='Error spotting')return {...v,topic:'v:'+v.t};
  const keepLast=v.o.filter(o=>o==='No improvement'),rest=v.o.filter(o=>o!=='No improvement'),o=nqShuf(rest).concat(keepLast);
  return {...v,o,a:o.indexOf(v.o[v.a]),topic:'v:'+v.t};
}
function nqTopics(sec){return Object.values(NQ).filter(t=>t.sec===sec)}
function nqBuild(sec,n){
  if(sec==='ver'){
    const rc=NQV.filter(v=>v.t==='Reading comprehension'),passages=[...new Set(rc.map(v=>v.q.split('\n\n')[1]))],pass=passages[Math.floor(Math.random()*passages.length)];
    const rcq=rc.filter(v=>v.q.split('\n\n')[1]===pass).slice(0,Math.min(4,n));
    const plan={'Error spotting':6,'Fill in the blank':5,'Sentence improvement':3,'Synonyms':2,'Antonyms':2,'Idioms':2,'Para jumbles':1};
    let out=[];for(const [t,k] of Object.entries(plan))out=out.concat(nqShuf(NQV.filter(v=>v.t===t)).slice(0,k));
    out=nqShuf(out).slice(0,n-rcq.length);
    if(out.length<n-rcq.length)out=out.concat(nqShuf(NQV.filter(v=>v.t!=='Reading comprehension'&&!out.includes(v))).slice(0,n-rcq.length-out.length));
    return out.concat(rcq).map(nqVerbal);
  }
  if(sec==='cod'){const qs=nqShuf(DPMAP.nqt.qs);const e=qs.find(q=>q.level==='Easy'),m=qs.find(q=>q.level==='Medium');return [e,m].map(q=>({coding:true,id:q.id}))}
  if(sec==='mix'){return nqShuf([...nqBuild('num',7),...nqBuild('rea',7),...nqShuf(NQV.filter(v=>v.t!=='Reading comprehension')).slice(0,6).map(nqVerbal)])}
  const tops=sec==='adv'?[...nqTopics('adv'),NQ.seat,NQ.sym,NQ.syl,NQ.ci,NQ.train,NQ.pipes]:nqTopics(sec);
  const out=[];let order=nqShuf(tops);
  for(let i=0;i<n;i++){if(i%order.length===0&&i)order=nqShuf(tops);out.push(nqGen(order[i%order.length].key,Math.floor(Math.random()*1e9)))}
  return out;
}
const nqIsRight=(q,a)=>{if(a==null||a==='')return false;if(q.type==='num'){const g=parseFloat(String(a).replace(/[^\d.\-]/g,''));return isFinite(g)&&Math.abs(g-q.num)<0.011}return a===q.a};
const nqText=s=>esc(s).replace(/\n/g,'<br>');
const nqTable=q=>q.table?`<table style="border-collapse:collapse;margin:8px 0;font-size:14px">${q.table.map((r,i)=>`<tr>${r.map(c=>`<${i?'td':'th'} style="border:1px solid #3a4150;padding:4px 8px">${esc(c)}</${i?'td':'th'}>`).join('')}</tr>`).join('')}</table>`:'';
const nqAnsText=(q,a)=>q.type==='num'?String(a??'—'):a==null?'—':q.o[a];
const nqRightText=q=>q.type==='num'?String(Math.round(q.num*100)/100):q.o[q.a];
function nqStat(topic,ok){S.nqs=S.nqs||{};const t=S.nqs[topic]||(S.nqs[topic]={n:0,c:0});t.n++;if(ok)t.c++}

function nqt(){
  if(NQI){clearInterval(NQI);NQI=null}
  const live=S.nqt&&!S.nqt.over,h=S.nqh||[],st=S.nqs||{};
  const acc=k=>st[k]&&st[k].n?Math.round(100*st[k].c/st[k].n)+'% of '+st[k].n:'';
  const sec=(title,list)=>`<div class="track"><b>${title}</b></div>`+list.map(t=>`<button class="unit" data-np="${t.key}"><span class="n">🎯</span><span class="t"><b>${esc(t.name)}</b><small>${esc(t.tip)}</small></span><span class="lv">${acc(t.key)||'▶'}</span></button>`).join('');
  app.innerHTML=head('🏢 TCS NQT prep','Mocks, sectional tests, topic practice & coding','home')+
  `<div class="card"><b>📋 The exam pattern</b>
   <table style="width:100%;border-collapse:collapse;margin-top:6px;font-size:14px">
   <tr><th style="text-align:left">Part A: Foundation</th><th>Qs</th><th>Time</th></tr>
   <tr><td>Numerical Ability</td><td>20</td><td>25 min</td></tr><tr><td>Verbal Ability</td><td>25</td><td>25 min</td></tr><tr><td>Reasoning Ability</td><td>20</td><td>25 min</td></tr>
   <tr><th style="text-align:left;padding-top:6px">Part B: Advanced</th><th></th><th></th></tr>
   <tr><td>Advanced Quant & Reasoning</td><td>≈15</td><td>25 min</td></tr><tr><td>Advanced Coding</td><td>2–3</td><td>90 min</td></tr></table>
   <p class="dim" style="margin:6px 0 0;font-size:13px">No negative marking, so never leave a question blank. Each section has its own timer and you cannot go back after submitting it. Foundation decides Ninja eligibility; Advanced is for Digital and Prime. The pattern changes between cycles, so check the official TCS NextStep / iON page before your test.</p></div>
  <div class="card"><p class="dim" style="margin:0;font-size:13px">ℹ️ The real past papers belong to TCS and are not public. These questions are original, built on the topics that past papers keep repeating. Numerical and reasoning questions are generated fresh every time, with worked shortcut solutions checked by code.</p></div>
  ${live?`<button class="big" data-go="nqtt">▶ Continue your ${esc(NQ_MOCKS[S.nqt.kind].name)}<small>${esc(S.nqt.secs[S.nqt.cur].name)}</small></button>`:''}
  <div class="track"><b>📝 Mock tests</b></div>
  ${['full','found','advm','mini'].map(k=>`<button class="unit" data-nm="${k}"><span class="n">📝</span><span class="t"><b>${NQ_MOCKS[k].name}</b><small>${NQ_MOCKS[k].sub}</small></span><span class="lv">▶</span></button>`).join('')}
  <div class="track"><b>⏱ Sectional tests</b></div>
  ${['s_num','s_ver','s_rea','s_adv'].map(k=>`<button class="unit" data-nm="${k}"><span class="n">⏱</span><span class="t"><b>${NQ_MOCKS[k].name}</b><small>${NQ_MOCKS[k].sub}</small></span><span class="lv">▶</span></button>`).join('')}
  <div class="track"><b>💻 Advanced coding</b></div>
  <button class="unit" data-go="dpat:nqt"><span class="n">🏢</span><span class="t"><b>18 TCS-style coding problems</b><small>Fill blanks, MCQ, solve (JS runs the tests), read · with the input format of each</small></span><span class="lv">${DPMAP.nqt.qs.filter(q=>dDone(q.id)).length}/18</span></button>
  <details class="out"><summary>⌨️ How to read input in the TCS compiler (C, C++, Java, Python)</summary>${dCode(`// C
int n; scanf("%d", &n);
int a[100005]; for (int i = 0; i < n; i++) scanf("%d", &a[i]);
char s[1005]; scanf("%s", s);              // one word
fgets(s, sizeof s, stdin);                 // a whole line

// C++
int n; cin >> n;
vector<int> a(n); for (auto &x : a) cin >> x;
string line; getline(cin >> ws, line);     // a whole line

// Java (class must be named Main)
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
int[] a = new int[n]; for (int i = 0; i < n; i++) a[i] = sc.nextInt();
sc.nextLine(); String s = sc.nextLine();   // eat the newline first!

# Python
n = int(input())
a = list(map(int, input().split()))
s = input().strip()`)}<p class="dim" style="font-size:13px;margin:6px 0 0">Print only what is asked, with no "Enter a number:" prompts. The checker compares output exactly.</p></details>
  ${sec('🔢 Numerical Ability: topic practice',nqTopics('num'))}
  ${sec('🧩 Reasoning Ability: topic practice',nqTopics('rea'))}
  ${sec('🚀 Advanced Quant & Reasoning: topic practice',nqTopics('adv'))}
  <div class="track"><b>📖 Verbal Ability: practice by type</b></div>
  ${NQ_VTYPES.map(t=>`<button class="unit" data-np="v:${esc(t)}"><span class="n">📖</span><span class="t"><b>${esc(t)}</b><small>${NQV.filter(v=>v.t===t).length} questions with the rule explained</small></span><span class="lv">${acc('v:'+t)||'▶'}</span></button>`).join('')}
  ${h.length?`<div class="track"><b>📜 Your attempts</b></div>`+h.slice(-8).reverse().map(r=>`<div class="card" style="padding:10px 12px"><b>${esc(NQ_MOCKS[r.kind].name)}</b> · ${new Date(r.at).toLocaleDateString()}<br><small class="dim">${r.secs.map(s=>`${esc(s.name)}: ${s.right}/${s.total}`).join(' · ')}</small></div>`).join(''):''}`;
  app.querySelectorAll('[data-np]').forEach(b=>b.addEventListener('click',()=>{NQP=null;go('nqtp',b.dataset.np)}));
  app.querySelectorAll('[data-nm]').forEach(b=>b.addEventListener('click',()=>{
    const k=b.dataset.nm,now=Date.now();
    S.nqt={kind:k,cur:0,qi:0,over:false,at:now,secs:NQ_MOCKS[k].secs.map(sk=>{const d=sk==='mix'?{name:'Mixed (Numerical, Reasoning, Verbal)',n:20,mins:25}:NQ_SECS[sk];return {key:sk,name:d.name,mins:d.mins,qs:nqBuild(sk,d.n),ans:{},mark:{},end:0,code:{},solved:{}}})};
    S.nqt.secs[0].end=now+S.nqt.secs[0].mins*60000;save();go('nqtt')}));
}

function nqtp(topic){
  const isV=topic.startsWith('v:'),name=isV?topic.slice(2):NQ[topic].name;
  if(!NQP||NQP.topic!==topic)NQP={topic,q:null,a:undefined,streak:0};
  if(!NQP.q)NQP.q=isV?nqVerbal(nqShuf(NQV.filter(v=>v.t===name))[0]):nqGen(topic,Math.floor(Math.random()*1e9));
  const q=NQP.q,done=NQP.a!==undefined,ok=done&&nqIsRight(q,NQP.a),s=(S.nqs||{})[topic];
  app.innerHTML=head('🎯 '+esc(name),(s?`${s.c}/${s.n} right`:'Practice')+(NQP.streak>1?` · 🔥 ${NQP.streak} in a row`:''),'nqt')+
  (isV?'':`<div class="card" style="border-left:4px solid var(--gold)"><small class="dim">💡 Shortcut</small><p style="margin:2px 0 0">${esc(NQ[topic].tip)}</p></div>`)+
  `<div class="card"><p style="margin:0;font-weight:600">${nqText(q.q)}</p>${nqTable(q)}</div>
  ${q.type==='num'?`<form id="npf" class="row" style="gap:8px"><input id="npi" class="tarea" style="flex:1;min-height:48px" inputmode="decimal" placeholder="Type your answer" ${done?'disabled':''} value="${done?esc(String(NQP.a)):''}"><button class="big" style="width:auto;margin:0;padding:0 18px" ${done?'disabled':''}>Check</button></form>`
   :q.o.map((o,j)=>`<button class="qo${done?(j===q.a?' ok':j===NQP.a?' bad':''):''}" data-na="${j}" ${done?'disabled':''} style="display:block;width:100%;text-align:left;margin:6px 0">${nqText(o)}</button>`).join('')}
  ${done?`<div class="fb ${ok?'ok':'bad'}"><b>${ok?['Sahi jawab!','Correct!','Shabaash!'][NQP.streak%3]:'Not quite. Answer: '+esc(nqRightText(q))}</b><br>${nqText(q.e)}</div><button class="big" id="npn">Next question ▶</button>`:''}`;
  const answer=a=>{NQP.a=a;const r=nqIsRight(q,a);NQP.streak=r?NQP.streak+1:0;nqStat(topic,r);if(r){yay();S.xp+=2}else boo();touchDay();S.day.n++;save();nqtp(topic)};
  app.querySelectorAll('[data-na]').forEach(b=>b.addEventListener('click',()=>answer(+b.dataset.na)));
  if($('npf'))$('npf').addEventListener('submit',e=>{e.preventDefault();const v=$('npi').value.trim();if(v)answer(v)});
  if($('npn'))$('npn').addEventListener('click',()=>{NQP.q=null;NQP.a=undefined;nqtp(topic)});
}

function nqSubmitSection(){const T=S.nqt,sec=T.secs[T.cur];sec.end=Math.min(sec.end,Date.now());
  if(T.cur<T.secs.length-1){T.cur++;T.qi=0;T.secs[T.cur].end=Date.now()+T.secs[T.cur].mins*60000;save();go('nqtt')}
  else{T.over=true;
    const secs=T.secs.map(s=>{const total=s.qs.length;let right=0;s.qs.forEach((q,i)=>{const ok=q.coding?!!s.solved[q.id]:nqIsRight(q,s.ans[i]);if(ok)right++;if(!q.coding)nqStat(q.topic,ok)});return {name:s.name,right,total}});
    S.nqh=(S.nqh||[]).concat([{kind:T.kind,at:T.at,secs}]).slice(-30);
    const tot=secs.reduce((a,s)=>a+s.right,0);S.xp+=tot*2;save();go('nqtr')}}
function nqtt(){
  if(NQI){clearInterval(NQI);NQI=null}
  const T=S.nqt;if(!T||T.over)return go(T?'nqtr':'nqt');
  const sec=T.secs[T.cur],left=sec.end-Date.now();
  if(left<=0)return nqSubmitSection();
  const bar=`<div class="card" style="position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;border-left:4px solid var(--gold);padding:10px 12px"><div><small class="dim">Section ${T.cur+1}/${T.secs.length}</small><br><b>${esc(sec.name)}</b></div><b id="nqclock" style="font-size:24px;font-variant-numeric:tabular-nums">${tmFmt(left)}</b></div>`;
  if(sec.key==='cod'){
    const i=Math.min(T.qi,sec.qs.length-1),q=DQMAP[sec.qs[i].id],l=dLang(),key=q.id+':'+l,code=sec.code[key]!=null?sec.code[key]:q.stub[l],r=sec.res&&sec.res.id===q.id?sec.res.r:null;
    let res='';if(r){if(r.fatal)res=`<div class="fb bad"><b>Could not run.</b> ${esc(r.fatal)}</div>`;else{const pass=r.out.map((o,k)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[k][1],q)),n=pass.filter(Boolean).length;res=`<div class="fb ${n===pass.length?'ok':'bad'}"><b>${n}/${pass.length} test cases passed</b></div>`}}
    app.innerHTML=head('📝 '+esc(NQ_MOCKS[T.kind].name),'Coding · no hints until the end','nqt')+bar+
    `<div class="row" style="gap:6px;margin-bottom:8px">${sec.qs.map((x,k)=>`<button class="btn${k===i?' on':''}" data-cq="${k}" style="flex:1;${k===i?'border-color:var(--gold);color:var(--gold)':''}">${sec.solved[x.id]?'✅':'Q'+(k+1)} ${esc(DQMAP[x.id].level)}</button>`).join('')}</div>
    <div class="card"><b>${esc(q.title)}</b><p style="margin:6px 0 0">${esc(q.story)}</p></div><p class="task">📝 ${esc(q.task)}</p>
    <div class="card" style="padding:8px 12px"><small class="dim">📥 Input format</small><p style="margin:2px 0 0">${esc(q.inp)}</p></div>
    <div class="card"><b>Examples</b>${q.tests.slice(0,2).map(t=>`<div style="margin-top:6px;font-size:14px"><small class="dim">Input:</small> ${dCall(q,t[0])}<br><small class="dim">Output:</small> <b>${esc(dOut(q,t[1]))}</b></div>`).join('')}</div>
    ${dLangBar()}<textarea id="nca" class="tarea" rows="11" spellcheck="false" autocapitalize="off" autocorrect="off">${esc(code)}</textarea>
    ${sec.solved[q.id]?`<div class="fb ok"><b>All test cases passed ✅</b></div>`:l==='js'?`<button class="big" id="ncrun">▶ Run all test cases</button>`:`<button class="big" id="ncself">✔ Done (honest self-check)<small>Compare with the tested solution in the results</small></button>`}
    <div style="margin-top:8px">${res}</div>
    <button class="btn" id="nqsub" style="width:100%;margin-top:10px">📤 Submit section${T.cur<T.secs.length-1?' and continue':' and finish'}</button>`;
    const ta=$('nca');ta.addEventListener('input',()=>{sec.code[key]=ta.value;save()});
    dWireLang(()=>nqtt());
    app.querySelectorAll('[data-cq]').forEach(b=>b.addEventListener('click',()=>{T.qi=+b.dataset.cq;save();nqtt()}));
    if($('ncrun'))$('ncrun').addEventListener('click',()=>{$('ncrun').firstChild.textContent='⏳ Running…';dRun(q,ta.value,r=>{sec.res={id:q.id,r};const ok=!r.fatal&&r.out.every((o,k)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[k][1],q));if(ok){sec.solved[q.id]=true;yay()}else boo();save();nqtt()})});
    if($('ncself'))$('ncself').addEventListener('click',()=>{sec.solved[q.id]=true;save();nqtt()});
  }else{
    const i=T.qi,q=sec.qs[i],a=sec.ans[i];
    app.innerHTML=head('📝 '+esc(NQ_MOCKS[T.kind].name),'Question '+(i+1)+' of '+sec.qs.length+' · no negative marking','nqt')+bar+
    `<div style="display:flex;flex-wrap:wrap;gap:4px;margin-bottom:8px">${sec.qs.map((x,k)=>`<button data-qi="${k}" aria-label="Question ${k+1}" style="width:34px;height:34px;border-radius:8px;border:1px solid ${k===i?'var(--gold)':'#3a4150'};background:${sec.mark[k]?'#5b3a8a':sec.ans[k]!=null&&sec.ans[k]!==''?'#1f5f4a':'#1b2333'};color:var(--ink);font-weight:700">${k+1}</button>`).join('')}</div>
    <p class="dim" style="font-size:12px;margin:0 0 6px">🟩 answered · 🟪 marked for review · ⬛ not answered</p>
    <div class="card"><small class="dim">${esc(q.t||(NQ[q.topic]?NQ[q.topic].name:''))}</small><p style="margin:4px 0 0;font-weight:600">${nqText(q.q)}</p>${nqTable(q)}</div>
    ${q.type==='num'?`<input id="nqi" class="tarea" style="min-height:48px" inputmode="decimal" placeholder="Type your answer" value="${a!=null?esc(String(a)):''}">`
      :q.o.map((o,j)=>`<button class="qo" data-oa="${j}" style="display:block;width:100%;text-align:left;margin:6px 0;${a===j?'border-color:var(--gold);background:#3a3218':''}">${nqText(o)}</button>`).join('')}
    <div class="row" style="gap:6px;margin-top:8px"><button class="btn" id="nqprev" style="flex:1" ${i===0?'disabled':''}>◀ Prev</button><button class="btn" id="nqmark" style="flex:1">${sec.mark[i]?'🟪 Unmark':'🟪 Mark'}</button><button class="btn" id="nqclr" style="flex:1">✖ Clear</button><button class="btn pri" id="nqnext" style="flex:1">${i<sec.qs.length-1?'Next ▶':'Review'}</button></div>
    <button class="btn" id="nqsub" style="width:100%;margin-top:10px">📤 Submit section (${Object.values(sec.ans).filter(x=>x!=null&&x!=='').length}/${sec.qs.length} answered)${T.cur<T.secs.length-1?' and continue':' and finish'}</button>`;
    app.querySelectorAll('[data-qi]').forEach(b=>b.addEventListener('click',()=>{T.qi=+b.dataset.qi;save();nqtt()}));
    app.querySelectorAll('[data-oa]').forEach(b=>b.addEventListener('click',()=>{sec.ans[i]=+b.dataset.oa;save();nqtt()}));
    if($('nqi'))$('nqi').addEventListener('input',e=>{sec.ans[i]=e.target.value.trim();save()});
    $('nqprev').addEventListener('click',()=>{T.qi=Math.max(0,i-1);save();nqtt()});
    $('nqnext').addEventListener('click',()=>{T.qi=Math.min(sec.qs.length-1,i+1);save();nqtt()});
    $('nqmark').addEventListener('click',()=>{sec.mark[i]=!sec.mark[i];save();nqtt()});
    $('nqclr').addEventListener('click',()=>{delete sec.ans[i];save();nqtt()});
  }
  const sb=$('nqsub');sb.addEventListener('click',()=>{if(sb.dataset.sure){nqSubmitSection()}else{sb.dataset.sure=1;sb.textContent='Tap again to confirm: you cannot come back to this section'}});
  NQI=setInterval(()=>{const el=$('nqclock');if(!el||!S.nqt||S.nqt.over){clearInterval(NQI);NQI=null;return}const ms=S.nqt.secs[S.nqt.cur].end-Date.now();el.textContent=tmFmt(ms);if(ms<=120000)el.style.color='var(--red)';if(ms<=0){clearInterval(NQI);NQI=null;nqSubmitSection()}},1000);
}
function nqtr(){
  if(NQI){clearInterval(NQI);NQI=null}
  const T=S.nqt;if(!T)return go('nqt');
  const rows=T.secs.map(s=>{let right=0;s.qs.forEach((q,i)=>{if(q.coding?s.solved[q.id]:nqIsRight(q,s.ans[i]))right++});return {s,right}});
  const tot=rows.reduce((a,r)=>a+r.right,0),all=rows.reduce((a,r)=>a+r.s.qs.length,0);
  const weak={};rows.forEach(({s})=>s.qs.forEach((q,i)=>{if(!q.coding&&!nqIsRight(q,s.ans[i])){const n=q.t||NQ[q.topic].name;weak[n]=(weak[n]||0)+1}}));
  app.innerHTML=head('📊 Result',esc(NQ_MOCKS[T.kind].name),'nqt')+
  `<div class="stats">${rows.map(r=>`<div class="stat"><b>${r.right}/${r.s.qs.length}</b><span>${esc(r.s.name.split(' ')[0])}</span></div>`).join('')}</div>
  <div class="fb ${tot/all>=0.7?'ok':'bad'}"><b>${tot}/${all} correct (${Math.round(100*tot/all)}%).</b> ${tot/all>=0.7?'Strong attempt: keep the speed up.':'Use the review below, then practise your weak topics.'} +${tot*2} XP</div>
  ${Object.keys(weak).length?`<div class="card"><b>🎯 Practise next</b><p style="margin:4px 0 0">${Object.entries(weak).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([n,c])=>`${esc(n)} (${c} wrong)`).join(' · ')}</p></div>`:''}
  ${rows.map(({s})=>`<h2>${esc(s.name)}</h2>`+s.qs.map((q,i)=>{
    if(q.coding){const cq=DQMAP[q.id];return `<div class="card"><b>${s.solved[q.id]?'✅':'❌'} ${esc(cq.title)}</b><p style="margin:4px 0 0">${esc(cq.simple)}</p><button class="btn" data-open="${q.id}" style="width:100%;margin-top:6px">📖 Explanation, dry run & solution</button></div>`}
    const ok=nqIsRight(q,s.ans[i]);return `<details class="out"><summary>${ok?'✅':s.ans[i]==null||s.ans[i]===''?'⬜':'❌'} Q${i+1}. ${esc(q.q.split('\n').slice(-1)[0].slice(0,70))}…</summary><div style="margin-top:6px"><p style="margin:0">${nqText(q.q)}</p>${nqTable(q)}<p style="margin:6px 0 0">Your answer: <b>${esc(nqAnsText(q,s.ans[i]))}</b> · Correct: <b style="color:var(--teal)">${esc(nqRightText(q))}</b></p><p class="dim" style="margin:6px 0 0">${nqText(q.e)}</p></div></details>`}).join('')).join('')}
  <button class="big" data-go="nqt" style="margin-top:12px">Back to TCS NQT prep</button>`;
  app.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{S.dsaMode='read';save();DQ=null;go('dq',b.dataset.open)}));
}

