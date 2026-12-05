# Proteronomy v2.0 — preprint and computational checks

Companion record for "Proteronomy: The Science of the Laws of Before-and-After" (R.G. Guysayko, Preprint v2.0, December 2026, CC BY 4.0). All versions: doi:10.5281/zenodo.23445534.

## Contents

| File | Purpose |
|---|---|
| `Proteronomy_Preprint_v2_0.pdf` | The preprint. Supersedes v1.0–v1.2; adds Theorem 2, Regime V, the rewrite-cost result and the loop null model, among other changes (see its Revision Notes). |
| `check_theorem1_enumeration.py` | Exhaustive check of Theorem 1 (Section 6.3) on all labeled structures with up to five events satisfying Axioms I.1, I.2, II.1 (1,441 structures; 0 counterexamples). Checks the "no precedence across branches" conclusion; "no influence" follows from it by Causal Compatibility. |
| `check_anticipatory_kernel.py` | Numerical check of equation (7) and Corollary A.1 (Appendix A) against direct integration (p = 2, k = 1, N0 = 1, t0 = 0, alpha = 0.3). Asserts agreement to 1e-10 and checks both limits. |
| `check_theorem2.py` | Exhaustive check, for all labeled strict partial orders on 1–5 events (4,473 total), of Theorem 2(a)–(d), Corollary 2.1, Proposition 4 (branch isolation fails only for non-left-linear orders; the "N" order), Proposition 5 (rewrite cost = n − longest chain), and Proposition 6 (exact fixed-point counts for m ≤ 6, Poisson limit at m = 10,000); also the merge "diamond". |
| `SHA256SUMS.txt` | Checksums of the files above. |

## Running

```
python3 check_theorem1_enumeration.py   # ~3 s
python3 check_anticipatory_kernel.py    # ~1 s, needs NumPy and SciPy
python3 check_theorem2.py               # ~5 s
```

Each script ends by printing a pass line and exits non-zero on any failed assertion.

## Environment used for the archived results

Python 3.12.3; NumPy 2.5.4; SciPy 1.18.1 (only `check_anticipatory_kernel.py` needs NumPy and SciPy; the other two use the standard library only). Other versions should work, but these are the ones the reported output was produced with.

## Expected output (summary)

- Theorem 1 script: structures per n = 1..5: 1, 3, 16, 125, 1296; total 1441; "counterexamples to Theorem 1: 0".
- Kernel script: Nc closed form = Nc numerical = 1.883647916513; relative difference about 1e-14; "All checks passed".
- Theorem 2 script: strict partial orders 1, 3, 19, 219, 4231 (OEIS A001035); left-linear 1, 3, 16, 125, 1296; orders violating branch isolation 0, 0, 0, 30, 1700 (all non-left-linear); P(no fixed point) for m = 2..6: 0.2500, 0.2963, 0.3164, 0.3277, 0.3349; ends with "All checks passed".

## Status and limits

These scripts are sanity checks on small finite cases. They are not proofs and not independent verification: they were written with AI assistance and checked by the same process. The proofs are in the paper (Sections 6.3, 6.9–6.11, Appendix A). Independent re-runs and critique are welcome.

## License

All files in this record are released under CC BY 4.0, matching the paper. Please cite the paper and the all-versions DOI above.
