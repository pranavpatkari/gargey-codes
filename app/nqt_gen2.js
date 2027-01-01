// ===================== v1.16: 16 more TCS NQT topics (pasted into index.html inside the NQ block) =====================
const modpow=(b,e,m)=>{let r=1%m;b%=m;while(e>0){if(e&1)r=r*b%m;b=b*b%m;e=Math.floor(e/2)}return r};
const LET='ABCDEFGHIJKLMNOPQRSTUVWXYZ',ord=n=>n+((n%100>=11&&n%100<=13)?'th':(['th','st','nd','rd'][n%10]||'th'));
// ---------- numerical ----------
T('num','disc','Discounts & marked price','Successive discounts a% and b% equal one discount of a + b − ab/100. To make p% profit after a d% discount, mark the price at CP × (100 + p)/(100 − d).',()=>{
  const k=ri(0,2);
  if(k===0){const a=pick([10,15,20,25,30]),b=pick([10,20,25,40]),eq=a+b-a*b/100;
    return mc(`A shop offers two successive discounts of ${a}% and ${b}% on a jacket. What single discount is equivalent to these two?`,eq,[a+b,a*b/100,eq+5,(a+b)/2],`Equivalent discount = a + b − ab/100 = ${a} + ${b} − (${a}×${b})/100 = ${fmt(eq)}%. The second discount is taken on the already reduced price, so it is less than ${a+b}%.`,'%')}
  if(k===1){let m,d,p;do{m=pick([20,25,30,40,50,60]);d=pick([10,15,20,25]);p=(100+m)*(100-d)/100-100}while(p<=0);
    return mc(`A trader marks his goods ${m}% above the cost price and then gives a discount of ${d}%. What is his profit percentage?`,p,[m-d,m,p+d/5,(m-d)/2],`Take CP = 100. MP = ${100+m}. SP = ${100+m} × ${100-d}/100 = ${fmt((100+m)*(100-d)/100)}. Profit = ${fmt(p)} on 100, so ${fmt(p)}%. (Not simply ${m} − ${d}: the discount is on the marked price.)`,'%')}
  let cp,p,d;do{cp=pick([600,720,800,900,1200,1500]);p=pick([10,20,25,35]);d=pick([10,20,25,40])}while(cp*(100+p)%(100-d));
  const mp=cp*(100+p)/(100-d);
  return {type:'num',q:`An article costs ₹${cp}. At what price (in ₹) should it be marked so that after a ${d}% discount the seller still makes a ${p}% profit?`,num:mp,e:`Required SP = ${cp} × ${100+p}/100 = ₹${fmt(cp*(100+p)/100)}. SP = MP × ${100-d}/100, so MP = ${fmt(cp*(100+p)/100)} × 100/${100-d} = ₹${fmt(mp)}.`}});
T('num','wages','Work & wages','Total work = men × days × hours, so M₁D₁H₁ = M₂D₂H₂ for the same job. Wages are shared in the ratio of the work each person does (their 1-day work × days).',()=>{
  const k=ri(0,2);
  if(k===0){let m1,d1,m2;do{m1=pick([6,8,10,12,15,18,20,24]);d1=pick([10,12,15,18,20,24]);m2=pick([4,5,6,8,9,10,12,15,16,20,30])}while(m1*d1%m2||m1===m2);
    const d2=m1*d1/m2;
    return mc(`${m1} workers can build a wall in ${d1} days. How many days will ${m2} workers take to build the same wall?`,d2,[d1*m2/m1,d1+m1-m2,d2+2,d2-1],`Work = ${m1} × ${d1} = ${m1*d1} worker-days. Days = ${m1*d1}/${m2} = ${d2}. More workers → fewer days (inverse proportion).`,' days')}
  if(k===1){let a,b,W;do{a=pick([10,12,15,18,20,24,30]);b=pick([10,12,15,20,24,30,40]);W=pick([1200,1500,1800,2000,2400,3000,3600,4500])}while(a===b||W%(a+b));
    const sa=W*b/(a+b),A=pick(NAMES),B=pick(NAMES.filter(n=>n!==A));
    return mc(`${A} can finish a job in ${a} days and ${B} in ${b} days. They work together and are paid ₹${W} in all. What is ${A}'s share?`,sa,[W*a/(a+b),W/2,W-sa+100,sa/2],`One day's work: ${A} = 1/${a}, ${B} = 1/${b}. They work the same number of days, so shares are in the ratio 1/${a} : 1/${b} = ${b} : ${a}. ${A}'s share = ${W} × ${b}/${a+b} = ₹${fmt(sa)}.`)}
  let m1,h1,d1,m2,h2;do{m1=pick([8,10,12,15,16,20]);h1=pick([6,8,9,10]);d1=pick([10,12,15,18,24]);m2=pick([6,8,10,12,16,18,20,24]);h2=pick([5,6,8,9,10,12])}while((m1*h1*d1)%(m2*h2)||(m1===m2&&h1===h2));
  const d2=m1*h1*d1/(m2*h2);
  return {type:'num',q:`${m1} men working ${h1} hours a day finish a project in ${d1} days. In how many days will ${m2} men working ${h2} hours a day finish it?`,num:d2,e:`M₁H₁D₁ = M₂H₂D₂: ${m1}×${h1}×${d1} = ${m2}×${h2}×D₂ → D₂ = ${m1*h1*d1}/${m2*h2} = ${fmt(d2)} days.`}});
