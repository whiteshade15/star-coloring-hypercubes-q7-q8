import sys,time,random,collections
from pysat.solvers import Cadical195
from p4enc import *
[sys.path.insert(0,p) for p in ('../q7','../q8')]
import star as auth, case as authcase   # lecture seule : clauses de l'auteur, pour le test de la solution plantee
random.seed(7)
def solve(G,extra=[]):
    s=Cadical195(bootstrap_with=G.cl+extra);t=time.time();r=s.solve();return r,(s.get_model() if r else None),round(time.time()-t,1)
# 1. la methode trouve des solutions, verifiees chemin par chemin
for d,k in ((3,4),(4,5),(5,6),(6,6)):
    G=Star(d,k);r,M,t=solve(G,[G.fix(G.e(),0)]); print(f"Q_{d}, {k} couleurs:",'SAT' if r else 'UNSAT',t,'verif directe',brute_check(d,G.decode(M)) if r else None,flush=True)
def Ksol(d):
    sg=lambda x:(x[1]^x[2],x[0]^x[2])
    f=lambda v:(lambda x,y,w,p:4*p+(lambda a,b:2*(a[0]^b[0])+(a[1]^b[1]))(sg(y if p else x),sg(w)))(v[:3],v[3:6],v[6:],(sum(v[:6]))%2)
    return {v:f(v+(0,)*(9-d)) for v in itertools.product((0,1),repeat=d)}
from threading import Timer
h=Ksol(8)
for m in (6,5):   # Q_8 en 8 couleurs, avec le sous-cube des m premieres coordonnees fixe (2^m sommets sur 256)
    G=Star(8,8); s=Cadical195(bootstrap_with=G.cl+[G.fix(v,h[v]) for v in G.V if not any(v[m:])])
    t=time.time(); r=s.solve() if m>=5 else None
    print(f"Q_8, 8 couleurs, {2**m} sommets fixes:",'non lance' if r is None else ('SAT' if r else 'UNSAT'),round(time.time()-t,1),'verif directe',brute_check(8,G.decode(s.get_model())) if r else None,flush=True)
for d,k in ((3,3),(4,4),(5,5),(6,5)):
    G=Star(d,k);r,M,t=solve(G,[G.fix(G.e(),0)]); print(f"Q_{d}, {k} couleurs (borne inf connue):",'SAT' if r else 'UNSAT',t,flush=True)
# 2. contraintes du cas B satisfaisables sur Q_6, 6 couleurs
G=Star(6,6,exact=True);G.caseB();nb=[1,2,3,5,5,5]
r,M,t=solve(G,[G.fix(G.e(),0)]+[G.fix(G.e(i+1),nb[i]) for i in range(6)])
print('Q_6, 6 couleurs, contraintes B0:','SAT' if r else 'UNSAT',t,'verif directe',brute_check(6,G.decode(M)) if r else None,flush=True)
# 3. solution de Kirtisoglu plantee
sg=lambda x:(x[1]^x[2],x[0]^x[2]); ad=lambda a,b:(a[0]^b[0],a[1]^b[1])
def K(v):
    x,y,w=v[:3],v[3:6],v[6:]; p=(sum(x)+sum(y))%2; return (p,)+ad(sg(y if p else x),sg(w))
V9=list(itertools.product((0,1),repeat=9)); ck={v:4*K(v)[0]+2*K(v)[1]+K(v)[2] for v in V9}
print('Q_9, 8 couleurs, coloration explicite: couleurs',len(set(ck.values())),'verif directe',brute_check(9,ck),flush=True)
G=Star(8,8,exact=True); s=Cadical195(bootstrap_with=G.cl)
nva,cla=auth.cnf(8,[1<<i for i in range(8)],8); cla=[c for c in cla if c!=[1]]; sa=Cadical195(bootstrap_with=cla)
ok=oka=0
for _ in range(20):
    pi=random.sample(range(9),9);a=[random.randint(0,1) for _ in range(9)];q=random.sample(range(8),8)
    col={v:q[ck[tuple((v+(0,))[pi[i]]^a[i] for i in range(9))]] for v in G.V}; assert brute_check(8,col)
    ok+=s.solve(assumptions=[G.X[v,col[v]] for v in G.V])
    oka+=sa.solve(assumptions=[1+sum(b<<i for i,b in enumerate(v))*8+col[v] for v in G.V])
    # une perturbation non etoilee doit etre refusee par les deux
    v=random.choice(G.V);bad=dict(col);bad[v]=(col[v]+1+random.randrange(7))%8
    b=brute_check(8,bad)
    assert s.solve(assumptions=[G.X[u,bad[u]] for u in G.V])==b==sa.solve(assumptions=[1+sum(b_<<i for i,b_ in enumerate(u))*8+bad[u] for u in G.V])
print('plantees acceptees: relecteur',ok,'/20, auteur',oka,'/20 ; perturbations: accord des deux encodages avec la verif directe',flush=True)
# 4. equivalence des encodages sur colorations aleatoires de Q_4 (toutes tailles de violation)
G=Star(4,5,exact=True); s=Cadical195(bootstrap_with=G.cl); nva,cla=auth.cnf(4,[1,2,4,8],5); sa=Cadical195(bootstrap_with=[c for c in cla if c!=[1]])
r,M,t=solve(Star(4,5),[]); base=G.decode(M); cnt=collections.Counter()
for _ in range(3000):
    col=dict(base)
    for v in random.sample(G.V,random.randint(0,3)): col[v]=random.randrange(5)
    b=brute_check(4,col); cnt[b]+=1
    assert b==s.solve(assumptions=[G.X[v,col[v]] for v in G.V])==sa.solve(assumptions=[1+sum(x<<i for i,x in enumerate(v))*5+col[v] for v in G.V])
print('Q_4: 3000 colorations, accord',dict(cnt),flush=True)
