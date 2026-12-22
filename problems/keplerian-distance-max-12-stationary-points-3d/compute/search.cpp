// Count stationary points of |X1(u)-X2(v)|^2 for two ellipses sharing a focus.
// Ellipse i: p_i (a_i(cos u - e_i)) + q_i a_i b_i sin u. Eliminate v:
//   dF/dv=0: A sin v + B cos v + C sin v cos v = 0 (2 or 4 roots v), then track zeros of dF/du.
// Instead we use the symmetric elimination: for fixed u, dF/du=0 is linear in (cos v, sin v):
//   P(u) cos v + Q(u) sin v = R(u) -> two branches v=phi+-acos(R/rho) where |R|<=rho.
// Zeros of dF/dv along each branch are the stationary points. A branch end (|R|=rho) joins both branches.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std; typedef double D;
struct Pr{D e1,e2,a,I,w1,w2;};
struct C{D e1,e2,b1,b2,a,k,l,m,n;}; // a1=1, a2=a; k=p1.p2 l=p1.q2 m=q1.p2 n=q1.q2
C mk(const Pr&p){C c;c.e1=p.e1;c.e2=p.e2;c.b1=sqrt(1-p.e1*p.e1);c.b2=sqrt(1-p.e2*p.e2);c.a=p.a;
 D c1=cos(p.w1),s1=sin(p.w1),c2=cos(p.w2),s2=sin(p.w2),ci=cos(p.I);
 c.k=c1*c2+s1*s2*ci;c.l=-c1*s2+s1*c2*ci;c.m=-s1*c2+c1*s2*ci;c.n=s1*s2+c1*c2*ci;return c;}
// F/1 = |X1|^2/2+|X2|^2/2-X1.X2
inline D Fv(const C&c,D cu,D su,D cv,D sv){D x=cu-c.e1,y=c.b1*su;
 return c.a*c.a*(1-c.e2*cv)*c.e2*sv - c.a*((x*c.k+y*c.m)*(-sv)+(x*c.l+y*c.n)*c.b2*cv);}
inline bool br(const C&c,D cu,D su,D&cp,D&sp,D&h){ // cos,sin of phi and R/rho
 D dx=-su,dy=c.b1*cu; D P=c.a*(dx*c.k+dy*c.m),Q=c.a*c.b2*(dx*c.l+dy*c.n);
 D R=(1-c.e1*cu)*c.e1*su+c.e2*P; D r=sqrt(P*P+Q*Q); cp=P/r;sp=Q/r;h=R/r;return fabs(h)<=1;}
static int NN=0; static vector<D> CU,SU;
void grid(int N){if(N==NN)return;NN=N;CU.resize(N);SU.resize(N);for(int i=0;i<N;i++){CU[i]=cos(2*M_PI*(i+.5)/N);SU[i]=sin(2*M_PI*(i+.5)/N);}}
inline void ev(const C&c,D cu,D su,bool&ok,D&g1,D&g2){D cp,sp,h;ok=br(c,cu,su,cp,sp,h);if(!ok)return;D s=sqrt(1-h*h);
 g1=Fv(c,cu,su,cp*h-sp*s,sp*h+cp*s);g2=Fv(c,cu,su,cp*h+sp*s,sp*h-cp*s);}
int count(const C&c){int n=0;bool o0;D a0=0,b0=0;ev(c,CU[NN-1],SU[NN-1],o0,a0,b0);
 for(int i=0;i<NN;i++){bool o;D a=0,b=0;ev(c,CU[i],SU[i],o,a,b);
  if(o&&o0){n+=(a>0)!=(a0>0);n+=(b>0)!=(b0>0);}
  else if(o!=o0){ // locate the branch end, then resample the cap quadratically towards it
   D h=2*M_PI/NN,ui=2*M_PI*(i+.5)/NN,in=o?ui:ui-h,out=o?ui-h:ui,x=o?a:a0,y=o?b:b0,q,r;bool k;
   D lo=in,hi=out;for(int t=0;t<45;t++){D mid=.5*(lo+hi);ev(c,cos(mid),sin(mid),k,q,r);if(k)lo=mid;else hi=mid;}
   const int M=24;for(int t=1;t<=M;t++){D w=1-(D)t/M,z=lo+(in-lo)*w*w;ev(c,cos(z),sin(z),k,q,r);if(!k)continue;n+=(q>0)!=(x>0);n+=(r>0)!=(y>0);x=q;y=r;}
   n+=(x>0)!=(y>0);}
  o0=o;a0=a;b0=b;}
 return n;}
// closeness to gaining a pair: smallest normalised |g| at a local extremum of g of the non-crossing kind
D slack(const C&c){vector<D>A(NN),B(NN);vector<char>O(NN);D mx=0;for(int i=0;i<NN;i++){bool o;D a=0,b=0;ev(c,CU[i],SU[i],o,a,b);O[i]=o;A[i]=a;B[i]=b;if(o)mx=max(mx,max(fabs(a),fabs(b)));}
 D best=1;for(int i=0;i<NN;i++){int p=(i+NN-1)%NN,q=(i+1)%NN;if(!(O[p]&&O[i]&&O[q]))continue;for(auto V:{&A,&B}){D x=(*V)[p],y=(*V)[i],z=(*V)[q];
  if((x>0)==(y>0)&&(z>0)==(y>0)&&fabs(y)<=fabs(x)&&fabs(y)<=fabs(z))best=min(best,fabs(y)/mx);}}return best;}
