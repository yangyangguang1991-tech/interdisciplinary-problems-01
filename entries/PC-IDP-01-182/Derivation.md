# Connectivity coefficients at cover size five

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-182](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-182)

The targets are $\Gamma-PY\succeq0$ and $\Gamma-RY\succeq0$ coefficientwise for vertex covers of size at most five with arbitrary marks.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

## Reduction to the finite cover calculation
First contract doubled edges in both colors and delete absent edges. A doubled cycle or a required loop contributes zero. Parallel weights enter through their sum, so substitution back preserves coefficient signs. The image of the cover remains a cover. If a tested pair is already identified both differences vanish. If the two pairs become the same, the crossing mass is the mass of failure of that test and both differences vanish. For a shared endpoint use three terminals with single-pair masses $X_1,X_2,X_3$ in order $01,02,12$, separated and connected masses $D,C$, and $N=DC-\sum_{i<j} X_iX_j$. Then $P=X_1+C$, $R=X_2+C$, $Y=X_3$. Substitution gives $N+X_2X_3$ and $N+X_1X_3$.

Unmarked exterior vertices of degree at most one contribute common factors. Replace a degree-two unmarked vertex with weights $x,y$ by one edge of weight $xy/(1+x+y)$ and factor out $1+x+y$ in every partition mass. In a quadratic test the factors become $(xy)^i(1+x+y)^{2-i}$ for $i=0,1,2$. An isolated mark makes the comparison trivial. Move a leaf mark with incident weight $w$ to its neighbor. For a leaf in the first pair the enlarged quantities are $w(1+w)\Gamma,wY,wP,(1+w)R$. Thus the differences become $w\Gamma+w^2(\Gamma-PY)$ and $w(1+w)(\Gamma-RY)$. In the three-point test moving terminal zero gives $N'=w((1+w)N+X_1 X_2)$ when labels remain distinct, and zero if the neighbor is another mark. These formulas follow by conditioning on the leaf edge.

For a square-free support assign every edge one color. With connection indicators $U,V$ and crossing indicators $Y$, twice the first difference is the sum over acyclic assignments of

$$
 (U_r-U_b)(V_r-V_b)-U_rY_b-U_bY_r .
$$

For the second interchange $U,V$. A connected color makes this expression nonnegative. The three-terminal defect likewise requires at least four components in total for a negative term. Hence only edge counts at most $2(k+m)-4$ need testing with $k$ cover vertices and $m$ outside vertices. Direct edges cost one and each exterior vertex of degree $s$ costs $s-2$ against budget $2k-4$. Only marked vertices may have cost zero. Indeed if $e$ is the size of the support, a two-forest coloring on $k+m$ vertices has exactly $2(k+m)-e$ components in the two colors combined. A negative term requires that each color be disconnected. Consequently $e-2m\le2k-4$ even before the costs are distributed. This also bounds the number of unmarked exterior vertices, each of which now costs at least one.

For each base list choose direct pairs without repetition and a multiset of neighborhoods of size at least three. Start with two discrete partitions of the cover. For each neighborhood choose every red subset and its blue complement. Reject if a color repeats a block among its selected neighbors, otherwise merge the selected blocks. Direct edges merge two blocks in one color only. Add counts for identical ordered partition pairs. Since no forgotten vertex has any unprocessed incident edge, precisely these data determine future cycles. Mark masks are either distinct singleton cover positions or separate exterior vertices, even for equal nonsingleton masks. Keep the identity of each marked vertex through the mergers. Test all mark representatives modulo cover permutations and the allowed pair symmetries, retaining all base lists so relative placements are preserved.

At $k=5$ the base counts by cost are $1,20,205,1441,7835,35209,136356$. The mark counts for three labels are $35,60,81,70,51,29,14$ and for four $101,209,357,363,333,213,135$. Sum the convolution through cost six to obtain $9918506$ and $31709567$ tests. A cover of smaller size can be enlarged to five with isolated vertices without affecting the masses. The sign results use the enumeration below. Auxiliary negative coefficients in its output refer to separate tests. The assertions for the two connectivity differences and the three-terminal defect remain in force. Counting the lists independently checks coverage totals, while the two-partition recursion computes the signs.

## Sign and size of a coloring

For the first difference, expanding twice the coefficient of $\Gamma$ and interchanging the two colors gives the product of the two indicator differences. Likewise twice the coefficient of $PY$ is the sum of the two mixed terms. When red is connected the product is $(1-U_b)(1-V_b)$ and $Y_b$ can be one only if both factors equal one. Hence such a coloring cannot give a negative term. For the defect $N$, a negative term would require a single-pair event in both colors, so again neither can be connected. This explains why the same cost bound is valid for the shared-endpoint reduction. The reduction is an induction on support size with the three-terminal defect handled first. It retains individual marked exterior vertices even when their neighborhoods agree.

