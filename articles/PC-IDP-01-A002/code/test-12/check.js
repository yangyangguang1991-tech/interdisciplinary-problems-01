"use strict";

// Run with node verify.js. All tests use exact integers.
function check(ok, message) {
  if (!ok) throw new Error(message);
}
function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}
function unsigned(value, N) {
  const r = value % N;
  return Math.min(r, N - r);
}
function unsignedUnits(N) {
  const units = [];
  for (let a = 1; 2 * a < N; ++a)
    if (gcd(a, N) === 1) units.push(a);
  return units;
}
function compareArrays(a, b) {
  for (let i = 0; i < a.length; ++i)
    if (a[i] !== b[i]) return a[i] - b[i];
  return 0;
}
function unitImage(values, unit, N) {
  return values.map(x => unsigned(x * unit, N)).sort((a, b) => a - b);
}
function canonical(values, units, N) {
  let best = null;
  for (const u of units) {
    const v = unitImage(values, u, N);
    if (best === null || compareArrays(v, best) < 0) best = v;
  }
  return best.join(",");
}
function model(n, changes) {
  return Array.from({length: n}, (_, j) => 2 ** j + Number(j >= n - changes));
}
function rotate(bits, a, N, mask) {
  return ((bits << BigInt(a)) & mask) | (bits >> BigInt(N - a));
}
function modelShape(n, changes, units) {
  const N = 2 ** n + 5, mask = (1n << BigInt(N)) - 1n;
  const weights = model(n, changes);
  let bits = 1n;
  for (const a of weights) {
    const next = rotate(bits, a, N, mask);
    check((next & bits) === 0n, "model not injective");
    bits |= next;
  }
  const sum = weights.reduce((x, y) => x + y);
  const center = sum * ((N + 1) / 2) % N;
  const holes = [];
  for (let j = 1; 2 * j < N; ++j)
    if (((bits >> BigInt((center + j) % N)) & 1n) === 0n) holes.push(j);
  check(holes.length === 2 && !((bits >> BigInt(center)) & 1n), "holes");
  check(units.filter(u => compareArrays(unitImage(holes, u, N), holes) === 0)
             .length === 1, "unsigned stabilizer");
  return canonical(holes, units, N);
}
function enumerateWeights(n) {
  const N = 2 ** n + 5, half = (N - 1) / 2;
  const mask = (1n << BigInt(N)) - 1n, units = unsignedUnits(N);
  const classes = new Set();
  function extend(start, weights, bits) {
    if (weights.length === n) {
      classes.add(canonical(weights, units, N));
      return;
    }
    const last = half - (n - weights.length - 1);
    for (let a = start; a <= last; ++a) {
      const shifted = rotate(bits, a, N, mask);
      if ((shifted & bits) === 0n)
        extend(a + 1, [...weights, a], bits | shifted);
    }
  }
  // At least one weight is a unit, so a unit/sign image contains 1.
  extend(2, [1], 3n);
  const expected = new Set([0, 1, 2].map(c => canonical(model(n, c), units, N)));
  check(classes.size === expected.size && [...classes].every(x => expected.has(x)),
        "weight enumeration n=" + n);
  console.log("weight classes", n, N, classes.size);
}

// Powers of a primitive sixtieth root in Z[X]/Phi_60.
// Phi_60 = X^16 + X^14 - X^10 - X^8 - X^6 + X^2 + 1.
function torsionPoints() {
  const coefficients = [1, 0, 1, 0, 0, 0, -1, 0, -1, 0, -1, 0, 0, 0, 1, 0];
  const powers = [Array.from({length: 16}, (_, i) => Number(i === 0))];
  for (let j = 1; j <= 60; ++j) {
    const previous = powers[j - 1], carry = previous[15];
    powers.push(coefficients.map((c, i) => (i ? previous[i - 1] : 0) - c * carry));
  }
  check(compareArrays(powers[0], powers[60]) === 0, "Phi_60");
  const found = [], expected = new Set();
  for (const [a, b] of [[12, 24], [30, 10], [15, 20]])
    for (const i of [a, 60 - a]) for (const j of [b, 60 - b]) {
      expected.add(i + "," + j);
      expected.add(j + "," + i);
    }
  for (let x = 0; x < 60; ++x) for (let y = 0; y < 60; ++y) {
    const exponents = [0, x, 60 - x, y, 60 - y];
    const zero = coefficients.every((_, k) =>
      exponents.reduce((s, j) => s + powers[j][k], 0) === 0);
    if (zero) found.push([x, y]);
    check(zero === expected.has(x + "," + y), "torsion table");
  }
  check(found.length === 20, "torsion count");
  function count(a, b, g) {
    return found.filter(([x, y]) => (g * (b * x - a * y)) % 60 === 0).length;
  }
  const slopes = [];
  for (let b = 2; b <= 5; ++b) for (let a = 1; a < b; ++a)
    if (gcd(a, b) === 1 && count(a, b, 1) === 2 * b) slopes.push([a, b]);
  check(JSON.stringify(slopes) === "[[1,2],[1,3],[3,4]]", "connected slopes");
  check(count(1, 2, 3) === 4 && count(1, 3, 3) === 8, "three components");
  console.log("torsion points", found.length, "slopes", JSON.stringify(slopes));
}

