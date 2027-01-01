// ---------- TCS NQT question generators: every call gives a fresh, worked question ----------
// A generator returns {q, o, a, e} (multiple choice) or {q, num, e, type:'num'} (type the answer). Optional: table.
function nqRng(seed){let t=seed>>>0;return()=>{t+=0x6D2B79F5;let r=Math.imul(t^t>>>15,1|t);r^=r+Math.imul(r^r>>>7,61|r);return((r^r>>>14)>>>0)/4294967296}}
const NQ={};
(function(){
const R=()=>Math.random();
const ri=(a,b)=>a+Math.floor(R()*(b-a+1)), pick=a=>a[Math.floor(R()*a.length)];
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a), lcm=(a,b)=>a/gcd(a,b)*b;
const fmt=x=>{if(typeof x==='string')return x;const r=Math.round(x*100)/100;return Number.isInteger(r)?String(r):r.toFixed(2).replace(/0$/,'')};
const fr=(n,d)=>{const g=gcd(n,d);n/=g;d/=g;return d===1?String(n):n+'/'+d};
const fact=n=>n<=1?1:n*fact(n-1), C=(n,k)=>k<0||k>n?0:Math.round(fact(n)/(fact(k)*fact(n-k)));
// four distinct options: the answer plus plausible mistakes, topped up with nearby values
function opts(ans,wrong,unit=''){
  const A=fmt(ans)+unit,set=[A];
  for(const w of wrong){const s=fmt(w)+unit;if(!set.includes(s)&&!(typeof w==='number'&&(w<0||!isFinite(w))))set.push(s);if(set.length===4)break}
  let k=1;while(set.length<4){const b=typeof ans==='number'?ans:parseFloat(ans)||10;for(const c of [b+k,b-k,b*(1+k/10),b+k*10]){const s=fmt(Math.round(c*100)/100)+unit;if(set.length<4&&!set.includes(s)&&c>0)set.push(s)}k++}
  const o=shuf(set);return {o,a:o.indexOf(A)};
}
const mc=(q,ans,wrong,e,unit='')=>Object.assign({q,e},opts(ans,wrong,unit));
const NAMES=['Ravi','Priya','Aman','Neha','Kiran','Sneha','Arjun','Pooja','Rahul','Meera','Vikram','Anita','Rohan','Divya','Sameer','Kavya'];
const T=(sec,key,name,tip,fn)=>{NQ[key]={sec,key,name,tip,gen:fn}};

// ===================== NUMERICAL ABILITY =====================
T('num','pct','Percentages','Successive change a% then b% = a + b + ab/100. A fall of x% needs a rise of 100x/(100 − x)% to get back.',()=>{
  const k=ri(0,2);
  if(k===0){const a=pick([10,20,25,30,40]),b=pick([10,20,25,30]),s=pick([1,-1]);const net=a+s*b+a*s*b/100;
    return mc(`The price of a phone is raised by ${a}% and then ${s>0?'raised':'reduced'} by ${b}%. What is the net percentage change?`,net,[a+s*b,a*s*b/100,net+a/10,-net],`Net = a + b + ab/100 with b = ${s*b}: ${a} + (${s*b}) + (${a}×${s*b})/100 = ${fmt(net)}%. ${net>=0?'Increase':'Decrease'}.`,'%')}
  if(k===1){const x=pick([20,25,50,10,40]),need=100*x/(100-x);
    return mc(`A salary is cut by ${x}%. By what percentage must the new salary be increased to restore the original?`,need,[x,x+5,100-x,need/2],`Rise needed = 100x/(100 − x) = 100×${x}/${100-x} = ${fmt(need)}%. The base is smaller after the cut, so the % must be bigger than ${x}%.`,'%')}
  const t=pick([200,400,500,800,1000,1200]),p=pick([15,20,25,35,45,60]),pass=pick([10,20,25,30,40]);const marks=t*p/100;
  return {type:'num',q:`A student needs ${p}% to pass. He scored ${marks-pass} marks and failed by ${pass} marks. What are the maximum marks?`,num:t,e:`Pass mark = ${marks-pass} + ${pass} = ${marks}. ${p}% of total = ${marks}, so total = ${marks}×100/${p} = ${t}.`}});
T('num','pl','Profit & loss','Profit % is on cost price. SP = CP × (100 + P%)/100. Marked price with discount d%: SP = MP × (100 − d)/100.',()=>{
  const k=ri(0,2);
  if(k===0){const cp=pick([400,500,600,800,1200,1500]),p=pick([10,12,15,20,25,30]),sp=cp*(100+p)/100;
    return mc(`A shopkeeper buys a cooler for ₹${cp} and sells it at a profit of ${p}%. What is the selling price?`,sp,[cp+p,cp*(100-p)/100,cp*p/100,sp+cp/10],`SP = CP × (100 + P)/100 = ${cp} × ${100+p}/100 = ₹${fmt(sp)}.`,'')}
  if(k===1){const mp=pick([1000,1200,1500,2000,2400]),d=pick([10,20,25]),cp=pick([0.6,0.7,0.75,0.8])*mp;const sp=mp*(100-d)/100,p=(sp-cp)/cp*100;
    if(sp<=cp)return NQ.pl.gen();
    return mc(`An article is marked at ₹${mp}. The shopkeeper gives a ${d}% discount and still earns a profit. If the cost price is ₹${cp}, what is the profit percentage?`,p,[d,(mp-cp)/cp*100,(sp-cp)/sp*100,p+5],`SP = ${mp} × ${100-d}/100 = ₹${fmt(sp)}. Profit = ${fmt(sp)} − ${cp} = ${fmt(sp-cp)}. Profit % = ${fmt(sp-cp)}/${cp} × 100 = ${fmt(p)}%.`,'%')}
  const x=pick([10,20,25]);const loss=x*x/100;
  return mc(`Two watches are sold at the same price, one at a ${x}% profit and the other at a ${x}% loss. What is the overall result?`,`${fmt(loss)}% loss`,[`${fmt(loss)}% profit`,'No profit, no loss',`${x}% loss`,`${fmt(loss*2)}% loss`],`Same SP with ±x% always gives a loss of x²/100 % = ${x}²/100 = ${fmt(loss)}%.`)});
T('num','si','Simple interest','SI = P × R × T / 100. Amount = P + SI. Money doubles in 100/R years.',()=>{
  const k=ri(0,1);
  if(k===0){const P=pick([2000,2500,4000,5000,6000,8000]),r=pick([4,5,6,8,10,12]),t=pick([2,3,4,5]);const si=P*r*t/100;
    return mc(`Find the simple interest on ₹${P} at ${r}% per annum for ${t} years.`,si,[P*r/100,si+P,P*r*t/10,si*2],`SI = P×R×T/100 = ${P}×${r}×${t}/100 = ₹${si}.`)}
  const r=pick([5,8,10,12.5,20]),y=100/r;
  return {type:'num',q:`In how many years will a sum of money double itself at ${r}% simple interest per annum?`,num:y,e:`Doubling means SI = P, so P×${r}×T/100 = P → T = 100/${r} = ${fmt(y)} years.`}});
T('num','ci','Compound interest','A = P(1 + r/100)ⁿ. For 2 years, CI − SI = P(r/100)².',()=>{
  const k=ri(0,1);
  if(k===0){const P=pick([1000,2000,5000,8000,10000]),r=pick([5,10,20]),n=pick([2,3]);const A=P*Math.pow(1+r/100,n),ci=A-P;
    return mc(`What is the compound interest on ₹${P} at ${r}% per annum for ${n} years, compounded annually?`,ci,[P*r*n/100,A,ci+P*r/100,ci-P*r/100/2],`A = ${P}(1 + ${r}/100)^${n} = ₹${fmt(A)}. CI = A − P = ₹${fmt(ci)}.`)}
  const r=pick([4,5,10,8]),P=pick([2500,5000,10000,20000]);const d=P*(r/100)**2;
  return mc(`The difference between compound and simple interest on ₹${P} for 2 years at ${r}% per annum is:`,d,[P*r/100,d*2,d/2,P*r*2/100],`For 2 years, CI − SI = P(r/100)² = ${P} × (${r}/100)² = ₹${fmt(d)}.`)});
T('num','ratio','Ratio & proportion','Split X in a:b → shares Xa/(a+b) and Xb/(a+b). Combine ratios a:b and b:c by making b equal.',()=>{
  const k=ri(0,1);
  if(k===0){const a=ri(1,5),b=ri(1,6),c=ri(1,5),unit=ri(20,90),tot=(a+b+c)*unit;
    if(new Set([a,b,c]).size<3)return NQ.ratio.gen();
    return mc(`₹${tot} is divided among A, B and C in the ratio ${a}:${b}:${c}. What is B's share?`,b*unit,[a*unit,c*unit,tot/3,(a+b)*unit],`Total parts = ${a+b+c}. One part = ${tot}/${a+b+c} = ${unit}. B = ${b} × ${unit} = ₹${b*unit}.`)}
  const a=ri(2,5),b=ri(2,6),b2=ri(2,5),c=ri(2,7);if(gcd(a,b)>1||gcd(b2,c)>1)return NQ.ratio.gen();
  const L=lcm(b,b2),A=a*L/b,B=L,Cc=c*L/b2,g=gcd(gcd(A,B),Cc);
  return mc(`If A:B = ${a}:${b} and B:C = ${b2}:${c}, find A:B:C.`,`${A/g}:${B/g}:${Cc/g}`,[`${a}:${b}:${c}`,`${a*b2}:${b*c}:${c}`,`${A/g}:${Cc/g}:${B/g}`,`${a}:${b2}:${c}`],`Make B the same: LCM(${b}, ${b2}) = ${L}. A:B = ${A}:${L}, B:C = ${L}:${Cc}. So A:B:C = ${A}:${L}:${Cc} = ${A/g}:${B/g}:${Cc/g}.`)});
T('num','age','Ages','Write the present ages as x and y; "n years ago" means subtract n from both. Ratios of ages → solve two linear equations.',()=>{
  const a=ri(2,5),b=ri(a+1,8);if(gcd(a,b)>1)return NQ.age.gen();
  const m=ri(3,7),n=ri(4,10),A=a*m,B=b*m;const A2=A+n,B2=B+n,g=gcd(A2,B2);
  const [N1,N2]=shuf(['Aarav','Bina','Chetan','Dia']).slice(0,2);
  return mc(`The present ages of ${N1} and ${N2} are in the ratio ${a}:${b}. After ${n} years, the ratio will be ${A2/g}:${B2/g}. What is ${N2}'s present age?`,B,[A,B+n,B2,A+n],`Let ages be ${a}x and ${b}x. (${a}x + ${n})/(${b}x + ${n}) = ${A2/g}/${B2/g} → x = ${m}. ${N2} = ${b}×${m} = ${B} years.`,' years')});
T('num','avg','Averages','Average = sum / count. When a new member joins, change in average × new count = (new value − old average).',()=>{
  const k=ri(0,1);
  if(k===0){const n=ri(10,30),avg=ri(20,60),inc=ri(1,3);const nw=avg+inc*(n+1);
    return mc(`The average age of ${n} students is ${avg} years. When the teacher's age is included, the average rises by ${inc}. What is the teacher's age?`,nw,[avg+inc,avg+inc*n,nw-inc,avg*2],`New total = ${n+1}×${avg+inc}; old total = ${n}×${avg}. Teacher = ${(n+1)*(avg+inc)} − ${n*avg} = ${nw}. Shortcut: ${avg} + ${inc}×${n+1}.`,' years')}
  const xs=Array.from({length:5},()=>ri(10,99));const s=xs.reduce((p,c)=>p+c,0);if(s%5)return NQ.avg.gen();
  return {type:'num',q:`Find the average of ${xs.join(', ')}.`,num:s/5,e:`Sum = ${s}, count = 5, average = ${s/5}.`}});
T('num','work','Time & work','Work rate = 1/days. Together: 1/a + 1/b. Time together = ab/(a + b).',()=>{
  const k=ri(0,1);
  if(k===0){const P=[];for(let x=4;x<=60;x++)for(let y=x+1;y<=90;y++)if((x*y)%(x+y)===0)P.push([x,y]);const [a,b]=shuf(pick(P));const t=a*b/(a+b);
    return mc(`A can finish a job in ${a} days and B in ${b} days. Working together, in how many days will they finish it?`,t,[(a+b)/2,a+b,Math.abs(a-b),t+1],`Rates: 1/${a} + 1/${b} = ${fr(a+b,a*b)}. Time = ${a}×${b}/(${a}+${b}) = ${fmt(t)} days.`,' days')}
  const P=[];for(let x=6;x<=60;x++)for(let y=3;y<x;y++)if((x*y)%(x-y)===0&&x*y/(x-y)<=120)P.push([x,y]);const [a,ab]=pick(P);const b=a*ab/(a-ab);
  return mc(`A and B together finish a work in ${ab} days. A alone takes ${a} days. How long will B alone take?`,b,[a-ab,a+ab,ab*2,b/2],`1/B = 1/${ab} − 1/${a} = ${fr(a-ab,a*ab)} → B = ${fmt(b)} days.`,' days')});
T('num','pipes','Pipes & cisterns','Filling pipes add (+1/t), leaks subtract (−1/t). Net rate × time = 1 tank.',()=>{
  let a,b,c,net,t;do{a=ri(4,30);b=ri(4,40);c=ri(6,60);net=1/a+1/b-1/c;t=1/net}while(a===b||net<=0||Math.abs(t*2-Math.round(t*2))>1e-9||t>60);
  return mc(`Pipes A and B fill a tank in ${a} and ${b} hours. Pipe C empties it in ${c} hours. If all three are opened together, how long will it take to fill the tank?`,t,[a*b/(a+b),1/(1/a+1/b+1/c),t+2,c],`Net rate = 1/${a} + 1/${b} − 1/${c} = ${fr(b*c+a*c-a*b,a*b*c)}. Time = ${fmt(t)} hours.`,' hours')});
T('num','tsd','Speed, time & distance','Average speed for equal distances = 2xy/(x + y), not (x + y)/2. km/h × 5/18 = m/s.',()=>{
  const k=ri(0,1);
  if(k===0){const P=[];for(let x=10;x<=90;x+=5)for(let y=x+5;y<=120;y+=5)if((2*x*y)%(x+y)===0)P.push([x,y]);const [x,y]=shuf(pick(P));const v=2*x*y/(x+y);
    return mc(`A car goes from city P to Q at ${x} km/h and returns at ${y} km/h. What is the average speed for the whole journey?`,v,[(x+y)/2,Math.max(x,y),v+5,x+y],`Equal distances: average = 2xy/(x + y) = 2×${x}×${y}/${x+y} = ${fmt(v)} km/h.`,' km/h')}
  const v=pick([36,54,72,90,108]),t=pick([5,10,15,20]);const d=v*5/18*t;
  return {type:'num',q:`A cyclist rides at ${v} km/h. How many metres does he cover in ${t} seconds?`,num:d,e:`${v} km/h = ${v}×5/18 = ${v*5/18} m/s. Distance = ${v*5/18}×${t} = ${d} m.`}});
T('num','train','Trains','Crossing a pole: distance = train length. Crossing a platform: length + platform. Opposite directions add speeds; same direction subtract.',()=>{
  const k=ri(0,2);
  if(k===0){const v=pick([36,54,72,90]),t=pick([8,10,12,15,20]);const L=v*5/18*t;
    return mc(`A train running at ${v} km/h crosses a pole in ${t} seconds. What is the length of the train?`,L,[v*t,L/2,L+50,v*t/3.6*2],`${v} km/h = ${v*5/18} m/s. Length = ${v*5/18} × ${t} = ${L} m.`,' m')}
  if(k===1){const v=pick([36,54,72]),L=pick([100,150,200,250]),P=pick([150,200,250,300,350]);const t=(L+P)/(v*5/18);
    if(!Number.isInteger(t))return NQ.train.gen();
    return mc(`A ${L} m long train at ${v} km/h crosses a ${P} m platform. How long does it take?`,t,[L/(v*5/18),P/(v*5/18),t+5,(L+P)/v],`Distance = ${L} + ${P} = ${L+P} m. Speed = ${v*5/18} m/s. Time = ${L+P}/${v*5/18} = ${t} s.`,' seconds')}
  const v1=pick([40,50,60]),v2=pick([20,30,40]),L1=pick([120,150,200]),L2=pick([100,130,150,200]);const t=(L1+L2)/((v1+v2)*5/18);
  if(Math.round(t*100)%100&&Math.round(t*100)%50)return NQ.train.gen();
  return mc(`Two trains ${L1} m and ${L2} m long run in opposite directions at ${v1} km/h and ${v2} km/h. How long do they take to cross each other?`,t,[(L1+L2)/((v1-v2||10)*5/18),(L1+L2)/(v1+v2),t*2,t+3],`Opposite directions: relative speed = ${v1}+${v2} = ${v1+v2} km/h = ${fmt((v1+v2)*5/18)} m/s. Distance = ${L1+L2} m. Time = ${fmt(t)} s.`,' seconds')});
T('num','boat','Boats & streams','Downstream = b + s, upstream = b − s. Boat speed = (down + up)/2, stream = (down − up)/2.',()=>{
  const b=ri(6,15),s=ri(1,5);if(s>=b)return NQ.boat.gen();const t=ri(2,5),d=(b+s)*t,u=b-s;const t2=d/u;
  const k=ri(0,1);
  if(k===0)return mc(`A boat goes ${d} km downstream in ${t} hours and ${u*t} km upstream in ${t} hours. Find the speed of the stream.`,s,[b,(b+s)/2,s*2,b-s],`Downstream speed = ${d}/${t} = ${b+s}; upstream = ${u*t}/${t} = ${u}. Stream = (${b+s} − ${u})/2 = ${s} km/h.`,' km/h');
  return mc(`A boat's speed in still water is ${b} km/h and the stream flows at ${s} km/h. How long does it take to go ${d} km downstream?`,t,[d/b,t2,d/s,t+1],`Downstream = ${b} + ${s} = ${b+s} km/h. Time = ${d}/${b+s} = ${t} hours.`,' hours')});
T('num','mix','Mixtures & alligation','Alligation: cheap : dear = (dear − mean) : (mean − cheap).',()=>{
  const a=pick([20,30,40,50]),b=a+pick([10,20,30,40]),m=ri(a+1,b-1);const x=b-m,y=m-a,g=gcd(x,y);
  return mc(`In what ratio must rice at ₹${a}/kg be mixed with rice at ₹${b}/kg to get a mixture worth ₹${m}/kg?`,`${x/g}:${y/g}`,[`${y/g}:${x/g}`,`${a}:${b}`,`${m-a}:${b-a}`,`1:1`],`Alligation: (dear − mean):(mean − cheap) = (${b} − ${m}):(${m} − ${a}) = ${x}:${y} = ${x/g}:${y/g} (cheap : dear).`)});
T('num','hcf','HCF & LCM','Things happening together again → LCM. Largest equal pieces / largest measure → HCF. HCF × LCM = product of two numbers.',()=>{
  const k=ri(0,1);
  if(k===0){const xs=shuf([4,6,8,9,10,12,15,16,18,20,24]).slice(0,3);const L=xs.reduce(lcm);if(L>360)return NQ.hcf.gen();
    return mc(`Three bells ring at intervals of ${xs.join(', ')} minutes. If they ring together at 9:00 AM, after how many minutes will they next ring together?`,L,[xs.reduce((p,c)=>p*c,1),xs.reduce((p,c)=>p+c,0),L/2,L*2],`They ring together after LCM(${xs.join(', ')}) = ${L} minutes.`,' min')}
  const h=pick([6,8,12,14,15,18]),p=ri(2,5),q=ri(2,7);if(gcd(p,q)>1||p===q)return NQ.hcf.gen();
  return mc(`What is the greatest length of rope that can measure ${h*p} m and ${h*q} m exactly?`,h,[h*p*q,gcd(p,q),h/2,h*2],`Greatest common measure = HCF(${h*p}, ${h*q}) = ${h} m.`,' m')});
T('num','numsys','Number system','Unit digit of aⁿ repeats in cycles of 4. Divisible by 9 ⇔ digit sum divisible by 9. Remainder of a big product = product of remainders.',()=>{
  const k=ri(0,2);
  if(k===0){const a=ri(2,9),n=ri(20,200);let u=1;for(let i=0;i<n;i++)u=u*a%10;
    return mc(`What is the unit digit of ${a}^${n}?`,u,[a%10,(u+2)%10,(u+5)%10,(a*n)%10],`Unit digits of powers of ${a} repeat every 4. ${n} mod 4 = ${n%4||4}, so the unit digit is that of ${a}^${n%4||4} = ${u}.`)}
  if(k===1){const a=ri(11,60),b=ri(11,60),c=ri(11,60),m=pick([7,9,11,13]);const r=a*b*c%m;
    return {type:'num',q:`Find the remainder when ${a} × ${b} × ${c} is divided by ${m}.`,num:r,e:`Use remainders: ${a} mod ${m} = ${a%m}, ${b} mod ${m} = ${b%m}, ${c} mod ${m} = ${c%m}. Product ${a%m}×${b%m}×${c%m} = ${(a%m)*(b%m)*(c%m)}, mod ${m} = ${r}.`}}
  const n=pick([36,48,60,72,84,90,96,100,120,144,180]);let f=0;for(let i=1;i<=n;i++)if(n%i===0)f++;
  return mc(`How many factors (divisors) does ${n} have?`,f,[f-2,f+2,f-1,f+1],`Factorise ${n} = ${(()=>{let x=n,p=2,s=[];while(x>1){let c=0;while(x%p===0){x/=p;c++}if(c)s.push(p+(c>1?'^'+c:''));p++}return s.join(' × ')})()}. Number of factors = product of (exponent + 1) = ${f}.`)});
T('num','mens','Mensuration','Rectangle lw, circle πr², cylinder πr²h, cone ⅓πr²h, sphere ⁴⁄₃πr³. Use π = 22/7 when radius is a multiple of 7.',()=>{
  const k=ri(0,2);
  if(k===0){const r=pick([7,14,21]),h=pick([10,12,20]);const v=22/7*r*r*h;
    return mc(`Find the volume of a cylinder with radius ${r} cm and height ${h} cm. (π = 22/7)`,v,[22/7*r*h,2*22/7*r*h,v/3,22/7*r*r],`V = πr²h = 22/7 × ${r}² × ${h} = ${fmt(v)} cm³.`,' cm³')}
  if(k===1){const l=ri(10,40),w=ri(5,20),p=pick([10,20,50]);
    return mc(`What is the cost of fencing a rectangular field ${l} m by ${w} m at ₹${p} per metre?`,2*(l+w)*p,[l*w*p,(l+w)*p,2*l*w,4*l*p],`Perimeter = 2(${l} + ${w}) = ${2*(l+w)} m. Cost = ${2*(l+w)} × ${p} = ₹${2*(l+w)*p}.`)}
  const r=pick([7,14,3.5]);const a=22/7*r*r;
  return {type:'num',q:`Find the area of a circle of radius ${r} cm (π = 22/7), in cm².`,num:a,e:`A = πr² = 22/7 × ${r}² = ${fmt(a)} cm².`}});
T('num','part','Partnership','Profit is shared in the ratio capital × time.',()=>{
  const a=pick([10000,20000,30000,40000]),b=pick([15000,25000,30000,50000]),ma=12,mb=pick([4,6,8,9]),P=ri(5,30)*1000;
  const x=a*ma,y=b*mb,g=gcd(x,y),sa=P*x/(x+y);if(!Number.isInteger(sa))return NQ.part.gen();
  return mc(`A invests ₹${a} for a full year; B joins after ${12-mb} months with ₹${b}. Out of a profit of ₹${P}, what is A's share?`,sa,[P*a/(a+b),P/2,P-sa,P*ma/(ma+mb)],`Ratio = ${a}×12 : ${b}×${mb} = ${x/g}:${y/g}. A's share = ${P} × ${x/g}/${(x+y)/g} = ₹${fmt(sa)}.`)});

// ===================== REASONING ABILITY =====================
T('rea','series','Number series','Check differences first, then ratios, then squares/cubes ± k, then two series interleaved.',()=>{
  const k=ri(0,5);let s,why;
  if(k===0){const a=ri(2,30),d=ri(3,15);s=[0,1,2,3,4,5].map(i=>a+d*i);why=`Each term increases by ${d}.`}
  else if(k===1){const a=ri(2,20),d=ri(1,5),e=ri(1,4);s=[a];let dd=d;for(let i=0;i<5;i++){s.push(s[i]+dd);dd+=e}why=`Differences are ${d}, ${d+e}, ${d+2*e}, … (increasing by ${e}).`}
  else if(k===2){const a=ri(1,5),m=ri(2,3),c=ri(-2,3);s=[a];for(let i=0;i<5;i++)s.push(s[i]*m+c);why=`Each term = previous × ${m} ${c>=0?'+':'−'} ${Math.abs(c)}.`}
  else if(k===3){const st=ri(1,6),c=ri(-3,3),p=pick([2,3]);s=[0,1,2,3,4,5].map(i=>(st+i)**p+c);why=`Terms are n${p===2?'²':'³'} ${c>=0?'+':'−'} ${Math.abs(c)} for n = ${st}, ${st+1}, …`}
  else if(k===4){const a=ri(1,9),b=ri(20,40),d1=ri(2,5),d2=ri(-4,-1);s=[a,b,a+d1,b+d2,a+2*d1,b+2*d2];why=`Two series alternate: ${a}, ${a+d1}, ${a+2*d1}, … (+${d1}) and ${b}, ${b+d2}, ${b+2*d2}, … (${d2}).`}
  else{const a=ri(1,4);s=[a];for(let i=1;i<6;i++)s.push(s[i-1]*(i+1));why=`Multiply by 2, 3, 4, 5, 6 in turn.`}
  const ans=s[5],shown=s.slice(0,5);
  return mc(`Find the next number: ${shown.join(', ')}, ?`,ans,[ans+1,ans-2,ans+s[1]-s[0],ans+3],`${why} Next = ${ans}.`)});
T('rea','lseries','Letter series','Convert letters to positions (A = 1 … Z = 26) and look for the jump pattern.',()=>{
  const st=ri(1,8),d=ri(1,4),e=ri(0,2);let p=[st],dd=d;for(let i=0;i<4;i++){p.push(p[i]+dd);dd+=e}
  if(p[4]>26)return NQ.lseries.gen();const L=n=>String.fromCharCode(64+n);
  return mc(`What comes next? ${p.slice(0,4).map(L).join(', ')}, ?`,L(p[4]),[L(p[4]-1),L(Math.min(26,p[4]+1)),L(Math.max(1,p[4]-2)),L(Math.min(26,p[4]+2))],`Positions: ${p.slice(0,4).join(', ')}. Jumps ${e?`grow by ${e} (${d}, ${d+e}, ${d+2*e}, …)`:`are +${d}`}. Next = ${p[4]} = ${L(p[4])}.`)});
T('rea','code','Coding–decoding','Write positions under each letter and compare: same shift (+k), reverse alphabet (A↔Z, 27 − n) or reversed word.',()=>{
  const words=['CAT','DOG','PEN','MILK','BOOK','TIME','LAMP','DESK','FISH','RAIN','GOLD','MANGO','TRAIN','PLANT'];
  const [w1,w2]=shuf(words).slice(0,2),k=ri(0,2);
  const shift=(w,s)=>[...w].map(c=>String.fromCharCode((c.charCodeAt(0)-65+s+26)%26+65)).join('');
  const rev=w=>[...w].map(c=>String.fromCharCode(155-c.charCodeAt(0))).join('');
  let f,how;
  if(k===0){const s=pick([1,2,3,-1,-2]);f=w=>shift(w,s);how=`each letter moves ${s>0?'+':''}${s} in the alphabet`}
  else if(k===1){f=rev;how='each letter is replaced by its opposite (A↔Z, B↔Y: 27 − position)'}
  else{const s=pick([1,2]);f=w=>shift([...w].reverse().join(''),s);how=`the word is reversed and each letter moves +${s}`}
  const ans=f(w2);
  return mc(`In a certain code, ${w1} is written as ${f(w1)}. How is ${w2} written in that code?`,ans,[shift(w2,1),shift(w2,-1),[...ans].reverse().join(''),rev(w2)===ans?shift(w2,2):rev(w2)],`Compare ${w1} → ${f(w1)}: ${how}. So ${w2} → ${ans}.`)});
T('rea','dir','Direction sense','Draw it! Track (x, y): North +y, East +x. Distance = √(x² + y²). Turning right from North faces East.',()=>{
  const [a,b,c]=pick([[3,4,5],[6,8,10],[5,12,13],[8,6,10],[9,12,15]]);const extra=ri(2,9);
  const n=pick(NAMES);
  const q=`${n} walks ${b+extra} m North, turns right and walks ${a} m, then turns right again and walks ${extra} m. How far is ${n} from the starting point, and in which direction?`;
  return mc(q,`${c} m, North-East`,[`${c} m, North-West`,`${a+b} m, North-East`,`${b+extra} m, North`,`${c+extra} m, East`],`Net: North ${b+extra} − ${extra} = ${b}, East ${a}. Distance = √(${a}² + ${b}²) = ${c} m; the end point is up and to the right: North-East.`)});
T('rea','blood','Blood relations','Draw a family tree; translate phrases step by step ("my father\'s only son" = me).',()=>{
  const [m,f]=[pick(['Ravi','Aman','Rohan','Arjun','Vikram']),pick(['Priya','Neha','Sneha','Meera','Anita'])];
  const bank=[
    [`Pointing to a photo, ${m} says, "He is the son of my grandfather's only son." How is the boy related to ${m}?`,'Brother',['Cousin','Son','Nephew'],`My grandfather's only son = my father. His son (not me) = my brother.`],
    [`Pointing to a woman, ${m} says, "Her mother is the only daughter of my mother." How is ${m} related to the woman?`,'Maternal uncle',['Father','Brother','Grandfather'],`The only daughter of ${m}'s mother is ${m}'s sister. The woman is that sister's daughter, so ${m} is her maternal uncle (mama).`],
    [`${f} is the sister of ${m}. ${m} is the son of Kamal. Kamal is the only son of Hari. How is ${f} related to Hari?`,'Granddaughter',['Daughter','Niece','Sister'],`Kamal is Hari's son; ${m} and ${f} are Kamal's children, so ${f} is Hari's granddaughter.`],
    [`Introducing a man, ${f} says, "His wife is the only daughter of my father." How is the man related to ${f}?`,'Husband',['Brother','Father-in-law','Brother-in-law'],`The only daughter of ${f}'s father is ${f} herself. So the man's wife is ${f}: he is her husband.`],
    [`A is the brother of B. B is the daughter of C. D is the father of A. How is C related to D?`,'Wife',['Sister','Daughter','Mother'],`A and B are siblings with father D; B is C's daughter, so C is their mother: D's wife.`],
    [`Pointing to a girl, ${m} says, "She is the daughter of the only child of my father." How is the girl related to ${m}?`,'Daughter',['Sister','Niece','Cousin'],`The only child of ${m}'s father is ${m} himself. So the girl is ${m}'s daughter.`],
    [`P is the mother of Q. Q is the sister of R. R is the son of S. How is S related to P?`,'Husband',['Son','Brother','Father'],`Q and R are siblings; P is their mother and S their father, so S is P's husband.`],
  ];
  const [q,ans,w,e]=pick(bank);return mc(q,ans,w,e)});
T('rea','rank','Ranking & order','Total in a row = (position from left) + (position from right) − 1.',()=>{
  const n=pick(NAMES),L=ri(5,25),Rr=ri(5,25),k=ri(0,1);
  if(k===0)return {type:'num',q:`In a row of students, ${n} is ${L}th from the left and ${Rr}th from the right. How many students are in the row?`,num:L+Rr-1,e:`Total = ${L} + ${Rr} − 1 = ${L+Rr-1} (${n} is counted twice).`};
  const tot=L+Rr+ri(3,10);return {type:'num',q:`There are ${tot} people in a queue. ${n} is ${L}th from the front. What is ${n}'s position from the back?`,num:tot-L+1,e:`Position from back = total − front position + 1 = ${tot} − ${L} + 1 = ${tot-L+1}.`}});
T('rea','seat','Seating arrangement (linear)','List all positions as blanks, place the most definite clue first (ends, middle), then try the remaining cases.',()=>{
  const n=5,people=shuf(['A','B','C','D','E','F','G']).slice(0,n),arr=shuf(people);
  const perms=(a)=>a.length<=1?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p]));
  const all=perms(people),pos=(p,x)=>p.indexOf(x);
  const clueTypes=[
    ()=>{const x=pick(people);const i=pos(arr,x);if(i===0||i===n-1)return [`${x} sits at one of the ends.`,p=>{const j=pos(p,x);return j===0||j===n-1}];if(i===2)return [`${x} sits exactly in the middle.`,p=>pos(p,x)===2];return null},
    ()=>{const i=ri(0,n-2),x=arr[i],y=arr[i+1];return [`${x} sits immediately to the left of ${y}.`,p=>pos(p,y)-pos(p,x)===1]},
    ()=>{const i=ri(0,n-3),x=arr[i],y=arr[i+2];return [`${y} sits second to the right of ${x}.`,p=>pos(p,y)-pos(p,x)===2]},
    ()=>{const [x,y]=shuf(people);const d=Math.abs(pos(arr,x)-pos(arr,y));if(d===1)return null;return [`${x} and ${y} do not sit next to each other.`,p=>Math.abs(pos(p,x)-pos(p,y))!==1]},
    ()=>{const [x,y]=shuf(people);const d=Math.abs(pos(arr,x)-pos(arr,y));if(d!==2)return null;return [`Exactly one person sits between ${x} and ${y}.`,p=>Math.abs(pos(p,x)-pos(p,y))===2]},
  ];
  let clues=[],cand=all;
  for(let guard=0;cand.length>1&&guard<200;guard++){const c=pick(clueTypes)();if(!c)continue;const nc=cand.filter(c[1]);if(nc.length<cand.length&&nc.length>=1){clues.push(c[0]);cand=nc}}
  if(cand.length!==1||clues.length>6)return NQ.seat.gen();
  const k=ri(0,2);let q,ans;
  if(k===1&&clues.some(c=>c.includes('middle')))return NQ.seat.gen();
  if(k===0){q='Who sits at the extreme left?';ans=arr[0]}else if(k===1){q='Who sits in the middle?';ans=arr[2]}else{const i=ri(0,n-3);q=`Who sits second to the right of ${arr[i]}?`;ans=arr[i+2];if(clues.includes(`${ans} sits second to the right of ${arr[i]}.`))return NQ.seat.gen()}
  return mc(`${n} friends ${people.slice().sort().join(', ')} sit in a row facing North (their left is your left).\n${clues.map((c,i)=>(i+1)+'. '+c).join('\n')}\n${q}`,ans,shuf(people.filter(x=>x!==ans)),`The only arrangement that fits every clue (left → right): ${arr.join(' ')}. Answer: ${ans}.`)});
