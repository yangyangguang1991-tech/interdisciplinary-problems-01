let words=0,rs=0,vchecks=0;
function test(W){
 const n=W.length,Q=2**n,weights=W.slice().reverse().map((v,j)=>v*2**j),S=weights.reduce((x,y)=>x+y,0);
 const z=Array(Q).fill(-1);let sums=[0];for(const v of weights)sums=sums.concat(sums.map(x=>x+v));
 for(const a of sums){if(z[a%Q]>=0)throw Error("not unique");z[a%Q]=a}
 const T=z.map((_,r)=>Math.max(...z.map((x,s)=>z[(s+r)%Q]-x)));
 const D=[0];let F=[0];for(const v of weights)F=F.concat(F.map(x=>x+v),F.map(x=>x+2*v));
 let best=Array(Q).fill(Infinity);for(const m of F)best[m%Q]=Math.min(best[m%Q],m);
 for(let r=0;r<Q;r++){
  if(T[r]!==S-best[(S-r)%Q])throw Error("old atom");
  if(n>=2&&(S-r)%4===2&&T[r]>S-2*Math.min(W[n-1],W[n-2]))throw Error("mod four");
  rs++;
 }
 for(let w=1;w<=2*Q+1;w+=2){
  const z2=Array(2*Q);
  for(let i=0;i<Q;i++){z2[2*i]=2*z[i];z2[(2*i+w)%(2*Q)]=2*z[i]+w}
  let actual=Infinity;
  for(let r=1;r<2*Q;r+=2)actual=Math.min(actual,Math.max(...z2.map((t,s)=>z2[(s+r)%(2*Q)]-t)));
  let pred=w+2*Math.min(...T.map((v,s)=>Math.max(v,T[(s+w)%Q]-w)));
  if(actual!==pred)throw Error("new atom");
  vchecks++;
 }
 words++;
 if(n<5)for(const v of [1,3,5,7])test([...W,v]);
}
for(let v of [3,5,7])test([v]);
console.log("words, residue thresholds, odd shifts",words,rs,vchecks);
