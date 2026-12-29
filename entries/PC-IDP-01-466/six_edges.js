'use strict';
// Exact finite comparisons for six unit switches. Run with Node.js 18 or later.

function pop(x) {
  x -= (x >>> 1) & 0x55555555;
  x = (x & 0x33333333) + ((x >>> 2) & 0x33333333);
  return (((x + (x >>> 4)) & 0x0f0f0f0f) * 0x01010101) >>> 24;
}

function thresholdTwo() {
  const full = 63, singleton = [1, 2, 4, 8, 16, 32];
  const masks = [0xaaaaaaaa, 0xcccccccc, 0xf0f0f0f0, 0xff00ff00, 0xffff0000];
  // A bit with index x represents the set whose membership mask is x.
  let five = [0, 1];
  for (let k = 0; k < 5; ++k) {
    const next = [];
    for (const a of five) for (const b of five) {
      if ((a & b) === a) next.push(a | (b << (1 << k)));
    }
    five = next;
  }
  const hi = five.filter(a => !(a & 1));
  const lo = hi.filter(a => !(a & 0x10116));
  const counts = {families: 0, ordered: 0, nontrivial: 0, corners: 0,
    extensions: 0, packings: 0, nodes: 0, bottlenecks: 0, violations: 0};
  for (const a of lo) for (const b of hi) {
    if ((a & b) !== a) continue;
    ++counts.families;
    let prev = 0, sorted = true;
    for (const mask of masks) {
      const degree = pop(a & mask) + pop(b & mask);
      if (degree < prev) { sorted = false; break; }
      prev = degree;
    }
    if (!sorted || prev > pop(b)) continue;
    ++counts.ordered;
    const B = x => x < 32 ? (a >>> x) & 1 : (b >>> (x - 32)) & 1;
    let L = 0;
    for (let x = 0; x < 32; ++x) if (B(x) && B(full ^ x)) L += 2;
    if (!L || L >= 41) continue;
    ++counts.nontrivial;
    function corners(c) {
      for (let u = c; u; u &= u - 1) if (!B(c ^ (u & -u))) return false;
      return true;
    }
    let candidates = [];
    for (let x = 1; x <= full; ++x) {
      if (pop(x) <= 3 && corners(full ^ x)) candidates.push(x);
    }
    if (candidates.length <= L) continue;
    ++counts.corners;
    const forced = [];
    for (let h = 1; h < full; ++h) if (!B(h)) {
      for (let u = full ^ h; u; u &= u - 1) {
        if (B(h | (u & -u))) { forced.push(h); break; }
      }
    }
    function extendsTwice(h, x) {
      if (B(h)) return true;
      const t = full ^ (h | x);
      for (let u = t; u; u = (u - 1) & t) {
        if (B(h | u) && B(h | (t ^ u))) return true;
      }
      return false;
    }
    candidates = candidates.filter(x =>
      extendsTwice(x, x) && forced.every(h => extendsTwice(h, x)));
    if (candidates.length <= L) continue;
    ++counts.extensions;
    function packing(c) {
      for (let u = c; u; u = (u - 1) & c) if (B(c ^ u)) {
        const rest = c ^ u;
        for (let v = rest; v; v = (v - 1) & rest) {
          if (v !== rest && B(c ^ v) && B(u | v)) return true;
        }
      }
      return false;
    }
    candidates = candidates.filter(x => packing(full ^ x));
    if (candidates.length <= L) continue;
    ++counts.packings;
    let hasPair = false;
    for (let h = 1; h <= full; ++h) if (pop(h) === 2 && B(h)) hasPair = true;
    function impossible(u) {
      if (hasPair) return false;
      if (B(u)) return true;
      if (pop(u) !== 3) return false;
      return singleton.every(t => (u & t) || B(u | t));
    }
    function search(pool, need, u) {
      ++counts.nodes;
      if (impossible(u)) { ++counts.bottlenecks; return; }
      if (need === 0) {
        ++counts.violations;
        throw Error('Survivor at family ' + [a,b,L]);
      }
      for (let j = 0; j <= pool.length - need; ++j) {
        const x = pool[j];
        const rest = pool.slice(j + 1).filter(y =>
          (L !== 2 || ((x & y) !== x && (x & y) !== y)) &&
          extendsTwice(x, y) && extendsTwice(y, x));
        search(rest, need - 1, pop(x) === 1 ? u | x : u);
      }
    }
    search(candidates, L + 1, 0);
  }
  return counts;
}

function thresholdThree() {
  const parts = [], labels = [];
  function generate(m) {
    if (labels.length < 6) {
      for (let a = 0; a <= m + 1; ++a) {
        labels.push(a);
        generate(Math.max(m, a));
        labels.pop();
      }
      return;
    }
    function spans(x) {
      let seen = 0;
      for (let j = 0; j < 6; ++j) {
        if (x & (1 << j)) seen |= (1 << labels[j]);
      }
      return pop(seen & ~1) >= Math.min(m, 2);
    }
    let pairs = 0, triples = 0, p = 0, t = 0;
    for (let x = 0; x < 64; ++x) {
      if (pop(x) !== 2 && pop(x) !== 3) continue;
      const ok = spans(x) && spans(63 ^ x);
      if (pop(x) === 2) pairs |= Number(ok) << p++;
      else triples |= Number(ok) << t++;
    }
    parts.push([pairs, triples]);
  }
  generate(0);
  let tests = 0, active = 0, equal = 0;
  for (let i = 0; i < parts.length; ++i) {
    const [p, t] = parts[i];
    for (let j = 0; j <= i; ++j) {
      const right = pop(p & parts[j][0]);
      const left = pop(t & parts[j][1]);
      if (left < right) throw Error('Rank test failed at ' + [i,j]);
      ++tests;
      if (right) {
        ++active;
        if (left === right) ++equal;
      }
    }
  }
  return {partitions: parts.length, tests, active, equal};
}

console.log('Threshold two', JSON.stringify(thresholdTwo()));
console.log('Threshold three', JSON.stringify(thresholdThree()));
