/* three point masses, 6th-order Yoshida steps, relativity of the close pair as an extra force; x north, y east, z away from us; AU, days */
#include <math.h>
#include <stdlib.h>
#define GG 2.959122082855911e-4
#define C2 29979.06351  /* (173.1446327 AU/d)^2 */
static double m[3];
static void acc(const double*x,double*a){for(int i=0;i<9;i++)a[i]=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=x[3*j+k]-x[3*i+k];r2+=d[k]*d[k];}double r=sqrt(r2),f=GG/(r2*r);if(i==0&&j==1)f*=1+6*GG*(m[0]+m[1])/(C2*r);for(int k=0;k<3;k++){a[3*i+k]+=m[j]*f*d[k];a[3*j+k]-=m[i]*f*d[k];}}}
static const double w[7]={0.784513610477560,0.235573213359357,-1.17767998417887,1.31518632068391,-1.17767998417887,0.235573213359357,0.784513610477560};
static void step(double*s,double h){double a[9];for(int q=0;q<7;q++){double g=w[q]*h;for(int i=0;i<9;i++)s[i]+=.5*g*s[9+i];acc(s,a);for(int i=0;i<9;i++)s[9+i]+=g*a[i];for(int i=0;i<9;i++)s[i]+=.5*g*s[9+i];}}
static void at(const double*S,int n0,double h,double t,double*o){long k=lround(t/h)+n0;for(int i=0;i<18;i++)o[i]=S[18*k+i];double d=t-(k-n0)*h;if(fabs(d)>1e-13)step(o,d);}
/* s0: state at t=0; times in days from there; outputs 18 numbers per time; eclipse guesses -> time of least distance, distance, z of the pair */
int run(const double*M,const double*s0,double h,double tmin,double tmax,int nt,const double*t,double*out,int ne,double*g,double*sep,double*zp){
 for(int i=0;i<3;i++)m[i]=M[i];int nb=(int)(-tmin/h)+4,nf=(int)(tmax/h)+4;double*S=malloc(sizeof(double)*18*(nb+nf+1));double s[18];
 for(int d=-1;d<2;d+=2){for(int i=0;i<18;i++)s[i]=s0[i];int n=d<0?nb:nf;for(int i=0;i<18;i++)S[18*nb+i]=s[i];for(int k=1;k<=n;k++){step(s,d*h);for(int i=0;i<18;i++)S[18*(nb+d*k)+i]=s[i];}}
 for(int j=0;j<nt;j++)at(S,nb,h,t[j],out+18*j);
 for(int j=0;j<ne;j++){double x=g[j],o[18];int ok=0;for(int q=0;q<12;q++){if(!(x>=tmin&&x<=tmax))break;at(S,nb,h,x,o);double X=o[3]-o[0],Y=o[4]-o[1],Z=o[5]-o[2],U=o[12]-o[9],V=o[13]-o[10],r=X*X+Y*Y,v=U*U+V*V;double f=(X*U+Y*V)/(v-GG*(m[0]+m[1])*r/pow(r+Z*Z,1.5));x-=f;sep[j]=sqrt(r);zp[j]=(m[0]*o[2]+m[1]*o[5])/(m[0]+m[1]);if(fabs(f)<1e-8){ok=1;break;}}g[j]=ok?x:NAN;}
 free(S);return 0;}
