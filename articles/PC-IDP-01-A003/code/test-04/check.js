function table(ds){let N=ds.reduce((a,b)=>a*b,1),add=[],sub=[];for(let i=0;i<N;i++){add[i]=[];sub[i]=[];for(let j=0;j<N;j++){let k=1,p=0,q=0;for(let m of ds){let u=Math.floor(i/k)%m,v=Math.floor(j/k)%m;p+=k*((u+v)%m);q+=k*((u-v+m)%m);k*=m;}add[i][j]=p;sub[i][j]=q;}}return {N,add,sub};}
function measure(A,T){let S=new Set(),R=new Set(),D=new Set();for(let a of A)for(let b of A){S.add(T.add[a][b]);D.add(T.sub[a][b]);if(a!==b)R.add(T.add[a][b]);}return [S.size,D.size,R.size];}
function fixedPhases(ds,L,even){let T=table(ds),q=even?T.N/2:T.N/L,u=Array(q).fill(0),ans=null,found;
let pairs=[],used=new Set();if(even){let t=even;for(let a=0;a<T.N;a++)if(!used.has(a)){let b=T.add[a][t];pairs.push([a,b]);used.add(a);used.add(b);}}
function rec(k){if(k<q){for(let z=0;z<(even?2:L);z++){u[k]=z;if(rec(k+1))return true;}return false;}
let A=even?pairs.map((P,i)=>P[u[i]]):u.flatMap((z,i)=>Array.from({length:(L-1)/2},(_,j)=>i*L+(z+2*j)%L));let s=measure(A,T);if(s[2]>s[1]){ans=A;found=s;return true;}return false;}rec(0);return [ans,found];}
console.log(fixedPhases([2,3,3],0,1),fixedPhases([8,2],0,8),fixedPhases([9,3],9,0),fixedPhases([5,5],5,0),fixedPhases([3,3,3],3,0));
function allHalf(ds){let T=table(ds),n=T.N,out={},A=[];
function check(i,l){if(l===0){let [s,d]=measure(A,T);if(s>d){
 if(s!==n)throw Error('sum');out[n-d]=(out[n-d]||0)+1;}return;}
for(let j=i;j<=n-l;j++){A.push(j);check(j+1,l-1);A.pop();}}check(0,n/2);return out;}
console.log([[6,2],[8,2],[4,4],[4,2,2],[2,3,3]].map(g=>[g,allHalf(g)]));
function phaseCount(p,r){let t=p**(r-1),N=t*p,T=table(Array(r).fill(p));
let z=Array(t).fill(0),free=z.map((_,i)=>i).filter(i=>i!==0&&!Array.from({length:r-1},(_,j)=>p**j).includes(i));
let M=0,E=0,other=0;function rec(j){if(j<free.length){for(let a=0;a<p;a++){z[free[j]]=a;rec(j+1);}return;}
let A=z.flatMap((a,i)=>Array.from({length:(p-1)/2},(_,b)=>i*p+(a+2*b)%p));
let [ss,dd,rr]=measure(A,T);if(ss>dd){if(N-dd!==2)other++;M+=2/(N-dd);}
if(rr>dd)E+=2/(N-dd);}rec(0);return [(N-1)*N*M/2,(N-1)*N*E/2,other];}
console.log([[3,3],[5,2],[7,2]].map(([p,r])=>phaseCount(p,r)));