T('num','unit','Unit digit','Only the last digit matters. Powers repeat in a cycle of 4: find the exponent mod 4 (use 4 when the remainder is 0). Digits 0, 1, 5 and 6 always keep their unit digit.',()=>{
  const k=ri(0,1),cyc=d=>[d,d*d%10,d*d*d%10,d**4%10];
  if(k===0){const b=pick([2,3,4,7,8,9,12,13,17,18,22,23,27,28,33,37,43,47,53,57,62,67,73,78,87,93,98]),e=ri(23,998),u=modpow(b,e,10),d=b%10,r=e%4||4;
    return mc(`What is the unit digit of ${b}^${e}?`,u,[cyc(d)[(r)%4],cyc(d)[(r+1)%4],d,(u+5)%10,(u+1)%10],`Only the last digit ${d} matters. Its powers cycle every 4: ${cyc(d).join(', ')}. ${e} mod 4 = ${e%4}${e%4?'':' → use 4'}, so the unit digit is the ${r}${['','st','nd','rd','th'][r]} term: ${u}.`)}
  const b1=pick([2,3,7,8,13,17,24,29]),e1=ri(11,99),b2=pick([3,4,7,9,12,19,33]),e2=ri(11,99),u1=modpow(b1,e1,10),u2=modpow(b2,e2,10),u=u1*u2%10;
  return mc(`What is the unit digit of ${b1}^${e1} × ${b2}^${e2}?`,u,[u1,u2,(u1+u2)%10,(u+3)%10],`Unit digit of ${b1}^${e1} = ${u1} (cycle of ${b1%10}: ${cyc(b1%10).join(', ')}; ${e1} mod 4 = ${e1%4}). Unit digit of ${b2}^${e2} = ${u2}. Multiply the unit digits: ${u1} × ${u2} = ${u1*u2} → ${u}.`)});
T('num','rem','Remainders','Remainder of a sum or product = sum or product of the remainders, reduced again. If N leaves r on division by D, and d divides D, then N leaves r mod d on division by d.',()=>{
  const k=ri(0,2);
  if(k===0){const d=pick([7,9,11,12,13]),a=ri(101,999),b=ri(101,999),c=ri(101,999),r=a%d*(b%d)*(c%d)%d;
    return mc(`What is the remainder when ${a} × ${b} × ${c} is divided by ${d}?`,r,[(a+b+c)%d,(a%d)*(b%d)*(c%d),(r+1)%d,(r+d-1)%d],`Replace each number by its remainder: ${a} → ${a%d}, ${b} → ${b%d}, ${c} → ${c%d}. ${a%d} × ${b%d} × ${c%d} = ${a%d*(b%d)*(c%d)}, and ${a%d*(b%d)*(c%d)} mod ${d} = ${r}.`)}
  if(k===1){const d=pick([13,17,19,23,29]),m=pick([11,13,17,21,23]),D=d*m,r=ri(d+1,D-1);
    return mc(`A number leaves a remainder of ${r} when divided by ${D}. What remainder will it leave when divided by ${d}?`,r%d,[r%m,Math.floor(r/d),(r%d+1)%d,d-r%d],`N = ${D}q + ${r}. Since ${D} = ${d} × ${m}, the ${D}q part divides evenly by ${d}. So the remainder is ${r} mod ${d} = ${r%d}.`)}
  const b=pick([2,3,5]),m=pick([7,9,11,13].filter(x=>gcd(x,b)===1)),e=ri(30,200),r=modpow(b,e,m);let c=1,p=b%m;while(p!==1){p=p*b%m;c++}
  return mc(`What is the remainder when ${b}^${e} is divided by ${m}?`,r,[modpow(b,e+1,m),modpow(b,e%m,m),(r+1)%m,m-1],`Find the first power of ${b} that leaves 1: ${b}^${c} leaves 1 when divided by ${m}. ${e} = ${c} × ${Math.floor(e/c)} + ${e%c}, so ${b}^${e} leaves the same remainder as ${b}^${e%c} = ${b**(e%c)}, which is ${r} mod ${m}.`)});
