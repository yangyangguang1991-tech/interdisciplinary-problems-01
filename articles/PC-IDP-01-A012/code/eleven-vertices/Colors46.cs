// Four FK bounds on ten and eleven vertices. All checks use integers.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Threading.Tasks;
public static partial class Colors46 {
    static readonly int[] ta={0,0,1,1,0,2},tb={2,3,2,3,1,3};
    static readonly int[] bits=new int[64];
    static readonly int[,] moves=new int[8,16];
    static readonly int[] add=new int[64];
    static readonly int[] used=new int[729],both=new int[729];
    static readonly List<int>[,] extra=new List<int>[7,256];
    static void Setup(){
        int g=0;
        for(int a=0;a<4;a++)for(int b=0;b<4;b++)if((a>>1)!=(b>>1)){
            int[] t={a,a^1,b,b^1};
            for(int x=0;x<16;x++){
                int y=0;for(int j=0;j<4;j++)if((x&(1<<j))!=0)y|=1<<t[j];
                moves[g,x]=y;
            }
            g++;
        }
        for(int x=0;x<64;x++){
            bits[x]=x==0?0:1+bits[x&(x-1)];
            add[x]=0;
            for(int i=0;i<6;i++)if((x&(1<<i))!=0)
                add[x]+=(1<<(4*ta[i]))+(1<<(4*tb[i]));
        }
        for(int x=0;x<729;x++){
            int a=x;int p=0,m=0;
            for(int j=0;j<6;j++){
                if(a%3!=0)p|=1<<j;
                if(a%3==2)m|=1<<j;
                a/=3;
            }
            used[x]=p;both[x]=m;
        }
        for(int b=0;b<=6;b++)for(int y=0;y<256;y++){
            var list=new List<int>();
            for(int x=0;x<729;x++){
                int m=used[x],left=b-bits[m];
                if(left<0)continue;
                int def=0;
                for(int j=0;j<4;j++)
                    def+=Math.Max(0,((y>>(2*j))&3)-((add[m]>>(4*j))&15));
                if(def<=2*left)list.Add(x);
            }
            extra[b,y]=list;
        }
    }
    sealed class Core {
        public int n,id,k,group;
        public int[] d=new int[7],edge=new int[15],least=new int[7];
        public int[][] aut;
        public int[][] arm;
        public Core(string s){
            int[] a=Array.ConvertAll(s.Split(' '),int.Parse);
            n=a[0];id=a[1];group=a[2];aut=new int[group][];
            int pos=0;
            for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if((id&(1<<pos++))!=0){
                d[i]++;d[j]++;edge[k++]=(i+4)*16+(j+4);
            }
            arm=new int[n][];
            for(int i=0;i<n;i++){
                var opt=new List<int>();
                for(int v=0;v<16;v++){
                    if(d[i]+bits[v]<3||d[i]+bits[v]>3+22-3*n)continue;
                    if(i==0&&Enumerable.Range(0,8).Any(x=>moves[x,v]<v))continue;
                    opt.Add(v);
                }
                arm[i]=opt.ToArray();
            }
            if(a.Length!=group+3)throw new Exception("Input length");
            for(int j=0;j<group;j++){
                var p=new int[n]; int different=0;
                for(int i=0;i<n;i++){
                    p[i]=(a[3+j]>>(3*i))&7;
                    if(p[i]!=i)different++;
                }
                if(different==2)for(int i=0;i<n;i++)if(p[i]<i)
                    least[i]|=1<<p[i];
                aut[j]=p;
            }
        }
    }
    sealed class Totals {
        public long rows,cases,masks,labelled,extended,max;
        public long[] nz=new long[4],zero=new long[4],by=new long[7],tasks=new long[7];
        public void Merge(Totals b){
            rows+=b.rows;cases+=b.cases;masks+=b.masks;labelled+=b.labelled;
            extended+=b.extended;max=Math.Max(max,b.max);
            for(int i=0;i<4;i++){nz[i]+=b.nz[i];zero[i]+=b.zero[i];}
            for(int i=0;i<7;i++){by[i]+=b.by[i];tasks[i]+=b.tasks[i];}
        }
        public void Show(int n){
            Console.WriteLine("internal "+n+" rows "+rows+" cases "+cases+" masks "+masks);
            Console.WriteLine("labelled "+labelled+" extensions "+extended);
            Console.WriteLine("rows by edge count 9..15 "+string.Join(" ",by));
            Console.WriteLine("cases by edge count 9..15 "+string.Join(" ",tasks));
            Console.WriteLine("max "+max+" nonzero "+string.Join(" ",nz)+" zero "+string.Join(" ",zero));
        }
    }
    sealed partial class Work {
        Core c;
        bool solve;
        public Totals res=new Totals();
        int[] A=new int[7],M=new int[7],E=new int[15];
        public Work(bool full){solve=full;}
        int Orbit(){
            int stab=0;
            for(int t=0;t<8;t++){
                for(int i=0;i<c.n;i++)M[i]=moves[t,A[i]];
                foreach(int[] p in c.aut){
                    int i=0;
                    while(i<c.n&&M[p[i]]==A[i])i++;
                    if(i==c.n)stab++;
                    else if(M[p[i]]<A[i])return 0;
                }
            }
            int total=c.n==6?5760:40320;
            if(stab==0||total%stab!=0)throw new Exception("orbit");
            return total/stab;
        }
        void Row(int length,int degree){
            int def=0;
            for(int i=0;i<4;i++)def|=Math.Max(0,2-((degree>>(4*i))&15))<<(2*i);
            var tests=extra[15-length,def];
            if(tests.Count==0)return;
            int weight=Orbit();
            if(weight==0)return;
            res.rows++;res.cases+=tests.Count;res.by[length-9]++;
            res.tasks[length-9]+=tests.Count;res.masks+=1<<length;
            res.labelled+=weight;res.extended+=(long)weight*tests.Count;
            if(solve){
                int pos=c.k;
                for(int i=0;i<c.n;i++)for(int j=0;j<4;j++)
                    if((A[i]&(1<<j))!=0)E[pos++]=j*16+i+4;
                if(pos!=length)throw new Exception("length");
                Evaluate(length,tests);
            }
        }
        void Grow(int i,int l,int deg,int room){
            if(i==c.n){Row(l,deg);return;}
            int lo=0;
            for(int j=0;j<i;j++)if((c.least[i]&(1<<j))!=0)lo=Math.Max(lo,A[j]);
            foreach(int a in c.arm[i])if(a>=lo){
                int b=bits[a],delta=c.d[i]+b-3;
                if(b+l>15||delta>room)continue;
                A[i]=a;Grow(i+1,b+l,deg+degrees[a],room-delta);
            }
        }
        public void Start(Core core,int a){
            c=core;
            Array.Copy(c.edge,E,c.k);
            A[0]=a;
            Grow(1,c.k+bits[a],degrees[a],22-3*c.n-(c.d[0]+bits[a]-3));
        }
    }
    static readonly int[] degrees=new int[16];
    public static void Run(string file,int workers,bool solve){
        Setup();
        for(int a=0;a<16;a++){
            degrees[a]=0;
            for(int j=0;j<4;j++)if((a&(1<<j))!=0)degrees[a]+=1<<(4*j);
        }
        if(solve){Prepare();Other();}
        var all=File.ReadAllLines(file).Select(s=>new Core(s)).ToList();
        foreach(int n in new int[]{6,7}){
            var jobs=all.Where(c=>c.n==n).SelectMany(c=>c.arm[0].Select(a=>Tuple.Create(c,a))).ToList();
            var total=new Totals();
            Parallel.ForEach<Tuple<Core,int>,Work>(jobs,new ParallelOptions{MaxDegreeOfParallelism=workers},
                ()=>new Work(solve),(t,state,b)=>{b.Start(t.Item1,t.Item2);return b;},
                b=>{lock(total)total.Merge(b.res);});
            total.Show(n);
        }
    }
}
public static partial class Colors46 {
    static int Find(int[] p,int i){while(i!=p[i])i=p[i];return i;}
    static int Sig(int[] p){
        int m=0;
        for(int i=0;i<4;i++)m|=Find(p,i)<<(5*i);
        return m;
    }
    static int[] typ=new int[1<<20],top=new int[15];
    static int[][] table=new int[729][];
    static long[,] choose=new long[24,24];
    static ulong ones=0;
    static void Prepare(){
        var parts=new List<int[]>();
        var X=new int[15];var Y=new int[15];var I=new int[15];
        var next=new int[64,15];
        ones=0;
        for(int i=0;i<11;i++)ones|=1UL<<(5*i);
        for(int b=0;b<256;b++){
            int[] p={b&3,(b>>2)&3,(b>>4)&3,b>>6};
            bool ok=true;
            for(int k=0;k<4;k++)if(p[k]>k||p[p[k]]!=p[k])ok=false;
            if(!ok)continue;
            int j=parts.Count;parts.Add(p);typ[Sig(p)]=j;
            top[j]=p.Distinct().Count();
            X[j]=p[0]==p[1]?1:0;Y[j]=p[2]==p[3]?1:0;
            I[j]=X[j]==0&&((p[0]==p[2]&&p[1]==p[3])||
                          (p[0]==p[3]&&p[1]==p[2]))?1:0;
        }
        if(parts.Count!=15)throw new Exception("partitions");
        for(int j=0;j<15;j++)for(int m=0;m<64;m++){
            var p=(int[])parts[j].Clone();
            for(int k=0;k<6;k++)if((m&(1<<k))!=0){
                int a=Find(p,ta[k]),b=Find(p,tb[k]);p[Math.Max(a,b)]=Math.Min(a,b);
            }
            next[m,j]=typ[Sig(p)];
        }
        for(int s=0;s<729;s++){
            var T=new int[225*36];
            table[s]=T;int toss=used[s]^both[s];
            for(int m=toss;;m=(m-1)&toss){
                for(int j=0;j<15;j++)for(int k=0;k<15;k++){
                    int a=next[both[s]|m,j],b=next[used[s]^m,k];
                    int g=(X[a]-X[b])*(Y[a]-Y[b]);
                    int l=(15*j+k)*36+4*(top[a]+top[b]);
                    T[l]+=g-X[a]*I[b]-X[b]*I[a];
                    T[l+1]+=g-Y[a]*I[b]-Y[b]*I[a];
                    T[l+2]+=2*(I[a]+I[b]);
                    T[l+3]+=g;
                }
                if(m==0)break;
            }
        }
        for(int a=0;a<=23;a++)for(int b=0;b<=a;b++)
            choose[a,b]=a==b||b==0?1:choose[a-1,b-1]+choose[a-1,b];
    }
    sealed partial class Work {
        ulong[] state=new ulong[32768];
        int[] code=new int[32768],count=new int[225*15],active=new int[225*15];
        long[] raw=new long[23*4],ans=new long[24*4];
        int Build(int l){
            ulong start=(ulong)(4+c.n)<<55;
            for(int i=0;i<11;i++)start|=(ulong)i<<(5*i);
            state[0]=start;code[0]=15*typ[start&1048575UL]+c.n;
            for(int k=0;k<l;k++){
                int s=1<<k,x=(E[k]>>4)*5,y=(E[k]&15)*5;
                for(int j=0;j<s;j++){
                    // Base-32 packed minimum labels. A guarded digit subtraction
                    // marks all eleven digits equal to the larger root.
                    ulong p=state[j];ulong a=(p>>x)&15UL,b=(p>>y)&15UL;
                    if(a!=b){
                        ulong hi=a>b?a:b;
                        ulong u=(p&((1UL<<55)-1))^(hi*ones);
                        ulong hits=(((ones<<4)-u)&(ones<<4))>>4;
                        p=(p^(hits*(a^b)))-(1UL<<55);
                    }
                    state[j+s]=p;
                    int t=typ[p&1048575UL];
                    code[j+s]=t*15+(int)(p>>55)-top[t];
                }
            }
            int z=0;
            for(int i=0,j=(1<<l)-1;i<=j;i++,j--){
                int a=code[i],b=code[j];
                int u=(a/15*15+b/15)*15+a%15+b%15;
                if(count[u]==0)active[z++]=u;
                count[u]+=2;
            }
            return z;
        }
        void Evaluate(int l,List<int> tests){
            int usedCount=Build(l);Rebuild(l);
            foreach(int test in tests){
                int[] tab=table[test];
                Array.Clear(raw,0,raw.Length);Array.Clear(ans,0,ans.Length);
                for(int i=0;i<usedCount;i++){
                    int u=active[i];long v=count[u];
                    int src=36*(u/15),dst=4*(u%15);
                    for(int j=8;j<36;j++)raw[dst+j]+=v*tab[src+j];
                }
                for(int b=0;b<2;b++)for(int k=2;k<=22;k++){
                    int d=22-k;
                    long L=raw[4*k+b],hit=raw[4*k+2],R=2*raw[4*k+3]-L;
                    if(L==0&&hit==0&&R==0)continue;
                    for(int a=0;a<=d+1;a++){
                        ans[4*a+b]+=choose[d,a]*L;
                        ans[4*a+b+2]+=choose[d+1,a]*hit;
                        if(a>0)ans[4*a+b+2]-=choose[d,a-1]*R;
                    }
                }
                Match(test);
                for(int b=0;b<4;b++){
                    bool zero=true;
                    for(int a=0;a<=23;a++){
                        long u=ans[4*a+b];
                        if(u<0)throw new Exception("negative "+c.id+" "+string.Join(",",A)+" "+test+" "+b+" "+a);
                        if(u>0){zero=false;res.nz[b]++;}
                        if(u>res.max)res.max=u;
                    }
                    if(zero)res.zero[b]++;
                }
            }
            for(int i=0;i<usedCount;i++)count[active[i]]=0;
        }
    }
}
// Independent arithmetic: enumerate both branches, rollback DSU,
// six equality bits and total components, no complementary-mask pairing.
public static partial class Colors46 {
    static int[,] join46=new int[64,6];
    static int[] xp=new int[64],yp=new int[64],ip=new int[64];
    static int[,] masks46=new int[729,64];
    static int[] c46=new int[729];
    static void Other(){
        var ee=new int[]{0,0,1,1,0,2};
        var ff=new int[]{2,3,2,3,1,3};
        for(int code=0;code<64;code++){
            int[] g={1,2,4,8};
            for(int j=0;j<6;j++)if(((code>>j)&1)!=0){
                int a=g[ee[j]]|g[ff[j]];
                for(int i=0;i<4;i++)if((a&(1<<i))!=0)g[i]=a;
            }
            xp[code]=(g[0]==g[1]?1:0);
            yp[code]=(g[2]==g[3]?1:0);
            ip[code]=(g[0]!=g[1]&&((g[0]==g[2]&&g[1]==g[3])||
                (g[0]==g[3]&&g[1]==g[2]))?1:0);
            for(int j=0;j<6;j++){
                int a=g[ee[j]]|g[ff[j]],z=code;
                for(int i=0;i<6;i++)if((a&(1<<ee[i]))!=0&&(a&(1<<ff[i]))!=0)z|=1<<i;
                join46[code,j]=z;
            }
        }
        for(int r=0;r<64;r++)for(int b=0;b<64;b++){
            int key=0,p=1;
            for(int i=0;i<6;i++){key+=p*(((r>>i)&1)+((b>>i)&1));p*=3;}
            masks46[key,c46[key]++]=64*r+b;
        }
    }
    sealed partial class Work {
        int[] red=new int[11],blue=new int[11];
        int[] keys=new int[4096*23],cnt=new int[4096*23];
        int ct=0;
        long[] fs=new long[24*4];
        int Root(int[] f,int a){while(f[a]!=a)a=f[a];return a;}
        int Equal(int[] f){
            int a=Root(f,0),b=Root(f,1),c=Root(f,2),d=Root(f,3);
            return (a==c?1:0)+(a==d?2:0)+(b==c?4:0)+(b==d?8:0)
                +(a==b?16:0)+(c==d?32:0);
        }
        void BothColors(int l,int k){
            if(l==0){
                int key=(Equal(red)<<6)+Equal(blue)+(k<<12);
                if(cnt[key]++==0)keys[ct++]=key;
                return;
            }
            int e=E[l-1];
            for(int b=0;b<2;b++){
                int[] f=b==0?red:blue;
                int u=Root(f,e>>4),v=Root(f,e&15);
                f[u]=v;BothColors(l-1,u==v?k:k-1);f[u]=u;
            }
        }
        void Rebuild(int l){
            for(int j=0;j<ct;j++)cnt[keys[j]]=0;
            ct=0;
            for(int i=0;i<11;i++)red[i]=blue[i]=i;
            BothColors(l,2*(c.n+4));
        }
        int Extended(int c0,int m,ref int k){
            m&=63;
            for(int j=0;m!=0;j++,m>>=1)if((m&1)!=0){
                if(((c0>>j)&1)==0)k--;
                c0=join46[c0,j];
            }
            return c0;
        }
        void Match(int t){
            Array.Clear(fs,0,fs.Length);
            for(int j=0;j<ct;j++){
                int w=keys[j];long A=2L*cnt[w];
                for(int h=0;h<c46[t];h++){
                    int m=masks46[t,h],k=w>>12;
                    int r=Extended((w>>6)&63,m>>6,ref k),s=Extended(w&63,m,ref k);
                    int x=xp[r],y=yp[r];
                    int fx=x*(y-yp[s]),fy=y*(x-xp[s]);
                    int u=x*ip[s],v=y*ip[s];
                    int d=(22-k)*4;
                    fs[d]+=A*(fx-u);
                    fs[d+1]+=A*(fy-v);
                    fs[d+2]+=A*(fx+u);
                    fs[d+3]+=A*(fy+v);
                    fs[d+6]+=A*(2*ip[r]-fx-u);fs[d+7]+=A*(2*ip[r]-fy-v);
                }
            }
            // Convert powers of b to powers of b-1 by a triangular shift.
            for(int j=0;j<23;j++)for(int i=22;i>=j;i--)
                for(int a=0;a<4;a++)fs[4*i+a]+=fs[4*i+a+4];
            for(int i=0;i<96;i++)if(fs[i]!=ans[i])throw new Exception(
                "independent sum "+c.id+" "+t+" "+i+" "+fs[i]+" "+ans[i]);
        }
    }
}
