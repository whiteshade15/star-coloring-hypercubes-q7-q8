# orbites 72 -> 24 recalculees ; les symetries sont testees comme vraies isometries de Q_8 + permutations de couleurs preservant les fixages
import itertools,re
T=[t for t in itertools.product((3,4,5),repeat=5) if all(t[j-1]!=j for j in range(1,6))]
def fixings(t):
    f=lambda *I: frozenset(I)
    F={f():0,**{f(i):i for i in range(1,6)},f(6):6,f(7):6,f(8):6,f(6,7):1,f(6,8):2,f(7,8):3}
    F.update({f(6,j):t[j-1] for j in range(1,6)}); return F
gen=[({1:2,2:1,7:8,8:7},{1:2,2:1}),({4:5,5:4},{4:5,5:4})]
def act(g,t):
    d,c=g; F=fixings(t); H={frozenset(d.get(i,i) for i in v):c.get(x,x) for v,x in F.items()}
    u=tuple(H[frozenset((6,j))] for j in range(1,6)); assert H==fixings(u); return u   # l'image est exactement la formule de u
orb=[];left=set(T)
while left:
    o={min(left)}
    while True:
        n=o|{act(g,t) for t in o for g in gen}
        if n==o: break
        o=n
    assert o<=left; left-=o; orb.append(o)
R=[tuple(map(int,m)) for m in re.findall(r'\((\d), (\d), (\d), (\d), (\d)\) UNSAT',open('../q8/cubA.txt').read())]
print(len(T),'tuples',len(orb),'orbites ; representants de l\'auteur:',len(R),'un par orbite:',all(sum(r in o for r in R)==1 for o in orb))
