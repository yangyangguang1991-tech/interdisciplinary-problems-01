function firstUnstable(r){let H=2**r,q=H/8,t=r-2,k=r-1,D=2**k;
let B=[...Array.from({length:r-3},(_,i)=>2**i),2*q+1,3*q+1],count=0;
for(let mask=0;mask<2**t;mask++){
let A=[...B],E=0;for(let i=0;i<t;i++){let g=1+((mask>>(t-1-i))&1);
A.push(D*2**i+E+g);E=2*E+g;}let S=1n,total=0;
for(let a of A){let Y=S<<BigInt(a);if(Y&S)throw Error('repeat');S|=Y;total+=a;}
if(total+1-2**A.length!==H/2+1+mask)throw Error('excess');count++;}
return count;}
function counts(r){let H=2**r,u=[0,0,0],sum=0;for(let h=H/2+1;h<=H;h++){
let idx=(h===H||(r%2===0&&h===H-3))?2:((h===3*H/4-3||h>=3*H/4)?1:0);
u[idx]++;sum+=2*r-2+idx;}let e=1-r%2;if(u.join()!==[H/4-2,H/4+1-e,1+e].join())throw Error('freq');
return u;}console.log([6,7,8].map(firstUnstable),[6,7,8].map(counts));
