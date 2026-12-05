#!/usr/bin/env python3
"""
Exhaustive check of the intervention-classification results proposed for
"Proteronomy ... v2.0" (Theorem 2, rewrite cost, loop statistics, Regime V example).
This is a sanity check, not a proof and not independent verification.

For every labeled strict partial order R on n events, 1 <= n <= 5, verify:
  (T2a) inserting (a,b) [a != b, (a,b) not in R] gives a strict partial order
        iff a, b incomparable, Pred(a) <= Pred(b) and Succ(b) <= Succ(a).
  (T2b) deleting (a,b) in R gives a strict partial order iff (a,b) is a cover.
  (T2c) if R is total, no single-pair insertion or deletion stays total.
  (T2d) if R is left-linear (Axiom II.1):
          insertion stays left-linear iff Pred(a) = Pred(b), a, b incomparable,
          and b is maximal;
          deletion stays left-linear iff (a,b) is a cover and b is maximal.
  (RW)  min over linear extensions of #events whose predecessor set changes
        equals n - (length of the longest chain).
  (T2e) if R is left-linear: #branches (maximal chains) = #maximal elements; an RB
        insertion lowers the branch count by 1 iff a is maximal (else 0); an RB
        deletion raises it by 1 iff b is the only successor of a (else 0).
  (T1x) Theorem 1 does not extend to general partial orders: every structure that
        violates branch isolation is non-left-linear, and the "N" poset
        (a<c, b<c, b<d) is a violating structure (Regime V counterexample).
Cross-checks:
  - labeled poset counts 1, 3, 19, 219, 4231 (OEIS A001035);
  - left-linear counts (n+1)^(n-1) (labeled rooted forests).
Also:
  - fixed-point count of a random map T: S -> S, exact enumeration for m <= 6,
    closed form C(m,k)(m-1)^(m-k)/m^m, and the Poisson(1) limit;
  - the "diamond" (merge DAG) is a strict partial order that is neither total nor
    left-linear, so it lies outside Regimes I and II (and is connected and acyclic,
    so outside III and IV).

Usage: python3 check_theorem2.py
Runtime: about 5 seconds in CPython (dominated by n = 5).
"""
from itertools import combinations, permutations, product
from math import comb, exp, factorial

def posets(n):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    for mask in range(1 << len(pairs)):
        rows = [0] * n
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1:
                rows[i] |= 1 << j
        ok = True
        for i in range(n):
            r = rows[i]
            for j in range(n):
                if r >> j & 1 and rows[j] & ~r:   # transitivity (also forces asymmetry)
                    ok = False
                    break
            if not ok:
                break
        if ok:
            yield tuple(rows)

lt = lambda R, a, b: bool(R[a] >> b & 1)
succ = lambda R, x, n: frozenset(y for y in range(n) if lt(R, x, y))
pred = lambda R, x, n: frozenset(p for p in range(n) if lt(R, p, x))
comparable = lambda R, a, b: lt(R, a, b) or lt(R, b, a)

def is_spo(R, n):
    for i in range(n):
        if lt(R, i, i):
            return False
        for j in succ(R, i, n):
            if R[j] & ~R[i]:
                return False
    return True

def left_lin(R, n):
    for x in range(n):
        P = sorted(pred(R, x, n))
        for a in range(len(P)):
            for b in range(a + 1, len(P)):
                if not comparable(R, P[a], P[b]):
                    return False
    return True

def total(R, n):
    return all(comparable(R, a, b) for a in range(n) for b in range(a + 1, n))

def height(R, n):
    memo = {}
    def h(x):
        if x not in memo:
            memo[x] = 1 + max((h(p) for p in pred(R, x, n)), default=0)
        return memo[x]
    return max(h(x) for x in range(n))

def ins(R, a, b):
    R2 = list(R); R2[a] |= 1 << b; return tuple(R2)

def dele(R, a, b):
    R2 = list(R); R2[a] &= ~(1 << b); return tuple(R2)

def branches(R, n):
    chains = []
    for r in range(1, n + 1):
        for S in combinations(range(n), r):
            if all(a == b or comparable(R, a, b) for a, b in combinations(S, 2)):
                chains.append(frozenset(S))
    return [c for c in chains if not any(c < d for d in chains)]

def maximal(R, n):
    return [x for x in range(n) if not succ(R, x, n)]

def isolation_holds(R, n):
    Bs = branches(R, n)
    for B1 in Bs:
        for B2 in Bs:
            if B1 != B2:
                for x in B1 - B2:
                    for y in B2 - B1:
                        if comparable(R, x, y):
                            return False
    return True

