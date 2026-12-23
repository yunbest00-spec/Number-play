// small sound kit: moving filter, ringing metal, moving delay
#include <math.h>
#include <stdlib.h>
// state variable filter whose frequency and resonance may change on every sample. mode 0 low, 1 band, 2 high
void svf(const float*x,float*y,const float*fc,const float*q,int n,int mode,float sr){float a=0,b=0;for(int i=0;i<n;i++){float f=fc[i];if(f>sr*.46f)f=sr*.46f;if(f<10)f=10;float g=tanf(3.14159265f*f/sr),k=1.f/q[i],a1=1.f/(1.f+g*(g+k)),a2=g*a1,a3=g*a2,v3=x[i]-b,v1=a1*a+a2*v3,v2=b+a2*a+a3*v3;a=2*v1-a;b=2*v2-b;y[i]=mode==0?v2:mode==1?k*v1:x[i]-k*v1-v2;}}
// sum of ringing tones
void modal(float*y,int n,const float*f,const float*a,const float*t60,const float*ph,int m,float sr){for(int j=0;j<m;j++){double w=2*M_PI*f[j]/sr,r=exp(-6.9078/(t60[j]*sr)),c=2*r*cos(w),r2=r*r;double s1=a[j]*sin(ph[j]-w)/r,s2=a[j]*sin(ph[j]-2*w)/(r*r);for(int i=0;i<n;i++){double s=c*s1-r2*s2;y[i]+=(float)s;s2=s1;s1=s;}}}
// delay that changes: passing by, whirling
void vdelay(const float*x,float*y,const float*d,int n){for(int i=0;i<n;i++){float p=i-d[i];int k=(int)floorf(p);float u=p-k;y[i]=(k>=0&&k<n?x[k]*(1-u):0)+(k+1>=0&&k+1<n?x[k+1]*u:0);}}
// look-ahead limiter
void limit(float*l,float*r,int n,float ceil,int look,float rel){float g=1;float*p=malloc(n*sizeof(float));for(int i=0;i<n;i++){float m=fmaxf(fabsf(l[i]),fabsf(r[i]));p[i]=m>ceil?ceil/m:1;}
 float*q=malloc(n*sizeof(float));for(int i=0;i<n;i++){float m=1;for(int k=0;k<look&&i+k<n;k++)if(p[i+k]<m)m=p[i+k];q[i]=m;}
 float a=1.f/(look*.5f);for(int i=0;i<n;i++){g+=(q[i]<g?(q[i]-g)*fminf(1,a*6):(q[i]-g)*rel);if(g>p[i])g=p[i];l[i]*=g;r[i]*=g;}free(p);free(q);}
