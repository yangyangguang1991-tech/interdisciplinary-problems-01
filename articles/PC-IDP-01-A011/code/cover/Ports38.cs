// Exact check when all specified vertices are among the k covering vertices.
// Independent representation: a partition is a set of connected pairs.
using System;
using System.Collections.Generic;
public static class Ports38 {
  static int k,K,N,lim;
  static List<int[]> maps,queries;
  static int[] bits,ed,sz,seq;
  static int[] ps;static int[][] mul;
  static int[] types,ranks;
  static long[] orb,labeled,support,tot,yes,both,asum,ssum,ddsum,ny;
  static int max;
  static int[][] nz,weight;
  static int[][] ops;
  static void OK(bool x){if(!x)throw new InvalidOperationException();}
  static int B(int x){int h=0;for(;x!=0;x&=x-1)h++;return h;}
  static int Join(int s,int edge){
    int b=ed[edge];if((s&b)!=0)return -1;
    int u=0,v=0;
    for(int i=0;i<k;i++)if((edge&(1<<i))!=0){
      int c=1<<i;
      for(int j=0;j<k;j++)if(i!=j && (s&ed[(1<<i)|(1<<j)])!=0)c|=1<<j;
      if(u==0)u=c;else v=c;
    }
    for(int i=0;i<k;i++)if((u&(1<<i))!=0)
      for(int j=0;j<k;j++)if((v&(1<<j))!=0)s|=ed[(1<<i)|(1<<j)];
    return s;
  }
  static int Star(int partition,int mask){
    int first=mask&(-mask);
    for(int r=mask^first;r!=0;r&=r-1){
      partition=Join(partition,first|(r&(-r)));if(partition<0)return -1;
    }
    return partition;
  }
  static void Perm(int n,int used,int[] a){
    if(n==k){
      int[] m=new int[K];
      for(int s=1;s<K;s++)for(int j=0;j<k;j++)if((s&(1<<j))!=0)m[s]|=a[j];
      maps.Add(m);return;
    }
    for(int j=1;j<K;j*=2)if((used&j)==0){a[n]=j;Perm(n+1,used|j,a);}
  }
  static void Init(){
    K=1<<k;lim=2*k-4;bits=new int[K];ed=new int[K];
    var E=new List<int>();var T=new List<int>();
    for(int s=0;s<K;s++){
      bits[s]=B(s);if(bits[s]>=2)T.Add(s);
      if(bits[s]==2){ed[s]=1<<E.Count;E.Add(s);}
    }
    types=T.ToArray();
    var l=new List<int>{0};var index=new Dictionary<int,int>{{0,0}};
    var rr=new List<int>{0};
    for(int i=0;i<l.Count;i++)foreach(int e in E){
      int p=Join(l[i],e);
      if(p>=0 && !index.ContainsKey(p)){index[p]=l.Count;l.Add(p);rr.Add(rr[i]+1);}
    }
    ps=l.ToArray();N=ps.Length;
    ranks=rr.ToArray();mul=new int[K][];
    for(int s=0;s<K;s++){
      mul[s]=new int[N];
      for(int i=0;i<N;i++){
        int w=Star(ps[i],s);mul[s][i]=w<0?-1:index[w];
      }
    }
    maps=new List<int[]>();Perm(0,0,new int[k]);
    queries=new List<int[]>();
    foreach(int a in E)foreach(int b in E)if(a<b && (a&b)==0){
      int u=a&(-a),v=b&(-b);
      int[] q={ed[a],ed[b],ed[u|v],ed[(a^u)|(b^v)],ed[u|(b^v)],ed[(a^u)|v]};
      int[] z=new int[N];
      for(int i=0;i<N;i++){
        for(int j=0;j<6;j++)if((ps[i]&q[j])!=0)z[i]|=1<<j;
      }
      queries.Add(z);
    }
    // For each ordered pair of partitions, list only the nonzero events.
    ops=new int[N*N][];
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
      var a=new List<int>();
      for(int t=0;t<queries.Count;t++){
        int p=queries[t][i],q=queries[t][j];
        int u=((p&1)-(q&1))*(((p>>1)&1)-((q>>1)&1));
        int r=((p==1 && q==2)||(p==2 && q==1))?1:
              ((p==0 && q==3)||(p==3 && q==0))?-1:0;
        int x=p==12||p==48?q:q==12||q==48?p:0;
        if(u!=0||r!=0||(x&3)!=0){
          a.Add(t);a.Add(u);a.Add(r);a.Add(x&1);a.Add((x>>1)&1);
        }
      }
      ops[i*N+j]=a.ToArray();
    }
    orbitBuf=new int[lim];
    nz=new int[lim+1][];weight=new int[lim+1][];
    for(int i=0;i<=lim;i++){
      nz[i]=new int[N*N];weight[i]=new int[N*N];
    }
    seq=new int[lim];weight[0][0]=1;sz=new int[lim+1];sz[0]=1;
    uval=new int[queries.Count];aVal=new int[queries.Count];
    bVal=new int[queries.Count];delta=new int[queries.Count];
    Console.WriteLine("k "+k+" Bell "+N+" S_k "+maps.Count+" queries "+queries.Count);
  }
  static int[] orbitBuf,uval,aVal,bVal,delta;
  static int Canonical(int n){
    int h=0;
    foreach(int[] p in maps){
      bool less=false;
      for(int j=0;j<n;j++){
        int x=p[seq[j]];
        if(x<seq[0]){less=true;break;}
        int r=j;
        while(r>0 && orbitBuf[r-1]>x){orbitBuf[r]=orbitBuf[r-1];r--;}
        orbitBuf[r]=x;
      }
      if(less)return 0;
      int i=0;
      while(i<n && orbitBuf[i]==seq[i])i++;
      if(i<n){if(orbitBuf[i]<seq[i])return 0;}
      else h++;
    }
    OK(h>0 && maps.Count%h==0);
    return maps.Count/h;
  }
  // A basis label is the ordered pair (red connectivity,blue connectivity).
  static void Step(int level,int s,int bound){
    var cur=weight[level];var src=nz[level];
    var dest=weight[level+1];var list=nz[level+1];int count=0;
    for(int v=0;v<sz[level];v++){
      int cell=src[v],a=cell/N,b=cell%N,z=cur[cell];
      for(int x=0;;x=(x-s)&s){
        if(bits[s]!=2 || x==0 || x==s){
          int i=mul[x][a],j=mul[s^x][b];
          if(i>=0 && j>=0 && ranks[i]+ranks[j]<=bound){
            int id=i*N+j;
            if(dest[id]==0)list[count++]=id;
            dest[id]+=z;
          }
        }
        if(x==s)break;
      }
    }
    sz[level+1]=count;
  }

  static void Tally(int l,int r,int orbit){
    orb[r]++;labeled[r]+=orbit;support[r]+=sz[l];
    var val=weight[l];var ids=nz[l];
    for(int v=0;v<sz[l];v++){
      int id=ids[v];int z=val[id];var a=ops[id];
      for(int t=0;t<a.Length;t+=5){
        int j=a[t];
        uval[j]+=z*a[t+1];delta[j]+=z*a[t+2];
        aVal[j]+=z*a[t+3];bVal[j]+=z*a[t+4];
      }
    }
    long w=orbit;
    for(int j=0;j<queries.Count;j++){
      int g=uval[j],p=delta[j],a=g-aVal[j],b=g-bVal[j];
      OK(((g|p|a|b)&1)==0 && g>=0 && a>=0 && b>=0 && p>=0);
      if(g>0)yes[r]+=w;
      if(p>0)ny[r]+=w;
      if(a>0 && b>0)both[r]+=w;
      max=Math.Max(max,g/2);
      asum[r]+=w*(g/2);ssum[r]+=w*(Math.Min(a,b)/2);ddsum[r]+=w*(p/2);
      tot[r]+=w;
      uval[j]=delta[j]=aVal[j]=bVal[j]=0;
    }
  }
  static void Grow(int l,int first,int r,int orbit){
    Tally(l,r,orbit);
    if(r==lim)return;
    for(int i=first;i<types.Length;i++){
      int s=types[i],t=r+Math.Max(1,bits[s]-2);
      if(t>lim)continue;
      seq[l]=s;
      int q=Canonical(l+1);
      if(q==0)continue;
      Step(l,s,2*k-2);
      Grow(l+1,bits[s]==2?i+1:i,t,q);
      for(int j=0;j<sz[l+1];j++)weight[l+1][nz[l+1][j]]=0;
    }
  }
  public static void Run(int v){
    OK(v>=4 && v<=6);k=v;Init();
    int l=lim+1;max=0;
    orb=new long[l];labeled=new long[l];support=new long[l];
    tot=new long[l];yes=new long[l];both=new long[l];
    asum=new long[l];ssum=new long[l];ddsum=new long[l];ny=new long[l];
    Grow(0,0,0,1);
    long[] coef=new long[l];coef[0]=1;
    foreach(int s in types){
      if(bits[s]==2){for(int j=lim;j>0;j--)coef[j]+=coef[j-1];}
      else{int t=bits[s]-2;for(int j=t;j<=lim;j++)coef[j]+=coef[j-t];}
    }
    Console.WriteLine("cost orbits labeled cells tests pos marginPos splitPos sum minSum splitSum");
    for(int i=0;i<=lim;i++){
      OK(coef[i]==labeled[i] && tot[i]==labeled[i]*queries.Count);
      Console.WriteLine(String.Join(" ",new long[]{i,orb[i],labeled[i],support[i],tot[i],yes[i],both[i],ny[i],asum[i],ssum[i],ddsum[i]}));
    }
    Console.WriteLine("PASS port tests, maximum covariance coefficient "+max);
  }
}
