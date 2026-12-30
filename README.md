# The star chromatic number of Q_7, Q_8 and Q_9 is 8

A *star colouring* is a proper vertex colouring in which no path on four vertices uses only two colours;
χ_s is the least number of colours. Q_d is the d-dimensional hypercube.

**Result.** Q_7 has no star colouring with 7 colours. With the known bound χ_s(Q_9) ≤ 8,
χ_s(Q_7) = χ_s(Q_8) = χ_s(Q_9) = 8.

Conjecture 5.1(ii) of A. Kırtışoğlu, *Acyclic and star colorings of hypercubes, grids and tori*,
arXiv:2612.31272, says χ_s(Q_d) ≤ ⌈d/2⌉ + 3 for all d ≥ 3. The bound is 7 for d = 7 and d = 8, so the conjecture
fails for both. Part (i), on acyclic colourings, is not affected.

## Contents
- `PROOF-Q7.md`: the reduction to finitely many SAT formulas for Q_7 (which implies Q_8). Programs and outputs in `q7/`.
- `PROOF-Q8.md`: a separate, shorter proof for Q_8 (one case by hand, 25 formulas). Programs in `q8/`.
  `q8/drat.log` records 25 Kissat proofs, all accepted by drat-trim (the proof files are not stored).
- `verify_upper.py`: checks Kırtışoğlu's 8-colouring of Q_9 on every path with four vertices.
- `review/`: second set of programs, written separately with another encoding, and a depth-first search in C++ without
  a SAT solver. They agree on all of Q_7 (15 + 72 cases). 86 of these 87 formulas also have a DRAT proof
  accepted by drat-trim; the last one was stopped for lack of time and is refuted by the two other methods.

## Running
    pip install python-sat
    python3 verify_upper.py
    mkdir -p q8/drat
    cd q8 && python3 cubA.py && python3 case.py 8 B0      # Q_8, minutes
    cd ../q7 && python3 q7.py B                           # Q_7, case B (96 formulas)
    python3 q7A2.py                                       # Q_7, case A, reads the 5 orbits of q7A.txt closed by "q7.py A"
Expected: UNSAT everywhere. For DRAT proofs: `python3 gencnf.py`, then `sh one.sh A00`, with `kissat` and `drat-trim` in the PATH.
The scripts in `review/` are run from that directory.

## Caveats
- The proofs rely on computation; the most fragile part is case A of Q_7.
- Both sets of programs start from the same normalisation around one vertex, checked by hand only.
- This work was done with an AI system (Claude), including the second check. No human mathematician has reviewed it.
- Novelty is assumed, not established: on 30 December 2026 nothing was found on arXiv, Zenodo, GitHub or the web.
  Independent work on part (i): github.com/waydelyle/hypercube-acyclic-chromatic-records.

Cyrus White (whiteshade15)