## Exhaustive calculation for 5 covering vertices

Save the C# block as `CoverCounts.cs` and run the command block in the same directory in a fresh PowerShell 7 session. Checked integer arithmetic makes an overflow an error. The program stops on a failed sign or counting test.

~~~powershell
Add-Type -Path ./CoverCounts.cs -CompilerOptions '/optimize','/checked'
[CoverCounts]::Run(5)
~~~

~~~csharp
using System;
using System.Collections.Generic;
using System.Diagnostics;
public static class CoverCounts {
  struct Term {
    public int cell, count;
    public Term(int a,int b){cell=a;count=b;}
  }
  class Base {
    public Term[] vec;
    public int[] parts;
    public Base(Term[] v,int[] x){vec=v;parts=x;}
  }
  static int k,lim,n,d;
  static int[] pc,low,rank;
  static int[][] block,join;
  static List<int[]> perm;
  static List<Base>[] bases;
  static List<int>[] cells;
  static int[][] states;
  static int[] msk=new int[4],red=new int[4],blue=new int[4];
  static int[] left,right,cap,capB;
  static int arity,active;
  static long[] all,orbits,checks,pos,otherPos,otherNeg;
  static long[] sums,otherSum,capPos,capSum,capNeg;
  static long maxabs;
  static int otherEx;
  static long[] inner;
  static void Ensure(bool test){if(!test) throw new Exception("test failed");}
  // Partitions are restricted growth strings, ordered by first occurrence.
  static void Parts(int i,int b,int[] a,List<int[]> L){
    if(i==k){L.Add((int[])a.Clone());return;}
    for(int j=0;j<=b;j++){a[i]=j;Parts(i+1,Math.Max(b,j+1),a,L);}
  }
  static void Permutations(int i,int seen,int[] x){
    if(i<k){
      for(int j=0;j<k;j++) if((seen&(1<<j))==0){
        x[i]=1<<j;Permutations(i+1,seen|x[i],x);
      }
    }else{
      int[] p=new int[lim];
      for(int s=1;s<lim;s++)p[s]=p[s&(s-1)]|x[low[s]];
      perm.Add(p);
    }
  }
  static int Encode(int[] a) {
    int t=0;
    for(int i=0;i<a.Length;i++) t=t*8+a[i];
    return t;
  }
  static void Prepare(){
    lim=1<<k;d=2*k-4;
    pc=new int[lim];low=new int[lim];
    for(int i=1;i<lim;i++){
      pc[i]=pc[i>>1]+(i&1);low[i]=(i&1)==1?0:1+low[i>>1];
    }
    perm=new List<int[]>();Permutations(0,0,new int[k]);
    var L=new List<int[]>();Parts(0,0,new int[k],L);n=L.Count;
    block=L.ToArray();rank=new int[n];join=new int[n][];
    var ids=new Dictionary<int,int>();
    for(int i=0;i<n;i++){
      ids[Encode(block[i])]=i;
      rank[i]=k-1;
      foreach(int t in block[i])rank[i]=Math.Min(rank[i],k-1-t);
    }
    Ensure(rank[n-1]==0);
    for(int i=0;i<n;i++){
      join[i]=new int[lim];
      for(int a=0;a<lim;a++){
        if(pc[a]<=1){join[i][a]=i;continue;}
        int seen=0;
        for(int j=0;j<k;j++)if((a&(1<<j))!=0)seen|=1<<block[i][j];
        if(pc[seen]<pc[a]){join[i][a]=-1;continue;}
        int[] g=new int[k+1],v=new int[k];int b=0;
        for(int j=0;j<k;j++){
          int u=block[i][j];if((seen&(1<<u))!=0)u=k;
          if(g[u]==0)g[u]=++b;
          v[j]=g[u]-1;
        }
        join[i][a]=ids[Encode(v)];
        Ensure(rank[join[i][a]]==rank[i]+pc[a]-1);
      }
    }
    left=new int[n*n];right=new int[n*n];cap=new int[n*n];capB=new int[n*n];
    states=new int[d+1][];bases=new List<Base>[d+1];cells=new List<int>[d+1];
    for(int i=0;i<=d;i++){
      bases[i]=new List<Base>();cells[i]=new List<int>();states[i]=new int[n*n];
    }
    states[0][n*n-1]=1;
    AddBase(0,0,1,new int[d]);
    int[] freq=new int[n*n];int terms=0;
    for(int r=0;r<=d;r++){
      foreach(var b in bases[r])foreach(var t in b.vec){
        freq[t.cell]|=1<<r;terms++;
      }
    }
    for(int a=0;a<=d;a++){
      for(int i=0;i<n*n;i++)if((freq[i]&((1<<(d-a+1))-1))!=0)cells[a].Add(i);
      Console.WriteLine("budget {0} bases {1} cells for marks {2}",a,bases[a].Count,cells[a].Count);
    }
    Console.WriteLine("partitions {0} sparse terms {1}",n,terms);
  }
  // Direct cover edges appear at most once. Unmarked centers have
  // degree >=3 and may repeat. Keep ordered (red,blue) states in the DP.
  static void AddBase(int depth,int cost,int first,int[] arr){
    int[] v=states[depth];var outv=new List<Term>();
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
      int f=v[i*n+j];Ensure(f==v[j*n+i]);
      if(f!=0)outv.Add(new Term(i*n+j,i==j?f:2*f));
    }
    int[] a=new int[depth];Array.Copy(arr,a,depth);
    bases[cost].Add(new Base(outv.ToArray(),a));
    if(cost==d)return;
    int[] u=states[depth+1];
    for(int s=first;s<lim;s++){
      int z=pc[s],h=z==2?1:z-2;
      if(z<2 || cost+h>d)continue;
      Array.Clear(u,0,u.Length);
      for(int b=s;;b=(b-1)&s){
        if(z>2 || b==s || b==0){
          for(int i=0;i<n;i++){
            int ii=join[i][b];if(ii<0)continue;
            for(int j=0;j<n;j++){
              int t=v[i*n+j];if(t==0)continue;
              int jj=join[j][s^b];
              if(jj>=0)u[ii*n+jj]+=t;
            }
          }
        }
        if(b==0)break;
      }
      arr[depth]=s;
      AddBase(depth+1,cost+h,z==2?s+1:s,arr);
    }
  }
  static int Color(int p,int i,int j,int [] m,int [] t){
    if(pc[m[i]]==1)t[i]=low[m[i]];
    if(pc[m[j]]==1)t[j]=low[m[j]];
    return t[i]>=0 && t[j]>=0 && block[p][t[i]]==block[p][t[j]]?1:0;
  }
  static int Flag(int p,int[] t){
    int s=Color(p,0,1,msk,t);
    if(arity==3)return s+2*Color(p,0,2,msk,t)+4*Color(p,1,2,msk,t);
    s+=2*Color(p,2,3,msk,t);
    if(s==0 && ((Color(p,0,2,msk,t)&Color(p,1,3,msk,t))!=0 ||
                  (Color(p,0,3,msk,t)&Color(p,1,2,msk,t))!=0))return 8;
    for(int a=0;a<2;a++)for(int b=2;b<4;b++)
      if(Color(p,a,b,msk,t)!=0)return s+4;
    return s;
  }
  // Sum the two oriented coefficient tests together. Thus each
  // result is twice the requested coefficient.
  static int lsum,rsum,csum,dsum;
  static void Extend(int z,int i,int j){
    if(z==arity){
      int a=Flag(i,red),b=Flag(j,blue);
      lsum+=((a&1)-(b&1))*(((a>>1)&1)-((b>>1)&1));
      if(arity==3){
        if((a==4 && b==0)||(a==0 && b==4))csum++;
        if((a==7 && b==0)||(a==0 && b==7))rsum++;
        if(a>0 && a<7 && b>0 && b<7 && a!=b)rsum--;
      }else{
        if(a==8) {csum+=b&1;dsum+=(b>>1)&1;}
        if(b==8) {csum+=a&1;dsum+=(a>>1)&1;}
        if((a==1 && b==2)||(a==2 && b==1))rsum++;
        if((a==0 && b==3)||(a==3 && b==0))rsum--;
      }
      return;
    }
    int a0=msk[z];
    if(pc[a0]==1){Extend(z+1,i,j);return;}
    for(int b0=a0;;b0=(b0-1)&a0){
      int i0=join[i][b0],c0=a0^b0,j0=join[j][c0];
      if(i0>=0 && j0>=0){
        red[z]=b0==0?-1:low[b0];
        blue[z]=c0==0?-1:low[c0];
        Extend(z+1,i0,j0);
      }
      if(b0==0)break;
    }
  }
  static int Two(int a,int b){return Math.Min(a,b)*lim+Math.Max(a,b);}
  static int Key(int a,int b,int c,int e){
    if(arity==3)return a*lim*lim+Two(b,c);
    int x=Two(a,b),y=Two(c,e);
    return Math.Min(x,y)*lim*lim+Math.Max(x,y);
  }
  static void Test(){
    foreach(int idx in cells[active]){
      lsum=rsum=csum=dsum=0;Extend(0,idx/n,idx%n);
      left[idx]=lsum;right[idx]=rsum;cap[idx]=arity==3?csum-rsum:lsum-csum;capB[idx]=lsum-dsum;
    }
    for(int r=0;r<=d-active;r++)foreach(var b in bases[r]){
      long l=0,h=0,c=0,c2=0;
      foreach(Term t in b.vec){
        l+=(long)t.count*left[t.cell];
        h+=(long)t.count*right[t.cell];
        c+=(long)t.count*cap[t.cell];if(arity==4)c2+=(long)t.count*capB[t.cell];
      }
      if(l<0 || ((l|h|c|c2)&1L)!=0)throw new Exception("sign or parity "+l+","+h);
      int j=r+active;
      checks[j]++;if(l>0)pos[j]++;
      if(h>0)otherPos[j]++;
      if(arity==4)c=Math.Min(c,c2);
      Ensure(h>=0 && (c>=0 || (k==5 && arity==3)));
      if(c<0){if(capNeg[j]++==0)Console.WriteLine("cap "+(c/2)+" marking "+String.Join(",",msk)+" base "+String.Join(",",b.parts));}
      if(arity==4 && pc[msk[0]]+pc[msk[1]]+pc[msk[2]]+pc[msk[3]]==4){
        long fact=k==5?15:3;
        inner[0]+=fact;inner[1]+=fact*(l/2);inner[2]+=fact*(c/2);inner[3]+=fact*(h/2);
      }
      if(c>0)capPos[j]++;capSum[j]+=c/2;
      if(h<0){
        otherNeg[j]++;
        if(otherEx++==0)
          Console.WriteLine("First auxiliary negative {0} marks {1} base {2}",
            h/2,String.Join(",",msk),String.Join(",",b.parts));
      }
      sums[j]+=l/2;otherSum[j]+=h/2;
      maxabs=Math.Max(maxabs,Math.Max(Math.Abs(l),Math.Abs(h))/2);
    }
  }
  static void Marks(int i,int cost){
    if(i<arity){
      for(int x=1;x<lim;x++){
        int c=cost+Math.Max(pc[x]-2,0);if(c>d)continue;
        if(pc[x]==1){
          bool repeat=false;
          for(int j=0;j<i;j++)if(msk[j]==x)repeat=true;
          if(repeat)continue;
        }
        msk[i]=x;Marks(i+1,c);
      }
      return;
    }
    int a=msk[0],b=msk[1],u=msk[2],v=msk[3];
    int key=Key(a,b,u,v);
    if(arity==3?b>u:a>b || u>v || Two(a,b)>Two(u,v))return;
    all[cost]++;
    foreach(int[] p in perm)if(Key(p[a],p[b],p[u],p[v])<key)return;
    active=cost;orbits[cost]++;
    Test();
  }
  public static void Run(int cover){
    Ensure(cover>=4 && cover<=5);k=cover;inner=new long[4];Prepare();
    for(arity=3;arity<=4;arity++){
      all=new long[d+1];orbits=new long[d+1];checks=new long[d+1];
      pos=new long[d+1];capNeg=new long[d+1];capPos=new long[d+1];capSum=new long[d+1];sums=new long[d+1];otherPos=new long[d+1];
      otherNeg=new long[d+1];otherSum=new long[d+1];maxabs=0;otherEx=0;
      Array.Clear(msk,0,4);
      Marks(0,0);
      Console.WriteLine("query size {0}, max abs {1}",arity,maxabs);
      Console.WriteLine("cost marks orbits checks positive sum auxPositive auxNegative auxSum capPos capSum capNegative");
      for(int j=0;j<=d;j++){
        long count=0;for(int t=0;t<=j;t++)count+=orbits[t]*bases[j-t].Count;
        Ensure(count==checks[j]);
        Console.WriteLine(String.Join(" ",new long[]{j,all[j],orbits[j],checks[j],pos[j],sums[j],otherPos[j],otherNeg[j],otherSum[j],capPos[j],capSum[j],capNeg[j]}));
      }
    }
    Console.WriteLine("core totals "+String.Join(" ",inner));
    Console.WriteLine("PASS connectivity coefficients on cover "+k);
  }
}
~~~

[Source notes and prior work](references.md)

## Counting conventions

All component bounds include isolated vertices in each color. If two marks coalesce in the three-mark problem, separation is impossible and at most one pair-only mass is nonzero, giving zero defect. An assignment with a negative principal score requires both forests to be disconnected. Thus for cover size $k$ and $m$ additional vertices its total edge multiplicity is at most $2(k+m)-4$. Distinct exterior vertices may have equal neighborhoods, while a repeated singleton representing the same cover vertex is excluded. A placement tally weighted by orbit sizes must be distinguished from the number of executed representatives.
