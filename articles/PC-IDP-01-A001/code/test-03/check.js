function auditList(A,h){let S=1n,tot=0;
for(let i=0;i<A.length;i++){const a=A[i];if(i && A[i-1]>=a)throw Error('order');
const Z=S<<BigInt(a);if(S&Z)throw Error('collision');S|=Z;tot+=a;}
if(tot+1-2**A.length!==h)throw Error('excess');}
function extra(r){const q=2**(r-2);return [...Array.from({length:r-2},(_,i)=>2**i),2*q,3*q+1,...Array.from({length:r-1},(_,i)=>(4*q+1)*2**i)];}
function mismatch(h){const p=Math.floor(Math.log2(h))-3,L=2**p,c=2*L-2;
let A=[L,...Array.from({length:p},(_,j)=>3*2**j)].sort((a,b)=>a-b),E=0;
for(let j=1;j<=p;j++){const s=j===1?3:j===p?h-c-3*2**(p-1):0;
A.push(2**(p+j)+E+s);E=2*E+s;}return A;}
function folded(k){const M=2**k+1,gcd=(a,b)=>b?gcd(b,a%b):a;let tested=0;
for(let u=1;u<M;u++){if(gcd(u,M)!==1)continue;let z=u,B=[];
for(let i=0;i<k;i++){B.push(Math.min(z,M-z));z=z*2%M;}
if(4*B.reduce((a,b)=>a+b,0)<=5*M
&& B.sort((a,b)=>a-b).some((b,i)=>b!==2**i))throw Error([k,u]);tested++;}return tested;}
for(let r=3;r<=8;r++)auditList(extra(r),2**r);
for(let h=32;h<=256;h++){let A=mismatch(h);auditList(A,h);if(A.some((a,i)=>a===2**i))throw Error(h);}
console.log(Array.from({length:6},(_,i)=>folded(i+7)));