T('rea','odd','Odd one out','Test simple properties: prime, square, cube, even/odd, divisible by 3, 7, 11.',()=>{
  const k=ri(0,2);let xs,odd,why;
  if(k===0){const pr=[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71];xs=shuf(pr).slice(0,3);odd=pick([21,27,33,39,49,51,57,63,77,91]);why='all others are prime'}
  else if(k===1){const sq=[16,25,36,49,64,81,100,121,144];xs=shuf(sq).slice(0,3);odd=pick([18,24,48,50,72,90,98]);why='all others are perfect squares'}
  else{const m=pick([7,11,13]);xs=shuf([2,3,4,5,6,7,8,9].map(i=>i*m)).slice(0,3);do{odd=ri(20,99)}while(odd%m===0);why=`all others are multiples of ${m}`}
  return mc(`Find the odd one out: ${shuf([...xs,odd]).join(', ')}`,odd,xs,`${odd} is the odd one: ${why}.`)});
T('rea','sym','Symbol substitution','Replace the symbols first, write the real expression, then apply BODMAS.',()=>{
  const ops=['+','−','×','÷'];let map;do{map=shuf(ops)}while(map.some((x,i)=>x===ops[i]));const M={};ops.forEach((o,i)=>M[o]=map[i]);
  for(let tries=0;tries<50;tries++){
    const nums=[ri(2,20),ri(2,12),ri(2,20),ri(2,10),ri(2,9)],sy=[pick(ops),pick(ops),pick(ops),pick(ops)];
    const real=sy.map(s=>M[s]);const js=nums.map((x,i)=>i<4?x+' '+({'+':'+','−':'-','×':'*','÷':'/'}[real[i]]):x).join(' ');
    let v;try{v=Function('return '+js)()}catch(e){continue}
    if(!Number.isInteger(v)||Math.abs(v)>500)continue;
    const ok=js.match(/(\d+) \/ (\d+)/g);if(ok&&!ok.every(t=>{const [a,b]=t.split(' / ').map(Number);return a%b===0}))continue;
    const q=`If ${ops.map(o=>`'${o}' means '${M[o]}'`).join(', ')}, then what is ${nums.map((x,i)=>i<4?x+' '+sy[i]:x).join(' ')}?`;
    return mc(q,v,[v+ri(1,9),v-ri(1,9),Function('return '+nums.map((x,i)=>i<4?x+' '+({'+':'+','−':'-','×':'*','÷':'/'}[sy[i]]):x).join(' '))(),v*2],`Replace symbols: ${nums.map((x,i)=>i<4?x+' '+real[i]:x).join(' ')}. With BODMAS this equals ${v}.`)}
  return NQ.sym.gen()});
