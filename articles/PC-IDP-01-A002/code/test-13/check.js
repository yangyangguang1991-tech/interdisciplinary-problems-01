"use strict";

// Standalone exact certificate. Run with node verify.js.
function check(value, label) {
  if (!value) throw Error(label);
}
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
function equal(a, b) {
  return JSON.stringify(a) === JSON.stringify(b);
}
function divide(p, q) {
  const r = p.slice();
  if (r.length < q.length) return {quotient: [], remainder: r};
  const quotient = Array(r.length - q.length + 1).fill(0);
  for (let i = quotient.length - 1; i >= 0; --i) {
    const coefficient = r[i + q.length - 1];
    quotient[i] = coefficient;
    for (let k = 0; k < q.length; ++k) r[i + k] -= coefficient * q[k];
  }
  return {quotient, remainder: r.slice(0, q.length - 1)};
}
const cyclotomics = new Map();
function phiPolynomial(n) {
  if (cyclotomics.has(n)) return cyclotomics.get(n);
  let p = Array(n + 1).fill(0);
  p[n] = 1; p[0] = -1;
  for (let d = 1; d < n; ++d) if (n % d === 0) {
    const {quotient, remainder} = divide(p, phiPolynomial(d));
    check(remainder.every(x => x === 0), "cyclotomic division");
    p = quotient;
  }
  cyclotomics.set(n, p);
  return p;
}
function multiply(p, q) {
  const r = Array(p.length + q.length - 1).fill(0);
  for (let i = 0; i < p.length; ++i)
    for (let j = 0; j < q.length; ++j) r[i + j] += p[i] * q[j];
  return r;
}
function powersInCyclotomicBasis(n) {
  const f = phiPolynomial(n), dimension = f.length - 1;
  const one = Array(dimension).fill(0);
  one[0] = 1;
  const powers = [one];
  for (let k = 1; k <= n; ++k) {
    const old = powers[k - 1], carry = old[dimension - 1];
    powers.push(old.map((_, i) => (i ? old[i - 1] : 0) - carry * f[i]));
  }
  check(equal(powers[0], powers[n]), "cyclotomic period");
  return powers;
}
function modularPower(x, e, p) {
  let out = 1;
  while (e) {
    if (e % 2) out = out * x % p;
    x = x * x % p;
    e = Math.floor(e / 2);
  }
  return out;
}
function isolatedPoints() {
  const n = 420, prime = 421, powers = powersInCyclotomicBasis(n);
  let generator = 2;
  while (![2, 3, 5, 7].every(q => modularPower(generator, n / q, prime) !== 1))
    ++generator;
  check(modularPower(generator, n, prime) === 1, "primitive root");
  const cosines = [], residues = [];
  for (let i = 0; i <= 210; ++i) {
    cosines.push(powers[i].map((t, j) => t + powers[n - i][j]));
    residues.push((modularPower(generator, i, prime) +
                  modularPower(generator, n - i, prime)) % prime);
  }
  const isolated = [];
  let all = 0;
  for (let i = 0; i <= 210; ++i) for (let j = i; j <= 210; ++j)
    for (let k = j; k <= 210; ++k) {
      if ((1 + residues[i] + residues[j] + residues[k]) % prime) continue;
      const isZero = powers[0].every((one, r) =>
        one + cosines[i][r] + cosines[j][r] + cosines[k][r] === 0);
      if (!isZero) continue;
      ++all;
      const vals = [i, j, k];
      // For unsigned coordinates between 0 and 210, the half-turn condition
      // is equivalent to the other two entries summing to 210.
      const onLine = vals.some((x, l) =>
        x === 140 && vals[(l + 1) % 3] + vals[(l + 2) % 3] === 210);
      if (onLine) continue;
      const divisor = gcd(420, gcd(i, gcd(j, k)));
      isolated.push({order: n / divisor, vals: vals.map(x => x / divisor)});
    }
  check(all === 112 && isolated.length === 6, "torsion classification");
  return isolated;
}
function gramAt(point) {
  const {order, vals} = point, powers = powersInCyclotomicBasis(order);
  const rows = vals.map(i => powers[i].map((v, j) => v - powers[order - i][j]))
                   .filter(row => row.some(x => x !== 0));
  const m = rows.map(u => rows.map(v => u.reduce((s, x, i) => s + x * v[i], 0)));
  if (m.length === 2) return m[0][0] * m[1][1] - m[0][1] ** 2;
  return m[0][0] * (m[1][1] * m[2][2] - m[1][2] ** 2)
       - m[0][1] * (m[0][1] * m[2][2] - m[0][2] * m[1][2])
       + m[0][2] * (m[0][1] * m[1][2] - m[0][2] * m[1][1]);
}
const factorRows = [
  [[1,2,3],[7]], [[1,2,4],[6,7]], [[1,3,5],[7,10]], [[1,4,5],[7,12]],
  [[2,3,6],[6,7,12]], [[4,5,6],[7,18]], [[4,5,8],[6,7,20]],
  [[3,8,9],[7,12,24]], [[6,9,10],[6,7,12,30]]
];
function binomial(i) {
  const p = Array(i + 1).fill(0);
  p[0] = p[i] = 1;
  return p;
}
function countPossibleRoots(a, b, c, isolated) {
  const v = [a, b, c], orders = new Set();
  for (const p of isolated) {
    const m = p.order;
    const locations = v.map(x => Math.min(x % m, m - x % m)).sort((x, y) => x - y);
    if (equal(locations, p.vals)) orders.add(m);
  }
  let upper = [...orders].reduce((t, m) => t + phiPolynomial(m).length - 1, 0);
  for (let j = 0; j < 3; ++j) {
    const x = v[(j + 1) % 3], y = v[(j + 2) % 3];
    for (const w of [x + y, Math.abs(x - y)]) {
      const d = gcd(v[j], w);
      if ((v[j] / d) % 2 === 0 && (w / d) % 3 === 0) upper += 2 * d;
    }
  }
  return upper;
}
function integerPolynomialTest() {
  const iso = isolatedPoints();
  check(equal(iso.map(gramAt), [57, 14, 36, 20, 91, 56]), "sine ranks");
  console.log("isolated torsion triples and Gram determinants", iso.map(p => [p, gramAt(p)]));
  const powers = Array.from({length: 373}, (_, i) => 1n << BigInt(i));
  const lifted = Array.from({length: 373}, (_, i) => 1n << BigInt(379 * i));
  function evaluate(p, a, b, c) {
    return p[2*c] + p[c+b] + p[c+a] + p[c] + p[c-a] + p[c-b] + 1n;
  }
  const byInteger = [], byRoots = [];
  let all = 0, primitive = 0, distinct = 0;
  for (let c = 3; c <= 186; ++c) for (let b = 2; b < c; ++b)
    for (let a = 1; a < b; ++a) {
      ++all;
      if (gcd(a, gcd(b, c)) !== 1) continue;
      ++primitive;
      const classes = [a, b, c].map(x => Math.min(x % 7, 7 - x % 7));
      if (classes.includes(0) || new Set(classes).size !== 3) continue;
      ++distinct;
      if (evaluate(lifted, a, b, c) % evaluate(powers, a, b, c) === 0n)
        byInteger.push([a, b, c]);
      if (countPossibleRoots(a, b, c, iso) >= 2 * c)
        byRoots.push([a, b, c]);
    }
  check(equal([all, primitive, distinct], [1055240, 882025, 126399]), "finite counts");
  const expected = factorRows.map(row => row[0]);
  check(equal(expected, byInteger) && equal(expected, byRoots), "both degree filters");
  for (const [[a,b,c], factors] of factorRows) {
    const p = Array(2*c + 1).fill(0);
    for (const i of [0,c-b,c-a,c,c+a,c+b,2*c]) p[i] = 1;
    check(equal(p, factors.map(phiPolynomial).reduce(multiply, [1])), "cyclotomic identity");
  }
  check(equal(multiply(phiPolynomial(18), binomial(3)), binomial(9)), "first quotient");
  const left = [6,12,30].map(phiPolynomial).concat([binomial(2), binomial(5)]);
  check(equal(left.reduce(multiply, [1]), multiply(binomial(6), binomial(15))),
        "second quotient");
  console.log("integer enumeration", all, primitive, distinct, byInteger);
}

