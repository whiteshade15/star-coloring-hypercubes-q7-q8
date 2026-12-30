import re
from q7 import *
done={tuple(map(int,re.findall(r'\d',l.split(']')[0]))) for l in open('q7A.txt') if 'UNSAT' in l}
def job(a):
    base,u=a; s=Cadical195(bootstrap_with=A+[[X(v,c)] for v,c in base]);T=time.time();mx=0;sat=0
    for t in u:
        T1=time.time()
        r=s.solve(assumptions=[X(64|1<<j,t[j]) for j in range(5)])
        mx=max(mx,time.time()-T1)
        if r:
            M=s.get_model();print('COL',[next(c for c in range(7) if M[v*7+c]>0) for v in range(128)],flush=True);sat+=1;break
    print([c for _,c in base],u[0],len(u),'SAT' if sat else 'UNSAT',round(time.time()-T,1),'max',round(mx,1),flush=True);return sat
if __name__=="__main__":
    U=[t for t in itertools.product((2,3,4,5),repeat=5) if all(t[j]!=j+1 for j in range(5))]
    J=[(b,U) for _,b in orbA() if tuple(c for _,c in b) not in done]
    J=[(b,[t for t in U if t[:1]==(z,)]) for b,_ in J for z in (2,3,4,5)]
    print(len(U),len(J),flush=True)
    with Pool(3) as p:print('sat',sum(p.imap_unordered(job,J)),'fini')