T('rea','syl','Syllogisms','Draw Venn circles. "All A are B" = A inside B. A conclusion follows only if it is true in EVERY possible diagram.',()=>{
  const bank=[
    ['All cats are animals. All animals are living beings.',['I. All cats are living beings.','II. All living beings are cats.'],'Only I follows','A circle inside a circle inside a circle: cats ⊂ animals ⊂ living beings. II reverses the direction, which is not guaranteed.'],
    ['Some pens are books. All books are tables.',['I. Some pens are tables.','II. All tables are pens.'],'Only I follows','The pens that are books are also tables, so "some pens are tables" must be true. Nothing forces all tables to be pens.'],
    ['No fruit is a vegetable. All apples are fruits.',['I. No apple is a vegetable.','II. Some vegetables are apples.'],'Only I follows','Apples sit inside fruits, and fruits never overlap vegetables, so apples never do either. II contradicts I.'],
    ['All roses are flowers. Some flowers are red.',['I. Some roses are red.','II. All red things are flowers.'],'Neither I nor II follows','The red flowers may be outside the roses circle, so I is only possible, not certain. II is not given.'],
    ['Some boys are players. Some players are singers.',['I. Some boys are singers.','II. No boy is a singer.'],'Either I or II follows','Neither is certain, but together they cover every case (some boys are singers, or none are): a complementary pair, so "either I or II".'],
    ['All doctors are educated. No educated person is lazy.',['I. No doctor is lazy.','II. Some lazy people are doctors.'],'Only I follows','Doctors ⊂ educated, and educated never meets lazy, so no doctor is lazy. II contradicts that.'],
    ['All phones are gadgets. All gadgets are machines.',['I. Some machines are phones.','II. All phones are machines.'],'Both I and II follow','phones ⊂ gadgets ⊂ machines, so all phones are machines (II) and therefore some machines are phones (I).'],
    ['No teacher is a student. Some students are athletes.',['I. Some athletes are not teachers.','II. All athletes are students.'],'Only I follows','The athletes who are students cannot be teachers, so some athletes are not teachers. II is not given.'],
  ];
  const [st,cs,ans,e]=pick(bank);
  return mc(`Statements: ${st}\nConclusions:\n${cs.join('\n')}`,ans,['Only I follows','Only II follows','Neither I nor II follows','Both I and II follow','Either I or II follows'].filter(x=>x!==ans).slice(0,3),e)});

