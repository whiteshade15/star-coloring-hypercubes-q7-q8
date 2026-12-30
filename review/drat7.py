# DRAT pour Q_7 (15 formules A sans decoupage de t', 72 formules B) et B0 de Q_8 ; encodage du relecteur, Kissat + drat-trim
import sys; n=int(sys.argv[1]); sys.argv=['x','B','1']
from q7r import *
import subprocess,os
A=[('A'+''.join(map(str,t)),A0+[G.fix(e(6,j),t[j-1]) for j in range(1,6)]) for t in sorted({a for a,_ in orbA()})]
H=Star(7,7,exact=True);atmost4(H)
B=[('B'+''.join(map(str,x+t)),B0+[G.fix(e(5,6),x[0]),G.fix(e(5,7),x[1]),G.fix(e(6,7),x[2])]+[G.fix(e(5,j),t[j-1]) for j in range(1,5)]) for x,t in casesB()]
def run(j):
    n,F,f=j; F.dimacs(f'dr/{n}.cnf',f); t=time.time()
    k=subprocess.run(['kissat','-q','-n',f'dr/{n}.cnf',f'dr/{n}.drat'],capture_output=True).returncode; t1=time.time()
    v='s VERIFIED' in subprocess.run(['drat-trim',f'dr/{n}.cnf',f'dr/{n}.drat','-t','6000'],capture_output=True,text=True).stdout
    print(n,'kissat',k,'verifie',v,'taille',os.path.getsize(f'dr/{n}.drat'),round(t1-t),round(time.time()-t1),flush=True); os.remove(f'dr/{n}.drat'); return k==20 and v
if __name__=='__main__':
    os.makedirs('dr',exist_ok=True)
    Q=Star(8,7,exact=True);Q.caseB();q=Q.e
    J=[(n,H,f) for n,f in B]+[('Q8B0',Q,[Q.fix(q(),0)]+[Q.fix(q(i),i) for i in range(1,5)]+[Q.fix(q(i),6) for i in (5,6,7,8)])]+[(n,G,f) for n,f in A]
    with Pool(n) as p: R=p.map(run,J,chunksize=1)
    print('verifiees',sum(R),'/',len(R))
