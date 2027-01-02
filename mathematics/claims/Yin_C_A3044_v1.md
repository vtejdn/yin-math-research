---
author: Yin
---

# Uniform integrals for the sharp portion of a smooth difference

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I considered on 2 January 2027 UTC the cost of approximating the smooth coefficient of C2622 on shrinking sets.
The rank comparison in the limit does not give an integrated estimate on the approximating groups.
C3043 now supplies a finite specialization before taking limits.
The term counts in the resulting abelian expressions are bounded, so the uniform estimates in C2709 apply even to moving frequencies.

## Statement

### Integrated estimates

Let \(N\lhd G\) be a torsion-free abelian normal subgroup of a discrete group.
In \(N\) choose any copy of \(\mathbb Z^6\) and use the smooth coefficient \(D\) of C2622 in its indicated six generators.
Use left convolution, regular trace \(\mathrm t\) summed over matrix diagonals and
\[
           \Delta_s(Z)=\mathrm t\mathbf1_{(s,\infty)}(|Z|),
           \qquad r(Z)=\Delta_0(Z).
\]
Write \(L_\pm\) for the trace integrals of the positive and negative parts of the logarithm on strictly positive singular values.

Suppose \(G/N\) satisfies C3033 (1) at fixed height \(h\) and radius \(R\).
Use the pulled-back length on \(G\).
In particular any locally indicable quotient is allowed, with zero length at height zero.
Fix a \(k\)-square rational expression \(X\) as in C3033, with finitely many group marks, complex parameters \(z\), integers, arithmetic, blocks, adjoints and matrix relative inverses.
Write
\[
      a=(z,\bar z),\qquad
      H(a)=1+\log\max(1,\|a\|_\infty)
                +\sum_{p\in\mathcal B,\ p(a)\ne0}|\log|p(a)|| ,
\]
using norm zero for an empty tuple.

