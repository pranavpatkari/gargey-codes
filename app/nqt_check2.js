const fs=require('fs');const html=fs.readFileSync(__dirname+'/index.html','utf8');
const a=html.indexOf('function nqRng'),b=html.indexOf('\n',html.indexOf('function nqGen'));
eval(html.slice(a,b)+';global.NQ=NQ;global.nqGen=nqGen;');
const NEW=['disc','wages','unit','rem','prog','eq','stat','geo','venn','ineq','ds','cube','alpha','matrix','logi','hd'];
let bad=0;const counts={};
const modpowB=(b,e,m)=>{let r=1n,B=BigInt(b)%BigInt(m),E=BigInt(e),M=BigInt(m);while(E>0n){if(E&1n)r=r*B%M;B=B*B%M;E>>=1n}return Number(r)};
for(const key of Object.keys(NQ)){
  let errs=0;const seen=new Set();
  for(let s=1;s<=1500;s++){
    let q;try{q=nqGen(key,s*7919+key.length)}catch(e){errs++;if(errs<3)console.log('THROW',key,e.message);continue}
    const txt=JSON.stringify(q);
    if(/NaN|undefined|Infinity|null/.test(txt)){errs++;if(errs<3)console.log('BADTXT',key,txt.slice(0,300));continue}
    if(q.type==='num'){if(typeof q.num!=='number'||!isFinite(q.num)){errs++;console.log('NUM',key,txt)}}
    else if(!q.o||q.o.length!==4||new Set(q.o).size!==4||q.a<0||q.a>3){errs++;if(errs<3)console.log('OPTS',key,txt.slice(0,300))}
    seen.add(q.q);
    const ans=q.type==='num'?q.num:q.o[q.a];
    if(key==='unit'){let m=q.q.match(/of (\d+)\^(\d+)\?/);let u;if(m)u=modpowB(+m[1],+m[2],10);else{m=q.q.match(/of (\d+)\^(\d+) × (\d+)\^(\d+)/);u=modpowB(+m[1],+m[2],10)*modpowB(+m[3],+m[4],10)%10}if(ans!==String(u)){errs++;console.log('UNIT',q.q,ans,u)}}
    if(key==='rem'){let m=q.q.match(/when (\d+) × (\d+) × (\d+) is divided by (\d+)/),r;if(m)r=Number(BigInt(m[1])*BigInt(m[2])*BigInt(m[3])%BigInt(m[4]));else if(m=q.q.match(/when (\d+)\^(\d+) is divided by (\d+)/))r=modpowB(+m[1],+m[2],+m[3]);else{m=q.q.match(/remainder of (\d+) when divided by (\d+)\. What remainder will it leave when divided by (\d+)/);r=(+m[1])%(+m[3]);if((+m[2])%(+m[3])){errs++;console.log('REMDIV')}}if(ans!==String(r)){errs++;console.log('REM',q.q,ans,r)}}
    if(key==='cube'){const n=+q.q.match(/side (\d+) cm/)[1];let c=[0,0,0,0],tot=0;for(let x=0;x<n;x++)for(let y=0;y<n;y++)for(let z=0;z<n;z++){tot++;const f=[x,y,z].filter(v=>v===0||v===n-1).length;c[f]++}
      const map={'exactly three':c[3],'exactly two':c[2],'exactly one':c[1],'no face':c[0],'in total':tot};const k=Object.keys(map).find(k=>q.q.includes(k));if(ans!==String(map[k])){errs++;console.log('CUBE',q.q,ans,map[k])}}
    if(key==='ineq'){ // brute force: assign 0..4 to the 5 letters
      const legend=/@/.test(q.q.split('\n')[0]);const dec=s=>legend?s.replace(/@/g,'>').replace(/#/g,'≥').replace(/\$/g,'=').replace(/%/g,'<').replace(/&/g,'≤'):s;
      const st=dec(q.q.match(/Statements: (.*)/)[1]).split(', ').map(x=>x.split(' '));
      const cm=q.q.match(/\nI\. (.*)\nII\. (.*)$/);const c1=dec(cm[1]).split(' '),c2=dec(cm[2]).split(' ');
      const letters=[...new Set(st.flatMap(x=>[x[0],x[2]]))];const ev=(v,o,w)=>({'>':v>w,'≥':v>=w,'=':v===w,'<':v<w,'≤':v<=w})[o];
      let all1=true,all2=true,any=false,alwaysOne=true,excl=true;
      const rec=(i,val)=>{if(i===letters.length){if(!st.every(([x,o,y])=>ev(val[x],o,val[y])))return;any=true;const t1=ev(val[c1[0]],c1[1],val[c1[2]]),t2=ev(val[c2[0]],c2[1],val[c2[2]]);if(!t1)all1=false;if(!t2)all2=false;if(!t1&&!t2)alwaysOne=false;if(t1&&t2)excl=false;return}for(let v=0;v<6;v++){val[letters[i]]=v;rec(i+1,val)}};rec(0,{});
      const exp=all1&&all2?'Both I and II follow':all1?'Only I follows':all2?'Only II follows':alwaysOne&&excl?'Either I or II follows':'Neither I nor II follows';
      if(ans!==exp){errs++;if(errs<4)console.log('INEQ',q.q,'|',ans,'| expected',exp)}}
    if(key==='alpha'){const L='ABCDEFGHIJKLMNOPQRSTUVWXYZ';let m;
      if(m=q.q.match(/which letter is (\d+)\w\w to the (right|left) of the (\d+)\w\w letter from the left/)){const t=+m[3]+(m[2]==='right'?1:-1)*(+m[1]);if(ans!==L[t-1]){errs++;console.log('ALPHA0')}}
      else if(m=q.q.match(/(\d+)\w\w from the right end/)){if(ans!==L[26-+m[1]]){errs++;console.log('ALPHA1')}}
      else if(m=q.q.match(/paired with ([A-Z])\?/)){if(ans!==L[25-L.indexOf(m[1])]){errs++;console.log('ALPHA2')}}
      else{m=q.q.match(/be (\d+)\w\w to the (right|left) of the (\d+)\w\w letter from the right/);const R=[...L].reverse();const t=(26-+m[3])+(m[2]==='right'?1:-1)*(+m[1]);if(ans!==R[t]){errs++;console.log('ALPHA3',q.q,ans,R[t])}}}
    if(key==='venn'){const n=q.q.match(/\d+/g).map(Number);let exp;if(/like neither/.test(q.q))exp=n[0]-(n[1]+n[2]-n[3]);else if(/only/.test(q.q))exp=n[0]-n[2];else exp=n[2]+n[3]-(n[0]-n[1]);if(String(ans)!==String(exp)){errs++;console.log('VENN',q.q,ans,exp)}}
    if(key==='prog'&&/divisible/.test(q.q)){const m=+q.q.match(/by (\d+)/)[1],three=/three/.test(q.q);let c=0;for(let x=three?100:10;x<=(three?999:99);x++)if(x%m===0)c++;if(ans!==String(c)){errs++;console.log('PROG')}}
    if(key==='stat'&&/median of/.test(q.q)){const a=q.q.match(/: (.*)\./)[1].split(', ').map(Number).sort((x,y)=>x-y),n=a.length,med=n%2?a[(n-1)/2]:(a[n/2-1]+a[n/2])/2;if(parseFloat(ans)!==med){errs++;console.log('MED',q.q,ans,med)}}
    if(key==='stat'&&/mode of/.test(q.q)){const a=q.q.match(/: (.*)\./)[1].split(', ').map(Number),c={};a.forEach(x=>c[x]=(c[x]||0)+1);const mx=Math.max(...Object.values(c)),modes=Object.keys(c).filter(k=>c[k]===mx);if(modes.length!==1||ans!==modes[0]){errs++;console.log('MODE',q.q,ans,modes)}}
    if(key==='matrix'){const r=q.table.slice(1).map(x=>x.map(Number));const rules=[(a,b)=>a+b,(a,b)=>a*b,(a,b)=>Math.abs(a-b),(a,b)=>(a+b)*2,(a,b)=>a*a+b,(a,b)=>a*b+a,(a,b)=>a*a-b*b];const fit=rules.filter(g=>g(r[0][0],r[0][1])===r[0][2]&&g(r[1][0],r[1][1])===r[1][2]).map(g=>g(r[2][0],r[2][1]));if(new Set(fit).size!==1||ans!==String(fit[0])){errs++;console.log('GRID',q.table,ans,fit)}}
    if(key==='eq'&&/museum/.test(q.q)){const n=q.q.match(/\d+/g).map(Number);/* n tickets for tot, A, C */const [N,tot,A,Cc]=n;const x=(tot-Cc*N)/(A-Cc);if(ans!==String(x)){errs++;console.log('EQ')}}
    if(key==='geo'&&/interior angle of a regular polygon with (\d+)/.test(q.q)){const n=+q.q.match(/with (\d+) sides/)[1];if(Math.abs(parseFloat(ans)-(n-2)*180/n)>0.01){errs++;console.log('GEO')}}
  }
  counts[key]=seen.size;if(errs){bad+=errs;console.log(key,'errors',errs)}
}
console.log('topics',Object.keys(NQ).length);console.log('distinct of 1500 (new):',JSON.stringify(Object.fromEntries(NEW.map(k=>[k,counts[k]]))));console.log('total problems',bad);
