#include <algorithm>
#include <vector>
#include <set>
#include <map>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cstring>
#include <string>
using namespace std;
using Weight=long long;
const int M=4096, MD=22;
using Key=vector<int>;
struct Colors{
 map<Key,int> ids;vector<Key> tab;
 int id(const Key&k,bool frozen){
    auto it=ids.find(k);
    if(it!=ids.end())return it->second;
    if(frozen){puts("missing type");abort();}
    int x=(int)tab.size();tab.push_back(k);ids.emplace(k,x);
    return x;
 }
 void save(FILE*f){
   fprintf(f,"%d\n",(int)tab.size());
   for(auto&k:tab){fprintf(f,"%d",(int)k.size());for(int x:k)fprintf(f," %d",x);fprintf(f,"\n");}
 }
 void read(FILE*f){
   int n;assert(fscanf(f,"%d",&n)==1 && n>=0);
   for(int i=0;i<n;i++){int l;assert(fscanf(f,"%d",&l)==1&&l>=0);Key k(l);for(int&v:k)assert(fscanf(f,"%d",&v)==1);assert(id(k,false)==i);}
 }
};
struct Types{
 Colors c1,c2,e,rows;bool frozen=false;
 void save(string s){
  auto f=fopen(s.c_str(),"w");assert(f);
  for(auto p:{&c1,&c2,&e,&rows})p->save(f);
  assert(!ferror(f)&&!fclose(f));
 }
 void load(string s){
  auto f=fopen(s.c_str(),"r");assert(f);
  for(auto p:{&c1,&c2,&e,&rows})p->read(f);
  fclose(f);frozen=true;
 }
 int edge(int u,int v){return e.id({min(u,v),max(u,v)},frozen);}
 void show(){printf("c1 %d c2 %d E %d V %d\n",int(c1.tab.size()),int(c2.tab.size()),int(e.tab.size()),int(rows.tab.size()));fflush(stdout);}
};
struct Site{
 int d,n,c1,c2,nei[MD];
 bool has(int i)const{return find(nei,nei+n,i)!=nei+n;}
};
struct Graph{
 int n;Site a[M];int t;
 void parse(const unsigned short*ptr,int len,int r,Types&ty){
    n=0;
    for(int i=0;i<len;){
        assert(n<M);auto&v=a[n++];v.n=ptr[i++];v.d=99;
        assert(v.n>=3&&v.n<=MD&&i+v.n<=len);
        for(int j=0;j<v.n;j++)v.nei[j]=ptr[i++];
    }
    assert(n>0);a[0].d=0;t=99;
    for(int i=0;i<n;i++){
        auto&v=a[i];assert(v.d<=r&&(!i||v.d>=a[i-1].d));
        for(int j=0;j<v.n;j++){
            int u=v.nei[j];
            assert(u!=i&&find(v.nei,v.nei+j,u)==v.nei+j);
            if(u>=n){assert(v.d==r);continue;}
            assert(a[u].has(i));
            if(a[u].d==99)a[u].d=v.d+1;
            assert(abs(a[u].d-v.d)<=1);
            if(a[u].d==v.d)t=min(t,v.d);
        }
    }
    assert(t<=2);
    Key k;
    for(int i=0;i<n&&a[i].d<r;i++){
        auto&v=a[i];k={v.n};for(int j=0;j<v.n;j++)k.push_back(a[v.nei[j]].n);
        sort(k.begin()+1,k.end());v.c1=ty.c1.id(k,ty.frozen);
    }
    for(int i=0;i<n&&a[i].d<r-1;i++){
        auto&v=a[i];k={v.c1};for(int j=0;j<v.n;j++)k.push_back(a[v.nei[j]].c1);
        sort(k.begin()+1,k.end());v.c2=ty.c2.id(k,ty.frozen);
    }
    k.clear();auto&v=a[0];
    for(int j=0;j<v.n;j++)k.push_back(ty.edge(v.c2,a[v.nei[j]].c2));
    sort(k.begin(),k.end());ty.rows.id(k,ty.frozen);
 }
};
static bool readball(FILE*f,vector<unsigned short>&k){
 int n=0;if(!fread(&n,4,1,f)){assert(feof(f)&&!ferror(f));return false;}
 assert(n>0&&n<=M*(MD+1));k.resize(n);assert(fread(k.data(),2,n,f)==n);return true;
}


