// ---------- hint lines: show the shape of a line with ___ blanks instead of the whole line ----------
// level 1: keeps keywords, types (Capitalised), operators and punctuation; every name and value is a blank.
// level 2: also keeps the first name on the line, names after "." and names of called functions.
const HKW=new Set(('if elif else for while in of not and or return def class import from as is None True False lambda pass break continue yield with try except finally raise del global nonlocal '+
 'function const let var new this null undefined true false typeof instanceof switch case default async await catch throw export extends implements '+
 'public private protected static void int long boolean char double float byte short final throws super interface enum record').split(' '));
const HSQL=new Set(('select from where group by order having join inner left right outer full on and or not null is in between like as distinct count sum avg min max insert into values update set delete '+
 'create table primary key foreign references drop alter add constraint union all exists case when then end commit rollback begin desc asc fetch first rows only offset with cross natural using index view sequence grant revoke to number varchar2 varchar date default check unique cascade nvl coalesce over partition rank row_number dense_rank sysdate round trunc upper lower length substr to_char to_date merge matched minus intersect').split(' '));
function hintLine(line,level,lang){
  const cm=lang==='py'?'#':lang==='sql'?'--':'//';
  const re=/(\s+)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|([A-Za-z_$][\w$]*)|(\d+(?:\.\d+)?[lLfF]?)|([\s\S])/g;
  let body=line,comment='';
  // keep a trailing comment as it is (it explains the line)
  {let q=null;for(let i=0;i<line.length;i++){const ch=line[i];if(q){if(ch==='\\'){i++;continue}if(ch===q)q=null;continue}if(ch==='"'||ch==="'"||ch==='`'){q=ch;continue}if(line.startsWith(cm,i)&&!(cm==='//'&&line[i-1]===':')){body=line.slice(0,i);comment=line.slice(i);break}}}
  const toks=[];let m;while((m=re.exec(body)))toks.push(m[1]?{t:m[1],k:'ws'}:m[2]?{t:m[2],k:'str'}:m[3]?{t:m[3],k:'id'}:m[4]?{t:m[4],k:'num'}:{t:m[5],k:'p'});
  const nextNonWs=i=>{for(let j=i+1;j<toks.length;j++)if(toks[j].k!=='ws')return toks[j];return null};
  const prevNonWs=i=>{for(let j=i-1;j>=0;j--)if(toks[j].k!=='ws')return toks[j];return null};
  let firstId=toks.findIndex(t=>t.k!=='ws');if(firstId>=0&&toks[firstId].k!=='id')firstId=-1;
  let blanks=0;
  const out=toks.map((t,i)=>{
    if(t.k==='ws'||t.k==='p')return t.t;
    if(t.k==='id'){
      const lw=t.t.toLowerCase();
      if(lang==='sql'?HSQL.has(lw):HKW.has(t.t))return t.t;
      if(lang!=='sql'&&/^[A-Z]/.test(t.t))return t.t;
      if(lang==='py'&&/^(f|r|b|rb|fr)$/i.test(t.t)&&toks[i+1]&&toks[i+1].k==='str')return t.t;
      if(level>=2){const pv=prevNonWs(i),nx=nextNonWs(i);
        if(i===firstId||(pv&&(pv.t==='.'||pv.t==='<'||pv.t==='/'))||(nx&&nx.t==='('))return t.t}
    }
    blanks++;
    if(t.k==='str')return t.t[0]+'___'+t.t[0];
    return '___';
  });
  let s=out.join('');
  for(let k=0;k<3;k++)s=s.replace(/___(?:\.___|\[___\]|\(\))+/g,'___');
  return blanks?s+comment:line;
}
// A whole program as hint lines: the signature line stays, every other line becomes a hint line.
function hintCode(src,lang,level=2){
  let inHeap=false;
  return src.split('\n').filter(l=>{if(/^class Heap\b/.test(l)){inHeap=true;return false}if(inHeap){if(/^\}/.test(l))inHeap=false;return false}return true})
   .map((l,i,a)=>{const t=l.trim();if(/^(def |function |static (?!class)|public |import |from )/.test(t)||/^static class /.test(t)||/^[{}()\];,]*$/.test(t)||/^(else|try|finally)\b/.test(t))return l;return hintLine(l,level,lang)}).join('\n');
}
