# Q_7 par la recherche en profondeur maison (dfs.cpp), sans solveur SAT ni clause u<=4 ; cas A : 15 orbites de t puis t' au complet laisses au programme
import sys,subprocess,itertools,time
from multiprocessing import Pool
sys.argv=['x']+sys.argv[1:]
b=lambda *I:sum(1<<(i-1) for i in I)
def run(j):
    n,f=j;t=time.time()
    try: r=subprocess.run(['./dfs','7','7'],input=' '.join(f'{v} {c}' for v,c in f),capture_output=True,text=True,timeout=900).stdout.strip()
    except subprocess.TimeoutExpired: r='LIMITE 900 s'
    print(n,r,round(time.time()-t,1),flush=True); return r.split()[0]
A=[(0,0)]+[(b(i),i) for i in range(1,6)]+[(b(6),6),(b(7),6),(b(6,7),1)]
B=[(0,0)]+[(b(i),i) for i in range(1,5)]+[(b(i),6) for i in (5,6,7)]
if __name__=='__main__':
    from q7r import casesB,orbA
    J=[(('B',x,t),B+[(b(5,6),x[0]),(b(5,7),x[1]),(b(6,7),x[2])]+[(b(5,j),t[j-1]) for j in range(1,5)]) for x,t in casesB()]
    J+=[(('A',t),A+[(b(6,j),t[j-1]) for j in range(1,6)]) for t in sorted({a for a,_ in orbA()})]
    if len(sys.argv)>2: J=J[::int(sys.argv[2])]
    with Pool(int(sys.argv[1])) as p: R=list(p.imap_unordered(run,J))
    print({r:R.count(r) for r in set(R)})
