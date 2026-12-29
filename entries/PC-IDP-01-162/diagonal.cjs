"use strict";

// Two crossing matchings on rows and difference diagonals.
// No dependencies. Run with node diagonal.cjs.

const I = [0, 1, 2];
const K = [0, 1, 2, 3];
const mod = (n, m = 3) => ((n % m) + m) % m;
const invariant = a => a.every(x => x === a[0]);
const sum = a => a.reduce((x, y) => x + y, 0);

function permutations(a) {
    if (!a.length) return [[]];
    const out = [];
    for (const first of new Set(a)) {
        const rest = a.slice();
        rest.splice(rest.indexOf(first), 1);
        for (const r of permutations(rest)) out.push([first, ...r]);
    }
    return out;
}
const perms = permutations(K);
const zero = [0, 0, 0, 0];
const columnTypes = [zero, [1, 1, 2, 2], [0, 0, 1, 2], [0, 1, 1, 1], [0, 2, 2, 2]];
const columnOrders = columnTypes.map(permutations);
const rowTypes = d => d
    ? [["M", [d, d, -d, -d]], ["S", [-d, 0, 0, d]]]
    : [["H", zero], ["K", zero], ["D", [1, -1, 1, -1]]];

function rowTest(type, z) {
    if (type === "D") {
        return [0, 1].every(k => invariant(I.map(j =>
            mod(z[mod(j + 1)][k + 2] - z[j][k] - (j === 2)))));
    }
    if (type === "S" || type === "K") {
        return invariant(I.map(j => mod(z[j][0] + z[mod(j + 1)][3] + j)));
    }
    return invariant(z.map(([a, b, c, d], j) => mod(c + d - a - b + (j === 1))));
}

// A cell consists of four digits 3*y + z in nondecreasing order.
function rowChoices(d, columns) {
    const rows = [];
    const [P, Q, R] = columns.map(c => columnOrders[c]);
    for (const [type, y] of rowTypes(d)) {
        const seen = new Set();
        for (const a of P) for (const b of Q) for (const c of R) {
            const z = [a, b, c];
            if (!rowTest(type, z)) continue;
            const cells = z.map(v => K.map(k => 3 * mod(y[k]) + v[k]).sort((x, y) => x - y));
            const id = cells.flat().join("");
            if (seen.has(id)) continue;
            seen.add(id);
            rows.push({type, cells});
        }
    }
    return rows;
}

function addTo(map, key, val) {
    if (!map.has(key)) map.set(key, []);
    map.get(key).push(val);
}

function sumGroups(rows, i, u) {
    const groups = new Map();
    for (const row of rows) {
        let key = 0;
        for (const j of I) {
            const group = mod(i + j);
            for (const yz of row.cells[j]) {
                const r = mod(Math.floor(yz / 3) + yz % 3 + (i + j >= 3) + u * j);
                key ^= 1 << (3 * group + r);
            }
        }
        addTo(groups, key, row);
    }
    return groups;
}

// Points are in row, column, then local position order.
function points(rows, u) {
    const p = [];
    for (const i of I) for (const j of I) for (const k of K) {
        const yz = rows[i].cells[j][k];
        const y = Math.floor(yz / 3), z = yz % 3;
        p.push({i, j, k, y, z, s: i + 3 * y, t: (1 + 3 * u) * j + 3 * z});
    }
    return p;
}

function pairable(counts) {
    const total = sum(counts);
    return total % 2 === 0 && 2 * Math.max(...counts) <= total;
}

function projectionTest(p, projection, lineIndex, modulus) {
    const counts = new Map();
    for (const a of p) {
        const w = mod(projection(a), modulus);
        if (!counts.has(w)) counts.set(w, [0, 0, 0]);
        counts.get(w)[lineIndex(a)]++;
    }
    for (const q of counts.values()) if (!pairable(q)) return false;
    return true;
}

function profiles(d) {
    const out = [];
    let rowsWithCommonParity = 0;
    for (const a of columnTypes.keys()) for (const b of columnTypes.keys())
    for (const c of columnTypes.keys()) {
        const cols = [a, b, c], rr = rowChoices(d, cols);
        for (const u of I) {
            const [A, B, C] = I.map(i => sumGroups(rr, i, u));
            for (const [key, aa] of A) {
                if (!B.has(key) || !C.has(key)) continue;
                for (const r0 of aa) for (const r1 of B.get(key)) for (const r2 of C.get(key)) {
                    rowsWithCommonParity++;
                    const rows = [r0, r1, r2], p = points(rows, u);
                    for (const e of I) {
                        if (projectionTest(p, a => a.t - (1 + 3 * e) * a.s, a => a.i, 9))
                            out.push({d, cols, u, e, rows, p});
                    }
                }
            }
        }
    }
    console.log("d", d, "common parity", rowsWithCommonParity, "profiles", out.length);
    return out;
}

