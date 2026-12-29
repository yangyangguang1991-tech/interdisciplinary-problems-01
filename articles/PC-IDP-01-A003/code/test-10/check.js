const J=[],cut=Math.log(2);
for(const [a,b,n] of [[0,cut,160],[cut,4,320],[4,20,800],[20,90,800]]){
 for(let i=0;i<=n;i++){
  const x=a+(b-a)*i/n,u=Math.expm1(x),p=u/(2+u),q=2/(2+u);
  const wt=(b-a)/(3*n)*(i===0||i===n?1:i%2?4:2)*Math.exp(x)/(2*(u<1?2-u:u));
  J.push([Math.log(2+u),p,q,wt]);
 }
}
const sum=g=>J.reduce((s,[x,p,q,w])=>s+w*Math.exp(-g*x),0);
let a=.5,b=.6;for(let i=0;i<48;i++){let m=(a+b)/2;if(sum(m)>1)a=m;else b=m}
const g=(a+b)/2,atoms=J.map(([x,p,q,w])=>[p,q,w*Math.exp(-g*x),x]);
const E=f=>atoms.reduce((s,[p,q,w,x])=>s+w*f(p,q,x),0);
const ell=E((p,q,x)=>x);let z=[1],y=[1],choose=(n,j)=>{let v=1;for(let k=1;k<=j;k++)v*= (n-k+1)/k;return v};
for(let n=1;n<=22;n++){let qn=E((p,q)=>q**n),v=0;
 for(let j=0;j<n;j++)v+=.5*choose(n,j)*z[j]*E((p,q)=>p**(n-j)*q**j);
 z[n]=v/(1-qn);y[n]=z[n]*(2-qn);
}
let coeff=1,A=1,pFail=0;for(let n=0;n<22;n++){
 if(n){coeff*=- (g+n-1)/n;A+=coeff}
 pFail+=2**(-2-g)*A*y[n+1]/((n+1)*2**n);
}
const density=u=>1/(2*(2-u)*(2+u)**g),M=20000,F=[0];
for(let i=1;i<=M;i++){const u=1-(i-.5)/M;F[i]=F[i-1]+density(u)*Math.log((2-u)/u)/M}
let gain=0;for(const [p,,w] of atoms)for(const [r,,v] of atoms){
 const t=M*Math.min(2*p,(1-p)*r),j=Math.floor(t);
 gain+=w*v*(F[j]+(t-j)*(F[j+1]-F[j]))/(2*ell);
}
if(!(g>.5122&&g<.5123&&pFail/ell>.0735&&pFail/ell<.0736&&gain>.0038&&gain<.004))throw Error("quadrature");
console.log("numerical gamma, ell, failure density, gain",g,ell,pFail/ell,gain);
