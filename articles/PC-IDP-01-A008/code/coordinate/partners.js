"use strict";
// Independent check. Encode a column permutation with two pairs of bits.
// Eliminate using a unit modulo three, keeping the original coordinate count.
function scan(four,sg,dump=true){
let n=four?6:7;
let ri=(x,y=0)=>(x+y+6)%3;
let arr=(k,F)=>Array.from({length:k},(_,i)=>F(i)), I=[0,1,2], A=F=>I.map(F), id=arr(n,i=>arr(n,k=>+(i==k))), [d0,d1,d2,dt]=id,d=id.slice(0,3),zero=id[0].map(x=>0);
let mul=(a,b)=>a.map(x=>x*b),sum=(...a)=>a.reduce((v,u)=>v.map((x,i)=>x+u[i]),zero),sub=(a,b)=>a.map((x,i)=>x-b[i]),nz=a=>a.some(Boolean),gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x),prim=a=>a.map(x=>x/(a.reduce(gcd,0)||1)),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),vp=(a,p)=>!a?100:a%p?0:1+vp(a/p,p),vecmod=(v,p)=>v.map(t=>(t%p+p)%p);
let ref=(rows,p)=>{
 let v=rows.filter(nz).map(prim),R=id.slice();
 while(v.length){
 let h=0,j=0,best=100;
 for(let l=0;l<v.length&&best;l++)for(let q=0;q<n&&best;q++){
  let w=vp(v[l][q],p);if(w<best){h=l;j=q;best=w}
 }
 let a=v[h],red=x=>sub(mul(x,a[j]),mul(a,x[j]));
 v=v.map(red).filter(nz).map(prim);
 R=R.map(red);
 if (!R.flat().every(Number.isSafeInteger) || !v.flat().every(Number.isSafeInteger)) throw Error('integer bound');
 let g=R.flat().reduce(gcd,0)||1;if(g>1)R=R.map(l=>l.map(x=>x/g));
 }
 return R
};
let rep=(a,R)=>a.reduce((s,x,j)=>x?sum(s,mul(R[j],x)):s,zero);
let valid=(v,y,p)=>{let vars=[],go=(l,x)=>{if(l==v.length)return true;
let a=v[l].slice();a.push(y[l]);for(let [idx,u]of vars){let k=a[idx];if(k)for(let m=0;m<a.length;m++)a[m]=(a[m]-k*u[m])%p}
let h=a.findIndex(x=>x%p);if(h<0)return go(l+1);if(h==n)return false;
let g=(a[h]%p+p)%p;vars.push([h,a.map(z=>z*g%p)]);return go(l+1)};return go(0)};
let count=[0,0,0,0,0,0], stats={},ex=[],keys=new Map();
let e=four?[1,1,sg]:[sg,1,1],dl=e.map(t=>mul(dt,t));if(four)dl[0]=id[4];let q=A(j=>id[four?5:4+j]);
for(let bits=0;bits<4096;bits++){
 let rows=[],Q=A(r=>A(j=>zero)),V=A(r=>A(j=>zero));
 for(let j of I){
 let y=mul(sub(d[ri(-j)],dl[0]),e[0]);if(!four)Q[0][j]=q[j];V[0][j]=q[j];
 for(let r of [1,2]){
  let op=(bits>>(2*(2*j+r-1)))&3, a=(op&1)?-1:1;
  Q[r][j]=V[r][j]=mul((op&2)?y:q[j],a)
  rows.push(sub(mul(sub(d[ri(r,-j)],dl[r]),e[r]),mul((op&2)?q[j]:y,a)));
 }
 }
 let line=A(k=>sum(...A(j=>Q[ri(k,2*j)][j]))),ar=A(i=>sum(...A(j=>Q[ri(i,j)][j]))),bc=A(j=>sum(...A(r=>Q[r][j]))),total=sum(...line)
 rows.push(sub(line[1],line[0]),sub(line[2],line[0]));
 count[0]++
 let R=ref(rows,3),F=u=>rep(u,R), D=d.map(F),L=dl.map(F),lambda=sum(...L),den=sum(...D),E=F(dt);
 if(rows.map(F).some(nz))throw Error("kernel");if(!nz(lambda)||!nz(sub(lambda,den))||!nz(den)||D.some(x=>!nz(x)))continue;
 count[1]++
 let m3=[...ar.slice(1).map(f=>F(sub(f,ar[0]))),...bc.slice(1).map(f=>F(sub(f,bc[0])))];
 if(!valid(m3,[2,1,2,1],3))continue;
 count[2]++
 count[3]++
 let rank=I.length-d.length+R[0].map((_,c)=>+R.some(v=>v[c])).reduce((x,y)=>x+y,0);
 let AR=ar.map(F),BC=bc.map(F),VV=V.map(u=>u.map(F));

 count[4]++;stats[rank]=(stats[rank]||0)+1;
 if(dump||ex.length<4){
 let cc=R[0].map((_,c)=>c).filter(c=>R.some(v=>v[c])),tr=v=>cc.map(c=>v[c]);let vals={bits,rank,rr:R.map(tr),d:D.map(tr),l:L.map(tr),a:AR.map(tr),b:BC.map(tr),v:VV.map(z=>z.map(tr))};ex.push(vals)
 }
}
return {four,sg,count,stats,ex}
}

