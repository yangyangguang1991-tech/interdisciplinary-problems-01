function matrix(D,b){let delta=new Set(D.flatMap(x=>D.map(y=>x-y)));let row=cs=>{let a=[0,0];for(let d=0;d<b;d++){let t=[0,1].filter(k=>cs.some(c=>delta.has(d+c-b*k)));if(t.length)a[t.length-1]++;}return a;};return [row([0]),row([0,1])];}
function modular(D,b,sign){return new Set(D.flatMap(x=>D.map(y=>(x+sign*y+b)%b))).size;}
function inventory(){let freq={};for(let mask=1;mask<4096;mask++){let D=Array.from({length:12},(_,i)=>i).filter(i=>mask&(1<<i));if(modular(D,12,1)===12&&modular(D,12,-1)<12){let key=matrix(D,12).flat().join(',');freq[key]=(freq[key]||0)+1;}}return freq;}
function count(M,j){let a=1,b=0;for(let i=0;i<j;i++)[a,b]=[a*M[0][0]+b*M[1][0],a*M[0][1]+b*M[1][1]];return a+b;}
function direct(D,b,j){let Y=[0],n=1;for(let i=0;i<j;i++){Y=D.flatMap(d=>Y.map(y=>y+n*d));n*=b;}return new Set(Y.flatMap(x=>Y.map(y=>(x-y+n)%n))).size;}
console.log(inventory());
for(const [D,b] of [[[0,1,3,4,5,8],12],[[0,1,2,4,5,9],12],[[0,2,3,4,7,11],12],[[0,1,2,5,6,8,9,14],21]])console.log(b,modular(D,b,1),matrix(D,b),Array.from({length:5},(_,j)=>count(matrix(D,b),j)));
for(let b=2;b<=8;b++)for(let mask=1;mask<(1<<b);mask++){let D=Array.from({length:b},(_,i)=>i).filter(i=>mask&(1<<i));for(let j=0;j<=3;j++)if(count(matrix(D,b),j)!==direct(D,b,j))throw Error([b,mask,j]);}
