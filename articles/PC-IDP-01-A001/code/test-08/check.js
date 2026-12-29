function phiWord(w){
let c=w.reduce((s,a,i)=>s+2**i*(a-1),0);
let D=Array(c||1).fill(false);D[0]=true;
for(let i=0;2**i<c;i++){let a=2**i*(w[i]||1);
for(let j=c-1;j>=a;j--)D[j] ||= D[j-a];}
let S=Array(c+1).fill(1);for(let p=0;p<c;p++)
 for(let j=0;j+p<c;j++)if(D[j]&&!D[p+j]){S[p]=0;break;}
return S.map((v,i)=>BigInt(v-(S[i-1]||0)));}
function compare(A,B){
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
let d=Math.max(A.length,B.length)-1,N=4*d,T=[];
for(let i=0;i<=N;i++){let s=0n;
 for(let j=0;j<A.length&&j<=i;j++)if((i-j)%2===0&&!(i===0&&j===0))s+=A[j]*T[(i-j)/2];
 for(let j=1;j<B.length&&j<=i;j++)s-=B[j]*T[i-j];T.push(i?s:1n);}
let M=[];for(let i=d+1;i<=N;i++){let row=[];
 for(let j=1;j<=d;j++)row.push(T[i-j]);row.push(-T[i]);M.push(row);}
const trim=row=>{let g=row.reduce(gcd,0n)||1n;return row.map(x=>x/g);};
let rank=0,piv=[];for(let j=0;j<d;j++){let k=M.findIndex((r,i)=>i>=rank&&r[j]!==0n);if(k<0)continue;
[M[rank],M[k]]=[M[k],M[rank]];let row=M[rank];
for(let i=0;i<M.length;i++)if(i!==rank&&M[i][j]!==0n){let a=M[i][j];M[i]=trim(M[i].map((x,b)=>x*row[j]-a*row[b]));}
piv.push(j);rank++;}
if(M.some(r=>r.slice(0,d).every(x=>x===0n)&&r[d]!==0n))return 'variable';
let common=piv.reduce((v,j,i)=>v*M[i][j]/gcd(v,M[i][j]),1n);
let Q=Array(d+1).fill(0n);Q[0]=common;for(let i=0;i<rank;i++)Q[piv[i]+1]=M[i][d]*common/M[i][piv[i]];
let P=Array.from({length:d+1},(_,k)=>Q.slice(0,k+1).reduce((s,v,j)=>s+v*T[k-j],0n));
function val(V){return V.reduce((a,b)=>a+b,0n);}
function div(V){let b=0n;return V.slice(0,-1).map(x=>(b+=x));}
while(!val(Q)){Q=div(Q);P=div(P);}let a=val(P),b=val(Q),g=gcd(a,b)*(b<0n?-1n:1n);return String(a/g)+'/'+String(b/g);}
let base=phiWord([1,3]),I=[1n];console.log(compare(base,I),compare(phiWord([5,1,3]),base),compare(phiWord([25,1,3]),phiWord([5,5,1,3])),compare(phiWord([3]),I));