// ===================== ADVANCED QUANT & REASONING =====================
T('adv','perm','Permutations (words)','Arrangements of n letters with repeats = n!/(p!·q!…). "Vowels together": treat them as one block, then arrange inside the block.',()=>{
  const words=['LEADER','BANANA','APPLE','SUCCESS','LETTER','ORANGE','MANGO','PEPPER','COFFEE','CANADA','TOFFEE','BALLOON','INDIA','MOTHER','ENGINE','SCHOOL','PUZZLE','BOTTLE','STREET','KERALA','MUMBAI','RIBBON','SEASON','TEACHER','CIRCLE','GARDEN'];
  const w=pick(words),cnt={};[...w].forEach(c=>cnt[c]=(cnt[c]||0)+1);
  const den=Object.values(cnt).reduce((p,c)=>p*fact(c),1),ans=fact(w.length)/den;
  return mc(`In how many different ways can the letters of the word "${w}" be arranged?`,ans,[fact(w.length),ans*2,ans/2,fact(w.length-1)],`${w.length} letters with repeats ${Object.entries(cnt).filter(([k,v])=>v>1).map(([k,v])=>k+'×'+v).join(', ')||'none'}: ${w.length}!/${Object.values(cnt).filter(v=>v>1).map(v=>v+'!').join('·')||'1'} = ${ans}.`)});
