# Q_7, 7 couleurs : decoupage du relecteur. Cas A : paires (t,t') a symetrie pres (S4 sur 2..5, echange 6<->7). Cas B : tuples a e_5.
import sys,itertools,time,json
from multiprocessing import Pool
from p4enc import *
from pysat.solvers import Cadical195
G=Star(7,7,exact=True); e=G.e
def atmost4(G):
    """u(v)<=4 : au moins 3 directions non uniques. R(v,i) => un autre voisin de v a la couleur de v+e_i."""
    for v in G.V:
        R=[]
        for i,w in enumerate(G.nb[v]):
            r=G.new();R.append(r);G.cl.append([-r]+[G.S[frozenset((w,z))] for z in G.nb[v] if z!=w])
        G.cl+=[list(q) for q in itertools.combinations(R,5)]
T=[t for t in itertools.product((2,3,4,5),repeat=5) if all(t[j-1]!=j for j in range(1,6))]
def orbA():
    seen=set();out=[]
    ps=[dict(zip((1,2,3,4,5),(1,)+p)) for p in itertools.permutations((2,3,4,5))]
    act=lambda p,t:tuple(p[t[{b:a for a,b in p.items()}[j]-1]] for j in range(1,6))   # couleur en direction p(j) = p(t_j)
    tab={t:[act(p,t) for p in ps] for t in T}
    n=0
    for a in T:
        for b in T:
            if (a,b) in seen: continue
            o={x for x,y in ((z,0) for z in zip(tab[a],tab[b]))}; o|={(y,x) for x,y in o}
            n+=len(o); seen|=o; out.append((a,b))
    assert n==len(T)**2; return out
def casesB():
    out=[]
    for x in ((1,2,3),(1,2,5)):
        al=[c for c in range(1,6) if c not in x[:2]]
        out+=[(x,t) for t in itertools.product(al,repeat=4) if all(t[j-1]!=j for j in range(1,5))]
    return out
A0=[G.fix(e(),0)]+[G.fix(e(i),i) for i in range(1,6)]+[G.fix(e(6),6),G.fix(e(7),6),G.fix(e(6,7),1)]
B0=[G.fix(e(),0)]+[G.fix(e(i),i) for i in range(1,5)]+[G.fix(e(i),6) for i in (5,6,7)]
def fA(job):
    a,bs=job; s=Cadical195(bootstrap_with=G.cl+A0+[G.fix(e(6,j),a[j-1]) for j in range(1,6)]); t=time.time(); R=[]
    for b in bs: R.append(s.solve(assumptions=[G.X[e(7,j),b[j-1]] for j in range(1,6)]))
    print('A',a,'premier',bs[0],len(bs),'paires UNSAT',R.count(False),'SAT',R.count(True),round(time.time()-t,1),flush=True); return len(R),R.count(True)
def fB(job):
    x,tt=job; s=Cadical195(bootstrap_with=G.cl+B0+[G.fix(e(5,6),x[0]),G.fix(e(5,7),x[1]),G.fix(e(6,7),x[2])]+[G.fix(e(5,j),tt[j-1]) for j in range(1,5)])
    t=time.time();r=s.solve();print('B',x,tt,'SAT' if r else 'UNSAT',round(time.time()-t,1),flush=True);return 1,int(r)
if __name__=='__main__':
    m,n=sys.argv[1],int(sys.argv[2])
    if m=='A':
        O=orbA(); g={}
        for a,b in O: g.setdefault(a,[]).append(b)
        J=[(a,b[i:i+40]) for a,b in g.items() for i in range(0,len(b),40)]; f=fA
        print(len(T),'tuples',len(O),'orbites de paires',len(g),'valeurs de t',len(J),'blocs',flush=True)
    else: atmost4(G); J=casesB(); f=fB; print(len(J),'formules',flush=True)
    with Pool(n) as p: R=list(p.imap_unordered(f,J))
    print('TOTAL',m,'resolues',sum(r[0] for r in R),'SAT',sum(r[1] for r in R),flush=True)
