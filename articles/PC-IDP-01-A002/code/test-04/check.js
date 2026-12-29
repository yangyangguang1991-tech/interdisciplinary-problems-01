let rows=[];
for(const moduli of [[4],[8],[4,2],[6,2],[8,2],[4,4]]){
 const N=moduli.reduce((a,b)=>a*b,1),arr=Array.from({length:N},(_,i)=>i);
 function op(x,y,sgn){let o=0,w=1;for(const m of moduli){o+=w*((m+x%m+sgn*(y%m))%m);x=Math.floor(x/m);y=Math.floor(y/m);w*=m}return o}
 const plus=(x,y)=>op(x,y,1),minus=(x,y)=>op(x,y,-1);
 let tested=0,smallLoop=0;
 for(const g of arr){
  let J=[0],a=g;while(a){J.push(a);a=plus(a,g)}
  const cls=arr.map(x=>Math.min(...J.map(y=>plus(x,y))));
  let Q=[...new Set(cls)],q=Q.length;if(q%2)continue;
  for(const d of Q.filter(x=>x!==0&&cls[plus(x,x)]===0)){
   const ix=x=>Q.indexOf(cls[x]), pairs=[];
   for(let i=0;i<q;i++){let j=ix(plus(Q[i],d));if(i<j)pairs.push([i,j])}
   const trans=[];
   for(let a=0;a<2**pairs.length;a++){
    const b=Array(q).fill(0);pairs.forEach((p,i)=>b[p[a>>i&1]]=1);let miss=0;
    for(const s of arr)if(!arr.some(x=>{let y=minus(s,x);return x!==y&&b[ix(x)]&&b[ix(y)]}))miss|=1<<s;
    trans.push(miss);
   }
   for(const s of arr)for(const t of arr.filter(x=>x>=s)){
    const S=s===t?[s]:[s,t],edges=Array.from({length:q},()=>[]),forced=new Set();
    const add=(x,y)=>{edges[x].push(y);edges[y].push(x)};pairs.forEach(p=>add(...p));
    for(const z of S)for(const x of arr){let y=minus(z,x);if(x===y)continue;
     let i=ix(x),j=ix(y);if(i===j)forced.add(i);else add(i,j)}
    let col=Array(q).fill(-1),ans=1;
    for(let i=0;i<q;i++)if(col[i]<0){let queue=[i],c=new Set();col[i]=0;
     for(let k=0;k<queue.length;k++){let x=queue[k];if(forced.has(x))c.add(col[x]);
      for(let y of edges[x]){if(col[y]===col[x])ans=0;if(col[y]<0){col[y]=1-col[x];queue.push(y)}}}
     ans*=c.size===0?2:c.size===1?1:0;
    }
    let mask=(1<<s)|(1<<t),brute=trans.filter(a=>(a&mask)===mask).length;
    if(brute!==ans)throw Error("colour count");tested++;
    if(forced.size&&ans)smallLoop++;
   }
  }
 }
 rows.push([moduli.join("x"),tested,smallLoop]);
}
console.log("group, singleton/pair constraints, nonempty pinned cases",rows);
