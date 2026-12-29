function stable(h){
let m=4+Math.ceil(Math.log2(Math.max(1,h))), p=Array.from({length:m},(_,i)=>2**i), answer=0n, cores=0;
function parts(j,remaining,chosen,e){if(j===m){if(remaining)return;cores++;let H=new Set([0]);for(const a of chosen){let H0=Array.from(H);for(const s of H0)for(let c=1;c<=2;c++)if(s+c*a<=h)H.add(s+c*a);}
let f=Array(h+1).fill(0n);f[h]=1n;for(let z=h-1;z>=e;z--)for(let d=1;d<=h-z;d++)if(!H.has(z-1-d))f[z]+=f[z+d];answer+=f[e];return;}
for(let t=0;t*p[j]<=remaining;t++)parts(j+1,remaining-t*p[j],[...chosen,p[j]*(1+2*t)],e);}
for(let e=0;e<=h;e+=2)parts(0,e/2,[],e);return {h,m,cores,count:answer.toString()};}
function brute(n,h){let goal=2**n-1+h,N=0;function visit(prev,k,s,mask){if(k===1){let a=goal-s;if(a>prev&&!(mask&(mask<<BigInt(a))))N++;return;}for(let a=prev+1;s+k*a+k*(k-1)/2<=goal;a++)if(!(mask&(mask<<BigInt(a))))visit(a,k-1,s+a,mask|(mask<<BigInt(a)));}visit(0,n,0,1n);return N;}
console.log(Array.from({length:17},(_,h)=>stable(h).count));
for(let n=3;n<=6;n++) console.log(n, Array.from({length:7},(_,h)=>brute(n,h)));