// The first cell supplies the four slots of a marginal list.
// The two permutations identify the occurrences in the next two cells.
function slotMaps(cells, coordinate) {
    const compatible = j => perms.filter(pm =>
        K.every(k => cells[j][k][coordinate] === cells[0][pm[k]][coordinate]));
    const options = [];
    const left = compatible(1), right = compatible(2);
    for (const u of left) for (const v of right) options.push([K, u, v]);
    return options;
}

function digitLists(cells, coordinate, normalize) {
    const maps = slotMaps(cells, coordinate), lists = new Map();
    for (const a of normalize ? [0] : I) for (const b of I) for (const c of I)
    for (const d of I) {
        const v = [a, b, c, d];
        for (const pm of maps) {
            const list = pm.map(row => row.map(k => v[k]));
            lists.set(list.flat().join(""), list);
        }
    }
    return [...lists.values()];
}

const getRow = (p, i) => I.map(j => K.map(k => p[12 * i + 4 * j + k]));
const getColumn = (p, j) => I.map(i => K.map(k => p[12 * i + 4 * j + k]));

// In a D row the two slots of a given y have fixed source and target roles.
// Use nine for t before the third t digit is assigned and 27 afterwards.
function directedPairs(row, y, rho, tModulus) {
    const cells = row.map(cell => cell.filter(p => p.y === y));
    const choices = [];
    for (let bits = 0; bits < 8; bits++) {
        const out = I.map(j => cells[j][(bits >> j) & 1]);
        const inc = I.map(j => cells[j][1 - ((bits >> j) & 1)]);
        if (!invariant(out.map(p => p.s)) || !invariant(inc.map(p => p.s))) continue;
        const dt = I.map(j => mod(inc[mod(j + 1)].t - out[j].t, tModulus));
        if (!invariant(dt)) continue;
        if (mod(inc[0].s - out[0].s - rho * dt[0], 27) !== 0) continue;
        choices.push([out, inc]);
    }
    return choices;
}

function rowDigits(profile, i, rho) {
    const row = getRow(profile.p, i);
    const result = [];
    for (const v of digitLists(row, "y", i === 0)) {
        // Sort the added first-coordinate digits within each repeated (y,z).
        if (I.some(j => K.some(k => k > 0 && v[j][k - 1] > v[j][k] &&
            row[j][k - 1].y === row[j][k].y && row[j][k - 1].z === row[j][k].z))) continue;
        const lifted = row.map((cell, j) => cell.map((p, k) => ({...p, s: p.s + 9 * v[j][k]})));
        if (profile.rows[i].type === "D") {
            if (![1, 2].every(y => directedPairs(lifted, y, rho, 9).length > 0)) continue;
        } else if (!projectionTest(lifted.flat(), p => p.s - rho * p.t, p => p.j, 27)) continue;
        result.push(v);
    }
    return result;
}

// Each group has nine bits for the residues (s + t - g)/3 modulo nine.
function sumKeys(p, j, S, choices) {
    const base = I.map(i => K.map(k => {
        const a = p[12 * i + 4 * j + k];
        return (a.s + a.t - mod(i + j)) / 3 + 3 * S[i][j][k];
    }));
    const groups = new Map();
    for (const col of choices) {
        let key = 0;
        for (const i of I) for (const k of K) {
            const r = mod(base[i][k] + 3 * col[i][k], 9);
            key ^= 1 << (9 * mod(i + j) + r);
        }
        addTo(groups, key, col);
    }
    return groups;
}

function lift(profile, test) {
    const {d, e, p} = profile;
    const columns = I.map(j => digitLists(getColumn(p, j), "z", j === 0));
    let rowCount = 0, sumCount = 0, diagonalCount = 0;
    for (const h of I) {
        const rho = 3 * d + 9 * h;
        const choices = I.map(i => rowDigits(profile, i, rho));
        for (const s0 of choices[0]) for (const s1 of choices[1]) for (const s2 of choices[2]) {
            rowCount++;
            const S = [s0, s1, s2];
            const [A, B, C] = I.map(j => sumKeys(p, j, S, columns[j]));
            for (const [key, aa] of A) {
                if (!B.has(key) || !C.has(key)) continue;
                for (const t0 of aa) for (const t1 of B.get(key)) for (const t2 of C.get(key)) {
                    sumCount++;
                    const T = [t0, t1, t2];
                    const lifted = p.map(a => ({...a,
                        s: a.s + 9 * S[a.i][a.j][a.k],
                        t: a.t + 9 * T[a.j][a.i][a.k]}));
                    for (const f of I) {
                        const sigma = 1 + 3 * e + 9 * f;
                        if (!projectionTest(lifted, a => a.t - sigma * a.s, a => a.i, 27)) continue;
                        diagonalCount++;
                        test(lifted, rho, sigma);
                    }
                }
            }
        }
    }
    return [rowCount, sumCount, diagonalCount];
}

