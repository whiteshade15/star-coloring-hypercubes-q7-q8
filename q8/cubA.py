# case A cubes: colours of w6+e_j (j=1..5)
import sys,time,itertools
from case import *
from multiprocessing import Pool
def X(v,c): return 1+v*7+c
nv,cl=build(8,'A'); cl+=[[X(96,1)],[X(160,2)],[X(192,3)]]
def orb():
    seen=set();out=[]
    for t in itertools.product((3,4,5),repeat=5):
        if any(t[j-1]==j for j in(3,4,5)):continue
        if t in seen:continue
        im=set()
        for a in(0,1):
            for b in(0,1):
                p=[1,2,3,4,5]
                if a:p[0],p[1]=2,1
                if b:p[3],p[4]=5,4
                q=[0]*5
                for j in range(5): q[p[j]-1]=p[t[j]-1]
                im.add(tuple(q))
        seen|=im; out.append(t)
    return out
def run(t):
    s=Cadical195(bootstrap_with=cl+[[X(32^(1<<j),t[j])] for j in range(5)]); T=time.time(); r=s.solve()
    print(t,'SAT' if r else 'UNSAT',round(time.time()-T,1),flush=True); return r
if __name__=="__main__":
    o=orb();print(len(o),flush=True)
    with Pool(4) as p:print(sum(map(bool,p.imap_unordered(run,o))),'SAT; fini')