T('num','prog','Progressions (AP & GP)','AP: nth term = a + (n − 1)d, sum of n terms = n/2 × (2a + (n − 1)d). GP: nth term = a × rⁿ⁻¹. Count of multiples of k between two numbers = ⌊last/k⌋ − ⌊(first − 1)/k⌋.',()=>{
  const k=ri(0,3);
  if(k===0){const a=ri(2,15),d=ri(3,9),n=ri(15,40),t=a+(n-1)*d;
    return mc(`What is the ${ord(n)} term of the series ${a}, ${a+d}, ${a+2*d}, ${a+3*d}, …?`,t,[a+n*d,t-d,n*d,t+a],`a = ${a}, d = ${d}. Term = a + (n − 1)d = ${a} + ${n-1} × ${d} = ${t}.`)}
  if(k===1){const a=ri(1,10),d=ri(2,6),n=pick([10,12,15,20,25]),s=n*(2*a+(n-1)*d)/2;
    return {type:'num',q:`Find the sum of the first ${n} terms of the series ${a}, ${a+d}, ${a+2*d}, …`,num:s,e:`Sum = n/2 × (2a + (n − 1)d) = ${n}/2 × (${2*a} + ${n-1}×${d}) = ${n/2} × ${2*a+(n-1)*d} = ${s}.`}}
  if(k===2){const a=pick([2,3,4,5]),r=pick([2,3]),n=ri(5,8),t=a*r**(n-1);
    return mc(`What is the ${ord(n)} term of the geometric series ${a}, ${a*r}, ${a*r*r}, …?`,t,[a*r**n,a*r**(n-2),t+a,a*(n-1)*r],`Common ratio r = ${r}. Term = a × rⁿ⁻¹ = ${a} × ${r}^${n-1} = ${t}.`)}
  const m=pick([6,7,8,9,11,12,13,15]),three=R()<0.5,lo=three?100:10,hi=three?999:99,c=Math.floor(hi/m)-Math.floor((lo-1)/m);
  return mc(`How many ${three?'three':'two'}-digit numbers are divisible by ${m}?`,c,[Math.floor(hi/m),c+1,c-1,Math.round((hi-lo+1)/m)+2],`Multiples of ${m} up to ${hi}: ⌊${hi}/${m}⌋ = ${Math.floor(hi/m)}. Up to ${lo-1}: ⌊${lo-1}/${m}⌋ = ${Math.floor((lo-1)/m)}. Difference = ${c}.`)});
T('num','eq','Equations (word problems)','Name each unknown, write one equation per fact, then eliminate. Always check the answer against every fact in the question.',()=>{
  const k=ri(0,3);
  if(k===0){const A=pick([150,200,250,300]),Cc=pick([80,100,120]),n=ri(20,60),ad=ri(5,n-5),tot=ad*A+(n-ad)*Cc;
    return mc(`A museum sold ${n} tickets for ₹${tot}. An adult ticket costs ₹${A} and a child ticket ₹${Cc}. How many adult tickets were sold?`,ad,[n-ad,ad+2,Math.round(tot/A),ad-3],`Let adults = x. ${A}x + ${Cc}(${n} − x) = ${tot} → ${A-Cc}x = ${tot} − ${Cc*n} = ${tot-Cc*n} → x = ${ad}.`)}
  if(k===1){const x=ri(30,90),y=ri(5,x-5);
    return mc(`The sum of two numbers is ${x+y} and their difference is ${x-y}. What is the larger number?`,x,[y,x+y-x/2,(x+y)/2,x-y],`Larger = (sum + difference)/2 = (${x+y} + ${x-y})/2 = ${x}. Smaller = ${y}.`)}
  if(k===2){let a,b;do{a=ri(1,8);b=ri(a+1,9)}while(a===b);const n=10*a+b;
    return {type:'num',q:`The sum of the digits of a two-digit number is ${a+b}. When the digits are reversed, the number increases by ${9*(b-a)}. Find the number.`,num:n,e:`Let the number be 10a + b. Reversing adds 9(b − a) = ${9*(b-a)}, so b − a = ${b-a}. With a + b = ${a+b}: b = ${b}, a = ${a}. Number = ${n}.`}}
  const n=ri(20,50),f=ri(3,n-3),t=5*f+2*(n-f);
  return mc(`A bag has ${n} coins, all of ₹2 and ₹5, worth ₹${t} in total. How many ₹5 coins are there?`,f,[n-f,Math.floor(t/5),f+3,f-2],`Let ₹5 coins = x. 5x + 2(${n} − x) = ${t} → 3x = ${t-2*n} → x = ${f}.`)});
T('num','stat','Mean, median & mode','Median: sort first, then take the middle value (average the two middle values for an even count). Mode: the most frequent value. For moderately skewed data, Mode ≈ 3 × Median − 2 × Mean.',()=>{
  const k=ri(0,2);
  if(k===0){const n=pick([7,8,9,10]),a=Array.from({length:n},()=>ri(10,95));const s=[...a].sort((x,y)=>x-y),med=n%2?s[(n-1)/2]:(s[n/2-1]+s[n/2])/2;
    return mc(`Find the median of: ${a.join(', ')}.`,med,[a[Math.floor(n/2)],a.reduce((p,c)=>p+c,0)/n,s[Math.floor(n/2)]===med?med+1:s[Math.floor(n/2)],s[n-1]-s[0]],`Sort: ${s.join(', ')}. ${n} values, ${n%2?`the middle (${(n+1)/2}th) value is ${med}`:`average the ${n/2}th and ${n/2+1}th: (${s[n/2-1]} + ${s[n/2]})/2 = ${fmt(med)}`}. (Do not take the middle of the unsorted list.)`)}
  if(k===1){const m=ri(3,15),others=shuf(Array.from({length:12},(_,i)=>i+3).filter(x=>x!==m)).slice(0,4);const a=shuf([m,m,m,...others.flatMap((x,i)=>i<2?[x,x]:[x])]);
    return mc(`Find the mode of: ${a.join(', ')}.`,m,[others[0],others[1],Math.max(...a),Math.round(a.reduce((p,c)=>p+c,0)/a.length)],`Count each value: ${m} appears 3 times, ${others[0]} and ${others[1]} twice, the others once. The mode is ${m}.`)}
  const mean=ri(20,60),med=mean+pick([-6,-4,-3,-2,2,3,4,6]),mo=3*med-2*mean;
  return mc(`In a moderately skewed distribution the mean is ${mean} and the median is ${med}. Using the empirical relation, what is the mode?`,mo,[3*mean-2*med,(mean+med)/2,2*med-mean,mo+med-mean],`Mode = 3 × Median − 2 × Mean = 3×${med} − 2×${mean} = ${3*med} − ${2*mean} = ${mo}.`)});
