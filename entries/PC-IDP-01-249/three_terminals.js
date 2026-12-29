'use strict';
// Three-terminal comparison on every choice of six activities from 0, 1/2, 2.
// All operations on weights and comparisons use BigInt.
const pairs = [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const fields = [[1n,10n],[2n,3n],[1999n,2000n]];
const patterns = [];
for (let x=0; x<64; ++x) {
  let c=[0,1,2,3], edges=0;
  for (let i=0;i<6;++i) if (x & (1<<i)) {
    const [a,b]=pairs[i], from=c[a], to=c[b];
    c=c.map(k=>k===from?to:k);
    ++edges;
  }
  const k=new Set(c).size;
  const type=c[0]===c[1] ? (c[1]===c[2]?4:3) : c[2]===c[0]?1:c[2]===c[1]?2:0;
  patterns.push({type,power:[k-1,k+edges-4]});
}
function requireTrue(ok,label) { if(!ok)throw Error(label); }
let assignments=0, tilts=0, comparisons=0;
for (let id=0; id<729; ++id) {
  const w=pairs.map((_,i)=>[0n,1n,4n][Math.floor(id/3**i)%3]);
  for (const [qn,qd] of fields) for (const mode of [0,1]) {
    // The reference product law has odds v or v/q.
    const coeff=patterns.map((p,x)=>{
      let value=1n;
      for (let i=0;i<6;++i) value*= x&(1<<i)
        ? w[i]*(mode?qd:1n) : 2n*(mode?qn:1n);
      return value;
    });
    const masses=(n,d)=>{
      const y=[0n,0n,0n,0n,0n];
      patterns.forEach((p,x)=>{
        const k=BigInt(p.power[mode]);
        y[p.type]+=coeff[x]*n**k*d**(3n-k);
      });
      return y;
    };
    const ref=masses(1n,1n);
    const total=ref.reduce((a,b)=>a+b,0n);
    for(const [n,d] of [[1n,3n],[3n,4n],[qn,qd]]) {
      const [N,A,B,C,D]=masses(n,d);
      const U=A+B, S=N+U, T=d*S+n*(C+D);
      const E=D*N-C*U;
      requireTrue(E>=0n && (d-n)*E<=(A<B?A:B)*T,'wiring or incident');
      requireTrue(d*D*N*total>=n**3n*ref[0]*ref[4]*T,'product comparison');
      ++tilts;
      if(n===qn && d===qd) for(const K of [2n,4n]) {
        // j=3 and d in the paper is 7, so the bound uses 2*(7+11)^2.
        if(648n*(qd-qn)>K*qn)continue;
        const v=d*U+n*D;
        requireTrue((d-n)*(v*v*S*S-U*U*T*T)<=K*n*A*B*T*T,'quadratic test');
        ++comparisons;
      }
    }
  }
  ++assignments;
}
console.log(JSON.stringify({assignments,tilts,comparisons}));
