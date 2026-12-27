---
author: Yin
---

# Kernel projections near finitely many cyclic cosets

Suppose a group-ring matrix has a kernel projection supported on a union of finitely many cyclic cosets.
The cyclic subgroups need not coincide, be normal, or belong to one amenable subgroup.
Every entry is then a finite sum of translates of rational functions of single group elements with no poles on the circle.
In particular its Fourier coefficients are absolutely summable.
There is also a version allowing infinite support outside the chosen cosets, with a moment condition only along finitely many additional cosets.

I obtained the result for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
It applies in particular to the polynomial test of [C2037](Yin_C_A2037_v1.md#statement) when the resulting abelian subgroups have rank at most one.
The step from summability to integer trace uses the precise trace-support assumption below.

## Statement

Let \(G\) be torsion-free, \(A\in M_{m,k}(\mathbb CG)\), \(P=\pi_{\ker A}\) in the left regular representation, and \(F\) the finite union of the coefficient supports of \(A\).
Identify each column of \(P\) at the identity with a vector \(v\in\ell^2(G)^k\).
Write
\[
           S=\bigcup_{i=1}^l S_i,\qquad
          S_i=\bigcup_{s\in J_i}s H_i,\qquad H_i=\langle h_i\rangle
\]
for a finite union of left cosets, with \(H_i\) infinite cyclic and \(J_i\) finite sets of distinct representatives modulo \(H_i\).
Take \(H_i\cap H_j=\{1\}\) for \(i\ne j\).
Every finite list of cyclic cosets can be put in this form up to finitely many points.
Indeed two infinite cyclic subgroups with nontrivial intersection are commensurable, and one can split all cosets of each commensurability class into cosets of the common finite-index intersection.
Cosets of trivial groups give only finitely many points, and right cosets can be rewritten as left cosets by conjugation.

For each \(i\), choose representatives \(K_i\) of the distinct output cosets in \(F S_i\).
Use the finite Laurent matrix \(A_i(z)\) for \(A\) from \(S_i\) to \(F S_i\) with the coordinates \(s h_i^n\) and \(t h_i^n\) on the two lists.
Thus a coefficient at \(g\) from coset \(s H_i\) contributes in coset \(t H_i\) with Laurent multiplier \(z^a\) when \(g s=t h_i^a\).
Let \(d_i\) be the largest order of a unit-circle zero of one fixed nonzero minor of the generic rank of \(A_i\).
Take zero if there is no such zero or if the rank is zero.
One may minimize over the available minors.

For each column \(v\) put \(w=\mathbf1_{G\setminus S}v\).
Assume
\[
 \boxed{
 \begin{gathered}
    w\in\ell^1(G)^k,\qquad
    \sum_{n\in\mathbb Z}(1+|n|)^{d_i}
                     \|w(g^{-1}t h_i^n)\|<\infty\\
                (1\le i\le l,\quad g\in F,\quad t\in K_i).
 \end{gathered}}                                                       \tag{1}
\]
There is no moment assumption on the unknown coefficients on \(S\).
Then
\[
                            P\in M_k(\ell^1(G)).                     \tag{2}
\]
In fact the \(\ell^1\)-norm of each column is bounded by a fixed constant for \(A\) and the chosen lists times one plus the ordinary and weighted norms in (1).
The weighted norms can be replaced by square summability on the same sequences after multiplying by \((1+|n|)^{d_i+1/2+\epsilon}\) for any \(\epsilon>0\).

If \(w\) has finite support for each column, every entry of \(P\) belongs to
\[
       \mathbb CG+
         \sum_{i=1}^l\sum_{s\in J_i}s
           \{f(h_i): f\in\mathbb C(z)
                       \text{ has no pole on the unit circle}\}.     \tag{3}
\]
The coefficients on each of the listed cosets decay exponentially in \(|n|\).
In particular \(P\) is over the division closure in the affiliated algebra, with only bounded inverses of group-ring elements needed in (3).

### Integer rank and a finite polynomial obstruction

Assume for (4) and (5) that every matrix idempotent over \(\ell^1(G)\) has diagonal coefficient sums zero on every nonidentity conjugacy class.
This holds for countable torsion-free groups under the Bost assembly hypothesis of [BCM04, Theorems 1.3 and 1.4](../audits/literature/BCM04/Yin_U001.md#amenable-projective-trace), including the Haagerup case.
For all torsion-free groups it is the implication of [Ope26h, Theorem 1.1](../audits/literature/Ope26h/Yin_U001.md#trace-support) used here conditionally at statement depth.
Under this assumption (1) gives
\[
             \dim_G\ker A=\operatorname{rank}\varepsilon(P)
                       =t^{-1}\operatorname{rank}\pi(P),\qquad
             \operatorname{rk}_G A\ge t^{-1}\operatorname{rank}\pi(A)
                                                                     \tag{4}
\]
for every \(t\)-dimensional unitary representation \(\pi\), with augmentation \(\varepsilon\) on absolutely summable coefficients.
In particular \(\operatorname{rk}_G A\) is an integer.

Consequently, if \(G\) contains no copy of \(\mathbb Z^2\) and satisfies this trace assumption, every noninteger-rank \(A\) satisfies the following restriction.
For \(X=A^*A\), any \(s\ge\max(1,|\operatorname{supp}X|)\) and \(b\ge1\),
\[
 \dim_{\mathbb C}\operatorname{span}
       \{f\in\mathbb C[z]:|\operatorname{supp}f(X)|\le b\}
                             < M(k,b,s),                             \tag{5}
\]
with \(M\) as in [C2037 (6)](Yin_C_A2037_v1.md#how-many-tests-suffice).
There is no degree cutoff in (5).
One may instead assume that all the abelian subgroups in the cover of the powers given by C2037 have rank at most one whenever the polynomial test holds.
The same restriction follows from a strict failure of the last inequality of (4).

## Argument

### Recovering one direction in the presence of the others

Fix an identity input column \(\delta\) so \(v=P\delta\).
Let \(v_i\) be the full restriction of \(v\) to \(S_i\), without removing its intersections with the other sets.
For a fixed \(i\), decompose
\[
                   v=v_i+w+\eta_i,\qquad
                    \eta_i=\mathbf1_{S\setminus S_i}v .
\]
Then \(\|\eta_i\|_2\le1\).
Each left coset of \(H_i\) meets any left coset of a different \(H_j\) in at most one point since two common points would give a nonidentity element in the intersection of the subgroups.
Left multiplication of a coset by a group element does not change its subgroup.
Thus \(\mathbf1_{F S_i} A\eta_i\) is supported on a fixed finite set independent of the column values and has norm bounded by \(\|A\|\).

Use Fourier series on the copies of \(\mathbb Z\) with normalized Haar measure on the circle.
The equation \(Av=0\) gives
\[
                      A_i v_i=b_i,\qquad
                    b_i=-\mathbf1_{F S_i}A(w+\eta_i) .               \tag{6}
\]
Here and below we use the same letters for the coefficient arrays and their Fourier transforms.
By (1) each coordinate sequence of \(b_i\) is summable with weight \((1+|n|)^{d_i}\).
The total weighted norm is bounded by a constant times one plus the weight sums for that \(i\).
If \(w\) is finitely supported, \(b_i\) is a Laurent polynomial column.

Let \(\Pi_i\) be the orthogonal kernel projection of the Laurent matrix.
Extension of any vector in this kernel by zero outside \(S_i\) lies in \(\ker A\), since all outputs from \(S_i\) are in \(F S_i\).
Therefore \(\delta-v\) is orthogonal to this extended kernel.
Writing \(\delta_i\) for restriction to \(S_i\), this proves
\[
                    v_i=\Pi_i\delta_i + A_i^\dagger b_i .            \tag{7}
\]
This is the orthogonality used in [C457 (1)](Yin_C_A0457_v1.md#detecting-denominators-from-the-actual-kernel), now with the specified right side.
Equation (7) holds almost everywhere in the finite-dimensional fibers.
Although the relative inverse may be unbounded, its indicated output is in \(L^2\), being \(v_i-\Pi_i\delta_i\).

### Controlling the poles by scalar differences

The projection \(\Pi_i\) and the range projection \(Q_i\) of \(A_i\) are rational Laurent matrices without unit-circle poles after cancellation.
Indeed use generic bases of columns of \(A_i\) and \(A_i^*\) and the orthogonal projection formula \(V(V^*V)^{-1}V^*\) on each image.
Here the adjoint conjugates coefficients and inverts \(z\).
The generic formulas hold outside finitely many points by nonzero minors.
Boundedness of the projections excludes a pole on the circle.
All their Laurent coefficients therefore decay exponentially by Cauchy estimates on a smaller annulus about the circle.
The rank-zero case uses constant projections.

Write \(a(z)\) for the chosen minor, or one at rank zero.
Then \(a A_i^\dagger\) is also rational without circle poles.
To see this take a matrix \(J\) inserting the inverse of the selected square block between the selection of its rows and the insertion into its columns, and zero at rank zero.
Since those columns span the image and the selected rows detect it, \(A_i J A_i=A_i\) almost everywhere.
Thus
\[
                    A_i^\dagger=(I-\Pi_i)J Q_i ,
\]
by uniqueness of the solution orthogonal to the kernel for data in the image.
Multiplying by the determinant \(a\) clears the only possible circle poles of this formula.

For a scalar sequence \(x\in\ell^2(\mathbb Z)\) let \(y=(z-\lambda)x\) in Fourier coordinates, \(|\lambda|=1\).
If \(y\) has finite weighted \(\ell^1\)-norm of order \(d\ge1\), then
\[
           \sum_n(1+|n|)^{d-1}|x_n|
                 \ \le C_d\sum_n (1+|n|)^d |y_n| .                  \tag{8}
\]
In fact \(y_n=x_{n-1}-\lambda x_n\), and \(x_n\) tends to zero at both ends.
Telescoping to the right for \(n\ge0\) gives \(|x_n|\le\sum_{j>n}|y_j|\).
Telescoping to the left for \(n<0\) gives \(|x_n|\le\sum_{j\le n}|y_j|\).
Summing these bounds proves (8).

For each entry of \(A_i^\dagger\) one must allow different poles at different points.
Use smooth functions on the circle forming a partition of unity, with one function supported near each distinct circle zero of \(a\), equal to one on a smaller neighborhood of that zero, and one further function supported away from all of them.
Such cutoffs can be obtained from smooth bumps on disjoint arcs.
Multiplication by any fixed smooth function preserves every integer weighted \(\ell^1\) space of Fourier coefficients by repeated integration by parts and the inequality \(1+|n+m|\le(1+|n|)(1+|m|)\).
Apply this to \(x=A_i^\dagger b_i\), entrywise in the **output column**, which is in \(L^2\).
Away from the zeros, the localized column has summable coefficients by the formula for \(a A_i^\dagger b_i\).
At a zero of multiplicity \(d'\le d_i\), multiplying the localized column by \((z-\lambda)^{d'}\) gives a column with finite weighted norm of order \(d_i\), since the cutoff divided by the remaining factor is smooth there and extended by zero off the arc.
All intermediate columns obtained by multiplying by fewer powers are in \(L^2\).
Applying (8) successively \(d'\) times gives summability with the stated bound.
The exponent uses the maximum pole order over the separate points.
Cauchy–Schwarz gives the alternative weighted square-sum assumption by summability of \((1+|n|)^{-1-2\epsilon}\).

Adding \(\Pi_i\delta_i\) in (7) gives the desired bound on each restriction.
Together with \(w\) this proves (2).
For finitely supported \(w\), (7) gives rational functions in \(L^2\).
A genuine pole has order at least one and prevents square integrability on the circle, so all circle poles are removable.
Cauchy estimates again give exponential decay.
Subtracting the finitely many overlaps only changes a group-ring term.
This proves (3), since a circle denominator with no zero has bounded inverse even in the continuous calculus of the corresponding cyclic generator.

### Trace and sparse tests

Under the stated trace assumption, apply [the character argument of C349](Yin_C_A0349_v1.md#exact-trace-assumptions) to the idempotent in (2).
Its diagonal trace summed with the normalized character of \(\pi\) gives only the identity coefficient, by absolute convergence and vanishing on the other classes.
The numerical image is an idempotent and \(A P=0\) holds in the convolution algebra by faithfulness of the regular representation.
This gives (4), including the one-dimensional trivial representation.
It does not assert that the numerical image is the entire numerical kernel.

Suppose now that (5) fails.
Select \(M\) independent polynomials from the indicated set.
By [C2037 (10)](Yin_C_A2037_v1.md#where-the-powers-are-supported), all positive powers of \(X\) are supported in a fixed finite union of right cosets of finitely generated abelian subgroups.
The restriction on those subgroups makes these cosets cyclic or singletons.
For \(c>\|X\|\), the contractions \((I-X/c)^n\) converge strongly to \(P\) by spectral calculus.
All their coefficients outside the same union and the identity are zero.
Passing to coefficients gives the finite-remainder case of (1), so (4) applies and proves (5).

The argument leaves kernel projections without this concentration untreated.
A mere finite number of cyclic directions in the support of \(A\) is no restriction, since \(A\) already has finite support.
The test concerns the support of the projection or a common cover for the powers of its Gram matrix.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-remainders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:42 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic sets with prescribed errors, rationality and decay for finite remainders, the trace and representation consequences with their explicit inputs, finite sparse tests and the rank obstruction. |
| argument | [Argument](#argument) | Finite coset compression, projection equations, Laurent estimates with poles, trace comparison and applications. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Fourier and kernel compression over one abelian subgroup extended here to several directions and inhomogeneous equations. |
| dependency | [C349](Yin_C_A0349_v1.md#decision-character-excess-in-the-banach-spectrum) | Trace comparison for finite-dimensional unitary images of a summable kernel projection. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Finite support criterion for the powers of the Gram matrix and its regrouping into finitely many abelian cosets. |
| dependency | [Ope26h U001](../audits/literature/Ope26h/Yin_U001.md#trace-support) | Only the conditional general torsion-free trace conclusion invokes Theorem 1.1 at statement depth. |
| dependency | [BCM04 U001](../audits/literature/BCM04/Yin_U001.md#amenable-projective-trace) | Published trace-support range of Theorems 1.3 and 1.4. |

### Decision reviewed-cyclic-remainders

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:47 |
| status | proved |
| reason | I accept the recovery of the individual cyclic restrictions, the weighted estimate and the rank implications after R2006. The general trace conclusion and the polynomial obstruction retain the stated trace premise. No audit of the full Ope26h proof is claimed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic sets with prescribed errors, rationality and decay for finite remainders, the trace and representation consequences with their explicit inputs, finite sparse tests and the rank obstruction. |
| argument | [Argument](#argument) | Finite coset compression, projection equations, Laurent estimates with poles, trace comparison and applications. |
| dependency | [C457](Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Fourier and kernel compression over one abelian subgroup extended here to several directions and inhomogeneous equations. |
| dependency | [C349](Yin_C_A0349_v1.md#decision-character-excess-in-the-banach-spectrum) | Trace comparison for finite-dimensional unitary images of a summable kernel projection. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Finite support criterion for the powers of the Gram matrix and its regrouping into finitely many abelian cosets. |
| dependency | [Ope26h U001](../audits/literature/Ope26h/Yin_U001.md#trace-support) | Only the conditional general torsion-free trace conclusion invokes Theorem 1.1 at statement depth. |
| dependency | [BCM04 U001](../audits/literature/BCM04/Yin_U001.md#amenable-projective-trace) | Published trace-support range of Theorems 1.3 and 1.4. |
| review | [R2006](../audits/reviews/Yin_R_A2006_v1.md#finding) | Independent check of (1)–(8), the finite-coset geometry, vanishing on every other conjugacy class as a premise and the separate coverage condition. |