// Visit individual labelled partners. Interpolate each minor from its values
// at four integer arguments. Revisit exceptional slopes from the root.
function test(chart,four,c){
const {rank:n,d,l,a,b,v,rr}=chart;
const vec=(f)=>Array.from({length:n},(_,j)=>f(j)), diff=(v,w)=>vec(j=>v[j]-w[j]), zero=vec(()=>0),sum=rows=>vec(j=>rows.reduce((s,r)=>s+r[j],0)),den=sum(d),num=sum(l),fixed=[...d,den,num,diff(den,num),rr[3]];
let P=[[],[],[]],M=[[],[],[]];
for(let i=0;i<3;i++)for(let j=0;j<3;j++){
 let r=(i+j)%3,k=(r-c*i+6)%3;
 for(let e of [1,-1]){
 const g=vec(t=>v[r][j][t]-e*(four&&r==0?rr[3]:l[r])[t]);fixed.push(g);
 for(let h of [1,-1]) (e==1?P:M)[k].push([vec(t=>a[i][t]+b[j][t]+3*(e*l[r][t]+h*g[t])),vec(t=>a[i][t]+3*e*d[i][t])]);
 }
}
if(fixed.some(row=>row.every(x=>!x))) throw Error("unexpected");
let ps=P.flat(),ms=M.flat(),eq=(a,b)=>[diff(a[0],b[0]),diff(a[1],b[1])];
const det=(rows,J)=>{
 let [i,j,k]=J,[r,s,t]=rows;
 let D=J.length==1?r[i]:J.length==2?r[i]*s[j]-r[j]*s[i]:r[i]*(s[j]*t[k]-s[k]*t[j])+r[j]*(s[k]*t[i]-s[i]*t[k])+r[k]*(s[i]*t[j]-s[j]*t[i]);if(!Number.isSafeInteger(D)||Math.abs(D)>1e12)throw Error('bound');return D;
}
const subsets=(h)=>h==n?[vec(i=>i)]:h==1?vec(i=>[i]):[[0,1],[0,2],[1,2]];
let evaluate=([u,v],x,y)=>vec(j=>y*u[j]-x*v[j]),gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let exceptional=new Set();
function nonzero(rows,x,y) {
 if(rows.length>n)return null;
 for(let j of subsets(rows.length)){
 if(y)return subsets(rows.length).some(cols=>det(rows.map(r=>evaluate(r,x,y)),cols)!=0)
 let [a,b,d,e]=[0,1,-1,2].map(t=>det(rows.map(r=>evaluate(r,t,1)),j));
 let z=(b+d)/2-a,h=(e-a-(b-d)-4*z)/6,u=(b-d)/2-h;
 let v=[a,u,z,h];if(v.some(x=>!Number.isSafeInteger(x)))throw Error("poly");
 if(v.some(Boolean))return v
 }
 return null
}
function collect(v){
 let div=n=>{let l=[];for(let j=1;j*j<=n;j++)if(!(n%j))l.push(j,n/j);return [...new Set(l)]}
 while(!v[0])v.shift();while(!v.at(-1))v.pop();if(v.length<2)return;
 let g=v.reduce(gcd,0);v=v.map(t=>t/g);
 for(let a of div(Math.abs(v[0])))for(let b of div(Math.abs(v.at(-1))))for(let u of [-a,a]){
 if(u==b||gcd(u,b)!=1||b%3==0||(u-c*b)%3)continue;
 if(v.reduce((s,a,i)=>s+BigInt(a)*BigInt(u)**BigInt(i)*BigInt(b)**BigInt(v.length-i-1),0n)==0n)exceptional.add([u,b].join(','))
 }
}
function solve(x,y){
 function rec(rows,i,used){
  if(!y)collect(nonzero(rows,x,y))
  if(rows.length==n||fixed.some(r=>!nonzero([...rows,[r,zero]],x,y)))return;
  while(i<18){
   let edges=[],found=false;
   for(let j=i-i%6;j<i-i%6+6;j++)if(!(used>>j&1)){
    let row=eq(ps[i],ms[j]);if(!nonzero([...rows,row],x,y)){found=true;used|=1<<j;break}
    edges.push([j,row])
   }
   if(found){i++;continue}
   for(let [j,row]of edges)rec([...rows,row],i+1,used|(1<<j));
   return
  }
  throw Error('possible '+[chart.bits,c,x,y]);
 }
 let r=[num,den];rec(nonzero([r],x,y)?[r]:[],0,0);
}
solve(null,null)
let key = [Number(four), chart.sign, chart.bits, c].join(',');
trace[key] = [...exceptional].sort();
if (audit) {
  if (!trace[key].every(s => audit[key].includes(s))) throw Error('missing slope');
  for (let pair of audit[key]) solve(...pair.split(',').map(Number));
}
for(let s of exceptional)solve(...s.split(',').map(Number))
return exceptional.size;
}

const trace = {}, audit=process.argv[2]?JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')):null;
for (let [four,sg,passed,count] of [[false,-1,48,434],[false,1,18,34],[true,-1,24,0],[true,1,6,6]]){
  let result=scan(four,sg),trials=0,charts=0;
  if(result.ex.length!==passed) throw Error('residue count');
  for(let chart of result.ex){
    if(!chart.rr[3].some(Boolean))continue;
    chart.sign=sg; charts++;
    for(let c=0;c<3;c++)trials+=test(chart,four,c);
  }
  if(trials!==count || charts!==(four&&sg<0?0:passed))throw Error('case count');
  console.log('four='+four+' sign='+sg+' residue='+passed+' charts='+charts+' trials='+trials)
}
console.log('PASS: 72 cases, 474 rational specializations, no compatible matching.');
if(audit){
  if(Object.keys(audit).sort().join('|')!==Object.keys(trace).sort().join('|'))throw Error('keys');
  console.log('Union cases verified:',Object.values(audit).flat().length);
}
if (process.argv.includes('--trace')) console.log(JSON.stringify(trace));
