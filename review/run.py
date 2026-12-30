import sys,itertools,time
from multiprocessing import Pool
from pysat.solvers import Cadical195
from p4enc import *
mode=sys.argv[1]
def go(cl):
    s=Cadical195(bootstrap_with=cl);t=time.time();r=s.solve();return r,round(time.time()-t,1),(s.get_model() if r else None)
if mode=='A':
    G=Star(8,7); e=G.e
    base=[G.fix(e(),0)]+[G.fix(e(i),i) for i in range(1,6)]+[G.fix(e(i),6) for i in (6,7,8)]
    base+=[G.fix(e(6,7),1),G.fix(e(6,8),2),G.fix(e(7,8),3)]
    T=[t for t in itertools.product((3,4,5),repeat=5) if all(t[j-1]!=j for j in range(1,6))]
    def f(t):
        r,s,_=go(G.cl+base+[G.fix(e(6,j),t[j-1]) for j in range(1,6)]); print(t,'SAT' if r else 'UNSAT',s,flush=True); return r
    if __name__=='__main__':
        print('variables',G.n,'clauses',len(G.cl),'P4',G.np4,'tuples',len(T),flush=True)
        with Pool(1 if len(sys.argv)<3 else int(sys.argv[2])) as p: R=p.map(f,T,chunksize=1)
        print('UNSAT:',R.count(False),'SAT:',R.count(True))
else:
    G=Star(8,7,exact='B' in mode); e=G.e
    if 'B' in mode: G.caseB()
    base=[G.fix(e(),0)]+[G.fix(e(i),i) for i in range(1,5)]
    base+=[G.fix(e(i),6) for i in (5,6,7,8)] if mode[0]=='0' else [G.fix(e(5),5),G.fix(e(6),5),G.fix(e(7),6),G.fix(e(8),6)]
    r,s,_=go(G.cl+base); print(mode,'SAT' if r else 'UNSAT',s,flush=True)
