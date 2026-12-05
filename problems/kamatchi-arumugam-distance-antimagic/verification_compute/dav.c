/* Independent verifier for the Kamatchi-Arumugam distance antimagic conjecture.
 * Written from scratch for verification; shares no code with compute/dal.c.
 *
 * Definition used: G on n vertices, bijection f:V->{1..n}, w(u)=sum_{v in N(u)} f(v);
 * f is distance antimagic iff the w(u) are pairwise distinct.
 * Twin: u!=v with N(u)=N(v) (open neighbourhoods).
 *
 * Usage:
 *   dav search SEED [tree] [cert]  : read graph6/sparse6 graphs on stdin; for every twin-free one find a
 *                                    labelling (random -> local search -> exhaustive for n<=11).
 *                                    "tree": also assert input is a tree and twin-free <=> no two leaves
 *                                    share a neighbour. "cert": print "<g6> l1,..,ln" for each twin-free graph.
 *                                    Any failure prints "FAIL <g6>" on stdout.
 *   dav check                      : read lines "<g6> T" or "<g6> l1,...,ln [anything]"; lines whose second
 *                                    token is COUNT are ignored. Verify T lines have twins and labelling lines
 *                                    are twin-free with a valid bijective distance antimagic labelling.
 *   dav count                      : read graph6 lines, print "<g6> <exact number of valid labellings>".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 32
static int n;
static uint32_t adj[MAXN];
static int nbr[MAXN][MAXN], deg[MAXN];

static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }

static int decode(const char *s){
    int i,j;
    memset(adj,0,sizeof adj);
    if(s[0]==':'){ /* sparse6 */
        const char *p=s+1; n=*p++-63; if(n<0||n>=63||n>MAXN) return -1;
        int k=0; while((1<<k)<n) k++;
        if(k==0) k=1; /* n=1: still reads 1-bit x per spec (ignored) */
        int v=0; int bitsleft=0; int cur=0;
        #define GETBIT(out) do{ if(bitsleft==0){ if(*p==0||*p=='\n'){goto done;} cur=*p++-63; bitsleft=6;} bitsleft--; out=(cur>>bitsleft)&1; }while(0)
        for(;;){
            int b,x=0,t;
            GETBIT(b);
            for(t=0;t<k;t++){ int bb; GETBIT(bb); x=(x<<1)|bb; }
            if(b) v++;
            if(x>=n||v>=n) break;
            if(x>v) v=x; else { if(x!=v){ adj[x]|=1u<<v; adj[v]|=1u<<x; } else return -2; }
        }
        done:;
    } else {
        n=s[0]-63; if(n<0||n>=63||n>MAXN) return -1;
        const char *p=s+1; int bit=0; int cur=0;
        for(j=1;j<n;j++) for(i=0;i<j;i++){
            if(bit==0){ cur=*p++-63; if(cur<0||cur>63) return -3; bit=6; }
            bit--;
            if((cur>>bit)&1){ adj[i]|=1u<<j; adj[j]|=1u<<i; }
        }
    }
    for(i=0;i<n;i++){ deg[i]=0; for(j=0;j<n;j++) if(adj[i]>>j&1) nbr[i][deg[i]++]=j; }
    return 0;
}

static int has_twins(void){
    for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(adj[u]==adj[v]) return 1;
    return 0;
}

static int lab[MAXN];
static int wt[MAXN];
static int seen[MAXN*MAXN+1];
static int stamp=0;

static int valid(void){ /* labels lab[] assumed a permutation of 1..n */
    stamp++;
    for(int u=0;u<n;u++){ int s=0; for(int t=0;t<deg[u];t++) s+=lab[nbr[u][t]]; wt[u]=s; }
    /* use a separate stamp array */
    static int st[MAXN*MAXN+1]; static int stp=0; stp++;
    for(int u=0;u<n;u++){ if(st[wt[u]]==stp) return 0; st[wt[u]]=stp; }
    return 1;
}
static int conflicts(void){
    static int cnt[MAXN*MAXN+1];
    int c=0;
    for(int u=0;u<n;u++){ int s=0; for(int t=0;t<deg[u];t++) s+=lab[nbr[u][t]]; wt[u]=s; }
    for(int u=0;u<n;u++) cnt[wt[u]]=0;
    for(int u=0;u<n;u++){ c+=cnt[wt[u]]; cnt[wt[u]]++; }
    return c;
}
static void shuffle(void){
    for(int i=0;i<n;i++) lab[i]=i+1;
    for(int i=n-1;i>0;i--){ int j=rnd()%(i+1); int t=lab[i]; lab[i]=lab[j]; lab[j]=t; }
}
static int localsearch(long maxsteps){
    shuffle(); int c=conflicts(); long steps=0;
    while(c>0 && steps<maxsteps){
        steps++;
        int a=rnd()%n, b=rnd()%n; if(a==b) continue;
        int t=lab[a]; lab[a]=lab[b]; lab[b]=t;
        int c2=conflicts();
        if(c2<=c || (rnd()%100)<3) c=c2; else { t=lab[a]; lab[a]=lab[b]; lab[b]=t; }
        if(steps%20000==0 && c>0){ shuffle(); c=conflicts(); }
    }
    return c==0;
}
/* exhaustive: iterate all permutations (Heap's algorithm); return number valid (or stop at first if stop=1) */
static long long exhaustive(int stop){
    int c[MAXN]; long long cntv=0;
    for(int i=0;i<n;i++){ lab[i]=i+1; c[i]=0; }
    if(valid()){ cntv++; if(stop) return 1; }
    int i=0;
    while(i<n){
        if(c[i]<i){
            int a=(i%2==0)?0:c[i]; int t=lab[a]; lab[a]=lab[i]; lab[i]=t;
            if(valid()){ cntv++; if(stop) return 1; }
            c[i]++; i=0;
        } else { c[i]=0; i++; }
    }
    return cntv;
}

