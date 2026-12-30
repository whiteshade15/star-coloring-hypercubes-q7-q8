# meme cube que l'auteur, trois versions : relecteur avec u<=4 ; relecteur sans u<=4 ; clauses de l'auteur
import sys; sys.argv=['x','B','1']; [sys.path.insert(0,p) for p in ('../q7','../q8')]
from q7r import *
H=Star(7,7); e=H.e
x,tt=(1,2,3),(3,3,4,3)
fx=lambda H:[H.fix(e(),0)]+[H.fix(e(i),i) for i in range(1,5)]+[H.fix(e(i),6) for i in (5,6,7)]+[H.fix(e(5,6),x[0]),H.fix(e(5,7),x[1]),H.fix(e(6,7),x[2])]+[H.fix(e(5,j),tt[j-1]) for j in range(1,5)]
def t(n,cl):
    s=Cadical195(bootstrap_with=cl);T=time.time();r=s.solve();print(n,'SAT' if r else 'UNSAT',round(time.time()-T,2),s.accum_stats(),flush=True)
H4=Star(7,7,exact=True);atmost4(H4); t('relecteur, u<=4',H4.cl+fx(H4))
import q7 as Q
t('auteur, u<=4',Q.B+[[Q.X(v,c)] for v,c in [(48,1),(80,2),(96,3)]+[(16|1<<j,tt[j]) for j in range(4)]])
t('relecteur, sans u<=4',H.cl+fx(H))
