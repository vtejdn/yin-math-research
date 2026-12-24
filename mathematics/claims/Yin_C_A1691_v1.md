---
author: Yin
---

# A continuous choice of bases with nearly equal logarithmic pivots for all inputs

In each matrix size and on each fixed positive spectral interval, one formula after adjoining two free generators gives a unitary whose successive Schur pivots all have logarithm close in norm to the scalar trace logarithm of the input.
The formula can use finitely many scalar traces of functions of the input.
The number of copies and the operations are computable from the size, interval and tolerance alone.
The main issue is making the choice continuous as the trace passes the thresholds for selecting columns.

I developed this construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Fix integers \(k,T\ge1\) and a rational \(0<\delta<1\).
Set \(b=e^{-2T}\).
For every discrete group \(G\) use the canonical normalized trace \(\tau\), including normalization in the matrix coordinate.
For \(bI\le H\le I\) in \(M_k(C_r^*(G))\) set
\[
                        g=\exp(\tau(\log H)).
\]
There are an integer \(a\ge1\) and one formula for a unitary \(U\) of size \(ka\) over \(C_r^*(G*\mathbb F_2)\) such that every single coordinate Schur pivot \(S_j\) of
\(U^*(I_a\otimes H)U\) satisfies
\[
                       e^{-\delta}g I\le S_j\le e^\delta g I.        \tag{1}
\]
A pivot is the last Schur complement of a leading matrix, as in [C1687](Yin_C_A1687_v1.md#statement).
It is an element of the reduced algebra.

The integer and formula can be computed without group information.
The formula uses the entries of \(H\), the two free generators, computable real constants, matrix operations with adjoints, continuous functions of selfadjoint matrices on bounded intervals, and finitely many numbers \(\tau(f(H))\) for continuous real \(f\) on \([b,1]\).
All the functions can be approximated uniformly by rational polynomials to any requested error by an algorithm, and bounds on every intermediate norm are computable.
In particular the formula preserves the real form.

## Argument

### A finite choice with positive margins

Put \(\eta=\delta/32\), and use
\[
       p=\lceil 2T/\eta\rceil+1,\qquad
       m=\lceil T/\eta\rceil,\qquad
       n=\lceil(2p+1)(1+p(m-1))/k\rceil,\qquad N=nk,\quad q=mN .
\]
We first obtain finitely many formulas \(V_i\) of size \(q\), with nonnegative continuous scalar scores \(w_i\) summing to one.
Wherever \(w_i>0\), \(V_i\) is unitary and its pivots for \(I_{mn}\otimes H\) satisfy (1) with \(\delta/2\).

Use \(8N\) fixed partitions of \([0,2T]\) into \(p\) intervals, each of length less than \(\eta\).
Around each internal cut reserve a narrow closed interval, called a strip here.
All strips over all partitions are pairwise disjoint.
Indeed the equal division has slack, so one can place \(8N\) distinct nearby rational cuts for each internal point and then take sufficiently small rational radii.
The endpoints \(0,2T\) are outside all strips.
For each partition choose continuous piecewise linear functions \(f_i,h_i\) for its intervals using rational breakpoints, with values in \([0,1]\).
In this paragraph \(i\) indexes intervals.
Both functions vanish near the internal cuts and outside their interval.
Take \(f_i=1\) throughout the part of its interval outside the strips and \(h_i=1\) on the support of \(f_i\).
This is possible by fitting the two transitions inside the corresponding half strips.

At least one partition loses summed trace at most \(1/8\) in the strips for \(-\log H^{(n)}\), where \(H^{(n)}=I_n\otimes H\).
For this partition the numbers \(a_i=N\tau(f_i(-\log H))\) satisfy
\(\sum_i a_i\ge N-1/8\).
Set \(\gamma=1/(8p)\).
There is a list of nonnegative integers \(s_i\) with
\[
          1\le r=N-\sum_i s_i\le 2p+1,\qquad
                  a_i-s_i-1\ge\gamma\quad(s_i>0).                   \tag{2}
\]
In fact \(s_i=\max(0,\lfloor a_i-1-\gamma\rfloor)\) loses less than \(2+\gamma\) on each interval, and leaves at least one unit in total.

Enumerate all partitions above and all lists with the displayed constraint on \(r\).
Every list has a positive entry since \(N>2p+1\).
Give it the score
\[
           \max\left(0,\min_{i:s_i>0}(a_i-s_i-1)\right).
\]
Normalize by the sum of these scores, which is at least \(\gamma\) by (2).
The floor operation was used to prove existence, and is absent from the formulas.

### A basis for each positive score

Within a list of positive score the projection at value one for \(h_i(-\log H^{(n)})\) has summed trace at least \(a_i>s_i+1\) if \(s_i>0\).
Take the columns of [C1689](Yin_C_A1689_v1.md#disjoint-spaces) with these cutoffs.
In the last selection of interval \(i\) at most \(s_i-1\) units are lost from that projection, so the construction with the same fixed free letters works, including the two inverse square roots of [C1684](Yin_C_A1684_v1.md#statement).
Use a fixed embedding of every finite collection of letters as in [C1685](Yin_C_A1685_v1.md#successive-columns).
There is no need for freeness between different lists.

Take the scalar entries of the approximating diagonal from the interval midpoints by the negative exponential.
The proof of [C1689 (2)](Yin_C_A1689_v1.md#relative-approximation) uses only the spectral containment of the columns, so its relative bounds hold even with mass exactly at the division points.
The remainder \(K\) of size \(r\) is the corresponding last corner of the actual conjugated input.
At least \((m-1)r\) of the scalar entries coincide since \(N\ge(2p+1)(1+p(m-1))\).
Use the first interval with this multiplicity by the list, without testing the input.

Perform the two groupings of [C1690](Yin_C_A1690_v1.md#grouping-the-copies), using \(m\) copies.
The scalar diagonal \(\Delta\) of size \(N\) in that argument depends only on the list and the partition.
For the last real orthogonal change of basis use one with every scalar Schur pivot for \(\Delta\) strictly between \(e^{-\eta}h\) and \(e^\eta h\), where \(h=(\det\Delta)^{1/N}\).
Such a choice is effective.
The exact equal-pivot basis exists by C1690.
Orthonormalizing independent rational columns gives a computably enumerable dense family by continuity of Gram-Schmidt at every orthogonal matrix.
The strict inequalities can be certified by refining rational enclosures for the finite arithmetic, exponentials and positive roots and dovetailing the tests until one succeeds.

Denote the combined basis for the original amplified input by \(V_i\), with \(i\) now indexing the list and partition together.
For positive score, [C1690 (2)](Yin_C_A1690_v1.md#grouping-the-copies) and minimization of quadratic forms give
\[
               e^{-5\eta}hI\le S_j\le e^{5\eta}hI .
\]
Indeed the scalar choice costs \(\eta\) in logarithm, the exceptional block costs \(2T/m\le2\eta\) and the original relative approximation costs \(2\eta\).
The trace of the logarithm of the input is the normalized sum of the traces of the logarithms of these pivots.
For example apply [C1687 (3)](Yin_C_A1687_v1.md#statement) in this basis and let the spacing tend to infinity, using [C1681 (2)](Yin_C_A1681_v1.md#statement) for the trace on the left.
Consequently \(|\log h-\log g|\le5\eta\), proving the claim about positive scores since \(10\eta<\delta/2\).

All \(V_i\) can be evaluated continuously with bounded norms even at score zero, where no unitarity is required.
For each inverse square root in C1684 clip its positive argument from below at the stated bound with \(\beta=\sigma=1\) and the corresponding corner size.
Keep the expressions for the column and the polar factor with this convention.
For the matrix \(K\) in the formula of [C1690](Yin_C_A1690_v1.md#sharing-one-matrix-among-repeated-scalar-blocks) clip the last corner to \([b,1]\) before applying the reflection functions.
The arguments of these functions are then always in range, and none of these modifications affect a positive score.
These expressions use only continuous operations on computably bounded sets.
For example \(x=(t/c)^{1/m}\) in that reflection is at least \(b\) for \(b\le t,c\le1\), so the squared norm \(2(1-v_1)\) of the normal is at least \(2(1-(1+b)^{-1/2})\).
Bounds propagate by sums, products and scalar maxima using the displayed lower cutoffs.
Each scalar function involved has a computable Lipschitz bound on the interval used, by its elementary formulas and the positive lower bounds for the denominators and positive root arguments.
One can approximate such functions by Bernstein polynomials with rational approximations to the coefficients.
On an interval of length \(d\) a Lipschitz constant \(L\) gives uniform error at most \(Ld/(2\sqrt s)\) at degree \(s\) before rounding, by the variance of a binomial variable.
This justifies the claimed effectiveness for the individual formulas.

### A continuous choice with few exceptions

Let \(h_0\) be the number of lists, counting the partition as part of the list.
Take powers of two \(D,L\ge2\) large enough that
\[
                       \frac1D+\frac{2(h_0+1)}{L}<\delta b/4.       \tag{3}
\]
On \(D\) copies of the input of size \(q\), for each \(V_i\) use the path from the identity to
\[
                 \operatorname{diag}(V_i,\ldots,V_i,(V_i^*)^{D-1})
\]
defined as follows.
On a pair of copies use
\[
           \operatorname{diag}(V_i,I)\,O_s\,
           \operatorname{diag}(V_i^*,I)\,O_s^*,\qquad 0\le s\le1,
\]
where \(O_s\) is the scalar plane rotation through \((1-s)\pi/2\) on the two copies.
For unitary \(V_i\) this goes from \(\operatorname{diag}(V_i,V_i^*)\) to \(I\).
Use the reversed path for the pairs \((1,D),\ldots,(D-1,D)\) in product order with the same parameter, obtaining \(P_i(t)\) from \(I\) to the displayed diagonal whenever the score is positive.
Use throughout the formula
\[
                       Q_i(t)=I+P_i(t)-P_i(0).
\]
It agrees with the path for positive score and equals \(I\) at zero parameter even for zero score.

Divide \([0,1]\) into consecutive intervals \([l_i,r_i]\) of lengths \(w_i\), possibly zero.
For each of \(L\) equally spaced midpoints \(x=(j-1/2)/L\), \(1\le j\le L\), take a separate block of \(D\) copies and use the product over \(i\) of
\[
           Q_i\left(\max(0,\min(1,2L(x-l_i),2L(r_i-x)))\right).
\]
At most one factor can have positive parameter, and that requires a positive score, so each product is unitary.
Except for at most \(2(h_0+1)\) midpoints within \(1/(2L)\) of an endpoint, the parameter for one list equals one.
There the first \(D-1\) copies carry good bases separately.
Declare the last copy of such a block exceptional, and declare the entire block exceptional for every midpoint near an endpoint.
The total fraction \(\rho\) of exceptional copies satisfies (3) as an upper bound.
These declarations are used only for the estimate.
All operations used in the formula are continuous, with the rotation entries given by computable Lipschitz functions on the parameter interval.

### Spreading the exceptions

Order coordinates by their position \(j=1,\ldots,q\) within a copy, placing all \(DL\) occurrences of each position in one group.
Eliminate whole preceding groups.
The resulting pivot \(S\) of the next group still splits between individual good copies and the exceptional space.
Indeed the exceptional blocks may mix their own copies, but have no entries connecting to the good ones, so the minimum formula separates these spaces.
On the good coordinates (1) holds with \(\delta/2\), and on the exceptional part \(bI\le S\le I\) by the minimum formula applied to the full input.

In each group conjugate by a fixed orthogonal matrix with all squared entries \(1/(DL)\), obtained by tensor powers of the normalized two by two sign matrix with rows \((1,1),(1,-1)\) before normalization.
This conjugates the group pivot by the same matrix, since changing the earlier groups internally leaves minimization unchanged.
Call the resulting pivot \(A\).
For every coordinate \(j\) in the group,
\[
           A_{jj}\le (e^{\delta/2}+\rho/b) g I,\qquad
           (A^{-1})_{jj}\le(e^{\delta/2}+\rho/b)g^{-1} I.
\]
Indeed the compression of the exceptional coordinate projection to a single rotated coordinate is \(\rho I\), and \(b\le g\le1\).
This estimate allows arbitrary coupling inside the exceptional space.
The \(j\)-th successive pivot inside the group is at most \(A_{jj}\) by taking zero preceding variables and at least \(((A^{-1})_{jj})^{-1}\) by minimizing over **all** other coordinates.
The latter identity follows by block elimination separating coordinate \(j\) from its complement.
Successive minimization gives exactly the individual pivots of the full ordering.
Since \(e^{\delta/2}+\rho/b<e^\delta\), this proves (1).

The unitary \(U\) is the product of the changes of basis including the coordinate permutation and final rotations.
The total amplification is \(a=mnDL\).

## Current assessment

[Selected decision](#decision-reviewed-continuous-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:44 |
| status | open |
| reason | Uniform construction, effectiveness of the choices, continuity at zero scores and the control of coupled exceptional blocks await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A computable continuous unitary formula using finitely many tracial scalars gives all pivots within a prescribed logarithmic tolerance of the trace logarithm, uniformly over groups. |
| argument | [Argument](#argument) | Certify finitely many choices by continuous scalar scores, activate paths on many copies, and average the exceptional subspaces with a flat orthogonal matrix before the last eliminations. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Trace of the bounded relative logarithm. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Column formulas and both inverse square root gaps. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Uniform embedding of the free letters. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Schur minima and limit of separated logarithms. |
| dependency | [C1689](Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) | Selection within disjoint intervals and multiplicative approximation. |
| dependency | [C1690](Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) | Reflection, grouping of copies and logarithmic pivot estimates before geometric scaling. |

### Decision reviewed-continuous-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:47 |
| status | proved |
| reason | I accept the proof after verifying the score margin in the finite family, the clipped formulas, the paths at zero score and averaging on arbitrarily coupled exceptional blocks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A computable continuous unitary formula using finitely many tracial scalars gives all pivots within a prescribed logarithmic tolerance of the trace logarithm, uniformly over groups. |
| argument | [Argument](#argument) | Certify finitely many choices by continuous scalar scores, activate paths on many copies, and average the exceptional subspaces with a flat orthogonal matrix before the last eliminations. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Trace of the bounded relative logarithm. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Column formulas and both inverse square root gaps. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Uniform embedding of the free letters. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Schur minima and limit of separated logarithms. |
| dependency | [C1689](Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) | Selection within disjoint intervals and multiplicative approximation. |
| dependency | [C1690](Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) | Reflection, grouping of copies and logarithmic pivot estimates before geometric scaling. |
| review | [R1651](../audits/reviews/Yin_R_A1651_v1.md#finding) | Complete inspection including continuity, effective construction, real coefficients and the dependence on earlier pivot estimates. |
