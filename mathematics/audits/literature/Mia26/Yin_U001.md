---
author: Yin
---

# Explicit incidence data do not yet supply a collected group-ring tuple

<a id="mia26-u001"></a>
## Source and bounded inspection

The source is Y. T. Miah, *Hadamard Designs and Incidence Repair for Kaplansky's Direct-Finiteness Problem*, the fixed [19 October 2026 Zenodo record](https://zenodo.org/records/23485436).
The [37-page PDF](../../../literature/pdf/Mia26.pdf) was identified by its title, author and page count; printed pages match PDF pages.
This bounded source check on 2 December 2026 read the final selection and realization passages in Section 8, pages 21–24, and the witness-support qualification in Appendix D on page 36.
The preceding incidence, probability and geometry proofs were not fully audited.
The official source ZIP's file inventory and the root and supplement README files were inspected; its verifier and finite certificate data were not executed or audited, and no Lean code was inspected.
This record judges whether a concrete input is ready for an exact group-ring computation, not the correctness of the whole existence theorem.

<a id="realization-boundary"></a>
## What is explicit and what still requires selection

The source states an explicit characteristic-three incidence input with 6654 signed letters, root degree 93 and maximum graph degree 325.
These quantities concern the finite design and graph degrees, not the collected support of a group-ring factor.
The supplement's threshold \(m\ge925\) checks finite-size turn domination only.
Its README explicitly distinguishes that threshold from a computed final group presentation.

Section 8.2, page 22, defines a finite test on matching tuples: girth, component diameters, and exclusion of a fixed bounded-path system.
Proposition 8.2 asserts existence of a passing tuple for every sufficiently large replication parameter.
The paragraph following Remark 8.3 makes selection algorithmic by enumerating the parameters and compatible matching permutations and taking the first passing tuple.
The source describes this as terminating without a practical complexity bound.
It does not print that selected parameter, matching tuple or its resulting complete presentation.
Accordingly this prescription is not a ready small instance for the present computation budget.
No matching enumeration was started here.

