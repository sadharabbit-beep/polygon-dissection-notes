#include "types.h"
#include <unordered_map>
#include <cstdint>
namespace cut{
const int unit=1000000, target=1000140;
static_assert(target>unit);
using U=uint64_t;
struct Scales{
 vector<int> vals;
 vector<int> off; 
 unordered_map<U,int> low;
 Weight minw=100000000000000LL,err=0; 
 int degree(Types& t,int id){return t.c1.tab[t.c2.tab[id][0]][0];}
 void load(Types& ty,string name){
   FILE*f=fopen(name.c_str(),"r");assert(f);
   const Weight den=40000000000LL;
   // Certificate keys are the two scalar labels in nondecreasing order.
   map<pair<int,int>,Weight> dict;
   int x,y;Weight num,div;
   while(fscanf(f,"%d%d%lld%lld",&x,&y,&num,&div)==4){
     assert(x<=y && x>0 && num>0 && num<div && div<=den && den%div==0);
     assert(dict.emplace(make_pair(x,y),num*(den/div)).second);
   }
   assert(feof(f)&&!ferror(f));
   set<pair<int,int>> used;
   vector<int> score;
   for(auto&c:ty.c2.tab){
      int sum=0;
      for(size_t j=1;j<c.size();++j){
         auto&z=ty.c1.tab.at(c[j]);int t=0;
         for(size_t b=1;b<z.size();++b)t+=z[b];
         sum+=t*t;
      }score.push_back(sum);
   }
   vector<Weight> r;
   int b=32+(int)ty.c1.tab.size();
   for(auto &v:ty.c2.tab)off.push_back(32+v[0]);
   for(auto&k:ty.e.tab){
     auto label=make_pair(min(score.at(k[0]),score.at(k[1])),max(score.at(k[0]),score.at(k[1])));
     used.insert(label);
     Weight w=dict.at(label);assert(w>=23*(den/1000)&&w<den);minw=min(minw,w);
     int u=k[0],v=k[1],j=(int)vals.size();
     vals.push_back(int(w/(den/unit)));r.push_back(w);
     for(int x:{degree(ty,u),off[u],b+u})for(int y:{degree(ty,v),off[v],b+v}){
       U h=paircode(x,y);auto it=low.find(h);
       if(it==low.end()||vals[it->second]>vals[j])low[h]=j;
     }
   }
   for(auto&row:ty.rows.tab){
     Weight s=0;for(int e:row)s+=r.at(e);
     err=max(err,abs(den-s));
   }
   printf("minweight %lld error %lld\n",minw,err);fflush(stdout);assert(err==0&&used.size()==dict.size());printf("scalar pairs %d\n",(int)used.size());
   fclose(f);
 }
 U paircode(int u,int v){return (U(min(u,v))<<32)|unsigned(max(u,v));}
 int type(Types& t,const Site&v,int r){
   return v.d==r?v.n:v.d==r-1?32+v.c1:32+(int)t.c1.tab.size()+v.c2;
 }
 int get(int u,int v){
   auto it=low.find(paircode(u,v));assert(it!=low.end());return it->second;
 }
};
struct Arc{int y,c,e,cap;};
const int INF=10000000;
struct Frame{
 int n,m; Arc a[M*MD];int start[M+1],idx[M*MD];
 int dist[M],queue[M],cur[M],temp[M*MD];
 long long tests=0,flows=0,miss=0;
 int worst=target;
 set<Key> cuts;
 int mark[M],tm=0;
 int label[M];
 void setup(Graph&g,int r,int rad,Types&ty,Scales&w){
   n=m=0;
   while(n<g.n&&g.a[n].d<=rad){label[n]=w.type(ty,g.a[n],r);n++;}
   memset(start,0,(n+1)*sizeof(int));
   for(int x=0;x<n;x++){
     auto&v=g.a[x];
     for(int j=0;j<v.n;j++){
       int y=v.nei[j];if(y<=x||y>=n)continue;
       int k=w.get(label[x],label[y]);int c=w.vals[k];
       a[m++]={y,c,k,c};a[m++]={x,c,k,c};start[x+1]++;start[y+1]++;
     }
   }
   for(int i=0;i<n;i++){start[i+1]+=start[i];cur[i]=start[i];}
   for(int i=0;i<m;i++)idx[cur[a[i^1].y]++]=i;
 }
 bool bfs(int s,int t){
   memset(dist,-1,n*sizeof(int));queue[0]=s;dist[s]=0;
   int tail=1;
   for(int i=0;i<tail;i++){
     int x=queue[i];for(int j=start[x];j<start[x+1];j++){
       auto &e=a[idx[j]];if(e.c<=0||dist[e.y]!=-1)continue;
       dist[e.y]=dist[x]+1;if(e.y==t)return true;queue[tail++]=e.y;
     }
   }
   return false;
 }
 int dfs(int x,int t,int rem){
   if(x==t)return rem;int f=0;
   for(int&j=cur[x];j<start[x+1];j++){
     int i=idx[j];auto &e=a[i];if(e.c<=0||dist[e.y]!=dist[x]+1)continue;
     int b=dfs(e.y,t,min(e.c,rem-f));e.c-=b;a[i^1].c+=b;f+=b;
     if(f==rem)break;
   }
   return f;
 }
 int flow(int s,int t,int rem){
   ++flows;int f=0;
   while(f<rem&&bfs(s,t)){
     memcpy(cur,start,n*sizeof(int));int delta=dfs(s,t,rem-f);assert(delta>0);f+=delta;
   }
   return f;
 }
 // Verify an antisymmetric flow exactly, ignoring the two specified
 // internal arcs of a constrained cut (plus the optional star at v).
 void check(int y,int amount,int u=-1,int v=-1,bool share=false){
    for(int x=0;x<n;x++){
      int b=0;
      for(int j=start[x];j<start[x+1];j++){
        int i=idx[j],z=a[i].y;assert(a[i^1].y==x);
        int cap=a[i].cap+(((x==0&&z==u)||(x==v&&z==y)||(share&&z==v))?INF:0);
        int back=a[i^1].cap+(((z==0&&x==u)||(z==v&&x==y)||(share&&x==v))?INF:0);
        assert(a[i].c>=0&&cap-a[i].c==a[i^1].c-back);b+=cap-a[i].c;
      }
      assert(b==(x==0?amount:x==y?-amount:0));
    }
 }
 bool ok(Graph&g,bool share,bool exact,bool all){
   bool pass=true;
   for(int ty=start[0];ty<start[1];ty++){
     int y=a[idx[ty]].y;
     for(int i=0;i<m;i++)a[i].c=a[i].cap;
     int raw=flow(0,y,target);if(exact)check(y,raw);
     if(raw>=target)continue;
     bool copy=false,dirty=false;
     for(int tu=start[0];tu<start[1];tu++){
       if(tu==ty)continue;
       int u=a[idx[tu]].y;
       if(dirty){for(int i=0;i<m;i++)a[i].c=temp[i];dirty=false;}
       // If u reaches v with residual bottleneck >= target-raw, every
       // constrained cut weighs at least target.
       int tail=1;queue[0]=u;assert(++tm<2000000000);mark[u]=tm;
       for(int i=0;i<tail;i++){
         int x=queue[i];for(int j=start[x];j<start[x+1];j++){
           auto&e=a[idx[j]];if(e.c>=target-raw&&mark[e.y]!=tm){mark[e.y]=tm;queue[tail++]=e.y;}
         }
       }
       for(int tv=start[y];tv<start[y+1];tv++){
         int v=a[idx[tv]].y;if(v==0||v==u)continue;
         if(share&&(g.a[v].has(0)||g.a[v].has(u)))continue;
         tests++;
         if(mark[v]==tm)continue;
         if(!copy){for(int i=0;i<m;i++)temp[i]=a[i].c;copy=true;}
         if(dirty){for(int i=0;i<m;i++)a[i].c=temp[i];}
         a[idx[tu]].c+=INF;a[idx[tv]^1].c+=INF;
         if(share)for(int j=start[v];j<start[v+1];j++)a[idx[j]^1].c+=INF;
         dirty=true;
         int got=raw+flow(0,y,target-raw);
         if(exact)check(y,got,u,v,share);
         if(got==target)continue;
         worst=min(worst,got);miss++;pass=false;
         if(!all)return false;
         Key e;
         for(int i=0;i<m;i+=2)if((dist[a[i].y]<0)!=(dist[a[i+1].y]<0))e.push_back(a[i].e);
         sort(e.begin(),e.end());cuts.insert(e);
       }
     }
   }
   return pass;
 }
};
} // namespace cut



