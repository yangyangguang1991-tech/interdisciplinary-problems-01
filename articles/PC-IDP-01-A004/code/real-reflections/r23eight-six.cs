using System;
using System.Collections.Generic;
using System.Numerics;
// Real reflection-invariant signs in dimension 729. PowerShell 7.
 // At the workspace root:
 // Add-Type -Path (Resolve-Path work/r23eight-six.cs) -CompilerOptions '/optimize'
 // [Six]::Run()
 // The program writes only to the console.
public static class Six
{
    const int Q=729,P=728,W=364;
    static int[] sum=new int[Q*Q],mul=new int[Q*Q],neg=new int[Q],pow=new int[P],cub=new int[Q],log=new int[Q];
    static int[] small=new int[27],idx=new int[Q],ex=new int[64],bc=new int[64];
    static List<int> masks=new List<int>(),eq=new List<int>();
    static List<(int i,int j,int k,bool minus)>[] terms=new List<(int,int,int,bool)>[Q];
    static int A(int i,int j){return sum[i*Q+j];}
    static int M(int i,int j){return mul[i*Q+j];}
    static int E(int k){return pow[(k%P+P)%P];}
    static int D(int i,int j){return A(i,neg[j]);}
    static int Count2(int n){int c=0;while(n>0){if(n%3==2)c++;n/=3;}return c;}
    static int Tri(int i){if(i==0)return 0;return 3*Tri(i>>1)+(i&1);}
    static void Field(){
        // t^6=1+2t. Verify t has order 728.
        for(int i=0;i<Q;i++)for(int j=0;j<Q;j++){
            int s=0;
            for(int u=1;u<Q;u*=3)s+=u*((i/u%3+j/u%3)%3);
            sum[i*Q+j]=s;if(s==0)neg[i]=j;
        }
        int t=1;
        Array.Fill(log,-1);
        for(int j=0;j<P;j++){
            if(t==0||log[t]>=0)throw new Exception("generator");
            log[t]=j;pow[j]=t;
            t=A((3*t)%Q,t<243?0:t<486?7:5);
        }
        if(t!=1)throw new Exception();
        for(int i=1;i<Q;i++){
            cub[i]=E(3*log[i]);
            for(int j=1;j<Q;j++)mul[i*Q+j]=E(log[i]+log[j]);
        }
        Array.Fill(idx,-1);
        for(int j=0;j<27;j++){
            int x=A(j%3,A(M(j/3%3,E(28)),M(j/9,E(56))));
            if(idx[x]>=0||cub[cub[cub[x]]]!=x)throw new Exception("subfield");
            small[j]=x;idx[x]=j;
        }
    }
    static void Terms(){
        for(int i=0;i<64;i++){
            int b=BitOperations.PopCount((uint)i);
            bc[i]=b;ex[i]=Tri(i);
            if(b%2==0)masks.Add(i);
        }
        for(int e=0;e<Q;e++)terms[e]=new List<(int,int,int,bool)>();
        foreach(int i in masks)foreach(int j in masks)if(j>=i)foreach(int k in masks)if(k>=j&&k>i){
            int e=(ex[i]+ex[j]+ex[k]-1)%P+1;
            terms[e].Add((i,j,k,i!=j&&j!=k));
        }
        // One representative per Frobenius orbit of forbidden even exponents.
        for(int e=2;e<=P;e+=2)if(Count2(e)>=3){
            int z=e;bool keep=true;
            for(int l=0;l<6;l++){
                z=(z*3-1)%P+1;if(z<e)keep=false;
            }
            if(keep)eq.Add(e);
        }
    }
    // Pair type j has difference j modulo 6; high = use its complement.
    // The distance-3 pair has a 3-term Frobenius orbit.
    static int[] Fill(int[] s,int u,int v,int w,bool high){
        for(int j=1;j<=3;j++){
            int a=j==1?u:j==2?v:w;
            for(int k=0;k<(j<3?6:3);k++){
                int mask=(1<<k)|(1<<((j+k)%6));
                s[high?63-mask:mask]=a;
                a=cub[a];
            }
        }
        return s;
    }
    // C_e = one third of the mixed terms of the Teichmuller-lifted cube,
    // reduced modulo 3. Distinct triples have coefficient 2 = -1.
    static int C(int[] s,int e,bool linear=false){
        int y=0;
        foreach(var u in terms[e]){
            if(linear&&((bc[u.i]==2?1:0)+(bc[u.j]==2?1:0)+(bc[u.k]==2?1:0)>=2))continue;
            int a=M(M(s[u.i],s[u.j]),s[u.k]);
            y=A(y,u.minus?neg[a]:a);
        }
        return y;
    }
    static int[] reps={3,5,9};
    // Linear rows: C_728, C_726, and C_(728-2h)-B_J C_(728-h), h=1+3^j.
    // Terms containing two A's cancel from each displayed difference.
    static int[] Linear(int[] s,bool drop=true){
        int[] y=new int[22];int cursor=0;
        int constant=C(s,P,drop);
        if(constant>2)throw new Exception();
        y[cursor++]=constant;
        int x=C(s,726,drop);
        for(int i=0;i<6;i++,x/=3)y[cursor++]=x%3;
        for(int j=0;j<3;j++){
            int h=ex[reps[j]];
            x=D(C(s,P-2*h,drop),M(s[63-reps[j]],C(s,P-h,drop)));
            if(j==2){if(idx[x]<0)throw new Exception("contraction");x=idx[x];}
            for(int i=0;i<(j==2?3:6);i++,x/=3)y[cursor++]=x%3;
        }
        return y;
    }
    static int[] Basis(int i){
        int[] y=new int[64];
        return Fill(y,i<6?E(i):0,(i>=6&&i<12)?E(i-6):0,i>=12?E(28*(i-12)):0,false);
    }
    static int Solve(int[] s,int[][] bases,out int[] particular,out List<int[]> space){
        int[,] a=new int[22,16];
        int[] b=Linear(s);
        for(int i=0;i<22;i++)a[i,15]=(3-b[i])%3;
        for(int j=0;j<15;j++){
            foreach(int m in masks)if(bc[m]==2)s[m]=bases[j][m];
            int[] t=Linear(s);
            for(int i=0;i<22;i++)a[i,j]=(t[i]-b[i]+3)%3;
        }
        foreach(int m in masks)if(bc[m]==2)s[m]=0;
        int rank=0;int[] place=new int[15];Array.Fill(place,-1);
        for(int j=0;j<15;j++){
            int pivot=rank;while(pivot<22&&a[pivot,j]==0)pivot++;
            if(pivot==22)continue;
            place[j]=rank;int h=a[pivot,j];
            for(int k=0;k<=15;k++){
                int v=a[rank,k];a[rank,k]=a[pivot,k]*h%3;if(rank!=pivot)a[pivot,k]=v;
            }
            for(int i=0;i<22;i++)if(i!=rank&&a[i,j]!=0){
                int m=3-a[i,j];
                for(int k=0;k<=15;k++)a[i,k]=(a[i,k]+m*a[rank,k])%3;
            }
            rank++;
        }
        particular=new int[64];space=new List<int[]>();
        for(int i=rank;i<22;i++)if(a[i,15]!=0)return -1;
        for(int j=0;j<15;j++)if(place[j]>=0){
            foreach(int m in masks)if(bc[m]==2)particular[m]=A(particular[m],M(a[place[j],15],bases[j][m]));
        }else{
            int[] y=(int[])bases[j].Clone();
            for(int k=0;k<15;k++)if(place[k]>=0){
                int f=(3-a[place[k],j])%3;
                foreach(int m in masks)if(bc[m]==2)y[m]=A(y[m],M(f,bases[k][m]));
            }
            space.Add(y);
        }
        return space.Count;
    }
    // The squares act through their quotient by {+1,-1}.
    // For each quartic orbit visit its least encoded member.
    static int Orbit(bool[] seen,int u,int v,int w){
        int size=0;
        for(int k=0;k<6;k++,u=cub[u],v=cub[v],w=cub[w]){
            for(int j=0;j<182;j++){
                int a=M(u,E(-8*j)),b=M(v,E(-20*j)),c=M(w,E(-56*j));
                int ix=a+Q*(b+Q*idx[c]);
                if(!seen[ix]){seen[ix]=true;size++;}
            }
        }
        return size;
    }
    static long[] hist=new long[17];
    static long totalB,linearCount,weightedLinear,afterC,weightedC,afterSupport,afterNorm,weightedNorm;
    static int[] dot=new int[Q*Q];
    static int Dot(int a,int v){
        int r=0;
        for(;a!=0;a/=3,v/=3)r+=(a%3)*(v%3);
        return r%3;
    }
    static int Value(int[] s,int x){
        int y=s[0];
        if(x!=0)foreach(int m in masks)if(m!=0)y=A(y,M(s[m],E(log[x]*ex[m])));
        if(y>2)throw new Exception("value not in prime field");
        return y;
    }
    static int Matrix(int x,int gamma){
        int a=1,b=0,c=0,d=1;
        for(int j=0;j<6;j++){
            (a,b,c,d)=(A(M(a,x),b),M(a,gamma),A(M(c,x),d),M(c,gamma));
            x=cub[x];gamma=cub[gamma];
        }
        return A(a,d);
    }
    static bool Norms(int[] values){
        int[] r=new int[3],t=new int[Q];
        for(int a=0;a<Q;a++){
            for(int x=0;x<Q;x++)t[x]=dot[a*Q+M(x,x)];
            for(int b=0;b<Q;b++){
                r[0]=r[1]=r[2]=0;
                for(int x=0;x<Q;x++)r[(t[x]+dot[b*Q+x])%3]+=values[x];
                int u=r[0]-r[2],v=r[1]-r[2];
                int n=u*u-u*v+v*v;
                if(n!=0&&n!=Q)return false;
            }
        }
        return true;
    }
    static void Check(int[] s,int mult){
        int[] values=new int[Q];
        int support=0;
        for(int x=0;x<Q;x++){
            int y=Value(s,x);
            values[x]=y==2?-1:y;
            if(y!=0)support++;
        }
        Console.WriteLine("B,A,weight,support: "+string.Join(" ",s[60],s[58],s[54],s[3],s[5],s[9],mult,support));
        if(support!=365)return;
        afterSupport++;
        if(!Norms(values))return;
        afterNorm++;weightedNorm+=mult;
        if(s[60]!=3||s[58]!=0||s[54]!=0||mult!=182)throw new Exception("family");
        for(int x=0;x<Q;x++)if(Value(s,x)!=Matrix(x,3))throw new Exception("trace");
        Console.WriteLine("PASS all 729^2 norms and all 729 forward matrix entries");
    }
    static void Visit(int[] s,List<int[]> space,int k,int mult){
        if(k==space.Count){
            foreach(int x in Linear(s,false))if(x!=0)throw new Exception("full linear equations");
            foreach(int e in eq)if(C(s,e)!=0)return;
            afterC++;weightedC+=mult;
            Check(s,mult);
            return;
        }
        for(int j=0;j<3;j++){
            Visit(s,space,k+1,mult);
            foreach(int m in masks)if(bc[m]==2)s[m]=A(s[m],space[k][m]);
        }
    }
    public static void Run(){
        var watch=System.Diagnostics.Stopwatch.StartNew();
        masks.Clear();eq.Clear();
        Array.Clear(hist,0,hist.Length);
        totalB=linearCount=weightedLinear=afterC=weightedC=afterSupport=afterNorm=weightedNorm=0;
        Field();Terms();
        for(int a=0;a<Q;a++)for(int x=0;x<Q;x++)dot[a*Q+x]=Dot(a,x);
        int[][] basis=new int[15][];
        for(int j=0;j<15;j++)basis[j]=Basis(j);
        bool[] seen=new bool[Q*Q*27];long cover=0;
        for(int index=0;index<seen.Length;index++)if(!seen[index]){
            int u=index%Q,v=index/Q%Q,w=small[index/Q/Q];
            int mult=Orbit(seen,u,v,w);
            cover+=mult;totalB++;
            var s=Fill(new int[64],u,v,w,true);
            s[0]=s[63]=1;
            int d=Solve(s,basis,out int[] point,out List<int[]> space);
            hist[d+1]++;
            if(d<0)continue;
            int count=1;for(int j=0;j<d;j++)count*=3;
            linearCount+=count;weightedLinear+=(long)count*mult;
            foreach(int m in masks)if(bc[m]==2)s[m]=point[m];
            Visit(s,space,0,mult);
        }
        if(cover!=seen.Length||eq.Count!=22||totalB!=13465||hist[0]!=13444||hist[1]!=17||hist[2]!=1||hist[3]!=3)
            throw new Exception("orbit and rank audit");
        if(linearCount!=47||weightedLinear!=13247||afterC!=3||weightedC!=286||afterSupport!=1)
            throw new Exception("screening totals");
        if(afterNorm!=1||weightedNorm!=182)throw new Exception("unexpected survivors");
        Console.WriteLine("support reps="+afterSupport+" norms reps="+afterNorm+" weighted norms="+weightedNorm+" frequency orbits="+eq.Count);
        Console.WriteLine("B reps="+totalB+" linear dimensions from -1: "+string.Join(" ",hist));
        Console.WriteLine("linear="+linearCount+" weighted="+weightedLinear+" cubes="+afterC+" weighted="+weightedC+" seconds="+watch.Elapsed.TotalSeconds);
    }
}
