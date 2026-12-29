// Independent support census by additive Fourier transform. No bit packing.
using System;
using System.Collections.Generic;
using System.IO;
public static class Walsh243 {
    const int q=243;
    static int Plus(int a,int b) {
        int v=0;
        for(int m=1;m<q;m*=3,a/=3,b/=3)v+=((a+b)%3)*m;
        return v;
    }
    static int[] Log=new int[q],Exp=new int[q-1];
    static int Pow(int x,int j){return x==0?0:Exp[Log[x]*j%242];}
    static int Mul(int a,int b){return a==0||b==0?0:Exp[(Log[a]+Log[b])%242];}
    static int Tr(int x){
        int y=0;
        for(int i=0;i<5;i++){y=Plus(y,x);x=Pow(x,3);}
        if(y>2)throw new Exception();
        return y;
    }
    static int[][] Tab(int j) {
        int[][] T=new int[q][];
        for(int i=0;i<q;i++){
            T[i]=new int[q];
            for(int x=0;x<q;x++)T[i][x]=Tr(Mul(i,Pow(x,j)));
        }
        return T;
    }
    static void Transform(int[] r,int[] s){
        // r+s*omega. Tensor product in the polynomial basis and its dual.
        for(int h=1;h<q;h*=3)
        for(int k=0;k<q;k+=3*h)
        for(int i=k;i<k+h;i++){
            int j=i+h,l=j+h;
            int a=r[i],b=s[i],c=r[j],d=s[j],e=r[l],f=s[l];
            r[i]=a+c+e;s[i]=b+d+f;
            r[j]=a-d-e+f;s[j]=b+c-d-e;
            r[l]=a-c+d-f;s[l]=b-c+e-f;
        }
    }
    public static void Check(string path) {
        int v=1;
        var seen=new HashSet<int>();
        for(int i=0;i<242;i++){
            if(v==0||!seen.Add(v))throw new Exception();
            Exp[i]=v;Log[v]=i;
            v=Plus(v*3%q,new int[]{0,5,7}[v/81]);
        }
        if(v!=1)throw new Exception();
        int[] idx=new int[q];
        for(int i=0;i<q;i++){
            int code=0;
            for(int j=1;j<q;j*=3)code+=Tr(Mul(i,j))*j;
            idx[code]=i;
        }
        if(new HashSet<int>(idx).Count!=q)throw new Exception();
        var A=Tab(4);var B=Tab(10);var C=Tab(13);var D=Tab(31);
        int[] r=new int[q],s=new int[q],p=new int[q],z=new int[q];
        int[] re=new int[15],im=new int[15];
        for(int j=0;j<15;j++){
            re[j]=new int[]{1,0,-1}[j%3];
            im[j]=new int[]{0,1,-1}[j%3];
        }
        var expected=new HashSet<string>(File.ReadAllLines(path));
        int cases=0,hits=0;
        for(int a=0;a<2;a++)for(int b=0;b<(a==0?2:q);b++){
            int m=b;
            for(int i=0;i<5;i++)m=Math.Min(m,Pow(b,(int)Math.Pow(3,i)));
            if(m!=b)continue;
            int w=a==b&&a==0?1:(b<3?242:1210);
            for(int x=0;x<q;x++)p[x]=Pow(x,121)+A[a][x]+B[b][x];
            for(int c=0;c<q;c++) {
                for(int x=0;x<q;x++)z[x]=p[x]+C[c][x];
                for(int d=0;d<q;d++) {
                    cases++;
                    int[] t=D[d];
                    for(int x=0;x<q;x++){
                        int u=z[x]+t[x];r[x]=re[u];s[x]=im[u];
                    }
                    Transform(r,s);
                    for(int j=0;j<q;j++) {
                        int u=r[j],y=s[j];
                        if(2*u-y!=120 && -u-y!=120 && 2*y-u!=120)continue;
                        for(int f=0;f<3;f++) {
                            if((f==0?2*u-y:(f==1?-u-y:2*y-u))!=120)continue;
                            string key=string.Join(" ",a,b,c,d,idx[j],f,w);
                            if(!expected.Remove(key))throw new Exception(key);
                            hits++;
                        }
                    }
                }
            }
        }
        if(cases!=53*243*243 || expected.Count!=0 || hits!=3864)throw new Exception();
        Console.WriteLine("Walsh PASS transforms={0} words={1} hits={2}",cases,729L*cases,hits);
    }
}
