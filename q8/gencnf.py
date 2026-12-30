# writes the 25 CNF files (24 cubes of case A, case B0) used for chi_s(Q_8) >= 8
import sys
from cubA import *
def w(name,nv,cl):
    open(name,'w').write(f"p cnf {nv} {len(cl)}\n"+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
for i,t in enumerate(orb()): w(f"drat/A{i:02d}.cnf",nv,cl+[[X(32^(1<<j),t[j])] for j in range(5)])
w("drat/B0.cnf",*build(8,'B0'))
