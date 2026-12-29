"use strict";

// Standalone integer certificate. Run with node verify.js.

function nextShifts(shifts, d) {
  const next = new Set();
  for (const r of shifts) {
    if (r % 2 === 0) next.add(r/2);
    else {
      if (d>r) throw Error('negative period');
      if (r>d) next.add((r-d)/2);
      next.add((r+d)/2);
    }
  }
  return [...next].sort((a,b)=>a-b);
}
function profiles(p) {
  const answer=[];
  let bound=1, scale=1;
  while (scale<p*p) {scale*=2; ++bound;}
  function visit(digits, shifts) {
    if (shifts.includes(1) || digits.length===bound) {
      const out=digits.slice();
      while (out.length && out[out.length-1]===1) out.pop();
      answer.push(out);
      return;
    }
    const limit=digits.length ? shifts.find(v=>v%2===1) : p-2;
    for (let d=1;d<=limit;d+=2) visit([...digits,d],nextShifts(shifts,d));
  }
  visit([], [p]);
  if (new Set(answer.map(a=>a.join(','))).size!==answer.length) throw Error('duplicate');
  return answer;
}

function gcd(x,y) {
  while (y) [x,y]=[y,x%y];
  return x;
}
function folded(x,N) {
  x=((x%N)+N)%N;
  return Math.min(x,N-x);
}
function unitRepresentatives(N) {
  const out=[];
  for (let v=1;v<N/2;++v) if (gcd(v,N)===1) out.push(v);
  return out;
}
function lexEarlier(first, second) {
  for (let i=0;i<first.length;++i)
    if (first[i]!==second[i]) return first[i]<second[i];
  return false;
}
function orbitKey(A,N,units) {
  let best;
  for (const u of units) {
    const image=A.map(a=>folded(u*a,N)).sort((a,b)=>a-b);
    if (!best || lexEarlier(image,best)) best=image;
  }
  return best.join(',');
}
function model(n, word) {
  return Array.from({length:n},(_,j)=>2**j*(word[j]||1));
}
function insertWeight(bits,a,N,mask) {
  const shift=((bits<<BigInt(a))&mask)|(bits>>BigInt(N-a));
  return (bits&shift)===0n ? bits|shift : 0n;
}
function exactDimension(p,n) {
  const N=2**n+p, half=(N-1)/2, mask=(1n<<BigInt(N))-1n;
  const units=unitRepresentatives(N), found=new Set(), predicted=new Set();
  let leaves=0, nodes=0;
  function visit(bits,start,A) {
    ++nodes;
    if (A.length===n) {
      ++leaves;
      found.add(orbitKey(A,N,units));
      return;
    }
    for(let a=start;a<=half-(n-A.length-1);++a) {
      const next=insertWeight(bits,a,N,mask);
      if (next) visit(next,a+1,[...A,a]);
    }
  }
  visit(1n,1,[]);
  for (const w of profiles(p)) {
    if (w.length>n) continue;
    const A=model(n,w).map(v=>folded(v,N));
    const occupied=A.reduce((bits,a)=>bits?insertWeight(bits,a,N,mask):0n,1n);
    if (occupied) predicted.add(orbitKey(A,N,units));
  }
  if (![...predicted].every(s=>found.has(s))) throw Error('model outside search');
  const extras=[...found].filter(s=>!predicted.has(s));
  if (p===11 && n===6)
    requireEqual(extras, ['1,2,8,17,29,33','1,2,12,23,27,31','1,4,9,18,33,35',
                         '1,6,12,20,24,28','1,6,12,22,24,26'], 'five extra representatives');
  return {p,n,N,nodes,classes:found.size,fromWords:predicted.size,other:extras.length,first:extras[0]||null,sets:leaves*2**n};
}

function heightFor(p,d) {
  const a=(p-d)/2, b=(p+d)/2;
  let s=0, powerOfTwo=1;
  while (powerOfTwo<(a-1)*(b-1)) {++s;powerOfTwo*=2;}
  return 1+s;
}
function representativeSums(word) {
  let sums=[0];
  for (let j=0;j<word.length;++j) {
    const w=(2**j)*word[j];
    sums=sums.concat(sums.map(s=>s+w));
  }
  const m=sums.length, b=Array(m);
  for (const s of sums) {
    if (b[s%m]!==undefined) throw Error('two sums in one residue');
    b[s%m]=s;
  }
  return b;
}
function allowed(word,p) {
  const b=representativeSums(word);
  return b.every((value,r)=>b[(r+p)%b.length]<=value+p);
}
function directWords(p) {
  const answer=new Set();
  let tested=0;
  function visit(word,target) {
    if (word.length===target) {
      ++tested;
      if (allowed(word,p)) {
        const normalized=word.slice();
        while (normalized.length && normalized.at(-1)===1) normalized.pop();
        answer.add(normalized.join(','));
      }
      return;
    }
    for (let d=1;d<=p;d+=2) visit([...word,d],target);
  }
  for (let d=1;d<p;d+=2) visit([d],heightFor(p,d));
  const expected=new Set(profiles(p).map(w=>w.join(',')));
  if (answer.size!==expected.size || [...answer].some(key=>!expected.has(key)))
    throw Error('independent integer word enumeration');
  return [p,tested,answer.size];
}
function maskOfWord(word,p) {
  const b=representativeSums(word), m=b.length, bound=Math.max(...b)+p;
  const inside=x=>x>=0 && x>=b[x%m];
  const support=[];
  for(let x=0;x<=bound;++x) {
    if (inside(x-p) && !inside(x)) throw Error('period failure');
    if (inside(x) && !inside(x-p)) support.push(x);
  }
  if (support.length!==p) throw Error('mask size');
  return support;
}

