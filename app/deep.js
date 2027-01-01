// ---------- 🔍 "Let's break it down": a full explanation + a follow-up with a different example after a wrong answer ----------
function dFollow(q,l,m,seed){
  const p=DPMAP[q.pat],rnd=(()=>{let s=seed*9301+49297;return()=>((s=(s*9301+49297)%233280)/233280)})();
  const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  const pack=(qq,right,wrong,e,code)=>{const o=shuf([right,...[...new Set(wrong.filter(w=>w!==right))].slice(0,3)]);return {q:qq,o,a:o.indexOf(right),e,code}};
  if(m.k==='pat'){
    const uses=q.uses||[p.id],main=DPMAP[uses[0]];
    const others=shuf(DSA.patterns.filter(x=>!uses.includes(x.id)&&x.group!=='Advanced arena'&&x.group!=='TCS NQT')).slice(0,3).map(x=>x.signals[0]);
    return pack(`New example: which clue in a question tells you to reach for ${main.name}?`,main.signals[0],others,`${main.name} fits when the question says: ${main.signals.join('; ')}.`);
  }
  if(m.k==='cx'){
    const sib=shuf(p.qs.filter(x=>x.id!==q.id))[0];
    if(sib)return {...sib.mcq[1],q:`Same stance, different boss: "${sib.title}". How fast is its best solution?`,e:sib.mcq[1].e};
  }
  if(m.k==='dry'){
    const d=q.dry,st=d.steps.map((s,i)=>[s,i]).filter(([s,i])=>i!==m.step&&s.ch.length);
    if(st.length){const [s,i]=st[Math.floor(rnd()*st.length)],[v,val]=s.ch[s.ch.length-1];
      const vals=[...new Set(d.steps.flatMap(x=>x.ch.map(c=>c[1])))].filter(x=>x!==val);
      return pack(`Same dry run (${d.input}). Right after  ${s.line}  runs (step ${i+1}), what is ${v}?`,val,shuf(vals).concat(['0','1','-1','[]']),`Steps up to there: ${d.steps.slice(0,i+1).map(x=>x.ch.map(c=>c[0]+' = '+c[1]).join(', ')).join(' → ')}. So ${v} = ${val}.`)}
  }
  // token: blank a different word in a different line of the same solution
  const lines=q.sol[l].split('\n'),cands=[];
  lines.forEach((ln,li)=>{if(m.full&&m.full.includes(ln.trim())&&ln.trim())return;const t=ln.trim();if(!t||/^(def |function |static |public |class |import |from |#|\/\/|[{}()\];]*$)/.test(t))return;
    dToks(ln).forEach((x,ti)=>{if((x.k==='id'&&!HKW.has(x.t)&&!/^[A-Z]/.test(x.t))||x.k==='num'||x.k==='op')cands.push([li,ti,x.t])})});
  if(!cands.length)lines.forEach((ln,li)=>{const t=ln.trim();if(!t||/^(def |function |static |public |class |import |from |#|\/\/|[{}()\];]*$)/.test(t))return;
    dToks(ln).forEach((x,ti)=>{if(x.t!==m.tok&&((x.k==='id'&&!HKW.has(x.t)&&!/^[A-Z]/.test(x.t))||x.k==='num'||x.k==='op'))cands.push([li,ti,x.t])})});
  if(!cands.length)return dFollow(q,l,{...m,k:'pat'},seed);
  const [li,ti,tok]=cands[Math.floor(rnd()*cands.length)],toks=dToks(lines[li]);
  const shown=toks.map((x,i)=>i===ti?'____':x.t).join('');
  const ctx=lines.slice(Math.max(0,li-1),li).concat([shown],lines.slice(li+1,li+2)).join('\n');
  const pool=[...new Set(cands.map(c=>c[2]))].filter(t=>t!==tok&&(/^\w/.test(t)===/^\w/.test(tok)));
  return pack('New example from the same solution: which token fills the blank?',tok,shuf(pool).concat(['i','0','1','+','-']),`The full line is: ${lines[li].trim()}`,ctx);
}
function dDeep(q,l,m,i){
  const p=DPMAP[q.pat],d=q.dry,code=q.sol[l],F=(DQ.fu=DQ.fu||{}),key=l+':'+i;
  if(!F[key])F[key]={n:1,cur:dFollow(q,l,m,i+1),pick:undefined};
  const f=F[key],fq=f.cur;
  let ans='';
  if(m.k==='pat'){const uses=q.uses||[p.id];ans=`<p style="margin:0">This boss needs <b style="color:var(--gold)">${uses.map(u=>esc(DPMAP[u].name)).join(' + ')}</b>.</p><p style="margin:6px 0 0">Clues in the question: ${uses.map(u=>esc(DPMAP[u].signals[0])).join('; ')}.</p>`}
  else if(m.k==='cx')ans=`<p style="margin:0"><b>${esc(q.cx)}</b></p><p style="margin:6px 0 0">${esc(q.explain)}</p>`;
  else if(m.k==='dry')ans=`<p style="margin:0">Follow the values step by step:</p><ol style="margin:6px 0 0;padding-left:20px">${d.steps.slice(0,m.step+1).map((s,k)=>`<li style="margin-bottom:4px"><code style="font-size:12.5px;color:#8b97a8">${esc(s.line)}</code><br>${s.ch.map(([a,b])=>`<b style="color:var(--mint)">${esc(a)}</b> = ${esc(b)}`).join(' · ')}${k===m.step?' <b>← here</b>':''}</li>`).join('')}</ol><p style="margin:6px 0 0">So <b>${esc(m.var)} = ${esc(m.o[m.a])}</b>.</p>`;
  else ans=`${dCode(m.full)}<p style="margin:6px 0 0">The missing token is <code style="background:#0f1420;padding:1px 6px;border-radius:6px;color:var(--mint)">${esc(m.tok)}</code>. ${esc(q.simple)}</p>`;
  return `<div class="card" style="border-left:4px solid var(--gold);margin-top:8px"><b>🔍 Let's break it down</b>
   <p style="margin:10px 0 4px;font-weight:800">1. Understand the code</p>
   <p style="margin:0">You have: <b>${esc(d.input)}</b></p>
   <details class="out" ${m.k==='tok'||m.k==='dry'?'open':''}><summary>The tested ${LANGN[l]} solution</summary>${dCode(code)}</details>
   <p style="margin:6px 0 0">${esc(q.simple)}</p>
   <p style="margin:12px 0 4px;font-weight:800">2. Why does it work?</p>
   <p style="margin:0">🌍 ${esc(q.like)}</p><p class="dim" style="margin:4px 0 0">${esc(p.idea)}</p>
   <p style="margin:12px 0 4px;font-weight:800">3. The answer</p>${ans}
   ${fq?`<p style="margin:12px 0 4px;font-weight:800">4. Test your understanding${f.n>1?' (try '+f.n+')':''}</p>
   <p style="margin:0 0 6px">${esc(fq.q)}</p>${fq.code?dCode(fq.code):''}
   ${fq.o.map((o,j)=>`<button class="qo${f.pick!==undefined?(j===fq.a?' ok':j===f.pick?' bad':''):''}" data-fu="${i}:${j}" ${f.pick!==undefined?'disabled':''} style="display:block;width:100%;text-align:left;margin:6px 0">${esc(o)}</button>`).join('')}
   ${f.pick!==undefined?`<div class="fb ${f.pick===fq.a?'ok':'bad'}"><b>${f.pick===fq.a?'Correct ⭕ You have got it.':'Not yet ❌'}</b> ${esc(fq.e)}</div>${f.pick!==fq.a?`<button class="btn" data-fumore="${i}" style="width:100%">🔁 Another example</button>`:''}`:''}`:''}
  </div>`;
}
function dWireDeep(q,l,id){
  app.querySelectorAll('[data-fu]').forEach(b=>b.addEventListener('click',()=>{const [i,j]=b.dataset.fu.split(':').map(Number),f=DQ.fu[l+':'+i];if(f.pick!==undefined)return;f.pick=j;if(j===f.cur.a)yay();else boo();const y=window.scrollY;dq(id);window.scrollTo(0,y)}));
  app.querySelectorAll('[data-fumore]').forEach(b=>b.addEventListener('click',()=>{const i=+b.dataset.fumore,f=DQ.fu[l+':'+i],m=dMcqList(q,l)[i];f.n++;f.cur=dFollow(q,l,m,i+1+f.n*7)||f.cur;f.pick=undefined;const y=window.scrollY;dq(id);window.scrollTo(0,y)}));
}
// NQT practice: the same four steps for aptitude questions
function nqDeep(topic,q,NP){
  const isV=topic.startsWith('v:'),name=isV?topic.slice(2):NQ[topic].name;
  if(!NP.fu)NP.fu={n:1,q:isV?nqVerbal(nqShuf(NQV.filter(v=>v.t===name&&v.q!==q.q))[0]):nqGen(topic,Math.floor(Math.random()*1e9)),a:undefined};
  const f=NP.fu,fq=f.q,done=f.a!==undefined,ok=done&&nqIsRight(fq,f.a);
  return `<div class="card" style="border-left:4px solid var(--gold);margin-top:8px"><b>🔍 Let's break it down</b>
   <p style="margin:10px 0 4px;font-weight:800">1. Understand the question</p><p style="margin:0">${nqText(q.q.split('\n').slice(-1)[0])}</p>
   <p style="margin:12px 0 4px;font-weight:800">2. The idea${isV?'':' / shortcut'}</p><p style="margin:0">${isV?'Read the rule carefully: these questions test one grammar or vocabulary point each.':esc(NQ[topic].tip)}</p>
   <p style="margin:12px 0 4px;font-weight:800">3. The answer, worked out</p><p style="margin:0"><b>${esc(nqRightText(q))}</b>. ${nqText(q.e)}</p>
   <p style="margin:12px 0 4px;font-weight:800">4. Test your understanding${f.n>1?' (try '+f.n+')':''}: a similar question</p>
   <p style="margin:0 0 6px;font-weight:600">${nqText(fq.q)}</p>${nqTable(fq)}
   ${fq.type==='num'?`<form id="nfuf" class="row" style="gap:8px"><input id="nfui" class="tarea" style="flex:1;min-height:44px" inputmode="decimal" ${done?'disabled':''} value="${done?esc(String(f.a)):''}" placeholder="Your answer"><button class="btn pri" ${done?'disabled':''}>Check</button></form>`
    :fq.o.map((o,j)=>`<button class="qo${done?(j===fq.a?' ok':j===f.a?' bad':''):''}" data-nfu="${j}" ${done?'disabled':''} style="display:block;width:100%;text-align:left;margin:6px 0">${nqText(o)}</button>`).join('')}
   ${done?`<div class="fb ${ok?'ok':'bad'}"><b>${ok?'Correct ⭕ You have got it.':'Not yet ❌ Answer: '+esc(nqRightText(fq))}</b><br>${nqText(fq.e)}</div>${ok?'':`<button class="btn" id="nfumore" style="width:100%">🔁 Another example</button>`}`:''}
  </div>`;
}
function nqWireDeep(topic,NP){
  const pickA=a=>{NP.fu.a=a;const r=nqIsRight(NP.fu.q,a);nqStat(topic,r);if(r)yay();else boo();save();const y=window.scrollY;nqtp(topic);window.scrollTo(0,y)};
  app.querySelectorAll('[data-nfu]').forEach(b=>b.addEventListener('click',()=>pickA(+b.dataset.nfu)));
  if($('nfuf'))$('nfuf').addEventListener('submit',e=>{e.preventDefault();const v=$('nfui').value.trim();if(v)pickA(v)});
  if($('nfumore'))$('nfumore').addEventListener('click',()=>{const n=NP.fu.n+1;NP.fu=null;const q=NP.q;nqDeep(topic,q,NP);NP.fu.n=n;const y=window.scrollY;nqtp(topic);window.scrollTo(0,y)});
}