function unsigned(t, N) {
  const r = (t % N + N) % N;
  return Math.min(r, N - r);
}
function units(N) {
  const out = [];
  for (let x = 1; x * 2 < N; ++x) if (gcd(x, N) === 1) out.push(x);
  return out;
}
function lexEarlier(first, second) {
  for (let i=0; i<first.length; ++i) {
    if (first[i] !== second[i]) return first[i] < second[i];
  }
  return false;
}
function canonical(values, N, unitList) {
  let ans;
  for (const u of unitList) {
    const row = values.map(x => unsigned(u*x, N)).sort((a, b) => a - b);
    if (!ans || lexEarlier(row,ans))
      ans = row;
  }
  return ans.join(",");
}
const patterns = [[],[1],[2],[1,1],[1,2],[2,2],[1,1,2]];
const modelShapes = [[1,2,3],[1,3,5],[1,2,4],[4,5,8],[2,3,6],[1,4,5],[3,8,9]];
function model(n, tail) {
  return Array.from({length: n}, (_, i) => 2**i + (tail[tail.length-n+i] || 0));
}
function shift(bits, a, N, mask) {
  return ((bits << BigInt(a)) & mask) | (bits >> BigInt(N-a));
}
function holes(n, weights) {
  const N = 2**n + 7, mask = (1n << BigInt(N))-1n;
  let bits = 1n, total = 0;
  for (const a of weights) {
    const next = shift(bits, a, N, mask);
    check((next & bits) === 0n, "injectivity");
    bits |= next;
    total += a;
  }
  const center = total * (N+1)/2 % N, out = [];
  for (let d = 0; d*2 < N; ++d)
    if (!((bits >> BigInt((center+d)%N)) & 1n)) out.push(d);
  check(out.length === 4 && out[0] === 0, "seven holes");
  return out.slice(1);
}
function smallDimension(n) {
  const N = 2**n + 7, L=(N-1)/2, mask=(1n<<BigInt(N))-1n;
  const reduced = new Set(), unitList=units(N);
  let count=0;
  function visit(start, weights, bits) {
    if (weights.length===n) {
      reduced.add(canonical(weights,N,unitList));
      ++count;
      return;
    }
    for (let x=start; x<=L-(n-weights.length-1); ++x) {
      const next=shift(bits,x,N,mask);
      if (!(bits & next)) visit(x+1,[...weights,x],bits | next);
    }
  }
  visit(1,[],1n);
  const expectedReduced = [4,10,23,55,96,245,252][n-1];
  const expectedClasses = [2,2,7,5,8,7,7][n-1];
  check(count===expectedReduced && reduced.size===expectedClasses, "small counts");
  if (n>=5) {
    const known = new Set(patterns.map(p=>canonical(model(n,p),N,unitList)));
    if (n===5) known.add(canonical([1,4,9,15,17],N,unitList));
    check(known.size===reduced.size && [...known].every(v=>reduced.has(v)), "small classes");
  }
  console.log("direct",n,N,reduced.size,count*2**n);
}
function checkModels(n) {
  const N=2**n+7, unitList=units(N);
  const ids=new Set();
  for (let j=0;j<patterns.length;++j) {
    const h=holes(n, model(n,patterns[j]));
    const scaled=h.map(x=>unsigned(2**patterns[j].length*x,N)).sort((a,b)=>a-b);
    if (n>=5) check(equal(scaled,modelShapes[j]), "centered model");
    ids.add(canonical(h,N,unitList));
  }
  return ids;
}
function isPrime(n) {
  if (n<2) return false;
  for (let d=2;d*d<=n;d++) if (n%d===0) return false;
  return true;
}
function primeDivisors(n) {
  const p=[];
  for (let j=2;j*j<=n;j++) {
    if (n%j) continue;
    p.push(j);
    while (n%j===0) n/=j;
  }
  if (n>1) p.push(n);
  return p;
}
function fieldTable(N, start) {
  let p;
  do {p=(start++)*N+1;} while(!isPrime(p));
  check(3*p*p+p<Number.MAX_SAFE_INTEGER, "modular precision");
  const factors=primeDivisors(N);
  let w=1;
  for (let i=2;w===1;i++) {
    const z=modularPower(i,(p-1)/N,p);
    if (factors.every(q=>modularPower(z,N/q,p)!==1)) w=z;
  }
  const powers=new Int32Array(N);
  powers[0]=1;
  for (let j=1;j<N;j++) powers[j]=powers[j-1]*w%p;
  const cosines=powers.map((a,i)=>(a+powers[(N-i)%N])%p);
  return {p,cosines,start};
}
function halfNormTarget(values,N) {
  let target=1;
  if (N%3===0) {
    const z=values.filter(x=>x%3===0).length;
    const f=Math.abs(3*z-2);
    if (![1,2,4].includes(f)) return 0;
    target*=f;
  }
  if (N%5===0) {
    const counts=[0,0,0];
    for (const x of values) ++counts[unsigned(x,5)];
    const s=1+2*counts[0]-counts[2], t=counts[1]-counts[2];
    const f=Math.abs(s*s-s*t-t*t);
    if (![1,4,16].includes(f)) return 0;
    target*=f;
  }
  return target;
}
function finiteNorm(n) {
  const N=2**n+7,L=(N-1)/2, us=units(N);
  const expected=checkModels(n), survivors=new Set();
  const seen=new Uint8Array(Math.ceil(L*(L-1)*(L-2)/48));
  function index(u,v,w) {return (w-1)*(w-2)*(w-3)/6+(v-1)*(v-2)/2+u-1;}
  let start=1, orbits=0;
  const tables=Array.from({length:3},()=>{
    const table=fieldTable(N,start); start=table.start; return table;
  });
  for (let u=1;u<=L;++u) for (let v=u+1;v<=L;++v) for (let w=v+1;w<=L;++w) {
    const id=index(u,v,w);
    if ((seen[id>>3] & 1<<(id&7)) || gcd(N,gcd(u,gcd(v,w)))!==1) continue;
    ++orbits;
    for (const t of us) {
      let x=unsigned(t*u,N), y=unsigned(t*v,N), z=unsigned(t*w,N);
      if (x>y) [x,y]=[y,x]; if (y>z) [y,z]=[z,y]; if (x>y) [x,y]=[y,x];
      const k=index(x,y,z);
      seen[k>>3]|=1<<(k&7);
    }
    const target=halfNormTarget([u,v,w],N);
    if (!target) continue;
    const passes=tables.every(({p,cosines})=>{
      let z=1,i=0,j=0,k=0;
      for (let h=1;h<=L;++h) {
        i+=u;if(i>=N)i-=N; j+=v;if(j>=N)j-=N; k+=w;if(k>=N)k-=N;
        z=z*(1+cosines[i]+cosines[j]+cosines[k])%p;
      }
      return z===target || z===p-target;
    });
    if(passes) survivors.add([u,v,w].join(","));
  }
  check([...expected].every(s=>survivors.has(s)), "no model lost");
  const extras=[...survivors].filter(s=>!expected.has(s));
  console.log("norm",n,N,orbits,survivors.size,"extra",extras,"primes",tables.map(q=>q.p));
  return extras;
}

