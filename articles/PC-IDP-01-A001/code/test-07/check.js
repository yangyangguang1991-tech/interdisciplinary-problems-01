function smallCore(){let raw=0,mod=0,visited=0;
 function rec(k,lo,sum,S){visited++;if(k===0){if(sum===0){raw++;if(!(S&(S>>131n)))mod++;}return;}
 let high=Math.min(51-k+1,Math.floor((sum-k*(k-1)/2)/k));
 if(sum>k*(2*51-k+1)/2)return;
 for(let x=k===1?Math.max(lo,sum):lo;x<=high;x++){let Y=S<<BigInt(x);if(!(Y&S))rec(k-1,x+1,sum-x,S|Y);}}
 rec(7,1,153,1n);return [raw,mod,visited];}
function lastRow(r){let H=2**r,q=H/4,n=2*r-2,l=r-2,bad=0;
 let A=[...Array.from({length:r-2},(_,i)=>2**i),2*q+1,3*q+1];
 for(let mask=0;mask<2**l;mask++){
 let B=[...A],E=0;for(let i=0;i<l;i++){
 let g=1+((mask>>(l-1-i))&1);B.push(H*2**i+E+g);E=2*E+g;}
 let S=1n,T=0;for(let x of B){let Y=S<<BigInt(x);if(S&Y)bad++;S|=Y;T+=x;}
 if(T+1-2**n!==3*q+1+mask)throw Error('total');}if(bad)throw Error('collision');return 2**l;}
console.log(smallCore(),[6,7,8,9].map(lastRow));
