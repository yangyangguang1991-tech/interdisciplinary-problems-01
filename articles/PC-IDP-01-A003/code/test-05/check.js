const rows=[];
for(let n=3;n<=6;n++){
 const N=2**n+4,M=N/4, mask=(1n<<BigInt(N))-1n;
 const rot=(v,a)=>((v<<BigInt(a))&mask)|(v>>BigInt(N-a));
 const fold=x=>Math.min((x%M+M)%M,(-x%M+M)%M);
 let cnt=0,min=N,clean=0;
 function walk(A,v,next){
  if(A.length===n){
   cnt++;min=Math.min(min,A[n-1]);
   const L=[];for(let x=0;x<N;x++)if(!(v&(1n<<BigInt(x))))L.push(x%M);
   const z=(A.reduce((s,x)=>s+x,0)*(M+1)/2)%M;
   let d=L.map(x=>fold(x-z)).sort((a,b)=>a-b);
   if(d.length!==4||d[0]!==d[1]||d[2]!==d[3])throw Error("pairing");
   let u=d[0],w=d[2], C=[u+w,u-w],B=Array(M).fill(0);
   for(const x of A)B[fold(x)]++;
   for(const x of C)B[fold(x)]--;
   for(let x=0;x<=M/2;x++)if(B[x]!==B[fold(2*x)])throw Error("orbit");
   clean++;return;
  }
  const need=n-A.length;
  for(let x=next;x<=N/2-need+1;x++){
   const w=rot(v,x);
   if(!(v&w))walk([...A,x],v|w,x+1);
  }
 }
 walk([],1n,1);rows.push([n,N,cnt,min,clean]);
}
console.log("n,N,folded sets,min max,orbit checks",rows);
