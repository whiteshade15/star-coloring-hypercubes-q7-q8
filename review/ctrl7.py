import sys; sys.argv=['x','B','1']
from q7r import *
import random
random.seed(3)
def u(G,col,v): return sum(sum(col[z]==col[w] for z in G.nb[v])==1 for w in G.nb[v])
# a) 8 couleurs + "u<=4 partout" : satisfaisable ? verifie directement
for d,k in ((7,8),(7,9),(7,10)):
    H=Star(d,k,exact=True); atmost4(H); s=Cadical195(bootstrap_with=H.cl+[H.fix(H.e(),0)]); t=time.time()
    import threading
    r=s.solve() if k>8 else None
    if k==8:
        # clauses testees sur des solutions : prolongement de Kirtisoglu et variantes
        sg=lambda x:(x[1]^x[2],x[0]^x[2])
        def K(v):
            p=sum(v[:6])%2;a=sg(v[3:6] if p else v[:3]);b=sg(v[6:]);return 4*p+2*(a[0]^b[0])+(a[1]^b[1])
        cnt={}
        g=Cadical195(bootstrap_with=Star(d,k).cl); 
        for it in range(60):
            pi=random.sample(range(9),9);aa=[random.randint(0,1) for _ in range(9)]
            col={v:K(tuple((v+(0,0))[pi[i]]^aa[i] for i in range(9))) for v in H.V}
            # recoloration partielle au hasard : on libere 25 sommets et on laisse le solveur choisir
            L=set(random.sample(H.V,25)); g.set_phases([random.choice((1,-1))*x for x in range(1,H.d and 128*k+1)])
            assert g.solve(assumptions=[H.X[v,col[v]] for v in H.V if v not in L]); M=set(x for x in g.get_model() if x>0)
            col={v:next(c for c in range(k) if H.X[v,c] in M) for v in H.V}; assert brute_check(d,col)
            ok=max(u(H,col,v) for v in H.V)<=4
            assert Cadical195(bootstrap_with=H.cl).solve(assumptions=[H.X[v,col[v]] for v in H.V])==ok; cnt[ok]=cnt.get(ok,0)+1
        print('Q_7, 8 couleurs : clauses u<=4 = definition directe sur 60 colorations',cnt,flush=True)
    else:
        col=H.decode(s.get_model()) if r else None
        print(f'Q_{d}, {k} couleurs, u<=4 partout :',r,round(time.time()-t,1),'max u',max(u(H,col,v) for v in H.V) if r else None,brute_check(d,col) if r else None,flush=True)
