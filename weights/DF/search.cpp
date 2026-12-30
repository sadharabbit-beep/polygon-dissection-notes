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
void emit(const Sig&s){sigs.insert(s);}
int main(int argc,char**argv){
 if(argc<8){fprintf(stderr,"Usage: search order radius out LO.a LO.b HI.a HI.b\n");return 1;}
 order=argv[1];radius=atoi(argv[2]); LO={atoi(argv[4]),atoi(argv[5])};HI={atoi(argv[6]),atoi(argv[7])};
 int part=0,threads=1;assert(argc==8);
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
 if(radius==0)return 0;
 int visited=0;
 for(int ri=part;ri<int(roots.size());ri+=threads){
  cell=roots[ri];ball();
  if(++visited%50==0){printf("time %.2f visited %d/%d clock %d sigs %d\n",tm(),visited,(int)roots.size(),clock_,(int)sigs.size());fflush(stdout);}
 }
 printf("time %.2f visited %d/%d clock %d sigs %d\n",tm(),visited,(int)roots.size(),clock_,(int)sigs.size());fflush(stdout);
 assert(!sigs.empty()&&visited==int(roots.size()));
 FILE*f=fopen(argv[3],"wb");assert(f);
 for(auto &k:sigs){int n=(int)k.size();assert(fwrite(&n,4,1,f)==1&&fwrite(k.data(),2,n,f)==n);}
 assert(!ferror(f)&&fclose(f)==0);
}

