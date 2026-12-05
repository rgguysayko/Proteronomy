# ⏳ Proteronomy: The Science of the Laws of Before-and-After

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23445534.svg)](https://doi.org/10.5281/zenodo.23445534)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Status](https://img.shields.io/badge/Status-Preprint_v2.0-blue.svg)](https://doi.org/10.5281/zenodo.24852070)

**In plain words:** "Before" and "after" are everywhere: history, memory, cause and effect, planning, physics, computing. Proteronomy is a proposal for studying the rules that make "before" and "after" hold together, and what happens to those rules when time is a single line, branches, loops back on itself, or runs in several versions at once.

This is an early, open proposal, not an established field. It is not peer-reviewed, and parts of the analysis were developed with AI assistance. Challenges, corrections and questions are welcome in the **Discussions** tab.

📄 **Official paper (cite this):** https://doi.org/10.5281/zenodo.23445534 (always resolves to the latest version; currently v2.0)

📌 **This version (v2.0, December 2026):** https://doi.org/10.5281/zenodo.24852070

✍️ **Author:** R.G. Guysayko

---

## Technical description

Welcome to the official open-science repository for **Proteronomy**, a proposed, substrate-independent scientific discipline devoted to the general laws that govern the relation of before-and-after ($\prec$).

This framework establishes a formal, axiomatic structure for classifying temporal consistency regimes and analyzing controlled temporal interventions, completely independent of any particular physical, computational, biological, or narrative realization.

---

## 🌌 Core Lexicon & Vocabulary

* **Proteronomy** `/ˌproʊ.tərˈɒn.ə.mi/` (*noun*) — The proposed scientific discipline focused on the substrate-independent laws of before-and-after and temporal consistency regimes.
* **Proteronomist** `/ˌproʊ.tərˈɒn.ə.mɪst/` (*noun*) — A scientist or researcher who studies proteronomy, its foundational postulates, and the rules governing transitions between temporal consistency regimes.
* **Proteronomic** `/ˌproʊ.tərəˈnɒm.ɪk/` (*adjective*) — Of or relating to proteronomy; describing a universal constraint, law, or technology governing temporal structures.

---

## 🗺️ The Five Consistency Regimes

The regimes below are a provisional working catalogue, not a proved classification, and no claim of exhaustiveness is made. Earlier versions suggested that four regimes suffice; v2.0 shows this is false as stated and adds a fifth.

| Regime | Precedence Structure | Cyclicity | Interference Rule | Primary Axiom |
| :--- | :--- | :--- | :--- | :--- |
| **I. Strict Linear Order ($R_L$)** | Total order | Forbidden | Single path | Totality & irreflexivity |
| **II. Branching Time ($R_B$)** | Left-linear forest (a tree if connected) | Forbidden | No influence across branches (Theorem 1) | Left-linearity |
| **III. Closed Loops ($R_C$)** | Locally ordered cyclic graph | Permitted | Fixed-point constraint, $\text{Fix}(T) \neq \emptyset$ | Fixed point $T(s) = s$ |
| **IV. Multi-Timeline ($R_M$)** | Disjoint parallel structures | Per timeline | Regulated channels ($\Gamma_{i \to j}$) | Boundary mapping |
| **V. General Partial Order ($R_P$)** *(new in v2.0)* | Any strict partial order | Forbidden | No isolation theorem: branches may share futures and exchange influence (Proposition 4) | Irreflexivity & transitivity only |

Branch isolation (Theorem 1) holds in Regime II but fails in general partial orders; the smallest counterexample is the four-event "N" order (Proposition 4). A version-control merge history is a strict partial order that lies outside Regimes I–IV (Observation 2).

---

## 🔬 Core Postulates

Proteronomy builds upon seven substrate-independent postulates:

* **P1 (Asymmetry in the Linear Regime):** In $R_L$, if $e_1 \prec e_2$, then $e_2 \nprec e_1$.
* **P2 (Transitivity in the Linear Regime):** In $R_L$, if $e_1 \prec e_2$ and $e_2 \prec e_3$, then $e_1 \prec e_3$.
* **P3 (Local Consistency):** No admissible structure may contain an immediate contradiction without an intervening consistency mechanism.
* **P4 (Global Consistency under Closure):** If loops are admitted, the global configuration must be a fixed point of the intervention map: $\text{Fix}(T)$.
* **P5 (Branch Isolation):** In $R_B$, no influence crosses branches (Theorem 1). Cross-branch interaction requires leaving $R_B$, for example through the bridge operators of $R_M$ or by passing to $R_P$, where merges are cross-branch channels (Proposition 4).
* **P6 (Intervention Cost):** Every intervention that changes the extension of $\prec$ incurs a structural cost $C(I)$, measurable in regime change or in the information required for coherence.
* **P7 (Substrate Independence):** Coherence conditions on $\prec$ are prior to any particular physical realization.

---

## 🧮 Main Results (v2.0)

* **Theorem 1 (Branch Isolation):** In Regime II, branch isolation follows from left-linearity together with causal compatibility.
* **Theorem 2 (single-pair interventions):** On a finite strict partial order, inserting a pair $(a,b)$ preserves the order iff $a \parallel b$, $\text{Pred}(a) \subseteq \text{Pred}(b)$ and $\text{Succ}(b) \subseteq \text{Succ}(a)$; deleting a pair preserves it iff the pair is a cover. No single-pair edit keeps a total order total, and the moves within left-linear orders are classified exactly.
* **Proposition 4:** Branch isolation fails in general partial orders. **Observation 2:** a merge history lies outside Regimes I–IV.
* **Proposition 5:** The minimum rewrite cost of linearizing a partial order is $n - h$, where $h$ is the length of its longest chain.
* **Proposition 6:** For uniformly random loop maps, the paradox rate (no fixed point) tends to $1/e$.
* **Appendix A:** A toy anticipatory-feedback model (the von Foerster singularity). It has not been validated against data.

The mathematics is elementary, and the novelty claim is deliberately narrow: pairing each temporal structure with rules for admissible intervention, and posing the problem of transitions between regimes.

---

## 🛠️ The Central Open Problem: Transition Rules ($\tau$)

The primary frontier of the discipline lies in formalizing the rules governing transitions between regimes ($\tau(R_i \rightarrow R_j)$) under deliberate interventions ($I$). Version 2.0 gives the first exact results for single-pair edits and for linearization cost; transition rules for multi-pair interventions, and for Regimes III and IV, remain open.

We invite specialists in **order theory, formal logic, quantum foundations, distributed computer systems, and category theory** to collaborate on calculating:
1. The conditions under which a linear order opens into a branch.
2. The mathematical criteria for forcing a branch to collapse into a self-consistent loop.
3. The absolute resource or informational cost $C(I)$ required to restore consistency after structural shifts.

---

## 🧪 Reproducibility Checks

The [`zenodo-v2.0/`](zenodo-v2.0/) folder mirrors the Zenodo v2.0 record: the preprint PDF, three scripts, a record README and checksums. The scripts check the main results on small finite cases:

| Script | What it checks |
| :--- | :--- |
| `check_theorem1_enumeration.py` | Theorem 1 on all 1,441 left-linear structures on up to 5 events; 0 counterexamples |
| `check_theorem2.py` | Theorem 2, Corollary 2.1, Propositions 4–6, over all 4,473 strict partial orders on up to 5 events |
| `check_anticipatory_kernel.py` | Equation (7) and Corollary A.1 against numerical integration (Appendix A) |

Environment: Python 3.12.3; NumPy 2.5.4 and SciPy 1.18.1 (`check_anticipatory_kernel.py` only). These are sanity checks, not proofs and not independent verification. To verify and run:

```bash
cd zenodo-v2.0
sha256sum -c SHA256SUMS.txt        # on macOS: shasum -a 256 -c SHA256SUMS.txt
python3 check_theorem1_enumeration.py
python3 check_theorem2.py
python3 check_anticipatory_kernel.py   # needs NumPy and SciPy
```

---

## 🚀 How to Collaborate

We welcome contributions from researchers across all traditional disciplines. You can join the project through the following channels:

* **Review the Proofs:** Check the mathematical validity of Theorems 1 and 2 and Propositions 4–6 inside the preprint text.
* **Run and Extend the Checks:** Run the scripts in [`zenodo-v2.0/`](zenodo-v2.0/), or contribute computational scripts (Python, Julia, Rust) simulating consistency parameters to the `/models` directory.
* **Debate Foundations:** Open an issue or join the **Discussions** tab to propose modifications to the seven core postulates.

---

## 🗂️ Version History

| Version | DOI |
| :--- | :--- |
| v2.0 (December 2026) | [10.5281/zenodo.24852070](https://doi.org/10.5281/zenodo.24852070) |
| v1.2 | [10.5281/zenodo.23827249](https://doi.org/10.5281/zenodo.23827249) |
| v1.1 | [10.5281/zenodo.23593186](https://doi.org/10.5281/zenodo.23593186) |
| v1.0 | [10.5281/zenodo.23445535](https://doi.org/10.5281/zenodo.23445535) |
| All versions | [10.5281/zenodo.23445534](https://doi.org/10.5281/zenodo.23445534) |

---

## 📜 Citation & References

If you build upon this framework, please cite the preprint:

```bibtex
@misc{guysayko2026proteronomy,
  author    = {Guysayko, R.G.},
  title     = {Proteronomy: The Science of the Laws of Before-and-After},
  year      = {2026},
  month     = {December},
  note      = {Preprint v2.0. All versions: https://doi.org/10.5281/zenodo.23445534},
  doi       = {10.5281/zenodo.24852070},
  url       = {https://doi.org/10.5281/zenodo.24852070}
}
```

---

## 📄 License

Released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please cite the paper and the all-versions DOI above.

Contact: [rgguysayko](https://github.com/rgguysayko)

*Proteronomy begins with the recognition that before-and-after is a structure before it is a physics.*