function primeFactors(n) {
  const result=[];
  for (let d=2;d*d<=n;++d) if (n%d===0) {
    result.push(d);
    while (n%d===0) n/=d;
  }
  if (n>1) result.push(n);
  return result;
}
function prime(n) {
  if (n<2) return false;
  for (let d=2;d*d<=n;++d) if (n%d===0) return false;
  return true;
}
function power(a,k,q) {
  let result=1;
  while (k) {
    if (k%2) result=result*a%q;
    a=a*a%q;
    k=Math.floor(k/2);
  }
  return result;
}
function tablesFor(N) {
  const factors=primeFactors(N), tables=[];
  for (let k=1;tables.length<3;++k) {
    const q=k*N+1;
    if (!prime(q)) continue;
    if (4*q*q>=Number.MAX_SAFE_INTEGER) throw Error('field too large');
    let z;
    for (let a=2;a<q;++a) {
      const candidate=power(a,k,q);
      if (factors.every(f=>power(candidate,N/f,q)!==1)) {z=candidate;break;}
    }
    if (!z || power(z,N,q)!==1) throw Error('root order');
    const v=new Int32Array(N);
    v[0]=1;
    for (let i=1;i<N;++i) v[i]=v[i-1]*z%q;
    tables.push({q,c:v.map((y,i)=>(y+v[(N-i)%N])%q)});
  }
  return tables;
}
function targetSeven(A,N) {
  let t=1;
  if (N%3===0) {
    const c=A.filter(a=>a%3===0).length;
    const f=Math.abs(3*c-2);
    if (![1,2,4].includes(f)) return 0;
    t*=f;
  }
  if (N%5===0) {
    const c=[0,0,0];
    for (const a of A) ++c[folded(a,5)];
    const s=1+2*c[0]-c[2], v=c[1]-c[2];
    const f=Math.abs(s*s-s*v-v*v);
    if (![1,4,16].includes(f)) return 0;
    t*=f;
  }
  return t;
}
function passesSeven(u,v,w,N,target,tables) {
  for (const {q,c} of tables) {
    let norm=1, i=0, j=0, k=0;
    for (let h=1;h<N/2;++h) {
      i+=u; if (i>=N) i-=N;
      j+=v; if (j>=N) j-=N;
      k+=w; if (k>=N) k-=N;
      norm=norm*(1+c[i]+c[j]+c[k])%q;
    }
    if (norm!==target && norm!==q-target) return false;
  }
  return true;
}
function unsignedLength(m) {
  let l=1,v=2;
  while (v!==1 && v!==m-1) { v=2*v%m; ++l; }
  return l;
}
function centeredShape(weights,N) {
  const mask=(1n<<BigInt(N))-1n;
  let bits=1n,total=0;
  for (const original of weights) {
    const a=original%N;
    bits=insertWeight(bits,a,N,mask);
    if (!bits) throw Error('invalid model');
    total+=a;
  }
  const center=total*((N+1)/2)%N;
  const shape=[];
  for (let x=0;x<N/2;++x)
    if (!(bits>>BigInt((center+x)%N)&1n)) shape.push(x);
  if (shape[0]!==0 || shape.length!==4) throw Error('seven-hole shape');
  return shape.slice(1);
}
function sevenDimension(n) {
  const N=2**n+7, L=(N-1)/2, units=unitRepresentatives(N);
  const g=Array.from({length:L+1},(_,i)=>gcd(i,N));
  const inv=Array(N).fill(0);
  for (const u of units) inv[u]=power(u,2*units.length-1,N);
  const tables=tablesFor(N), survivors=new Set();
  let orbits=0;
  for (let d=1;d<=L;++d) {
    if (N%d) continue;
    // Multipliers sending each coordinate of gcd d to the smallest absolute
    // representative d. Testing only these suffices for a lexicographic minimum.
    const send=Array.from({length:L+1},()=>[]);
    for (const u of units) send[folded(u*d,N)].push(inv[u]);
    function earlier(t,v,w) {
      const a=folded(t*d,N), b=folded(t*v,N), c=folded(t*w,N);
      const largest=Math.max(a,b,c), middle=a+b+c-d-largest;
      return middle<v || (middle===v && largest<w);
    }
    for (let v=d+1;v<L;++v) {
      if (g[v]<d) continue;
      for (let w=v+1;w<=L;++w) {
        if (g[w]<d || gcd(d,gcd(v,w))!==1) continue;
        if (send[d].some(t=>t!==1 && earlier(t,v,w)) ||
            send[v].some(t=>earlier(t,v,w)) ||
            send[w].some(t=>earlier(t,v,w))) continue;
        ++orbits;
        const target=targetSeven([d,v,w],N);
        if (target && passesSeven(d,v,w,N,target,tables))
          survivors.add([d,v,w].join(','));
      }
    }
  }
  const modelIds=new Set(), surplus=new Set();
  for (const w of profiles(7)) {
    const shape=centeredShape(model(n,w),N);
    const key=orbitKey(shape,N,units);
    modelIds.add(key);
    const fixed=units.filter(u=>shape.map(v=>folded(u*v,N)).sort((a,b)=>a-b).join(',')===shape.join(','));
    if (fixed.length!==1 || fixed[0]!==1) throw Error('model stabilizer');
  }
  for (const shape of [[4,5,6],[6,9,10]]) surplus.add(orbitKey(shape,N,units));
  if (modelIds.size!==7 || [...modelIds].some(k=>!survivors.has(k)))
    throw Error('missing seven-hole class');
  const extras=[...survivors].filter(k=>!modelIds.has(k));
  if (extras.some(k=>!surplus.has(k))) throw Error('unexplained seven-hole candidate: '+extras);
  const divisors=[1,3,5].filter(d=>N%d===0);
  if (extras.length) for (const a of [2,3,5,6,9,15]) divisors.push(gcd(a,N));
  const min=Math.min(...divisors.map(d=>unsignedLength(N/d)));
  if (min<=n+(extras.length?2:0)) throw Error('short doubling orbit');
  const binary=model(n,[]);
  if ([...binary,9].includes(3) || [...binary,6,15].includes(5))
    throw Error('surplus reconstruction');
  return {n,N,orbits,survivors:survivors.size,extras,min,sets:7*2**n*units.length,primes:tables.map(t=>t.q)};
}

