// Packings of Hoffman-Singleton graphs invariant under a permutation s of the 50 points that PERMUTES the copies:
// b base copies H_1..H_b, packing = { s^i H_j : 0<=i<m }, m = order of s, b*m copies in total.
// Disjoint iff every orbit of s on pairs is used at most once and only orbits of full length m are used.
// Usage: orbit B SEED SECONDS THOT TCOLD MOVES cyclelen... (cycle lengths of s, summing to 50)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <chrono>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std; typedef unsigned long long U; static U s0,s1;
inline U nx(){U a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return s1+b;}
inline double ur(){return (nx()>>11)*0x1p-53;}
int nb[50][7];bool A[50][50];int o[50][50],sg[50],p[7][50];int c[1300];
int main(int n,char**v){int K=atoi(v[1]);s0=atoi(v[2])*0x9E3779B97F4A7C15ull+1;s1=88172645463325252ull;for(int i=0;i<50;i++)nx();
 double secs=atof(v[3]),TH=atof(v[4]),TC=atof(v[5]),MV=atof(v[6]);int at=0,m=1;for(int i=7;i<n;i++){int L=atoi(v[i]);for(int j=0;j<L;j++)sg[at+j]=at+(j+1)%L;at+=L;m=m/__gcd(m,L)*L;}
 if(at!=50){puts("bad cycle type");return 1;}
 auto P=[](int j,int i){return j*5+i%5;};auto Q=[](int j,int i){return 25+j*5+i%5;};auto add=[&](int a,int b){A[a][b]=A[b][a]=1;};
 for(int j=0;j<5;j++)for(int i=0;i<5;i++){add(P(j,i),P(j,i+1));add(Q(j,i),Q(j,i+2));for(int k=0;k<5;k++)add(P(j,i),Q(k,i+j*k));}
 for(int i=0;i<50;i++){int d=0;for(int j=0;j<50;j++)if(A[i][j]){if(d<7)nb[i][d]=j;d++;}if(d!=7){puts("bad");return 1;}}
 for(auto&r:o)for(int&x:r)x=-1;int no=1,full=0;for(int i=0;i<50;i++)for(int j=0;j<i;j++)if(o[i][j]<0){int a=i,b=j,L=0;vector<pair<int,int>>w;do{w.push_back({a,b});a=sg[a];b=sg[b];L++;}while(!(a==i&&b==j)&&!(a==j&&b==i));int id=L==m?no++:0;full+=L==m;for(auto&q:w)o[q.first][q.second]=o[q.second][q.first]=id;}
 // id 0 = short orbits, always penalised
 if(full<175*K){printf("impossible: only %d full orbits for %d edges\n",full,175*K);return 0;}
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 int best=1e9,runs=0;vector<int> ends;
 while(el()<secs){for(int&x:c)x=0;for(int k=0;k<K;k++){for(int i=0;i<50;i++)p[k][i]=i;for(int i=49;i;i--)swap(p[k][i],p[k][nx()%(i+1)]);for(int i=0;i<50;i++)for(int x:nb[i])if(x<i)c[o[p[k][i]][p[k][x]]]++;}
  int E=2*c[0];for(int i=1;i<no;i++)E+=c[i]*(c[i]-1)/2;int lb=E;double T=TH,al=pow(TC/TH,1/(MV/1000));
  auto upd=[&](int k,int i,int s,int skip){int d=0;for(int x:nb[i])if(x!=skip){int q=o[p[k][i]][p[k][x]];if(!q){d+=2*s;c[0]+=s;continue;}if(s>0)d+=c[q]++;else d-=--c[q];}return d;};
  for(double z=0;z<MV&&E;z++){if(((long)z)%1000==0){T*=al;if(((long)z)%1000000==0&&el()>secs)break;}
   int k=nx()%K,i=nx()%50,j=nx()%50;if(i==j)continue;
   int d=upd(k,i,-1,j)+upd(k,j,-1,i);swap(p[k][i],p[k][j]);d+=upd(k,i,1,j)+upd(k,j,1,i);
   if(d<=0||ur()<exp(-d/T)){E+=d;if(E<lb)lb=E;}else{upd(k,i,-1,j);upd(k,j,-1,i);swap(p[k][i],p[k][j]);upd(k,i,1,j);upd(k,j,1,i);}}
  runs++;ends.push_back(lb);if(lb<best)best=lb;
  if(!E){printf("PACKING copies=%d m=%d b=%d cycles",K*m,m,K);for(int i=7;i<n;i++)printf(" %s",v[i]);printf(" t=%.1f\n",el());for(int k=0;k<K;k++){printf("BASE");for(int i=0;i<50;i++)printf(" %d",p[k][i]);puts("");}break;}}
 printf("copies=%d m=%d b=%d full_orbits=%d runs=%d best=%d ends:",K*m,m,K,full,runs,best);for(size_t i=0;i<ends.size()&&i<12;i++)printf(" %d",ends[i]);puts("");}
