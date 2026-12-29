// Complementary-colour check. Build with Add-Type under PowerShell 7 (.NET 8+).
using System;
using System.IO;
using System.IO.Compression;
using System.Collections.Generic;
using System.Numerics;
using System.Runtime.CompilerServices;
using System.Threading.Tasks;
using System.Threading;
using System.Security.Cryptography;
public static class RankCheck {
    const ulong One=0x1111111111111111UL, Hi=One*8;
    const ulong Step=1UL<<60;
    static readonly int[,] B=new int[12,12];
    static RankCheck(){
        for(int i=0;i<=11;i++){
            B[i,0]=1;
            for(int j=1;j<=i;j++) B[i,j]=B[i-1,j]+B[i-1,j-1];
        }
    }
    // Labels are the least (renumbered) live vertex in a component.
    // All nibbles of the same colour change in parallel.
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static ulong Link(ulong w,int a,int b,out ulong inc) {
        ulong x=(w>>a)&15, y=(w>>b)&15;
        if(x==y) {inc=Step;return w;}
        inc=0;
        ulong t=w^(Math.Max(x,y)*One);
        ulong same=~(((t&~Hi)+7*One)|t|(~Hi))>>3;
        return w^((same&One)*(x^y)&(Step-1));
    }
    struct Cell { public ulong r,b; public int count; }
    sealed class Layer {
        public Cell[] list=new Cell[4096];
        int[] slot=new int[8192], used=new int[4096];
        public int n;
        public void Clear(){
            for(int i=0;i<n;i++) slot[used[i]]=0;
            n=0;
        }
        void Grow(){
            Cell[] old=list;
            int size=old.Length;
            list=new Cell[2*size]; slot=new int[4*size];used=new int[2*size];
            n=0;
            for(int j=0;j<size;j++) Add(old[j].r,old[j].b,old[j].count);
        }
        [MethodImpl(MethodImplOptions.AggressiveInlining)]
        public void Add(ulong r,ulong b,int count){
            if(n==list.Length) Grow();
            ulong h=unchecked((r*0x9e3779b185ebca87UL)^(b*0xc2b2ae3d27d4eb4fUL));
            h=unchecked((h^(h>>29))*0x165667b19e3779f9UL);
            int k=(int)(h>>32)&(slot.Length-1);
            while(true){
                int j=slot[k]-1;
                if(j<0){
                    list[n]=new Cell{r=r,b=b,count=count};
                    used[n]=k;slot[k]=++n;
                    return;
                }
                if(list[j].r==r && list[j].b==b){
                    list[j].count+=count;return;
                }
                k=(k+1)&(slot.Length-1);
            }
        }
    }
    sealed class Graph {
        public int n,m,d,r,idx;
        public int[] adj;
        public byte[] sets;
    }
    // A test is coded by three bits, in order X, U, I.
    [MethodImpl(MethodImplOptions.AggressiveInlining)]
    static int Test(int a,int b,int c,int d){
        if(a==b) return c==d?3:1;
        if(c==d) return 2;
        return ((a==c&&b==d)||(a==d&&b==c))?4:0;
    }
    static int Code(int pat,int l,int i) {
        int a=pat&15,b=(pat>>4)&15,c=(pat>>8)&15,d=(pat>>12)&15;
        if(l==3) return i==0?Test(a,b,a,c):i==1?Test(b,a,b,c):Test(c,a,c,b);
        return i==0?Test(a,b,c,d):i==1?Test(a,c,b,d):Test(a,d,b,c);
    }
    class Totals {
        public long[] graphs=new long[11], triples=new long[11], quads=new long[11], sets=new long[11], work=new long[11], zeros=new long[4], sums=new long[4], max=new long[4];
        public void Merge(Totals t){
            for(int i=1;i<=10;i++){ graphs[i]+=t.graphs[i];triples[i]+=t.triples[i];quads[i]+=t.quads[i];sets[i]+=t.sets[i];work[i]+=t.work[i]; }
            for(int i=0;i<4;i++){zeros[i]+=t.zeros[i];sums[i]+=t.sums[i];max[i]=Math.Max(max[i],t.max[i]);}
        }
    }
    sealed class Check {
        readonly Layer left=new Layer(),right=new Layer();
        readonly int[] label=new int[16],term=new int[4],xx=new int[20],yy=new int[20];
        readonly ulong[] keep=new ulong[20];
        readonly long[] vals=new long[3*4*12], reference=new long[3*4*12];
        readonly int[] par=new int[32];
        public Totals stats=new Totals();
        // Give the terminals the lowest labels. Process incident edges before
        // discarding a site. Among remaining vertices prefer a narrow boundary.
        void Order(Graph g,int l) {
            uint remaining=(1U<<g.n)-1, interior=remaining,live=0;
            for(int j=0;j<l;j++){label[term[j]]=j;interior^=1U<<term[j];}
            int[] seq=new int[16];
            for(int k=g.n-1;k>=l;k--){
                int best=99999,v=-1;
                for(uint a=interior;a!=0;a&=a-1){
                    int i=BitOperations.TrailingZeroCount(a);
                    uint p=(uint)g.adj[i]&remaining;
                    int value=32*BitOperations.PopCount((live|p)&~(1U<<i))+2*BitOperations.PopCount(p&~live)+BitOperations.PopCount(p);
                    if(value<best){best=value;v=i;}
                }
                label[v]=k;seq[k]=v;
                remaining^=1U<<v;interior^=1U<<v;
                live=(live|(uint)g.adj[v])&remaining;
            }
            for(int j=0;j<l;j++)seq[j]=term[j];
            int e=0;
            for(int i=g.n-1;i>=0;i--){
                for(uint a=(uint)g.adj[seq[i]];a!=0;a&=a-1){
                    int j=label[BitOperations.TrailingZeroCount(a)];
                    if(j<i){xx[e]=4*i;yy[e]=4*j;keep[e++]=ulong.MaxValue;}
                }
                if(e>0 && i>=l) keep[e-1]&=~(15UL<<(4*i));
            }
            if(e!=g.m)throw new Exception("Edge order");
        }
        [MethodImpl(MethodImplOptions.AggressiveInlining)]
        static void Add(long[] v,int i,int r,int b,int nu,int cnt){
            int X=r&1,U=(r>>1)&1,I=r>>2,Y=b&1,V=(b>>1)&1,J=b>>2;
            int C=(X-Y)*(U-V),P=I+J,T=I*Y+J*X,S=I*V+J*U;
            int j=(i*48)+nu;
            v[j]+=cnt*(C-T); v[j+12]+=cnt*(C-S);
            v[j+24]+=cnt*(2*P-C-T); v[j+25]+=cnt*(C+T);
            v[j+36]+=cnt*(2*P-C-S); v[j+37]+=cnt*(C+S);
        }
        void Evaluate(Graph g,int l,int mask){
            Layer a=left,b=right;
            a.Clear();
            a.Add(0x00dcba9876543210UL,0x00dcba9876543210UL,1);
            for(int i=0;i<g.m;i++){
                b.Clear();int x=xx[i],y=yy[i];ulong f=keep[i];
                for(int j=0;j<a.n;j++){
                    Cell s=a.list[j];ulong inc;
                    ulong t=Link(s.r,x,y,out inc);
                    b.Add((t+inc)&f,s.b&f,s.count);
                    if(i==0)continue; // colour reversal
                    t=Link(s.b,x,y,out inc);
                    b.Add((s.r+inc)&f,t&f,s.count);
                }
                Layer tmp=b;b=a;a=tmp;
            }
            int seen=0;
            for(int j=0;j<a.n;j++){
                Cell s=a.list[j];
                int nu=(int)(s.r>>60);
                if(nu>g.r) throw new Exception("Nullity");
                seen+=s.count;
                for(int i=0;i<3;i++) if((mask&(1<<i))!=0)
                    Add(vals,i,Code((int)s.r,l,i),Code((int)s.b,l,i),nu,s.count);
            }
            if(seen!=(1<<(g.m-1))) throw new Exception("Colour multiplicity");
        }
        int Root(int i){while(par[i]!=i)i=par[i];return i;}
        // Check all ordered colourings by plain union and direct, unsymmetrized
        // event products. No state merging or colour reversal in this check.
        void Brute(Graph g,int l,int mask){
            Array.Clear(reference);
            for(int f=0;f<(1<<g.m);f++){
                for(int i=0;i<32;i++)par[i]=i;
                int nu=0;
                for(int i=0;i<g.m;i++){
                    int s=((f>>i)&1)*16, x=Root(s+xx[i]/4),y=Root(s+yy[i]/4);
                    if(x==y)nu++;else par[y]=x;
                }
                for(int j=0;j<3;j++)if((mask&(1<<j))!=0){
                    int a=0,b=j+1,c=j==0?2:1,d=j==2?2:3;
                    if(l==3){a=c=j;b=j==0?1:0;d=j==2?1:2;}
                    int A=Root(a),B=Root(b),C=Root(c),D=Root(d);
                    int X=A==B?1:0,U=C==D?1:0;
                    int Y=Root(16+a)==Root(16+b)?1:0,V=Root(16+c)==Root(16+d)?1:0;
                    int I=A!=B&&((A==C&&B==D)||(A==D&&B==C))?1:0;
                    int cov=X*(U-V);
                    int k=48*j+nu;
                    reference[k]+=cov-I*Y;reference[k+12]+=cov-I*V;
                    reference[k+24]+=2*I-cov-I*Y;reference[k+25]+=cov+I*Y;
                    reference[k+36]+=2*I-cov-I*V;reference[k+37]+=cov+I*V;
                }
            }
            for(int i=0;i<144;i++)if(vals[i]!=reference[i])
                throw new Exception($"Reference mismatch in core {g.idx}, position {i}: {vals[i]}, {reference[i]}");
        }
        // Second computation. Keep a rollback forest for each colour. The
        // six upper-triangular bits encode equality of the four terminal labels.
        readonly int[] endpointsA=new int[20],endpointsB=new int[20], bits=new int[32];
        readonly int[] histogram=new int[11*4096], touched=new int[11*4096];
        int used;
        static readonly int[] eq=new int[]{0,0,0,1,0,2,8,11,0,4,16,21,32,38,56,63};
        void Walk(int k,int red,int blue,int nu){
            if(k<0){
                int where=(nu<<12)|(red<<6)|blue;
                if(histogram[where]++==0)touched[used++]=where;
                return;
            }
            int a=endpointsA[k],b=endpointsB[k];
            int x=Root(a),y=Root(b);
            if(x==y) Walk(k-1,red,blue,nu+1);
            else{
                int old=bits[x];
                par[y]=x;bits[x]|=bits[y];
                Walk(k-1,red|eq[bits[x]],blue,nu);
                bits[x]=old;par[y]=y;
            }
            x=Root(a+16);y=Root(b+16);
            if(x==y) Walk(k-1,red,blue,nu+1);
            else{
                int old=bits[x];
                par[y]=x;bits[x]|=bits[y];
                Walk(k-1,red,blue|eq[bits[x]],nu);
                bits[x]=old;par[y]=y;
            }
        }
        static bool Equal(int p,int a,int b){
            if(a==b)return true;
            if(a>b){int t=a;a=b;b=t;}
            int j=a==0?b-1:a==1?b+1:5;
            return ((p>>j)&1)!=0;
        }
        public void Rollback(Graph g,int l,int mask){
            Array.Clear(reference);
            for(int i=0;i<32;i++){par[i]=i;bits[i]=0;}
            for(int i=0;i<l;i++)bits[term[i]]=bits[16+term[i]]=1<<i;
            int m=0;
            for(int i=0;i<g.n;i++)for(int j=0;j<i;j++)if((g.adj[i]&(1<<j))!=0){
                endpointsA[m]=i;endpointsB[m++]=j;
            }
            // Fix the last edge red, then restore the reverse at scoring time.
            int end=endpointsA[m-1],start=endpointsB[m-1];
            par[end]=start;bits[start]|=bits[end];used=0;
            Walk(m-2,eq[bits[start]],0,0);
            int seen=0;
            for(int i=0;i<used;i++){
                int e=touched[i],mult=histogram[e];
                seen+=mult;histogram[e]=0;
                for(int s=0;s<2;s++){
                    int r=(e>>(6*s))&63,b=(e>>(6-6*s))&63;
                    for(int j=0;j<3;j++)if((mask&(1<<j))!=0){
                        int A=0,B=j+1,C=j==0?2:1,D=j==2?2:3;
                        if(l==3){A=C=j;B=j==0?1:0;D=j==2?1:2;}
                        int X=Equal(r,A,B)?1:0,U=Equal(r,C,D)?1:0;
                        int Y=Equal(b,A,B)?1:0,V=Equal(b,C,D)?1:0;
                        int I=X==0&&((Equal(r,A,C)&&Equal(r,B,D))||(Equal(r,A,D)&&Equal(r,B,C)))?1:0;
                        int c=X*(U-V);
                        int off=48*j+(e>>12);
                        reference[off]+=mult*(c-I*Y);reference[off+12]+=mult*(c-I*V);
                        reference[off+24]+=mult*(2*I-c-I*Y);reference[off+25]+=mult*(c+I*Y);
                        reference[off+36]+=mult*(2*I-c-I*V);reference[off+37]+=mult*(c+I*V);
                    }
                }
            }
            if(seen!=(1<<(g.m-1)))throw new Exception("Leaf count");
            for(int i=0;i<144;i++)if(vals[i]!=reference[i])
                throw new Exception($"Forest mismatch in core {g.idx}, position {i}: {vals[i]}, {reference[i]}");
        }
        public void Run(Graph g,bool brute,bool cross){
            int r=g.r;
            stats.graphs[r]++;
            for(int z=0;z<g.sets.Length;z+=3){
                int mask=g.sets[z];
                term[0]=g.sets[z+1]>>4;term[1]=g.sets[z+1]&15;
                term[2]=g.sets[z+2]>>4;term[3]=g.sets[z+2]&15;
                int l=term[3]==15?3:4;
                stats.sets[r]++; stats.work[r]+=1L<<(g.m-1);
                Order(g,l);Array.Clear(vals);Evaluate(g,l,mask);
                if(brute) Brute(g,l,mask);
                if(cross) Rollback(g,l,mask);
                for(int j=0;j<3;j++) if((mask&(1<<j))!=0){
                    if(l==3)stats.triples[r]++;else stats.quads[r]++;
                    int degree=r<=6?7:11;
                    for(int h=0;h<4;h++)for(int k=0;k<=degree;k++){
                        long t=0;
                        for(int a=0;a<=k;a++)t+=vals[48*j+12*h+a]*B[degree-a,k-a];
                        if(t<0)throw new Exception($"Negative {g.idx} {z} {j} {h} {k}: {t}");
                        if(t==0)stats.zeros[h]++;
                        stats.sums[h]+=t;stats.max[h]=Math.Max(stats.max[h],t);
                    }
                }
            }
        }
    }
    static List<Graph> Read(byte[] data,int limit){
        var list=new List<Graph>();
        int offset=0;
        while(offset<data.Length){
            int n=data[offset++],m=data[offset++],d=data[offset++],r=m-n+1;
            if(r>limit)break;
            if(r<1||r>10||n>14||m>19||d>4|| (r>6&&m>16))throw new Exception("Out of range");
            Graph g=new Graph{n=n,m=m,d=d,r=r,idx=list.Count,adj=new int[n]};
            for(int i=0;i<m;i++){
                int e=data[offset++],a=e>>4,b=e&15;
                if(a>=b||b>=n||(g.adj[a]&(1<<b))!=0)throw new Exception("Non-simple");
                g.adj[a]|=1<<b;g.adj[b]|=1<<a;
            }
            for(int v=0;v<n;v++){
                if(v>=n-d ? BitOperations.PopCount((uint)g.adj[v])!=2 : BitOperations.PopCount((uint)g.adj[v])<3) throw new Exception("Degree");
                int all=((1<<n)-1)^(1<<v),seen=0,t=all&(-all);
                while(t!=0){ int i=BitOperations.TrailingZeroCount((uint)t);seen|=1<<i;t=(t|g.adj[i])&all&~seen;}
                if(seen!=all)throw new Exception("Cut");
            }
            int start=offset;
            while(data[offset]!=0)offset+=3;
            g.sets=data[start..offset];offset++;
            int want=0;
            for(int s=0;s<(1<<n);s++){
                int num=BitOperations.PopCount((uint)s);
                if((num==3||num==4)&&(s>>(n-d))==((1<<d)-1))want++;
            }
            if(want*3!=g.sets.Length)throw new Exception("Set count");
            var seenSets=new HashSet<int>();
            for(int i=0;i<g.sets.Length;i+=3){
                int a=g.sets[i+1]>>4,b=g.sets[i+1]&15,c=g.sets[i+2]>>4,e=g.sets[i+2]&15;
                int s=(1<<a)|(1<<b)|(1<<c)|(e==15?0:1<<e);
                if(g.sets[i]!=7||a>=b||b>=c||c>=e||s>=(1<<n)||(s>>(n-d))!=((1<<d)-1)||!seenSets.Add(s))
                    throw new Exception("Set membership");
            }
            list.Add(g);
        }
        return list;
    }
    public static void Run(string file,int workers,int limit,int bruteThrough,int sample){
        if(limit<1||limit>10)throw new ArgumentException("Limit");
        var t=System.Diagnostics.Stopwatch.StartNew();
        var buffer=new MemoryStream();
        using(var raw=File.OpenRead(file))using(var z=new GZipStream(raw,CompressionMode.Decompress)) z.CopyTo(buffer);
        var bytes=buffer.ToArray();
        Console.WriteLine("Data SHA-256 "+Convert.ToHexString(SHA256.HashData(bytes)).ToLowerInvariant());
        var list=Read(bytes,limit);
        Totals all=new Totals();
        Console.Error.WriteLine("Read "+list.Count+" cores");
        int count=0;
        Parallel.ForEach(list,new ParallelOptions{MaxDegreeOfParallelism=workers},()=>new Check(),
        (g,state,check)=>{
            bool b=g.r<=bruteThrough || (sample>0 && g.idx%sample==0);
            check.Run(g,b,sample<0);
            int done=Interlocked.Increment(ref count);
            if(done%10000==0)Console.Error.WriteLine($"{done} cores after {t.Elapsed.TotalSeconds:F1} s");
            return check;
        },check=>{lock(all)all.Merge(check.stats);});
        for(int r=1;r<=limit;r++)if(all.graphs[r]!=0)Console.WriteLine($"{r} {all.graphs[r]} {all.triples[r]} {all.quads[r]} {all.sets[r]} {all.work[r]}");
        for(int j=0;j<4;j++)Console.WriteLine($"Margin {j}: zeros {all.zeros[j]}, sum {all.sums[j]}, max {all.max[j]}");
        Console.Error.WriteLine($"Finished in {t.Elapsed.TotalSeconds:F1} s.");
    }
}