T('num','geo','Geometry (angles & triangles)','Interior angles of an n-sided polygon add to (n − 2) × 180°. Each exterior angle of a regular polygon is 360°/n. Diagonals = n(n − 3)/2. Triangle angles add to 180°.',()=>{
  const k=ri(0,4);
  if(k===0){const n=pick([5,6,8,9,10,12,15,18,20]),ang=180-360/n;
    return mc(`What is each interior angle of a regular polygon with ${n} sides?`,ang,[360/n,(n-2)*180,180-180/n,ang+10],`Each exterior angle = 360/${n} = ${fmt(360/n)}°. Interior = 180 − ${fmt(360/n)} = ${fmt(ang)}°. (Check: (${n} − 2) × 180 / ${n} = ${fmt(ang)}.)`,'°')}
  if(k===1){const n=pick([8,9,10,12,15,18,20,24,30,36]);
    return mc(`Each exterior angle of a regular polygon is ${360/n}°. How many sides does it have?`,n,[180/(360/n),n+2,n-2,n*2],`Exterior angles always add to 360°, so n = 360/${360/n} = ${n}.`)}
  if(k===2){const n=ri(6,20),dg=n*(n-3)/2;
    return mc(`How many diagonals does a polygon with ${n} sides have?`,dg,[n*(n-1)/2,n*(n-3),dg-n,dg+n],`Each vertex joins ${n} − 3 others by a diagonal (not itself or its 2 neighbours): ${n}(${n}−3)/2 = ${dg}. Divide by 2 so each diagonal is counted once.`)}
  if(k===3){let a,b,c;do{a=ri(1,6);b=ri(1,7);c=ri(2,9)}while(180%(a+b+c)||a===b&&b===c);const u=180/(a+b+c),big=Math.max(a,b,c)*u;
    return mc(`The angles of a triangle are in the ratio ${a} : ${b} : ${c}. What is the largest angle?`,big,[Math.min(a,b,c)*u,big+u,180/3,[a,b,c].sort((x,y)=>x-y)[1]*u],`${a} + ${b} + ${c} = ${a+b+c} parts = 180°, so 1 part = ${u}°. Largest = ${Math.max(a,b,c)} × ${u} = ${big}°.`,'°')}
  const [p,q,h]=pick([[3,4,5],[5,12,13],[8,15,17],[7,24,25],[20,21,29],[9,40,41]]),m=pick([1,2,3]);
  return mc(`A ladder leaning against a wall reaches a point ${q*m} m up the wall when its foot is ${p*m} m from the wall. How long is the ladder?`,h*m,[(p+q)*m,(q+1)*m,(h+1)*m,Math.round(Math.sqrt(q*q*m*m-p*p*m*m))],`Wall, ground and ladder form a right triangle: ladder² = ${p*m}² + ${q*m}² = ${p*p*m*m} + ${q*q*m*m} = ${h*h*m*m}, so ladder = ${h*m} m.`,' m')});
// ---------- reasoning ----------
T('rea','venn','Sets & Venn diagrams','n(A ∪ B) = n(A) + n(B) − n(A ∩ B). "Only A" = n(A) − n(A ∩ B). Neither = total − n(A ∪ B). Draw the two circles and fill the overlap first.',()=>{
  const k=ri(0,2),[X,Y]=pick([['tea','coffee'],['cricket','football'],['Hindi','English'],['Python','Java'],['music','dance']]);
  let both,a,b,tot;do{both=ri(5,25);a=both+ri(5,40);b=both+ri(5,40);tot=a+b-both+ri(0,30)}while(tot>150);
  const neither=tot-(a+b-both);
  if(k===0)return mc(`In a group of ${tot} people, ${a} like ${X}, ${b} like ${Y} and ${both} like both. How many like neither?`,neither,[tot-a-b,tot-(a+b),neither+both,tot-a-b+2*both].map(Math.abs),`Like at least one = ${a} + ${b} − ${both} = ${a+b-both}. Neither = ${tot} − ${a+b-both} = ${neither}.`);
  if(k===1)return mc(`In a class, ${a} students study ${X}, ${b} study ${Y} and ${both} study both. How many study only ${X}?`,a-both,[a,b-both,a+b-2*both,both],`Only ${X} = ${X} − both = ${a} − ${both} = ${a-both}.`);
  return {type:'num',q:`Out of ${tot} employees, ${neither} use neither ${X} nor ${Y}. ${a} use ${X} and ${b} use ${Y}. How many use both?`,num:both,e:`At least one = ${tot} − ${neither} = ${tot-neither}. Both = ${a} + ${b} − ${tot-neither} = ${both}.`}});
