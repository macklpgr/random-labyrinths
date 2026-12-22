// Compile with assertions enabled. A corner is a side of one or two unit cells.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
using namespace std;
struct UF {
    int p[32];
    UF() {iota(p,p+32,0);}
    int get(int a) {return p[a]==a?a:p[a]=get(p[a]);}
    void join(int a,int b) {p[get(a)]=get(b);}
};
int main(){
    constexpr int n=3, V=(n+1)*(n+1), E=2*n*(n+1), N=n*n;
    int a[E],b[E],id[V][V]={},k=0;
    for(int u=0;u<V;u++) for(int v=u+1;v<V;v++)
        if((v==u+1 && v/(n+1)==u/(n+1)) || v==u+n+1){
            id[u][v]=id[v][u]=k;
            a[k]=u; b[k]=v;
            if((u+u/(n+1))%2) swap(a[k],b[k]); // checkerboard
            k++;
        }
    assert(k==E);
    int cell[N][4];
    for(int j=0;j<n;j++) for(int i=0;i<n;i++){
        int u=i+(n+1)*j, t=j*n+i;
        int z[]={u,u+1,u+n+2,u+n+1};
        for(int r=0;r<4;r++)cell[t][r]=id[z[r]][z[(r+1)%4]];
    }
    uint32_t common[1<<N][E];
    for(auto& row:common)for(auto& mask:row)mask=(1u<<E)-1;
    for(int code=0;code<(1<<(2*N));code++){
        UF paths;int fused=0;
        for(int t=0;t<N;t++){
            int s=(code>>(2*t))&3;
            auto q=cell[t];
            if(s==3){fused|=1<<t;for(int r=1;r<4;r++)paths.join(q[0],q[r]);}
            else {int r=s+1;paths.join(q[0],q[r]);paths.join(q[r==1?2:1],q[r==3?2:3]);}
        }
        uint32_t block[E]={};
        for(int e=0;e<E;e++)block[paths.get(e)]|=1u<<e;
        for(int e=0;e<E;e++)common[fused][e]&=block[paths.get(e)];
    }
    long checks=0,forced=0;
    for(int f=0;f<(1<<N);f++){
        UF diag;
        for(int t=0;t<N;t++)if(f&(1<<t)){
            int u=t%n+(n+1)*(t/n);
            diag.join(u,u+n+2);diag.join(u+1,u+n+1);
        }
        for(int e=0;e<E;e++)for(int r=e+1;r<E;r++){
            bool predicted=diag.get(a[e])==diag.get(a[r]) && diag.get(b[e])==diag.get(b[r]);
            bool actual=(common[f][e]>>r)&1u;
            assert(actual==predicted);
            checks++;forced+=predicted;
        }
    }
    cout<<(1<<(2*N))<<" configurations, "<<(1<<N)<<" fusion sets, "<<checks<<" tests, "<<forced<<" forced pairs, zero disagreements.\n";
}
