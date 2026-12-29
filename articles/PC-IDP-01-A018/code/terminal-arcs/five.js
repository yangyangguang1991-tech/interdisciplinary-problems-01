"use strict";
// A five-coordinate estimate for the first tail comparison.
// Run with Node.js 24. No packages, inputs, generated tables or random choices.
const assert = require("node:assert/strict");
const ids = Array.from({length:32}, (_,i)=>i);
const bits = [1,2,4,8,16];
const population = x => bits.filter(k=>k&x).length;
const splits = ids.filter(x=>population(x)===2);
const members = b => ids.filter(i=>(b>>>i)&1);
const allowed = ids.filter(x=>(x&3) && (x&28));
assert.equal(allowed.length,21);

// Each signed 32-bit mask denotes a set of vertices, including bit 31.
// For a fixed split, one vertex of B rules out two fibers.
const excluded = splits.map(m=>ids.map(x=>ids.reduce((s,i)=>{
    const d=i^x;
    return !(d&m) || !(d&~m) ? s|(1<<i) : s;
},0)));
function partitions(ls) {
    if (!ls.length) return [[]];
    return ls.flatMap(i=>partitions(ls.filter(j=>i!==j)).map(r=>[i,...r]));
}
const permutations = partitions(bits).map(p=>ids.map(x=>
    bits.reduce((s,b,j)=>s|((x&b)?p[j]:0),0)));

// Store unions of forbidden fibers for two halves of the 21 free positions.
function half(lo,hi) {
    const sets = new Int32Array(1<<(hi-lo));
    const table = new Int32Array(10*sets.length);
    for (let i=1;i<sets.length;i++) {
        const prev=i&(i-1), vertex=allowed[lo+31-Math.clz32(i^prev)];
        sets[i]=sets[prev]|(1<<vertex);
        for (let j=0;j<10;j++)
            table[10*i+j]=table[10*prev+j]|excluded[j][vertex];
    }
    return [sets,table];
}
function representatives() {
    const [L,U]=half(0,10), [H,V]=half(10,21);
    const n=1<<21, image=new Int32Array(n);
    function union(i,extra) {
        const lo=(i&1023)*10, hi=(i>>>10)*10;
        let w=0;
        for (let j=0;j<10;j++)
            w|=~(U[lo+j]|V[hi+j]|(extra<0?0:excluded[j][extra]));
        return w;
    }
    for (let i=0;i<n;i++) image[i]=union(i,-1);
    const seen=new Set(), out=[];
    let fixed=0;
    search: for (let i=1;i<n;i++) {
        const b=L[i&1023]|H[i>>>10], w=image[i];
        if (seen.has(b)) continue;
        // Reject all possible one-vertex extensions with unchanged image.
        for (let r=(n-1)^i;r;r&=r-1)
            if (image[i|(r&-r)]===w) continue search;
        for (const x of ids)
            if ((!(x&3)||!(x&28)) && union(i,x)===w) continue search;
        const B=members(b);
        for (const origin of members(w)) for (const p of permutations) {
            let c=0;
            for (const x of B) c|=1<<p[x^origin];
            if (!(c&15) && !(c&0x11111111)) seen.add(c);
        }
        if (bits.some(j=>B.every(x=>!((B[0]^x)&j)))) fixed++;
        else out.push([b,w]);
    }
    assert.equal(fixed,251);
    assert.equal(out.length,691);
    console.log("Maximal classes",fixed+out.length,"constant coordinate",fixed);
    return out;
}