POSET_COUNTS = {1: 1, 2: 3, 3: 19, 4: 219, 5: 4231}
for n in range(1, 6):
    count = ll_count = viol = 0
    for R in posets(n):
        count += 1
        LL = left_lin(R, n)
        ll_count += LL
        iso = isolation_holds(R, n)
        if LL:
            assert iso, ("Theorem 1", n, R)
            assert len(branches(R, n)) == len(maximal(R, n)), ("T2e-branches", n, R)
        if not iso:
            viol += 1
            assert not LL, ("T1x", n, R)
        TOT = total(R, n)
        for a in range(n):
            for b in range(n):
                if a == b or lt(R, a, b):
                    continue
                R2 = ins(R, a, b)
                pres = is_spo(R2, n)
                inc = not lt(R, b, a)
                crit = inc and pred(R, a, n) <= pred(R, b, n) and succ(R, b, n) <= succ(R, a, n)
                assert pres == crit, ("T2a", n, R, a, b)
                if pres:
                    assert R2 == ins(R, a, b)
                if LL:
                    crit_rb = inc and pred(R, a, n) == pred(R, b, n) and not succ(R, b, n)
                    assert (pres and left_lin(R2, n)) == crit_rb, ("T2d-ins", n, R, a, b)
                    if crit_rb:
                        d = len(maximal(R2, n)) - len(maximal(R, n))
                        assert d == (-1 if not succ(R, a, n) else 0), ("T2e-ins", n, R, a, b)
                if TOT:
                    assert not (pres and total(R2, n)), ("T2c-ins", n, R, a, b)
        for a in range(n):
            for b in succ(R, a, n):
                R2 = dele(R, a, b)
                cover = not any(lt(R, a, c) and lt(R, c, b) for c in range(n))
                assert is_spo(R2, n) == cover, ("T2b", n, R, a, b)
                if LL:
                    crit_rb = cover and not succ(R, b, n)
                    assert (is_spo(R2, n) and left_lin(R2, n)) == crit_rb, ("T2d-del", n, R, a, b)
                    if crit_rb:
                        d = len(maximal(R2, n)) - len(maximal(R, n))
                        assert d == (1 if succ(R, a, n) == frozenset([b]) else 0), ("T2e-del", n, R, a, b)
                if TOT:
                    assert not (is_spo(R2, n) and total(R2, n)), ("T2c-del", n, R, a, b)
        best = n + 1
        for perm in permutations(range(n)):
            pos = {e: i for i, e in enumerate(perm)}
            if any(pos[a] > pos[b] for a in range(n) for b in succ(R, a, n)):
                continue
            changed = sum(1 for e in range(n)
                          if frozenset(x for x in range(n) if pos[x] < pos[e]) != pred(R, e, n))
            best = min(best, changed)
        assert best == n - height(R, n), ("rewrite cost (RW)", n, R)
    assert count == POSET_COUNTS[n]
    assert ll_count == (n + 1) ** (n - 1)
    print(f"n={n}: {count} strict partial orders, {ll_count} left-linear, "
          f"{viol} violate branch isolation (all non-left-linear): all checks pass")

# "N" poset: a<c, b<c, b<d  (a=0, b=1, c=2, d=3). Branches {a,c}, {b,c}, {b,d};
# b is in {b,d} only, c is in {a,c} only, and b < c: branch isolation fails.
N = [0] * 4
for a_, b_ in [(0, 2), (1, 2), (1, 3)]:
    N[a_] |= 1 << b_
N = tuple(N)
assert is_spo(N, 4) and not left_lin(N, 4) and not isolation_holds(N, 4)
print("N poset: strict partial order, not left-linear, branch isolation fails (Regime V)")

# Loop maps: number of fixed points of every map T: {0..m-1} -> {0..m-1}
for m in range(1, 7):
    dist = {}
    for T in product(range(m), repeat=m):
        f = sum(1 for s in range(m) if T[s] == s)
        dist[f] = dist.get(f, 0) + 1
    for k in range(m + 1):
        assert dist.get(k, 0) == comb(m, k) * (m - 1) ** (m - k), (m, k)
    print(f"m={m}: P(no fixed point) = {dist.get(0, 0) / m**m:.4f}")
m = 10_000
p0 = (1 - 1 / m) ** m
p1 = comb(m, 1) * (m - 1) ** (m - 1) / m ** m
print(f"m={m}: P(0)={p0:.5f}, P(1)={p1:.5f}, P(>=2)={1 - p0 - p1:.5f}; "
      f"Poisson(1): {exp(-1):.5f}, {exp(-1):.5f}, {1 - 2 * exp(-1):.5f}")

# Diamond (merge DAG): 0 < 1, 0 < 2, 1 < 3, 2 < 3 (+ transitive pairs)
D = [0] * 4
for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)]:
    D[a] |= 1 << b
D = tuple(D)
assert is_spo(D, 4) and not total(D, 4) and not left_lin(D, 4)
assert isolation_holds(D, 4)   # the diamond itself still satisfies the isolation conclusion
print("Diamond: strict partial order, not total, not left-linear (outside Regimes I-II)")
print("All checks passed")
