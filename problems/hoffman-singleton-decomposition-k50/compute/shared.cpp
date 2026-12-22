// Variant: every copy is invariant under one common automorphism t (read from stdin, 50 images).
// Pack k edge-disjoint Hoffman-Singleton graphs in K_50 by annealing over k vertex permutations.
// Energy = sum over edges of C(multiplicity,2). Energy 0 = packing. Usage: shared K SEED SECONDS THOT TCOLD MOVES
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <chrono>
#include <vector>
#include <random>
#include <algorithm>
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
 int t[50],cy[50],L[50],pos[50];vector<vector<int>>C;for(int&x:t)if(scanf("%d",&x)!=1)return 1;
 for(int i=0;i<50;i++)cy[i]=-1;int ord=1;for(int i=0;i<50;i++)if(cy[i]<0){vector<int>w;for(int x=i;cy[x]<0;x=t[x]){cy[x]=C.size();pos[x]=w.size();w.push_back(x);}C.push_back(w);ord=ord/__gcd(ord,(int)w.size())*w.size();}
 vector<int>un;for(int e=1;e<=ord;e++)if(__gcd(e,ord)==1)un.push_back(e);int N=C.size();
 while(el()<secs){for(auto&r:c)for(int&x:r)x=0;
  for(int k=0;k<K;k++){long e=un[nx()%un.size()];for(auto&w:C){int l=w.size();for(int q=0;q<l;q++)p[k][w[q]]=w[q*e%l];}
   for(int z=0;z<400;z++){int a=nx()%N,b=nx()%N;if(C[a].size()!=C[b].size())continue;int l=C[a].size(),r=nx()%l;long d=0;(void)d;for(int q=0;q<l;q++){int x=C[a][q],y=C[b][(q+0)%l];if(a!=b)swap(p[k][x],p[k][y]);}
     int xs[50];for(int q=0;q<l;q++)xs[q]=p[k][C[a][(q+r)%l]];for(int q=0;q<l;q++)p[k][C[a][q]]=xs[q];}
   for(int i=0;i<50;i++)for(int x:nb[i])c[p[k][i]][p[k][x]]++;}
  auto en=[&]{int E=0;for(int i=0;i<50;i++)for(int j=0;j<i;j++)E+=c[i][j]*(c[i][j]-1)/2;return E;};
  int E=en(),lb=E;double T=TH*ord,al=pow(TC/TH,1/(MV/1000));static bool in[50];int S[50],old[50],nw[50];
  auto half=[&](int k,int s,int n){int d=0;for(int u=0;u<n;u++){int i=S[u];for(int x:nb[i])if(!in[x]||x<i){int a=p[k][i],b=p[k][x];if(s<0){c[a][b]--;c[b][a]--;d-=c[a][b];}else{d+=c[a][b];c[a][b]++;c[b][a]++;}}}return d;};
  for(double m=0;m<MV&&E;m++){if(((long)m)%1000==0){T*=al;if(((long)m)%100000==0&&el()>secs)break;}
   int k=nx()%K,a=nx()%N,b=nx()%N;if(C[a].size()!=C[b].size())continue;int l=C[a].size(),r=nx()%l,n=0;if(a==b&&!r)continue;
   for(int q=0;q<l;q++)S[n++]=C[a][q];if(a!=b)for(int q=0;q<l;q++)S[n++]=C[b][q];
   for(int u=0;u<n;u++){old[u]=p[k][S[u]];in[S[u]]=1;}
   if(a==b)for(int q=0;q<l;q++)nw[q]=old[(q+r)%l];else for(int q=0;q<l;q++){nw[q]=old[l+(q+r)%l];nw[l+(q+r)%l]=old[q];}
   int d=half(k,-1,n);for(int u=0;u<n;u++)p[k][S[u]]=nw[u];d+=half(k,1,n);
   if(d<=0||ur()<exp(-d/T)){E+=d;if(E<lb)lb=E;}else{half(k,-1,n);for(int u=0;u<n;u++)p[k][S[u]]=old[u];half(k,1,n);}
   for(int u=0;u<n;u++)in[S[u]]=0;}
  if(en()!=E){puts("ENERGY BUG");return 1;}
  runs++;ends.push_back(lb);if(lb<best)best=lb;
  if(!E){printf("PACKING k=%d t=%.1f\n",K,el());for(int k=0;k<K;k++){for(int i=0;i<50;i++)printf("%d ",p[k][i]);puts("");}break;}}
 printf("k=%d seed=%s T=%s-%s moves=%s runs=%d best=%d ends:",K,v[2],v[4],v[5],v[6],runs,best);for(size_t i=0;i<ends.size()&&i<15;i++)printf(" %d",ends[i]);puts("");}
