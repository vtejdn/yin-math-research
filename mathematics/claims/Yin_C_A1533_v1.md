---
author: Yin
---
# Generic rank without tensor independence under a uniform condition on the central parts

To attain generic ranks it suffices to have commuting copies of each variable for which scalar polynomial zero sets have zero joint Brown probability.
Such copies exist over the center of the coefficient algebra under a uniform condition on the Brown measures there.
A lower bound on the central logarithmic potentials at each individual scalar suffices.
It need not be uniform in the scalar.

I obtained the result on 24 December 2026 UTC for Yin's [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
It removes the arithmetic assumptions of [C1530](Yin_C_A1530_v1.md#statement) for the rank assertion.

## Statement

Let \((A,\tau)\) be a von Neumann algebra with a faithful normal tracial state and \(M\subset A\) a unital von Neumann subalgebra.
Take bounded \(T_1,\ldots,T_b\) in \(A\) commuting with \(M\), \(b\ge1\).
Assume the algebras \(N_i=W^*(T_i)\) commute with each other for different indices and satisfy
\[
           E_M(a_1\cdots a_b)=\prod_i E_M(a_i)
                                      \qquad(a_i\in N_i),           \tag{1}
\]
where \(E_M\) is the trace preserving conditional expectation.
For \(b=1\) these conditions on different variables are empty.
For each nonzero projection \(p\in Z(M)\) let \(\mu_{i,p}\) be the Brown probability of \(p T_i\) in the corner \(p A p\) with normalized trace.
Suppose
\[
    \lim_{\epsilon\downarrow0}\sup_{p,\ w\in\mathbb C}
           \mu_{i,p}\{z:|z-w|\le\epsilon\}=0
                                      \qquad(1\le i\le b).            \tag{2}
\]
It suffices for (2) that for each fixed \(w\in\mathbb C\) and \(i\) one has
\[
                \inf_p \int\log|z-w|\,d\mu_{i,p}(z)>-\infty .         \tag{3}
\]

Use ranks from traces summed over matrix diagonals.
For rectangular polynomial matrices \(P\) in central variables with coefficients in the affiliated algebra \(U_M\), without commutation required among the coefficients,
\[
               \operatorname{rk}P(T)
                 =\max_{w\in\mathbb C^b}\operatorname{rk}P(w).         \tag{4}
\]
The same conclusion holds for finite matrix rational expressions using actual affiliated inverses and no adjoint operation on the variables, provided they are defined at some commuting affiliated substitution commuting with the coefficients in a trace preserving finite enlargement.
They are then defined at \(T\) and at almost every point under every scalar probability giving zero mass to proper polynomial zero sets.
The maximum is over points of definition.

## Argument

### Fixed scalar bounds

The Brown laws are all supported in \(|z|\le\|T_i\|\) by [C1505 (6)](Yin_C_A1505_v1.md#a-decreasing-determinant-increment) on the scaled operator.
If (2) fails there are shrinking disks with masses at least a fixed positive number and, on a subsequence, centers tending to some \(w\).
These disks lie in disks about \(w\) of radius tending to zero.
The rest of the logarithmic integrand at \(w\) is bounded above uniformly by compact support.
This contradicts (3).

### Commuting copies

For any finite number of copies take the algebraic tensor product of \(M\) and one copy of \(N_i\) for each pair \((j,i)\) of copy number and coordinate.
Give it the functional
\[
      m\otimes\bigotimes_{j,i}a_{ji}
                      \longmapsto
          \tau\left(m\prod_{j,i} E_M(a_{ji})\right) .                 \tag{5}
\]
The expectations in this product are central by commutation with \(M\).
The functional is a tracial state with bounded left and right actions of each factor in its trace Hilbert space, of operator norms at most the original norms.

Indeed approximate (5) on any finite list of words by partition models as in [C1530](Yin_C_A1530_v1.md#passage-to-the-original-trace).
For a finite central partition \((p_l)\) take on each \(p_l\) the product of the normalized restrictions of \(\tau\) to \(M\) and to the named factors, meaning \(a\mapsto\tau(p_l a)/\tau(p_l)\) on each.
These are tracial states since \(p_l\) commutes with the factors.
Sum the products with weights \(\tau(p_l)\).
Their limits under refinement are (5) by simple function approximation of the central expectations in trace square norm and telescoping the products.
Thus positivity, traciality and the squared norm bounds on both actions pass to (5).

Use the tracial Hilbert space construction as in [C844](Yin_C_A0844_v1.md#which-germs-occur).
After quotienting by the zero seminorm and completing, the left actions generate a finite von Neumann algebra with faithful normal tracial vector state.
The commuting right actions have the same cyclic vector, so it separates the left algebra, and the trace identity extends from the dense algebra by separate weak operator continuity of the vector pairings.
Each factor embeds normally since its faithful trace is preserved, which gives preservation of suprema of increasing bounded positive nets by faithfulness.
For each fixed copy the joint trace on \(M\) and that tuple agrees with the original trace by (1).
The algebraic products then have identical trace inner products and multiplication.
Thus each such generated von Neumann algebra identifies normally with the original one generated by \(M,T_1,\ldots,T_b\), by the unitary identification of the tracial Hilbert spaces on that dense algebra and intertwining of left multiplication.
This identification preserves affiliated operations and ranks by spectral calculus and polar decomposition.

### Polynomial zero sets

Use [C1510](Yin_C_A1510_v1.md#statement) for the joint Brown probability \(\nu\) of all coordinates in all copies.
Its rectangle masses are the traces of products of the coordinate Brown projections, since the projections belong to the separate commuting factors and the individual splittings are preserved by trace preserving embeddings.
For a coordinate \(i\) in the original algebra write \(P_i(B)\) for its Brown projection.
Since a central \(p\) of \(M\) commutes with \(N_i\), the coordinate Brown projection on \(p\) is \(pP_i(B)\) by the splitting under intertwiners.
Hence
\[
                        \tau(pP_i(B))=\tau(p)\mu_{i,p}(B).
\]
If \(B\) lies in a disk of radius \(\epsilon\), (2) gives \(E_M(P_i(B))\le\delta(\epsilon) I\), where \(\delta(\epsilon)\to0\) is the largest of the suprema in (2).
Indeed test the central expectation on its spectral projections in \(Z(M)\).

For any one of the coordinates, any such \(B\), and any Borel condition \(C\) on the other coordinates, (5) now gives
\[
                  \nu(B\times C)\le
                       \delta(\epsilon)\nu(\mathbb C\times C).
\]
This holds first on rectangles in the remaining coordinates by multiplying the positive central expectations, then on finite disjoint unions and by monotone classes on all Borel sets.

A nonzero scalar polynomial vanishes with probability zero under this law and all its coordinate marginals.
Induct on the number of coordinates in use.
Outside a null set of the other coordinates at least one coefficient in the last variable is nonzero.
Thus there are at most \(d\) last-coordinate roots, for \(d\) the degree in that variable.
Partition a square containing the last coordinate support into finitely many Borel cells of diameter at most \(\epsilon\).
Use rectangular half-open cells with the outer endpoints included where needed, each a countable union of compact sets.
For each cell take the condition on the other coordinates that the last polynomial be nonzero and have a root in that cell.
This is Borel by projecting the zero set with the last variable restricted to each compact piece, then intersecting with the coefficient condition.
At most \(d\) of these events occur together.
The preceding measure comparison bounds the total probability of zeros by \(d\delta(\epsilon)\) plus the null exceptional probability.
Letting \(\epsilon\) tend to zero proves the assertion, starting with nonzero constants.

### Interpolation

Apply the [operator interpolation argument of C1512](Yin_C_A1512_v1.md#operator-interpolation).
For \(s\ge1\) use as many copies as there are monomials of total degree less than \(s\).
Their square evaluation matrix has determinant a nonzero polynomial in the coordinates, by scalar interpolation.
Its evaluation has no Brown mass at zero by [C1511](Yin_C_A1511_v1.md#statement) and the zero set calculation.
Hence it is an affiliated unit, since an invariant kernel would contribute its trace as Brown mass at zero.
The adjugate formula makes the evaluation matrix invertible over the affiliated ring.
All point ranks in C1512 (4) are the original rank at \(T\) by the identifications following (5).
Thus the finite coefficient list estimate there, divided by the number of copies as \(s\to\infty\), gives (4) by C1512 (3).
The [rational expression argument](Yin_C_A1512_v1.md#affiliated-inverse-operations) uses only polynomial ranks, their universal upper bound, almost everywhere scalar maximality and block elimination.
All three rank inputs now hold, proving the last assertions.

## Current assessment

[Selected decision](#decision-reviewed-central-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:24 |
| status | open |
| reason | The central copy construction, joint probabilities and rank interpolation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic polynomial and rational ranks for commuting coordinates with conditional independence and uniformly diffuse Brown laws on the central parts. |
| argument | [Argument](#argument) | Construct commuting copies over the coefficient center, exclude all polynomial zero sets by small cell bounds and apply operator interpolation. |
| support | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Tracial Hilbert space construction with bounded polynomial actions. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support and invariant kernel masses. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Brown projections and joint probabilities preserved on commuting positions. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Polynomial spectral mapping for the evaluation determinant. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Interpolation estimates, universal rank bound and rational transfers. |
| support | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Finite partition approximation method. |

### Decision reviewed-central-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:26 |
| status | proved |
| reason | I accept the proof after checking the common coefficient algebra of the copies, the cell estimate for the joint law and the scalar and affiliated interpolation steps against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic polynomial and rational ranks for commuting coordinates with conditional independence and uniformly diffuse Brown laws on the central parts. |
| argument | [Argument](#argument) | Construct commuting copies over the coefficient center, exclude all polynomial zero sets by small cell bounds and apply operator interpolation. |
| support | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Tracial Hilbert space construction with bounded polynomial actions. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support and invariant kernel masses. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Brown projections and joint probabilities preserved on commuting positions. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Polynomial spectral mapping for the evaluation determinant. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Interpolation estimates, universal rank bound and rational transfers. |
| support | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Finite partition approximation method. |
| review | [R1492](../audits/reviews/Yin_R_A1492_v1.md#finding) | Independent inspection of the central diffuseness criterion, commuting copies and both rank assertions. |
