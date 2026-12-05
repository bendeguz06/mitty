// Kempe-chain + random-kick edge colouring of XP(2n,S), n=4k+1. usage: kempe K MAXITERS < reps > certs
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MV 200
#define MC 40
#define ME 2000
static const char*ALPH="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
static int n,k,C,V,E,eu[ME],ev[ME],ec[ME],eid[MV][MC]; // eid[v][c]=edge id or -1
static uint64_t rs;
static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline int other(int e,int v){return eu[e]==v?ev[e]:eu[e];}
static void setc(int e,int c){ec[e]=c;eid[eu[e]][c]=e;eid[ev[e]][c]=e;}
static void unsetc(int e){int c=ec[e];eid[eu[e]][c]=-1;eid[ev[e]][c]=-1;ec[e]=-1;}
static int solve(long maxit){
  memset(eid,-1,sizeof eid);
  int q[ME],qn=0;
  int perm[ME];for(int i=0;i<E;i++)perm[i]=i;
  for(int i=E-1;i>0;i--){int j=rnd()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
  for(int i=0;i<E;i++)ec[i]=-1;
  for(int i=0;i<E;i++)q[qn++]=perm[i];
  long it=0;int head=0; // queue as circular via array of size E: use stack instead
  // use stack
  qn=E;
  while(qn>0){
    if(++it>maxit)return 0;
    int e=q[--qn];int u=eu[e],v=ev[e];
    if(rnd()&1){int t=u;u=v;v=t;}
    int fu[MC],fv[MC],nu=0,nv=0,com=-1,ncom=0;
    for(int c=0;c<C;c++){int a=eid[u][c]<0,b=eid[v][c]<0;if(a)fu[nu++]=c;if(b)fv[nv++]=c;if(a&&b){ncom++;if(rnd()%ncom==0)com=c;}}
    if(com>=0){setc(e,com);continue;}
    // Kempe attempts
    int done=0;
    int tries=nu*nv;
    int off=rnd()%tries;
    for(int t=0;t<tries&&!done;t++){
      int idx=(t+off)%tries;int a=fu[idx/nv],b=fv[idx%nv];
      // a free at u, not free at v; b free at v, not free at u. path from v: a,b,a,...
      int path[MV],pl=0,cur=v,c=a,bad=0;
      while(1){int f=eid[cur][c];if(f<0)break;path[pl++]=f;cur=other(f,cur);if(cur==u){bad=1;break;}c=(c==a)?b:a;}
      if(bad)continue;
      for(int i=0;i<pl;i++){}
      int oc[MV];for(int i=0;i<pl;i++){oc[i]=ec[path[i]];unsetc(path[i]);}
      for(int i=0;i<pl;i++)setc(path[i],oc[i]==a?b:a);
      setc(e,a);done=1;
    }
    if(done)continue;
    // kick: colour e with random a free at u, evict edge at v with colour a
    int a=fu[rnd()%nu];int f=eid[v][a];
    unsetc(f);setc(e,a);q[qn++]=f;
  }
  return 1;
}
int main(int argc,char**argv){
  k=atoi(argv[1]);long maxit=atol(argv[2]);int seed0=argc>3?atoi(argv[3]):1;
  n=4*k+1;C=2*k+1;V=2*n;
  char line[512];
  while(fgets(line,sizeof line,stdin)){
    int in[64]={0},S[64],ns=0;char*p=line;
    while(*p&&*p!='\n'){int d=strtol(p,&p,10);S[ns++]=d;in[d]=1;if(*p==',')p++;}
    if(ns!=k)continue;
    E=0;
    for(int x=0;x<n;x++){
      for(int d=1;d<=2*k;d++)if(in[d]){eu[E]=x;ev[E]=(x+d)%n;E++;}
      for(int d=1;d<=2*k;d++)if(!in[d]){eu[E]=n+x;ev[E]=n+(x+d)%n;E++;}
      eu[E]=x;ev[E]=n+x;E++;
    }
    int ok=0,rest=0;
    for(rest=0;rest<1000000&&!ok;rest++){rs=0x9E3779B97F4A7C15ULL*(seed0+rest+1)^(uint64_t)ns*1234567;for(int i=0;i<10;i++)rnd();ok=solve(maxit);}
    if(!ok){fprintf(stderr,"FAIL %s",line);printf("FAIL %s",line);fflush(stdout);continue;}
    // verify
    for(int v=0;v<V;v++){int seen[MC]={0};for(int c=0;c<C;c++)if(eid[v][c]<0){fprintf(stderr,"BUG\n");return 1;}}
    for(int i=0;i<ns;i++)printf("%d%s",S[i],i<ns-1?",":" ");
    for(int e=0;e<E;e++)putchar(ALPH[ec[e]]);
    putchar('\n');fflush(stdout);
  }
}