function prime(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; ++d) if (n % d === 0) return false;
  return true;
}
function primeFactors(n) {
  const factors = [];
  for (let d = 2; d * d <= n; ++d) {
    if (n % d !== 0) continue;
    factors.push(d);
    while (n % d === 0) n /= d;
  }
  if (n > 1) factors.push(n);
  return factors;
}
function power(a, k, p) {
  let r = 1;
  while (k) {
    if (k % 2) r = (r * a) % p;
    a = (a * a) % p;
    k = Math.floor(k / 2);
  }
  return r;
}
function normTable(N, multiplier) {
  let p;
  do { p = multiplier++ * N + 1; } while (!prime(p));
  check(2 * p * p + p < Number.MAX_SAFE_INTEGER, "exact modular arithmetic");
  const factors = primeFactors(N);
  let root = 1;
  for (let a = 2; root === 1; ++a) {
    const trial = power(a, (p - 1) / N, p);
    if (factors.every(q => power(trial, N / q, p) !== 1)) root = trial;
  }
  check(power(root, N, p) === 1, "primitive root");
  const roots = new Int32Array(N);
  roots[0] = 1;
  for (let j = 1; j < N; ++j) roots[j] = roots[j - 1] * root % p;
  const cosines = roots.map((r, j) => (r + roots[(N - j) % N]) % p);
  return {p, cosines, multiplier};
}
function passesNorm(N, u, v, table, target) {
  const {p, cosines} = table;
  let product = 1, x = 0, y = 0;
  for (let k = 1; 2 * k < N; ++k) {
    x += u; if (x >= N) x -= N;
    y += v; if (y >= N) y -= N;
    product = product * (1 + cosines[x] + cosines[y]) % p;
  }
  return product === target || product === p - target;
}
function checkFiniteDimension(n) {
  const N = 2 ** n + 5, L = (N - 1) / 2;
  const seen = new Uint8Array(Math.ceil((L * (L + 1) / 2 + 2) / 8));
  const units = unsignedUnits(N);
  const index = (u, v) => v * (v - 1) / 2 + u;
  let multiplier = 1;
  const tables = Array.from({length: 3}, () => {
    const table = normTable(N, multiplier);
    multiplier = table.multiplier;
    return table;
  });
  const survivors = new Set();
  let orbits = 0;
  for (let u = 1; u <= L; ++u) for (let v = u + 1; v <= L; ++v) {
    const i = index(u, v);
    if ((seen[i >> 3] & (1 << (i & 7))) || gcd(gcd(u, v), N) !== 1) continue;
    ++orbits;
    for (const a of units) {
      let x = unsigned(a * u, N), y = unsigned(a * v, N);
      if (x > y) [x, y] = [y, x];
      const j = index(x, y);
      seen[j >> 3] |= 1 << (j & 7);
    }
    const target = N % 3 === 0 && (u % 3 === 0 || v % 3 === 0) ? 2 : 1;
    if (tables.every(t => passesNorm(N, u, v, t, target))) survivors.add(u + "," + v);
  }
  const expected = new Set([0, 1, 2].map(c => modelShape(n, c, units)));
  check(expected.size === 3, "separate model orbits");
  if (n === 4) expected.add("1,8"); // rejected by the independent weight search
  check(expected.size === survivors.size && [...expected].every(x => survivors.has(x)),
        "finite norm survivors n=" + n);
  console.log("norm sieve", n, N, orbits, [...survivors].join(" | "));
}

function boxBound() {
  let cases = 0;
  const product = a => a.reduce((x, y) => x * y, 1);
  for (const B of [[2, 2], [2, 8], [4, 8], [2, 4, 8], [4, 4, 4], [8, 4, 2]]) {
    function visit(small) {
      if (small.length < B.length) {
        for (const q of [1, 3, 5, 7, 9]) visit([...small, q]);
        return;
      }
      const D = product(B), Q = product(small), M = D + Q;
      if (Q >= D) return;
      const weights = [];
      for (let j = 0; j < B.length; ++j) {
        const start = product(B.slice(0, j)) * product(small.slice(j + 1));
        for (let two = 1; two < B[j]; two *= 2) weights.push(two * start);
      }
      for (let lambda = 1; lambda < M; ++lambda) {
        check(weights.some(a => 4 * unsigned(lambda * a, M) > M), "quarter bound");
        ++cases;
      }
    }
    visit([]);
  }
  console.log("box character checks", cases);
}
torsionPoints();
boxBound();
for (let n = 1; n <= 7; ++n) enumerateWeights(n);
for (let n = 4; n <= 15; ++n) checkFiniteDimension(n);
console.log("All  integer checks passed.");
