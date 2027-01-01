// ---- fill in the blanks: the tested solution with key tokens turned into input boxes
function dToks(line){const re=/(\s+)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|([A-Za-z_$][\w$]*)|(\d+(?:\.\d+)?)|(\+\+|--|==|!=|<=|>=|&&|\|\||\+=|-=|=>|[+\-*\/%<>])|([\s\S])/g;const out=[];let m;
  while((m=re.exec(line)))out.push(m[1]?{t:m[1],k:'ws'}:m[2]?{t:m[2],k:'str'}:m[3]?{t:m[3],k:'id'}:m[4]?{t:m[4],k:'num'}:m[5]?{t:m[5],k:'op'}:{t:m[6],k:'p'});return out}
function dBlankPlan(src,lang,level){
  let inHeap=false;
  return src.split('\n').filter(l=>{if(/^class Heap\b/.test(l)){inHeap=true;return false}if(inHeap){if(/^\}/.test(l))inHeap=false;return false}return true}).map(l=>{
    const t=l.trim(),toks=dToks(l);
    if(!t||/^(def |function |static (?!class)|public |import |from |class |#|\/\/)/.test(t)||/^static class /.test(t)||/^[{}()\];,]*$/.test(t))return {toks,b:[]};
    const c=[];toks.forEach((x,i)=>{if((x.k==='id'&&!HKW.has(x.t)&&!/^[A-Z]/.test(x.t))||x.k==='num'||x.k==='op'||(x.k==='str'&&x.t.length<=12))c.push(i)});
    if(!c.length)return {toks,b:[]};
    const b=level>=2&&c.length>=3?[c[Math.floor(c.length/3)],c[c.length-1]]:[c[Math.floor(c.length/2)]];
    return {toks,b:[...new Set(b)]};
  });
}
function dFill(q,l,st){
  const lv=DQ.lv||1,plan=dBlankPlan(q.sol[l],l,lv),key=l+lv,vals=(DQ.fv&&DQ.fv[key])||{},res=DQ.fr&&DQ.fr[key];
  let n=0,good=0;
  const html=plan.map((ln,li)=>`<div class="cl"><span class="ln">${li+1}</span>${ln.toks.map((x,ti)=>{if(!ln.b.includes(ti))return esc(x.t);n++;const k=li+':'+ti,ok=res&&res[k];if(ok)good++;
    return `<input class="fbk${res?(ok?' ok':' bad'):''}" data-k="${k}" data-w="${esc(x.t)}" value="${esc(vals[k]||'')}" size="${Math.max(2,x.t.length+1)}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="blank ${n}"${res&&!ok&&DQ.ftries>=2?` placeholder="${esc(x.t[0])}…"`:''}>`}).join('')||' '}</div>`).join('');
  const done=res&&good===n;
  return `<div class="card" style="padding:10px 12px"><b>🧩 Fill in the blanks</b><p class="dim" style="margin:2px 0 0;font-size:13px">This is the tested ${LANGN[l]} solution with ${n} word${n>1?'s':''} missing. Read the code around each box and type the missing word or symbol.</p>
   <div class="row" style="gap:6px;margin-top:8px">${[1,2].map(v=>`<button class="btn${v===lv?' on':''}" data-flv="${v}" style="padding:4px 10px;min-height:34px;font-size:13px;${v===lv?'border-color:var(--gold);color:var(--gold)':''}">${v===1?'🌱 Beginner: 1 per line':'🔥 Harder: 2 per line'}</button>`).join('')}</div></div>
   <div class="code sx fillc"><div class="sxi">${html}</div></div>
   ${done?`<div class="fb ok" role="status"><b>All ${n} blanks right! Boss weakened 💥</b> Now try ❓ MCQ, or 📝 Solve it from scratch.</div>
     <div class="card"><b>🙂 What this code does</b><p style="margin:4px 0 0">${esc(q.simple)}</p><p class="dim" style="margin:6px 0 0">🌍 ${esc(q.like)}</p></div>${dDry(q)}`
    :`${res?`<div class="fb bad" role="status"><b>${good}/${n} right.</b> Red boxes are wrong${DQ.ftries>=2?'; the first letter is shown as a hint':''}. Fix them and check again.</div>`:''}
     <button class="big" id="fcheck">✔ Check blanks</button><button class="btn" id="fshow" style="width:100%;margin-top:6px">👀 Fill the answers in for me</button>`}`;
}
function dWireFill(q,l,st,id){
  const lv=DQ.lv||1,key=l+lv;
  app.querySelectorAll('[data-flv]').forEach(b=>b.addEventListener('click',()=>{DQ.lv=+b.dataset.flv;DQ.ftries=0;dq(id)}));
  app.querySelectorAll('.fbk').forEach(inp=>inp.addEventListener('input',()=>{DQ.fv=DQ.fv||{};(DQ.fv[key]=DQ.fv[key]||{})[inp.dataset.k]=inp.value}));
  if($('fcheck'))$('fcheck').addEventListener('click',()=>{DQ.fr=DQ.fr||{};const r={};let all=true;app.querySelectorAll('.fbk').forEach(inp=>{const ok=inp.value.trim()===inp.dataset.w;r[inp.dataset.k]=ok;if(!ok)all=false});DQ.fr[key]=r;DQ.ftries=(DQ.ftries||0)+1;
    if(all){yay();const f=st.fill||0;if(lv>f){st.fill=lv;const xp=lv===1?5:8;S.xp+=xp;toast('+'+xp+' XP · blanks done');touchDay();S.day.n++;save()}}else boo();dq(id)});
  if($('fshow'))$('fshow').addEventListener('click',()=>{DQ.fv=DQ.fv||{};const v={};app.querySelectorAll('.fbk').forEach(inp=>v[inp.dataset.k]=inp.dataset.w);DQ.fv[key]=v;DQ.fr=DQ.fr||{};delete DQ.fr[key];dq(id)});
}
// ---- MCQ: explained multiple choice built from the verified data
function dMcqList(q,l){return q.mcq.concat(q.mcqCode[l]?[q.mcqCode[l]]:[])}
function dMcq(q,l,st){
  const L=dMcqList(q,l),ans=(st.mq&&st.mq[l])||{},n=Object.keys(ans).length,right=Object.entries(ans).filter(([i,a])=>L[i].a===a).length;
  return L.map((m,i)=>{const a=ans[i];return `<div class="card"><small class="dim">❓ Question ${i+1}/${L.length}</small><p style="margin:4px 0 8px;font-weight:700">${esc(m.q)}</p>${m.code?dCode(m.code):''}
    ${m.o.map((o,j)=>`<button class="qo${a!==undefined?(j===m.a?' right':j===a?' wrong':''):''}" data-mq="${i}:${j}" ${a!==undefined?'disabled':''} style="display:block;width:100%;text-align:left;margin:6px 0">${esc(o)}</button>`).join('')}
    ${a!==undefined?`<div class="fb ${a===m.a?'ok':'bad'}" style="margin-top:6px"><b>${a===m.a?['Ekdum sahi!','Shabaash!','Correct!'][i%3]:'Not quite.'}</b> ${esc(m.e)}</div>`:''}</div>`}).join('')+
   (n===L.length?`<div class="fb ${right>=L.length-1?'ok':'bad'}"><b>${right}/${L.length} correct.</b> ${right>=L.length-1?'The boss is reeling! Finish it in 📝 Solve.':'Read the explanations above, then try 🧩 Fill blanks.'}</div><button class="btn" id="mqreset" style="width:100%">↺ Answer again</button>`:'');
}
function dWireMcq(q,l,st,id){
  const L=dMcqList(q,l);
  app.querySelectorAll('[data-mq]').forEach(b=>b.addEventListener('click',()=>{const [i,j]=b.dataset.mq.split(':').map(Number);st.mq=st.mq||{};const a=(st.mq[l]=st.mq[l]||{});if(a[i]!==undefined)return;a[i]=j;
    if(j===L[i].a){yay()}else boo();
    if(Object.keys(a).length===L.length&&!st.mqDone){const r=Object.entries(a).filter(([k,v])=>L[k].a===v).length;if(r>=L.length-1){st.mqDone=true;S.xp+=5;toast('+5 XP · MCQ round')}}
    touchDay();save();const y=window.scrollY;dq(id);window.scrollTo(0,y)}));
  if($('mqreset'))$('mqreset').addEventListener('click',()=>{st.mq[l]={};save();dq(id)});
}

function dq(id){
  const q=DQMAP[id],p=DPMAP[q.pat],l=dLang(),st=dSt(id),allQ=DSA.patterns.flatMap(x=>x.qs),gi=allQ.indexOf(q),nxt=allQ[gi+1];
  if(!DQ||DQ.id!==id)DQ={id,res:null,busy:false,lv:1};
  const mode=S.dsaMode||'fill';
  const code=st.code[l]!=null?st.code[l]:q.stub[l];
  const nodesNote=q.types.concat(q.ret).some(t=>t==='ListNode'||t==='TreeNode')?`<p class="dim" style="margin:4px 0 0">ListNode / TreeNode are ready to use (see the pattern page).</p>`:'';
  let res='';
  if(DQ.res){const r=DQ.res;
    if(r.fatal)res=`<div class="fb bad" role="status"><b>Could not run.</b> ${esc(r.fatal)}</div>`;
    else{const pass=r.out.map((o,i)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[i][1],q)),n=pass.filter(Boolean).length;
      res=`<div class="fb ${n===pass.length?'ok':'bad'}" role="status"><b>${n===pass.length?'All '+n+' tests passed! Boss slain ⚔️💀':n+'/'+pass.length+' tests passed'}</b></div>`+
      r.out.map((o,i)=>`<div class="card" style="padding:10px;margin-bottom:6px;border-left:4px solid ${pass[i]?'var(--teal)':'var(--red)'}"><small>${pass[i]?'✅':'❌'} Test ${i+1}</small><div style="font-size:14px;word-break:break-word">${dCall(q,q.tests[i][0])}</div><div style="font-size:14px">Expected: <b>${esc(dOut(q,q.tests[i][1]))}</b>${q.uo?' <small class="dim">(any order)</small>':''}</div>${pass[i]?'':`<div style="font-size:14px;color:var(--red)">${o.err?'Error: '+esc(o.err):'Got: '+esc(dOut(q,o.got))+(o.got===null&&q.ret!=='ListNode'&&q.ret!=='TreeNode'?' <small>(nothing returned: did you forget return?)</small>':'')}</div>`}</div>`).join('')}}
  const hints=q.hints.slice(0,Math.min(st.hints,2)).map((h,i)=>`<p style="margin:0 0 6px">💡 <b>Hint ${i+1}:</b> ${esc(h)}</p>`).join('')+(st.hints>=3?`<p style="margin:8px 0 2px">🧩 <b>Hint lines${st.hints>=4?' (more filled in)':''}:</b> the solution's shape. Fill in each ___ in ${LANGN[l]}.</p>${dCode(hintCode(q.sol[l],l,st.hints>=4?2:1))}`:'');
  const explain=`<h2>📖 How it works</h2>
   <div class="card"><b>🙂 In simple words</b><p style="margin:4px 0 0">${esc(q.simple)}</p></div>
   <div class="card"><b>🌍 It's like…</b><p style="margin:4px 0 0">${esc(q.like)}</p></div>
   ${dDry(q)}
   <details class="out"><summary>More detail · ⏱ ${esc(q.cx)}</summary><p style="margin:6px 0 0">${esc(q.explain)}</p></details>
   <h3 id="dsol" style="margin:10px 0 0">Solution (${LANGN[l]}) · tested ✅</h3>${dCode(q.sol[l])}
   ${!st.done?`<button class="btn pri" id="dself" style="width:100%;margin-top:6px">✔ I can write this myself: mark slain</button>`:''}`;
  let body='';
  if(mode==='fill')body=dFill(q,l,st);
  else if(mode==='mcq')body=dMcq(q,l,st);
  else if(mode==='read')body=explain;
  else body=`<textarea id="dta" class="tarea" rows="11" spellcheck="false" autocapitalize="off" autocorrect="off" autocomplete="off" aria-label="Your ${LANGN[l]} code">${esc(code)}</textarea>
  <div class="syms" aria-label="Symbol keys">${['(',')','[',']','{','}',':','=','.',',','_','<','>','+','-','*','/','%','!','&','|',';','"',"'",'#','\\t','\\n'].map(ch=>`<button type="button" data-s="${esc(ch)}">${ch==='\\n'?'↵':ch==='\\t'?'⇥':esc(ch)}</button>`).join('')}</div>
  ${nodesNote}
  ${l==='js'?`<button class="big" id="drun" style="margin-top:10px">${DQ.busy?'⏳ Running…':'▶ Run '+q.tests.length+' tests'}<small>Your function runs on every test case right here</small></button>`
   :`<div class="card" style="margin-top:10px"><p class="dim" style="margin:0">Tests run in the app only for JavaScript. Write your ${LANGN[l]} answer here (it is saved), then open 📖 Read to compare, or switch to JavaScript to run it.</p></div>`}
  <div id="dres" style="margin-top:10px">${res}</div>
  ${hints?`<div class="card">${hints}</div>`:''}
  <div class="row" style="gap:8px;margin-top:8px">${st.hints<4?`<button class="btn" id="dhint" style="flex:1">${st.hints<2?'💡 Hint '+(st.hints+1)+'/4':st.hints===2?'🧩 Hint lines 3/4':'🧩 More hint lines 4/4'}</button>`:''}<button class="btn" id="dread" style="flex:1">📖 Explain + solution</button></div>`;
  const tab=(m,t)=>`<button class="btn${mode===m?' on':''}" data-dm="${m}" aria-pressed="${mode===m}" style="flex:1;padding:6px 4px;min-height:40px;font-size:13px;${mode===m?'border-color:var(--gold);color:var(--gold)':''}">${t}</button>`;
  const prog=[st.fill?'🧩':'',st.mqDone?'❓':'',st.done?'💀':''].join('');
  app.innerHTML=head(esc(q.title),`${p.emoji} ${esc(p.name)} · ${q.ix+1}/${p.qs.length} · ${esc(q.level)}${prog?' · '+prog:''}`,'dpat:'+p.id)+
  `<div class="card" style="border-left:4px solid var(--red)"><small class="dim">📜 Chapter ${p.n}: ${esc(p.chapter[0])} · Boss ${q.ix+1}/${p.qs.length}</small>
   <p style="margin:4px 0 2px"><b>👹 ${esc(q.boss[0])}</b>${st.done?' <small>💀 slain</small>':''}</p><p style="margin:0">${esc(q.boss[1])}</p>
   <p class="dim" style="margin:6px 0 0;font-size:13px">⚔️ Gargey's stance: <b style="color:var(--gold)">${esc(p.chapter[2])}</b> (${esc(p.name)})</p></div>
  <div class="card"><b>🧭 Situation</b><p style="margin:4px 0 0">${esc(q.story)}</p></div>
  <p class="task">📝 ${esc(q.task)}</p>
  <div class="card"><b>Examples</b>${q.tests.slice(0,2).map(t=>`<div style="margin-top:6px;font-size:14px;word-break:break-word"><small class="dim">Input:</small> ${dCall(q,t[0])}<br><small class="dim">Output:</small> <b>${esc(dOut(q,t[1]))}</b></div>`).join('')}</div>
  ${dLangBar()}
  <div class="row" role="tablist" aria-label="How do you want to fight?" style="gap:6px;margin:4px 0 10px">${tab('fill','🧩 Fill')}${tab('mcq','❓ MCQ')}${tab('solve','📝 Solve')}${tab('read','📖 Read')}</div>
  ${body}
  ${nxt?`<button class="big" id="dnext" style="margin-top:12px">Next boss ▶<small>${esc(nxt.boss[0])} · ${esc(nxt.title)}</small></button>`:`<button class="big" data-go="dsa" style="margin-top:12px">All bosses ✓</button>`}`;
  app.querySelectorAll('[data-dm]').forEach(b=>b.addEventListener('click',()=>{S.dsaMode=b.dataset.dm;if(b.dataset.dm==='read'&&!st.shown)st.shown=true;save();dq(id)}));
  dWireLang(()=>dq(id));
  if(mode==='fill')dWireFill(q,l,st,id);
  if(mode==='mcq')dWireMcq(q,l,st,id);
  const ta=$('dta');
  if(ta){
    ta.addEventListener('input',()=>{st.code[l]=ta.value;save()});
    ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const a=ta.selectionStart;ta.value=ta.value.slice(0,a)+'  '+ta.value.slice(ta.selectionEnd);ta.setSelectionRange(a+2,a+2);st.code[l]=ta.value;save()}});
    app.querySelectorAll('[data-s]').forEach(bt=>bt.addEventListener('click',()=>{const ch=bt.dataset.s==='\\n'?'\n':bt.dataset.s==='\\t'?'  ':bt.dataset.s;const a=ta.selectionStart??ta.value.length;ta.value=ta.value.slice(0,a)+ch+ta.value.slice(ta.selectionEnd??a);st.code[l]=ta.value;save();ta.focus();ta.setSelectionRange(a+ch.length,a+ch.length)}));
  }
  if($('drun'))$('drun').addEventListener('click',()=>{if(DQ.busy)return;DQ.busy=true;$('drun').firstChild.textContent='⏳ Running…';
    dRun(q,ta.value,r=>{DQ.busy=false;DQ.res=r;
      const ok=!r.fatal&&r.out.every((o,i)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[i][1],q));
      if(ok){yay();if(!st.done){st.done=true;const xp=st.shown?5:st.hints?15:20;S.xp+=xp;if(!st.shown&&!st.hints)S.dc+=5;toast('💀 Boss slain! +'+xp+' XP'+(!st.shown&&!st.hints?' · +5 DC':''))}}else boo();
      touchDay();S.day.n++;save();dq(id);const el=$('dres');if(el)el.scrollIntoView({block:'start',behavior:'smooth'})})});
  if($('dhint'))$('dhint').addEventListener('click',()=>{st.hints++;save();dq(id)});
  if($('dread'))$('dread').addEventListener('click',()=>{S.dsaMode='read';if(!st.shown)st.shown=true;save();dq(id);const h=app.querySelector('h2');if(h)h.scrollIntoView({block:'start',behavior:'smooth'})});
  if($('dself'))$('dself').addEventListener('click',()=>{st.done=true;S.xp+=5;touchDay();S.day.n++;save();toast('💀 Marked slain · +5 XP');dq(id)});
  if($('dnext'))$('dnext').addEventListener('click',()=>{DQ=null;go('dq',nxt.id)});
}

