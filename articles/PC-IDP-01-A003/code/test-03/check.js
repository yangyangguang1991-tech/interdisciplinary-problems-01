function evenTable(ds){
 const N=ds.reduce((a,b)=>a*b,1),G=[...Array(N).keys()],V=G.map(i=>1n<<BigInt(i));
 const add=(i,j)=>{let k=1,s=0;for(let d of ds){s+=k*((Math.floor(i/k)+Math.floor(j/k))%d);k*=d;}return s;};
 let H=[1n],seen=new Set(H),el=h=>G.filter(i=>(h&V[i])!==0n);
 for(let z=0;z<H.length;z++){let h=H[z],A=el(h);for(let a of G)if(!(h&V[a])){
 let J=h,x=a;while(!(h&V[x])){for(let b of A)J|=V[add(b,x)];x=add(x,a);}if(!seen.has(J)){seen.add(J);H.push(J);}}}
 let rows=H.map(h=>{let cos=Array(N).fill(-1),reps=[],A=el(h);
 for(let x of G)if(cos[x]<0){let j=reps.length;reps.push(x);for(let b of A)cos[add(x,b)]=j;}
 return {h,sz:A.length,cos,reps,data:[]};}).sort((a,b)=>b.sz-a.sz);
 let out={};for(let [i,R] of rows.entries()){
 let n=R.reps.length;if(n%2)continue;let m=n/2;
 let twice=R.reps.map(a=>R.cos[add(a,a)]);
 for(let t=1;t<n;t++)if(twice[t]===0){
 let v=R.reps[t],F=1n<<BigInt(m),P=0n;
 for(let s=0;s<n;s++){let sw=R.cos[add(R.reps[s],v)];
 if(twice.includes(sw))continue;let good=twice.filter(b=>b===s).length/2;
 P+=1n<<BigInt((m+good)/2);}
 for(let j=0;j<i;j++){let J=rows[j];if((J.h&R.h)!==R.h)continue;
 let av=J.cos[v];if(!av)continue;let [f,p]=J.data[av];
 F-=f;P-=BigInt(J.sz/R.sz)*p;}
 R.data[t]=[F,P];let a=F-P;if(a<0n)throw Error('count');out[R.sz]=(out[R.sz]||0n)+a;}}
 return Object.fromEntries(Object.entries(out).filter(([k,v])=>v).map(([k,v])=>[k,String(v)]));}
console.log([[6,2],[8,2],[4,4],[4,2,2],[2,3,3],[6,4],[4,4,2]].map(g=>[g,evenTable(g)]));