T('rea','ineq','Inequalities','Follow the chain from one letter to the other. If every sign on the way points the same way (or is =), the conclusion follows; the result is strict if any sign is strict. One opposite sign anywhere breaks it.',()=>{
  const coded=R()<0.5,L=shuf(['A','B','C','D','E','F','G','H','K','M','P','Q','R','S','T']).slice(0,5);
  let ops,rel;
  const derive=(i,j)=>{if(i===j)return '=';const s=i<j?1:-1;let up=false,dn=false,strict=false;for(let x=Math.min(i,j);x<Math.max(i,j);x++){const o=ops[x];if(o==='>'||o==='≥')up=true;if(o==='<'||o==='≤')dn=true;if(o==='>'||o==='<')strict=true}
    if(up&&dn)return null;let r=!up&&!dn?'=':up?(strict?'>':'≥'):(strict?'<':'≤');if(s<0)r={'>':'<','≥':'≤','<':'>','≤':'≥','=':'='}[r];return r};
  const follows=(d,c)=>d!==null&&({'>':['>','≥'],'≥':['≥'],'<':['<','≤'],'≤':['≤'],'=':['=','≥','≤']}[d]||[]).includes(c);
  let I,II,ans,either=false,tries=0;
  do{ops=Array.from({length:4},()=>pick(['>','≥','=','<','≤','>','<']));
    const pairs=[];for(let i=0;i<5;i++)for(let j=i+2;j<5;j++)pairs.push([i,j]);
    const ne=pairs.filter(([i,j])=>{const d=derive(i,j);return d==='≥'||d==='≤'});
    if(ne.length&&R()<0.3){const [i,j]=pick(ne),d=derive(i,j);I=[i,j,d==='≥'?'>':'<'];II=[i,j,'='];either=true}
    else{const p1=pick(pairs),p2=pick(pairs.filter(p=>p!==p1));const mk=([i,j])=>{const d=derive(i,j);const c=d&&R()<0.6?(d==='='?pick(['=','≥']):d):pick(['>','<','≥','≤']);return R()<0.5?[i,j,c]:[j,i,{'>':'<','<':'>','≥':'≤','≤':'≥','=':'='}[c]]};I=mk(p1);II=mk(p2);either=false}
    tries++}while(tries<50&&(I[0]===II[0]&&I[1]===II[1]&&!either));
  const f1=follows(derive(I[0],I[1]),I[2]),f2=follows(derive(II[0],II[1]),II[2]);
  ans=f1&&f2?'Both I and II follow':f1?'Only I follows':f2?'Only II follows':either?'Either I or II follows':'Neither I nor II follows';
  // double-check by trying every value 0–5 for the five letters; skip questions whose answer depends on exam convention
  {const ev=(v,o,w)=>({'>':v>w,'≥':v>=w,'=':v===w,'<':v<w,'≤':v<=w})[o];let all1=true,all2=true,one=true,excl=true;
   const val=[0,0,0,0,0];const rec=i=>{if(i===5){for(let x=0;x<4;x++)if(!ev(val[x],ops[x],val[x+1]))return;const t1=ev(val[I[0]],I[2],val[I[1]]),t2=ev(val[II[0]],II[2],val[II[1]]);if(!t1)all1=false;if(!t2)all2=false;if(!t1&&!t2)one=false;if(t1&&t2)excl=false;return}for(let v=0;v<6;v++){val[i]=v;rec(i+1)}};rec(0);
   const brute=all1&&all2?'Both I and II follow':all1?'Only I follows':all2?'Only II follows':one&&excl?'Either I or II follows':'Neither I nor II follows';
   if(brute!==ans)return NQ.ineq.gen();}
  const ALL=['Only I follows','Only II follows','Either I or II follows','Neither I nor II follows','Both I and II follow'];
  const codes={'>':'@','≥':'#','=':'$','<':'%','≤':'&'};
  const show=(a,o,b)=>coded?`${a} ${codes[o]} ${b}`:`${a} ${o} ${b}`;
  const stmt=L.map((x,i)=>i<4?show(x,ops[i],L[i+1]):'').filter(Boolean).join(', ');
  const legend=coded?`'P @ Q' means P > Q, 'P # Q' means P ≥ Q, 'P $ Q' means P = Q, 'P % Q' means P < Q, 'P & Q' means P ≤ Q.\n`:'';
  const q=`${legend}Statements: ${stmt}\nConclusions:
I. ${show(L[I[0]],I[2],L[I[1]])}
II. ${show(L[II[0]],II[2],L[II[1]])}`;
  const o=shuf([ans,...shuf(ALL.filter(x=>x!==ans)).slice(0,3)]);
  const rel2=(c)=>{const d=derive(c[0],c[1]);return `${L[c[0]]} ${d||'?'} ${L[c[1]]}`};
  const why=c=>{const d=derive(c[0],c[1]);return d===null?`the chain between ${L[c[0]]} and ${L[c[1]]} has signs pointing both ways, so nothing is certain`:`the chain gives ${rel2(c)}, so "${L[c[0]]} ${c[2]} ${L[c[1]]}" ${follows(d,c[2])?'is certain':'is not certain'}`};
  return {q,o,a:o.indexOf(ans),e:`${coded?'Decode first: '+L.map((x,i)=>i<4?`${x} ${ops[i]} ${L[i+1]}`:'').filter(Boolean).join(', ')+'. ':''}Chain: ${L.map((x,i)=>i<4?x+' '+ops[i]+' ':x).join('')}. I: ${why(I)}. II: ${why(II)}.${either?` Together, ${L[I[0]]} ${I[2]} ${L[I[1]]} or ${L[I[0]]} = ${L[I[1]]} must be true (the chain gives ${rel2(I)}), and only one can hold, so "Either I or II follows".`:''}`}});
