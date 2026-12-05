#!/usr/bin/env python3
"""
Exhaustive check of Theorem 1 (Branch Isolation) from
"Proteronomy: The Science of the Laws of Before-and-After", v2.0, Section 6.3.

For every labeled finite structure (E, <) with |E| = n, 1 <= n <= 5, that satisfies
  Axiom I.1  (irreflexivity),
  Axiom I.2  (transitivity),
  Axiom II.1 (left-linearity: the past of any event is a chain),
verify:
  (1) for distinct branches (maximal chains) B1 != B2, x in B1\\B2, y in B2\\B1:
      neither x < y nor y < x.
  (2) the structure count equals the number of labeled rooted forests on n nodes,
      (n+1)^(n-1), as a cross-check on the enumeration.
Also verifies Proposition 1 on total orders (one branch, Axiom II.1 holds).

Scope note. Theorem 1 has two conclusions: (i) no precedence between the exclusive
parts of distinct branches, and (ii) consequently no influence across them. This
script checks (i) exhaustively. Conclusion (ii) is not checked separately: it follows
from (i) by Causal Compatibility (x ~> y implies x = y or x precedes y), which is a
definition-level step in the paper. This is a sanity check, not a proof and not
independent verification.

Usage: python3 check_theorem1_enumeration.py
Runtime: well under a minute in CPython.
"""
from itertools import combinations, permutations

def structures(n):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    m = len(pairs)
    for mask in range(1 << m):
        lt = [[False] * n for _ in range(n)]
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1:
                lt[i][j] = True
        # transitivity
        ok = True
        for i in range(n):
            for j in range(n):
                if lt[i][j]:
                    for k in range(n):
                        if lt[j][k] and not lt[i][k]:
                            ok = False
                            break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            continue
        # (irreflexivity holds by construction; asymmetry follows from I.1 + I.2)
        # left-linearity: any two events below a common event are comparable
        for x in range(n):
            below = [y for y in range(n) if lt[y][x]]
            for a, b in combinations(below, 2):
                if not (lt[a][b] or lt[b][a]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            yield lt

def branches(lt, n):
    comp = lambda a, b: a == b or lt[a][b] or lt[b][a]
    chains = []
    for r in range(1, n + 1):
        for S in combinations(range(n), r):
            if all(comp(a, b) for a, b in combinations(S, 2)):
                chains.append(frozenset(S))
    return [c for c in chains if not any(c < d for d in chains)]

total = 0
for n in range(1, 6):
    count = 0
    for lt in structures(n):
        count += 1
        Bs = branches(lt, n)
        for B1 in Bs:
            for B2 in Bs:
                if B1 == B2:
                    continue
                for x in B1 - B2:
                    for y in B2 - B1:
                        assert not lt[x][y] and not lt[y][x], (n, lt, B1, B2, x, y)
        # Proposition 1 spot-check: if total, exactly one branch
        if all(lt[a][b] or lt[b][a] for a, b in combinations(range(n), 2)):
            assert len(Bs) == 1
    expected = (n + 1) ** (n - 1)
    print(f"n={n}: {count} structures (labeled rooted forests: {expected})")
    assert count == expected
    total += count
print(f"Total structures checked: {total}; counterexamples to Theorem 1: 0")
