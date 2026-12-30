map<int,int>hist[MAXL];
int live=0,last=0;
bool detailed=false;
void test(){
 ++tick;nv=0;
 int x=get({0,0,0,0},0);
 for(int l=0;;l++){
   auto &list=graph(l,x);int d=int(list.size());++hist[l][d];if(!d)fail("isolated",x,l);
   if(l==int(order.size())){
      if(d<3)fail("unstable degree",x,l);
      record(l,x);live++;return;
   }
   if(order[l]=='L'){
      if(d>1){int count=0;for(int w:list)if(deg(l,w)==1)count++;if(count>1)fail("forced",x,l);}
      if(removed(l+1,x))return;
   }else{
      if(d<2)fail("must remove",x,l);
      if(d==2){
       int a=list[0],prev=x,ct=1;
       while(deg(l,a)==2&&a!=x){auto&g=graph(l,a);int y=g[0]==prev?g[1]:g[0];prev=a;a=y;if(++ct>180)fail("cycle",x,l);}
       if(a==x){if(ct%2)fail("odd cycle",x,l);loops[l]=max(loops[l],ct);}
       return;
      }
      x=cluster(l+1,x);if(x<0)return;
   }
 }
}
void show(){
 printf("cells %d far %d maxvert %d remained %d\n",tick,far,last,live);
 for(int i=0;i<=int(order.size());i++){
  printf("%d maxpath=%d maxcluster=%d cycled=%d loops=%d: ",i,maxD[i],maxC[i],maxE[i],loops[i]);
  for(auto e:hist[i])printf("%d:%d ",e.first,e.second);puts("");
 }fflush(stdout);
}