T('rea','ds','Data sufficiency','Do not solve completely. Ask: does statement I alone fix ONE answer? Does II alone? Only if neither works, try them together. "Either" means each alone is enough.',()=>{
  const OPT=['Statement I alone is sufficient','Statement II alone is sufficient','Either statement alone is sufficient','Both statements together are needed','Both together are not sufficient'];
  const a=ri(2,9),b=ri(3,9),age=ri(15,40),gap=ri(2,9),top=ri(5,20),bot=ri(5,25),t=ri(8,20),Lm=t*ri(10,25),p=ri(2,9),c1=ri(3,12),c2=ri(3,9);
  const T_=[
    [`What is the value of x?\nI. ${a}x + ${b} = ${a*4+b}\nII. x² = 16`,0,`I gives x = 4. II gives x = 4 or x = −4, two answers. So I alone is sufficient.`],
    [`What is Ravi's age?\nI. Ravi is ${gap} years older than Sita.\nII. Sita is ${age} years old.`,3,`I alone relates the two ages but gives no number; II alone says nothing about Ravi. Together: ${age} + ${gap} = ${age+gap}.`],
    [`Is the integer n even?\nI. n² is even.\nII. 3n is even.`,2,`If n² is even, n must be even (odd × odd is odd). If 3n is even, n must be even (3 is odd). Each alone answers the question.`],
    [`How many students are in the row?\nI. Meera is ${ord(top)} from the left.\nII. Meera is ${ord(bot)} from the right.`,3,`One position alone says nothing about the total. Together: ${top} + ${bot} − 1 = ${top+bot-1}.`],
    [`What is the speed of the train?\nI. It crosses a pole in ${t} seconds.\nII. The train is ${Lm} m long.`,3,`Speed = length/time needs both: ${Lm}/${t} = ${fmt(Lm/t)} m/s.`],
    [`Is x greater than y?\nI. x − y = ${p}\nII. x + y = ${p*3}`,0,`I: x − y = ${p} > 0, so x > y: answered. II gives only the sum, which does not tell which is bigger.`],
    [`What is the two-digit number?\nI. The sum of its digits is 9.\nII. The product of its digits is 18.`,4,`Together the digits are 3 and 6, but the number could be 36 or 63. Even both statements are not enough.`],
    [`What is the value of x?\nI. x is a prime number.\nII. 24 < x < 30.`,3,`I alone: infinitely many primes. II alone: 25, 26, 27, 28 or 29. Together: only 29.`],
    [`What is the radius of the circle?\nI. Its area is 154 cm².\nII. Its circumference is 44 cm.`,2,`Area πr² = 154 gives r = 7. Circumference 2πr = 44 also gives r = 7. Each alone is enough.`],
    [`What is the cost of one pen?\nI. 3 pens and 2 pencils cost ₹${3*c1+2*c2}.\nII. 2 pens and 3 pencils cost ₹${2*c1+3*c2}.`,3,`Each statement is one equation in two unknowns. Together they solve: pen = ₹${c1}, pencil = ₹${c2}.`],
    [`Is the integer x divisible by 6?\nI. x is divisible by 3.\nII. x is divisible by 12.`,1,`I: 3 and 9 are both divisible by 3, but only one of them by 6, so not enough. II: every multiple of 12 is a multiple of 6.`],
    [`On which day of the week was Kiran born?\nI. Kiran was born after Monday but before Thursday.\nII. Kiran was not born on Wednesday.`,3,`I leaves Tuesday or Wednesday. II alone leaves six days. Together: Tuesday.`],
    [`What is the profit percentage on the bag?\nI. The cost price is ₹${c1*100}.\nII. The bag was sold for ₹${c1*100+c2*20}.`,3,`Profit % needs both CP and SP: (${c2*20}/${c1*100}) × 100 = ${fmt(c2*20/(c1*100)*100)}%.`],
    [`What is the area of the square?\nI. Its diagonal is ${a*2}√2 cm.\nII. Its perimeter is ${a*8} cm.`,2,`I: side = diagonal/√2 = ${a*2} cm. II: side = ${a*8}/4 = ${a*2} cm. Each alone gives area ${4*a*a} cm².`],
    [`How is Neha related to Arjun?\nI. Neha is the only daughter of Arjun's father.\nII. Arjun is the son of Neha's mother.`,0,`I: a daughter of Arjun's father is Arjun's sister, so I answers it. II: Arjun and Neha are siblings, but II does not say whether Neha is male or female (names are not proof in reasoning), so she could be his sister or brother.`],
  ];
  const [q,ai,e]=pick(T_),ans=OPT[ai],o=shuf([ans,...shuf(OPT.filter(x=>x!==ans)).slice(0,3)]);
  return {q:'Decide whether the data in the statements is sufficient to answer the question.\n'+q,o,a:o.indexOf(ans),e}});
