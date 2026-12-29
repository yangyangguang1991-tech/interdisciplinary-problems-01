function audit(A,h){A=[...A].sort((a,b)=>a-b);let S=1n,total=0;
for(const x of A){const shifted=S<<BigInt(x);if(S&shifted)throw Error('duplicate');S|=shifted;total+=x;}if(total+1-2**A.length!==h)throw Error('excess');}
function extraAt(r){let H=2**r,q=H/4,dy=(k,c=1)=>Array.from({length:k},(_,i)=>c*2**i);
let one=[...dy(r-2),2*q,3*q+1,...dy(r-1,H+1)],ans=[[H,one]];
if(r%2===0){let G=[...dy(r-2,3),q+1,2*q-1],suffix=dy(r-1,H+1);
ans.push([H-3,[...G,...suffix]],[H,[...G,...suffix.slice(0,-1),suffix.at(-1)+3]],[H,[...G.slice(0,-1),2*q+2,...suffix]]);
}for(const [h,A] of ans)audit(A,h);return ans.length;}
function orbits(r){let D=2**r,M=D+1,gcd=(a,b)=>b?gcd(b,a%b):a,types=new Set();
for(let v=1;v<M;v++)if(gcd(v,M)===1){let x=v,Y=[];for(let i=0;i<r;i++){Y.push(Math.min(x,M-x));x=2*x%M;}
let s=Y.reduce((a,b)=>a+b,0);if(s<=1.5*D)types.add(s);}
let got=[...types].sort((a,b)=>a-b),want=r%2?[D-1]:[D-1,1.5*D-3];if(String(got)!==String(want))throw Error([r,got,want]);return got;}
console.log(Array.from({length:4},(_,i)=>extraAt(6+i)),Array.from({length:8},(_,i)=>orbits(6+i)));
