const results=[];
for(const j of [1,2]){
 const L=3**j,e2=j===1?2:3;
 function sub(x,y){let r=0,m=1;
  for(let i=0;i<j;i++){r+=m*((3+x%3-y%3)%3);m*=3;x=Math.floor(x/3);y=Math.floor(y/3)}return r}
 for(const s of [0,1,2]){let total=0;
  for(let a=0;a<3**L;a++){let t=a,g=[];
   for(let i=0;i<L;i++){g.push(t%3);t=Math.floor(t/3)}
   let num=1;
   for(let y=0;y<L;y++)num*=3-new Set([(3-g[sub(0,y)])%3,(3-g[sub(1,y)])%3,(3+s-g[sub(e2,y)])%3]).size;
   total+=num;
  }results.push(total);
 }
}
if(results.join()!=="42,18,18,15306,15306,15306")throw Error("block");
let central=[];
for(const restr of [false,true])for(const R of [[0,1],[0,1,2]]){
 let count=0;
 for(let a=0;a<27;a++){
  let g=[a%3,Math.floor(a/3)%3,Math.floor(a/9)];
  if(R.every(u=>g.every((v,x)=>{let y=(u-x+3)%3;return restr&&x===y||(v+g[y])%3!==0})))count++;
 }central.push(count);
}
if(central.join()!=="6,2,12,8")throw Error("central");
console.log("three-target free blocks, central blocks",results,central);
