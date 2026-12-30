# The star chromatic number of the 8-cube is 8

**Definitions.** Q_d is the d-dimensional hypercube on F_2^d; e_i are the unit vectors. A *star colouring*
is a proper vertex colouring with no path on four vertices using only two colours.
χ_s(G) is the least number of colours of a star colouring.

**Theorem.** Q_8 has no star colouring with 7 colours. Hence χ_s(Q_8) = χ_s(Q_9) = 8.

The upper bound χ_s(Q_9) ≤ 8 is stated right after Corollary 3.3 of A. Kırtışoğlu, arXiv 2612.31272 (`verify_upper.py` rechecks it).
The theorem refutes part (ii) of Conjecture 5.1 of that paper, χ_s(Q_d) ≤ ⌈d/2⌉ + 3 for all d ≥ 3, at d = 8.
Part (i), about acyclic colourings, is not touched.

## 1. Unique directions

Let c be a star colouring of Q_8 with colours 0,…,6. Direction i is *unique at v* if no other neighbour of v has
the colour of v+e_i. Let P(v) be the set of unique directions at v and u(v) = |P(v)|.

(1) *Each edge {v, v+e_i} has i ∈ P(v) or i ∈ P(v+e_i).* Otherwise v has another neighbour x coloured like
w = v+e_i, and w has another neighbour y coloured like v. Q_8 has no triangle, so x ≠ y, and x v w y is a path on
four vertices with two colours.
Conversely, a proper colouring satisfying (1) is a star colouring (apply (1) to the middle edge of a path).

By (1), Σ_v u(v) ≥ number of edges = 4·2^8, so the mean of u is at least 4.

(2) *u(v) ≤ 5, and if u(v) = 5 the other three neighbours of v share one colour.* The neighbours of v use at most
6 colours. The 8−u(v) non-unique neighbours use r colours, each at least twice, disjoint from the unique ones,
and u(v)+r ≤ 6. As 7 unique directions would leave one neighbour alone, u(v) ≤ 5 or u(v) = 8; 8 > 6. (u = 6 needs r ≥ 1.)
For u(v) = 5, r = 1.

So one of these holds:
* **Case A**: some vertex has u = 5;
* **Case B**: u(v) = 4 for every v. Then every edge is unique at exactly one of its ends. The four non-unique
  neighbours of v use r ≤ 2 colours, each at least twice: either all four share a colour (*type 4*), or they form
  two pairs (*type 2+2*).
  * **Case B0**: some vertex has type 4.
  * **Case B2**: every vertex has type 2+2.

## 2. Case B2 is impossible (by hand)

Every v sees 4 + 2 = 6 colours, that is, every colour other than c(v): four of them once, two of them twice.
Let a ≠ b be colours with classes V_a, V_b and H the subgraph they induce. Every vertex of H has degree 1 or 2 in H.
By Case B, each edge of H has exactly one end of degree 1 in H (unique means degree 1 here). So every component of H
is a path on three vertices, and 3 divides |V_a|+|V_b|. This holds for every pair of colours. With three colours
a, b, c, 2|V_a| = (|V_a|+|V_b|)+(|V_a|+|V_c|)−(|V_b|+|V_c|) is divisible by 3, so 3 divides |V_a| for each a,
and 3 divides 2^8. Contradiction.

## 3. Case A (24 computations)

By translation take v = 0 with u(0) = 5; by permuting coordinates and colours: c(0) = 0, c(e_i) = i for i = 1..5,
and c(e_6) = c(e_7) = c(e_8) = 6.

Let i ∈ {6,7,8}. As 0 has two more neighbours coloured 6, direction i is not unique at 0, so by (1) it is unique at e_i:
the colour 0 occurs once around e_i. For i ≠ j in {6,7,8}, x_ij = e_i+e_j has two neighbours e_i, e_j of colour 6,
so by (1) x_ij is seen uniquely from e_i and from e_j. Hence the colours of x_67, x_68, x_78 are not 0 or 6
and are pairwise different (any two of these vertices have a common neighbour among e_6, e_7, e_8).
Permuting directions 1..5 together with colours 1..5, take c(x_67) = 1, c(x_68) = 2, c(x_78) = 3.

Around e_6 the colours 0, 1, 2 occur exactly once, at 0, x_67, x_68. So for j = 1..5, t_j = c(e_6+e_j) lies in {3,4,5},
and t_j ≠ j because e_j is a neighbour of e_6+e_j. This gives 2^3·3^2 = 72 tuples (t_1,…,t_5).
The remaining symmetries (exchange 1↔2 of directions and colours together with directions 7↔8; exchange 4↔5 of directions
and colours) leave 24 orbits. For each representative, the clauses of Section 5 with these fixed colours are unsatisfiable.

## 4. Case B0 (1 computation)

Take v = 0 of type 4: c(0) = 0, c(e_i) = i for i = 1..4, c(e_5)=…=c(e_8) = 6. With the Case B conditions
(exactly 4 chosen unique directions at each vertex, exactly one chosen end per edge) the clauses are unsatisfiable.

## 5. The clauses

Variables X(v,c) (v has colour c) and U(v,i). Clauses: each vertex has exactly one colour; the ends of an edge have
different colours; U(v,i) or U(v+e_i,i); and not (U(v,i) and X(v+e_i,c) and X(v+e_j,c)) for j ≠ i.
Given a star colouring, U(v,i) := "i ∈ P(v)" satisfies them, so unsatisfiability excludes the colouring.
Each of the 25 formulas is refuted by CaDiCaL, and by Kissat with a DRAT proof checked by drat-trim.