T('adv','comb','Combinations (committees)','"At least one" = total − none. Choose from groups separately and multiply.',()=>{
  const m=ri(4,7),w=ri(3,6),k=ri(3,4);const k2=ri(0,1);
  if(k2===0){const ans=C(m+w,k)-C(m,k);return mc(`From ${m} men and ${w} women, a committee of ${k} is formed. In how many ways can it include at least one woman?`,ans,[C(m+w,k),C(w,1)*C(m+w-1,k-1),C(m,k),ans+C(m,k)],`At least one woman = all committees − all-men committees = C(${m+w},${k}) − C(${m},${k}) = ${C(m+w,k)} − ${C(m,k)} = ${ans}.`)}
  const a=ri(2,k-1),ans=C(m,a)*C(w,k-a);
  return mc(`From ${m} men and ${w} women, how many committees of ${k} have exactly ${a} men?`,ans,[C(m+w,k),C(m,a)+C(w,k-a),C(m,a),ans*2],`Choose ${a} of ${m} men and ${k-a} of ${w} women: C(${m},${a}) × C(${w},${k-a}) = ${C(m,a)} × ${C(w,k-a)} = ${ans}.`)});
T('adv','prob','Probability','P = favourable / total. Without replacement: multiply fractions with shrinking totals, or use combinations.',()=>{
  const k=ri(0,2);
  if(k===0){const s=ri(4,10);let f=0;for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)if(a+b===s)f++;
    return mc(`Two dice are thrown. What is the probability that the sum is ${s}?`,fr(f,36),[fr(f+1,36),fr(1,6),fr(f,6),fr(Math.max(1,f-1),36)],`There are 36 equally likely outcomes; ${f} give a sum of ${s}. P = ${f}/36 = ${fr(f,36)}.`)}
  if(k===1){const r=ri(3,6),b=ri(2,6),n=r+b;const num=C(r,2),den=C(n,2);
    return mc(`A bag has ${r} red and ${b} blue balls. Two balls are drawn at random without replacement. What is the probability that both are red?`,fr(num,den),[fr(r*r,n*n),fr(r,n),fr(r*(r-1),n*n),fr(C(b,2),den)],`Both red: C(${r},2)/C(${n},2) = ${num}/${den} = ${fr(num,den)}.`)}
  const [d,f,expl]=pick([['a king',4,'4 kings'],['a red card',26,'26 red cards'],['a face card',12,'12 face cards (J, Q, K)'],['a red king',2,'2 red kings'],['a spade or an ace',16,'13 spades + 3 other aces']]);
  return mc(`A card is drawn from a well-shuffled deck of 52. What is the probability that it is ${d}?`,fr(f,52),[fr(f+1,52),fr(f,26),fr(1,13)===fr(f,52)?fr(1,4):fr(1,13),fr(f-1||3,52)],`There are ${expl} out of 52. P = ${f}/52 = ${fr(f,52)}.`)});
