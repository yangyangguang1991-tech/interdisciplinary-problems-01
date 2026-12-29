"use strict";
// Exact complementary-colour coefficients. The reference Python programs
// build arrays of Python integers. Here all polynomial values are BigInts.
// States use the least vertex in each block as the canonical label.
const K=40n,T=1n<<K,B=T+1n;
const MASK=Array.from({length:24},(_,i)=>1n<<(K*BigInt(i+1)-1n)).reduce((a,b)=>a|b,0n);
const range=n=>Array.from({length:n},(_,i)=>i);
function check(x,msg="check failed"){if(!x)throw Error(msg)}
function choose(A,k,p=0){
 if(k===0)return [[]];
 let z=[];for(let i=p;i<=A.length-k;i++)for(let v of choose(A,k-1,i+1))z.push([A[i],...v]);return z
}
function perms(a){
 if(!a.length)return [[]];let z=[];
 for(let i=0;i<a.length;i++)for(let v of perms(a.filter((_,j)=>j!==i)))z.push([a[i],...v]);return z
}
function canon(fs,p){
 return fs.map(f=>f.map(i=>p[i]).sort()).sort((x,y)=>x.join("")<y.join("")?-1:x.join("")>y.join("")?1:0)
}
const fKey=fs=>fs.map(f=>f.join("")).join(" ");
function cases(){
 const F=[[0,1,2],[0,1,2]];
 let out=[[3,F,"D"],[3,F,"F1"]];
 for(let n=4;n<=6;n++){
   let vertices=range(n),P=perms(vertices),seen=new Set();
   for(let fs of choose(choose(vertices,3),4)){
     if(vertices.some(v=>fs.filter(s=>s.includes(v)).length<2)||seen.has(fKey(fs)))continue;
     let G=[];
     for(let p of P){
        let q=fKey(canon(fs,p));seen.add(q);if(q===fKey(fs))G.push(p)
     }
     for(let tag of ["D","F1","L"]){
       let got=new Set();
       for(let a of P){
         let best=Infinity;
         for(let p of G){
           let [x,y,z,w]=a.map(i=>p[i]);
           let code=tag==="D"?[x,y,z].sort():tag==="L"?[...[x,y].sort(),...[z,w].sort()]:[x,...[y,z].sort()];
           best=Math.min(best,Number(code.join("")))
         }
         if(got.has(best))continue;
         got.add(best);out.push([n,canon(fs,vertices.map(i=>a.indexOf(i))),tag])
       }
     }
   }
 }
 return out
}
let pairs=[];for(let i=0;i<=4;i++)for(let j=i;j<=4;j++)pairs.push([i,j]);
const plain=pairs.filter(([u,v])=>u!==0||v!==4);
const idx=(u,v)=>plain.findIndex(([a,b])=>a===Math.min(u,v)&&b===Math.max(u,v));
const one=[1,2,3],ends=[];
for(let i of [0,4])for(let j of [0,4])for(let k of [0,4])ends.push([i,j,k]);
const covers=ends.map(x=>x.map((v,i)=>[v,i+1]));
for(let i of one){
 let [j,k]=one.filter(x=>x!==i);
 covers.push([[i,0],[j,k]],[[i,4],[j,k]],[[i,j],[i,k]])
}
covers.push([[1,2],[1,3],[2,3]]);
function mul(z,s){return s===1?z:s===2?z+z:s===3?z<<K:z+(z<<K)}
function upgrade(){
 let Q=range(14).map(j=>[[j,1]]);
 const W=i=>idx(...one.filter(x=>x!==i)), S=(i,x)=>14+8+3*(i-1)+(x===4?1:0);
 for(let [i,j,k]of perms(one))Q.push([[14+8+3*(k-1)+2,1],[W(j),1]]);
 for(let i of one)for(let x of [0,4])Q.push([[S(i,x),1],[W(i),4]]);
 for(let [i,j]of perms(one))for(let x of [0,4])for(let y of [0,4]){
  Q.push([[S(j,y),1],[idx(i,x),3],[W(j),1]]);
  Q.push([[S(j,y),1],[idx(i,x),4],[idx(j,y),1]])
 }
 for(let j=0;j<8;j++){
  let u=ends[j].map((x,t)=>[idx(t+1,x),1]);
  for(let i of one){
   Q.push([[14+j,1],[W(i),1]]);
   Q.push([[14+j,1],...u.filter((_,k)=>k!==i-1)])
  }
  Q.push([[14+j,2],...u])
 }
 check(Q.length===130);return Q
}
const Q=upgrade();
const support=Q.map(row=>row.reduce((m,[i])=>m|(1<<i),0));
const degree=range(31).map(i=>support.filter(m=>(m>>i)&1).length);
function add(x,f,j){
 if(!j)return x;
 let flags=f.filter((_,i)=>j!==i+1).map(i=>x[i]),u=Math.min(...flags);
 return x.map(k=>flags.includes(k)?u:k)
}
function state([a,b,c]){
 return a===b&&b===c?4:b===c?1:a===c?2:a===b?3:0
}
function flag([a,b,c,d]){return [Number(a===b),Number(c===d),Number(a!==b&&((a===c&&b===d)||(a===d&&b===c)))]}
function root(x,y,tag){
 let r=2*x.length-new Set(x).size-new Set(y).size;
 if(tag==="L"||tag==="H"){
   let [X,U,I]=flag(x),[Y,V,J]=flag(y),d=(X-Y)*(U-V),g=X*J+Y*I;
   let value=tag==="L"?BigInt(d-g):2n*B*BigInt(I+J)-T*BigInt(d+g);
   if(!value)return 0n;
   return value*(B**BigInt(r-2))
 }
 const [i,j]=[state(x),state(y)].sort(),rank=[0,1,1,1,2];
 const D=i===0&&j===4?1n:1<=i&&i<j&&j<=3?-1n:0n;
 const F=u=>(i<j&&(i===u||j===u)?j===4?B:1n:0n)-T*D;
 let v=tag==="D"?D:tag==="F1"?F(1):F(1)+F(2)-D-(i===1&&j===2?1n:0n);
 return v*(B**BigInt(r-rank[i]-rank[j]))
}
function tensor(n,fs,tag){
 let cache=new Map();
 function walk(x,y,j){
   let code=x.join("")+y.join("")+j;
   if(cache.has(code))return cache.get(code);
   if(j===fs.length){
     let v=[root(x,y,tag)];cache.set(code,v);return v
   }
   let a=range(5).map(t=>add(x,fs[j],t)),b=range(5).map(t=>add(y,fs[j],t));
   let out=new Array(15**(fs.length-j)),i=0;
   for(let [u,v]of pairs){
     let s=walk(a[u],b[v],j+1);
     if(u===v){for(let t of s)out[i++]=t}
     else{
       let z=walk(a[v],b[u],j+1);
       for(let p=0;p<s.length;p++)out[i++]=s[p]+z[p]
     }
   }
   cache.set(code,out);return out
 }
 return walk(range(n),range(n),0)
}
const raw=plain.map(([i,j])=>pairs.findIndex(([x,y])=>x===i&&y===j));
const use=covers.map(c=>c.map(e=>idx(...e)));
function transform(row,mode){
 let N=mode==="small"?31:mode==="short"?16:32;
 let size=row.length/15,out=new Array(size*N),i=0;
 for(let j=0;j<size;j++){
   let h=row[4*size+j],w=raw.map(t=>row[t*size+j]);
   w[idx(1,2)]+=h;w[idx(1,3)]+=h;w[idx(2,3)]+=h;
   if(mode==="small"){
     for(let v=0;v<14;v++)if(plain[v][1]!==4)w[v]+=w[v]<<K
   }
   for(let u of w)out[i++]=u;
   if(mode==="short"){
     out[i++]=h+w[idx(1,4)]+w[idx(2,4)]+w[idx(3,4)];
     out[i++]=h+B*(w[1]+w[2]+w[3])
   }else{
     for(let j=0;j<N-14;j++){
       let s=0n;
       if(mode==="small"){
         for(let v of use[j])s+=w[v];
         out[i++]=h+((h+s)<<K)
       }else{
         let scale=use[j].some(v=>plain[v][1]===4);
         for(let v of use[j])s+=scale&&plain[v][1]!==4?w[v]+(w[v]<<K):w[v];
         let z=j===17?h+h:h;
         out[i++]=(scale?z+(z<<K):z)+(s<<K)
       }
     }
   }
 }
 return out
}
function negative(x){return x<0n||!!(x&MASK)}
function unpack(v){
 let a=[];while(v){
   let u=BigInt.asIntN(40,v);a.push(Number(u));v=(v-u)>>K
 }
 return a
}
function bags(j,C,special=[]){
 const [n,fs,tag]=C;let z=tensor(n,fs,tag);
 let dims=[];
 for(let i=0;i<fs.length;i++){
   let short=special.includes(i);
   z=transform(z,short?"short":"large");dims.push(short?16:32)
 }
 let low=0,high=0,nonzero=0,active=0,fail=0,first=null;
 let cache=new Map();
 for(let p=0;p<z.length;p++){
   let v=z[p];if(!v)continue;active++;
   let a=cache.get(v);
   if(!a){
      let y=unpack(v);check(y.length<=24);a=[Math.min(...y),Math.max(...y),y.filter(t=>t!==0).length];
      cache.set(v,a)
   }
   let [lo,hi,count]=a;
   low=Math.min(low,lo);high=Math.max(high,hi);nonzero+=count;
   if(lo<0){
     fail++;
     if(!first){
       let k=p;let t=dims.map((_,u)=>{let d=dims[dims.length-1-u],r=k%d;k=Math.floor(k/d);return r}).reverse();
       first=[t,unpack(v)]
     }
   }
 }
 let expected=j==="85"?[[5,14,14,14],[0,-2,-6,-6,-2]]:j==="H"?[[14,14],[0,-2,-2]]:null;
 check(JSON.stringify(first)===JSON.stringify(expected),j+" first failure "+JSON.stringify(first));
 return [j,fKey(fs),tag,z.length,active,nonzero,low,high,fail,first?JSON.stringify(first):""].join(" ").trim()
}
function runBags(out) {
 let C=cases();
 check(C.length===108);
 for(let j=0;j<C.length;j++){
    out(bags(String(j),C[j]));
    if(j===85)for(let v of choose(range(4),2))out(bags("85."+v.join(""),C[j],v))
 }
 out(bags("H",[4,[[1,2,3],[0,2,3]],"H"]));
}
// For a prefix of chosen upgrades keep only suffixes which might still
// have a negative coefficient. Recompute the entries from the complete
// old tensor, including all positive contributions to every candidate.
function transfer(job,C){
 let [n,fs,kind]=C;check(kind==="F1");
 fs=canon(fs,[2,0,1,3,4,5]);
 const r=fs.length;
 let w=tensor(n,fs,"P");
 for(let i=0;i<r;i++)w=transform(w,"small");
 let cost=range(r).map(()=>0),steps=[w.length],count=0;
 for(let j=0;j<w.length;j++)if(negative(w[j])){
    let t=j;count++;
    for(let v=r-1;v>=0;v--){cost[v]+=degree[t%31];t=Math.floor(t/31)}
 }
 const order=range(r).sort((a,b)=>cost[a]-cost[b]);
 let logs=[count],origStrides=order.map(j=>31**(r-1-j));
 let z=new Array(w.length),stride=31**(r-1),M=new Int32Array(stride);
 for(let j=0;j<w.length;j++){
    let index=0,t=j;
    for(let u=r-1;u>=0;u--){index+=(t%31)*origStrides[u];t=Math.floor(t/31)}
    z[j]=w[index];if(negative(z[j]))M[j%stride]|=1<<Math.floor(j/stride)
 }
 w=null;
 const reaches=new Map();
 function upgradesFor(mask){
   let v=reaches.get(mask);
   if(!v){v=[];for(let i=0;i<130;i++)if((support[i]&mask)!==0)v.push(i);reaches.set(mask,v)}
   return v
 }
 // A direct-mapped cache at each level. The key encodes the full state.
 const rem=range(r+1).map(i=>31**(r-i)),size=262144;
 let keys=range(r).map(()=>new Uint32Array(size)),vals=range(r).map(()=>new Array(size));
 function get(level,pfx,suffix){
   if(!level)return z[suffix];
   let tail=rem[level],key=pfx*tail+suffix,low=key&(size-1);
   if(keys[level][low]===key+1)return vals[level][low];
   let u=Math.floor(pfx/130),terms=Q[pfx%130],v=0n;
   for(let i=0;i<terms.length;i++){
     let term=terms[i];v+=mul(get(level-1,u,term[0]*tail+suffix),term[1])
   }
   keys[level][low]=key+1;vals[level][low]=v;return v
 }
 const row=new Array(31);
 for(let i=0;i<r&&count;i++){
   let checked=0;count=0;
   const unit=rem[i+1],next=rem[i+2];
   let out=i===r-1?null:new Int32Array(130**(i+1)*next);
   for(let key=0;key<M.length;key++){
     let mask=M[key];if(!mask)continue;
     let pfx=Math.floor(key/unit),sf=key%unit;
     let targets=upgradesFor(mask);checked+=targets.length;
     let occupied=0;
     for(let a=0;a<targets.length;a++){
       let h=targets[a],terms=Q[h],total=0n;
       for(let t=0;t<terms.length;t++){
         let jj=terms[t][0],bit=1<<jj;
         if(!(occupied&bit)){row[jj]=get(i,pfx,jj*unit+sf);occupied|=bit}
         total+=mul(row[jj],terms[t][1])
       }
       if(negative(total)){
         count++;
         if(!out)throw Error("negative final coefficient in case "+job);
         out[(pfx*130+h)*next+sf%next]|=1<<Math.floor(sf/next)
       }
     }
   }
   steps.push(checked);logs.push(count);M=out;
 }
 check(!count);
 return [job,order,steps,logs]
}
function runTransfer(out,indices=null){
 const C=cases(),F=C.flatMap(([n,fs,t],i)=>t==="F1"?[i]:[]);
 check(F.length===41);
 let work=0,total=0;
 for(let j of (indices||F)){
   let row=transfer(j,C[j]);out(JSON.stringify(row));
   work+=row[2].reduce((a,b)=>a+b,0);total+=130**row[1].length
 }
 if(!indices){
    check(work===138307558&&total===11424416900);
    out("jobs "+F.length+" tested "+work+" covered "+total)
 }
}

if (typeof module!=="undefined" && require.main===module){
  const target=process.argv[2];
  if(target==="bags")runBags(console.log);
  else if(target==="transfer")runTransfer(console.log);
  else throw Error("use bags or transfer");
}