const N=6**5, pos=bits.map((_,i)=>6**i);
const code=ids.map(x=>bits.reduce((s,b,j)=>s+((x&b)?pos[j]:0),0));
const work1=new Float64Array(N), work2=new Float64Array(N);
function power(b,w,first) {
    // Multidegrees of successive products never exceed five.
    let a=work1, v=work2;
    a.fill(0); a[0]=1;
    for (let step=0;step<5;step++) {
        v.fill(0);
        for (let i=0;i<N;i++) if (a[i]) {
            for (let k=0;k<32;k++) {
                const t=first ? ((b>>>k)&1 ? 5 : (w>>>k)&1 ? 0 : 1)
                              : (step===4 ? 1 : (b>>>k)&1);
                if (t) v[i+code[k]]+=a[i]*t;
            }
        }
        [a,v]=[v,a];
    }
    return a;
}
function polynomial(b,w) {
    const a=power(b,w,true).slice();
    const h=power(b,w,false);
    for (let i=0;i<N;i++) a[i]-=3125*h[i];
    return a;
}
const choose=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1],[1,5,10,10,5,1]];
function sector(poly,mask) {
    let a=poly, v=work1;
    for (let j=0;j<5;j++) {
        const unit=pos[j], direct=(mask>>>j)&1;
        v.fill(0);
        for (let i=0;i<N;i++) if (a[i]) {
            const e=Math.floor(i/unit)%6, n=direct?e:5-e;
            for (let k=0;k<=n;k++)
                v[i+(k-e)*unit]+=a[i]*choose[n][k];
        }
        a=v;
        v=v===work1?work2:work1;
    }
    return a;
}
const singleton=sector(polynomial(1,ids.reduce((s,i)=>
    population(i)>=2?s|(1<<i):s,0)),0).slice();
const offsets=new Map();
function neighbors(i) {
    if (offsets.has(i)) return offsets.get(i);
    const shifts=[0];
    for (const unit of pos) {
        const e=Math.floor(i/unit)%6, len=shifts.length;
        for (let j=1;j<=Math.min(e,5-e);j++)
            for (let k=0;k<len;k++) shifts.push(shifts[k]+j*unit,shifts[k]-j*unit);
    }
    const result=shifts.filter(x=>x>0);
    offsets.set(i,result);
    return result;
}
let pairs=0, subtract=0, raw=0;
function validate(a,b,m) {
    // Only subtract the AM-GM polynomial at an isolated member of B.
    if (((b>>>m)&1) && bits.every(j=>!((b>>>(m^j))&1))) {
        for (let i=0;i<N;i++) a[i]-=singleton[i];
        subtract++;
    }
    const todo=[];
    for (let i=0;i<N;i++) {
        assert(Number.isSafeInteger(a[i]));
        if (a[i]<0) todo.push([i,neighbors(i).filter(t=>a[i-t]>0&&a[i+t]>0)]);
    }
    if (!todo.length) raw++;
    todo.sort((x,y)=>x[1].length-y[1].length);
    for (const [i,list] of todo) {
        let debt=-a[i];
        // Floating-point rankings suggest pairs. Every debit is independently
        // justified by the integer inequality below before it can be used.
        list.sort((x,y)=>a[i-y]*a[i+y]-a[i-x]*a[i+x]);
        for (const d of list) {
            const l=a[i-d], r=a[i+d];
            if (l<=0 || r<=0) continue;
            let t=Math.min(debt,Math.floor(2*Math.sqrt(l*r)));
            const x=Math.min(l,Math.ceil(t*Math.sqrt(l/r)/2));
            const y=Math.min(r,Math.ceil(t*Math.sqrt(r/l)/2));
            while (4n*BigInt(x)*BigInt(y)<BigInt(t)**2n) t--;
            assert(t>=0 && t<=debt && x>=0 && x<=l && y>=0 && y<=r);
            assert(4n*BigInt(x)*BigInt(y)>=BigInt(t)**2n);
            if (t) {
                a[i-d]-=x; a[i+d]-=y; debt-=t; pairs++;
            }
            if (!debt) break;
        }
        assert.equal(debt,0);
        a[i]=0;
    }
    for (let i=0;i<N;i++) assert(Number.isSafeInteger(a[i]) && a[i]>=0);
}
const reps=representatives();
let count=0;
for (const [b,w] of reps) {
    const poly=polynomial(b,w);
    for (const m of ids) {
        validate(sector(poly,m),b,m);
        count++;
    }
}
assert.equal(count,22112);
console.log("Sectors",count,"singleton subtractions",subtract,
            "no pair debits",raw,"verified pair debits",pairs);
console.log("PASS: five independent coordinates.");
