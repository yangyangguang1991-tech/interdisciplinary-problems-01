function cyclic(n){let m=(n-3)/2,A=[],ans=[0,0],mask=(1<<n)-1;
function pop(x){let s=0;for(;x;x&=x-1)s++;return s;}
function rot(x,j){return ((x<<j)&mask)|(x>>>(n-j));}
function dfs(start,needed,u,neg){if(!needed){let S=0,D=0;
for(let a of A){S|=rot(u,a);D|=rot(neg,a);}
let miss=n-pop(S);if(pop(S)>pop(D)){if(n-pop(D)!==2||miss>1)throw Error('classification');ans[miss]++;}return;}
for(let x=start;x<=n-needed;x++){A.push(x);dfs(x+1,needed-1,u|(1<<x),neg|(1<<((n-x)%n)));A.pop();}}
dfs(0,m,0,0);return ans;}
function oddFormula(n){let m=(n-3)/2;function gcd(a,b){return b?gcd(b,a%b):a;}
function tot(n){let s=0;for(let i=1;i<=n;i++)s+=gcd(i,n)===1;return s;}
function I(v){let t=0;for(let a=1;3*a<v;a++)for(let b=a+1;2*b<v-a;b++)t++;return t;}
let Z=n*tot(n)*I(m-3),T=n*tot(n)*(I(m)-(m%3===0?1:0));
if(n%3===0){let q=n/3,k=tot(q)/2;
Z+=k*(q%3?q*(q-4)*(q-5):q*(q-3)*(q-6));
T+=k*(q%3?q*(q-4)*(q+1):q*q*(q-3));}return [Z,T-Z];}
function upperCert(){let N=256n,D=10000n;function max(P){
let a=0n,b=D+1n;while(b-a>1n){let t=(a+b)/2n;if(P(t))a=t;else b=t;}return a;}
let L=0n;for(let j=0n;j<N;j++){let V=j**500n*D**239n,Q=N**500n;
let k=max(k=>k**239n*Q<=V);let B=(D+2n*k)**239n;
L+=max(l=>l**500n*B<D**739n)+1n;}return String(L);}
let rows=[];for(let n=15;n<=21;n+=2){let a=cyclic(n),b=oddFormula(n);
if(String(a)!==String(b))throw Error([n,a,b]);rows.push([n,...a]);}
console.log(rows,upperCert());
