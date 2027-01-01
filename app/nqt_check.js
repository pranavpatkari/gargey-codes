const fs=require('fs');eval(fs.readFileSync(''+__dirname+'/nqt_gen.js','utf8')+';global.NQ=NQ;global.nqGen=nqGen;');
const fact=n=>n<=1?1n:BigInt(n)*fact(n-1);
let bad=0;const counts={};
for(const key of Object.keys(NQ)){
  let errs=0;const seenQ=new Set();
  for(let s=1;s<=1500;s++){
    let q;try{q=nqGen(key,s*7919+key.length)}catch(e){errs++;if(errs<3)console.log('THROW',key,e.message);continue}
    const txt=JSON.stringify(q);
    if(/NaN|undefined|Infinity|null/.test(txt)){errs++;if(errs<3)console.log('BADTXT',key,txt.slice(0,300));continue}
    if(q.type==='num'){if(typeof q.num!=='number'||!isFinite(q.num)){errs++;console.log('NUM',key,txt)}}
    else{if(!q.o||q.o.length!==4||new Set(q.o).size!==4||q.a<0||q.a>3){errs++;if(errs<3)console.log('OPTS',key,txt.slice(0,300))}}
    seenQ.add(q.q);
    // independent cross-checks
    if(key==='perm'){const w=q.q.match(/"(\w+)"/)[1];const c={};[...w].forEach(x=>c[x]=(c[x]||0)+1);let den=1n;for(const v of Object.values(c))den*=fact(v);const ans=fact(w.length)/den;if(q.o[q.a]!==String(ans)){errs++;console.log('PERM',w,q.o[q.a],ans)}}
    if(key==='zeros'){const n=+q.q.match(/of (\d+)!/)[1];const z=fact(n).toString().match(/0*$/)[0].length;if(q.o[q.a]!==String(z)){errs++;console.log('ZEROS',n)}}
    if(key==='cal'){const m=q.q.match(/was (\d+) (\w+) (\d+)/);const M=['January','February','March','April','May','June','July','August','September','October','November','December'].indexOf(m[2])+1;let d=+m[1],y=+m[3],mm=M;if(mm<3){mm+=12;y--}const K=y%100,J=Math.floor(y/100);const h=(d+Math.floor(13*(mm+1)/5)+K+Math.floor(K/4)+Math.floor(J/4)+5*J)%7;const nm=['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday'][h];if(q.o[q.a]!==nm){errs++;console.log('CAL',m[0],q.o[q.a],nm)}}
    if(key==='comb'){const m=q.q.match(/From (\d+) men and (\d+) women.*of (\d+)/);const [M,W,K]=[+m[1],+m[2],+m[3]];let cnt=0;const ex=q.q.match(/exactly (\d+) men/);for(let mask=0;mask<1<<(M+W);mask++){let b=0,men=0;for(let i=0;i<M+W;i++)if(mask>>i&1){b++;if(i<M)men++}if(b!==K)continue;if(ex?men===+ex[1]:men<K)cnt++}if(q.o[q.a]!==String(cnt)){errs++;console.log('COMB',q.q,q.o[q.a],cnt)}}
    if(key==='clock'){const m=q.q.match(/at (\d+):(\d+)/);const h=+m[1]%12,mi=+m[2];const hr=(h*60+mi)*0.5,mn=mi*6;let a=Math.abs(hr-mn);if(a>180)a=360-a;if(parseFloat(q.o[q.a])!==Math.round(a*100)/100){errs++;console.log('CLOCK',m[0],q.o[q.a],a)}}
    if(key==='dir'||key==='series'||key==='lseries'){}
  }
  counts[key]=seenQ.size;if(errs){bad+=errs;console.log(key,'errors',errs)}
}
console.log('distinct questions per generator (of 1500):',JSON.stringify(counts));console.log('total problems',bad);
for(const k of ['seat','dir2','sym','di','pl','train']){const q=nqGen(k,42);console.log('\n--',k,'\n'+q.q,'\n',q.o||q.num,q.a,'\n',q.e)}
