import sys,random,itertools,time
from pysat.solvers import Cadical195
def cnf(m,S,k,star=True,twist=None):
    """Cay(F2^m,S), k colours. star: U(v,w) or U(w,v)."""
    N=1<<m; X=lambda v,c:1+v*k+c; nv=N*k
    cl=[]
    for v in range(N):
        cl.append([X(v,c) for c in range(k)])
        for a in range(k):
            for b in range(a):cl.append([-X(v,a),-X(v,b)])
    for v in range(N):
        for s in S:
            w=v^s
            if v<w:
                for c in range(k):cl.append([-X(v,c),-X(w,c)])
    U={}
    for v in range(N):
        for s in S: nv+=1;U[v,s]=nv
    for v in range(N):
        for s in S:
            if v<v^s: cl.append([U[v,s],U[v^s,s]])
            for t in S:
                if t!=s:
                    for c in range(k):cl.append([-U[v,s],-X(v^s,c),-X(v^t,c)])
    for i,v in enumerate([0]+[]):cl.append([X(0,0)])
    return nv,cl
def check(m,S,col):
    N=1<<m
    for v in range(N):
        for s in S:
            w=v^s
            if col[v]==col[w]:return False
            if any(t!=s and col[v^t]==col[w] for t in S) and any(t!=s and col[w^t]==col[v] for t in S):
                return False
    return True
def solve(m,S,k,T=60):
    nv,cl=cnf(m,S,k)
    s=Cadical195(bootstrap_with=cl)
    import threading
    r=s.solve()
    if r:
        M=s.get_model(); col=[next(c for c in range(k) if M[v*k+c]>0) for v in range(1<<m)]
        assert check(m,S,col); return col
    return False
if __name__=="__main__":
    d,k,m,seed=map(int,sys.argv[1:5]); random.seed(seed)
    while 1:
        S=[1<<i for i in range(m)]+random.sample([x for x in range(1,1<<m) if x&(x-1)],d-m)
        t=time.time(); r=solve(m,S,k); print(d,k,m,sorted(S),'SAT '+str(r) if r else 'UNSAT',round(time.time()-t,1),flush=True)
        if r:break
