// ---------- ⏱ Timed duels: a countdown, no hints, results at the end ----------
const TM_KINDS={
  quick:{name:'Quick duel',sub:'1 Medium · 25 min',mins:25,levels:['Medium']},
  hard:{name:'Hard duel',sub:'1 Hard · 40 min',mins:40,levels:['Hard']},
  round:{name:'Interview round',sub:'2 problems (Medium + Hard) · 60 min',mins:60,levels:['Medium','Hard']},
  sprint:{name:'Sprint',sub:'3 problems (Easy, Medium, Hard) · 60 min',mins:60,levels:['Easy','Medium','Hard']},
};
let TMI=null;
function tmPick(levels){
  const all=DSA.patterns.flatMap(p=>p.qs),used=new Set((S.tmh||[]).flatMap(h=>h.ids)),out=[];
  for(const lv of levels){
    let pool=all.filter(q=>q.level===lv&&!out.includes(q.id));
    const fresh=pool.filter(q=>!dDone(q.id)&&!used.has(q.id));
    if(fresh.length)pool=fresh;
    out.push(pool[Math.floor(Math.random()*pool.length)].id);
  }
  return out;
}
const tmFmt=ms=>{ms=Math.max(0,ms);const s=Math.round(ms/1000);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
function timed(){
  if(TMI){clearInterval(TMI);TMI=null}
  const h=S.tmh||[],live=S.tm&&!S.tm.over;
  const best={};h.forEach(r=>{const n=Object.keys(r.solved).length;if(n===r.ids.length){const t=Math.max(...Object.values(r.solved));if(!best[r.kind]||t<best[r.kind])best[r.kind]=t}});
  app.innerHTML=head('⏱ Timed duels','Beat the clock like a real coding round','dsa')+
  `<div class="card"><p style="margin:0">A random boss (or several), a countdown, and <b>no hints, MCQs or solutions</b> until the duel ends. Write in <b>JavaScript</b> to have your code checked against the tests automatically; in Python or Java, tick "I solved it" honestly and compare afterwards.</p></div>
  ${live?`<button class="big" data-go="tq">▶ Continue your ${esc(TM_KINDS[S.tm.kind].name)}<small>${tmFmt(S.tm.start+S.tm.limit-Date.now())} left</small></button>`:''}
  ${Object.entries(TM_KINDS).map(([k,v])=>`<button class="unit" data-tk="${k}"><span class="n">⏱</span><span class="t"><b>${v.name}</b><small>${v.sub}${best[k]?' · best '+tmFmt(best[k]):''}</small></span><span class="lv">${v.mins}′</span></button>`).join('')}
  ${h.length?`<h2>📜 Recent duels</h2>`+h.slice(-8).reverse().map(r=>{const n=Object.keys(r.solved).length;return `<div class="card" style="padding:10px 12px"><b>${esc(TM_KINDS[r.kind].name)}</b> · ${n}/${r.ids.length} solved · ${new Date(r.start).toLocaleDateString()}<br><small class="dim">${r.ids.map(id=>`${n&&r.solved[id]?'✅':'❌'} ${esc(DQMAP[id].title)}${r.solved[id]?' ('+tmFmt(r.solved[id])+')':''}`).join(' · ')}</small></div>`}).join(''):''}`;
  app.querySelectorAll('[data-tk]').forEach(b=>b.addEventListener('click',()=>{
    if(live&&!confirmEnd())return;
    const k=b.dataset.tk;S.tm={kind:k,ids:tmPick(TM_KINDS[k].levels),cur:0,start:Date.now(),limit:TM_KINDS[k].mins*60000,solved:{},code:{},over:false};save();go('tq')}));
}
function confirmEnd(){return true}
function tmFinish(){if(!S.tm||S.tm.over)return;S.tm.over=true;S.tmh=(S.tmh||[]).concat([{kind:S.tm.kind,ids:S.tm.ids,start:S.tm.start,solved:S.tm.solved}]).slice(-30);
  const n=Object.keys(S.tm.solved).length;if(n){S.xp+=10*n;S.dc+=n===S.tm.ids.length?10:0}save()}
function tq(){
  if(TMI){clearInterval(TMI);TMI=null}
  const T=S.tm;if(!T)return go('timed');
  const left=T.start+T.limit-Date.now();
  if(!T.over&&left<=0)tmFinish();
  if(T.over){
    const n=Object.keys(T.solved).length;
    app.innerHTML=head('⏱ Duel over',TM_KINDS[T.kind].name+' · '+n+'/'+T.ids.length+' solved','timed')+
    `<div class="fb ${n===T.ids.length?'ok':'bad'}"><b>${n===T.ids.length?'Clean sweep! Every boss down in time 🏆':n?'Good fight: '+n+' of '+T.ids.length+' bosses down.':'The clock won this time.'}</b> ${n?'+'+(10*n)+' XP'+(n===T.ids.length?' · +10 DC':''):''}</div>
    ${T.ids.map(id=>{const q=DQMAP[id];return `<div class="card"><b>${T.solved[id]?'✅':'❌'} ${esc(q.title)}</b> <small class="dim">${esc(q.level)} · ${esc(DPMAP[q.pat].name)}${T.solved[id]?' · solved at '+tmFmt(T.solved[id]):''}</small><p style="margin:6px 0 0">${esc(q.simple)}</p><button class="btn" data-open="${id}" style="margin-top:8px;width:100%">📖 Open: explanation, dry run & solution</button></div>`}).join('')}
    <button class="big" data-go="timed">⏱ Another duel</button>`;
    app.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{S.dsaMode='read';save();DQ=null;go('dq',b.dataset.open)}));
    return;
  }
  const id=T.ids[T.cur],q=DQMAP[id],l=dLang(),key=id+':'+l,code=T.code[key]!=null?T.code[key]:q.stub[l],res=T.res&&T.res.id===id?T.res.r:null;
  let resHtml='';
  if(res){if(res.fatal)resHtml=`<div class="fb bad"><b>Could not run.</b> ${esc(res.fatal)}</div>`;
    else{const pass=res.out.map((o,i)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[i][1],q)),n=pass.filter(Boolean).length;
      resHtml=`<div class="fb ${n===pass.length?'ok':'bad'}"><b>${n===pass.length?'All tests passed! Boss down ⚔️':n+'/'+pass.length+' tests passed'}</b></div>`+res.out.map((o,i)=>pass[i]?'':`<div class="card" style="padding:8px 10px;border-left:4px solid var(--red)"><small>❌ Test ${i+1}</small><div style="font-size:14px;word-break:break-word">${dCall(q,q.tests[i][0])}</div><div style="font-size:14px">Expected <b>${esc(dOut(q,q.tests[i][1]))}</b>, got <span style="color:var(--red)">${o.err?esc(o.err):esc(dOut(q,o.got))}</span></div></div>`).join('')}}
  app.innerHTML=head('⏱ '+esc(TM_KINDS[T.kind].name),'No hints until the end · problem '+(T.cur+1)+'/'+T.ids.length,'timed')+
  `<div class="card" style="display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:5;border-left:4px solid var(--gold)"><b id="tclock" style="font-size:26px;font-variant-numeric:tabular-nums">${tmFmt(left)}</b><span class="dim">${Object.keys(T.solved).length}/${T.ids.length} solved</span></div>
  ${T.ids.length>1?`<div class="row" style="gap:6px;margin-bottom:8px">${T.ids.map((x,i)=>`<button class="btn${i===T.cur?' on':''}" data-tcur="${i}" style="flex:1;min-height:40px;${i===T.cur?'border-color:var(--gold);color:var(--gold)':''}">${T.solved[x]?'✅':i+1} ${esc(DQMAP[x].level)}</button>`).join('')}</div>`:''}
  <div class="card"><b>${esc(q.title)}</b> <small class="dim">${esc(q.level)}</small><p style="margin:6px 0 0">${esc(q.story)}</p></div>
  <p class="task">📝 ${esc(q.task)}</p>
  <div class="card"><b>Examples</b>${q.tests.slice(0,2).map(t=>`<div style="margin-top:6px;font-size:14px;word-break:break-word"><small class="dim">Input:</small> ${dCall(q,t[0])}<br><small class="dim">Output:</small> <b>${esc(dOut(q,t[1]))}</b></div>`).join('')}</div>
  ${dLangBar()}
  <textarea id="tta" class="tarea" rows="12" spellcheck="false" autocapitalize="off" autocorrect="off" autocomplete="off" aria-label="Your code">${esc(code)}</textarea>
  ${T.solved[id]?`<div class="fb ok"><b>Solved at ${tmFmt(T.solved[id])}.</b> ${T.ids.length>1?'Pick the next problem above.':''}</div>`:
   l==='js'?`<button class="big" id="trun" style="margin-top:8px">▶ Run ${q.tests.length} tests</button>`:`<button class="big" id="tself" style="margin-top:8px">✔ I solved it (honest self-check)<small>Compare with the tested solution after the duel</small></button>`}
  <div id="tres" style="margin-top:8px">${resHtml}</div>
  <button class="btn" id="tend" style="width:100%;margin-top:10px">🏳️ End the duel now</button>`;
  const ta=$('tta');
  ta.addEventListener('input',()=>{T.code[key]=ta.value;save()});
  ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const a=ta.selectionStart;ta.value=ta.value.slice(0,a)+'  '+ta.value.slice(ta.selectionEnd);ta.setSelectionRange(a+2,a+2);T.code[key]=ta.value;save()}});
  dWireLang(()=>tq());
  app.querySelectorAll('[data-tcur]').forEach(b=>b.addEventListener('click',()=>{T.cur=+b.dataset.tcur;save();tq()}));
  const solved=()=>{T.solved[id]=Date.now()-T.start;yay();save();if(Object.keys(T.solved).length===T.ids.length){tmFinish()}tq()};
  if($('trun'))$('trun').addEventListener('click',()=>{$('trun').firstChild.textContent='⏳ Running…';dRun(q,ta.value,r=>{T.res={id,r};
    const ok=!r.fatal&&r.out.every((o,i)=>!o.err&&dNorm(o.got,q)===dNorm(q.tests[i][1],q));if(ok)solved();else{boo();save();tq()}})});
  if($('tself'))$('tself').addEventListener('click',solved);
  $('tend').addEventListener('click',()=>{tmFinish();tq()});
  TMI=setInterval(()=>{const el=$('tclock');if(!el||!S.tm||S.tm.over){clearInterval(TMI);TMI=null;return}
    const ms=S.tm.start+S.tm.limit-Date.now();el.textContent=tmFmt(ms);if(ms<=60000)el.style.color='var(--red)';if(ms<=0){clearInterval(TMI);TMI=null;tmFinish();tq()}},1000);
}