static int is_tree(void){
    int m=0; for(int i=0;i<n;i++) m+=deg[i]; m/=2;
    if(m!=n-1) return 0;
    uint32_t vis=1, fr=1;
    while(fr){ uint32_t nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=adj[i]; nf&=~vis; vis|=nf; fr=nf; }
    return n==0 ? 0 : vis==((n==32)?0xffffffffu:((1u<<n)-1));
}
static int leaf_criterion_twins(void){ /* twins per leaf criterion: two leaves with same neighbour, or n==... */
    for(int u=0;u<n;u++) for(int v=u+1;v<n;v++)
        if(deg[u]==1&&deg[v]==1&&nbr[u][0]==nbr[v][0]) return 1;
    return 0;
}

int main(int argc,char**argv){
    char line[1024];
    if(argc<2){ fprintf(stderr,"usage\n"); return 1; }
    if(!strcmp(argv[1],"search")){
        rs = (argc>2? strtoull(argv[2],0,10):1)*0x9E3779B97F4A7C15ULL+12345; if(!rs) rs=1;
        int tree=0, cert=0;
        for(int a=3;a<argc;a++){ if(!strcmp(argv[a],"tree")) tree=1; if(!strcmp(argv[a],"cert")) cert=1; }
        long long tot=0,tw=0,tf=0,byr=0,byl=0,bye=0,fail=0,bad=0, hist[8]={0};
        while(fgets(line,sizeof line,stdin)){
            char *e=strpbrk(line," \n\r"); if(e) *e=0;
            if(!line[0]||line[0]=='>') continue;
            if(decode(line)<0){ printf("BADDECODE %s\n",line); bad++; continue; }
            tot++;
            if(tree){
                if(!is_tree()){ printf("NOTTREE %s\n",line); bad++; }
                if(leaf_criterion_twins()!=has_twins()){ printf("LEAFCRIT_MISMATCH %s\n",line); bad++; }
            }
            if(has_twins()){ tw++; continue; }
            tf++;
            int ok=0, tries;
            for(tries=0;tries<300;tries++){ shuffle(); if(valid()){ ok=1; break; } }
            if(ok){ byr++; int b=tries==0?0:tries<4?1:tries<16?2:tries<64?3:4; hist[b]++; }
            if(!ok){ for(int r=0;r<5&&!ok;r++) ok=localsearch(200000); if(ok){ byl++; hist[5]++; } }
            if(!ok && n<=11){ ok=exhaustive(1)>0; if(ok){ bye++; hist[6]++; } }
            if(!ok){ for(int r=0;r<200&&!ok;r++) ok=localsearch(1000000); if(ok){ byl++; hist[7]++; } }
            if(!ok){ fail++; printf("FAIL %s\n",line); fflush(stdout); continue; }
            if(!valid()){ printf("INTERNAL %s\n",line); bad++; }
            if(cert){ printf("%s ",line); for(int i=0;i<n;i++) printf(i?",%d":"%d",lab[i]); printf("\n"); }
        }
        fprintf(stderr,"total %lld twins %lld twinfree %lld random %lld local %lld exhaustive %lld FAIL %lld bad %lld | firsttry %lld tries1-3 %lld 4-15 %lld 16-63 %lld 64-299 %lld ls1 %lld exh %lld ls2 %lld\n",
            tot,tw,tf,byr,byl,bye,fail,bad,hist[0],hist[1],hist[2],hist[3],hist[4],hist[5],hist[6],hist[7]);
        return 0;
    }
    if(!strcmp(argv[1],"check")){
        long long tot=0,tl=0,cl=0,bad=0;
        while(fgets(line,sizeof line,stdin)){
            char g6[256], tok[512];
            if(sscanf(line,"%255s %511s",g6,tok)<2) continue;
            if(!strcmp(tok,"COUNT")) continue;
            tot++;
            if(decode(g6)<0){ printf("BADDECODE %s",line); bad++; continue; }
            if(!strcmp(tok,"T")){ tl++; if(!has_twins()){ printf("TBAD %s",line); bad++; } continue; }
            cl++;
            int k=0; char *p=tok; int used[MAXN+2]={0}; int okp=1;
            while(*p){ int x=strtol(p,&p,10); if(k>=n||x<1||x>n||used[x]){ okp=0; break; } used[x]=1; lab[k++]=x; if(*p==',') p++; else if(*p) {okp=0;break;} }
            if(!okp||k!=n){ printf("NOTPERM %s",line); bad++; continue; }
            if(has_twins()){ printf("CERT_ON_TWIN %s",line); bad++; continue; }
            if(!valid()){ printf("INVALID %s",line); bad++; continue; }
        }
        fprintf(stderr,"checked %lld lines: T %lld cert %lld BAD %lld\n",tot,tl,cl,bad);
        return 0;
    }
    if(!strcmp(argv[1],"count")){
        while(fgets(line,sizeof line,stdin)){
            char *e=strpbrk(line," \n\r"); if(e) *e=0;
            if(!line[0]) continue;
            if(decode(line)<0){ printf("BADDECODE %s\n",line); continue; }
            printf("%s %lld\n",line,exhaustive(0)); fflush(stdout);
        }
        return 0;
    }
    return 1;
}
