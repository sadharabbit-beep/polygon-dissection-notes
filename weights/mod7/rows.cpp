#include "types.h"
Types ty;Graph g;
int main(int argc,char**argv){
 int cnt=0;vector<unsigned short>k;
 for(int i=2;i<argc;i++){
 auto f=fopen(argv[i],"rb");assert(f);
 while(readball(f,k)){
    g.parse(k.data(),int(k.size()),3,ty);cnt++;
 }
 fclose(f);
 }
 printf("rows in %d ",cnt);ty.show();ty.save(argv[1]);
}
