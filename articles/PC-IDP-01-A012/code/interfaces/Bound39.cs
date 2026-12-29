// Exact simultaneous sign check. Integer boxes cover whole groups of cores.
using System;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;
public static class Bound39 {
  static void OK(bool x){if(!x)throw new Exception("box check");}
  static int Bits(int n){int t=0;for(;n!=0;n&=n-1)t++;return t;}
  static int[] bin={1,0,0,0,0,0,1,1,0,0,0,0,1,2,1,0,0,0,1,3,3,1,0,0,1,4,6,4,1,0,1,5,10,10,5,1};
  class Box {
    public int id,s,size;
    public long[] z;
    public Box a,b;
  }
  class Term {
    public int[][] j;
    public long[][] w;
    public int size;
    bool wide;
    public long blocks,leaves,cover;
    public Term(BinaryReader f,int width){
      int n=f.ReadInt32();
      List<int>[] p=new List<int>[48];List<long>[] l=new List<long>[48];
      size=0;
      for(int i=0;i<n;i++){
        int j=f.ReadInt32()*6,d=f.ReadInt32();
        OK(j>=0 && j<width && d>0 && d+5<=48);
        size=Math.Max(size,d+5);
        for(int t=0;t<d;t++){
          long v=f.ReadInt64();if(v==0)continue;
          for(int r=0;r<=5;r++){
            int y=t+r;
            if(p[y]==null){p[y]=new List<int>();l[y]=new List<long>();}
            p[y].Add(j+r+(v<0?width:0));l[y].Add(v);
          }
        }
      }
      j=new int[size][];w=new long[size][];
      for(int t=0;t<size;t++){
        j[t]=p[t]==null?Array.Empty<int>():p[t].ToArray();
        w[t]=l[t]==null?Array.Empty<long>():l[t].ToArray();
        long u=0;foreach(long a in w[t])u+=Math.Abs(a);
        if(u>800000000)wide=true;
      }
    }
    public void Check(Box a){
      var x=a.z;
      blocks++;
      for(int t=0;t<size;t++){
        var q=j[t];var r=w[t];
        long v=0;
        if(!wide){for(int i=0;i<q.Length;i++)v+=x[q[i]]*r[i];}
        else{
          Int128 a0=0;
          for(int i=0;i<q.Length;i++)a0+=(Int128)x[q[i]]*r[i];
          v=a0<0?-1:1;
        }
        if(v<0){
          if(a.size==1)throw new Exception("negative e="+a.id+" s="+a.s+" degree="+t+" value="+v);
          Check(a.a);Check(a.b);
          return;
        }
      }
      cover+=a.size;
      if(a.size==1)leaves++;
    }
  }
  static Box Tree(Box[] v,int p,int n,int width){
    if(n==1)return v[p];
    var z=new long[2*width];Array.Copy(v[p].z,z,z.Length);
    for(int i=p+1;i<p+n;i++){
      var u=v[i].z;
      for(int j=0;j<width;j++){
        z[j]=Math.Min(z[j],u[j]);z[j+width]=Math.Max(z[j+width],u[j]);
      }
    }
    int m=0;long h=-1;
    for(int i=0;i<width;i++){
      long r=z[i+width]-z[i];
      if(r>h){h=r;m=i;}
    }
    Array.Sort(v,p,n,Comparer<Box>.Create((x,y)=>{
      int d=x.z[m].CompareTo(y.z[m]);
      if(d!=0)return d;
      if(x.id!=y.id)return x.id-y.id;
      return x.s-y.s;
    }));
    return new Box{size=n,z=z,a=Tree(v,p,n/2,width),b=Tree(v,p+n/2,n-n/2,width)};
  }
  static int Rename(int edge,int[] g){
    int[] M={3,5,6,9,10,12};
    int p=0;
    for(int i=0;i<6;i++)if((edge&(1<<i))!=0){
      int t=0;
      for(int j=0;j<g.Length;j++)if((M[i]&(1<<j))!=0)t|=1<<g[j];
      int a=Array.IndexOf(M,t);OK(a>=0);p|=1<<a;
    }
    return p;
  }
  static int[][][] Exchanges(int k,int[] keys,int[] a,int[] b){
    var L=new List<int[][]>();
    void Rec(int r,int mask,int[] g){
      if(r<k){
        for(int i=0;i<k;i++)if((mask&(1<<i))==0){
          g[r]=i;Rec(r+1,mask|(1<<i),g);
        }
        return;
      }
      if(k==4 && (g[0]>g[1]||g[2]>g[3]))return;
      int n=keys.Length;
      int[] x=new int[a.Length],y=new int[a.Length];
      for(int i=0;i<a.Length;i++){x[i]=Rename(a[i],g);y[i]=Rename(b[i],g);}
      int[][] u=new int[n*n][];
      for(int i=0;i<n*n;i++){
        int s=keys[i/n],t=keys[i%n];var ix=new List<int>();
        for(int j=0;j<x.Length;j++){
          if((s&~x[j])==0&&(t&~y[j])==0)ix.Add(j*6);
          if(s!=t&&(t&~x[j])==0&&(s&~y[j])==0)ix.Add(j*6);
        }
        u[i]=ix.ToArray();
      }
      L.Add(u);
    }
    Rec(0,0,new int[k]);OK(L.Count==6);return L.ToArray();
  }
  static void Batch(List<Box> cores,Term[] tests,int width){
    if(cores.Count==0)return;
    var root=Tree(cores.ToArray(),0,cores.Count,width);
    Parallel.For(0,tests.Length,new ParallelOptions{MaxDegreeOfParallelism=5},i=>{
      try {tests[i].Check(root);}
      catch(Exception x){throw new Exception("test "+i+" "+x.Message);}
    });
    cores.Clear();
  }
  public static void Run(string folder,int k,string side){
    using(var f=new BinaryReader(File.OpenRead(Path.Combine(folder,"tests"+k+side+".bin"))))
    using(var h=new BinaryReader(File.OpenRead(Path.Combine(folder,"five39-"+k+".bin")))){
      int n=f.ReadInt32();
      int[] a=new int[n],b=new int[n];
      for(int i=0;i<n;i++){a[i]=f.ReadInt32();b[i]=f.ReadInt32();}
      int t=f.ReadInt32(),width=n*6;
      var tests=new Term[t];
      for(int i=0;i<t;i++)tests[i]=new Term(f,width);
      OK(f.BaseStream.Position==f.BaseStream.Length);
      int N=h.ReadInt32();var keys=new int[N];
      for(int i=0;i<N;i++)keys[i]=h.ReadInt32();
      var all=Exchanges(k,keys,a,b);
      int[] addr=new int[N*N*6],freq=new int[addr.Length];
      int[] z=new int[width];
      var cores=new List<Box>();
      int e,num=0;
      while((e=h.ReadInt32())>=0){
        int s=h.ReadInt32(),orbit=h.ReadInt32(),nz=h.ReadInt32();
        int m=Bits(e)+Bits(s);
        OK(m<=30&&orbit>0);
        int mass=0;
        for(int i=0;i<nz;i++){
          int j=addr[i]=h.ReadUInt16(),x=freq[i]=h.ReadInt32();
          OK(x>0 && (i==0||j>addr[i-1]) && j/(6*N)<=j/6%N);
          mass+=x*(j/(6*N)==j/6%N?1:2);
        }
        OK(mass==1<<m);
        foreach(var u in all){
          Array.Clear(z,0,z.Length);
          for(int i=0;i<nz;i++){
            int r=addr[i]%6;
            foreach(int j in u[addr[i]/6])z[j+r]+=freq[i];
          }
          var y=new long[2*width];
          for(int j=0;j<width;j+=6)for(int l=0;l<=5;l++){
            long x=(long)z[j+l]*(1L<<(30-m));
            for(int r=0;r<=5-l;r++)y[j+r]+=x*bin[(5-l)*6+r];
          }
          Array.Copy(y,0,y,width,width);
          cores.Add(new Box{id=e,s=s,size=1,z=y});
        }
        num++;
        if(cores.Count>=12000)Batch(cores,tests,width);
        if(num%50000==0)Console.WriteLine("k={0} {1} reached {2}",k,side,num);
      }
      Batch(cores,tests,width);
      OK(h.BaseStream.Position==h.BaseStream.Length);
      Console.WriteLine("k={0} side={1} records={2} cores={3} tests={4}",k,side,n,num,t);
      long visits=0,leaves=0,total=0;
      foreach(var p in tests){
        OK(p.cover==num*6L);
        visits+=p.blocks;leaves+=p.leaves;total+=p.cover;
      }
      Console.WriteLine("PASS boxes={0} singleton={1} covered={2}",visits,leaves,total);
    }
  }
}