T('adv','clock','Clocks','Angle between hands at h:m = |30h − 5.5m| (take 360 − angle if over 180).',()=>{
  const h=ri(1,12),m=pick([0,10,15,20,25,30,40,45,50]);let a=Math.abs(30*(h%12)-5.5*m);if(a>180)a=360-a;
  return mc(`What is the angle between the hour and minute hands at ${h}:${String(m).padStart(2,'0')}?`,a,[Math.abs(30*h-6*m)%360,a+30,a+5.5,360-a],`Angle = |30×${h%12} − 5.5×${m}| = ${fmt(Math.abs(30*(h%12)-5.5*m))}°${Math.abs(30*(h%12)-5.5*m)>180?`; over 180°, so 360 − that = ${fmt(a)}°`:''}.`,'°')});
T('adv','cal','Calendars','Count days from a known date and take mod 7. 1 January 2001 was a Monday. Leap year: divisible by 4, but century years only if divisible by 400.',()=>{
  const y=ri(1950,2030),mo=ri(0,11),d=ri(1,28);const dt=Date.UTC(y,mo,d),base=Date.UTC(2001,0,1);const diff=Math.round((dt-base)/864e5);
  const days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],ans=days[((diff%7)+7)%7];
  const M=['January','February','March','April','May','June','July','August','September','October','November','December'];
  return mc(`What day of the week was ${d} ${M[mo]} ${y}?`,ans,shuf(days.filter(x=>x!==ans)),`From Monday 1 January 2001 to this date is ${diff} days; ${diff} mod 7 = ${((diff%7)+7)%7}. Monday + ${((diff%7)+7)%7} = ${ans}.`)});
