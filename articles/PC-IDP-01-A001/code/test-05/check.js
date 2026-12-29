function periodInterval(num,den){const Q=10n**30n, ceil=(a,b)=>(a+b-1n)/b;
const mul=([a,b],[c,d])=>[a*c/Q,ceil(b*d,Q)],pw=(x,k)=>{let y=[Q,Q];for(let i=0;i<k;i++)y=mul(y,x);return y;};
function partial(p,q,n){let fact=1n;for(let j=1;j<=n;j++)fact*=BigInt(j);
let D=q**BigInt(n)*fact, f=1n,A=0n;for(let j=0;j<=n;j++){if(j)f*=BigInt(j);A+=(j%2?-1n:1n)*p**BigInt(j)*q**BigInt(n-j)*(fact/f);}return [A,D];}
let acc=[Q,Q];for(let k=-40;k<=4;k++){let p=BigInt(num)*(k>0?2n**BigInt(k):1n),q=BigInt(den)*128n*(k<0?2n**BigInt(-k):1n);
let [a,b]=partial(p,q,21),[c,d]=partial(p,q,22),z=[a*Q/b,ceil(c*Q,d)];for(let j=0;j<7;j++)z=mul(z,z);
let poly=es=>es.reduce(([al,ah],e)=>{let [l,u]=pw(z,e);return [al+l,ah+u];},[0n,0n]);
let [nl,nh]=poly([0,9,10,11]),[dl,dh]=poly([0,1,2,3]);acc=mul(acc,[nl*Q/dh,ceil(nh*Q,dl)]);}
return acc.map(v=>v.toString());}
console.log(periodInterval(1,1),periodInterval(13,10));
