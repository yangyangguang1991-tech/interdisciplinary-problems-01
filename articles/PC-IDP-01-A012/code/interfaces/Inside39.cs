// Exact complementary coloring table on the internal graph.
// k terminals and four padded internal vertices. Terminal-terminal edges
// and isolated centers with spokes are handled by a separate calculation.
using System;
using System.IO;
using System.Collections.Generic;
public static class Inside39 {
  static int k,N,M,mask;
  static int[] edge=new int[6],pc;
  static int[][] tab,px;
  static int[] remap;
  static int[] cell;
  static long[] count,ways,ordinary;
  static BinaryWriter file;
  static void OK(bool x){if(!x)throw new Exception("internal check");}
  static int Bits(int x){int n=0;while(x!=0){n++;x&=x-1;}return n;}
  static int Pairs(int e,int[] perm){
    int r=0;
    for(int j=0;j<6;j++)if((e&(1<<j))!=0){
      int z=0;
      for(int i=0;i<4;i++)if((edge[j]&(1<<i))!=0)z|=1<<perm[i];
      r|=1<<Array.IndexOf(edge,z);
    }
    return r;
  }
  static bool Eligible(int d,int u){return d==0?u==0:d+Bits(u)>=3;}
  static int[] Partition(int e){
    int[] g={1,2,4,8};
    for(int j=0;j<6;j++)if((e&(1<<j))!=0){
      int u=0;
      for(int i=0;i<4;i++)if((edge[j]&(1<<i))!=0)u|=g[i];
      for(int i=0;i<4;i++)if((g[i]&u)!=0)g[i]=u;
    }
    return g;
  }
  // Encode the terminal relation by a six-bit set of equivalent pairs;
  // add 64 times the number of hidden components.
  static int[] Table(int e){
    var g=Partition(e);
    int[] r=new int[N];
    int[] z=new int[4],p=new int[4];
    for(int u=0;u<N;u++){
      int h=0;
      for(int i=0;i<4;i++){z[i]=(u>>(k*i))&mask;p[i]=1<<i;}
      for(int b=0;b<4;b++)if((g[b]&((1<<b)-1))==0){
        int a=0;
        for(int i=b;i<4;i++)if(g[b]==g[i])a|=z[i];
        if(a==0){h++;continue;}
        for(int i=0;i<k;i++)if((a&(1<<i))!=0)a|=p[i];
        for(int i=0;i<k;i++)if((a&(1<<i))!=0)p[i]=a;
      }
      int m=0;
      for(int j=0;j<6;j++){
        int s=edge[j],i=0;while((s&(1<<i))==0)i++;
        if((p[i]&s)==s)m|=1<<j;
      }
      r[u]=m+64*h;
    }
    return r;
  }
  static void Record(int e,int s,int d,int orbit){
    int all=0;
    Array.Clear(cell,0,cell.Length);
    for(int a=e;;a=(a-1)&e){
      var t=tab[a];var v=tab[e^a];
      for(int u=s;;u=(u-1)&s){
        int x=t[u],y=v[u^s];
        int j=remap[x&63],i=remap[y&63],f=(x>>6)+(y>>6)-2*(4-d);
        OK(f>=0 && f<=d && i>=0 && j>=0);
        cell[5*(i*M+j)+f]++;all++;
        if(u==0)break;
      }
      if(a==0)break;
    }
    int n=pc[s]+Bits(e);
    OK(all==1<<n);
    file.Write(e);file.Write(s);file.Write(orbit);
    int used=0;
    for(int i=0;i<cell.Length;i++)if(cell[i]!=0)used++;
    file.Write(used);
    for(int i=0;i<cell.Length;i++)if(cell[i]!=0){
      file.Write(i);file.Write(cell[i]);
    }
    count[d]++;ways[d]+=all;ordinary[d]+=orbit;
  }
  static void Solve(int e,List<int[]> group){
    var perm=new List<int[]>();
    foreach(var g in group){
      int f=Pairs(e,g);
      if(f<e)return;
      if(f==e)perm.Add(g);
    }
    int[] deg=new int[4];int d=0;
    for(int i=0;i<4;i++){
      for(int j=0;j<6;j++)if((e&(1<<j))!=0 && (edge[j]&(1<<i))!=0)deg[i]++;
      if(deg[i]>0)d++;
    }
    for(int s=0;s<N;s++){
      bool ok=true;
      for(int i=0;i<4;i++)if(!Eligible(deg[i],(s>>(k*i))&mask)){ok=false;break;}
      if(!ok || (e==63 && s==0))continue;
      int eq=0;
      foreach(var g in perm){
        int x=0;
        for(int j=0;j<4;j++)x|=((s>>(k*j))&mask)<<(k*g[j]);
        foreach(var p in px){
          int t=p[x];if(t<s){ok=false;break;}
          if(t==s)eq++;
        }
        if(!ok)break;
      }
      if(ok){
        OK(eq>0&&(group.Count*px.Length)%eq==0);
        Record(e,s,d,group.Count*px.Length/eq);
      }
    }
  }
  public static void Run(int terminals,string filename){
    k=terminals;OK(k==3||k==4);
    mask=(1<<k)-1;N=1<<(k*4);
    int q=0;
    for(int e=0;e<16;e++)if(Bits(e)==2)edge[q++]=e;
    var group=new List<int[]>();
    for(int i=0;i<256;i++){
      int[] g=new int[4];int v=0;
      for(int j=0;j<4;j++){g[j]=(i>>(2*j))&3;v|=1<<g[j];}
      if(v==15)group.Add(g);
    }
    OK(group.Count==24);
    pc=new int[N];for(int s=0;s<N;s++)pc[s]=Bits(s);
    px=new int[k==4?4:1][];
    for(int f=0;f<px.Length;f++){
      px[f]=new int[N];
      for(int s=0;s<N;s++)for(int i=0;i<4*k;i++)if((s&(1<<i))!=0){
        int g=k==3?0:((f>>(i%4/2))&1);
        px[f][s]|=1<<(i^g);
      }
    }
    tab=new int[64][];
    for(int e=0;e<64;e++)tab[e]=Table(e);
    remap=new int[64];M=0;
    for(int i=0;i<64;i++){
      var t=Partition(i);int n=0;foreach(int x in t)n+=Bits(x)-1;
      remap[i]=(n==2*Bits(i)&&(k==4||t[3]==8))?M++:-1;
    }
    OK(M==(k==4?15:5));
    cell=new int[5*M*M];count=new long[5];ways=new long[5];ordinary=new long[5];
    using(file=new BinaryWriter(File.Open(filename,FileMode.Create))){
      file.Write(M);
      for(int i=0;i<64;i++)if(remap[i]>=0)file.Write(i);
      for(int e=0;e<64;e++)Solve(e,group);
      file.Write(-1);
    }
    long[] expect=new long[5];
    for(int e=0;e<64;e++){
      int d=0;long t=1;
      for(int i=0;i<4;i++){
        int r=0;
        for(int j=0;j<6;j++)if((e&(1<<j))!=0 && (edge[j]&(1<<i))!=0)r++;
        if(r>0)d++;
        int a=0;
        for(int u=0;u<=mask;u++)if(Eligible(r,u))a++;
        t*=a;
      }
      expect[d]+=t-(e==63?1:0);
    }
    for(int d=0;d<=4;d++){
      OK(ordinary[d]==expect[d]);
      Console.WriteLine("k={0} d={1} representatives={2} labeled={3} colorings={4}",k,d,count[d],ordinary[d],ways[d]);
    }
  }
}
