---
author: Yin
---

# Rank constraints on integral circuits with an acyclic part in each set of sites

I developed this argument for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
In a circuit computing a divided residual, multiplication by the modulus can occur just at the output.
The other gates may have ordinary integer coefficients.
In the free rank maximum of [C2508](Yin_C_A2508_v1.md#statement) one can change scales at an incidence separately in its two image calculations.
This allows the estimates to apply to the graph of the gates themselves, even when elimination gives a dense matrix.

## Statement

### Ordinary coefficients with a local order

Use the notation and hypotheses of [C2508 (1)](Yin_C_A2508_v1.md#perturbations-on-sets-of-bounded-size), with a division ring \(D\) containing \(\mathbb C\) centrally, \(N\) sites, input and output sizes \(n_v,m_v\) and member sizes all at most \(b\).
Let \(\Lambda\subset D\) be a fixed finitely generated additive subgroup.
Keep the finite list of possible diagonal terms \(X_v\), the integer \(q>0\), the free generators \(u_{vC}\) at incidences and the greatest normalized Sylvester rank extending ordinary rank on \(D\).
Allow
\[
  \widehat T_{vv}=a_v=X_v+qY_v,\qquad
  \widehat T_{vw}=\sum_{C\ni v,w}
           (A^C_{vw}+q B^C_{vw})u_{vC}u_{wC}^{-1}
                           \quad(v\ne w),                             \tag{1}
\]
where the entries of \(A^C,B^C,Y_v\) belong to \(\Lambda\), with the diagonal blocks of \(A^C,B^C\) zero.
In each member \(C\) require an ordering \(\ell_C\) of its sites increasing along every arrow \(w\to v\) with \(A^C_{vw}\ne0\).
The orders need not agree across members.
Then for every \(\delta>0\) and all sufficiently large \(q\) depending only on the fixed data and \(\delta\),
\[
                       r(\widehat T)\ge\sum_v r(X_v)-\delta N .       \tag{2}
\]
No degree, height or total member count bound is required.

Now let \(D\) be a unital complex \(*\)-division subring of the affiliated ring of a von Neumann algebra with a faithful normal tracial state.
For the unlabelled matrix \(T\) keep \(a_v\) and allow \(T_{vw}=A_{vw}+qB_{vw}\) off the diagonal over the same lists of coefficients, requiring a **single** site order increasing on all arrows of \(A\).
With ordinary rank over \(D\), equivalently trace rank with the sum trace, take
\[
                        r(T)\le\sum_v r(X_v)-\gamma N                 \tag{3}
\]
for fixed \(\gamma>0\).
Use the simple graph with an edge between distinct sites whenever either actual block is nonzero.
Choose \(L\ge1\) integral with \(5b/(L+1)<\gamma/4\) and put \(K=2L+1\).
For each fixed integer \(R\ge3\), when \(q\) is sufficiently large, there are disjoint induced subgraphs covering at least \(\gamma N/(2b)\) sites, each connected after any one vertex deletion, of sizes and edge counts
\[
               R\le h\le K(R-1),\qquad e\ge h-1+(h-2)/(K-2).           \tag{4}
\]

### The circuit graph

In this spatial setting fix a matrix \(X\) over \(D\) of size \(m\)-by-\(n\) and rank \(a>0\).
For \(s\) copies of the input let
\[
           Y=U P^{-1} V,\qquad
           T=\begin{pmatrix}X\otimes I_s&qU\\-V&P\end{pmatrix},       \tag{5}
\]
where \(P\) is unit lower triangular of size \(l\) and the entries of \(U,V,P\) lie in a fixed \(\Lambda\) containing one.
Take \(s\) sites for the copies and \(l\) sites for the gate positions.
If \(l\le c s\) and
\[
                        r(X\otimes I_s+qY)\le\alpha s,\qquad
                                  0\le\alpha<a,
\]
with fixed \(c,\alpha\), (4) holds on the simple graph of (5) with \(b=\max(m,n)\) and \(\gamma=(a-\alpha)/(1+c)\).
The covered sites number at least \((a-\alpha)s/(2b)\).
This sharper count uses the actual deficit before dividing by the site count.

This includes circuits of \(O(s)\) signed binary additions and counted copies with one left multiplier per wire in a fixed finite set over \(D\).
It also applies to scalar integral circuits computing the coefficient matrices of \(Y=\sum_i A_i\otimes Y_i\) for a fixed finite list \(A_i\in M_{m,n}(D)\), using a bounded multiple of the gate count plus \(O(s)\) positions.
In particular one can take fixed group labels when the complex group ranks are integral.
The graph constraint allows circuits with many overlapping short cycles.

## Argument

### Incidence images and deletion

In [C2508 (5)](Yin_C_A2508_v1.md#incidence-variables-and-the-free-rank) use the local coordinates \(x_{vC},y_{vC}\) of lengths \(n_v,m_v\) in the frame of the member and multiply both by \(u_{vC}\) in the frame of the site.
Within each frame use the following equations, writing \(F^C=A^C+qB^C\).
At a site impose equality of its \(x\) copies to a reference copy \(x_v\), then \(a_v x_v+\sum_{C\ni v} y_{vC}=0\).
At a member impose
\[
                        y_{vC}=\sum_w F^C_{vw}x_{wC}\quad(v\in C).
\]
As before, elimination by unit pivots gives (1).
The same gauge and incidence calculation applies since only the local matrices changed.
In detail, for a trial right subspace \(W_{vC}\) on each input pair, subtract from \(\sum_{v,C}\dim W_{vC}\) the sum of the local image dimensions on the direct sums of incident spaces, omitting the letters at this step.
The maximum is \(\sum_v n_v-r(\widehat T)\), adding the separate nullities of isolated sites to the objective.

The [deletion argument of C2508](Yin_C_A2508_v1.md#removing-members-and-sites) still applies.
Indeed at a member the image contains the sum of the vertical fibers \(\{y:(0,y)\in W_{vC}\}\) in the separate output slots.
Equality forces a product space at each incidence because the diagonal block of \(F^C\) vanishes.
The deleted \(y\) can be taken zero for all previously permitted common \(x\)'s.
The sum of the excess dimensions of these images over the vertical sums is at most \(bN\) in a maximizing trial by C2508 (6).
Thus one may retain at most \(bN\) members without increasing rank, then compress away sites of degree greater than \(d\), at cost at most \(b^3N/d\) from the comparison sum.
The induced orders on the retained parts suffice.

### Rescaling the same trial at its two ends

Now assume degree at most \(d\).
Set \(t=1/(4b)\).
Use \(x'=q^t x\) and leave \(y\) unchanged at each incidence.
This is a bijection on trials preserving their dimensions.
Multiply the site rows by \(q^t\) to get the equalities in \(x'\) and the final row
\[
                         a_v x'_v+q^t\sum_{C\ni v} y_{vC}=0.           \tag{6}
\]
At a member the coefficient on \(x'\) has acquired a factor \(q^{-t}\).
Number the ordered sites there from zero to \(|C|-1\) and set \(s_v=2t\ell_C(v)\) within this member.
Multiply its output block at \(v\) by \(q^{s_v}\) and its input pair at \(w\) by \(q^{-s_w}\).
This gives
\[
          y_{vC}-\sum_{w\in C}
           \left(q^{s_v-s_w-t} A^C_{vw}
                     +q^{1+s_v-s_w-t} B^C_{vw}\right)x'_{wC}=0.       \tag{7}
\]
The output multiplication is invertible.
The input multiplication preserves each trial subspace in the new coordinates since the scalar is central and nonzero.
Thus the dimension of this local image is unchanged, and the same trial can be used in (6) without the member multipliers.
This is a change inside the maximum for the freely labelled problem.

In the first term of (7) every present exponent is at least \(t\), and in the second every exponent is at least \(1-(2b-1)t>0\).
There are only finitely many possible exponents.
All entries of the maps in (6) and (7) are in a fixed finite-dimensional complex space, regardless of \(q\) and the integers in the coefficients.
The [bounded basis approximation in C2508](Yin_C_A2508_v1.md#restricting-the-bases-in-5) therefore applies to the rescaled maps with any desired loss per site.
The size bounds are unchanged and there are at most \(1+2d\) input and output spaces per site on average.

The [coordinate choice proof in C2507](Yin_C_A2507_v1.md#choosing-coordinates-before-the-test) applies with all these positive rational exponents.
There are finitely many shapes, fixed coefficient matrices and powers.
For \(q^{a'/b'}\) with \(a',b'\) positive integers, \(b'v(q^{a'/b'})=a'\) along a sequence in that proof since \(v(q)=1\).
Thus the reduction kills every varying term even with arbitrary integer multipliers.
The choice of coordinates uses the same scores for every test.
At the sites the constant stacks count at least the selected \(x'\) coordinates minus \(n_v-r(X_v)\), and at the members they count all selected \(y\) coordinates by [the count in C2508](Yin_C_A2508_v1.md#counting-the-selected-coordinates).
This bounds the restricted objective by \(\sum_v(n_v-r(X_v))\), handling isolated sites by the full-input test as there.
Taking \(b^3/d\le\delta/2\) and the approximation loss at most \(\delta/2\) per remaining site proves (2).

### The original graph and the gate count

Use [C2509 (1) and the extraction proving (4)](Yin_C_A2509_v1.md#decision-reviewed-dense-subgraphs).
The spatial rank for the free labels is the greatest rank here by [C1128 (1)](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity), as in C2508.
In the extraction merge members along short incidence cycles until a member reaches \(R\) sites, then remove its sites and restart.
The connectivity and edge count arguments are purely graph theoretic.
On the remaining sites the final members have size less than \(R\) and incidence girth greater than \(4L+2\).
Use the restrictions of the common order on them, putting both coefficients zero on missing edges.
Then (2) with error \(\gamma/4\) and member and site size bound \(\max(R,b)\) applies to their spatial lift.
The comparison loss at most \(5b/(L+1)\) per site uses only the actual site sizes.
Thus if \(W\) is the union removed,
\[
                 r(T)\ge \sum_v r(X_v)-b|W|-(\gamma/2)N.             \tag{8}
\]
This proves the stated coverage and (4).

For (5) place the original sites before all gate sites and order the latter by the lower triangular matrix.
The ordinary off-diagonal entries go forward in this order and the return to the original sites has the factor \(q\).
The diagonal list consists of \(X\) and one.
The Schur complement at \(P\) gives
\[
           r(T)=l+r(X\otimes I_s+qY),\qquad \sum_v r(X_v)=l+as .
\]
This gives (3) and \(\gamma N\le(a-\alpha)s\), so (8) gives the asserted sharper coverage.

For a circuit use one row per gate with diagonal one, moving its arguments to the left with negative sign.
The output selection gives \(U\).
A fixed list of allowed wire multipliers suffices when every gate or copy is counted, with at most one such multiplier per wire.
For scalar circuits computing the \(Y_i\), repeat the computation on each of the \(n\) input coordinates per site and combine at the end with the \(A_i\).
This needs only the subgroup generated by one and the entries of the fixed matrices for the coefficients of (5).
Output copies, zeros or original inputs can be represented with \(O(s)\) extra gates for the fixed list.
The group case is the regular closure application of C2508.

## Current assessment

[Selected decision](#decision-reviewed-circuit-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T02:32 |
| status | open |
| reason | Independent verification is pending for local rescaling, the bounds with ordinary arrows and the gate application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both local and global order hypotheses, rank bound, density, sizes, coverage and circuit applications. |
| argument | [Argument](#argument) | Trial images, pruning, local rescaling, arithmetic, extraction and the gate calculation. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) with free group labels. |
| dependency | [C2507](Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Coordinate argument for (1) with finitely many positive rational exponents. |
| dependency | [C2508](Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Proof of (5) and (6), removal, finite-space approximation, coordinate count and regular closure application. |
| dependency | [C2509](Yin_C_A2509_v1.md#decision-reviewed-dense-subgraphs) | Comparison (1) and graph extraction through the last incidence test. |

### Decision reviewed-circuit-scales

| Field | Value |
| --- | --- |
| date | 2026-12-30T02:36 |
| status | proved |
| reason | I accept the proof because the separate member scaling preserves each entire trial subspace and makes all present off-diagonal exponents positive. The review verifies both order conditions and the coverage calculation for the augmented graph. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both local and global order hypotheses, rank bound, density, sizes, coverage and circuit applications. |
| argument | [Argument](#argument) | Trial images, pruning, local rescaling, arithmetic, extraction and the gate calculation. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Spatial realization (1) with free group labels. |
| dependency | [C2507](Yin_C_A2507_v1.md#decision-reviewed-simultaneous-pivots) | Coordinate argument for (1) with finitely many positive rational exponents. |
| dependency | [C2508](Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Proof of (5) and (6), removal, finite-space approximation, coordinate count and regular closure application. |
| dependency | [C2509](Yin_C_A2509_v1.md#decision-reviewed-dense-subgraphs) | Comparison (1) and graph extraction through the last incidence test. |
| review | [R2484](../audits/reviews/Yin_R_A2484_v1.md#finding) | Independent verification of the full statement and proof, including both rescalings, the uniform tests, all four inputs and the counting of gate and copy sites. |