int main(int c,char**v){
 if(c==2){Pr p;while(scanf("%lf %lf %lf %lf %lf %lf",&p.e1,&p.e2,&p.a,&p.I,&p.w1,&p.w2)==6){int N=atoi(v[1]);grid(N);printf("%d\n",count(mk(p)));}return 0;}
unsigned seed=atoi(v[1]);double secs=atof(v[2]);mt19937_64 g(seed);uniform_real_distribution<D>U(0,1);normal_distribution<D>Z;
 // self test: circle-ellipse witness a=1,e=R=1/2,I=pi/2 has 10 (taken as ellipse 1)
 grid(4000);{Pr p{.5,.001,.5,1.57,.01,.02};if(seed==1)printf("selftest circle witness: %d\n",count(mk(p)));}
 long H[40]={0},H2[40]={0};time_t t0=time(0);auto rnd=[&](int mode){Pr p;D x=U(g),y=U(g);
   if(mode==0){p.e1=sqrt(x);p.e2=sqrt(y);}else{p.e1=1-pow(10,-4*x);p.e2=1-pow(10,-4*y);}
   p.a=exp((mode?6:3)*(U(g)-.5));D z=U(g);p.I=(mode&&z<.4)?pow(10,-4*U(g)):(mode&&z<.6)?M_PI-pow(10,-4*U(g)):(mode&&z<.75)?M_PI/2+Z(g)*.03:acos(2*U(g)-1);
   p.w1=2*M_PI*U(g);p.w2=2*M_PI*U(g);if(mode&&U(g)<.3)p.w1=round(p.w1/(M_PI/2))*M_PI/2+Z(g)*.02;if(mode&&U(g)<.3)p.w2=round(p.w2/(M_PI/2))*M_PI/2+Z(g)*.02;return p;};
 vector<Pr> top;long tot=0;int bestn=0;
 auto confirm=[&](const Pr&p){int r=99;for(int N:{6007,20011,60013}){grid(N);r=min(r,count(mk(p)));}return r;};
 grid(256);
 while(time(0)-t0<secs*.4){for(int i=0;i<2000;i++){int m=i/1000;Pr p=rnd(m);grid(m?768:256);int n=count(mk(p));tot++;{int z=n<39?n:39;if(m)H2[z]++;else H[z]++;}
   if(n>=12&&top.size()<4000&&(n>12||U(g)<.2)){top.push_back(p);if(n>12){int r=confirm(p);printf("RAW %d-%d %.17g %.17g %.17g %.17g %.17g %.17g\n",n,r,p.e1,p.e2,p.a,p.I,p.w1,p.w2);if(r>12)printf("HIT %d e1=%.17g e2=%.17g a=%.17g I=%.17g w1=%.17g w2=%.17g\n",r,p.e1,p.e2,p.a,p.I,p.w1,p.w2);bestn=max(bestn,r);}}}}
 // climb: from 12-point pairs, minimise slack while keeping count>=12
 long steps=0,climbs=0;D bs=1;size_t k=0;
 while(!top.empty()&&time(0)-t0<secs){Pr p=top[(k++)%top.size()];if(confirm(p)<12)continue;climbs++;grid(1024);D s=slack(mk(p)),sc=.05;
  for(int it=0;it<400&&time(0)-t0<secs;it++){Pr q=p;q.e1=1-(1-q.e1)*exp(sc*Z(g));q.e2=1-(1-q.e2)*exp(sc*Z(g));q.a*=exp(sc*Z(g));q.I+=sc*Z(g);q.w1+=sc*Z(g);q.w2+=sc*Z(g);
   if(q.e1<=0||q.e2<=0||q.e1>=1-1e-7||q.e2>=1-1e-7)continue;C cc=mk(q);int n=count(cc);steps++;if(n<12)continue;
   if(n>12){int r=confirm(q);grid(1024);bestn=max(bestn,r);if(r>12)printf("HIT %d e1=%.17g e2=%.17g a=%.17g I=%.17g w1=%.17g w2=%.17g\n",r,q.e1,q.e2,q.a,q.I,q.w1,q.w2);continue;}
   D t=slack(cc);if(t<s){s=t;p=q;sc=min(.3,sc*1.3);}else sc=max(1e-5,sc*.96);}
  bs=min(bs,s);}
 printf("seed %u samples %ld pool %zu climbs %ld steps %ld max_confirmed_above12 %d min_slack %.2e\n uniform:",seed,tot,top.size(),climbs,steps,bestn,bs);
 for(int i=0;i<40;i++)if(H[i])printf(" %d:%ld",i,H[i]);printf("\n extreme:");for(int i=0;i<40;i++)if(H2[i])printf(" %d:%ld",i,H2[i]);puts("");return 0;}
