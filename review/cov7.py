import re,itertools
D='../q7/'
T=[t for t in itertools.product((2,3,4,5),repeat=5) if all(t[j-1]!=j for j in range(1,6))]
g=lambda s:tuple(map(int,re.findall(r'\d',s)))
a=[g(l.split(']')[0])[1:] for l in open(D+'q7A.txt') if 'UNSAT' in l]
bl={}
for l in open(D+'q7A2.txt'):
    if 'UNSAT' in l: m=re.match(r'\[(.*?)\] \((\d).*?\) (\d+) UNSAT',l); bl.setdefault(g(m[1])[1:],set()).add((int(m[2]),int(m[3])))
print('directs',len(a),'par blocs',len(bl),'blocs complets',all(v=={(z,81) for z in (2,3,4,5)} for v in bl.values()))
def orb(t):
    o=set()
    for p in itertools.permutations((2,3,4,5)):
        P=(0,1)+p; q=[0]*6
        for j in range(1,6): q[P[j]]=P[t[j-1]]
        o.add(tuple(q[1:]))
    return o
R=a+list(bl); U=[orb(t) for t in R]
print('reunion des orbites = 324 tuples:',set().union(*U)==set(T),'disjointes:',sum(map(len,U))==324)
B=[g(l.split(']')[0]) for l in open(D+'q7B.txt') if 'UNSAT' in l]
E={x+t for x in ((1,2,3),(1,2,5),(1,5,2)) for t in itertools.product([c for c in range(1,6) if c not in x[:2]],repeat=4) if all(t[j]!=j+1 for j in range(4))}
print('cas B : attendu',len(E),'trouve',len(set(B)),set(B)==E)