T('rea','cube','Cubes (painted cube)','A painted n × n × n cube cut into 1 × 1 × 1 cubes: 3 faces painted = 8 (the corners), exactly 2 = 12(n − 2) (edges), exactly 1 = 6(n − 2)² (face centres), none = (n − 2)³ (the hidden core).',()=>{
  const n=ri(3,9),k=ri(0,4),m=n-2,v=[8,12*m,6*m*m,m**3,n**3];
  const Q_=['have exactly three faces painted','have exactly two faces painted','have exactly one face painted','have no face painted','are there in total'];
  const E_=[`Only the 8 corner cubes have 3 painted faces, whatever the size.`,`Edge cubes that are not corners: each of the 12 edges has ${n} − 2 = ${m}, so 12 × ${m} = ${12*m}.`,`Each of the 6 faces has a ${m} × ${m} centre: 6 × ${m*m} = ${6*m*m}.`,`The hidden core is (${n} − 2)³ = ${m}³ = ${m**3}.`,`${n} × ${n} × ${n} = ${n**3} small cubes.`];
  const ans=v[k];
  return mc(`A cube of side ${n} cm is painted on all faces and then cut into cubes of side 1 cm. How many small cubes ${Q_[k]}?`,ans,[...v.filter((x,i)=>i!==k),ans+n,ans+6],E_[k])});
T('rea','alpha','Alphabet positions','Remember EJOTY: E = 5, J = 10, O = 15, T = 20, Y = 25. The k-th letter from the right is the (27 − k)-th from the left. Opposite pairs add to 27 (A–Z, B–Y, …).',()=>{
  const k=ri(0,3);
  if(k===0){const p=ri(3,22),s=ri(2,12),dir=R()<0.5?1:-1,t=p+dir*s;if(t<1||t>26)return NQ.alpha.gen();
    return mc(`In the English alphabet, which letter is ${ord(s)} to the ${dir>0?'right':'left'} of the ${ord(p)} letter from the left?`,LET[t-1],[LET[(p-dir*s+26-1)%26],LET[(t)%26],LET[(t-2+26)%26],LET[(27-t)-1]],`The ${ord(p)} letter is ${LET[p-1]}. Moving ${s} to the ${dir>0?'right':'left'} gives position ${p} ${dir>0?'+':'−'} ${s} = ${t}: ${LET[t-1]}.`)}
  if(k===1){const r=ri(2,25),pos=27-r;
    return mc(`Which letter is ${ord(r)} from the right end of the English alphabet?`,LET[pos-1],[LET[r-1],LET[pos],LET[pos-2],LET[(26-pos)%26]],`k-th from the right = (27 − k)-th from the left = ${ord(27-r)} = ${LET[pos-1]}.`)}
  if(k===2){const p=ri(1,26),op=27-p;
    return mc(`If A is paired with Z, B with Y and so on, which letter is paired with ${LET[p-1]}?`,LET[op-1],[LET[(op)%26],LET[(op-2+26)%26],LET[(p)%26],LET[(26-p+13)%26]],`Opposite letters add to 27. ${LET[p-1]} = ${p}, so its partner is ${27-p}: ${LET[op-1]}.`)}
  const r=ri(5,20),s=ri(2,6),dir=R()<0.5?1:-1;const REV=[...LET].reverse(),idx=26-r,t=idx+dir*s;if(t<0||t>25)return NQ.alpha.gen();
  return mc(`If the English alphabet is written in reverse order (Z to A), which letter will be ${ord(s)} to the ${dir>0?'right':'left'} of the ${ord(r)} letter from the right?`,REV[t],[REV[idx-dir*s]||'A',LET[26-r-1+dir*s]||'B',REV[t+1]||'C',REV[t-1]||'D'],`Reversed: ${REV.join('')}. The ${ord(r)} from the right is ${REV[idx]} (position ${idx+1} from the left). Move ${s} to the ${dir>0?'right':'left'}: position ${t+1} = ${REV[t]}.`)});
T('rea','matrix','Missing number (grid)','Test one rule on the first two rows (sum, product, difference, square, or "first × second ± something"). The same rule must work for every row; then apply it to the last row.',()=>{
  const rules=[
    ['the third number is the sum of the first two',(a,b)=>a+b],['the third number is the product of the first two',(a,b)=>a*b],
    ['the third number is the difference of the first two',(a,b)=>Math.abs(a-b)],['third = (first + second) × 2',(a,b)=>(a+b)*2],
    ['third = first² + second',(a,b)=>a*a+b],['third = first × second + first',(a,b)=>a*b+a],['third = first² − second²',(a,b)=>a*a-b*b],
  ];
  let why,f,rows,fits;
  do{[why,f]=pick(rules);rows=[];
    for(let i=0;i<3;i++){let a,b;do{a=ri(2,12);b=ri(1,a)}while(rows.some(r=>r[0]===a&&r[1]===b));rows.push([a,b,f(a,b)])}
    fits=rules.filter(([,g])=>g(rows[0][0],rows[0][1])===rows[0][2]&&g(rows[1][0],rows[1][1])===rows[1][2]).map(([,g])=>g(rows[2][0],rows[2][1]));
  }while(new Set(fits).size>1);
  const ans=rows[2][2],alt=rules.map(r=>r[1](rows[2][0],rows[2][1])).filter(x=>x!==ans);
  const table=[['Col 1','Col 2','Col 3'],...rows.map((r,i)=>i<2?r.map(String):[String(r[0]),String(r[1]),'?'])];
  return Object.assign(mc(`Find the missing number in the grid.`,ans,[...alt,ans+1,ans-2],`Row 1: ${rows[0].join(', ')}. Row 2: ${rows[1].join(', ')}. Rule: ${why} (check: ${rows[0][2]} and ${rows[1][2]} fit). Row 3: ${rows[2][0]}, ${rows[2][1]} → ${ans}.`),{table})});
