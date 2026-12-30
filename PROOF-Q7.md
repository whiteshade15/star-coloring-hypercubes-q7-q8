# The star chromatic number of the 7-cube is 8

**Theorem.** Q_7 has no star colouring with 7 colours. Hence χ_s(Q_7) = χ_s(Q_8) = χ_s(Q_9) = 8.

This contains the theorem of `PROOF-Q8.md` (Q_7 is a subgraph of Q_8), which has its own independent proof there.
Upper bound: Kırtışoğlu, arXiv 2612.31272, stated right after Cor. 3.3 (`verify_upper.py`). Notation, fact (1) and the clauses are those of `PROOF-Q8.md`:
P(v) = unique directions at v, u(v) = |P(v)|, and every edge is unique at one of its ends or both.
The conjectured bound ⌈d/2⌉+3 is 7 for d = 7 and d = 8, so it fails for both.

**Values of u.** The sum of u is at least the number of edges, 7·2^6, so the mean is at least 7/2 and some vertex has u ≥ 4.
The neighbours of v use at most 6 colours; the 7−u non-unique ones use r colours, each at least twice, u + r ≤ 6.
So u = 7 is impossible (7 colours), u = 6 is impossible (one non-unique neighbour), u = 5 gives r = 1, u = 4 gives r = 1.

**Case A: some vertex has u = 5.** Take v = 0, c(0) = 0, c(e_i) = i (i ≤ 5), c(e_6) = c(e_7) = 6. As in `PROOF-Q8.md`,
x = e_6+e_7 sees 6 twice, so e_6 and e_7 see x and 0 uniquely; c(x) is not 0 or 6, say c(x) = 1.
For j ≤ 5, t_j = c(e_6+e_j) and t'_j = c(e_7+e_j) are not 0, 1 or 6 and not j: 4·3^4 = 324 tuples each.
Permuting 2,3,4,5 (directions with colours) leaves 15 orbits for t. Five orbits are refuted directly (`q7A.txt`);
for the other ten all 324 values of t' are refuted (`q7A2.txt`, 40 blocks of 81).

**Case B: u ≤ 4 everywhere, some vertex has u = 4.** Take v = 0, c(0) = 0, c(e_i) = i (i ≤ 4), c(e_5)=c(e_6)=c(e_7)=6.
Colour 5 is missing around 0. The colours of e_5+e_6, e_5+e_7, e_6+e_7 are pairwise different, not 0 or 6.
Up to permuting 1..4 and 5,6,7 they are (1,2,3) or (1,2,5). For j ≤ 4, c(e_5+e_j) is not 0, 6, j or one of the first two colours.
All tuples are refuted (`q7B.txt`, 96 formulas, including the redundant form (1,5,2)), with the added clauses "at most 4 of the
U(v,·)", which hold in this case.