// A row mask uses bit 4*j+k for the point in column j and local position k.
const position = p => 4 * p.j + p.k;
const oneBit = p => 1 << position(p);

function coloredGroups(points, projection, line, mask) {
    const groups = new Map();
    for (const a of points) {
        const key = mod(projection(a), 27);
        if (!groups.has(key)) groups.set(key, [[0, 0, 0], [0, 0, 0]]);
        const color = (mask[a.i] >> position(a)) & 1;
        groups.get(key)[color][line(a)]++;
    }
    return [...groups.values()];
}

function matched([q, r], opposite) {
    if (!opposite) return pairable(q) && pairable(r);
    return sum(q) === sum(r) && I.every(i => q[i] + r[i] <= sum(q));
}

function pieces([q, r], opposite) {
    if (!opposite) return invariant(q.map(n => n % 2)) && invariant(r.map(n => n % 2));
    return invariant(I.map(i => q[i] - r[i]));
}

function rowMasks(row, type, rho, opposite) {
    const masks = new Set();
    if (type === "D") {
        const options = [1, 2].map(y => {
            const result = [];
            for (const [out, inc] of directedPairs(row, y, rho, 27)) {
                const a = sum(out.map(oneBit)), b = sum(inc.map(oneBit));
                result.push(...(opposite ? [a, b] : [0, a | b]));
            }
            return result;
        });
        for (const a of options[0]) for (const b of options[1]) masks.add(a | b);
    } else {
        const maps = slotMaps(row, "s");
        for (const pm of maps) for (let colors = 0; colors < 16; colors++) {
            let w = 0;
            for (const j of I) for (const k of K)
                w |= ((colors >> pm[j][k]) & 1) << (4 * j + k);
            if (masks.has(w)) continue;
            const groups = coloredGroups(row.flat(), a => a.s - rho * a.t, a => a.j, [w, w, w]);
            if (groups.every(c => matched(c, opposite))) masks.add(w);
        }
    }
    return [...masks];
}

// Test all nonempty sets of directions on which the minimum valuation is attained.
// Bits 1, 2 and 4 designate row edges, diagonal edges and equal-sum pairs.
function survivingFlags(profile, p, rho, sigma) {
    const flags = new Set();
    for (const rowOpposite of [0, 1]) {
        const choices = I.map(i => rowMasks(getRow(p, i), profile.rows[i].type, rho, rowOpposite));
        for (const a of choices[0]) if (!(a & 1))
        for (const b of choices[1]) for (const c of choices[2]) {
            const mask = [a, b, c];
            const diagonal = coloredGroups(p, x => x.t - sigma * x.s, x => x.i, mask);
            const sums = coloredGroups(p, x => x.s + x.t, x => x.i, mask);
            for (const diagOpposite of [0, 1]) {
                if (!diagonal.every(v => matched(v, diagOpposite))) continue;
                for (const sumOpposite of [0, 1]) {
                    const flag = rowOpposite + 2 * diagOpposite + 4 * sumOpposite;
                    if (flag && sums.every(v => pieces(v, sumOpposite))) flags.add(flag);
                }
            }
        }
    }
    return [...flags];
}

function main() {
    const cases = [1, -1, 0].flatMap(profiles);
    const totals = [0, 0, 0, 0];
    console.log("case d columns u e rows first-lifts sum-lifts diagonal-lifts colored-lifts");
    for (const [index, profile] of cases.entries()) {
        const {d, cols, u, e, rows} = profile;
        let survivors = 0;
        const counts = lift(profile, (p, rho, sigma) => {
            if (survivingFlags(profile, p, rho, sigma).length) survivors++;
        });
        counts.push(survivors);
        counts.forEach((n, k) => totals[k] += n);
        console.log(index + 1, d, cols.join(""), u, e, rows.map(r => r.type).join(""), ...counts);
    }
    console.log("totals", ...totals);
    if (totals[3] !== 0) throw Error("At least one lift survived.");
}
main();
