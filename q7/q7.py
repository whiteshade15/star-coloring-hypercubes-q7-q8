# Q_7, 7 colours: case A7 (u(0)=5), cubes on w6=e_6 neighbours; case B7 (max u = 4, u(0)=4)
import sys,time,itertools
from star import *
from multiprocessing import Pool
d=7;k=7;S=[1<<i for i in range(7)];X=lambda v,c:1+v*7+c
nv,cl=cnf(7,S,7)
U={};n=128*7
for v in range(128):
    for s in S:n+=1;U[v,s]=n
A=cl+[[X(1<<i,i+1)] for i in range(5)]+[[X(32,6)],[X(64,6)],[X(96,1)]]
B=cl+[[X(1<<i,i+1)] for i in range(4)]+[[X(16,6)],[X(32,6)],[X(64,6)]]
for v in range(128):
    for c in itertools.combinations(S,5):B.append([-U[v,s] for s in c])
def orbA():
    seen=set();out=[]
    for t in itertools.product((2,3,4,5),repeat=5):
        if any(t[j-1]==j for j in range(1,6)) or t in seen:continue
        for p in itertools.permutations((2,3,4,5)):
            q=[0]*5;P={1:1,2:p[0],3:p[1],4:p[2],5:p[3]}
            for j in range(1,6):q[P[j]-1]=P[t[j-1]]
            seen.add(tuple(q))
        out.append(('A',[(96,1)]+[(32|1<<j,t[j]) for j in range(5)]))
    return out
def cubB():
    out=[]
    for x in ((1,2,3),(1,2,5),(1,5,2)): # x_56,x_57,x_67 (e5=16,e6=32,e7=64), cube at e5
        T=[c for c in range(1,6) if c not in x[:2]]
        for t in itertools.product(T,repeat=4):
            if any(t[j]==j+1 for j in range(4)):continue
            out.append(('B',[(48,x[0]),(80,x[1]),(96,x[2])]+[(16|1<<j,t[j]) for j in range(4)]))
    return out
def run(a):
    s=Cadical195(bootstrap_with=(A if a[0]=='A' else B)+[[X(v,c)] for v,c in a[1]]);T=time.time();r=s.solve()
    print(a[0],[c for _,c in a[1]],'SAT' if r else 'UNSAT',round(time.time()-T,1),flush=True)
    if r:
        M=s.get_model();col=[next(c for c in range(7) if M[v*7+c]>0) for v in range(128)];assert check(7,S,col);print('COL',col,flush=True)
    return bool(r)
if __name__=="__main__":
    J=orbA() if sys.argv[1]=='A' else cubB();print(len(J),flush=True)
    with Pool(1) as p:print('sat',sum(p.imap_unordered(run,J)),'fini')