function verifyMask(word,p,n) {
  const b=representativeSums(word), support=maskOfWord(word,p);
  const size=b.length, degree=Math.max(...b)+p+size;
  const diff=Array(degree+1).fill(0);
  for (const x of support) {++diff[x];--diff[x+size];}
  for (const x of b) {--diff[x];++diff[x+p];}
  if (diff.some(x=>x!==0)) throw Error('mask identity');
  const N=2**n+p, all=(1n<<BigInt(N))-1n;
  let bits=1n,missing=0n;
  for (const w of model(n,word)) {
    bits=insertWeight(bits,w%N,N,all);
    if (!bits) throw Error('noninjective model');
  }
  for (const x of support) {
    const bit=1n<<BigInt(((x-p)%N+N)%N);
    if (bit&missing) throw Error('noninjective mask');
    missing|=bit;
  }
  if ((bits&missing)!==0n || (bits|missing)!==all) throw Error('complement shift');
}
function requireEqual(real, expected, label) {
  if (JSON.stringify(real)!==JSON.stringify(expected)) throw Error(label);
}
function run() {
  const primes=[3,5,7,11,13,17,19,23,29,31];
  const counts=[1,3,7,25,43,104,154,314,764,994];
  const lengths=[0,2,3,4,4,5,5,6,6,7];
  for (let i=0;i<primes.length;++i) {
    const p=primes[i], words=profiles(p), length=Math.max(...words.map(w=>w.length));
    requireEqual([words.length,length],[counts[i],lengths[i]],'profile totals');
    for (const w of words) {
      verifyMask(w,p,Math.max(w.length,1));
      verifyMask(w,p,12);
    }
    console.log('profiles',p,words.length,'largest length',length);
    if (p===11) console.log('p=11 words', JSON.stringify(words));
  }
  const brute=[1,4,81,17065,69630,2722816];
  for (let i=0;i<brute.length;++i) {
    const actual=directWords(primes[i]);
    requireEqual(actual,[primes[i],brute[i],counts[i]],'direct residue test');
    console.log('direct residue enumeration',actual);
  }
  const cases=[
    [11,[7,20,21,30,25],[7,18,21,25,25],[504,2688,14112,38400,220800]],
    [13,[17,22,65,44,45],[17,22,42,41,43],[744,4704,23072,82944,264960]],
    [17,[18,66,87,163,111],[18,61,78,101,103],[1440,10240,58464,272448,795648]]
  ];
  for (const [p,classes,models,totals] of cases) {
    for (let n=3;n<=7;++n) {
      const out=exactDimension(p,n);
      requireEqual([out.classes,out.fromWords,out.sets],
                   [classes[n-3],models[n-3],totals[n-3]],'finite enumeration');
      console.log('finite weights',out);
    }
  }
  const orbitTotals=[187,1295,2795,16111,43947,316817,771541];
  const normTotals=[9,7,9,9,9,8,9];
  const raw=[15680,32256,234752,616448,3691520,7798784,53329920];
  for (let n=6;n<=12;++n) {
    const out=sevenDimension(n);
    requireEqual([out.orbits,out.survivors,out.sets],
                 [orbitTotals[n-6],normTotals[n-6],raw[n-6]],'seven-hole certificates');
    console.log('seven-hole census',out);
  }
  console.log('All  integer checks passed.');
}
run();
