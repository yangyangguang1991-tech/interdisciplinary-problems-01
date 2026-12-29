function gcd(a,b){return b?gcd(b,a%b):a}
let rows=[];
for(let n=7;n<=17;n++){
 const k=n-2,M=2**k+1,N=4*M,cap=Math.floor((N-1)/3);
 const seen=new Set(), fold=x=>Math.min(x%M,M-x%M);
 let orbits=0,lo=null;const b=7n*BigInt(N),den=720n*b**6n;
 const denprod=den**BigInt(k);
 for(let u=1;u<=M/2;u++){
  if(seen.has(u)||gcd(u,M)!==1)continue;
  let r=u,prod=1n,sz=0;orbits++;
  do {seen.add(r);sz++;
   const h=z=>z+M*Math.floor((cap-z)/M);
   const m=Math.max(h(r),h(M-r)),a=22n*BigInt(m);
   const num=2n*(720n*b**6n-360n*a*a*b**4n+30n*a**4n*b*b-a**6n);
   if(num<=0n)throw Error("cos");
   prod*=num;r=fold(2*r);
  } while(r!==u);
  if(sz!==k||prod<=4n*denprod)throw Error("orbit product");
  const v=1000n*prod/denprod;if(lo===null||v<lo)lo=v;
 }
 rows.push([n,orbits,Number(lo)]);
}
console.log("n,unit orbits,lower bound x1000",rows);
