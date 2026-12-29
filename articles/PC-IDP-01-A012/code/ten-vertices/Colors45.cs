using System;
using System.IO;
using System.Collections.Generic;
using System.Security.Cryptography;

public static class Colors45 {
    static int Find(int[] p,int a){
        while(p[a]!=a)a=p[a];
        return a;
    }
    static void Join(int[] p,int a,int b){
        a=Find(p,a); b=Find(p,b);
        if(a<b)p[b]=a; else p[a]=b;
    }
    static int[] encode=new int[256];
    static List<int[]> parts=new List<int[]>();
    static int[] rflag=new int[15],bflag=new int[15],hit=new int[15];
    static int[,] next=new int[16,15];
    static int[] top=new int[15];
    static int[] ca={0,0,1,1},cb={2,3,2,3};
    static long[,] choose=new long[22,22];
    static int Code(int[] p){
        return Find(p,0)+4*Find(p,1)+16*Find(p,2)+64*Find(p,3);
    }
    static void Init(){
        parts.Clear();Array.Clear(top,0,top.Length);
        for(int z=0;z<256;z++)encode[z]=-1;
        for(int z=0;z<256;z++){
            int[] p={z&3,(z>>2)&3,(z>>4)&3,z>>6};
            bool ok=true;
            for(int i=0;i<4;i++)if(p[i]>i||p[p[i]]!=p[i])ok=false;
            if(!ok)continue;
            int j=parts.Count;parts.Add(p);encode[z]=j;
            for(int i=0;i<4;i++)if(p[i]==i)top[j]++;
            rflag[j]=p[0]==p[1]?1:0;
            bflag[j]=p[2]==p[3]?1:0;
            hit[j]=p[0]!=p[1]&&((p[0]==p[2]&&p[1]==p[3])||
                   (p[0]==p[3]&&p[1]==p[2]))?1:0;
        }
        if(parts.Count!=15)throw new Exception("partitions");
        for(int m=0;m<16;m++)for(int j=0;j<15;j++){
            int[] p=(int[])parts[j].Clone();
            for(int i=0;i<4;i++)if((m&(1<<i))!=0)Join(p,ca[i],cb[i]);
            next[m,j]=encode[Code(p)];
        }
        for(int a=0;a<=21;a++)for(int b=0;b<=a;b++)
            choose[a,b]=b==0||a==b?1:choose[a-1,b]+choose[a-1,b-1];
    }
    static int[,,] Score(int t){
        // [red type, blue type, exponent sum and one of four response channels]
        int[,,] w=new int[15,15,36];
        int fixedBoth=0,toss=0;
        for(int i=0;i<4;i++){
            if(t%3==2)fixedBoth|=1<<i;
            if(t%3==1)toss|=1<<i;
            t/=3;
        }
        for(int h=0;h<16;h++)if((h&toss)==h)
        for(int p=0;p<15;p++)for(int r=0;r<15;r++){
            int a=next[fixedBoth|h,p],b=next[fixedBoth|(toss^h),r];
            int g=(rflag[a]-rflag[b])*(bflag[a]-bflag[b]);
            int x=rflag[a]*hit[b]+rflag[b]*hit[a];
            int y=bflag[a]*hit[b]+bflag[b]*hit[a];
            int j=2*(hit[a]+hit[b]);
            int k=4*(top[a]+top[b]);
            w[p,r,k]+=g-x;
            w[p,r,k+1]+=g-y;
            w[p,r,k+2]+=j;
            w[p,r,k+3]+=g;
        }
        return w;
    }
    static int[] typ=new int[16384],free=new int[16384],par=new int[10];
    static long[,,] count=new long[15,15,13];
    static int[] active=new int[15*15*13];
    static int Build(int[] row){
        int n=row[0],u=1<<n,nt=0;
        for(int m=0;m<u;m++){
            for(int i=0;i<10;i++)par[i]=i;
            for(int i=0;i<n;i++)if((m&(1<<i))!=0)
                Join(par,row[i+1]/10,row[i+1]%10);
            typ[m]=encode[Code(par)];
            int t=0;
            for(int i=4;i<10;i++)if(par[i]==i)t++;
            free[m]=t;
        }
        Array.Clear(count,0,count.Length);
        for(int m=0;m<u;m++){
            int c=(u-1)^m,p=typ[m],r=typ[c],j=free[m]+free[c];
            if(count[p,r,j]++==0)active[nt++]=p*195+r*13+j;
        }
        return nt;
    }
    public static void Run(string file,int shard,int mod){
        Init();
        var cache=new List<int[,,]>();
        for(int t=0;t<81;t++)cache.Add(Score(t));
        int line=0,graphs=0,tests=0;
        long masks=0;
        long[] nz=new long[4];long[] zero=new long[4];
        long max=0;
        var raw=new long[21,4];var ans=new long[22,4];
        using(var digest=SHA256.Create()){
        byte[] bytes=new byte[22*4*8];
        foreach(string s in File.ReadLines(file)){
            line++;
            if((line-1)%mod!=shard)continue;
            int[] row=Array.ConvertAll(s.Split(' '),int.Parse);
            int n=row[0],nn=Build(row);
            graphs++;masks+=1<<n;
            for(int i=n+1;i<row.Length;i++){
                tests++;
                var tbl=cache[row[i]];
                Array.Clear(raw,0,raw.Length);
                Array.Clear(ans,0,ans.Length);
                for(int a=0;a<nn;a++){
                    int c=active[a],p=c/195,r=c/13%15,k=c%13;
                    long v=count[p,r,k];
                    for(int l=2;l<=8;l++)for(int b=0;b<4;b++)
                        raw[k+l,b]+=v*tbl[p,r,4*l+b];
                }
                // u=1+t=1/q. Encode twice each test times u^20 or u^21.
                for(int b=0;b<2;b++)for(int s0=2;s0<=20;s0++){
                    int d=20-s0;
                    long left=raw[s0,b],j=raw[s0,2],both=2*raw[s0,3]-left;
                    if(left==0&&j==0&&both==0)continue;
                    for(int a=0;a<=d+1;a++){
                        ans[a,b]+=choose[d,a]*left;
                        ans[a,b+2]+=choose[d+1,a]*j;
                        if(a>0)ans[a,b+2]-=choose[d,a-1]*both;
                    }
                }
                for(int b=0;b<4;b++){
                    bool empty=true;
                    for(int a=0;a<=21;a++){
                        long z=ans[a,b];
                        if(z<0)throw new Exception("negative "+line+" "+row[i]+" "+b+" "+a+" "+z);
                        if(z>0){empty=false;nz[b]++;}
                        if(z>max)max=z;
                    }
                    if(empty)zero[b]++;
                }
                Buffer.BlockCopy(ans,0,bytes,0,bytes.Length);
                digest.TransformBlock(bytes,0,bytes.Length,bytes,0);
            }
        }
        digest.TransformFinalBlock(new byte[0],0,0);
        Console.WriteLine("graphs "+graphs+" tasks "+tests+" states "+masks);
        Console.WriteLine("nonzero "+string.Join(" ",nz)+" zero polynomials "+string.Join(" ",zero));
        Console.WriteLine("max "+max+" digest "+BitConverter.ToString(digest.Hash).Replace("-","").ToLowerInvariant());
        }
    }
}
