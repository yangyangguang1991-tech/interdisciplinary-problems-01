// Exact simultaneous sign check. Integer boxes cover whole groups of cores.
using System;
using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;
public static class Boxes39 {
  static void OK(bool x){if(!x)throw new Exception("box check");}
  static int Bits(int n){int t=0;for(;n!=0;n&=n-1)t++;return t;}
  static int[] bin={1,0,0,0,0, 1,1,0,0,0, 1,2,1,0,0, 1,3,3,1,0, 1,4,6,4,1};
  class Box {
    public int id,s,size;
    public int[] z;
    public Box a,b;
  }
  class Term {
    public int[][] j;
    public long[][] w;
    public int size;
    public long blocks,leaves,cover;
    public Term(BinaryReader f,int width){
      int n=f.ReadInt32();
      List<int>[] p=new List<int>[48];List<long>[] l=new List<long>[48];
      size=0;
      for(int i=0;i<n;i++){
        int j=f.ReadInt32()*5,d=f.ReadInt32();
        OK(j>=0 && j<width && d>0 && d+4<=48);
        size=Math.Max(size,d+4);
        for(int t=0;t<d;t++){
          long v=f.ReadInt64();if(v==0)continue;
          for(int r=0;r<=4;r++){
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
      }
    }
    public void Check(Box a){
      var x=a.z;
      blocks++;
      for(int t=0;t<size;t++){
        var q=j[t];var r=w[t];
        long v=0;
        for(int i=0;i<q.Length;i++)v+=x[q[i]]*r[i];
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
    var z=new int[2*width];Array.Copy(v[p].z,z,z.Length);
    for(int i=p+1;i<p+n;i++){
      var u=v[i].z;
      for(int j=0;j<width;j++){
        z[j]=Math.Min(z[j],u[j]);z[j+width]=Math.Max(z[j+width],u[j]);
      }
    }
    int m=0,h=-1;
    for(int i=0;i<width;i++){
      int r=z[i+width]-z[i];
      if(r>h){h=r;m=i;}
    }
    Array.Sort(v,p,n,Comparer<Box>.Create((x,y)=>{
      int d=x.z[m]-y.z[m];
      if(d!=0)return d;
      if(x.id!=y.id)return x.id-y.id;
      return x.s-y.s;
    }));
    return new Box{size=n,z=z,a=Tree(v,p,n/2,width),b=Tree(v,p+n/2,n-n/2,width)};
  }
  static Box Cores(string path,int[] c,int[] d){
    var cores=new List<Box>();
    int width=5*c.Length;
    using(var f=new BinaryReader(File.OpenRead(path))){
      int n=f.ReadInt32();
      var keys=new int[n];
      for(int j=0;j<n;j++)keys[j]=f.ReadInt32();
      var use=new int[n*n][];
      for(int i=0;i<n*n;i++){
        var ix=new List<int>();
        for(int j=0;j<c.Length;j++)
          if((keys[i/n]&~c[j])==0 && (keys[i%n]&~d[j])==0)ix.Add(j*5);
        use[i]=ix.ToArray();
      }
      int e;
      while((e=f.ReadInt32())>=0){
        int s=f.ReadInt32(),orbit=f.ReadInt32(),n0=f.ReadInt32();
        int m=Bits(e)+Bits(s);
        int[] pairs={3,5,6,9,10,12};int used=0;
        for(int i=0;i<6;i++)if((e&(1<<i))!=0)used|=pairs[i];
        int actual=Bits(used);
        OK(m<=22 && orbit>0);
        int[] z=new int[2*width],all=new int[n*n*5];
        int mass=0;
        for(int t=0;t<n0;t++){
          int a=f.ReadInt32(),v=f.ReadInt32();
          OK(v>0 && all[a]==0);all[a]=v;mass+=v;
          int k=a%5;
          foreach(int j in use[a/5])z[j+k]+=v;
        }
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int l=0;l<5;l++)
          OK(all[5*(i*n+j)+l]==all[5*(j*n+i)+l]);
        OK(mass==1<<m);
        int[] y=new int[2*width];
        for(int i=0;i<width;i+=5)for(int k=0;k<5;k++){
          int x=z[i+k]*(1<<(22-m));
          if(x==0)continue;
          OK(k<=actual);
          for(int r=0;r<=actual-k;r++)y[i+r]+=x*bin[5*(actual-k)+r];
        }
        Array.Copy(y,0,y,width,width);
        cores.Add(new Box{id=e,s=s,size=1,z=y});
      }
      OK(f.BaseStream.Position==f.BaseStream.Length);
    }
    return Tree(cores.ToArray(),0,cores.Count,width);
  }
  public static void Run(string folder,int k,string side){
    using(var f=new BinaryReader(File.OpenRead(Path.Combine(folder,"tests"+k+side+".bin")))){
      int n=f.ReadInt32();
      int[] a=new int[n],b=new int[n];
      for(int i=0;i<n;i++){a[i]=f.ReadInt32();b[i]=f.ReadInt32();}
      var root=Cores(Path.Combine(folder,"in39-"+k+".bin"),a,b);
      int t=f.ReadInt32();
      var tests=new Term[t];
      for(int i=0;i<t;i++)tests[i]=new Term(f,n*5);
      OK(f.BaseStream.Position==f.BaseStream.Length);
      Console.WriteLine("k={0} side={1} records={2} cores={3} tests={4}",k,side,n,root.size,t);
      Parallel.For(0,t,new ParallelOptions{MaxDegreeOfParallelism=4},i=>{
          try {tests[i].Check(root);}
          catch(Exception x){throw new Exception("test "+i+" "+x.Message);}
      });
      long visits=0,leaves=0,total=0;
      foreach(var p in tests){
        OK(p.cover==root.size);
        visits+=p.blocks;leaves+=p.leaves;total+=p.cover;
      }
      Console.WriteLine("PASS boxes={0} singleton={1} covered={2}",visits,leaves,total);
    }
  }
}
