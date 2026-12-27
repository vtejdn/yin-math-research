---
author: Yin
---

# An explicit logarithmic lower bound from the two degrees of a moment equation

If the Gram moment series is algebraic, a bound on the degrees of its equation suffices for a logarithmic determinant estimate at fixed matrix size.
No bound on the coefficients of the equation is needed.
A finite initial segment of the moments determines the **entire law** among laws with these degree bounds.
Consequently in the matching groups such laws at bounded integral input size and coefficient sum are eventually laws on fully residually free groups.
This gives exact integrality, rational kernel projections and the nonnegative sign under the degree restriction.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For the arithmetic of spectral atoms see [C2134](Yin_C_A2134_v1.md#statement).
Our logarithmic estimate works on arbitrary groups.

## Statement

Take a complex matrix \(A\) with \(b\ge1\) columns over the group ring of a discrete group \(G\), acting by left convolution.
Write \(X=A^*A\), \(q(z)=\mathrm t((I-zX)^{-1})\) near zero, with the regular trace summed on matrix diagonals.
Assume
\[
           P(z,q(z))=0,\qquad P\in\mathbb C[z,Y]\setminus\{0\},
         \qquad \deg_z P\le l,\quad\deg_Y P\le d,                    \tag{1}
\]
with integers \(l\ge0,d\ge1\).
Set
\[
      N=2ld,\qquad M=(l+1)(d+1).
\]
The following assertions hold.

1. Among matrices satisfying (1) with these bounds, the moments of \(X\) from orders zero through \(N\) determine \(q\) and the entire singular measure.
   Thus if all scalar coefficients in each entry are taken from one fixed finite set and the total number of nonzero terms is bounded, there are only finitely many possible singular laws at fixed \(b,l,d\).
   No group or group labels need to be fixed.
2. Suppose \(A\) is integral and \(K\ge1\) bounds the sum of absolute coefficients over all positions and group labels.
   Put
   \[
        B=(N+1)^d b^d K^{2N},\qquad H=M! B^M,\qquad
                                 R=M H b^d .                        \tag{2}
   \]
   Then
   \[
    \begin{split}
         \mathrm t\,\mathbf1_{(0,u]}(|A|)&\le
                        4d R^{1/d}u^{2/d}\quad(0<u\le R^{-1/2}),\\
                          \mathcal P_G(A)&\ge
                              -\frac b2\log R-2d^2 .                \tag{3}
    \end{split}
   \]
   The logarithm is integrated only over strictly positive singular values.
   At fixed \(b,l,d\) the loss is \(O_{b,l,d}(1+\log K)\).
   Under [C2134 (1)](Yin_C_A2134_v1.md#statement), including every torsion-free \(G\), the rank and nullity have denominators at most \(H\).
3. In the [original matching law with the events of C2125](Yin_C_A2125_v1.md#statement), fix \(b,l,d\), a finite coefficient set and a bound on the number of terms.
   Throughout these events, eventually **every** such matrix satisfying (1) has the singular law of a matrix with the same coefficients on some finitely generated fully residually free group.
   Its regular rank is an integer and the relative inverse and kernel projection of the original matrix have entries in the actual division closure of \(\mathbb CG\).
   For integral matrices its omitted-zero logarithm is nonnegative, in particular uniformly at fixed size and coefficient sum under (1).

The degree test is an assumption on the actual infinite series.
We do not decide it by observing just the first \(N\) moments.

## Argument

### Contact at zero

Take \(P\) irreducible in (1), replacing it by an irreducible factor vanishing on the series.
All degrees only decrease.
We claim that any polynomial \(Q\) with the same bounds and
\[
                        Q(z,q(z))=O(z^{N+1})                        \tag{4}
\]
is divisible by \(P\), interpreting (4) by order in the power series ring.

Indeed if \(Q\ne0\) is not divisible by \(P\), put \(e=\deg_Y P\) and \(f=\deg_Y Q\).
Then \(e\ge1\), and the two polynomials are coprime over \(\mathbb C(z)\) by primitivity of \(P\) over \(\mathbb C[z]\).
Use the square linear map on coefficients over \(\mathbb C(z)\)
\[
      (U,V)\longmapsto UP+VQ,\qquad
      \deg_Y U<f,\quad \deg_Y V<e,\quad \deg_Y(UP+VQ)<e+f .
\]
A degree bound strictly below zero means the zero space.
The kernel vanishes since \(P\) must divide \(V\) in such a relation, and then both coefficients vanish.
The determinant is therefore a nonzero polynomial in \(z\) of degree at most \((e+f)l\le N\).
Applying the adjugate to the target constant polynomial equal to the unit expresses this determinant as \(UP+VQ\) with polynomial coefficients in \(z\).
Substituting \(q\) contradicts (4).

If a second such series \(q'\) agrees through order \(N\), take its irreducible equation as \(Q\).
By the claim both use the same irreducible equation up to scalar.
If \(q'\ne q\), divide
\[
                    P(z,q'(z))-P(z,q(z))=0
\]
by \(q'-q\).
The resulting vanishing gives \((\partial_Y P)(z,q(z))=O(z^{N+1})\) by polynomial expansion.
But \(\partial_Y P\ne0\) and its degree in \(Y\) is smaller, contradicting the same claim.
This proves uniqueness even for two branches of one equation.

Compact support of the Gram measures then gives equality of the measures by polynomial approximation on a common bounded interval, and the singular measures follow by square root.
At the fixed finite bounds in part 1 there are only finitely many possible initial segments.
For after omitting zero rows, the row count is bounded by the term count.
Each moment through order \(N\) is a sum of a bounded number of products of coefficients and their conjugates, depending only on the finite list of identity tests of the group words involved.
This proves the finiteness assertion.

### Bounding an integer equation

Suppose now that \(A\) is integral.
Each coefficient of \(q\) at order \(n\) is integral and has modulus at most \(b K^{2n}\), since \(\|A\|\le K\).
Use the homogeneous linear system (4) on the \(M\) unknown coefficients of \(Q\).
An entry at a monomial \(z^iY^j\) is a coefficient through order \(N\) in \(z^i q(z)^j\).
There are at most \((N+1)^j\) summands, each of modulus at most \(b^j K^{2N}\).
Thus the entries of the system are integers bounded in modulus by \(B\) of (2).
It has a nonzero solution by (1).

If the rank is \(r<M\), choose \(r\) independent rows and a nonzero minor of size \(r\) there.
Set one free coordinate to that determinant and all other free coordinates to zero.
Cramer's rule gives an integral vector with all entries bounded in modulus by \(r!B^r\le H\), including the rank-zero convention of the empty determinant.
The resulting nonzero \(Q\) vanishes on the series by the contact argument.
This bound applies even when the equation originally available has arbitrary complex coefficients.

### Controlling the root at infinity

Let \(Q_m(Y)\) be the coefficient at the largest power \(z^m\) in this integer equation.
Put \(h=\mathrm t\mathbf1_{\{0\}}(X)\).
For \(t>0\), \(y(t)=q(-t)\) is given by the resolvent trace, satisfies the same equation by analyticity and decreases to \(h\) in \([0,b]\).
Thus \(Q_m(h)=0\), so \(Q_m\) has degree \(s\) with \(1\le s\le d\).
By (2), after division by \((-t)^m\),
\[
                  |Q_m(y(t))|\le R/t\qquad (t\ge1).
\]
Its leading coefficient has absolute value at least one.
For any \(t\ge R\), all the \(y(t')\) for \(t'\ge t\) therefore lie in the union of closed disks about the roots of \(Q_m\) of radius \((R/t)^{1/s}\le(R/t)^{1/d}\).
The corresponding real curve together with its limit is connected, so it lies within a single connected component of this union of at most \(d\) disks.
That component has diameter at most \(2d(R/t)^{1/d}\) by chaining overlapping disks.
This gives a bound for \(y(t)-h\) without a separation estimate for the roots.

At \(t=u^{-2}\) the positive singular values through \(u\) contribute at least one half each to \(y(t)-h\) in the trace integral.
This proves the first inequality of (3).
Integrate the positive singular mass through \(e^{-v}\) over \(v\ge0\) to obtain the absolute negative contribution to the logarithm.
Use the total mass \(b\) up to \(v=\tfrac12\log R\) and integrate \(4d R^{1/d}e^{-2v/d}\) thereafter.
The result is the second inequality of (3).
If the group satisfies C2134 (1), \(h\) is rational by that result and its denominator divides the leading coefficient of \(Q_m\) by the rational root test.
Rank is \(b-h\), proving the same bound.

### Exact laws at the sampled groups

If the law assertion of part 3 failed at increasing sizes, take violations along one such sequence of samples.
Omit all zero rows, retaining a zero row for the all-zero case if needed.
Pass to a subsequence with the same finite matrix pattern and numerical coefficients, naming its distinct group labels as a tuple.
Part 1 permits us to keep the entire singular law constant along a further subsequence.
By diagonal selection over the countable word set take a converging sequence of these markings.

The marked limit is fully residually free by C2125, part 4.
Each moment on the limit is the eventual moment on the sequence by the finite word comparisons for that order.
The common law is therefore the law on the limit, contradicting the choice of violations.
This proves the eventual law assertion.
The integer rank and integral sign on that group follow from [C2126](Yin_C_A2126_v1.md#limits).
To recover the relative inverse and kernel projection on the **sampled group**, use the uniform integer-rank conclusion of [C2126 (3)](Yin_C_A2126_v1.md#one-sided-ranks-and-actual-rationality) at the given size and label bounds.
Adding zero rows back changes neither the kernel nor the assertion on the relative inverse, which just acquires zero columns.
Finally a bound on the absolute coefficient sum of an integral matrix bounds both its term count and its finite set of possible scalar coefficients.

## Current assessment

[Selected decision](#decision-reviewed-degree-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:51 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite determination, explicit height and determinant estimates, rank denominator and simultaneous application to the matching groups. |
| argument | [Argument](#argument) | Contact of two equations and of two branches, integer coefficient bounds, connected chain of disks and the logarithmic integral, followed by marked convergence and rationality. |
| dependency | [C2134](Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Rationality of the kernel mass under the prime torsion condition, used only in the rank denominator assertion. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Fully residually free marked limits on the original events. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Integer ranks and sign on limit subgroups, and rationality of the projection and inverse on the sampled group at integer rank. |

### Decision reviewed-degree-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:55 |
| status | proved |
| reason | I accept finite determination within the stated bidegrees and the explicit logarithmic bound. In the matching application the degree bound is needed for the law and determinant comparison. Integrality and deletion there also follow without it from the separate hyperbolic input C1165. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite determination, explicit height and determinant estimates, rank denominator and simultaneous application to the matching groups. |
| argument | [Argument](#argument) | Contact of two equations and of two branches, integer coefficient bounds, connected chain of disks and the logarithmic integral, followed by marked convergence and rationality. |
| dependency | [C2134](Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Rationality of the kernel mass under the prime torsion condition, used only in the rank denominator assertion. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Fully residually free marked limits on the original events. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Integer ranks and sign on limit subgroups, and rationality of the projection and inverse on the sampled group at integer rank. |
| review | [R2104](../audits/reviews/Yin_R_A2104_v1.md#finding) | Independent verification of finite contact, integer coefficient bounds, integration and the exact law on a marked limit. |
