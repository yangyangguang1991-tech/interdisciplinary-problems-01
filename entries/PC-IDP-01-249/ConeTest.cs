using System;
using System.IO;
using System.Linq;
using System.Threading.Tasks;

public static class ConeTest {
    const int W = 10;
    const int Degree = 18;
    static readonly long[,] choose = Pascal();
    static long[,] Pascal(){
        var c=new long[Degree+1,Degree+1];
        for(int n=0;n<=Degree;n++){
            c[n,0]=1;
            for(int i=1;i<=n;i++) c[n,i]=c[n-1,i]+c[n-1,i-1];
        }
        return c;
    }
    static int Root(int[] parent,int i){
        while(parent[i]!=i)i=parent[i];
        return i;
    }
    static void Nonnegative(long[] f,int id,int code,int part){
        for(int k=0;k<=Degree;k++){
            long total=0;
            for(int j=0;j<=k;j++)total+=choose[Degree-j,k-j]*f[j];
            if(total<0)throw new ArithmeticException($"graph {id}, exponent {code}, test {part}, index {k}");
        }
    }
    static long[] Test(string line,int id){
        int[] g=line.Split(' ').Select(int.Parse).ToArray();
        int n=g[0],m=(g.Length-2)/2,states=1<<m,count=1;
        if(n<5||n>9||m!=3*((n-1)/2))throw new ArithmeticException("graph size");
        for(int i=0;i<m;i++)count*=3;
        int[] type=new int[states],exp=new int[states],code=new int[states],parent=new int[n];
        for(int s=0;s<states;s++){
            for(int i=0;i<n;i++)parent[i]=i;
            for(int e=m-1;e>=0;e--){
                code[s]*=3;
                if((s&(1<<e))==0)continue;
                code[s]++;
                int head=Root(parent,g[2+2*e]),v=Root(parent,g[3+2*e]);
                if(head==v)exp[s]++;
                else parent[v]=head;
            }
            int a=Root(parent,0),b=Root(parent,1),c=Root(parent,2);
            type[s]=a==b?(a==c?4:3):(a==c?1:(b==c?2:0));
        }
        int[] p=new int[count*3*W];
        for(int x=0;x<states;x++){
            int a=type[x];
            if(a==0)continue;
            for(int y=0;y<states;y++){
                int b=type[y];
                int ix=(code[x]+code[y])*(3*W)+exp[x]+exp[y];
                if(a==1||a==2)p[ix+(a-1)*W+(b>=3?1:0)]++;
                if(a==4&&b==0)p[ix+2*W]++;
                if(a==3&&(b==1||b==2))p[ix+2*W]--;
            }
        }
        long[] u=new long[Degree+1],v1=new long[Degree+1],v2=new long[Degree+1],f=new long[Degree+1];
        long tested=0,linear=0,totA=0,totB=0,totE=0;
        for(int z=0;z<count;z++){
            int off=z*3*W;
            bool any=false,defect=false;
            for(int i=0;i<W;i++){
                int a=p[off+i],b=p[off+W+i],e=p[off+2*W+i];
                any|=a!=0||b!=0||e!=0;
                defect|=e!=0;
                totA+=a;totB+=b;totE+=e;
                u[i]=e;
                v1[i]=a-e+(i==0?0:u[i-1]);
                v2[i]=b-e+(i==0?0:u[i-1]);
            }
            if(!any)continue;
            tested++;
            if(!defect)continue;
            linear++;
            if(u[W-1]!=0)throw new ArithmeticException("degree");
            Nonnegative(u,id,z,1);
            Nonnegative(v1,id,z,2);
            Nonnegative(v2,id,z,3);
            Array.Clear(f,0,f.Length);
            for(int i=0;i<W;i++){
                long a=p[off+i],b=p[off+W+i],e=u[i];
                if(a==0&&b==0&&e==0)continue;
                for(int j=0;j<W;j++){
                    f[i+j]+=4*a*p[off+W+j];
                    if(u[j]==0)continue;
                    long c=2*(a+b)*u[j],d=e*u[j];
                    f[i+j]-=c;
                    f[i+j+1]+=c-d;
                    if(d!=0)f[i+j+2]+=d;
                }
            }
            Nonnegative(f,id,z,4);
        }
        return new long[]{n,1,count,(long)states*states,tested,linear,totA,totB,totE};
    }
    public static void Run(string file,int workers){
        var lines=File.ReadAllLines(file);
        var outp=new long[lines.Length][];
        Parallel.For(0,lines.Length,new ParallelOptions{MaxDegreeOfParallelism=workers},i=>outp[i]=Test(lines[i],i+1));
        Console.WriteLine("Vertices Graphs Exponents OrderedPairs Nonzero NonzeroE SumA SumB SumE");
        foreach(int n in new int[]{5,7,9}){
            long[] record=new long[9];record[0]=n;
            foreach(var row in outp)if(row[0]==n)
                for(int j=1;j<row.Length;j++)record[j]+=row[j];
            Console.WriteLine(string.Join(" ",record));
        }
        Console.WriteLine("All coefficient tests passed.");
    }
}
