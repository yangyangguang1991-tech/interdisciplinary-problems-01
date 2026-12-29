"use strict";
// Every element of S-S forbids a future summand. After choosing x,
// the new difference mask is the union of the old one and its shifts by +/-x.
function count(n,t,gaps=false){
 const N=2**n+t, m=N/8;
 const c=gaps?N/2:Math.floor((N-1)/3);
 const budget=(BigInt(t)**BigInt(N)).toString(2).length-1;
 const mask=(1n<<BigInt(N))-1n;
 const keep=(1n<<BigInt(c+1))-2n;
 const left=Array.from({length:c+1},(_,j)=>BigInt(j)), right=left.map(x=>BigInt(N)-x);
 const powers=left.map(x=>1n<<x);
 const chosen=[];let found=0,bare=0,nonzero=0,nodes=0;
 const minima=Array.from({length:n+1},(_,k)=>k*(N-3*c)+3*k*(k-1)/2);
 function index(x){
  if(x>>128n)return 128+index(x>>128n);
  if(x>>64n)return 64+index(x>>64n);
  if(x>>32n)return 63-Math.clz32(Number(x>>32n));
  return 31-Math.clz32(Number(x))
 }
 function visit(k,forbid,start,debt){
  nodes++;
  let low=gaps?start:Math.max(start,Math.ceil((debt+N+minima[k-1]-budget)/3));
  if(low>c-k+1)return;
  let allowed=(keep&~forbid)&(-powers[low]);
  // Count the number of distinct residue masks on a leaf only for the projection audit.
  while(allowed){
   let lsb=allowed&-allowed; allowed-=lsb;
   const x=index(lsb);
   if(x>c-k+1)break;
   if(gaps)chosen.push(x);
   if(k===1){
    found++;
    if(gaps){
     let S=1n;
     for(let a of chosen) S|=((S<<left[a])&mask)|(S>>right[a]);
     let parity=0n;for(let tmp=mask^S;tmp;tmp&=tmp-1n)parity^=1n<<BigInt(index(tmp&-tmp)%m);
     let zero=chosen.some(t=>t%m===0);
     if((parity===0n)!==zero)throw Error("unexpected projection");
     let odd=chosen.filter(t=>t%2).length;
     if(odd%2===0&&odd!==2&&!chosen.includes(N/2)&&chosen.filter(t=>t%8===4).length<2){bare++;if(!zero)nonzero++}
    }
   }else{
    const a=left[x],b=right[x];
    let next=forbid | (((forbid<<a)|(forbid<<b))&mask) | (forbid>>b) | (forbid>>a);
    visit(k-1,next,x+1,debt+N-3*x)
   }
   if(gaps)chosen.pop()
  }
 }
 visit(n,1n,1,0);
 return [found,bare,nonzero,nodes]
}
function main(log){
 for(let n=1;n<=8;n++)for(let t=5;t<=8;t++){
   let c=count(n,t);log([n,t,c[0],c[3]].join(" "));if(n>=6 && c[0])throw Error("violation")
 }
 for(let n of [6,7]){
   let x=count(n,8,true);log("eight projections "+n+" "+x.slice(0,3).join(" "));
   if(x.slice(0,3).join(",")!==(n===6?"4340,20,4":"61216,32,0"))throw Error("count")
 }
 log("PASS difference masks")
}
if(typeof module!=="undefined" && require.main===module)main(console.log);
