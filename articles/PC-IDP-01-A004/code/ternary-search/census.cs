using System;
using System.Collections.Generic;
using System.Numerics;
// PowerShell 7: Add-Type -Path (Resolve-Path work/r22eight-243.cs) -CompilerOptions '/optimize'
// Then call [Fast243]::Run(); [Fast243]::Phases() in this order.
// x=t^i uses base-3 coefficients in F3[t]/(t^5-t+1).
// Records are a,b,c,d,e,f,multiplicity for the exponents 4,10,13,31,1,0.
public static class Fast243 {
    public static string Prefix="work/r22eight-";
    const int Q=243;
    static int Add(int a,int b){
        int s=0;
        for(int p=1;p<Q;p*=3,a/=3,b/=3)s+=p*((a%3+b%3)%3);
        return s;
    }
    static int Mul(int a,int b){
        int s=0;
        for(;b>0;b/=3){
            for(int j=b%3;j>0;--j)s=Add(s,a);
            int c=a/81;
            a=Add((a*3)%Q,c==0?0:c==1?5:7);
        }
        return s;
    }
    static int Pow(int a,int e){
        int s=1;
        for(;e>0;e>>=1,a=Mul(a,a))if((e&1)!=0)s=Mul(s,a);
        return s;
    }
    static int Trace(int a){
        int s=0;
        for(int j=0;j<5;++j,a=Pow(a,3))s=Add(s,a);
        if(s>2)throw new Exception();
        return s;
    }
    // Pair.p, Pair.n denote the positions taking +1, -1 respectively.
    // C# shifts of ulong mask the shift count to its six low bits.
    struct Pair{
        public ulong p,n;
        public Pair Plus(Pair y){
            ulong a=~(p|n),b=~(y.p|y.n);
            return new Pair{p=(a&y.p)|(p&b)|(n&y.n),n=(a&y.n)|(n&b)|(p&y.p)};
        }
    }
    struct Word{
        public Pair a,b,c,d;
        public Word Plus(Word y){
            return new Word{a=a.Plus(y.a),b=b.Plus(y.b),c=c.Plus(y.c),d=d.Plus(y.d)};
        }
        public void Set(int x,int v){
            Pair p=new Pair();
            if(v==1)p.p=1UL<<x;
            if(v==2)p.n=1UL<<x;
            switch(x>>6){
                case 0:a=a.Plus(p);break;
                case 1:b=b.Plus(p);break;
                case 2:c=c.Plus(p);break;
                case 3:d=d.Plus(p);break;
            }
        }
    }
    static Word[] Table(int e){
        Word[] a=new Word[Q];
        for(int x=0;x<Q;x++){
            int xx=Pow(x,e);
            for(int c=0;c<Q;c++)a[c].Set(x,Trace(Mul(c,xx)));
        }
        return a;
    }
    static int TrMin(int b){
        int t=b;
        for(int j=1;j<5;j++)t=Math.Min(t,b=Pow(b,3));
        return t;
    }
    static int Exact(int a,int b,int c,int d,int e,int f){
        int cnt=0;
        for(int x=0;x<Q;x++){
            int v=Add(Add(Mul(a,Pow(x,4)),Mul(b,Pow(x,10))),Add(Mul(c,Pow(x,13)),Add(Mul(d,Pow(x,31)),Mul(e,x))));
            if((Pow(x,121)+Trace(v)+f)%3!=0)cnt++;
        }
        return cnt;
    }
    public static void Run(){
        var sw=System.Diagnostics.Stopwatch.StartNew();
        var A=Table(4);var B=Table(10);var C=Table(13);var D=Table(31);var E=Table(1);
        var Right=new Word[Q*3];var norm=new Word();
        for(int x=0;x<Q;x++){
            if(x>0&&Pow(x,242)!=1)throw new Exception();
            norm.Set(x,Pow(x,121));
        }
        for(int f=0;f<3;f++){
            var shift=new Word();
            for(int x=0;x<Q;x++)shift.Set(x,f);
            for(int e=0;e<Q;e++)Right[e*3+f]=shift.Plus(E[e]);
        }
        long scans=0,total=0,weight=0,weightedScans=0;
        var hits=new List<string>();
        for(int a=0;a<=1;a++)
        for(int b=0;b<(a==1?Q:2);b++){
            if(TrMin(b)!=b)continue;
            long mult=a==0?(b==0?1:242):(Pow(b,3)==b?242:1210);
            weightedScans+=43046721L*mult;
            int here=0;
            var top=norm.Plus(A[a]).Plus(B[b]);
            for(int c=0;c<Q;c++){
                var t=top.Plus(C[c]);
                for(int d=0;d<Q;d++){
                    var v=t.Plus(D[d]);
                    for(int j=0;j<Right.Length;j++){
                        ref var u=ref Right[j];
                        // A sum is nonzero exactly where the two operands are not negatives.
                        int k=BitOperations.PopCount((v.a.p^u.a.n)|(v.a.n^u.a.p))
                             +BitOperations.PopCount((v.b.p^u.b.n)|(v.b.n^u.b.p))
                             +BitOperations.PopCount((v.c.p^u.c.n)|(v.c.n^u.c.p))
                             +BitOperations.PopCount((v.d.p^u.d.n)|(v.d.n^u.d.p));
                        if(k!=122)continue;
                        ++here;
                        if(total+here<=16&&Exact(a,b,c,d,j/3,j%3)!=122)throw new Exception();
                        hits.Add(string.Join(" ",a,b,c,d,j/3,j%3,mult));
                    }
                }
            }
            scans+=43046721;total+=here;weight+=mult*here;
            Console.WriteLine("a={0} b={1} #hits={2} #total={3} #weighted={4} elapsed={5:F2}s",a,b,here,total,weight,sw.Elapsed.TotalSeconds);
        }
        if(scans!=53L*43046721L||weightedScans!=2541865828329L)throw new Exception();
        System.IO.File.WriteAllLines(Prefix+"hits.txt",hits);
        Console.WriteLine("PASS scanned={0} normalized-word count={1}",scans,weight);
    }
    // Gaussian elimination over F3, up to 128 columns per row.
    struct Row {
        public Pair lo,hi;
        public void Set(int index,int value) {
            ulong bit=1UL<<index;
            if(value==1) {if(index<64)lo.p|=bit; else hi.p|=bit;}
            if(value==2) {if(index<64)lo.n|=bit; else hi.n|=bit;}
        }
        public int Get(int index) {
            Pair t=index<64?lo:hi;
            return (int)(((t.p>>index)&1UL)+2*((t.n>>index)&1UL));
        }
        public int Lead() {
            ulong w=lo.p|lo.n;
            if(w!=0)return BitOperations.TrailingZeroCount(w);
            return 64+BitOperations.TrailingZeroCount(hi.p|hi.n);
        }
        public Row Neg() {
            return new Row{lo=new Pair{p=lo.n,n=lo.p},hi=new Pair{p=hi.n,n=hi.p}};
        }
        public Row Plus(Row z) {
            return new Row{lo=lo.Plus(z.lo),hi=hi.Plus(z.hi)};
        }
        public bool Insert(Row[] echelon) {
            Row y=this;
            for(;;){
                int i=y.Lead();
                if(i==128)return false;
                if(y.Get(i)==2)y=y.Neg();
                if(echelon[i].Get(i)==0){echelon[i]=y;return true;}
                y=y.Plus(echelon[i].Neg());
            }
        }
    }
    static int Dot(int a,int x){
        int s=0;
        for(;a!=0;a/=3,x/=3)s+=(a%3)*(x%3);
        return s%3;
    }
    static bool Test(byte[] L,int[] points,int[] signs,int[] phases){
        int[] count=new int[3];
        for(int t=0;t<Q*Q;t++){
            count[0]=count[1]=count[2]=0;
            for(int j=0;j<points.Length;j++) {
                int x=points[j];
                count[(L[t*Q+x]+phases[x])%3]+=signs[x];
            }
            int a=count[0]-count[2], b=count[1]-count[2];
            int norm=a*a-a*b+b*b;
            if(norm!=0&&norm!=Q)return false;
        }
        return true;
    }
    static int MatrixTrace(int x,int gamma){
        int a=1,b=0,c=0,d=1;
        for(int i=0;i<5;i++){
            (a,b,c,d)=(Add(Mul(a,x),b),Mul(a,gamma),Add(Mul(c,x),d),Mul(c,gamma));
            x=Pow(x,3);gamma=Pow(gamma,3);
        }
        return Add(a,d);
    }
    public static void Phases(){
        var watch=System.Diagnostics.Stopwatch.StartNew();
        int[,] coords=new int[Q,11], table=new int[Q,Q];
        byte[] L=new byte[Q*Q*Q];
        var monomials=new List<int[]>();
        int[] powers={4,10,13,31,1};
        int[,] xp=new int[5,Q];
        for(int x=0;x<Q;x++){
            int xx=Mul(x,x);
            coords[x,0]=1;
            for(int j=0,div=1;j<5;j++,div*=3) {
                coords[x,1+j]=(x/div)%3;
                coords[x,6+j]=(xx/div)%3;
                xp[j,x]=Pow(x,powers[j]);
            }
            for(int a=0;a<Q;a++){
                table[a,x]=Trace(Mul(a,x));
                int r=Dot(a,xx);
                for(int b=0;b<Q;b++)L[(Q*a+b)*Q+x]=(byte)((r+Dot(b,x))%3);
            }
        }
        for(int i=0;i<11;i++)for(int j=i;j<11;j++)for(int k=j;k<11;k++){
            var row=new int[Q];
            for(int x=0;x<Q;x++)row[x]=(coords[x,i]*coords[x,j]*coords[x,k])%3;
            monomials.Add(row);
        }
        long[] dimensions=new long[18], passdims=new long[18];
        long passed=0,weighted=0,checkedCount=0,weightedCount=0;
        var ok=new List<string>();
        var exceptional=new List<string>();
        foreach(string line in System.IO.File.ReadLines(Prefix+"hits.txt")){
            var coeff=Array.ConvertAll(line.Split(' '),int.Parse);
            int mult=coeff[6];
            var points=new List<int>();
            var signs=new int[Q];
            var cols=new List<int>();
            var gauge=new Row[11];
            for(int x=0;x<Q;x++){
                int y=Pow(x,121)+coeff[5];
                for(int j=0;j<5;j++)y+=table[coeff[j],xp[j,x]];
                y%=3;
                if(y==0)continue;
                signs[x]=y==1?1:-1;
                points.Add(x);
                Row r=new Row();
                for(int i=0;i<11;i++)r.Set(i,coords[x,i]);
                if(!r.Insert(gauge))cols.Add(x);
            }
            // Pivot positions for the 11 phase modulations are now omitted.
            if(points.Count!=122||cols.Count!=111)throw new Exception("support or modulation rank");
            Row[] ech=new Row[111];
            int dim=111;
            foreach(int[] m in monomials){
                Row r=new Row();
                for(int i=0;i<111;i++){
                    int x=cols[i];
                    r.Set(i,((signs[x]+3)*m[x])%3);
                }
                if(r.Insert(ech))dim--;
            }
            dimensions[dim]+=mult;
            int[] support=points.ToArray();
            int[] e=new int[Q];
            if(dim!=0)exceptional.Add(line+" "+dim);
            int limit=1;
            for(int k=0;k<dim;k++)limit=checked(3*limit);
            for(int id=0;id<limit;id++){
                int code=id;
                for(int j=110;j>=0;j--){
                    if(ech[j].Get(j)==0){e[cols[j]]=code%3;code/=3;}
                    else{
                        int sum=0;
                        for(int k=j+1;k<111;k++)sum+=ech[j].Get(k)*e[cols[k]];
                        e[cols[j]]=(3-sum%3)%3;
                    }
                }
                if(code!=0)throw new Exception();
                checkedCount++;weightedCount+=mult;
                if(!Test(L,support,signs,e))continue;
                passed++;weighted+=mult;passdims[dim]+=mult;
                ok.Add(line+" "+dim+" "+id);
            }
        }
        System.IO.File.WriteAllLines(Prefix+"pass.txt",ok);
        foreach(string line in exceptional)Console.WriteLine("phase quotient positive: "+line);
        var expected=new HashSet<string>();
        for(int gamma=1;gamma<Q;gamma++)if(Pow(gamma,121)==1){
            int c=Pow(gamma,27),e=Pow(gamma,30);
            if(!expected.Add(string.Join(" ",0,0,c,0,e,0,1,0,0)))throw new Exception("duplicate");
            for(int x=0;x<Q;x++)
                if(MatrixTrace(x,gamma)!=(Pow(x,121)+table[c,xp[2,x]]+table[e,x])%3)
                    throw new Exception("matrix expansion");
        }
        if(expected.Count!=121||ok.Count!=121||!expected.SetEquals(ok))throw new Exception("family mismatch");
        Console.WriteLine("PASS all forward matrix traces match");
        Console.WriteLine("dims: "+string.Join(" ",dimensions));
        Console.WriteLine("passdims: "+string.Join(" ",passdims));
        Console.WriteLine("tested={0} weighted={1} passed={2} weighted={3} rayCount={4} elapsed={5:F2}s",checkedCount,weightedCount,passed,weighted,weighted*Q*Q*Q,watch.Elapsed.TotalSeconds);
    }
}
