// Standard JavaScript. Independent count by local admissible choices.
// Enumerate both cell orders in a single diagonal before joining diagonals.
const B=[0,1,0], pairs=[], local=[]
function perms(a,p=[]) {
 if(a.length===0){pairs.push(p);return}
 for (const k of a)perms(a.filter(x=>x!==k),[...p,k])
}
perms([0,1,2,3])
for(let mask=1;mask<16;++mask) {
 let at=[0,1,2,3].map(r=>mask>>r&1),n=at.reduce((x,y)=>x+y,0)
 if(n>2 || (n===2 && at[0]))continue
 for(let h=0;h<=2;++h)for(let k=0;k<=2;++k)
 if(n+h+k===4 && h!==k)local.push({at,n,h,k})
}
function mod(a){return (a%9+9)%9}
function one(i,z,L) {
 const j=(i+1)%3,k=(i+2)%3
 // Solve the mean and difference equations directly in Z/9Z.
 for(let a=0;a<9;a++)for(let b=0;b<9;b++) {
  if(mod(a*(4-z.n)+b*z.n-4*B[i]))continue
  if(mod((z.h-z.k)*(b-a)-4*L*(B[j]-B[k]))) continue
  let m=mod(B[0]+B[1]+B[2]-a-b)
  return {...z, m, actual:z.at.map(e=>e?b:a),other:z.at.map(e=>e?a:b)}
 }
 throw Error('unsolved residue')
}
const four=[0,1,2,3]
function list(i,w,p,q,expected,u,v,H) {
 let codes=[]
 // Row r of the assignment supplies the first coordinate. A permutation
 // points to the corresponding second position, inverting the other test.
 const s=p.actual.map((a,r)=>mod(v*a+H[r]))
 const t=q.actual.map((a,r)=>mod(-u*a+H[r]))
 for(let f of pairs) {
  let used=0,other=0,miss=false,X=[]
  for(let r of four) {
   let k=f[r]
   if((r>>1)===(k>>1)) {
    other+= 1-w.at[k]
    if(mod(s[r]-t[k])!==w.other[k]){miss=true;break}
   } else {
    if(mod(s[r]-t[k])!==w.m){miss=true;break}
    used+=1<<k
   }
   X[k]=mod(u*s[r]+v*t[k])
  }
  if(!miss && other===expected && (used&3)!==3 && (used&12)!==12 && (used&3) && (used&12))
   codes.push([used, X[0]===X[1] || X[2]===X[3]])
 }
 return codes
}
let total=0,pre=0,post=0
for(let u of [2,5,8])for(B[2] of [2,5,8]){
 const v=1-u,G=[0,1,2].map(i=>local.map(z=>one(i,z,v-u)))
 for(let a of G[0])for(let b of G[1])for(let c of G[2]) {
  let q=[a,b,c]
  for(let c1 of [0,3,6])for(let c2 of [0,3,6]) for(let c3 of [0,3,6]){
   total++
   const y=[0,c1,c2,c3]
   let accepted=true,full=true
   for(let i=0;i<3;i++){
    let x=q[i], j=q[(i+1)%3], k=q[(i+2)%3]
    let d=list(i,x,j,k,x.h,u,v,y)
    if(!d.length){accepted=false;break}
    let e=list(i,x,k,j,x.k,u,v,y)
    if(!e.some(([m])=>d.some(([n])=>m+n===15))){accepted=false;break}
    if(!e.some(([m,t])=>t&&d.some(([n,r])=>r&&m+n===15)))full=false
   }
   if(accepted){pre++;if(full)post++}
  }
 }
}
console.log('Tuples',total,'position constraints',pre,'including pairs',post)
if(pre!==24||post||total!==666792)throw Error("count disagreement")
