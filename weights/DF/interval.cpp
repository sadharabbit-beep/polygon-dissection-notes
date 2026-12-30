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
FILE*fp;
void emit(const Sig&s){
 Z lo=LO,hi=HI;auto p=cell.p;
 for(int k:{0,5})for(int j=0;j<5;j++){
    Z u=p[k+j],v=p[k+(j+1)%5],w=p[k+(j+3)%5],m=p[5-k+j],l=p[k+(j+4)%5];
    Z z=(u+v+w.f()).t().t().t(), y=(l+v+m.t()).t();
    if(k==0)lo=max(lo,max(z,y));else hi=min(hi,min(-z,-y));
 }
 fprintf(fp,"%d %d %d %d ",lo.a,lo.b,hi.a,hi.b);
 for(auto v:cell.p)fprintf(fp,"%d %d ",v.a,v.b);
 auto print=[&](int i){
    auto p=code(i);for(int v:p)fprintf(fp,"%d ",v);
 };
 print(0);
 for(auto m:tree[q[0].u].adj){int h=idhash(m);assert(stam[h]==epoch);print(rnk[h]);}
 fprintf(fp,"\n");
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

 fp=fopen(argv[3],"w");assert(fp);
 for(auto c:roots){cell=c;ball();}
 fclose(fp);
 printf("time %.2f leaves %d\n",tm(),clock_);
}



