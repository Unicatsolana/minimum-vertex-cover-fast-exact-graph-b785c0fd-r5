# SPDX-License-Identifier: MIT
# Exact minimum vertex cover, batches of graphs N<=40. Bipartite:
# Koenig (cover=maximum matching). Else N-alpha(G), alpha by Tomita
# branch-and-bound over bitmasks, greedy clique-cover bound, after a
# leaf/isolated kernel and component split. See README.md.
import os
BIT=[1<<i for i in range(40)];BL=int.bit_length;BC=int.bit_count
def alpha(adj,n,degs):
 full=(1<<n)-1;nc=[full&~(adj[v]|BIT[v]) for v in range(n)];best=0
 def rec(alive,cur,adj=adj,nc=nc,BIT=BIT,BL=BL):
  nonlocal best
  while alive:
   verts=[];va=verts.append;rest=alive;color=0;limit=best-cur
   while rest and color<limit:
    color+=1;cand=rest
    while cand:
     v=BL(cand)-1;rest-=BIT[v];cand&=adj[v]
   while rest:
    color+=1;cand=rest
    while cand:
     v=BL(cand)-1;va(v|color<<6);rest-=BIT[v];cand&=adj[v]
   if color<=limit:return
   avail=alive
   for x in verts[::-1]:
    if cur+(x>>6)<=best:return
    v=x&63;rec(avail&nc[v],cur+1);avail-=BIT[v]
   return
  if cur>best:best=cur
 def run(comp):
  nonlocal best
  alive=comp;cur=0
  while alive:
   v=BL(alive)-1;cur+=1;alive&=nc[v]
  best=cur
  if comp==full:
   alive=comp;cur=0
   while alive:
    b=alive&-alive;cur+=1;alive&=nc[BL(b)-1]
   if cur>best:best=cur
  rec(comp,0);return best
 def split(mask):
  total=0;alive=mask
  while alive:
   lsb=alive&-alive;comp=lsb;frontier=lsb
   while frontier:
    nb=0;f=frontier
    while f:
     b=f&-f;nb|=adj[BL(b)-1];f-=b
    frontier=nb&alive&~comp;comp|=frontier
   alive^=comp;total+=run(comp)
  return total
 if min(degs)<=1:
  deg=degs[:];kalive=full;kadd=0
  stack=[v for v in range(n) if deg[v]<=1]
  while stack:
   v=stack.pop()
   if not kalive>>v&1 or deg[v]>1:continue
   kadd+=1;rem=(adj[v]|BIT[v])&kalive;kalive&=nc[v]
   while rem:
    b=rem&-rem;u=BL(b)-1;rem-=b;nb=adj[u]&kalive
    while nb:
     b2=nb&-nb;w=BL(b2)-1;nb-=b2;deg[w]-=1
     if deg[w]<=1:stack.append(w)
  if kalive!=full:return kadd+(split(kalive) if kalive else 0)
 if n<28 or sum(degs)>10*n:return run(full)
 return split(full)
def bipartite(adj,n,degs):
 full=(1<<n)-1;seen=0;left=0
 while seen!=full:
  rest=full&~seen;frontier=rest&-rest;seen|=frontier;side=0
  while frontier:
   if side==0:left|=frontier
   nb=0;f=frontier
   while f:
    b=f&-f;v=BL(b)-1;f-=b
    if adj[v]&frontier:return None
    nb|=adj[v]
   frontier=nb&~seen;seen|=frontier;side^=1
 match=[-1]*n
 lefts=sorted((v for v in range(n) if left>>v&1),key=degs.__getitem__)
 free=[];size=0
 for u in lefts:
  nb=adj[u]
  while nb:
   b=nb&-nb;v=BL(b)-1;nb-=b
   if match[v]<0:match[v]=u;size+=1;break
  else:free.append(u)
 seen=[0]*n;stamp=0
 def augment(u):
  nb=adj[u]
  while nb:
   b=nb&-nb;v=BL(b)-1;nb-=b
   if seen[v]==stamp:continue
   seen[v]=stamp
   if match[v]<0 or augment(match[v]):match[v]=u;return True
  return False
 for u in free:
  stamp+=1
  if augment(u):size+=1
 return size
def triangle(adj,n):
 for u in range(n):
  au=adj[u]&(-2<<u);x=au
  while x:
   b=x&-x;v=BL(b)-1;x-=b
   if adj[v]&au:return True
 return False
def solve_one(n,us,vs):
 adj=[0]*n
 for u,v in zip(us,vs):adj[u]|=BIT[v];adj[v]|=BIT[u]
 degs=list(map(BC,adj))
 if len(us)<=3*n or not triangle(adj,n):
  cover=bipartite(adj,n,degs)
  if cover is not None:return cover
 return n-alpha(adj,n,degs)
def main():
 i=os.environ.get("MAKEFUN_INPUT_DIR","/input")
 o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 name=os.listdir(i)[0]
 nums=list(map(int,open(i+"/"+name,"rb").read().split()))
 answers=[];p=1
 for _ in range(nums[0]):
  n=nums[p];m=nums[p+1];p+=2
  us=nums[p:p+2*m:2];vs=nums[p+1:p+2*m:2];p+=2*m
  answers.append(str(solve_one(n,us,vs)))
 open(o+"/"+name[:-3]+".out","wb").write(("\n".join(answers)+"\n").encode())
if __name__=="__main__":main()
