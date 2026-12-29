"use strict";
// Homogeneous elimination over Q with integer coordinates. No floating-point
// operations on coefficients. Digit tests carry residues through the same
// operations used on the rows. Only this finite configuration is examined.
const J=[0,1,2],S=[0,1,2,3,4,5],E=[0,1],D2=S.map(i=>BigInt(i%2)),D3=S.map(i=>BigInt(i>>1));
const range=n=>Array.from({length:n},(_,j)=>j);
const abs=a=>a<0n?-a:a;
const any=v=>v.some(x=>x!==0n);
const diff=(a,b)=>a.map((x,i)=>x-b[i]);
const add=(a,b)=>a.map((x,i)=>x+b[i]);
const total=rows=>rows.reduce(add);
const linear=(a,u,b,v)=>u.map((x,i)=>a*x+b*v[i]);
const key=v=>v.join(",");
const different=A=>new Set(A.map(key)).size===A.length;
const list=A=>A.map(key).sort().join("|");
const equal=(a,b)=>a.every((x,i)=>x===b[i]);
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return abs(a)}
function perms(A){return A.length?A.flatMap(i=>perms(A.filter(j=>i!==j)).map(p=>[i,...p])):[[]]}
const options=perms(range(4));
function cut(V,e){
 if(!any(e))return V;
 let g=e.reduce(gcd,0n),j=-1;
 for(let t=0;t<e.length;t++)if(e[t]&&(j<0||abs(e[t])<abs(e[j])))j=t;
 let a=e[j]/g,d=e.map(t=>t/g);
 return V.map(v=>{
   let out=[],b=v[j];
   for(let k=0;k<d.length;k++)if(k!==j)out.push(a*v[k]-b*d[k]);
   return out
 })
}
function impose(V,F){
 while(F.length){
   let e=F.pop();if(!any(e))continue;
   if(e.length===1)return null;
   let T=cut(V.concat(F),e);
   F=T.slice(V.length);V=T.slice(0,V.length)
 }
 return V
}
function digits(V,d,p){
 let R=V.map((v,i)=>[v,d[i]]);
 for(let j=0;j<V[0].length;j++){
   if(!R.some(([v])=>v[j]))continue;
   let q=1n;while(R.every(([v])=>!(v[j]%(q*p))))q*=p;
   let [[w,b]]=R.splice(R.findIndex(([v])=>v[j]%(q*p)),1);
   let a=w[j]/q;
   R=R.map(([v,c])=>v[j]?[linear(a,v,-v[j]/q,w),(a*c-(v[j]/q)*b)%p]:[v,c])
 }
 return R.every(([v,c])=>!any(v)&&c%p===0n)
}
const valid=Y=>different(Y)&&digits(Y,D3,3n)&&digits(Y,D2,2n);
function simp(V){
 let A=range(V[0].length).map(i=>V.map(v=>v[i])),piv=[],d=A.length;
 for(let j=0;j<V.length&&piv.length<d;j++){
   let i=piv.length,k=i;
   while(k<d&&!A[k][j])k++;
   if(k===d)continue;
   [A[i],A[k]]=[A[k],A[i]];
   let R=A[i];
   for(let l=0;l<d;l++)if(i!==l&&A[l][j]){
       let z=linear(R[j],A[l],-A[l][j],R),g=z.reduce(gcd,0n);
       A[l]=z.map(x=>x/g)
   }
   piv.push(j)
 }
 return V.map((_,j)=>A.map((a,i)=>a[piv[i]]>0n?a[j]:-a[j]))
}
function run(keyname,log){
 const r=[...keyname].map(Number);
 let n=6,X=r.map(t=>{
   let z=J.map(j=>E.map(e=>range(t).map(k=>n+e*t+k).concat(range(2-t).map(k=>n+2*t+j*(2-t)+k))));
   n+=2*t+3*(2-t);return z
 });
 const W0=range(n).map(i=>range(n).filter(j=>j!==0&&j!==6).map(j=>BigInt(i===j)));
 const coord=(i,j)=>E.flatMap(e=>X[i][j][e].map(x=>[x,2*j+e]));
 const AB=E.map(b=>J.flatMap(j=>J.flatMap(i=>X[i][j][b].map(x=>[x,2*j+b]))));
 function ok(V,done){
   if(!V||!valid(V.slice(0,6)))return false;
   for(let row of X)for(let cell of row)for(let [a,b]of cell)if(equal(V[a],V[b]))return false;
   if(done){
     const code=(i,j,e,s)=>list((s?X[i][j][e].slice(r[i]):X[i][j][e].slice(0,r[i])).map(q=>V[q]));
     if(J.every(i=>code(i,0,0,false)===code(i,0,1,false)))return false;
     if(J.every(i=>[1,2].every(j=>code(i,j,0,true)===code(i,0,0,true))))return false
   }
   return true
 }
 const test=V=>J.every(j=>E.every(b=>different(J.flatMap(i=>X[i][j][b].map(q=>V[q])))));
 function prop(V){
   while(V&&V[0].length){
     if(!test(V)||!ok(V,true))return null;
     let Y=V.slice(0,6),Z=V.slice(-6),U=Z.map((z,i)=>diff(z,Y[i]));
     if(!valid(Z)||!valid(U))return null;
     let F=[];
     for(let [Q,R]of [[Y,Z],[Z,Y],[U,Y]]){
       let A=Q.map((q,i)=>[q,R[i]]);
       for(let j=0;j<V[0].length;j++){
         let k=A.findIndex(([x,y])=>x[j]);if(k<0)continue;
         let [[x,y]]=A.splice(k,1);
         A=A.map(([w,z])=>w[j]?[linear(x[j],w,-w[j],x),linear(x[j],z,-w[j],y)]:[w,z])
       }
       F=A.map(([u,v])=>v).filter(any);if(F.length)break
     }
     if(!F.length)return V;
     V=impose(V,F)
   }
   return null
 }
 function lift(V){
   let L=total(J.map(j=>diff(V[2*j],V[2*j+1])));
   let M=total(J.flatMap(i=>range(r[i]).map(k=>diff(V[X[i][0][0][k]],V[X[i][0][1][k]]))));
   if(!any(M)||!any(L))return null;
   let i=L.findIndex(x=>x!==0n),a=M[i],b=2n*L[i];
   if(M.every((u,j)=>b*u===2n*a*L[j])){
     if(a===b)return null;
     return V.map(w=>w.map(t=>b*t)).concat(V.slice(0,6).map(w=>w.map(t=>a*t)))
   }
   let z=V[0].map(()=>0n);
   return prop(cut(V.map(x=>x.concat(z)).concat(V.slice(0,6).map(y=>z.concat(y))),M.concat(L.map(t=>-2n*t))))
 }
 function search(V,A,B){
   const group=rows=>{
      let G=new Map();
      for(let row of rows){
         let [x,s]=row,u=key(diff(V[x],V.at(s-6)));
         if(!G.has(u))G.set(u,[]);G.get(u).push(row)
      }
      return G
   };
   let L=group(A),R=group(B);
   for(let [u,v]of L)while(v.length&&R.get(u)?.length){v.pop();R.get(u).pop()}
   A=[...L.values()].flat();B=[...R.values()].flat();
   if(!A.length)return true;
   if(V[0].length<=1)return false;
   let [x,s]=A[0],seen=new Set();
   for(let i=0;i<B.length;i++){
     let [y,t]=B[i];if(x===y)continue;
     let v=diff(diff(V[x],V[y]),diff(V.at(s-6),V.at(t-6))),id=key(v);
     if(seen.has(id))continue;
     seen.add(id);let U=prop(cut(V,v));
     if(U&&search(U,A.slice(1),B.filter((_,j)=>i!==j)))return true
   }
   return false
 }
 let F=[];
 for(let k of J){
   let z=J.map(j=>total(coord((j+k)%3,j).map(([x,y])=>diff(W0[x],W0[y]))));
   F.push(diff(z[1],z[0]),diff(z[2],z[0]))
 }
 let W=impose(W0,F);if(!ok(W,false)){log(keyname+" moments fail");return}
 let C=S.map(()=>0),H=new Map(),seen=new Set();
 function go(V,k){
   if(k===6){
     if(!test(V))return;
     V=simp(V);let id=V.map(key).join("|");
     if(seen.has(id))return;
     seen.add(id);let v=V[0].length;H.set(v,(H.get(v)||0)+1);
     let U=lift(V);if(U&&search(U,...AB))throw Error("unexcluded "+keyname);
     return
   }
   let a=k>>1,j=k%2+1,i=(a+j)%3,Z=coord(i,j),A=coord(a,0),used=new Set();
   for(let p of options){
     if(!r[i]&&p.indexOf(0)>p.indexOf(1))continue;
     if(r[i]===2&&!a&&(p.indexOf(0)>p.indexOf(1)||p.indexOf(2)>p.indexOf(3)))continue;
     let eq=A.map(([x,s],t)=>{let [y,b]=Z[p[t]];return diff(diff(V[x],V[s]),diff(V[y],V[b]))});
     let U=impose(V,eq);if(!U)continue;
     let id=U.map(key).join("|");if(used.has(id))continue;
     used.add(id);
     if(!ok(U,k===5))continue;
     C[k]++;go(U,k+1)
   }
 }
 go(W,0);log(keyname+" "+JSON.stringify(C)+" "+JSON.stringify([...H].sort((a,b)=>a[0]-b[0]))+" ZERO")
}
function replay(log){
 for(let s of ["221","220","211","210","200","111","110","100"])run(s,log);
 log("PASS matching exclusion only")
}
if(typeof module!=="undefined"&&require.main===module)replay(console.log);
