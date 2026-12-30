#ifdef NDEBUG
#undef NDEBUG
#endif
#include "sharedcheck.h"
#include <chrono>
#include <omp.h>
Types ty;cut::Scales w;
struct Task{Graph g;cut::Frame cutgraph;int total=0,ng=0;};
int main(int argc,char**argv){
 assert(argc==4);
 string base=argv[1];
 ty.load(base.substr(0,1)+".rows");ty.show();w.load(ty,base+".cap");
 int r=5,rad=5,step=1,jobs=atoi(argv[3]);assert(jobs>=1&&jobs<=128);bool share=true,quick=false;
 FILE*f=fopen(argv[2],"rb");assert(f);vector<unsigned short> k;
 vector<Task> tasks(jobs);
 int cnt=0;double t=omp_get_wtime();
 const int batch=2048;
 bool more=true;
 while(more){
   vector<vector<unsigned short>> data;
   while(data.size()<batch){
     if(!readball(f,k)){more=false;break;}if(cnt++%step==0)data.push_back(k);
   }
   int n=(int)data.size();
   #pragma omp parallel for num_threads(jobs) schedule(dynamic,8)
   for(int i=0;i<n;i++){
     Task&task=tasks[omp_get_thread_num()];auto&g=task.g;
     g.parse(data[i].data(),(int)data[i].size(),r,ty);
     auto&cg=task.cutgraph;cg.setup(g,r,rad,ty,w);
     task.total++;
     if(!cg.ok(g,share,!quick,true))task.ng++;
   }
   if((cnt%(step*batch*10))==0){printf("processed %d %.1f sec\n",cnt,omp_get_wtime()-t);fflush(stdout);}
 }
 fclose(f);
 set<Key> failed;long long tests=0,flows=0,miss=0;int worst=cut::target,ng=0,total=0;
 for(auto&tk:tasks){
   auto&v=tk.cutgraph;
   tests+=v.tests;flows+=v.flows;miss+=v.miss;worst=min(worst,v.worst);total+=tk.total;ng+=tk.ng;
   failed.insert(v.cuts.begin(),v.cuts.end());
 }
 printf("time %.2f graphs %d failed %d tests %lld flows %lld miss %lld worst %d cuts %d\n",omp_get_wtime()-t,total,ng,tests,flows,miss,worst,(int)failed.size());
 assert(ng==0&&miss==0&&failed.empty());
}

