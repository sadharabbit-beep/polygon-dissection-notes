#include "basic.h"
#include "build.h"
#include <set>
#include <tuple>
#include <unordered_set>
#include <chrono>
using namespace std;
using footprint=pair<vector<key>,vector<key>>;
map<footprint,int> outs;
map<array<int,5>,int> splits[2];
vector<array<int,2>> steps;
int root0,root1;
int compact(int i,bool wild){
 auto&b=tree[i];
 if(b.pos<0){
   if(wild && b.pts.empty())return -1;
   sort(b.adj.begin(),b.adj.end());auto p=make_pair(b.pts,b.adj);
   return outs.emplace(p,i).first->second;
 }
 int l=compact(b.ch,wild),r=compact(b.ch+1,wild); if(l==r)return l;
 if(wild && (l<0||r<0))return max(l,r);
 if(wild){int id=(int)steps.size();steps.push_back({l,r});tree.push_back({b.pos,b.t,0,{},{}});i=id;}
 else steps[i]={l,r};
 return splits[wild].emplace(array<int,5>{tree[i].pos,tree[i].t.a,tree[i].t.b,l,r},i).first->second;
}
vector<Cell> roots;
void listcells(int i,Cell c){
 const auto &b=tree[i];
 if(b.pos<0){if(!b.pts.empty())roots.push_back(c);return;}
 int j=b.pos;Z t=b.t;
 if(c.p[j]<t){auto l=c;l.p[j+5]=max(l.p[j+5],-t);if(l.proj())listcells(steps[i][0],l);}
 if(c.p[j+5]<-t){c.p[j]=max(c.p[j],t);if(c.proj())listcells(steps[i][1],c);}
}
#include "bfs.h"

#include <fstream>
#include <sstream>
using Code=vector<int>;
using Edge=pair<Code,Code>;
vector<Edge>wanted;
vector<int>hits;
Code code(int i){
 vector<Code> vs;
 for(auto k:tree[q[i].u].adj){
    int h=idhash(compose(q[i].m,k,q[i].j));assert(stam[h]==epoch);
    auto v=q[rnk[h]]; auto&adj=tree[v.u].adj;
    Code d={(int)adj.size()};
    for(auto l:adj){
      int t=idhash(compose(v.m,l,v.j));assert(stam[t]==epoch);
      d.push_back((int)tree[q[rnk[t]].u].adj.size());
    }
    sort(d.begin()+1,d.end());vs.push_back(d);
 }
 sort(vs.begin(),vs.end());
 Code c={(int)vs.size()};for(auto&d:vs)c.insert(c.end(),d.begin(),d.end());return c;
}
using V=array<long long,12>;
V scores(const Code& c){
 V r{};r[0]=c.at(0);int k=1;
 for(int j=0;j<c[0];j++){
   int d=c.at(k++);r[1]+=d;r[2]+=d*d;
   for(int l=0;l<d;l++){
     long long h=c.at(k++);
     r[3]+=h; r[4]+=h*h; r[5]+=d*h;
     r[6]+=h*h*h; r[7]+=d*h*h; r[8]+=d*d*h;
     r[9]+=h*h*h*h; r[10]+=h*h*h*d; r[11]+=d*d*h*h;
   }
 }
 assert(k==int(c.size()));return r;
}
struct Counts{int exact=0; V alone{},withD{},withD1{};};
vector<Counts> seen;
vector<pair<V,V>> goal;
void emit(const Sig&s){
 auto a=code(0);auto p=scores(a);
 for(auto m:tree[q[0].u].adj){
   int h=idhash(m);assert(stam[h]==epoch);
   auto b=code(rnk[h]);auto r=scores(b);
   for(int u=0;u<int(wanted.size());u++){
     auto &c=seen[u];auto &w=goal[u];
     if(a==wanted[u].first&&b==wanted[u].second)c.exact++;
     bool d=p[0]==w.first[0]&&r[0]==w.second[0];
     bool d1=d&&p[1]==w.first[1]&&r[1]==w.second[1];
     for(int j=0;j<int(p.size());j++)if(p[j]==w.first[j]&&r[j]==w.second[j]){
       c.alone[j]++;if(d)c.withD[j]++;if(d1)c.withD1[j]++;
     }
   }
 }
}
Code readcode(istringstream& ss){
 int k=0;ss>>k;assert(k>=3);Code c={k};
 for(int i=0;i<k;i++){int d;ss>>d;assert(d>=3);c.push_back(d);for(int j=0;j<d;j++){int x;ss>>x;assert(x>=3);c.push_back(x);}}
 return c;
}
int main(int argc,char**argv){
 if(argc<8){fprintf(stderr,"Usage: global order 3 inputfile LO.a LO.b HI.a HI.b\n");return 1;}
 order=argv[1];radius=atoi(argv[2]); LO={atoi(argv[4]),atoi(argv[5])};HI={atoi(argv[6]),atoi(argv[7])};
 assert(argc==8);
 assert(!(LO<Z{0,2})&&LO<HI&&!(Z{152002,0}<HI)&&radius>=0&&radius<=7);
 auto start=chrono::steady_clock::now();
 auto tm=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 todo.push_back(Cell{});stackid.push_back(0);
 while(!todo.empty()){
  cell=todo.back();todo.pop_back();cursor=stackid.back();stackid.pop_back();test();last=max(last,nv);
  if(tick%100000==0){printf("total %d todo %d\n",tick,(int)todo.size());fflush(stdout);}
 }
 show();
 tree.reserve(2*tree.size()+5);steps.resize(tree.size());root0=compact(0,false);root1=compact(0,true);cursor=-1;
 listcells(root0,Cell{});
 printf("time %.2f outputs %d splits %d %d cells %d\n",tm(),(int)outs.size(),(int)splits[0].size(),(int)splits[1].size(),(int)roots.size());fflush(stdout);

 assert(radius==3);
 ifstream input(argv[3]);assert(input);
 for(string v;getline(input,v);){
  istringstream ss(v);Code a=readcode(ss),b=readcode(ss);assert(!ss.fail());int x;assert(!(ss>>x));wanted.emplace_back(a,b);
 }
 assert(!wanted.empty());hits.resize(wanted.size());

 seen.resize(wanted.size());
 for(auto&w:wanted)goal.emplace_back(scores(w.first),scores(w.second));
 for(auto c:roots){cell=c;ball();}
 printf("time %.2f leaves %d\n",tm(),clock_);
 printf("%s absent %d/%d | occurrence count",argv[3],(int)count_if(seen.begin(),seen.end(),[](auto&v){return !v.exact;}),(int)seen.size());for(auto&v:seen)printf(" %d",v.exact);puts("");
 for(int r=0;r<3;r++){
   printf("test %d:",r);
   for(int j=0;j<12;j++){
     int ct=0;for(auto&v:seen)ct+=!(r==0?v.alone:r==1?v.withD:v.withD1)[j];
     printf(" %d",ct);
   }
   puts("");
 }
}

