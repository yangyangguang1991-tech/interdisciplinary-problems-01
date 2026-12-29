using System;
using System.Collections.Generic;
// Independent real-even check, z^6 = z+1. No division by 3 in F_729.
public static class Dual729 {
    const int L=728,Q=729;
    static int[] E=new int[L], lg=new int[Q], h=new int[15], c=new int[15];
    static int[,] add=new int[Q,Q], basis=new int[15,15];

    static int[] hist=new int[17];
    static int words,pass,reps;
    static long mass,survive;
    static int A(int a,int b)=>add[a,b];
    static int M(int a,int b)=>a*b==0?0:E[(lg[a]+lg[b])%L];
    static int shift(int a,int v)=>a==0?0:E[(lg[a]+v)%L];
    static int x(int u)=>u==L?0:E[u];
    static int p(int u,int v)=>u==L?L:(u+v)%L;
    static void Setup(){
        for(int i=0;i<Q;i++)for(int j=0;j<Q;j++)
            for(int t=1;t<Q;t*=3)add[i,j]+=t*((i/t+j/t)%3);
        int z=1;
        for(int i=0;i<L;i++){
            if(z==0||i>0&&z==1)throw new Exception();
            E[i]=z;lg[z]=i;
            z=A(3*z%Q,4*(z/243));
        }
        if(z!=1)throw new Exception();
        for(int k=0;k<15;k++){
            int a=k/6,n=a==2?3:6,stride=n==3?28:1;
            int w=1;for(int j=0;j<k%6;j++)w*=3;
            h[k]=(new int[]{4,10,28}[a]*w)%L;
            for(int j=0;j<n;j++)basis[a*6+j,k]=E[(j*stride*w)%L];
        }
    }
    static int[] targets={0,726,720,724,708,718,672,700};
    // Build P^2 and (P^3 - sum of individual cubes)/3 by adjoining one term.
    static int[,] SystemRows(int u,int v,int w){
        int[] a=new int[L],sq=new int[L],g=new int[8],I=new int[17];
        I[0]=0;I[1]=364;
        a[0]=a[364]=1;
        for(int k=0;k<15;k++){
            int f=k/6==0?u:k/6==1?v:w;
            c[k]=x(p(f,0));
            for(int j=0;j<k%6;j++)c[k]=M(c[k],M(c[k],c[k]));
            I[k+2]=364-h[k];a[I[k+2]]=c[k];
        }
        for(int i=0;i<17;i++){
            int j=I[i],b=a[j],b2=M(b,b);
            for(int t=0;t<8;t++){
                int d=targets[t];
                int e=(d+2*L-2*j)%L;
                bool old=false;for(int k=0;k<i;k++)if(I[k]==e)old=true;
                g[t]=A(g[t],A(M(b,sq[(d+L-j)%L]),old?M(b2,a[e]):0));
            }
            for(int k=0;k<i;k++){
                int e=(j+I[k])%L;
                sq[e]=A(sq[e],M(2,M(b,a[I[k]])));
            }
            sq[(2*j)%L]=A(sq[(2*j)%L],b2);
        }
        int[,] mat=new int[30,16];
        for(int j=0;j<=15;j++){
            int[] z=new int[8];
            if(j==15)z=g;
            else for(int t=0;t<8;t++)for(int i=0;i<15;i++)
                z[t]=A(z[t],M(basis[j,i],sq[(targets[t]+L-h[i])%L]));
            for(int t=0;t<5;t++){
                int y=t<2?z[t]:A(z[2*t-2],M(2,M(c[6*(t-2)],z[2*t-1])));
                for(int b=0;b<6;b++,y/=3)mat[t*6+b,j]=y%3;
            }
        }
        return mat;
    }
    static void Check(int[] vec,int mult){
        words++;mass+=mult;
        int[] a=new int[15];
        for(int i=0;i<15;i++)for(int j=0;j<15;j++)a[i]=A(a[i],M(vec[j],basis[j,i]));
        int[] s=new int[Q];s[L]=1;int count=1;
        for(int j=0;j<L;j++){
            int y=A(1,E[364*j%L]);
            for(int k=0;k<15;k++)
                y=A(y,A(shift(a[k],j*h[k]),shift(c[k],j*(364-h[k]))));
            if(y>2)throw new Exception("value");
            s[j]=y==2?-1:y;if(s[j]!=0)count++;
        }
        // All coordinate moments through degree 3, with balanced integer lifts.
        int[,] b=new int[13,Q];
        for(int j=0;j<Q;j++){
            b[0,j]=1;
            for(int i=0;i<2;i++){
                int y=j==L?0:E[(i+1)*j%L];
                for(int k=0;k<6;k++,y/=3)b[1+6*i+k,j]=((y+1)%3)-1;
            }
        }
        for(int t=0;t<13;t++)for(int u=0;u<=t;u++)for(int v=0;v<=u;v++){
            int y=0;
            for(int j=0;j<Q;j++)y+=s[j]*b[t,j]*b[u,j]*b[v,j];
            if(y%9!=0)return;
        }
        pass++;survive+=mult;
        Console.WriteLine("direct moments: multiplicity="+mult+" support="+count);
    }
    // Intersect an affine space with each row in succession.
    static void RunRows(int[,] rows,int mult){
        var space=new List<int[]>();
        int[] origin=new int[16];origin[15]=1;
        for(int i=0;i<15;i++){int[] b=new int[16];b[i]=1;space.Add(b);}
        for(int i=29;i>=0;i--){
            int Value(int[] v){
                int n=0;for(int k=0;k<=15;k++)n+=v[k]*rows[i,k];
                return n%3;
            }
            int j=space.FindIndex(v=>Value(v)!=0);
            if(j<0){
                if(Value(origin)==0)continue;
                hist[0]++;return;
            }
            int[] dir=space[j];space.RemoveAt(j);
            void Cut(int[] v){
                int m=(3-Value(v))*Value(dir);
                for(int k=0;k<15;k++)v[k]=(v[k]+m*dir[k])%3;
            }
            Cut(origin);space.ForEach(Cut);
        }
        hist[space.Count+1]++;
        void Visit(int j){
            if(j==space.Count){Check(origin,mult);return;}
            for(int a=0;a<3;a++){
                Visit(j+1);
                for(int k=0;k<15;k++)origin[k]=(origin[k]+space[j][k])%3;
            }
        }
        Visit(0);
    }
    public static void Run(){
        Setup();
        bool[] seen=new bool[Q*Q*27];
        for(int i=0;i<seen.Length;i++){
            if(seen[i])continue;
            int u=i%Q,v=i/Q%Q,w=i/Q/Q*28;
            var orbit=new HashSet<int>{i};var todo=new Queue<int>();todo.Enqueue(i);
            while(todo.Count>0){
                int z=todo.Dequeue(),a=z%Q,b=z/Q%Q,d=z/Q/Q*28;
                int Step(int x,int y,int t)=>x+Q*(y+Q*(t/28));
                foreach(int j in new int[]{Step(p(a,8),p(b,20),p(d,56)),Step(p(a,2*a),p(b,2*b),p(d,2*d))})
                    if(orbit.Add(j))todo.Enqueue(j);
            }
            foreach(int j in orbit){if(seen[j])throw new Exception();seen[j]=true;}
            reps++;RunRows(SystemRows(u,v,w),orbit.Count);
        }
        Console.WriteLine("independent histogram="+string.Join(",",hist));
        Console.WriteLine("orbit reps="+reps+" words="+words+" weight="+mass+" passed="+pass+" weight="+survive);
        if(reps!=13465||words!=47||mass!=13247||pass!=3||survive!=286)throw new Exception();
    }
}
