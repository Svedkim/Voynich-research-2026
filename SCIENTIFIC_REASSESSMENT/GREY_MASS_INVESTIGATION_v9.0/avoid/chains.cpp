// Compile with g++ -O3 -std=c++17 chains.cpp -o chains. Input via replay.py.
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
using key=__uint128_t;
struct hash128 {size_t operator()(key x)const{return (uint64_t)x ^ (uint64_t)(x>>64);}};
const int N=40000;
int token[N],linkto[N],endpos[N],freq[N],rowid[N],page[N],sheet[N],cat[N],bigr[5][3][N];
struct Block {vector<vector<int>> bins; vector<int> starts;int count=0;};
int n=0,rows=0;
vector<int> starts;
struct Tot {int types=0,pairs=0,samepage=0,samesheet=0,other=0,windows=0,retained=0;};
struct Item {int first,count;};
string modes[]={"data","row","page_end","page","class","class_trip","page_start","class_end","class_trip_end"};
int main(int argc,char**argv){
 int D=atoi(argv[1]),mode=atoi(argv[2]),w=(mode==5 || mode==8)?2:1;
 mt19937 rng(593414+mode);
 map<int,int> pairs;
 int p,s,g,l;
 while(cin>>p>>s>>g>>l){
   int e=n+l; starts.push_back(n);
   while(n<e){
     cin>>token[n]; endpos[n]=e; rowid[n]=rows;page[n]=p;sheet[n]=s;cat[n]=g;n++;
   }
   rows++;
 }
 for(int i=0;i<n;i++)if(i+1<endpos[i])pairs[token[i]*8192+token[i+1]]++;
 for(int i=0;i<n;i++)if(i+1<endpos[i])freq[i]=pairs[token[i]*8192+token[i+1]];
 map<int,Block> blocks;
 map<pair<int,ll>,vector<int>> bins;
 for(int i:starts){
   int j=(mode==1?rowid[i]:mode==4||mode==5||mode==7||mode==8?cat[i]:page[i]);
   int e=endpos[i]-w;
   if(i>=e) continue;
   auto& b=blocks[j]; b.starts.push_back(i); b.count+=e-i;
   for(int k=i;k<e;k++){
     linkto[k]=k+1<e?k+1:-1;
     if(linkto[k]<0)continue;
     ll a=token[k+1];
     if(w==2)a=a*8192+token[k+2];
     if(mode==2||mode==7||mode==8)a=32*a+(e-k);
     if(mode==6)a=32*a+(k-i);
     bins[{j,a}].push_back(k);
   }
 }
 if(mode)for(auto& x:bins)if(x.second.size()>1)blocks[x.first.first].bins.push_back(x.second);
 unordered_map<key,Item,hash128> h[5][3];
 unordered_set<key,hash128> observed[5][3];
 int prev[N]={};
 cout<<"mode,draw,group,size,windows,types,pairs,same_page,same_sheet_other_page,cross_sheet,observed_types_retained,changed_continuations,changed_length_lines,proposals\n";
 for(int d=0;d<=D;d++){
   Tot totals[5][3];int changed[5]={},lenchange[5]={},proposals=0;
   if(d)for(auto& it:blocks){
      auto& b=it.second;
      if(b.bins.empty()) continue;
      // Each fresh uniform proposal independently permutes continuation labels.
      // Retain only decompositions in which every edge belongs to an open row.
      for(;;){
        proposals++;
        for(auto& v:b.bins){
          int r=v.size();
          for(int t=r-1;t>0;t--){
            int k=uniform_int_distribution<int>(0,t)(rng);
            swap(linkto[v[t]],linkto[v[k]]);
          }
        }
        if(mode==2||mode==6||mode==7||mode==8)break;
        int u=0;
        for(int i:b.starts)for(int j=i;j>=0;j=linkto[j])u++;
        if(u==b.count)break;
      }
   }
   int seen=0;
   for(int i:starts){
     if(i+w>=endpos[i]) continue;
     int m=0;int g=cat[i];
     for(int j=i;j>=0;j=linkto[j]){
       prev[m++]=j;
       if(linkto[j]>=0){
         int k=linkto[j];
         for(int z=0;z<w;z++)assert(token[j+1+z]==token[k+z]);
         if(token[j+1+w]!=token[k+w]){changed[0]++;changed[g]++;}
       }
     }
     seen+=m;
     if(i+m+w!=endpos[i]){
       assert(mode==3||mode==4||mode==5||mode==6);
       lenchange[g]++;lenchange[0]++;
     }
     for(int z=0;z<3;z++){
       int nw=max(0,m+w-2-z);
       totals[0][z].windows+=nw;totals[g][z].windows+=nw;
     }
     // Only a repeated bigram can start a repeated longer string.
     for(int t=0;t<m;t++){
       int j=prev[t];
       if(freq[j]<2)continue;
       key a=token[j];a=a*8192+token[j+1];
       for(int z=0;z<3&&t+2+z<m+w;z++){
         int next=prev[t+2+z-w];
         if(w==1&&freq[next]<2)break;
         a=a*8192+token[next+w];
         for(int gg:{0,g}){
           auto& b=totals[gg][z];auto& x=h[gg][z][a];
           if(x.count){
             if(x.count==1){b.types++;if(d==0)observed[gg][z].insert(a);if(observed[gg][z].count(a))b.retained++;}
             b.pairs+=x.count;
             if(mode<=3||mode==6){
               for(int q=x.first;q>=0;q=bigr[gg][z][q]){
                 if(page[q]==page[i])b.samepage++;
                 else if(sheet[q]==sheet[i])b.samesheet++;
                 else b.other++;
               }
             }
           }
           x.count++;
           // Global and subgroup lists require separate next pointers.
           if(mode<=3||mode==6){
             bigr[gg][z][j]=x.count>1?x.first:-1;
           }
           x.first=j;
         }
       }
     }
   }
   int expected=0;for(auto& b:blocks)expected+=b.second.count;assert(seen==expected);
   for(int g=0;g<5;g++)for(int z=0;z<3;z++){
     auto b=totals[g][z];h[g][z].clear();
     if(mode<=3||mode==6)assert(b.pairs==b.samepage+b.samesheet+b.other);
     cout<<modes[mode]<<','<<d<<','<<g<<','<<z+3<<','<<b.windows<<','<<b.types<<','<<b.pairs<<',';
     if(mode<=3||mode==6)cout<<b.samepage<<','<<b.samesheet<<','<<b.other;
     else cout<<",,";
     cout<<','<<b.retained<<','<<changed[g]<<','<<lenchange[g]<<','<<proposals<<'\n';
   }
 }
}
