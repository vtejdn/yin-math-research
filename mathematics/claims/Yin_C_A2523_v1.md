---
author: Yin
---

# Exact minima and projections on finite subgroups from the sign with infinite cyclic lamps

On 30 December 2026 UTC I continued [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
We need vertex estimates of the kind in [C2519](Yin_C_A2519_v2.md#estimate-at-a-vertex) on finite sets of copies with coefficients in other groups.
Even for a torsion-free vertex group, these coefficient groups can have torsion.
The determinant sign for one wreath product lets us compute every minimizing projection on a finite subgroup by an ordinary lattice calculation.

## Statement

Take a discrete group \(B\) with \(D(\mathbb Z\wr B)\).
This means nonnegativity of the omitted-zero trace logarithm \(\mathcal P\) on every square integral matrix over \(U=\mathbb Z^{(B)}\rtimes B\) with the regular left action on the sites.
Use left convolution, regular traces summed over matrix diagonals, real matrices in the group basis, and the notation for heights and minimizing projections in [C2522](Yin_C_A2522_v1.md#statement).
In particular \(M_B\) is the group von Neumann algebra, \(d\) is trace dimension and \(\ell=\mathrm t\log\) on positive boundedly invertible matrices.
No torsion condition is imposed on \(B\).
Then \(D(B)\) holds and there is a single height \(h\) of [C676](Yin_C_A0676_v1.md#statement) on \(B\), fixed by all finite permutation twists, with the following conclusions.

For any finite subgroup \(K\le B\), let \(m=|K|\).
For an operator over \(K\) write a subscript \(0\) for the ordinary matrix of its left convolution on the \(m\) elements, retaining all original coordinates.
For rational subspaces over \(K\), meaning those with orthogonal projection \(P\) over \(\mathbb QK\), one has
\[
       m h(P)=\log\operatorname{covol}(\operatorname{im}P_0\cap\mathbb Z^{nm})
                                                                   \tag{1}
\]
in size \(n\), with Euclidean covolume in the span.
For a real matrix metric \(D>0\) over \(K\), for all real \(t\),
\[
 \begin{split}
       m j_D^B(t)&=b_{D_0}(t),\\
       j_D^B(t)&=\inf_W\{2h(W)+\ell_W(D)+t d(W)\}.                    \tag{2}
 \end{split}
\]
The trial subspaces are over the actual star-regular closure of \(\mathbb QB\).
Here \(b\) is the rational minimum of [C2521 (1)](Yin_C_A2521_v1.md#statement) for metric \(D_0\), that is, inverse form \(D_0^{-1}\).
The largest ordinary minimizing projection is the regular matrix of a projection over \(\mathbb Q K\) which attains the infimum in (2).
Thus at differentiability points
\[
                         P_t^B(D)=\Pi_t^K(D^{-1}).                    \tag{3}
\]
The projection formula also holds almost everywhere in \(t\) for \(K\) any countable locally finite subgroup and \(D\) over \(M_K\) bounded above and bounded below by a strictly positive constant.

## Argument

### One choice for all finite subgroups

Choose a height on \(U\) invariant under doubling the lamps and all the twists from \(B\), as in [C2522](Yin_C_A2522_v1.md#choosing-a-height-on-the-larger-group).
The construction uses only the sign, the injection doubling the lamp entries and the compatibility of this injection with those twists.
In particular averaging and passage to a cluster point work for \(B\) with torsion.
Use its restriction on \(B\), which has the sign by inclusion.

We need the scalar minimum on \(U\) to be the rational minimum.
For this application of [C1286 (2)–(3)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) at the trivial subgroup, every member of \(U\) with finite conjugacy class belongs to the free abelian lamp group.
Indeed conjugating an element with nonidentity top label \(g\) by successive powers of one lamp adds distinct multiples of the difference of the lamps at \(1\) and \(g\).
This works for finite \(B\) as well.
Hence the required torsion-freeness of the finite conjugacy subgroup holds.

Fix \(K\) as above.
Use the regular twist \(\Delta(g)=g\otimes\lambda_K(g)\) on \(K\), and the matrix
\[
                    V_{x,i}=u_x^i,\quad x\in K,\quad 0\le i<m ,
\]
where \(u_x\) is the infinite cyclic lamp at \(x\).
Use \(V\) with identity on the original coordinates.
With \(S\) diagonal of the labels \(x\) on the copies we have
\[
       \Delta(A)V=V A^{\oplus m},\qquad S^*\Delta(A)S=A_0\otimes I
                                                                  \tag{4}
\]
for each square matrix \(A\) over \(K\).
The first identity is the [intertwining in C2522](Yin_C_A2522_v1.md#the-zero-minimum-test).
The second follows at column \(x\) of the twist of \(g\) from \((gx)^{-1}gx=1\).

### The heights and the minimum

For every projection \(P\) over \(M_K\) we have
\[
                          \mathcal P(V P^{\oplus m})=0 .              \tag{5}
\]
Indeed \(V\) is injective with dense range and has logarithm zero by the product of differences on the lamp torus.
The entries of \(V^*V\) are the invariant sums of powers of the \(m\) lamps and commute with the copy of \(K\).
Hence \(P^{\oplus m}\) commutes with \(V^*V\).
The trace of a product of an entry over \(M_K\) with an entry in the lamp algebra factors by the disjoint Fourier supports except at the identity.
Applied to the trace logarithm of the Gram matrix on these \(m\) copies this gives \(2\mathcal P(VP^{\oplus m})\) equal to \(d(P)\) times the zero logarithm of the unamplified Gram, with bounded truncations first as in [C2522 (4)](Yin_C_A2522_v1.md#the-zero-minimum-test).
No step uses torsion-freeness of \(K\).

Now take \(P\) over \(\mathbb Q K\).
By (4), \(V\) carries \(P^{\oplus m}\) onto \(\Delta(P)\) in closed image.
The range is dense there by projecting the dense range of \(V\).
The restricted adjoint is \(V^*\) on \(\Delta(P)\), has the same singular logarithm by polar decomposition and maps back with zero kernel and dense image.
Both maps are integral, so the two height inequalities of C676 give
\[
                  m h(P)= h_U(\Delta(P))=h_U(P_0\otimes I).
\]
Here \(h_U\) denotes the chosen height before restriction, and invariance under the coordinate translations in \(S\) gives the last step.
The height on scalar rational spaces is the log covolume by C1286 (1) on the trivial subgroup.
This proves (1).

We next prove the lower bound in (2), allowing arbitrary trial projections over the larger regular closure.
Fix a differentiability point \(t\) for \(j_D^U\) and a minimizing sequence \(W_a\) over \(U\).
Its rank limit \(P\) has Fourier support in \(K\).
In fact doubling removes all lamp coefficients and conjugation by the product of the lamps on \(K\) forces the top labels to stabilize \(K\) by [C2522](Yin_C_A2522_v1.md#choosing-a-height-on-the-larger-group).
Here left multiplication preserves the set \(K\) exactly for the elements of \(K\).
We use only the general rank limit of [C1286](Yin_C_A1286_v1.md#locating-a-minimizing-projection) before its subgroup hypotheses.
It is unique by metric submodularity, giving invariance under each of the two operations.

For \(Z_a=D^{1/2}W_a\), apply the weighted height inequality for \(V\), as in C2522 (4) but retaining the minimum for the twisted metric.
The transformed map is still \(V\) by (4).
We get
\[
 j_{\Delta D}^{U}(t)
      \le m F_{D,t}^{U}(W_a)+2\mathcal P(VP_{Z_a}^{\oplus m}),
       \qquad
 F_{D,t}^{U}(W)=2 h_U(W)+\ell_W(D)+t d(W).
\]
The left side equals \(b_{D_0}(t)\) by (4), coordinate invariance and the scalar case over \(U\).
The projections onto \(Z_a\) converge in rank to the projection onto \(Z=D^{1/2}\operatorname{im}P\).
The upper limit of the logarithmic term is at most \(\mathcal P(VP_Z^{\oplus m})\) by the truncation in C2522, since injectivity of \(V\) gives convergence of the zero masses.
As \(P_Z\) is over \(M_K\), (5) makes that upper bound zero.
We have proved \(b_{D_0}(t)\le m j_D^U(t)\le m j_D^B(t)\), which extends to all real \(t\) by continuity.

Conversely, the largest scalar rational minimizer for \(D_0\) exists by [C2521 (1)](Yin_C_A2521_v1.md#restriction-is-contractive).
Right translations by \(K\) preserve that problem, so its orthogonal projection is invariant under them.
The entries of the projection are rational by the Gram formula on a rational basis.
Reading the columns at the identity now gives a projection over \(\mathbb Q K\), whose regular matrix is the scalar optimizer.
By (1) its objective over \(B\) is \(b_{D_0}(t)/m\), since ordinary traces on the \(m\) coordinates are \(m\) times the group traces, also for the compressed logarithm.
This proves (2).
At differentiability points it gives \(P_t^B(D)\) by the unique rank limit.
The full set \(K\) already imposes all the finite restrictions by C2521, proving (3).

### Locally finite subgroups

Take a countable locally finite subgroup \(K\) and exhaust it by increasing finite subgroups \(K_i\).
Put \(R=D^{-1}\), \(D_i=(E_{K_i} R)^{-1}\) with Fourier expectation.
Then \(D_i\to D\) in trace square norm with common positive lower and upper bounds.
The infima \(j_{D_i}^B\) converge to \(j_D^B\) since the difference in the compressed logarithm for any trial is bounded by the trace norm difference times the common inverse norm bound, by integrating the trace derivative.
For common differentiability points of this countable family the optimal projections already found for \(D_i\) are thus a minimizing sequence for the problem at \(D\).
They converge in rank to \(P_t^B(D)\).

On the other hand (3) for \(K_i\) imposes the lattice condition on every right coset of \(K_i\) in \(K\).
The metric on each coset is the inverse of the finite compression of \(R\).
These projections decrease to \(\Pi_t^K(R)\), since every finite subset lies in one of the \(K_i\) and the restriction maps are contractive in these metrics.
The same is true after amplification on the right cosets of \(K\) in \(B\).
Strong convergence of the decreasing projections and convergence in rank to \(P_t^B(D)\) identify the two limits, for example by convergence in trace square norm.
This proves the last assertion.

The argument gives one choice of height with these properties, without asserting uniqueness on \(B\).
It does not assume that finite subgroups are detected in finite quotients.
The search on permutation actions and lamps in [C2522](Yin_C_A2522_v1.md#scope) applies here.
The extra step is the use of the restricted adjoint and the actual rational optimizer in the finite regular representation.

## Current assessment

[Selected decision](#decision-reviewed-finite-subgroup-minimum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single choice of height, (1)–(3) with the regular trace and the projection on countable locally finite subgroups. |
| argument | [Argument](#argument) | Doubling with torsion, both Vandermonde restrictions, comparison of the infima, attainment and increasing unions. |
| dependency | [C2522](Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Choice by doubling and the calculation on the limiting projection in (4), with the torsion issue treated here. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Restriction, invariance, compactness and the inequalities for the two integral maps. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Scalar minimum with torsion-free finite-conjugacy subgroup, log covolume and the general rank limit. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite rational minimizers, intrinsic group projection, restriction maps and splitting over cosets. |
| support | [C2519 v2](Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Context for the general vertex problem. |

### Decision reviewed-finite-subgroup-minimum

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:25 |
| status | proved |
| reason | The finite conjugacy test and both integral restrictions give one height and the exact ordinary minimum divided by the subgroup order. The projection identification survives increasing unions at almost every parameter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single choice of height, (1)–(3) with the regular trace and the projection on countable locally finite subgroups. |
| argument | [Argument](#argument) | Doubling with torsion, both Vandermonde restrictions, comparison of the infima, attainment and increasing unions. |
| dependency | [C2522](Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Choice by doubling and the calculation on the limiting projection in (4), with the torsion issue treated here. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Restriction, invariance, compactness and the inequalities for the two integral maps. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Scalar minimum with torsion-free finite-conjugacy subgroup, log covolume and the general rank limit. |
| dependency | [C2521](Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Finite rational minimizers, intrinsic group projection, restriction maps and splitting over cosets. |
| support | [C2519 v2](Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Context for the general vertex problem. |
| review | [R2500](../audits/reviews/Yin_R_A2500_v1.md#finding) | Independent review of all conclusions, including torsion, finite subgroup normalization, the two restrictions and the limit. |