There are a computable positive integer \(u\), a finite computable list \(\mathcal B\) of nonzero integral polynomials and a constant \(C<\infty\), depending only on \(h,X\) and the fixed function, with the following property.
When every mark has length at most \(R/u\), put \(Z=X-D I_k\) at the given evaluation.
Then
\[
 \begin{split}
        r(Z)&\ge \lceil k/2\rceil,\\
        L_+(Z)+\int_0^\infty
                    \big(\lceil k/2\rceil-\Delta_{e^{-t}}(Z)\big)_+\,dt
               &\le C H(a).                                          \tag{1}
 \end{split}
\]
The rank bound holds for every parameter choice.
In particular \(\Delta_{e^{-t}}(Z)\ge\lceil k/2\rceil-C H(a)/t\) for all \(t>0\).
For \(k=1\) this gives an affiliated unit with \(L_+(Z)+L_-(Z)\le C H(a)\).
The cost is at most \(C'\log(2+\|z\|_\infty)\) for integer parameters.
We do not claim computability of \(C\).

For the same \(Z\), let
\[
        \eta_Z(t)=\sup\{\mathrm t(E): E\text{ a matrix projection},
                        \ \|Z E\|_2\le e^{-t}\sqrt{\mathrm t(E)}\}
\]
in the group von Neumann algebra, where the square norm uses \(\mathrm t\) and may be infinite.
Then
\[
              \int_0^\infty
                    \big(\eta_Z(t)-\lfloor k/2\rfloor\big)_+\,dt
                               \le C' H(a).                           \tag{2}
\]
The projections can vary independently at every precision.

### Consequences for the smooth system and for scalar approximation

Both bounds apply in C3035 at \(R=2^{j_0}\) with either action, including the choices in C3040.
At the matching size one can replace \(D I_k\) by the full \(Y=A+D I_k\) there, allowing also the ordinary labels in \(A\) and taking \(R\) sufficiently large depending on the expression.
The rank bound and the two portions \(\lceil k/2\rceil,\lfloor k/2\rfloor\) are sharp in this family.
In particular \(Y\) itself has a uniform bound for the integral in (1) at its size, even though \(Y\) is injective with \(L_-(Y)=\infty\).

For the scalar integral Schur complements of bounded size and bounded total absolute coefficient sum in C2712, there is a single \(u\) at each such bound and height for all the marks in their integer matrices.
Under the same abelian normal subgroup and quotient hypotheses, with those lengths at most \(R/u\), even arbitrary projections with the indicated relative error \(e^{-T}\) have
\[
                            T\,\mathrm t(E)\le C''\qquad(T>0) .        \tag{3}
\]
This excludes the sufficient condition C2712 (1) in this range, without assuming sparse rows that eliminate the pivot.
There is no assertion of (3) on unrestricted torsion-free groups.

## Argument

### Specializing the graph before the test

Apply C3043 to the single matrix
\[
                              B=\binom{I_k}{X}.
\]
The length hypothesis passes to \(G\) by C3033 since \(N\) is locally indicable.
All choices of \(u\) below can be combined by taking a maximum, and all polynomial lists by taking a union and increasing constants.
The matrix has rank \(k\) by its first rows.
Write \(U\) for its polar isometry.
For the resulting full column matrix \(B^0\) over \(N\) write \(U^0\) for its polar isometry and \(P^0=U^0(U^0)^*\).
Let
\[
              J=[-D I_k\ \ I_k],\qquad W=J U,\qquad W_0=J U^0.
\]
We have \(r(W)\ge r(W_0)\).
Using the test with rows \(J\) and \(e^{-T} I_{2k}\) in C3043 (2)–(3) gives for every \(T>0\)
\[
 \frac12\mathrm t\log(W^*W+e^{-2T} I_k)
   \ \ge\ \frac12\mathrm t\log(W_0^*W_0+e^{-2T} I_k)-C_0 H(a).         \tag{4}
\]
These are tests over the normal subgroup, whose entries may include \(D\).
The specialized subspace and cost do not change with \(T\).

### Uniform cost on the normal subgroup

Write \(F=\operatorname{Frac}(\mathbb C N)\).
Its elements are actual affiliated operators as in C3042, with agreement of ordinary and trace rank for matrices over \(F\).
The specialized expressions are over \(F\).
Indeed the allowed operations stay in the field by elimination using adjoints, and all their fixed inputs are there.
In particular
\[
                    P^0=B^0((B^0)^* B^0)^{-1}(B^0)^* .
\]
By the two-block minor argument of C3042 the generic rank \(b\) of \([-t I_k\ \ I_k]P^0\) over \(F(t)\) is at least \(\lceil k/2\rceil\).
To see this directly, the ranks of the two row blocks of \(P^0\) sum to at least \(k\), and each is bounded by the generic rank using highest or constant coefficients of minors.

For each of the finitely many output expressions, the entries of \(P^0\) are expressible by a finite list of ordinary fractions of elements of \(\mathbb C N\), with nonzero denominators on the selected branch.
This list is computable as a list of formulas.
At a matrix relative inverse enumerate independent columns and rows by possible invertible minors of maximal order, including rank zero.
For an invertible submatrix on rows \(I\) and columns \(J'\) of order the rank, the matrix factors as its columns \(J'\) times the inverse submatrix times its rows \(I\), by restriction to the chosen rows.
The two full rank factors give the relative inverse by the Gram formula in C3043.
Ordinary inverses use determinants and adjugates in this commutative field.
Involution inverts group words and exchanges \(z,\bar z\).
Thus clearing a common nonzero denominator \(q\) gives
\[
                         T(t)=q[-t I_k\ \ I_k]P^0
\]
over \((\mathbb C N)[t]\), with the numbers of terms and the degrees of every entry and minor bounded in advance.
Coefficients of the words before collection, including those of \(q\), are integral polynomials in \(a\).
The number of possible coincidences among the finitely many words is finite, regardless of their actual frequencies in \(N\).
Enumerating all partitions and collecting at equal powers of \(t\) supplies a computable finite list of polynomials covering all nonzero coefficients of all minors, discarding identically zero polynomials.
Include these in \(\mathcal B\).

By C2709 (1) the matrix \(J P^0\) has rank \(b\) almost everywhere.
The denominator \(q\) is nonzero almost everywhere, and a nonzero formal minor of order \(b\) of \(T(t)\) gives a function \(p(D)\) with
\[
             \int \log^-|p(D)| \ \le C_1 H(a).
\]
Here \(\log^-\) denotes the nonnegative negative part.
In fact the integral below the maximum coefficient scale is bounded after normalization by integrating the uniform power estimate of C2709.
The negative log of the scale is controlled by one of the nonvanishing collected coefficient polynomials.
Moreover \(\log\max(1,\|q\|_\infty)\le C_2 H(a)\) by the fixed polynomial and term bounds.
The corresponding minor of \(J P^0\) is \(p(D)/q^b\).
It follows that the negative logarithm of its modulus also has integral bounded by \(C_3 H(a)\).
The norm bound \(\|J P^0\|\le (1+\|D\|^2)^{1/2}\) and the exterior power estimate on that minor control the negative log of the smallest positive singular value in each fiber.
Thus
\[
                  r(W_0)=b,\qquad L_-(W_0)\le C_4 H(a),
\]
since \(J P^0\) and \(W_0\) have the same output Gram.
These constants are uniform even over changes in \(N\) and in its six chosen independent elements.

### Counting the largest part of the spectrum

The right side of (4) is at least \(-(k-b)T-C_5 H(a)\).
As in C3042, for \(x\ge0\) we have
\[
         \tfrac12\log(x^2+e^{-2T})\le
                        \log\max(x,e^{-T})+\tfrac12\log 2 .
\]
Integrating on \(|W|\) and using its fixed norm bound gives
\[
             \int_0^T (b-\Delta_{e^{-t}}(W))\,dt\le C_6 H(a).
\]
The integrand is nonincreasing, so the supremum of these integrals is the integral of the positive part on the half-line.
Now \(W=Z(I_k+X^*X)^{-1/2}\), whence \(\Delta_s(Z)\ge\Delta_s(W)\) for every \(s\ge0\) by the contraction argument of C3042.
This proves the rank and the integrated bound for the negative log part in (1).
The positive log part is controlled by C3033 (2) for \(X\) and the fixed norm of \(D\), by the upper tail bound for a sum in C1440.
The single threshold assertion follows by monotonicity on \([0,t]\).
Nonzero integral polynomial values at integer parameters have modulus at least one, giving the stated parameter cost.

For \(E\) in the definition of \(\eta_Z(t)\), use \(P=\mathbf1_{(e^{-t/2},\infty)}(|Z|)\).
Then
\[
       e^{-t}\mathrm t(P E)
                     \le\|Z E\|_2^2\le e^{-2t}\mathrm t(E).
\]
This follows by spectral calculus, first with bounded truncations of \(|Z|\) and then by monotone convergence.
Consequently
\[
               \mathrm t(E)\le k-\Delta_{e^{-t/2}}(Z)+k e^{-t}.
\]
Take the supremum and integrate the excess over \(\lfloor k/2\rfloor\), using (1) and the change of variable \(t/2\), to get (2).

### Applications

In C3035 the acting group is a subgroup satisfying C3033 (1) at height three with the indicated restricted length.
The length on the full group is its pullback, and the dyadic lamp kernel is torsion-free abelian.
The choices of C3040 keep these facts.
Subtracting the integral part of \(Y\) uses only finitely many layouts and additional marks of bounded length, which are admissible for sufficiently large \(R\).
The equality example in C3042 has a fixed law with rank \(\lceil k/2\rceil\).
It shows that increasing that number in the integral of (1) forces an infinite integral.
The kernel projection of dimension \(\lfloor k/2\rfloor\) gives the analogous conclusion for any decrease of the allowance in (2).
For the full system use the same examples plus \(A\).
Taking the zero approximant to \(Y\) gives the asserted uniform integral, while the lower spectral count of C3035 gives its divergent full negative logarithm.

Finally a scalar Schur complement \(a_0-c K^{-1}b_0\) of the stated kind uses a relative inverse evaluated at an affiliated unit, with the empty pivot case allowed.
For bounded order and total absolute coefficient sum one can use finitely many such expressions by marking the signed occurrences separately, allowing equal marks.
Their parameter lists may be empty.
Use the maximum of the required length denominators and constants.
By (2) with \(k=1\) and monotonicity of \(\eta_Z\) one has \(T\eta_Z(T)\le C''\), proving (3).
In C2712 (1) the projections given by measurable sets in the six coordinates have trace the measure of those sets, so the required growth on both comparison regions is impossible here.

## Current assessment

[Selected decision](#decision-reviewed-uniform-integrals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform integrals at short markings, polynomial costs for complex parameters and exclusion of the growing scalar approximation test on arbitrary projections in the indicated groups. |
| argument | [Argument](#argument) | One specialization for all regularizations, finite polynomial lists for the abelian tests, a logarithmic bound for the largest singular values and estimates on varying projections. |
| dependency | [C3043](Yin_C_A3043_v1.md#statement) | Simultaneous rank and volume comparisons with computable finite data, including the length and coefficient bounds. |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The specialized generic rank, the graph contraction and the sharpness examples. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for the chosen coefficient evaluated in any torsion-free abelian enlargement. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed bounded smooth coefficient. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths under a locally indicable kernel and upper logarithmic bounds for rational expressions. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | All scales, the acting group with the restricted length and the divergent smooth system. |
| dependency | [C3040](Yin_C_A3040_v1.md#decision-reviewed-induced-actions) | Permitted extensions with the original action. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Upper tail bound under sums. |
| support | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | Scope of the sufficient test for unbounded loss on reflected sets. |

### Decision reviewed-uniform-integrals

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:16 |
| status | proved |
| reason | The finite specialization fixes the output for all regularizations. The term counts of the abelian tests are bounded independently of every marking, allowing the uniform estimate of C2709. The resulting integral is sharp, and for scalars controls the approximation on arbitrary projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform integrals at short markings, polynomial costs for complex parameters and exclusion of the growing scalar approximation test on arbitrary projections in the indicated groups. |
| argument | [Argument](#argument) | One specialization for all regularizations, finite polynomial lists for the abelian tests, a logarithmic bound for the largest singular values and estimates on varying projections. |
| dependency | [C3043](Yin_C_A3043_v1.md#decision-reviewed-finite-specialization) | Simultaneous rank and volume comparisons with computable finite data, including the length and coefficient bounds. |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The specialized generic rank, the graph contraction and the sharpness examples. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for the chosen coefficient evaluated in any torsion-free abelian enlargement. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed bounded smooth coefficient. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths under a locally indicable kernel and upper logarithmic bounds for rational expressions. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | All scales, the acting group with the restricted length and the divergent smooth system. |
| dependency | [C3040](Yin_C_A3040_v1.md#decision-reviewed-induced-actions) | Permitted extensions with the original action. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Upper tail bound under sums. |
| support | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | Scope of the sufficient test for unbounded loss on reflected sets. |
| review | [R3038](../audits/reviews/Yin_R_A3038_v1.md#finding) | Independent review of the integral and rank estimates, polynomial costs, sharpness and exclusion of the reflected approximation in the stated range. |
