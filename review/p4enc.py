# Encodage independant : variables X(v,c) et S(x,y) "x,y (a distance 2) ont la meme couleur".
# Les chemins a 4 sommets x-v-w-y sont interdits UN PAR UN : non(S(x,w) et S(v,y)). Aucune variable d'orientation.
import itertools
class Star:
    def __init__(s,d,k,exact=False):
        s.d,s.k=d,k; s.V=[tuple(p) for p in itertools.product((0,1),repeat=d)]
        s.id={v:i for i,v in enumerate(s.V)}; s.n=0; s.cl=[]
        s.X={(v,c):s.new() for v in s.V for c in range(k)}
        s.nb={v:[v[:i]+(1-v[i],)+v[i+1:] for i in range(d)] for v in s.V}
        s.S={}
        for v in s.V:
            s.cl.append([s.X[v,c] for c in range(k)])
            for a,b in itertools.combinations(range(k),2): s.cl.append([-s.X[v,a],-s.X[v,b]])
            for w in s.nb[v]:
                if v<w: s.cl+=[[-s.X[v,c],-s.X[w,c]] for c in range(k)]
            for x,y in itertools.combinations(s.nb[v],2):
                f=frozenset((x,y))
                if f in s.S: continue
                z=s.S[f]=s.new()
                for c in range(k):
                    s.cl.append([-s.X[x,c],-s.X[y,c],z])
                    if exact: s.cl+=[[-z,-s.X[x,c],s.X[y,c]],[-z,-s.X[y,c],s.X[x,c]]]
        s.np4=0
        for v in s.V:
            for w in s.nb[v]:
                if v<w:
                    for x in s.nb[v]:
                        for y in s.nb[w]:
                            if x!=w and y!=v:
                                assert len({x,v,w,y})==4; s.np4+=1
                                s.cl.append([-s.S[frozenset((x,w))],-s.S[frozenset((v,y))]])
    def new(s): s.n+=1; return s.n
    def e(s,*I): return tuple(1 if i+1 in I else 0 for i in range(s.d))   # e(6,7)=e_6+e_7
    def fix(s,v,c): return [s.X[v,c]]
    def caseB(s):
        """R(v,i) : direction i non unique en v. Une extremite unique exactement par arete, 4 directions non uniques partout."""
        R={}
        for v in s.V:
            for i,w in enumerate(s.nb[v]):
                r=R[v,i]=s.new(); T=[s.S[frozenset((w,z))] for z in s.nb[v] if z!=w]
                s.cl+=[[-t,r] for t in T]+[[-r]+T]
            for q in itertools.combinations(range(s.d),s.d//2+1):
                s.cl+=[[-R[v,i] for i in q],[R[v,i] for i in q]]
        for v in s.V:
            for i,w in enumerate(s.nb[v]):
                if v<w: s.cl+=[[R[v,i],R[w,i]],[-R[v,i],-R[w,i]]]
        return R
    def decode(s,M):
        M=set(x for x in M if x>0); return {v:next(c for c in range(s.k) if s.X[v,c] in M) for v in s.V}
    def dimacs(s,path,extra):
        with open(path,'w') as f:
            f.write(f"p cnf {s.n} {len(s.cl)+len(extra)}\n")
            for c in s.cl+extra: f.write(' '.join(map(str,c))+' 0\n')
def brute_check(d,col):
    """Verif directe : enumere tous les chemins simples a 4 sommets, exige >=3 couleurs."""
    V=list(col); nb={v:[v[:i]+(1-v[i],)+v[i+1:] for i in range(d)] for v in V}
    for a in V:
        for b in nb[a]:
            if col[a]==col[b]: return False
            for c in nb[b]:
                if c==a: continue
                for e in nb[c]:
                    if e not in (a,b) and len({col[a],col[b],col[c],col[e]})<3: return False
    return True
