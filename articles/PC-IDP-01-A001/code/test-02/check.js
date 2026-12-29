function series(H) {
const total=Array(H+1).fill(0n); let ncore=0;
function process(w,e){
const top=H-e; let atom=Array.from({length:H+1},()=>true);
for(let j=w.length-1;j>=0;j--){const next=atom, v=w[j];atom=Array.from({length:H+1},(_,s)=>{if(s%2===0)return next[s/2];if(s<v)return false;let t=(s-v)/2;return next[t]&&next[t+v];});}
const a=Array(top+1).fill(0n);a[0]=1n;
for(let k=1;k<=top;k++)for(let s=k%2;s<=k;s+=2)if(atom[s])a[k]+=a[(k-s)/2];
for(let k=0;k<=top;k++)total[e+k]+=a[k];ncore++;
}
function walk(j,rem,odd,e){if(rem===0){process(odd,e);return;}
let p=2**j;if(p>rem)return;for(let d=0;d*p<=rem;d++)walk(j+1,rem-d*p,[...odd,2*d+1],e);}
for(let e=0;e<=H;e+=2)walk(0,e/2,[],e);
return {counts:total,cores:ncore};}
function finiteChecks(H){
const small=(1n<<BigInt(H+1))-1n, cache=new Map();
function gen(n,h){const key=n+'_'+h;if(cache.has(key))return cache.get(key);
let A=[];function visit(k,lo,s,S,last){
if(k===0){if(s===0)A.push([last,S&small]);return;}
let hi=Math.floor((s-k*(k-1)/2)/k);
for(let x=k===1?Math.max(lo,s):lo;x<=hi;x++){const Y=S<<BigInt(x);if(!(S&Y))visit(k-1,x+1,s-x,S|Y,x);}}
if(n<=4||h>2**(n-3))visit(n,1,2**n-1+h,1n,0);else{
for(let e=0;e<=h;e++){const d=h-e,x=2**(n-1)+d,v=e-1-d;
for(const [last,S] of gen(n-1,e)){if(last>=x)continue;
let bad=false;for(let j=0;j<=v;j++){if((S>>BigInt(j))&(S>>BigInt(v-j))&1n){bad=true;break;}}
if(!bad)A.push([x,x>H?S:S|(S<<BigInt(x)&small)]);}}}
cache.set(key,A);return A;}
const C=series(H).counts, U=[];for(let h=0;h<=H;h++){
const R=Math.ceil(Math.log2(Math.max(1,h))),N=4+R+(h?1+Math.floor(Math.log2(h)):0)+1;
let u=1;for(let n=1;n<=N;n++)if(BigInt(gen(n,h).length)!==C[h])u=n+1;
if(u>N)throw Error("unstable at proven cutoff");U.push(u);}return U;}
function majorant(H){let A=Array(H+1).fill(0n);A[0]=1n;
for(let p=1;p<=H;p*=2){const B=Array(H+1).fill(0n);for(let k=0;k*p<=H;k++){
let d=0n;for(let j=1;j<=k+1;j+=2)if((k+1)%j===0)d++;
for(let v=0;v+k*p<=H;v++)B[v+k*p]+=A[v]*d;}A=B;}return A;}
console.log(finiteChecks(32));
console.log(series(100).counts[100], majorant(64)[64]);
