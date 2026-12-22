// Pack k edge-disjoint Hoffman-Singleton graphs in K_50 by annealing over k vertex permutations.
// Energy = sum over edges of C(multiplicity,2). Energy 0 = packing. Usage: anneal K SEED SECONDS THOT TCOLD MOVES
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <chrono>
#include <vector>
#include <random>
using namespace std; typedef unsigned long long U; static U s0,s1;
inline U nx(){U a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
inline double ur(){return (nx()>>11)*0x1p-53;}
int nb[50][7];bool A[50][50];int c[50][50],p[7][50];
int main(int n,char**v){int K=atoi(v[1]);s0=atoi(v[2])*0x9E3779B97F4A7C15ull+1;s1=88172645463325252ull;for(int i=0;i<50;i++)nx();
 double secs=atof(v[3]),TH=atof(v[4]),TC=atof(v[5]),MV=atof(v[6]);
 auto P=[](int j,int i){return j*5+i%5;};auto Q=[](int j,int i){return 25+j*5+i%5;};auto add=[&](int a,int b){A[a][b]=A[b][a]=1;};
 for(int j=0;j<5;j++)for(int i=0;i<5;i++){add(P(j,i),P(j,i+1));add(Q(j,i),Q(j,i+2));for(int k=0;k<5;k++)add(P(j,i),Q(k,i+j*k));}
 for(int i=0;i<50;i++){int d=0;for(int j=0;j<50;j++)if(A[i][j]){if(d<7)nb[i][d]=j;d++;}if(d!=7){puts("bad degree");return 1;}}
 for(int i=0;i<50;i++)for(int j=0;j<i;j++){int m=0;for(int k=0;k<50;k++)m+=A[i][k]&&A[j][k];if(m!=(A[i][j]?0:1)){puts("bad srg");return 1;}}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int best=1e9,runs=0;vector<int> ends;
 while(el()<secs){for(auto&r:c)for(int&x:r)x=0;for(int k=0;k<K;k++){for(int i=0;i<50;i++)p[k][i]=i;for(int i=49;i;i--)swap(p[k][i],p[k][nx()%(i+1)]);for(int i=0;i<50;i++)for(int x:nb[i])c[p[k][i]][p[k][x]]++;}
  int E=0,lb;for(int i=0;i<50;i++)for(int j=0;j<i;j++)E+=c[i][j]*(c[i][j]-1)/2;lb=E;double T=TH,al=pow(TC/TH,1/(MV/1000));
  auto upd=[&](int k,int i,int s,int skip){int d=0;for(int x:nb[i])if(x!=skip){int a=p[k][i],b=p[k][x];if(s>0)d+=c[a][b];c[a][b]+=s;c[b][a]+=s;if(s<0)d-=c[a][b];}return d;};
  for(double m=0;m<MV&&E;m++){if(((long)m)%1000==0){T*=al;if(((long)m)%1000000==0&&el()>secs)break;}
   int k=K>1?1+nx()%(K-1):0,i=nx()%50,j=nx()%50;if(i==j)continue;
   int d=upd(k,i,-1,j)+upd(k,j,-1,i);swap(p[k][i],p[k][j]);d+=upd(k,i,1,j)+upd(k,j,1,i);
   if(d<=0||ur()<exp(-d/T)){E+=d;if(E<lb)lb=E;}else{upd(k,i,-1,j);upd(k,j,-1,i);swap(p[k][i],p[k][j]);upd(k,i,1,j);upd(k,j,1,i);}}
  runs++;ends.push_back(lb);if(lb<best)best=lb;
  if(!E){printf("PACKING k=%d t=%.1f\n",K,el());for(int k=0;k<K;k++){for(int i=0;i<50;i++)printf("%d ",p[k][i]);puts("");}break;}}
 printf("k=%d seed=%s T=%s-%s moves=%s runs=%d best=%d ends:",K,v[2],v[4],v[5],v[6],runs,best);for(size_t i=0;i<ends.size()&&i<15;i++)printf(" %d",ends[i]);puts("");}