T('adv','zeros','Trailing zeros','Trailing zeros of n! = ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + …',()=>{
  const n=ri(30,500);let z=0,p=5,parts=[];while(p<=n){parts.push(Math.floor(n/p));z+=Math.floor(n/p);p*=5}
  return mc(`How many zeros are at the end of ${n}! (n factorial)?`,z,[Math.floor(n/5),Math.floor(n/10),z+1,z-1],`Count factors of 5: ${parts.map((x,i)=>`⌊${n}/${5**(i+1)}⌋ = ${x}`).join(', ')}. Total = ${z}.`)});
T('adv','mixr','Mixture replacement','After removing y litres from x litres and refilling with water k times: pure left = x(1 − y/x)ᵏ.',()=>{
  const x=pick([40,50,80,100]),y=pick([4,5,8,10,20]),k=pick([2,3]);if(y>=x)return NQ.mixr.gen();const left=x*Math.pow(1-y/x,k);
  return mc(`A container has ${x} litres of milk. ${y} litres are taken out and replaced with water. This is done ${k} times in all. How much milk is left?`,left,[x-y*k,x*(1-y*k/x),left+y,x*Math.pow(1-y/x,k-1)],`Milk left = ${x}(1 − ${y}/${x})^${k} = ${x} × ${fmt(1-y/x)}^${k} = ${fmt(left)} litres.`,' L')});
