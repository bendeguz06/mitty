// Exhaustive search over HS copies invariant under t: (i,a)->(i,a+1 mod 7), i<7, plus a fixed point.
// Pairs fall in 175 t-orbits; a t-invariant HS copy uses 25. Six copies are H, sH, .., with s: (i,a)->(pi(i),u*a) of image-length m,
// and b base copies, b*m=6. stdin: an order-7 automorphism of HS (50 images). Usage: z7 M U [listfile]   pi = 6/m cycles of length m on 0..5, 6 fixed.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std; typedef unsigned __int128 B;
int nb[50][7];bool A[50][50];
int main(int n,char**v){int M=atoi(v[1]),U=atoi(v[2]);
 auto P=[](int j,int i){return j*5+i%5;};auto Q=[](int j,int i){return 25+j*5+i%5;};auto add=[&](int a,int b){A[a][b]=A[b][a]=1;};
 for(int j=0;j<5;j++)for(int i=0;i<5;i++){add(P(j,i),P(j,i+1));add(Q(j,i),Q(j,i+2));for(int k=0;k<5;k++)add(P(j,i),Q(k,i+j*k));}
 int t[50];for(int&x:t)if(scanf("%d",&x)!=1)return 1;int inf=-1;vector<vector<int>>C;vector<char>sn(50);
 for(int i=0;i<50;i++)if(!sn[i]){vector<int>w;for(int x=i;!sn[x];x=t[x]){sn[x]=1;w.push_back(x);}if(w.size()==1)inf=i;else C.push_back(w);}
 // orbit ids: inf-i: i ; within i, diff d=1..3: 7+3i+d-1 ; i<j, diff b-a: 28+7*idx(i,j)+diff
 int ix[7][7],q=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)ix[i][j]=q++;
 auto id=[&](int i,int a,int j,int b){if(i==j){int d=(b-a+7)%7;if(d>3)d=7-d;return 7+3*i+d-1;}if(i>j){swap(i,j);swap(a,b);}return 28+7*ix[i][j]+(b-a+7)%7;};
 int pi[7];for(int i=0;i<6;i++)pi[i]=i/M*M+(i%M+1)%M;pi[6]=6;int so[175];for(int&x:so)x=-1;int ns=0;static int sm[175];
 for(int i=0;i<7;i++){sm[i]=pi[i];for(int d=1;d<=3;d++)sm[7+3*i+d-1]=id(pi[i],0,pi[i],d*U%7);for(int j=i+1;j<7;j++)for(int d=0;d<7;d++)sm[28+7*ix[i][j]+d]=id(pi[i],0,pi[j],d*U%7);}
 int full=0,len[175];for(int i=0;i<175;i++)if(so[i]<0){int L=0;for(int x=i;so[x]<0;x=sm[x]){so[x]=ns;L++;}len[ns]=L;full+=L==M;ns++;}
 // s-orbits longer than M are possible (s^M not trivial): then require all images s^0..s^(M-1) distinct: treated by s^M=1 only
 for(int i=0;i<ns;i++)if(len[i]>M){printf("m=%d u=%d skipped: s has order > m on slots\n",M,U);return 0;}
 // HS quotient edges for ordered cycles, starting with the one joined to inf
 int f=0;for(int i=0;i<7;i++)if(A[inf][C[i][0]])f=i;swap(C[0],C[f]);
 struct Ed{int j,a,b;};vector<Ed>E[7];int cnt=1;for(int i=0;i<7;i++){for(int d=1;d<=3;d++)if(A[C[i][0]][C[i][d]]){E[i].push_back({i,0,d});cnt++;}for(int j=0;j<i;j++)for(int d=0;d<7;d++)if(A[C[i][0]][C[j][d]]){E[i].push_back({j,0,d});cnt++;}}
 if(cnt!=25){puts("bad quotient");return 1;}
 long sol=0,nodes=0;vector<B>list;vector<vector<int>>raw;int lab[7],r[7];bool ul[7]={0};static int us[175];int sl[25],ne;
 for(int e=1;e<=3;e++){ // e and -e give the same family up to relabelling only if checked; keep all six below
 for(int sg=0;sg<2;sg++){int ee=sg?7-e:e;
  auto rec=[&](auto&&self,int k)->void{nodes++;if(k==7){sol++;if(raw.size()<3000000)raw.push_back(vector<int>(sl,sl+25));return;}
   for(int L=0;L<7;L++)if(!ul[L]){ul[L]=1;lab[k]=L;for(int s=0;s<(k?7:1);s++){r[k]=s;int st=ne;bool ok=1;
     if(k==0){sl[ne]=L;int o=so[L];if(len[o]!=M||us[o])ok=0;us[o]++;ne++;}
     for(auto&x:E[k]){if(!ok)break;int w=id(L,(s+x.a*ee)%7,lab[x.j],(r[x.j]+x.b*ee)%7);int o=so[w];if(len[o]!=M||us[o])ok=0;us[o]++;sl[ne++]=w;}
     if(ok)self(self,k+1);while(ne>st)us[so[sl[--ne]]]--; }ul[L]=0;}};
  ne=0;rec(rec,0);}}
 for(auto&x:raw)sort(x.begin(),x.end());sort(raw.begin(),raw.end());raw.erase(unique(raw.begin(),raw.end()),raw.end());
 printf("m=%d u=%d full_slots=%d/175 nodes=%ld hits=%ld distinct_base_copies=%zu%s\n",M,U,full*M,nodes,sol,raw.size(),sol>3000000?" (list truncated)":"");
 if(M==6&&raw.size()){printf("SOLUTION");for(int x:raw[0])printf(" %d",x);puts("");}
 if(n>3){FILE*F=fopen(v[3],"wb");for(auto&x:raw)for(int y:x){unsigned char c=y;fwrite(&c,1,1,F);}fclose(F);}
}
