# Controle des contraintes du cas B : satisfaisables ? et fideles (accord avec u(v) calcule directement) ?
import time
from pysat.solvers import Cadical195
from p4enc import *
def P(v,col,G): return [sum(col[z]==col[w] for z in G.nb[v])==1 for w in G.nb[v]]
def direct(G,col): # definition directe du cas B
    p={v:P(v,col,G) for v in G.V}
    return brute_check(G.d,col) and all(sum(p[v])==G.d//2 for v in G.V) and all(p[v][i]!=p[w][i] for v in G.V for i,w in enumerate(G.nb[v]))
for d,k in ((2,3),(4,5),(4,6),(4,7),(6,6),(6,7),(6,8),(6,9)):
    G=Star(d,k,exact=True);G.caseB();s=Cadical195(bootstrap_with=G.cl+[G.fix(G.e(),0)]);t=time.time()
    r=s.solve_limited(expect_interrupt=False) if False else s.solve()
    print(f"cas B, Q_{d}, {k} couleurs:",'SAT' if r else 'UNSAT',round(time.time()-t,1),'definition directe',direct(G,G.decode(s.get_model())) if r else None,flush=True)
    if d<=4:
        g=Cadical195(bootstrap_with=Star(d,k).cl); G0=Star(d,k); n=m=0
        for _ in range(400):      # colorations etoilees variees : accord contraintes / definition
            if not g.solve(): break
            col=G0.decode(g.get_model()); g.add_clause([-G0.X[v,col[v]] for v in G.V]); n+=1
            a=s.solve(assumptions=[G.X[v,col[v]] for v in G.V]) if col[G.e()]==0 else None
            if a is not None: m+=1; assert a==direct(G,col)
        print('   accord sur',m,'colorations etoilees',flush=True)