T('adv','dir2','Advanced: circular seating','Fix one person, then place the others. Facing the centre, a person\'s left is the next seat clockwise.',()=>{
  const n=6,ppl=shuf(['P','Q','R','S','T','U','V']).slice(0,n),arr=shuf(ppl);
  const perms=(a)=>a.length<=1?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p]));
  const rest=ppl.filter(x=>x!==arr[0]);const all=perms(rest).map(p=>[arr[0],...p]);
  const pos=(p,x)=>p.indexOf(x),cw=(p,x,k)=>p[(pos(p,x)+k+n)%n];
  const types=[
    ()=>{const x=pick(arr);return [`${cw(arr,x,1)} sits immediately to the left of ${x}.`,p=>cw(p,x,1)===cw(arr,x,1)]},
    ()=>{const x=pick(arr);return [`${cw(arr,x,-1)} sits immediately to the right of ${x}.`,p=>cw(p,x,-1)===cw(arr,x,-1)]},
    ()=>{const x=pick(arr);return [`${cw(arr,x,3)} sits opposite ${x}.`,p=>cw(p,x,3)===cw(arr,x,3)]},
    ()=>{const x=pick(arr);return [`${cw(arr,x,2)} sits second to the left of ${x}.`,p=>cw(p,x,2)===cw(arr,x,2)]},
    ()=>{const [x,y]=shuf(arr);const adj=Math.abs(pos(arr,x)-pos(arr,y));if(adj===1||adj===n-1)return null;return [`${x} is not a neighbour of ${y}.`,p=>{const d=Math.abs(pos(p,x)-pos(p,y));return d!==1&&d!==n-1}]},
  ];
  let clues=[],cand=all;
  for(let g=0;cand.length>1&&g<300;g++){const c=pick(types)();if(!c)continue;const nc=cand.filter(c[1]);if(nc.length<cand.length&&nc.length>=1){clues.push(c[0]);cand=nc}}
  if(cand.length!==1||clues.length>6)return NQ.dir2.gen();
  const x=pick(arr),k=ri(0,1),ans=k?cw(arr,x,3):cw(arr,x,-2);
  if(k&&clues.some(c=>c.includes('opposite')&&c.includes(x)&&c.includes(ans)))return NQ.dir2.gen();
  return mc(`Six people ${ppl.slice().sort().join(', ')} sit around a circular table facing the centre.\n${clues.map((c,i)=>(i+1)+'. '+c).join('\n')}\nWho sits ${k?'opposite':'second to the right of'} ${x}?`,ans,shuf(ppl.filter(z=>z!==ans&&z!==x)),`Going clockwise from ${arr[0]}: ${arr.join(' → ')} (back to ${arr[0]}). Facing the centre, left = clockwise. ${k?'Opposite':'Second to the right'} of ${x} is ${ans}.`)});
T('adv','di','Data interpretation','Percentage change = (new − old)/old × 100. Read the table carefully before calculating.',()=>{
  const yrs=[2021,2022,2023,2024],items=['Laptops','Phones','Tablets'];
  const data=items.map(()=>yrs.map(()=>ri(4,20)*10));
  const k=ri(0,1),it=ri(0,2);
  const table=[['Year',...items],...yrs.map((y,j)=>[String(y),...items.map((_,i)=>String(data[i][j]))])];
  if(k===0){const j=ri(1,3),a=data[it][j-1],b=data[it][j],ch=(b-a)/a*100;
    return Object.assign(mc(`Sales (units) of a shop are shown in the table. What is the percentage change in ${items[it]} sales from ${yrs[j-1]} to ${yrs[j]}?`,ch,[(b-a)/b*100,b-a,ch+10,-ch],`(${b} − ${a})/${a} × 100 = ${fmt(ch)}%.`,'%'),{table})}
  const s=data[it].reduce((p,c)=>p+c,0);
  return Object.assign({type:'num',q:`Sales (units) of a shop are shown in the table. What is the average yearly sale of ${items[it]} over the four years?`,num:s/4,e:`Sum = ${data[it].join(' + ')} = ${s}. Average = ${s}/4 = ${fmt(s/4)}.`},{table})});
})();
function nqGen(key,seed){const R0=Math.random;if(seed!=null){const r=nqRng(seed);Math.random=r}try{const q=NQ[key].gen();q.topic=key;return q}finally{Math.random=R0}}
