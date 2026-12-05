# Models

This folder is for computational scripts that simulate or test Proteronomy's consistency regimes: strict linear order, branching time, closed loops, multi-timeline systems, and general partial orders (Regime V, new in v2.0).

Scripts in Python, Julia, or Rust are welcome. Please include a short note at the top of each script explaining what it simulates or checks, and which result or regime of the paper it relates to.

## Reference checks

The three scripts that accompany the v2.0 paper are archived with the preprint PDF and checksums in [`../zenodo-v2.0/`](../zenodo-v2.0/):

- `check_theorem1_enumeration.py`: Theorem 1 (branch isolation)
- `check_theorem2.py`: Theorem 2, Corollary 2.1 and Propositions 4–6
- `check_anticipatory_kernel.py`: equation (7) and Corollary A.1 (Appendix A)

These are sanity checks, not proofs and not independent verification. Independent re-implementations, extensions to larger cases, and attempts to find counterexamples are especially welcome here.

Official paper (all versions): https://doi.org/10.5281/zenodo.23445534
