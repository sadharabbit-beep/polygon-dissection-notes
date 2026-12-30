// Finite sign-cell verifier for the folded pentagon graph, C++17.
// Enumerates every terminal representative.
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <array>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <deque>
#include <map>
#include <string>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
using namespace std;
// Ring element a + b*phi. f() and t() multiply by phi and phi^-1.
struct Z{
 int a,b;
 Z operator + (Z t) const {return {a+t.a,b+t.b};}
 Z operator - () const {return {-a,-b};}
 Z f()const{return {b,a+b};} Z t()const{return {b-a,a};}
 int s()const {long long u=2LL*a+b;
   assert(-50000000<a && a<50000000 && -50000000<b && b<50000000);
   if(u*b>=0)return ((u+b)>0)-((u+b)<0);
   long long v=u*u-5LL*b*b;return u>0?(v>0?1:-1):(v<0?1:-1);
 }
 bool operator < (Z t)const{return (*this+(-t)).s()<0;}
};
const Z O={0,0},I={1,0},F={0,1};
Z LO={0,2}, HI={25,0};
void sel(int i){} 
struct Cell{
 Z p[10]={O,O,O,O,O,{-400000,0},{-400000,0},{-400000,0},{-400000,0},{-400000,0}};
 bool proj()const{
   Z lo=LO,hi=HI;
   for(int j=0;j<5;j++)if((p[j]+p[j+5]).s()>=0)return false;
   for(int s:{0,5}){
    for(int j=0;j<5;j++){
     Z u=p[s+j],v=p[s+(j+1)%5],w=p[s+(j+3)%5],m=p[5-s+j],l=p[s+(j+4)%5];
     Z z=(u+v+w.f()).t().t().t(), y=(l+v+m.t()).t();
     if(s==0)lo=max(lo,max(z,y));else hi=min(hi,min(-z,-y));
    }
   }
   return lo<hi;
 }
 void print()const{for(auto v:p)printf(" %d,%d",v.a,v.b);puts("");}
};
using key=array<int,4>;
struct Branch{
 int pos=-1;Z t=O;int ch=0;
 vector<key> pts,adj;
};
vector<Branch> tree(1);
vector<int>stackid;
int cursor=0;
vector<Cell> todo;
Cell cell;
// Test d_j > t. Retain every feasible opposite branch for later evaluation.
bool ask(int j,Z t){
 if(!(cell.p[j]<t))return true;
 if(!(cell.p[j+5]<-t))return false;
 Cell left=cell;left.p[j+5]=-t;
 cell.p[j]=t;
 if(!cell.proj()){cell=left;return false;}
 if(left.proj()){
  todo.push_back(left);
  if(cursor>=0){auto &b=tree[cursor]; b.pos=j;b.t=t;b.ch=(int)tree.size(); stackid.push_back(b.ch);cursor=b.ch+1;tree.resize(cursor+1);}
 }
 return true;
}
const int maxV=20000;
struct Vtx{
 key m; int d; Z p[5]; int inside;
};
const Z ff[]={O,F,I,-I,-F};
int tick=0, nv,vis[1<<17],idx[1<<17],far=0;
Vtx vtx[maxV];
void fail(const char *s,int x,int l){
 printf("FAIL %s x=%d l=%d nv=%d\n",s,x,l,nv);cell.print();exit(1);
}
// Evaluate membership of the primitive site with normalised index m.
int get(key m,int depth){
 unsigned z=0;for(int x:m)z=z*16777619u+unsigned(x);z=(z^(z>>15))*0x8349a871u; z^=z>>16;
 int h=z&131071;
 while(vis[h]==tick&&vtx[idx[h]].m!=m)h=(h+1)&131071;
 if(vis[h]==tick)return idx[h];
 if(++nv>=maxV)fail("nodes",0,0);
 vis[h]=tick;idx[h]=nv;auto&t=vtx[nv];t.m=m;t.d=depth;far=max(far,depth);
 for(int j=0;j<5;j++){
  Z q=O;for(int i=0;i<4;i++){Z k=ff[(i-j+5)%5];q=q+Z{k.a*m[i],k.b*m[i]};}
  t.p[j]=q;
 }
 t.inside=1;
 for(int j=0;j<5;j++)if(!(cell.p[j+5]<-t.p[j]))return t.inside=0,nv;
 for(int j=0;j<5;j++)if(!ask(j,t.p[j]))return t.inside=0,nv;
 return nv;
}
string order;
struct Stage{
 int stamp=0;int rep=0;int gone=-1;bool ready=false;
 vector<int> g,pending,members;
};
constexpr int MAXL=14;
Stage stages[MAXL][maxV];
Stage& st(int l,int x){
 auto&t=stages[l][x];if(t.stamp!=tick){
 t.stamp=tick;t.rep=0;t.gone=-1;t.ready=false;t.g.clear();t.pending.clear();t.members.clear();
 }
 return t;
}
const vector<int>& graph(int l,int x);
int deg(int l,int x){return (int)graph(l,x).size();}
bool removed(int l,int x){
 auto&t=st(l,x);
 if(t.gone<0){
  t.gone=0;auto &list=graph(l-1,x);
  if(list.size()==1)t.gone=1;
  else for(int y:list)if(deg(l-1,y)==1){t.gone=1;break;}
 }
 return t.gone!=0;
}
int maxD[MAXL],maxC[MAXL],maxE[MAXL],maxT[MAXL],loops[MAXL];
int walk(int l,int x,int y,int&n){
 n=1;
 while(deg(l,y)==2){
  auto&g=graph(l,y);int z=g[0]==x?g[1]:g[0];x=y;y=z;
  if(++n>180)fail("chain",x,l);
 }
 maxD[l]=max(maxD[l],n);
 return y;
}
// Compress a connected component of terminals joined by even-length chains.
// cnt counts each such chain twice. A unicyclic component consumes itself.
int cluster(int l,int x){
 auto&t=st(l,x);
 if(t.rep!=0)return t.rep;
 vector<int> group={x};t.rep=x;int cnt=0;
 for(int i=0;i<int(group.size());i++){
  int v=group[i];
  for(int w:graph(l-1,v)){
   int k=0,u=walk(l-1,v,w,k);
   if(k%2)t.pending.push_back(u);else{
    cnt++;auto &s=st(l,u);
    if(s.rep==0){s.rep=x;group.push_back(u);}
    else assert(s.rep==x);
   }
  }
  if(group.size()>200)fail("cluster",x,l);
 }
 maxC[l]=max(maxC[l],int(group.size()));
 if(cnt>int(group.size())*2)fail("over-cycle",x,l);
 if(cnt==int(group.size())*2){for(int y:group)st(l,y).rep=-1;maxE[l]=max(maxE[l],(int)group.size());}
 t.members=group;return t.rep;
}
const vector<int>& graph(int l,int x){
 auto&t=st(l,x);if(t.ready)return t.g;
 if(l==0){
  auto&m=vtx[x].m;int j=2*(m[0]+m[1]+m[2]+m[3]);j=(j%5+5)%5;
  for(int sg:{-1,1})for(int i:{j,(j+5+sg*2)%5}){
    auto k=m;if(i==4){for(int&t:k)t-=sg;}else k[i]+=sg;
    int y=get(k,vtx[x].d+1);
    if(vtx[y].inside)t.g.push_back(y);
  }
 }else if(order[l-1]=='L'){
   for(int w:graph(l-1,x))if(!removed(l,w))t.g.push_back(w);
 }else{
   assert(t.rep==x);
   for(int y:t.pending){int w=cluster(l,y);if(w>0&&w!=x)t.g.push_back(w);}
   sort(t.g.begin(),t.g.end());
   t.g.erase(unique(t.g.begin(),t.g.end()),t.g.end());
 }
 t.ready=true;return t.g;
}
// A contracted vertex is represented by all of its primitive terminal roots.
void collect(int l,int x,vector<key>&out){
 if(l<=0||order[l-1]=='L'){out.push_back(vtx[x].m);return;}
 auto&v=st(l,x);
 for(int y:v.members)collect(l-1,y,out);
}
void record(int l,int x){
 auto&b=tree[cursor];
 collect(l,x,b.pts);
 sort(b.pts.begin(),b.pts.end());
 for(int y:graph(l,x))b.adj.push_back(vtx[y].m);
}
int rotation(key x){return ((x[0]+x[1]+x[2]+x[3])*2%5+5)%5;}
int at(key m,int j){return j==4?0:m[j];}
key compose(key m,key u,int j){
 int c=at(u,(9-j)%5);
 for(int i=0;i<4;i++)m[i]+=at(u,(i+5-j)%5)-c;
 return m;
}
