// C++17. Finite sign-cell verifier for bypassing deleted components.
// Run: bypass (no arguments).
// Every comparison is strict at generic coordinates; signs are exact.
// LO and HI are bounds on 2*a in Z[phi]. The upper limit on each d_i
// exceeds 25*phi^2 and so works on every branch.  A zero or nonzero
// exit status reports successful exhaustion or a failed check respectively.
#include <array>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <deque>
#include <map>
#include <string>
#include <utility>
#include <cmath>
#include <cstdint>
#include <cstdlib>
using namespace std;
struct Z{
 int a,b;
 Z operator + (Z t) const {return {a+t.a,b+t.b};}
 Z operator - () const {return {-a,-b};}
 Z f()const{return {b,a+b};} Z t()const{return {b-a,a};}

 int s()const {long long u=2LL*a+b;
   if(a<=-50000000 || a>=50000000 || b<=-50000000 || b>=50000000)abort();
   if(u*b>=0)return ((u+b)>0)-((u+b)<0);
   long long v=u*u-5LL*b*b;return u>0?(v>0?1:-1):(v<0?1:-1);
 }
 bool operator < (Z t)const{return (*this+(-t)).s()<0;}
};
const Z O={0,0},I={1,0},F={0,1};
Z LO={0,2},HI={25,0};
struct Cell{
 Z p[10]={O,O,O,O,O,{-100,0},{-100,0},{-100,0},{-100,0},{-100,0}};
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
vector<Cell> todo;
Cell cell;
bool ask(int j,Z t){
 if(!(cell.p[j]<t))return true;
 if(!(cell.p[j+5]<-t))return false;
 Cell left=cell;left.p[j+5]=-t;
 cell.p[j]=t;
 if(!cell.proj()){cell=left;return false;}
 if(left.proj())todo.push_back(left);
 return true;
}
const int maxV=20000;
using key=array<int,4>;
struct Vtx{
 key m; int d; Z p[5]; int inside;
};
const Z ff[]={O,F,I,-I,-F};
int tick=0, nv,vis[1<<17],idx[1<<17],far=0;
Vtx vtx[maxV];
void fail(const char *s,int x,int l){
 printf("FAIL %s x=%d l=%d nv=%d\n",s,x,l,nv);cell.print();exit(1);
}
int get(key m,int depth){
 if(depth<0 || depth>1000)fail("depth",0,0);
 for(int u:m)if(u < -depth || u > depth)fail("index size",0,0);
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
 vector<int> g,pending;
};
constexpr int MAXL=14;
Stage stages[MAXL][maxV];
Stage& st(int l,int x){
 auto&t=stages[l][x];if(t.stamp!=tick){
 t.stamp=tick;t.rep=0;t.gone=-1;t.ready=false;t.g.clear();t.pending.clear();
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
    else if(s.rep!=x)fail("cluster conflict",u,l);
   }
  }
  if(group.size()>200)fail("cluster",x,l);
 }
 maxC[l]=max(maxC[l],int(group.size()));
 if(cnt>int(group.size())*2)fail("over-cycle",x,l);
 if(cnt==int(group.size())*2){for(int y:group)st(l,y).rep=-1;maxE[l]=max(maxE[l],(int)group.size());}
 return t.rep;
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
   if(t.rep!=x)fail("bad representative",x,l);
   for(int y:t.pending){int w=cluster(l,y);if(w>0&&w!=x)t.g.push_back(w);}
   sort(t.g.begin(),t.g.end());
   t.g.erase(unique(t.g.begin(),t.g.end()),t.g.end());
 }
 t.ready=true;return t.g;
}
map<int,int> hist,paths;
int countGone=0,last=0, stage;
bool seen(int x,vector<int>& q){
 for(int i:q)if(x==i)return true;
 q.push_back(x);return false;
}
void candidates(int start){
 int l=stage-1;
 auto before=[&](int x){
   vector<int> ns;
   if(l==3){
     for(int y:graph(l,x)){int n;ns.push_back(walk(l,x,y,n));}
   }else ns=graph(l,x);
   return ns;
 };
 auto surv=[&](int x){return l==3?cluster(4,x)>0:!removed(stage,x);};
 if(surv(start))return;
 countGone++;
 vector<int> deleted={start},safe;
 for(int i=0;i<int(deleted.size());i++){
   if(deleted.size()>400)fail("huge",start,l);
   for(int y:before(deleted[i])){
     if(!surv(y))seen(y,deleted);
     else seen(l==3?cluster(4,y):y,safe);
   }
 }
 ++hist[int(deleted.size())];
 if(safe.empty())fail("no boundary",start,l);
 
 int at=0;
 vector<int> q={safe[0]},ds={0};
 while(at<q.size()){
   int u=q[at],depth=ds[at];at++;
   auto i=find(safe.begin(),safe.end(),u);
   if(i!=safe.end())safe.erase(i);
   if(safe.empty()){++paths[depth];return;}
   if(q.size()>=1800)fail("long route",start,l);
   for(int y:graph(stage,u))if(!seen(y,q))ds.push_back(depth+1);
 }
 fail("no path",start,l);
}
void test(){
 ++tick;nv=0;
 int x=get({0,0,0,0},0);
 for(int i=1;i<stage;i++)if(removed(i,x))return;
 if(stage==4&&deg(3,x)==2)return;
 candidates(x);
}

// Run all four bypass checks over the entire real interval.
// First three stages examine vertices removed in each L stage.
// At stage 4, start at each terminal lost in the first C stage.
void check(bool upper){
 order="LLLC";
 for(stage=(upper?2:1);stage<=(upper?3:4);stage++){
  far=last=countGone=0;hist.clear();paths.clear();
  int startTick=tick;
  todo.push_back(Cell{});
  while(!todo.empty()){
   cell=todo.back();todo.pop_back();test();last=max(last,nv);
  }
  printf("stage=%d cells=%d far=%d maxvertices=%d deleted=%d\n",stage,tick-startTick,far,last,countGone);
  printf("sizes ");for(auto e:hist)printf("%d:%d ",e.first,e.second);puts("");
  printf("bypass ");for(auto e:paths)printf("%d:%d ",e.first,e.second);puts("");fflush(stdout);
  if(upper){
    if(countGone||!hist.empty()||!paths.empty())fail("unexpected deletion",0,stage);
  }else{
    const int counts[]={0,1764,3042,47552,363460};
    const int deleted[]={0,1736,380,192,1815};
    const int maxDepth[]={0,3,9,3,7};
    const int maxWalk[]={0,8,15,12,40};
    if(tick-startTick!=counts[stage]||countGone!=deleted[stage]
       ||hist.empty()||paths.empty()||paths.rbegin()->first>maxDepth[stage]
       ||far>maxWalk[stage])fail("summary",0,stage);
    if(stage<4 && (hist.size()!=1||hist.begin()->first!=2))fail("leaf size",0,stage);
    if(stage==4 && (hist.size()!=2||hist[15]!=1005||hist[20]!=810))fail("C size",0,stage);
  }
 }
}
int main(){
 puts("2 + phi < 2a < 25: two empty leaf rounds");
 LO={2,1};HI={25,0};check(true);
 puts("2 phi < 2a < 25: all bypass checks");
 LO={0,2};HI={25,0};check(false);
 puts("PASS: L2,L3 empty on upper range; all deletion components admit bounded bypasses.");
 return 0;
}
