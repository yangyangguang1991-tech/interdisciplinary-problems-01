/* Run with Node.js. All acceptance tests use integer arithmetic. */
function gcd(a, b) {
  while (b !== 0) [a, b] = [b, a % b];
  return a;
}
function fold(value, modulus) {
  const r = (value % modulus + modulus) % modulus;
  return Math.min(r, modulus - r);
}
function keyOf(values) {
  return values.slice().sort((a, b) => a - b).join(",");
}
function totient(n) {
  let count = 0;
  for (let i = 1; i <= n; i++) if (gcd(i, n) === 1) count++;
  return count;
}
function foldFamilies(n, defect, visit) {
  const modulus = 2 ** n + defect;
  const full = (1n << BigInt(modulus)) - 1n;
  const chosen = [];
  function search(first, left, sums) {
    if (left === 0) {
      visit(chosen, sums, modulus);
      return;
    }
    const last = Math.floor(modulus / 2) - left + 1;
    for (let value = first; value <= last; value++) {
      const shifted = ((sums << BigInt(value)) & full) |
                      (sums >> BigInt(modulus - value));
      if ((sums & shifted) !== 0n) continue;
      chosen.push(value);
      search(value + 1, left - 1, sums | shifted);
      chosen.pop();
    }
  }
  search(1, n, 1n);
}
function unitOrbit(values, modulus) {
  const result = new Set();
  for (let unit = 1; unit < modulus; unit++) {
    if (gcd(unit, modulus) !== 1) continue;
    result.add(keyOf(values.map(x => fold(unit * x, modulus))));
  }
  return result;
}
/* Generate both quotient constructions without testing subset sums. */
function extendQuotient(families, oldModulus) {
  const result = new Set();
  for (const key of families) {
    const original = key.split(",").map(Number);
    const even = original.map(x => x * 2);
    for (let odd = 1; odd <= oldModulus; odd += 2)
      result.add(keyOf(even.concat(odd)));
    function lift(index, values) {
      if (index === original.length) {
        result.add(keyOf(values.concat(oldModulus)));
        return;
      }
      const x = original[index];
      lift(index + 1, values.concat(x));
      if (2 * x !== oldModulus)
        lift(index + 1, values.concat(oldModulus - x));
    }
    lift(0, []);
  }
  return result;
}
function modelFour(n) {
  const k = n - 2, M = 2 ** k + 1, modulus = 4 * M;
  const powers = Array.from({length:k}, (_, j) => 2 ** j);
  const first = unitOrbit(powers, M);
  const second = extendQuotient(first, M);
  const result = extendQuotient(second, 2 * M);
  const extra = [powers.concat(2 ** k, 2 ** (k+1)+1),
                 powers.concat(2 ** k+1, 2 ** (k+1)+1)];
  for (const form of extra)
    for (const key of unitOrbit(form, modulus)) result.add(key);
  return result;
}
for (let n = 1; n <= 7; n++) {
  const model = n >= 3 ? modelFour(n) : new Set();
  const unexpected = new Set();
  let signed = 0, normalized = 0;
  foldFamilies(n, 4, (values, sums, N) => {
    normalized++;
    signed += 2 ** (n - Number(values.includes(N / 2)));
    const key = keyOf(values);
    if (n >= 3 && !model.delete(key)) unexpected.add(key);
  });
  if (model.size || (n >= 6 && unexpected.size))
    throw Error("four-hole family mismatch at " + n);
  if (n >= 6) {
    const k = n - 2;
    const expected = totient(2 ** k + 1) *
      (3 * 8 ** k + 4 ** k + 4 * k * 2 ** k) / k;
    if (signed !== expected) throw Error("signed total");
  }
  console.log("four", n, normalized, signed, [...unexpected].slice(0,10));
}
function cubeMultiplicities(M) {
  const weights = Array.from({length:M}, (_, i) => 9n ** BigInt(i));
  const cubes = new Set();
  for (let a = 0; a < M; a++)
    for (let b = a; b < M; b++)
      for (let c = b; c < M; c++)
        for (let z = 0; z < M; z++) {
          let code = 0n;
          for (const w of [0,a,b,c,a+b,b+c,a+c,a+b+c])
            code += weights[(w + z) % M];
          cubes.add(code);
        }
  return [weights, cubes];
}
for (let n = 4; n <= 7; n++) {
  const N = 2 ** n + 8, M = N / 8;
  const [weights, cubes] = cubeMultiplicities(M);
  const full = (1n << BigInt(N)) - 1n;
  let count = 0, covered = 0, failures = 0;
  foldFamilies(n, 8, (values, sums) => {
    count++;
    let holes = sums ^ full, code = 0n;
    for (let x = 0; holes; x++, holes >>= 1n)
      if (holes & 1n) code += weights[x % M];
    const nOdd = values.filter(a => a % 2 === 1).length;
    const nFour = values.filter(a => a % 8 === 4).length;
    if (nOdd % 2 || nOdd === 2 || values.includes(N / 2) || nFour >= 2) covered++;
    if (!cubes.has(code)) failures++;
  });
  console.log("eight", n, count, covered, failures);
}
