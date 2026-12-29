/* softwall_paired.c (R1545, Opus 5.6): paired step refinement for the soft-wall survival check.
   Model (sigma = 1): rate mu_t = mu_0 + W_t, credit D_t = D_0 + int_0^t mu_s ds, killing at rate exp(-D_t).
   F_t = E[exp(-Lambda_t)], Lambda_t = int_0^t exp(-D_s) ds. The pair (mu, D) is advanced exactly on a grid of step h0 = 0.0025
   and Lambda is formed by the trapezoid rule on that grid and on its subgrids 0.005, 0.01 and 0.02, so that the four step sizes
   share every path and their differences are free of the sampling noise common to them.
   Where the credit is so high that it cannot come back below 45 within a block (7.5 standard deviations), the path takes one
   exact Gaussian step over the whole block; the killing left out there is below 800*exp(-45) for a path.
   Build: gcc -O3 -march=native -o softwall_paired softwall_paired.c -lm
   Run:   ./softwall_paired 0 3 3000000 154501 > paired_0_3_seed154501.txt ; the same with seed 154502 (about 15 minutes each)
   Then:  python3 softwall_paired_summary.py paired_0_3_seed154501.txt paired_0_3_seed154502.txt
   Output lines: R, step index (0: 0.0025, 1: 0.005, 2: 0.01, 3: 0.02), horizon index, sum and sum of squares of t^(1/4) exp(-Lambda),
   the same for the difference from the finest step and for the change from t = 100, and the number of paths. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t next(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline double unif(void){return ((next()>>11)+0.5)*(1.0/9007199254740992.0);}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
static inline void gauss2(double*a,double*b){double r=sqrt(-2.0*log(unif())),u=6.283185307179586*unif();*a=r*cos(u);*b=r*sin(u);}
#define NT 9
#define NL 4
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: softwall_paired mu0 D0 npaths seed\n");return 1;}
  double mu0=atof(argv[1]),D0=atof(argv[2]);long n=atol(argv[3]);seed((uint64_t)atol(argv[4]));
  const double T[NT]={25,50,100,200,400,800,1600,3200,6400};
  const double B=0.02,h0=B/8,sh=sqrt(h0),h32=h0*sh,c2=1.0/sqrt(12.0);
  long blk[NT];for(int k=0;k<NT;k++)blk[k]=(long)floor(T[k]/B+0.5);
  static double sum[NL][NT],sq[NL][NT],dl[NL][NT],dl2[NL][NT],dt[NL][NT],dt2[NL][NT];
  double f[NT];for(int k=0;k<NT;k++)f[k]=pow(T[k],0.25);
  for(long p=0;p<n;p++){
    double mu=mu0,D=D0,e0=exp(-D),L[NL]={0,0,0,0},w[NL][NT];int k=0,dead=0;long i=0;
    while(k<NT){
      if(dead){for(;k<NT;k++)for(int l=0;l<NL;l++)w[l][k]=0;break;}
      long left=blk[k]-i,m=1;
      if(D>50){ /* longest admissible jump: D + mu t - 7.5 sqrt(t^3/3) > 45 */
        long c=left;while(c>1){double t=c*B,lo=D+(mu<0?mu*t:0)-7.5*sqrt(t*t*t/3);if(lo>45)break;c>>=1;}
        if(c>1)m=c;
      }
      if(m>1){double t=m*B,st=sqrt(t),a,b;gauss2(&a,&b);D+=mu*t+t*st*(0.5*a+c2*b);mu+=st*a;e0=exp(-D);i+=m;}
      else{
        double e[9];e[0]=e0;
        for(int j=1;j<=8;j++){double a,b;gauss2(&a,&b);D+=mu*h0+h32*(0.5*a+c2*b);mu+=sh*a;e[j]=exp(-D);}
        L[0]+=0.5*h0*(e[0]+e[8])+h0*(e[1]+e[2]+e[3]+e[4]+e[5]+e[6]+e[7]);
        L[1]+=h0*(e[0]+e[8])+2*h0*(e[2]+e[4]+e[6]);
        L[2]+=2*h0*(e[0]+e[8])+4*h0*e[4];
        L[3]+=4*h0*(e[0]+e[8]);
        e0=e[8];i++;if(L[0]>40)dead=1;
      }
      if(i==blk[k]){for(int l=0;l<NL;l++)w[l][k]=dead?0:exp(-L[l]);k++;}
    }
    for(int l=0;l<NL;l++)for(int q=0;q<NT;q++){double x=f[q]*w[l][q];sum[l][q]+=x;sq[l][q]+=x*x;
      double y=x-f[q]*w[0][q];dl[l][q]+=y;dl2[l][q]+=y*y;double z=x-f[2]*w[l][2];dt[l][q]+=z;dt2[l][q]+=z*z;}
  }
  printf("# start %g %g paths %ld seed %s\n",mu0,D0,n,argv[4]);
  for(int l=0;l<NL;l++)for(int q=0;q<NT;q++)printf("R %d %d %.12g %.12g %.12g %.12g %.12g %.12g %ld\n",l,q,sum[l][q],sq[l][q],dl[l][q],dl2[l][q],dt[l][q],dt2[l][q],n);
  return 0;
}
