function testRatios(C){
 const W=[],stats=[0,0];let J=0;while(2**(J+1)<=C)J++;
 function visit(i,room){
 if(i<J){for(let w=1;2**i*(w-1)<=room;w+=2){
 W[i]=w;visit(i+1,room-2**i*(w-1));}return;}
 const c=C-room, K=Math.max(2,c),D=Array(K).fill(false);D[0]=true;
 for(let j=0;2**j<K;j++){let a=2**j*(W[j]||1);
 for(let b=K-1;b>=a;b--)D[b] ||= D[b-a];}
 const S=D.map((_,s)=>{for(let d=0;s+d<c;d++)
 if(D[d]&&!D[s+d])return false;return true;});
 const u=BigInt(Math.max(1,...W));stats[0]++;
 for(const [p,q] of [[1n,3n],[2n,3n],[9n,10n]]){
 let V=Array.from({length:K+3},(_,j)=>p**BigInt(j)*q**BigInt(K+2-j));
 let H=[V[K],V[K+1]];for(let j=0;j<K;j++)if(S[j])H[j%2]+=V[j]-V[j+2];
 if(H[1]*q**u>H[0]*p**u)throw Error(JSON.stringify(W));stats[1]++;}}
 visit(0,C);return stats;}
function testDepth(R){
 const H=2**R,k=2*Math.floor(R/2),D=2**k,q=D/4,l=2*R-2-k;
 const core=[...Array.from({length:k-2},(_,i)=>3*2**i),q+1,2*q-1];
 let cnt=0;for(let v=0;3*H/4-3+3*v<=H;v++){
 let got=0;function step(j,left,E,S,T){if(j===l){
 if(left===0){if(T+1-2**(2*R-2)!==3*H/4-3+3*v)throw Error('cost');got++;}return;}
 let p=2**(l-1-j);for(let a=0;p*a<=left;a++){let g=1+3*a,d=E+g,x=D*2**j+d;
 let U=S<<BigInt(x);if(S&U)throw Error('overlap');step(j+1,left-p*a,2*E+g,S|U,T+x);}}
 let S=1n,T=0;for(let a of core){const U=S<<BigInt(a);if(S&U)throw Error('core');S|=U;T+=a;}
 step(0,v,0,S,T);let b=Array(v+1).fill(0);b[0]=1;for(let p=1;p<=v;p*=2)
 for(let t=p;t<=v;t++)b[t]+=b[t-p];if(got!==b[v])throw Error('count');cnt+=got;}
 return cnt;}
console.log(testRatios(48),[6,7,8,9].map(testDepth));