For a selected tuple, Section 8.3, page 23, forms the cone complex and lets \(A',B'\) be the complete components of the two roots.
It defines path labels \(g_x,h_y\) in the resulting actual fundamental group.
Theorem 8.5 then states
\[
 a=\sum_{x\in A'}\sigma(x)g_x,\qquad
 b=\sum_{x\in A'}g_x^{-1},\qquad
 c=\sum_{y\in B'}h_y^{-1},
 \qquad ab=1,\quad ac=0,\quad c\ne0
\]
over the prime field.
The positive sign in this \(b\) differs from the negative sign in MD26, Proposition 7.11.
The general fixed-lift criterion [C39 v3](../../../claims/Yin_C_A0039_v3.md#statement) could be applied to either actual tuple, but the specialized occurrence formulas in [L62](../../../ledger/Yin_L_A0062_v1.md#what-the-actual-occurrence-lifts-supply) must not be copied without this sign change.
Here an occurrence lift \(A=P_+-P_-\), \(S=P_++P_-\), would have \(B=S^*\) and residual \((1-AS^*)/p\).

Theorem 8.5 describes a spanning-tree presentation from the selected graph, with relators given by its non-tree cycles.
It supplies no explicit list for one selected successful graph in the inspected passages.
Page 24 and the application paragraph on page 36 emphasize that different vertices can give equal group elements and that coefficients must be collected.
Root protection identifies the identity fiber only; it does not establish distinctness of the remaining labels or preservation of their occurrence signs after collection.

<a id="package-boundary"></a>
## Official supplement scope

The published archive is [Miah_Hadamard_Designs_Source.zip](https://zenodo.org/api/records/23485436/files/Miah_Hadamard_Designs_Source.zip/content) in the same fixed Zenodo record.
The inspected inventory contains the manuscript sources and PDF, two README files, the finite input files `supplement/data/characteristic_three.json` and `supplement/data/hadamard_matrices.json`, a verifier, and recorded verification summaries.
The record contains a 797107-byte source ZIP and a 653810-byte PDF.
The ZIP was inspected in memory for its inventory and README content; no construction or third-party program was run or retained as an adopted computational result.

The root README states that no final matching or group presentation is computed by the verifier.
The supplement README separately states that it does not enumerate the final matching or decide equality in its group.
Its finite checks concern incidence reconstruction, inverse pairing, repairs, reservoirs, pools, Hadamard identities, spectral margins and numerical arithmetic bounds.
A successful recorded check of those inputs is therefore not a verified list of distinct group labels, collected factors or a product partition for an actual torsion-free realization.
No concrete executable tuple was identified in this declared inspection scope.
This is not a claim that no such tuple exists or can ever be computed.

<a id="computation-gate"></a>
## The missing native data and the first exact check

To select an actual input for the existing transfer tests, the following objects remain missing:

- A specified successful matching realization, its roots and complete labelled edges, together with the actual group presentation and a certificate that this particular realization meets the torsion-free/root-protection hypotheses.
- Root-component path words, verified equalities and distinctions among their actual group values, and the resulting collected coefficient lists for \(a,b,c\).
- A complete product partition, or sufficient certified same-product relations, for \(ab\) and \(ac\); further products needed by a selected lift test must likewise be determined in this group.
- Fixed integral coefficients for \(A,B,C\), actual collected residuals \(D=(1-AB)/p\) and \(F=AC/p\), and sizes small enough to select a bounded exact calculation.

Once these data exist, the first check is the actual modular identities and nonvanishing, followed by integral coefficient collection for \(D,F\).
This would distinguish a real C39 input from a formal signed occurrence expression.
For [C93](../../../claims/Yin_C_A0093_v1.md#statement), one instead needs the actual collected left/right labels and their verified equal-product partition before constructing its rational coefficient matrix.
No such matrix was constructed here.
The [C26 occurrence-lift obstruction](../../../claims/Yin_C_A0026_v2.md#the-witnesses-in-mghirbi-douglas-section-75) is not bypassed merely by using a smaller alphabet or renaming incidence data as supports.
The present finding supplies no qualifying reopening input for the paused S9 route.


<a id="finite-population-turn-interface"></a>
## Additional finite-population and signed-dart interface

A bounded additional reading on 2 December 2026 inspected Definition 2.1 on page 5, Section 4.3 and Lemma 4.2 with equations (4.12)–(4.17) on pages 11–12, and the complete signed-dart proof of Lemma 8.4 on page 23, in the same fixed PDF edition described above.
The preceding incidence-construction proof, numerical finite certificate and probabilistic or geometric realization proofs were not newly audited.

For \(n=mN_0\) and \(f=F_0/N_0\), the admissible finite interface (F2) gives each one-letter pool size \(mF_0+O(C_{\rm aff})\), with absolute error at most \(C_{\rm aff}\), and exact inverse-pool matching balances.
Condition (F3) bounds each reduced two-letter candidate count in each of \(A_m^+,A_m^-,B_m\) by \(mF_0\Theta(t,u)\).
Condition (F4) supplies a positive vector \(\phi\) and \(\Lambda<1\) with \(\Theta^{\circ2}\phi\le\Lambda\phi\).
The denominator mF0 in the candidate-count bound is the leading pool size, not automatically the actual finite pool size.
Section 4.3 uses the explicit leading kernel, fixed additive candidate-count errors and a strict inflation margin to obtain (F3)–(F4).
Remark 4.3 allows root or reservoir types with zero limiting frequency while retaining positive multiplicities in each sufficiently large finite population.
These are the precise hypotheses available for a further finite-population applicability argument; no selected matching is thereby supplied.

Lemma 8.4 pairs the actual darts \((x,y,t)\) and \((x\cdot t,y\cdot t,\iota(t))\) in complete components.
The actual path-label identities preserve \(g_xh_y^{-1}\), while the A-color sign reverses, proving the displayed integer signed-dart sum.
This proof does not require distinct labels of different vertices or distinct product labels of different simultaneous-step components.
The subsequent modular reduction and the root-protection hypothesis in Theorem 8.5 have their previously recorded scope; this additional reading does not extend them to arbitrary complex reweightings or certify the entire realization theorem.
