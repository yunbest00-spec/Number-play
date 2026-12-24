// Offline light baker: BVH path tracer for the school floor. usage: bake dir spp
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
static inline V v3(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v3(a.x*s,a.y*s,a.z*s);}static inline V mv(V a,V b){return v3(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V crs(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V nrm(V a){return mul(a,1.f/sqrtf(dot(a,a)+1e-20f));}
typedef struct{V a,e1,e2,n,c;}Tri;typedef struct{V lo,hi;int l,r,s,n;}Node;
static Tri*T;static int nT;static Node*N;static int nN;
static void*rd(const char*d,const char*f,int*n){char p[512];snprintf(p,512,"%s/%s",d,f);FILE*h=fopen(p,"rb");if(!h){perror(p);exit(1);}fseek(h,0,2);long s=ftell(h);fseek(h,0,0);void*b=malloc(s+4);if(fread(b,1,s,h)!=(size_t)s)exit(1);fclose(h);*n=s/4;return b;}
static int ax;static int cmp(const void*a,const void*b){const Tri*p=a,*q=b;V c=add(p->a,mul(add(p->e1,p->e2),1/3.f)),d=add(q->a,mul(add(q->e1,q->e2),1/3.f));float x=ax==0?c.x-d.x:ax==1?c.y-d.y:c.z-d.z;return x<0?-1:x>0;}
static int build(int s,int n){int id=nN++;V lo=v3(1e9,1e9,1e9),hi=v3(-1e9,-1e9,-1e9);for(int i=s;i<s+n;i++){V q[3]={T[i].a,add(T[i].a,T[i].e1),add(T[i].a,T[i].e2)};for(int k=0;k<3;k++){lo.x=fminf(lo.x,q[k].x);lo.y=fminf(lo.y,q[k].y);lo.z=fminf(lo.z,q[k].z);hi.x=fmaxf(hi.x,q[k].x);hi.y=fmaxf(hi.y,q[k].y);hi.z=fmaxf(hi.z,q[k].z);}}
 N[id].lo=lo;N[id].hi=hi;N[id].s=s;N[id].n=n;if(n<=4)return id;V d=sub(hi,lo);ax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(T+s,n,sizeof(Tri),cmp);int m=n/2;N[id].n=0;int l=build(s,m),r=build(s+m,n-m);N[id].l=l;N[id].r=r;return id;}
static inline int slab(const Node*k,V o,V i,float t){float a=(k->lo.x-o.x)*i.x,b=(k->hi.x-o.x)*i.x,c=(k->lo.y-o.y)*i.y,d=(k->hi.y-o.y)*i.y,e=(k->lo.z-o.z)*i.z,f=(k->hi.z-o.z)*i.z;float n=fmaxf(fmaxf(fminf(a,b),fminf(c,d)),fmaxf(fminf(e,f),0)),x=fminf(fminf(fmaxf(a,b),fmaxf(c,d)),fminf(fmaxf(e,f),t));return n<=x;}
static int hit(V o,V d,float tm,int any,float*th){V i=v3(1/(fabsf(d.x)<1e-8?1e-8:d.x),1/(fabsf(d.y)<1e-8?1e-8:d.y),1/(fabsf(d.z)<1e-8?1e-8:d.z));int st[64],sp=0,best=-1;st[sp++]=0;while(sp){Node*k=&N[st[--sp]];if(!slab(k,o,i,tm))continue;if(k->n){for(int j=k->s;j<k->s+k->n;j++){Tri*t=&T[j];V p=crs(d,t->e2);float de=dot(t->e1,p);if(fabsf(de)<1e-9)continue;float iv=1/de;V s=sub(o,t->a);float u=dot(s,p)*iv;if(u<0||u>1)continue;V q=crs(s,t->e1);float w=dot(d,q)*iv;if(w<0||u+w>1)continue;float x=dot(t->e2,q)*iv;if(x>1e-4f&&x<tm){tm=x;best=j;if(any)return j;}}}else{st[sp++]=k->l;st[sp++]=k->r;}}*th=tm;return best;}
static float*LP;static int nL;static V MD;static const V MC={.66f*3.1f,.88f*3.1f,1.18f*3.1f};
static inline float rf(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return(*s&0xffffff)/16777216.f;}
static V sky(V d){if(d.y<-.02f)return v3(.012f,.014f,.020f);float h=fmaxf(d.y,0);V a=v3(.085f,.105f,.150f),b=v3(.045f,.070f,.130f);float k=sqrtf(h);V c=add(mul(a,1-k),mul(b,k));return mul(c,2.9f);}
static V direct(V p,V n,unsigned*r,float thr){V L=v3(0,0,0);float t;
 V j=nrm(add(MD,v3((rf(r)-.5f)*.035f,(rf(r)-.5f)*.035f,(rf(r)-.5f)*.035f)));float c=dot(n,j);if(c>0&&hit(p,j,200,1,&t)<0)L=add(L,mul(MC,c));
 for(int i=0;i<nL;i++){float*l=LP+i*7;V q=v3(l[0]+(rf(r)-.5f)*.18f,l[1]+(rf(r)-.5f)*.12f,l[2]+(rf(r)-.5f)*.18f),d=sub(q,p);float D=dot(d,d);if(D>400&&l[6]<100)continue;float m=sqrtf(D);d=mul(d,1/m);c=dot(n,d);if(c<=0)continue;float w=l[6]*c/(D+.12f)*.16f;{float q=w/thr;if(q<1){if(rf(r)>q)continue;w=thr;}}if(hit(p,d,m-.12f,1,&t)<0)L=add(L,v3(l[3]*w,l[4]*w,l[5]*w));}
 return L;}
static V cosd(V n,unsigned*r){float a=rf(r)*6.2831853f,z=rf(r),s=sqrtf(z);V u=nrm(fabsf(n.x)>.5f?crs(n,v3(0,1,0)):crs(n,v3(1,0,0))),w=crs(n,u);return nrm(add(add(mul(u,cosf(a)*s),mul(w,sinf(a)*s)),mul(n,sqrtf(1-z))));}
static void gather(V p,V n,int spp,unsigned*r,V*od,V*oi){V D=v3(0,0,0),I=D;int nd=spp/2<8?8:spp/2;for(int s=0;s<nd;s++)D=add(D,direct(p,n,r,.006f));*od=mul(D,1.f/nd);
 for(int s=0;s<spp;s++){V o=p,m=n,tp=v3(1,1,1);for(int b=0;b<4;b++){V d=cosd(m,r);float t;int h=hit(o,d,300,0,&t);if(h<0){I=add(I,mv(tp,sky(d)));break;}Tri*k=&T[h];V hn=k->n;if(dot(hn,d)>0)hn=mul(hn,-1);tp=mv(tp,k->c);o=add(add(o,mul(d,t)),mul(hn,.003f));m=hn;I=add(I,mv(tp,direct(o,m,r,.05f)));if(b>1&&tp.x+tp.y+tp.z<.08f)break;}}
 *oi=mul(I,1.f/spp);}
static float*PT;static int nP;static float*OUT;static int SPP;static int next;static pthread_mutex_t mx=PTHREAD_MUTEX_INITIALIZER;
static void*work(void*a){(void)a;for(;;){pthread_mutex_lock(&mx);int s=next;next+=512;pthread_mutex_unlock(&mx);if(s>=nP)break;int e=s+512<nP?s+512:nP;for(int i=s;i<e;i++){unsigned r=i*2654435761u+12345u;r|=1;for(int k=0;k<4;k++)rf(&r);float*q=PT+i*6;V n=v3(q[3],q[4],q[5]),p=add(v3(q[0],q[1],q[2]),mul(n,.006f)),D,I;gather(p,n,SPP,&r,&D,&I);float*o=OUT+i*6;o[0]=D.x;o[1]=D.y;o[2]=D.z;o[3]=I.x;o[4]=I.y;o[5]=I.z;}
  if((s/512)%400==0){fprintf(stderr,"%d%% ",(int)(100.*s/nP));}}return 0;}
int main(int c,char**a){int n;float*t=rd(a[1],"tris.bin",&n);nT=n/12;T=malloc(sizeof(Tri)*nT);for(int i=0;i<nT;i++){float*q=t+i*12;V p=v3(q[0],q[1],q[2]);T[i].a=p;T[i].e1=sub(v3(q[3],q[4],q[5]),p);T[i].e2=sub(v3(q[6],q[7],q[8]),p);T[i].n=nrm(crs(T[i].e1,T[i].e2));T[i].c=v3(q[9],q[10],q[11]);}
 N=malloc(sizeof(Node)*nT*2+64);build(0,nT);LP=rd(a[1],"lamps.bin",&n);nL=n/7;MD=nrm(v3(-.62f,.52f,-.40f));PT=rd(a[1],a[3],&n);nP=n/6;OUT=malloc(nP*24);SPP=atoi(a[2]);fprintf(stderr,"%d tris %d points\n",nT,nP);
 pthread_t h[8];int k=c>5?atoi(a[5]):2;for(int i=0;i<k;i++)pthread_create(&h[i],0,work,0);for(int i=0;i<k;i++)pthread_join(h[i],0);char p[512];snprintf(p,512,"%s/%s",a[1],a[4]);FILE*f=fopen(p,"wb");fwrite(OUT,24,nP,f);fclose(f);fprintf(stderr,"done\n");return 0;}
