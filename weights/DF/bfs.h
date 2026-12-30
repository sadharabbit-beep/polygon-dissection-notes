// Read the first-pass decision tree with each query re-centered at site x.
int lookup(key x,int j){
 Z q[5];
 for(int i=0;i<5;i++){
  Z c=O;
  for(int k=0;k<4;k++){Z a=ff[(5+k-i)%5];c=c+Z{a.a*x[k],a.b*x[k]};}
  q[i]=c;
 }
 int u=x==key{}?root0:root1;
 while(tree[u].pos>=0){
   auto&t=tree[u];int k=(t.pos+j)%5;
   u=(ask(k,t.t+q[k])?steps[u][1]:steps[u][0]);
 }
 if(tree[u].pts.empty())fail("empty lookup",0,0);
 return u;
}
const int MXB=4096,MXK=1<<17;
struct Vertex{
 key m;int j,d,u;
};
Vertex q[MXB];
key keys[MXK];
vector<int> used;int clock_=0,epoch=0,stam[MXK],rnk[MXK],nq;
int idhash(key m){
 unsigned z=0;for(int x:m)z=z*16777619u+unsigned(x);z=(z^(z>>15))*0x8349a871u;z^=z>>16;
 int h=z&(MXK-1);while(stam[h]==epoch&&keys[h]!=m)h=(h+1)&(MXK-1);
 return h;
}
int addnode(key m,int d){
 int h=idhash(m);if(stam[h]==epoch)return rnk[h];
 int j=rotation(m),u=lookup(m,j);
 if(nq>=MXB)fail("too many",nq,u);
 q[nq]={m,j,d,u};
 for(auto w:tree[u].pts){
    key v=compose(m,w,j);int a=idhash(v);
    if(stam[a]==epoch)fail("recursive mark",nq,u);
    stam[a]=epoch;used.push_back(a);keys[a]=v;rnk[a]=nq;
 }
 return nq++;
}
int radius; using Sig=vector<unsigned short>; set<Sig> sigs;
void emit(const Sig&);
void ball(){
 // DFS with an undo stack. On a split within lookup, restarting at that
 // very lookup preserves all preceding comparisons, including BFS order.
 struct Check{int i,j,n,nu,nk;};
 vector<Check> checkpoints;vector<unsigned short>k;
 epoch++;nq=0;used.clear();
 addnode({0,0,0,0},0);
 assert(todo.empty());   // At the root re-reading the decision tree is deterministic.
 int i=0,j=-1;
 for(;;){
   while(i<nq){
     auto&v=q[i];auto&a=tree[v.u].adj;
     if(j<0){k.push_back((unsigned short)a.size());j=0;}
     if(v.d==radius){
       assert(j==0);int dummy=MXB;
       for(auto m:a){
         int h=idhash(compose(v.m,m,v.j));
         k.push_back((unsigned short)(stam[h]==epoch?rnk[h]:dummy++));
       }
     }else for(;j<(int)a.size();j++){
       Check c={i,j,nq,(int)used.size(),(int)k.size()};
       int y=addnode(compose(v.m,a[j],v.j),v.d+1);
       while(checkpoints.size()<todo.size())checkpoints.push_back(c);
       k.push_back((unsigned short)y);
     }
     i++;j=-1;
   }
   emit(k);++clock_;
   if(clock_%50000==0){printf("leaves %d sigs %d\n",clock_,(int)sigs.size());fflush(stdout);}
   if(todo.empty())break;
   assert(checkpoints.size()==todo.size());
   auto c=checkpoints.back();checkpoints.pop_back();
   cell=todo.back();todo.pop_back();nq=c.n;i=c.i;j=c.j;k.resize(c.nk);
   while((int)used.size()>c.nu){int h=used.back();used.pop_back();stam[h]=0;}
 }
}
