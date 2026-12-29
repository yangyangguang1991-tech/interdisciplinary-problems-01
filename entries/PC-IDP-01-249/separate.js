// Enumerate the doubled and single edge sets before assigning the two colors.
// Transform the linear terms separately and convolve in the new variable.
'use strict'
const lines = require('node:fs').readFileSync('graphs.txt','ascii').trim().split(/\r?\n/)
const C = []
for(let n=0;n<=9;n++){
  C.push([1])
  for(let j=1;j<=n;j++)C[n][j]=C[n-1][j-1]+(C[n-1][j]||0)
}
const totals = new Map()
function check(row,id){
  const [n,w,...edges] = row.split(' ').map(Number)
  const m=edges.length/2, all=(1<<m)-1, types=[], cycles=[]
  if(m!==3*(n-1)/2 || ![5,7,9].includes(n))throw Error('size')
  let rec=totals.get(n)
  if(!rec) totals.set(n,rec=[n,0,0,0,0,0,0,0,0])
  rec[1]++;rec[2]+=3**m
  for(let g=0;g<=all;g++){
    const near=Array.from({length:n},(_,i)=>1<<i)
    let size=0
    for(let k=0;k<m;k++)if(g>>k&1){
      const a=edges[k*2], b=edges[k*2+1]
      near[a]|=1<<b; near[b]|=1<<a; size++
    }
    for(let k=0;k<n;k++)for(let i=0;i<n;i++)if(near[i]&(1<<k))near[i]|=near[k]
    cycles[g]=size-n+new Set(near).size
    types[g]=(near[0]&2?4:0)+(near[2]&3) // 0,1,2,4,7
  }
  const a=new Int32Array(10),b=new Int32Array(10),e=new Int32Array(10)
  const A=new Int32Array(10),B=new Int32Array(10),E=new Int32Array(10)
  const F=new Float64Array(19)
  for(let both=0;both<=all;both++){
    const rest=all^both
    for(let once=rest;;once=(once-1)&rest){
      a.fill(0);b.fill(0);e.fill(0)
      for(let red=once;;red=(red-1)&once){
        const x=red|both,y=(once^red)|both, t=types[x], u=types[y],j=cycles[x]+cycles[y]
        if(t===1)a[j+(u>>2)]++
        if(t===2)b[j+(u>>2)]++
        if(t===0&&u===7)e[j]++
        if((t===1||t===2)&&u===4)e[j]--
        rec[3]++
        if(!red)break
      }
      let nonzero=0,other=0
      for(let i=0;i<10;i++){
        nonzero|=e[i];other|=a[i]|b[i]
        rec[6]+=a[i];rec[7]+=b[i];rec[8]+=e[i]
      }
      if(nonzero||other)rec[4]++
      if(nonzero){
        if(e[9])throw Error('degree')
        rec[5]++
        A.fill(0);B.fill(0);E.fill(0);F.fill(0)
        for(let i=0;i<10;i++){
          for(let j=i;j<10;j++){
            A[j]+=a[i]*C[9-i][j-i]
            B[j]+=b[i]*C[9-i][j-i]
            if(j<9)E[j]+=e[i]*C[8-i][j-i]
          }
        }
        for(let i=0;i<10;i++){
          if(E[i]<0 || E[i]>Math.min(A[i],B[i]))throw Error('linear '+[id,both,once,i])
          for(let j=0;j<10;j++){
            F[i+j]+=4*A[i]*B[j]-2*E[i]*(A[j]+B[j])
            if(i<9&&j<9)F[i+j+1]-=E[i]*E[j]
          }
        }
        for(let k=0;k<=18;k++)if(F[k]<0 || !Number.isSafeInteger(F[k]))throw Error('quadratic '+[id,both,once,k])
      }
      if(!once)break
    }
  }
}
lines.forEach(check)
console.log('Vertices Graphs Exponents OrderedPairs Nonzero NonzeroE SumA SumB SumE')
for(const row of totals.values())console.log(row.join(' '))
console.log('All coefficient tests passed.')