// ---------- advanced ----------
T('adv','logi','Logarithms & indices','log(ab) = log a + log b, log(a/b) = log a − log b, log(aⁿ) = n log a, logₐa = 1. aᵐ × aⁿ = aᵐ⁺ⁿ, (aᵐ)ⁿ = aᵐⁿ, a⁰ = 1.',()=>{
  const k=ri(0,3);
  if(k===0){const b=pick([2,3,4,5,6,7]),e=ri(2,b<=3?7:4),v=b**e;
    return mc(`What is the value of log base ${b} of ${v}?`,e,[v/b,e+1,e-1,b*e],`${b}^${e} = ${v}, so log base ${b} of ${v} is ${e}.`)}
  if(k===1){const b=pick([2,3,5]),e=ri(2,b===2?8:4);
    return {type:'num',q:`If log base ${b} of x = ${e}, what is x?`,num:b**e,e:`log base ${b} of x = ${e} means x = ${b}^${e} = ${b**e}.`}}
  if(k===2){const b=pick([2,3,5]),x=ri(2,6),m=ri(1,3),c=ri(0,3),pw=m*x-c;
    return mc(`If ${b}^(${m===1?'':m}x${c?' − '+c:''}) = ${b**pw}, find x.`,x,[pw,x+1,pw/m,x-1],`${b**pw} = ${b}^${pw}. Equate the powers: ${m===1?'':m}x${c?' − '+c:''} = ${pw} → x = ${x}.`)}
  const which=ri(0,2),L2=0.3010,L3=0.4771;
  const [txt,val,ex]=[[`log 8`,3*L2,`log 8 = log 2³ = 3 log 2 = 3 × 0.3010 = 0.9030.`],[`log 5`,1-L2,`log 5 = log(10/2) = log 10 − log 2 = 1 − 0.3010 = 0.6990.`],[`log 6`,L2+L3,`log 6 = log 2 + log 3 = 0.3010 + 0.4771 = 0.7781.`]][which];
  const f4=x=>x.toFixed(4);
  return {q:`Given log 2 = 0.3010 and log 3 = 0.4771 (base 10), find ${txt}.`,...(()=>{const opts=shuf([f4(val),f4(val+0.1),f4(val*2),f4(Math.abs(val-0.1761))]);return {o:opts,a:opts.indexOf(f4(val))}})(),e:ex}});
T('adv','hd','Heights & distances','tan θ = height ÷ distance. tan 30° = 1/√3, tan 45° = 1, tan 60° = √3 ≈ 1.732. When the angle goes from 30° to 60°, the distance shrinks by a factor of 3.',()=>{
  const k=ri(0,3),r3=x=>x===1?'√3':`${x}√3`;
  if(k===0){const d=pick([20,25,30,40,50,60,75]);
    return mc(`From a point ${d} m from the foot of a tower, the angle of elevation of its top is 45°. How tall is the tower?`,`${d} m`,[`${d*2} m`,`${r3(d)} m`,`${d/2} m`,`${d+10} m`],`tan 45° = 1 = height/${d}, so height = ${d} m.`)}
  if(k===1){const d=pick([10,15,20,25,30,40]);
    return mc(`The angle of elevation of the top of a tower from a point ${d} m from its foot is 60°. Find the height of the tower.`,`${r3(d)} m`,[`${d} m`,`${d*2} m`,`${d}/√3 m`,`${r3(d*2)} m`],`tan 60° = √3 = h/${d}, so h = ${r3(d)} m (≈ ${fmt(d*1.732)} m).`)}
  if(k===2){const h=pick([10,15,20,30,40,50]);
    return mc(`A pole ${h} m tall casts a shadow when the sun's elevation is 30°. How long is the shadow?`,`${r3(h)} m`,[`${h} m`,`${h}/√3 m`,`${h*2} m`,`${r3(h*2)} m`],`tan 30° = 1/√3 = ${h}/shadow, so shadow = ${h}√3 m (≈ ${fmt(h*1.732)} m).`)}
  const h=pick([30,60,90,120]);
  return mc(`From two points on the same side of a tower, the angles of elevation of its top are 30° and 60°. The tower is ${h} m tall. How far apart are the two points?`,`${r3(2*h/3)} m`,[`${r3(h/3)} m`,`${h} m`,`${r3(h)} m`,`${2*h/3} m`],`Distance at 60°: ${h}/√3 = ${r3(h/3)} m. Distance at 30°: ${h} × √3 = ${r3(h)} m. Gap = ${h}√3 − ${h}/√3 = ${r3(h)} − ${r3(h/3)} = ${r3(2*h/3)} m.`)});
