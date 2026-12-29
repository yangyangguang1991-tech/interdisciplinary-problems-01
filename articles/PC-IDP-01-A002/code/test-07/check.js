const box=[];
for(const n of [4,5,6,7]){
 const N=2**n+8,M=N/8,all=(1n<<BigInt(N))-1n,set=new Set();
 const rot=(v,x)=>((v<<BigInt(x))&all)|(v>>BigInt(N-x));
 const P=Array.from({length:M},(_,i)=>9n**BigInt(i));
 for(let x=0;x<M;x++)for(let y=x;y<M;y++)for(let z=y;z<M;z++)for(let a=0;a<M;a++){
  let h=0n;for(const e of [0,x,y,x+y,z,z+x,z+y,z+x+y])h+=P[(a+e)%M];set.add(h);
 }
 let count=0;
 function dfs(i,k,v){
  if(k===0){let holes=all^v,h=0n;
   for(let j=0;holes;j++,holes>>=1n)if(holes&1n)h+=P[j%M];
   if(!set.has(h))throw Error("hole cube");count++;return}
  for(let x=i;x<=N/2-k+1;x++){const w=rot(v,x);if(!(w&v))dfs(x+1,k-1,v|w)}
 }
 if(n===7)dfs(2,n-1,3n);else dfs(1,n,1n);box.push(count);
}
if(box.join()!=="130,676,4340,2417")throw Error("count");
const vals=[];
for(const L of [3,9,15,21]){
 let s=0,f=0;for(let p=0;p<L;p++)for(let q=0;q<L;q++){
  let A=[];[0,p,q].forEach((u,y)=>{for(let k=0;k<(L-1)/2;k++)A.push([y,2*(u+k)%L])});
  let U=new Set(),D=new Set();for(const [y,x] of A)for(const [z,w] of A){
   D.add((y-z+3)%3*L+(x-w+L)%L);
   if(y!==z||x!==w)U.add((y+z)%3*L+(x+w)%L);
  }if(U.size>D.size)s+=L;if(U.size===3*L)f+=L;
 }if(L>=9&&(s!==L**3-9*L**2+6*L||f!==L**3-15*L**2+60*L))throw Error("three cosets");
 vals.push([L,s,f]);
}
console.log("cube search; restricted three-coset counts",box,vals);
