#ifdef NDEBUG
#undef NDEBUG
#endif
#include "exact.h"
#include <chrono>
#include <omp.h>
Types ty;cut::Scales w;
struct Task{Graph g;cut::Frame cutgraph;int total=0,ng=0;};
int main(int argc,char**argv){
 assert(argc>=7);
 string base=argv[1];
 {
    FILE* a=fopen((base+"3.bin").c_str(),"rb");assert(a);
    Graph g;vector<unsigned short> k;while(readball(a,k))g.parse(k.data(),(int)k.size(),3,ty);
    fclose(a);ty.frozen=true;
 }
 ty.show();w.load(ty,base+".cert");
 int r=atoi(argv[3]),rad=atoi(argv[4]),step=atoi(argv[5]),jobs=atoi(argv[6]);bool share=argc>7&&atoi(argv[7]);bool quick=argc>8&&atoi(argv[8]);
 assert(!quick&&step==1&&share&&r==5&&rad>=4&&rad<=r&&jobs>0);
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
 assert(!quick && step==1 && !miss && !ng && total>0 && cnt==total && tests>0);
}


