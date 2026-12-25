// ambient light of a figure: how much of the sky every point sees. ao tris.bin pts.bin out.bin rays maxdist up
#include<stdio.h>
#include<stdlib.h>
#include<math.h>
#include<string.h>
typedef struct{float x,y,z;}V;typedef struct{V lo,hi;int l,r,a,n;}N;
static V*T;static int nt,*ix;static N*nd;static int nn;static V*ce;
static V sub(V a,V b){V r={a.x-b.x,a.y-b.y,a.z-b.z};return r;}static V cr(V a,V b){V r={a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};return r;}static float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static int ax;static int cmp(const void*a,const void*b){float p=((float*)&ce[*(int*)a])[ax],q=((float*)&ce[*(int*)b])[ax];return p<q?-1:p>q;}
static int build(int a,int n){int k=nn++;V lo={1e9,1e9,1e9},hi={-1e9,-1e9,-1e9},cl=lo,ch=hi;for(int i=a;i<a+n;i++){for(int j=0;j<3;j++){V p=T[ix[i]*3+j];lo.x=fminf(lo.x,p.x);lo.y=fminf(lo.y,p.y);lo.z=fminf(lo.z,p.z);hi.x=fmaxf(hi.x,p.x);hi.y=fmaxf(hi.y,p.y);hi.z=fmaxf(hi.z,p.z);}V p=ce[ix[i]];cl.x=fminf(cl.x,p.x);cl.y=fminf(cl.y,p.y);cl.z=fminf(cl.z,p.z);ch.x=fmaxf(ch.x,p.x);ch.y=fmaxf(ch.y,p.y);ch.z=fmaxf(ch.z,p.z);}
 nd[k].lo=lo;nd[k].hi=hi;nd[k].a=a;nd[k].n=n;nd[k].l=nd[k].r=-1;if(n<=4)return k;V d=sub(ch,cl);ax=d.x>d.y&&d.x>d.z?0:d.y>d.z?1:2;qsort(ix+a,n,sizeof(int),cmp);int m=n/2;int l=build(a,m),r=build(a+m,n-m);nd[k].l=l;nd[k].r=r;nd[k].n=0;return k;}
static float hit(V o,V d,float mx){float ix_=1/(fabsf(d.x)<1e-9?1e-9f:d.x),iy=1/(fabsf(d.y)<1e-9?1e-9f:d.y),iz=1/(fabsf(d.z)<1e-9?1e-9f:d.z);int st[64],s=0;st[s++]=0;float best=mx;while(s){N*q=&nd[st[--s]];float a=(q->lo.x-o.x)*ix_,b=(q->hi.x-o.x)*ix_,t0=fminf(a,b),t1=fmaxf(a,b);a=(q->lo.y-o.y)*iy;b=(q->hi.y-o.y)*iy;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));a=(q->lo.z-o.z)*iz;b=(q->hi.z-o.z)*iz;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));if(t1<fmaxf(t0,0)||t0>best)continue;if(q->l>=0){st[s++]=q->l;st[s++]=q->r;continue;}
  for(int i=q->a;i<q->a+q->n;i++){V p=T[ix[i]*3],e1=sub(T[ix[i]*3+1],p),e2=sub(T[ix[i]*3+2],p),h=cr(d,e2);float D=dt(e1,h);if(fabsf(D)<1e-12)continue;float f=1/D;V w=sub(o,p);float u=f*dt(w,h);if(u<0||u>1)continue;V z=cr(w,e1);float v=f*dt(d,z);if(v<0||u+v>1)continue;float t=f*dt(e2,z);if(t>1e-4&&t<best)best=t;}}return best;}
static void*rd(const char*p,long*n){FILE*f=fopen(p,"rb");fseek(f,0,2);*n=ftell(f);rewind(f);void*b=malloc(*n);if(fread(b,1,*n,f)!=(size_t)*n)exit(1);fclose(f);return b;}
int main(int c,char**v){long n;T=rd(v[1],&n);nt=n/36;float*P=rd(v[2],&n);long np=n/24;int R=atoi(v[4]);float mx=atof(v[5]),up=atof(v[6]);ix=malloc(nt*4);ce=malloc(nt*sizeof(V));for(int i=0;i<nt;i++){ix[i]=i;ce[i].x=(T[i*3].x+T[i*3+1].x+T[i*3+2].x)/3;ce[i].y=(T[i*3].y+T[i*3+1].y+T[i*3+2].y)/3;ce[i].z=(T[i*3].z+T[i*3+1].z+T[i*3+2].z)/3;}nd=malloc(sizeof(N)*(2*nt+2));build(0,nt);float*O=malloc(np*4);
#pragma omp parallel for schedule(dynamic,256)
 for(long i=0;i<np;i++){float*q=P+i*6;V m={q[3],q[4],q[5]},o={q[0]+m.x*mx*.004f,q[1]+m.y*mx*.004f,q[2]+m.z*mx*.004f};V u=fabsf(m.y)<.9f?(V){0,1,0}:(V){1,0,0};V a=cr(u,m);float l=1/sqrtf(dt(a,a)+1e-12f);a.x*=l;a.y*=l;a.z*=l;V b=cr(m,a);unsigned s=(unsigned)i*2654435761u+17;float A=0,W=0;for(int k=0;k<R;k++){s^=s<<13;s^=s>>17;s^=s<<5;float r1=(k+(s&65535)/65536.f)/R;float r2=fmodf(k*.61803398875f+((s>>16)&65535)/65536.f*.15f,1.f);float r=sqrtf(r1),t=6.2831853f*r2,x=r*cosf(t),y=r*sinf(t),z=sqrtf(1-r1);V d={a.x*x+b.x*y+m.x*z,a.y*x+b.y*y+m.y*z,a.z*x+b.z*y+m.z*z};float w=1+up*d.y;if(w<.05f)w=.05f;float h=hit(o,d,mx);A+=w*(h>=mx?1:.55f*h/mx);W+=w;}O[i]=A/W;}
 FILE*f=fopen(v[3],"wb");fwrite(O,4,np,f);fclose(f);return 0;}
