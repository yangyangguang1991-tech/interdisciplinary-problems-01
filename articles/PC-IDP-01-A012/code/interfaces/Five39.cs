// Five non-isolated internal vertices and k marked vertices.
// Run independently for k=3,4. Colors reversed together give equal counts.
using System;
using System.IO;
using System.Collections.Generic;
using System.Threading.Tasks;

public static class Five39 {
  static int[] masks=new int[10],link,canon,stab,pc,rel;
  static int k,N,M;
  static byte[][] tab;
  static BinaryWriter file;
  static long ordinary,ways,expected;
  static int reps;
  static void OK(bool x){if(!x)throw new Exception("five vertices");}
  static int Bits(int x){int n=0;while(x!=0){n++;x&=x-1;}return n;}
  static List<int[]> Perm(int n){
    var L=new List<int[]>();
    void Rec(int j,int used,int[] g){
      if(j==n){L.Add((int[])g.Clone());return;}
      for(int a=0;a<n;a++)if((used&(1<<a))==0){
        g[j]=a;Rec(j+1,used|(1<<a),g);
      }
    }
    Rec(0,0,new int[n]);return L;
  }
  static int Pairs(int i,int[] perm){
    int r=0;
    for(int j=0;j<10;j++)if((i&(1<<j))!=0){
      int e=0;
      for(int z=0;z<5;z++)if((masks[j]&(1<<z))!=0)e|=1<<perm[z];
      r|=1<<Array.IndexOf(masks,e);
    }
    return r;
  }
  static int[] Part(int e){
    int[] g={1,2,4,8,16};
    for(int j=0;j<10;j++)if((e&(1<<j))!=0){
      int z=0;
      for(int i=0;i<5;i++)if((masks[j]&(1<<i))!=0)z|=g[i];
      for(int i=0;i<5;i++)if((g[i]&z)!=0)g[i]=z;
    }
    return g;
  }
  static int Closure(int e){
    var p=Part(e);
    int z=0;
    for(int i=0;i<10;i++)foreach(int b in p)
      if((b&masks[i])==masks[i])z|=1<<i;
    return z;
  }
  static byte[] Lookup(int e){
    // A cluster transmits the union of its incident terminal sets.
    var p=Part(e);
    var blocks=new List<int>();
    for(int i=0;i<5;i++)if((p[i]&((1<<i)-1))==0){
      int b=0;
      for(int j=0;j<5;j++)if((p[i]&(1<<j))!=0)b|=((1<<k)-1)<<(j*k);
      blocks.Add(b);
    }
    int[] code=new int[1<<k];
    for(int a=0;a<code.Length;a++)
      for(int i=0;i<6;i++)if((masks[i]&a)==masks[i])code[a]|=1<<i;
    int[] tr=new int[64];
    for(int i=0;i<64;i++)tr[i]=Array.IndexOf(rel,Closure(i));
    byte[] t=new byte[N];
    for(int a=0;a<N;a++){
      int empty=0,g=0;
      foreach(int b in blocks){
        int x=b&a;
        if(x==0){empty++;continue;}
        x|=x>>(k*2);x|=x>>k;x|=x>>(k*4);
        g|=code[x&((1<<k)-1)];
      }
      t[a]=(byte)(tr[g]+M*empty);
    }
    return t;
  }
  static void Prepare(){
    int q=0;
    for(int i=0;i<32;i++)if(Bits(i)==2)masks[q++]=i;
    var tmp=new List<int>();
    for(int i=0;i<(1<<(k*(k-1)/2));i++)if(Closure(i)==i)tmp.Add(i);
    rel=tmp.ToArray();M=rel.Length;OK(M==(k==3?5:15));
    link=new int[1024];
    var lookup=new List<int>();
    for(int i=0;i<1024;i++){
      int t=Closure(i);
      if(!lookup.Contains(t))lookup.Add(t);
      link[i]=lookup.IndexOf(t);
    }
    OK(lookup.Count==52);
    tab=new byte[52][];
    Parallel.For(0,52,new ParallelOptions{MaxDegreeOfParallelism=4},
      i=>tab[i]=Lookup(lookup[i]));
    pc=new int[N];canon=new int[N];stab=new int[N];
    for(int i=0;i<N;i++){pc[i]=Bits(i);canon[i]=i;}
    foreach(var g in Perm(k)){
      int[] d=new int[1<<k];
      for(int i=0;i<d.Length;i++)
        for(int j=0;j<k;j++)if((i&(1<<j))!=0)d[i]|=1<<g[j];
      for(int i=0;i<N;i++){
        int r=0;
        for(int j=0;j<5;j++)r|=d[(i>>(k*j))&((1<<k)-1)]<<(k*j);
        canon[i]=Math.Min(canon[i],r);
        if(i==r)stab[i]++;
      }
    }
  }
  class Row {public int s,orbit;public int[] values;}
  static void Internal(int e,List<int[]> group){
    int[] need=new int[5];long all=1;
    for(int i=0;i<5;i++){
      int d=0;for(int j=0;j<10;j++)if((e&(1<<j))!=0&&(masks[j]&(1<<i))!=0)d++;
      if(d==0)return;
      need[i]=3-d;int count=0;
      for(int a=0;a<(1<<k);a++)if(pc[a]>=need[i])count++;
      all*=count;
    }
    if(Array.TrueForAll(need,d=>d<=0))all--;
    expected+=all;
    var aut=new List<int[]>();
    foreach(var g in group){
      int t=Pairs(e,g);
      if(t<e)return;
      if(t==e)aut.Add(g);
    }
    int order=group.Count*(k==3?6:24);
    var rows=new List<Row>();
    for(int s=1;s<N;s++){
      if(s!=canon[s])continue;
      bool ok=true;
      for(int i=0;i<5;i++)if(pc[(s>>(i*k))&((1<<k)-1)]<need[i]){ok=false;break;}
      if(!ok)continue;
      int eq=0;
      foreach(int[] g in aut){
        int r=0;
        for(int j=0;j<5;j++)r|=((s>>(k*j))&((1<<k)-1))<<(k*g[j]);
        if(canon[r]<s){ok=false;break;}
        if(canon[r]==s)eq+=stab[r];
      }
      if(ok){
        OK(eq>0 && order%eq==0);
        rows.Add(new Row{s=s,orbit=order/eq,values=new int[M*M*6]});
      }
    }
    var hist=new int[52*52];
    for(int a=e;a>0;a=(a-1)&e){
      if(a<(e^a))break;
      int i=link[a],j=link[e^a];hist[52*Math.Min(i,j)+Math.Max(i,j)]++;
    }
    // The omitted half is the global color swap, restored below.
    var colors=new List<int>();
    for(int i=0;i<hist.Length;i++)if(hist[i]!=0)colors.Add(i);
    var map=new int[16384];var rev=new int[16384];
    for(int i=0;i<6*M;i++)for(int j=0;j<6*M;j++)
      if(i/M+j/M<=5){
        int h=i/M+j/M,ix=(i<<7)+j;
        map[ix]=6*((i%M)*M+j%M)+h;
        rev[ix]=6*((j%M)*M+i%M)+h;
      }
    Parallel.For(0,rows.Count,new ParallelOptions{MaxDegreeOfParallelism=4},pos=>{
      var row=rows[pos];var v=row.values;int s=row.s;
      foreach(int p in colors){
        var a=tab[p/52];var b=tab[p%52];int g=hist[p];
        for(int i=s;;i=(i-1)&s){
          int x=(a[i]<<7)+b[s^i];
          v[map[x]]+=g;v[rev[x]]+=g;
          if(i==0)break;
        }
      }
    });
    long local=0;
    foreach(var r in rows){
      int m=pc[r.s]+Bits(e);
      int z=0,nz=0;
      for(int i=0;i<r.values.Length;i++){
        int x=r.values[i];z+=x;
        if(x!=0 && i/(6*M)<=i/6%M)nz++;
      }
      OK(z==1<<m);
      file.Write(e);file.Write(r.s);file.Write(r.orbit);file.Write(nz);
      for(int i=0;i<r.values.Length;i++){
        int x=r.values[i];
        if(x!=0 && i/(6*M)<=i/6%M){
          file.Write((ushort)i);file.Write(x);
        }
      }
      ordinary+=r.orbit;ways+=z;local+=z;reps++;
    }
    Console.WriteLine("core {0} reps {1} colorings {2}",e,rows.Count,local);
  }
  public static void Run(int arity,string filename){
    k=arity;N=1<<(5*k);ordinary=expected=ways=0;reps=0;
    Prepare();var group=Perm(5);
    using(file=new BinaryWriter(File.Open(filename,FileMode.Create))){
      file.Write(M);foreach(int t in rel)file.Write(t);
      for(int e=0;e<1024;e++)Internal(e,group);
      file.Write(-1);
    }
    OK(ordinary==expected);
    Console.WriteLine("PASS k={0} reps={1} labeled={2} covered={3}",k,reps,ordinary,ways);
  }
}
