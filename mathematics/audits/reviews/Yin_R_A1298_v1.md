---
author: Yin
---

# Independent review of logarithmic filtrations on a graph of groups

## Finding

At 2026-12-23T02:00 UTC I independently reviewed for Yin the [C1345 v1 candidate](../../claims/Yin_C_A1345_v1.md#decision-initial) registered at 2026-12-23T01:55 UTC.
I worked in an isolated agent context, with no role in proof development or repair.
I received the candidate, its necessary inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed my findings from the statement, argument and mathematical inputs before consulting the reviews of the dependencies, including the separate review of C1344.
I received no proposer discussion, defense or earlier review of this claim.

The single graph conclusion and the implication for rank filtrations follow.
For (1) the proof covers all the indicated paths **when every vertex entry sequence, including each group label, belongs to its specified ring**.
The wording leaves a second reading of the scalar coefficient case under which (1) is false.
I cannot endorse the moving assertion without the membership qualification.
This finding concerns the transfer criterion alone and gives no Task completion verdict.

### A necessary qualification in the moving assertion

The [moving hypotheses](../../claims/Yin_C_A1345_v1.md#a-sequence-of-graphs) place the group labels in the respective groups.
The sentence beginning “Let \(B_j\)” attaches ring membership to the more general bounded entries and the next sentence explicitly requires it for scalars.
If the first alternative allows arbitrary group labels, the vertex equations need not be matrices over \(\mathscr R_J\).
The second vertex hypothesis then gives no bound for \(X_1\) in (3).

For a counterexample to that reading, take \(L\) to be the bounded elements and a graph with one vertex and no edges at each site.
Start with \(q_1=2\) and choose \(q_{j+1}\) a multiple of \(q_j\) greater than \(4\pi q_j e^{q_j^2}\).
Set \(\theta=\sum_{h\ge1}1/q_h\) and \(\alpha=e^{2\pi i\theta}\).
The fractional part of \(q_j\theta\) is the positive tail \(q_j\sum_{h>j}1/q_h<2q_j/q_{j+1}\).
Hence \(0<|1-\alpha^{q_j}|<e^{-q_j^2}\).

Use the cyclic group of order \(q_j\) with generator \(g_j\) and the ring of constant complex scalars.
It is closed under matrix relative inverses, and its projections in size \(n\) have integer dimensions from zero to \(n\).
Every matrix over it has a fixed finite omitted logarithm.
There are no incidence conditions.
The two length-zero terms in \(B_j=1-\alpha g_j\) have fixed scalar coefficients and unitary labels.
The regular cyclic shift has each \(q_j\)-th root of unity once as an eigenvalue, with trace weight \(1/q_j\).
Thus there is no kernel and
\[
  \mathcal P_{G_j}(B_j)
    =q_j^{-1}\log\left|\prod_{\zeta^{q_j}=1}(1-\alpha\zeta)\right|
    =q_j^{-1}\log|1-\alpha^{q_j}|<-q_j .
\]
This violates the zero class in (1).
The sequence of generators is outside the chosen ring.
If the words “or more generally” carry the ring condition back to all group labels, this example is excluded and the following checks establish (1) at precisely that scope.

### The two row systems and the logarithmic estimate

The right coset decomposition in C373 v3 preserves the spectral calculus, norms and group trace, also on matrices.
The edge rings therefore inherit both vertex tests.
Matrix relative inverses give supports and kernels, and the support of a row of two projections gives the join.
Complements give meets.
Extending addition by zero gives that same row, so the second vertex test covers the addition hypothesis of C1344 as well as each bounded measurement.
Changing representatives off a set in \(\omega\) permits actual projections and all simultaneous identities needed for a finite list.

In C1287 the centered edge factors vanish on private inputs and switch incidences on edge inputs.
In a product compressed to one base block, a switch forces a positive length closed path.
At an immediate reversal the intervening centered vertex entry is within the same incidence block.
Edge multipliers preserve its zero subgroup expectation by bimodularity.
For a loop, continuing in the same direction uses distinct incidences.
Thus the reduced path rule of C839 gives zero base expectation, including coincident edge images.
For infinite graphs any relation among finitely many words uses only finitely many relators, which fit with the words and connecting tree paths in a finite subgraph.
Separate normality extends the trace test from group polynomials to bounded von Neumann coefficients.
These steps use no commutativity, torsion condition or determinant sign.

For \(n>0\) normalize the trace by \(n\) in BBL21 (3.7).
At \((-s+i\varepsilon)I\) the conditional resolvent for \(W^*(\mathcal B,A_i)\) tends in norm to \(-E_i(R)\), whose negative is bounded below by \((\|T\|+s)^{-1}I\).
Consequently \(H_i=E_i(R)^{-1}-A_i\) lies in the base.
Inverse order gives \(H_i\ge sI\).
Bimodularity gives \(E(A_iR)=I-H_iC^{-1}\) in this order, hence \(H_1+H_2=C+sI\) and \(H_i\le C\).
With the original sum trace, the derivative of the logarithmic expression in C1287 (3) is \(\mathrm t(C^{-1}(H_1'+H_2'-C'))=\mathrm tR\).
Scaling by \(s\) at infinity fixes the integration constant.
Increasing both shifts to \(C\) costs at most \(n-s\mathrm t(C^{-1})\) by inverse order and the initial inverse expectations.
This proves (2) even for a diffuse base.
The fixed input sizes and the norm hypotheses bound \(\log(1+\|T\|)\) by a constant plus a fixed sum of multiples of the positive log norms, so its class is zero.

### Flags, order and the omitted kernel

The vertex and edge lattices admit all block signs and every block diagonal trial splits over the corresponding smaller lattices.
C1344 therefore splits the largest optimizers, including ties.
Conjugating by \(u_e\) puts the terminal metric in the initial edge von Neumann algebra and the terminal projection in the initial representation of the edge ring.
Agreement at the two incidences now gives the same two projections for the edge calculation.
The private contribution cancels exactly for \(X_2\), which vanishes there.
Thus (3) uses a common flag even if the private trial is nonscalar.
For each interval the two ranks are sums of rational dimensions minus dimensions of intersections with the respective kernels.
Only finitely many such identities and equalities of projections must hold simultaneously.

At each relevant site the closure of the stacked image lies in the direct sum of the closures of the two images.
The restricted kernel has dimension at most \(\nu_j\), giving (4).
For \(b>0\) choose ordered representatives for the finitely many endpoints with the prescribed extreme values.
Strict order of classes gives strict order on a common set in \(\omega\).
With successive lengths \(\Delta_{h,j}\), (2) and (3) bound \([\ell(T+sI)]\) below by
\[
 \left[\sum_h \Delta_{h,j}(r_{1,h}+r_{2,h}-d_h)\right]
       \ \ge\ [-\nu_j(-\log s_j)] .
\]
The right inequality holds before taking classes by (4).
The calculation in the quotient uses only rational multiples of interval lengths.
For \(b=0\) convexity and \(0\le\nu_j\le n\) give the same conclusion.
Thus (5) allows arbitrary variation of \(\nu_j\).

The regularized logarithm with the kernel removed is bounded above by \(n\log(1+\|T\|)\) and decreases at each site to \(2\mathcal P(Z_j)\).
If the limit were minus infinity on a set in \(\omega\), properness of \(L\) would give a positive sequence \(c_j\) of strictly positive class.
On that set we could choose \(s_j\) making each regularized value smaller than \(-c_j\), contradicting (5).
For finite limits the sitewise choices within one transfer the zero class to the limit.
This also covers the zero matrix, with empty systems immediate.

### Elimination and fixed groups

Under the stated qualification all vertex equations, including endpoint products and length-zero terms, use the appropriate rings.
The equations for \(y_l,z_l,y_{l-1},\ldots,z_1\) evaluate each word from the right without reordering factors.
A reverse row becomes \(u_e z-y\) under the forward output rotation.
This preserves the Gram matrix, and undoing the rotation leaves a unit triangular auxiliary pivot.
Its logarithm and those of the shears vanish by HS07.
The pivot inverse is a finite polynomial in its strictly triangular part.
The positive parts of the logarithms of the shear norms and inverse norms lie in \(L\) by fixed size, the norm hypotheses and convexity.
The C726 (4) errors are bounded by these costs times the fixed input size even for singular matrices.
The Schur complement is the original padded matrix and padding changes only zero singular values.

For fixed graphs the regular closures contain every group label and the field.
C399 v4 (8) gives the required finite lists separately at each vertex and C516 (1) gives finiteness for the bounded regular matrices.
An upper metric bound with bounded logarithm is uniform on a set in \(\omega\), which suffices for the fixed incidence hypothesis.
Every constant matrix uses finitely many paths, giving individual determinant class without a common graph denominator.
For \(k=\mathbb C\), compression of \(I-p+e^{-j}p\) gives the limiting intersection dimension after dividing the negative trace logarithm by \(j\).
A strict gain at an ordinary slope \(\alpha\) gives a gain of positive class at \([j\alpha]\).
This applies to fixed trials separately and identifies the two unique ordinary optimizers outside their finite exceptional sets.
These are exactly the incidence hypotheses for the graph conclusions of C399 v4.

### Sources and limits

I found the source identifications adequate at the uses checked.
I used the recorded source inspections for BBL21, arXiv v2 equation (3.7), HS07 Proposition 2.24, bounded multiplicativity and the trace derivative in FK52, and regular inverses in JZ19 Sections 3–4.
I did not re-audit the original source proofs.
I checked the relevant unchanged inputs against [R1297](Yin_R_A1297_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1238](Yin_R_A1238_v1.md#finding), [R793](Yin_R_A0793_v1.md#finding), [R677](Yin_R_A0677_v1.md#finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
For the metric calculation, regularization and fixed logarithms I also checked the corresponding parts of [R681](Yin_R_A0681_v1.md#finding), [R458](Yin_R_A0458_v1.md#finding) and [R459](Yin_R_A0459_v1.md#finding).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1345_v1.md#decision-initial) | Open revision dated 2026-12-23T01:55 UTC and its input list. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1345_v1.md#statement) | Both graph assertions, rank implication and counterexample to unrestricted moving group labels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1345_v1.md#argument) | Whole argument including (2)–(5), the required ring membership, singular elimination and fixed specialization. |
| [Finding](#finding) | [C1344](../../claims/Yin_C_A1344_v1.md#statement) | Ordered flag, volume and measurement formulas, block signs, fixed regular rings and projection limit. |
| [Finding](#finding) | [C1344 proof](../../claims/Yin_C_A1344_v1.md#argument) | Metric changes, finite attainment and sums, rank estimate and leading order applied here. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, norm and spectral calculus on subgroups. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence placement and freeness for bounded entries. |
| [Finding](#finding) | [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Regularized sum identity with the full base. |
| [Finding](#finding) | [C1287 equations](../../claims/Yin_C_A1287_v1.md#two-inputs-per-traversal) | Both crossing orientations and auxiliary pivot. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity for the generated algebras. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Invertible triangular pivots and shears with sum traces. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Equation (4) on both sides of a singular square matrix. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Path conventions and reduction with centered returns. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Generic agreement and applicability of conclusion 1. |
| [Finding](#finding) | [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Fixed projection traces over the regular closure of a group ring. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Logarithmic tails of fixed regular matrices. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Trace derivative, regularization and integration constant. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Quotient change of metric used in C1344. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity on bounded supports. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and matrix support projections. |