function doublingLength(m) {
  let next = 2, length = 1;
  while (next !== 1 && next !== m - 1) {
    next = 2 * next % m;
    ++length;
  }
  return length;
}
function certifyFiniteDimension(n) {
  const N = 2**n + 7, unitList = units(N);
  const modelIds = checkModels(n);
  check(modelIds.size === 7, "seven different shapes");
  for (const shape of modelShapes) {
    const fixed = unitList.filter(t => {
      const image = shape.map(x => unsigned(t*x,N)).sort((a,b) => a-b);
      return equal(image,shape);
    });
    check(equal(fixed,[1]), "unit stabilizer modulo sign");
  }
  const extras = finiteNorm(n);
  const surplus = [[4,5,6],[6,9,10]].map(s => canonical(s,N,unitList));
  if (n===7) check(extras.length===0, "no surplus at 135");
  else check(equal(extras.sort(),surplus.sort()), "all surplus accounted for");
  // The length of an orbit depends only on the additive order of its weight.
  const divisors = [1,3,5,7].filter(d => N%d===0);
  if (extras.length) {
    for (const x of [2,3,5,6,9,15]) divisors.push(gcd(x,N));
  }
  const minLength=Math.min(...divisors.map(d => doublingLength(N/d)));
  check(minLength>n+(extras.length ? 2 : 0), "reconstruction orbit lengths");
  const binary = model(n,[]);
  if (extras.length) {
    check(![...binary,9].some(x => unsigned(x,N)===3), "absent 3");
    check(![...binary,6,15].some(x => unsigned(x,N)===5), "absent 5");
  }
  const count = 7*(2**n)*unitList.length;
  check(count===[15680,32256,234752,616448,3691520][n-6], "finite totals");
  console.log("certified",n,N,"classes",modelIds.size,"total",count,"min orbit",minLength);
}
integerPolynomialTest();
for (let n=1;n<=7;++n) smallDimension(n);
for (let n=6;n<=10;++n) certifyFiniteDimension(n);
console.log("All  exact checks passed.");
