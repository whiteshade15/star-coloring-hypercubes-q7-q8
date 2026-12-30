# Kirtisoglu's explicit star colouring of Q_9 with 8 colours, checked from the definition (all paths on 4 vertices)
import itertools
s=lambda x:((x>>1&1)^(x>>2&1),(x&1)^(x>>2&1)); add=lambda a,b:(a[0]^b[0],a[1]^b[1])
def col(v):
    x,y,w=v&7,v>>3&7,v>>6; p=bin(x).count('1')+bin(y).count('1')&1
    return (p,)+add(s(y if p else x),s(w))
c=[col(v) for v in range(512)]
assert len(set(c))==8
for v in range(512):
    for i in range(9):
        w=v^1<<i; assert c[v]!=c[w]
        for j,l in itertools.product(range(9),repeat=2):
            if j!=i and l!=i: assert not(c[v^1<<j]==c[w] and c[w^1<<l]==c[v])
print("OK: star colouring of Q_9 with 8 colours")
