# Variantes sans les reductions de la preuve
import sys,time
from pysat.solvers import Cadical195
from p4enc import *
mode=sys.argv[1]
G=Star(8,7,exact='B' in mode); e=G.e
if 'B' in mode: G.caseB()
nbc={'A':[1,2,3,4,5,6,6,6],'0':[1,2,3,4,6,6,6,6],'2':[1,2,3,4,5,5,6,6]}[mode[0]]
cl=G.cl+[G.fix(e(),0)]+[G.fix(e(i+1),nbc[i]) for i in range(8)]
s=Cadical195(bootstrap_with=cl);t=time.time();r=s.solve();print('boule fixee seule, mode',mode,'SAT' if r else 'UNSAT',round(time.time()-t,1),flush=True)
