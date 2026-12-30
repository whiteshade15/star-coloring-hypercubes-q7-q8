// Recherche en profondeur maison (aucun solveur SAT). Domaines = masques de couleurs, propagation des singletons,
// interdiction de chaque P4 bicolore des que 3 de ses sommets sont fixes, choix dom/wdeg.
// usage: dfs d k [limite_noeuds] < "v c" ...   -> UNSAT / SAT (solution verifiee) / LIMITE
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
int d,K,N; vector<U> D; vector<int> tr,q; vector<U> old; vector<double> w; long long nodes=0,lim=0; int nq;
bool cut(int v,U m){U n=D[v]&~m; if(n==D[v])return true; tr.push_back(v);old.push_back(D[v]);D[v]=n;
  if(!n){w[v]+=1;return false;} if(!(n&(n-1)))q.push_back(v); return true;}
inline bool one(int v){return !(D[v]&(D[v]-1));}
// chemin a-b-c-e : interdit si col a=col c et col b=col e
bool path(int a,int b,int c,int e){
  int A=one(a),B=one(b),C=one(c),E=one(e);
  if(A+B+C+E<3)return true;
  if(A&&C){ if(D[a]!=D[c])return true; if(B)return cut(e,D[b]); return cut(b,D[e]); }
  if(D[b]!=D[e])return true; if(A)return cut(c,D[a]); return cut(a,D[c]);}
bool prop(){
  while(!q.empty()){int v=q.back();q.pop_back();
    for(int i=0;i<d;i++)if(!cut(v^1<<i,D[v]))return false;
    for(int i=0;i<d;i++)for(int j=0;j<d;j++)if(j!=i)for(int l=0;l<d;l++)if(l!=j){
      int b=v^1<<i,c=b^1<<j,e=c^1<<l;            // v extremite
      if(!path(v,b,c,e)){w[v]+=1;return false;} }
    for(int i=0;i<d;i++)for(int j=0;j<d;j++)if(j!=i)for(int l=0;l<d;l++)if(l!=i){
      int a=v^1<<j,c=v^1<<i,e=c^1<<l;            // v interieur : a-v-c-e
      if(!path(a,v,c,e)){w[v]+=1;return false;} } }
  return true;}
bool dfs(){
  if(++nodes==lim){puts("LIMITE");exit(3);}
  int b=-1;double s=1e300;
  for(int v=0;v<N;v++)if(!one(v)){double t=__builtin_popcount(D[v])/w[v];if(t<s)s=t,b=v;}
  if(b<0)return true;
  U m=D[b];
  while(m){U c=m&-m;m^=c;size_t t=tr.size();q.clear();
    if(cut(b,~c)&&prop()&&dfs())return true;
    while(tr.size()>t){D[tr.back()]=old.back();tr.pop_back();old.pop_back();} }
  return false;}
int main(int ac,char**av){d=atoi(av[1]);K=atoi(av[2]);if(ac>3)lim=atoll(av[3]);N=1<<d;D.assign(N,(1u<<K)-1);w.assign(N,1);
  int v,c;bool ok=true;while(ok&&scanf("%d %d",&v,&c)==2)ok=(D[v]>>c&1)&&cut(v,~(1u<<c));
  // cut n'empile que les singletons nouveaux : suffisant ici car K>1
  ok=ok&&prop()&&dfs();
  if(ok){for(int a=0;a<N;a++)for(int i=0;i<d;i++){int b=a^1<<i;assert(D[a]!=D[b]);for(int j=0;j<d;j++)if(j!=i)for(int l=0;l<d;l++)if(l!=j){int x=b^1<<j,e=x^1<<l;assert(!(D[a]==D[x]&&D[b]==D[e]));}}}
  printf("%s noeuds %lld\n",ok?"SAT verifie":"UNSAT",nodes);}
