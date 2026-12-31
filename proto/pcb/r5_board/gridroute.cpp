// Two-layer grid router with negotiated congestion (PathFinder). Reads the job written by gridroute.py, writes paths.
// Every net carries its own exact masks (track centre allowed, via centre allowed), so obstacles may have any shape.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstdint>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;
typedef vector<uint8_t> Mask;
struct Net { int id, nc; float h; Mask t[2], v; vector<vector<int>> comp; vector<vector<int>> paths; vector<int> st, sv; };
int W, H, NN, ITER; float RES, CLR, VR;
vector<uint16_t> occT, occV; vector<float> hisT, hisV;
static vector<pair<int,int>> disc(float r){ vector<pair<int,int>> o; int k=(int)ceil(r/RES); for(int y=-k;y<=k;y++)for(int x=-k;x<=k;x++) if(hypot(x,y)*RES<r-1e-4) o.push_back({x,y}); return o; }
int main(int c,char**a){
  FILE*f=fopen(a[1],"rb"); auto ri=[&]{int32_t x; if(fread(&x,4,1,f)!=1) exit(9); return x;}; auto rf=[&]{float x; if(fread(&x,4,1,f)!=1) exit(9); return x;};
  W=ri();H=ri();NN=ri();ITER=ri();RES=rf();CLR=rf();VR=rf(); int A=W*H; vector<Net> n(NN);
  for(auto&e:n){ e.id=ri(); e.h=rf(); for(int l=0;l<2;l++){e.t[l].resize(A); if(fread(e.t[l].data(),1,A,f)!=(size_t)A) exit(9);} e.v.resize(A); if(fread(e.v.data(),1,A,f)!=(size_t)A) exit(9);
    int k=ri(); e.comp.resize(k); for(auto&q:e.comp){ q.resize(ri()); for(int&i:q) i=ri(); } }
  fclose(f);
  occT.assign(2*A,0); occV.assign(A,0); hisT.assign(2*A,0); hisV.assign(A,0);
  float hs[2]={0.1f,0.15f};                                       // other nets are taken as tracks of this half width when stamping
  vector<float> g(2*A); vector<int> from(2*A), seen(2*A,0); int tick=0; vector<int> tag(2*A,0), tagv(A,0); int tk=0;
  float pres=0.6f; int best=1<<30; vector<vector<vector<int>>> keep; 
  auto route=[&](Net&e)->int{
    int fail=0; e.paths.clear(); vector<char> done(e.comp.size(),0); vector<int> tree=e.comp[0]; done[0]=1;
    for(size_t left=e.comp.size()-1; left>0; left--){
      tick++; priority_queue<pair<float,int>,vector<pair<float,int>>,greater<pair<float,int>>> q;
      static vector<int> goal; goal.assign(2*A,-1); int bx0=W,bx1=0,by0=H,by1=0; for(size_t k=0;k<e.comp.size();k++) if(!done[k]) for(int i:e.comp[k]){ goal[i]=k; int x=i%A%W,y=i%A/W; bx0=min(bx0,x);bx1=max(bx1,x);by0=min(by0,y);by1=max(by1,y);}
      auto est=[&](int i){ int x=i%A%W,y=i%A/W; float dx=max(0,max(bx0-x,x-bx1)),dy=max(0,max(by0-y,y-by1)); return max(dx,dy)+0.4142f*min(dx,dy); };
      for(int i:tree){ g[i]=0; seen[i]=tick; from[i]=-1; q.push({est(i),i}); }
      int hit=-1; static vector<int> closed; if(closed.empty()) closed.assign(2*A,0);
      while(!q.empty()){ int i=q.top().second; q.pop(); if(closed[i]==tick) continue; float d=g[i]; closed[i]=tick; if(goal[i]>=0){hit=i;break;}
        int l=i/A, p=i%A, x=p%W, y=p/W;
        for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){ if(!dx&&!dy) continue; int X=x+dx,Y=y+dy; if(X<0||Y<0||X>=W||Y>=H) continue; int j=l*A+Y*W+X; if(closed[j]==tick||e.t[l][Y*W+X]) continue;
          float turn=0; if(from[i]>=0 && from[i]/A==l){ int fp=from[i]%A; int ox=x-fp%W, oy=y-fp/W; if(ox!=dx||oy!=dy) turn=(ox*dx+oy*dy<=0)?3.f:0.35f; }
          float w=((dx&&dy)?1.4142f:1.f)*(1+hisT[j]+(occT[j]?occT[j]*pres*8:0))+turn; float nd=d+w; if(seen[j]!=tick||nd<g[j]){ g[j]=nd; seen[j]=tick; from[j]=i; q.push({nd+est(j),j}); } }
        int j=(1-l)*A+p; if(!e.v[p]&&closed[j]!=tick&&!e.t[1-l][p]){ float nd=d+14*(1+hisV[p])+occV[p]*pres*60; if(seen[j]!=tick||nd<g[j]){ g[j]=nd; seen[j]=tick; from[j]=i; q.push({nd+est(j),j}); } } }
      if(hit<0){ fail++; break; }
      int k=goal[hit]; done[k]=1; vector<int> path; for(int i=hit;i>=0;i=from[i]) path.push_back(i); e.paths.push_back(path);
      for(int i:path) tree.push_back(i); for(int i:e.comp[k]) tree.push_back(i); }
    return fail; };
  auto stamp=[&](Net&e){ // cells other nets may not use, each counted once
    tk++; e.st.clear(); e.sv.clear(); static vector<pair<int,int>> dtt[2]={disc(hs[0]*0+0),{}}; 
    auto Tt=disc(e.h+CLR+0.1f), Tv=disc(e.h+CLR+VR), Vt=disc(VR+CLR+0.1f), Vv=disc(max(2*VR+CLR,0.80f));
    for(auto&p:e.paths) for(size_t s=0;s<p.size();s++){ int l=p[s]/A,x=p[s]%A%W,y=p[s]%A/W; bool via=s+1<p.size()&&p[s+1]/A!=l;
      auto put=[&](vector<pair<int,int>>&D,int L){ for(auto&o:D){int X=x+o.first,Y=y+o.second; if(X<0||Y<0||X>=W||Y>=H) continue; int j=L*A+Y*W+X; if(tag[j]!=tk){tag[j]=tk;e.st.push_back(j);} } };
      auto putv=[&](vector<pair<int,int>>&D){ for(auto&o:D){int X=x+o.first,Y=y+o.second; if(X<0||Y<0||X>=W||Y>=H) continue; int j=Y*W+X; if(tagv[j]!=tk){tagv[j]=tk;e.sv.push_back(j);} } };
      put(Tt,l); putv(Tv); if(via){ put(Vt,0); put(Vt,1); putv(Vv);} }
    for(int j:e.st) occT[j]++; for(int j:e.sv) occV[j]++; };
  auto unstamp=[&](Net&e){ for(int j:e.st) occT[j]--; for(int j:e.sv) occV[j]--; e.st.clear(); e.sv.clear(); };
  vector<int> ord(NN); for(int i=0;i<NN;i++) ord[i]=i; 
  vector<char> redo(NN,1); vector<int> fl(NN,0);
  for(int it=1;it<=ITER;it++){ int fails=0;
    for(int i:ord){ Net&e=n[i]; if(!redo[i]&&it%8) continue; unstamp(e); fl[i]=route(e); stamp(e); } for(int i:fl) fails+=i;
    int bad=0; vector<int> worst; for(int i:ord){ Net&e=n[i]; int b=0; unstamp(e);
      for(auto&p:e.paths) for(size_t s=0;s<p.size();s++){ if(occT[p[s]]){b++; hisT[p[s]]+=0.5f;} bool via=s+1<p.size()&&p[s+1]/A!=p[s]/A; if(via&&occV[p[s]%A]){b++; hisV[p[s]%A]+=0.7f;} }
      stamp(e); redo[i]=b>0; if(b){bad+=b; worst.push_back(e.id);} }
    if(fails&&it==1) for(int i=0;i<NN;i++) if(fl[i]) printf("net %d not reachable\n",i);
    printf("pass %d: %d nets in conflict, %d cells, %d not reachable\n",it,(int)worst.size(),bad,fails); fflush(stdout);
    if(bad+fails*100000<best){ best=bad+fails*100000; keep.clear(); for(auto&e:n) keep.push_back(e.paths); }
    if(!bad){ if(!fails||it>3) break; } pres=min(pres*1.35f,60.f); }
  // where the best result still conflicts (for the person who has to move something)
  for(auto&e:n) unstamp(e); for(int i=0;i<NN;i++){ n[i].paths=keep[i]; stamp(n[i]); }
  for(int i=0;i<NN;i++){ unstamp(n[i]); int last=-100000; for(auto&p:n[i].paths) for(size_t s=0;s<p.size();s++){ bool via=s+1<p.size()&&p[s+1]/A!=p[s]/A; int c2=p[s]%A;
      if((occT[p[s]]||(via&&occV[c2])) && hypot(c2%W-last%W,c2/W-last/W)>8){ last=c2; printf("conflict net %d layer %d at %.2f %.2f%s\n",i,p[s]/A,(c2%W+0.5)*RES-W*RES/2,(c2/W+0.5)*RES-H*RES/2,via&&occV[c2]?" via":""); } } stamp(n[i]); }
  FILE*o=fopen(a[2],"w"); for(int i=0;i<NN;i++){ for(auto&p:keep[i]){ fprintf(o,"%d",n[i].id); for(int q:p) fprintf(o," %d",q); fprintf(o,"\n"); } } fclose(o); printf("best score %d\n",best); return best?1:0; }
