import sys,time
from star import *
from pysat.card import CardEnc,EncType
def build(d,case,m=None,S=None,k=None):
    k=k or d//2+3; m=m or d; S=S or [1<<i for i in range(d)]
    nv,cl=cnf(m,S,k); N=1<<m
    U={}; n=N*k
    for v in range(N):
        for s in S:n+=1;U[v,s]=n
    if case=='A': # vertex 0: d/2+1 unique, others same colour k-1
        cols=list(range(1,d//2+2))+[k-1]*(d//2-1)
    elif case[0]=='B': # all out-degree exactly d/2 ; repeated part: a of colour k-2, rest k-1
        a=int(case[1:]); cols=list(range(1,d//2+1))+[k-2]*a+[k-1]*(d//2-a)
        for v in range(N):
            for s in S:
                if v<v^s: cl.append([-U[v,s],-U[v^s,s]])
        for v in range(N):
            for comb in itertools.combinations(S,d//2+1): cl.append([-U[v,s] for s in comb]); cl.append([U[v,s] for s in comb])
    for s,c in zip(S,cols): cl.append([v0:=1+s*k+c])
    return nv,cl
if __name__=="__main__":
    d=int(sys.argv[1]);case=sys.argv[2]
    nv,cl=build(d,case)
    s=Cadical195(bootstrap_with=cl);t=time.time();r=s.solve();print(d,case,'SAT' if r else 'UNSAT',round(time.time()-t,1),flush=True)
