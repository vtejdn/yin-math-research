---
author: Yin
---

# Sharp uniform bounds on the mass of intervals over a free group

A power estimate at a prescribed spectral point can have a constant depending on the point.
For free group matrices one can make the constant uniform along the real line after deleting the atoms.
Even the exponent can be given using the rank and word length alone.
For the singular law of a general matrix the optimal exponent on the entire half-line is half the optimal one at zero.

I derived these estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
[Sauer, Theorem 5.29](../literature/pdf/Sau02--thesis.pdf#page=88) gives qualitative rationality and positivity in the absence of a gap, finiteness of the set of atoms and piecewise smoothness for selfadjoint group matrices on virtually free groups.
The algebraicity of the Cauchy transform used in its proof makes the density monotone on finitely many intervals after further subdivision.
We include a derivation on the free group to specify the precise ingredients of the uniform estimate.

## Statement

Let \(\Gamma\) be a free group with fixed basis, and \(P\) a finite rectangular matrix over \(\mathbb C\Gamma\) with reduced word lengths at most \(D\), \(D\ge1\) integral.
Use the regular trace summed over the matrix diagonal, regular rank \(r>0\) of \(P\), and for a bounded selfadjoint matrix \(B\) let \(\mu_B\) be its spectral measure in this trace.
Write \(\mu_B^c\) for the measure remaining after removal of all point masses, with no renormalization.

1. For selfadjoint \(P\) and every real interval \(I\) of finite length,
   \[
                         \mu_P^c(I)\le C_P |I|^{1/(2rD)}.                  \tag{1}
   \]
2. For general \(P\), uniformly for \(0\le a\le b\),
   \[
             \mu_{|P|}^c([a,b])
                 \le C_P (b^2-a^2)^{1/(4rD)},\qquad
             \mu_{|P|}^c([a,b])
                 \le C'_P (b-a)^{1/(4rD)} .                            \tag{2}
   \]

The constants are finite and can depend on \(P\).
The exponents in (1) and (2) are optimal for each \(r,D\), even over the infinite cyclic group.
For (1) one can use integral selfadjoint matrices.
In (2) the obstruction already occurs at a strictly positive singular value, both for integral rectangular matrices and for complex square matrices.
Setting \(a=0\) in the first estimate in (2) recovers the optimal exponent \(1/(2rD)\) of [C1740](Yin_C_A1740_v1.md#statement) for small positive singular mass near zero.

## Argument

### Shifting at an atom

For a selfadjoint \(P\) we claim that for each real \(u\),
\[
             \mu_P\{x:0<|x-u|\le s\}\le C_{P,u} s^{1/(2rD)}
                                            \qquad(0<s\le1).                \tag{3}
\]
The case \(u=0\) is [C1740 (1)](Yin_C_A1740_v1.md#statement).
For \(u\ne0\), work over the realized free division ring of [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
It is closed under adjoints, since the group algebra is and taking adjoints respects inversion.
Take a full principal submatrix of \(P-uI\) of the same rank as that shift.
Indeed if a diagonal entry is nonzero use it as a pivot.
Otherwise if the matrix is nonzero use an off-diagonal entry together with its adjoint in a two-by-two principal pivot.
In each case the Schur complement is selfadjoint.
Induction there and adjoining the pivot indices gives the required full principal submatrix by the same block elimination, since ranks add.
At rank zero (3) is immediate.

This submatrix has the form \(B-uI\) for \(B\) a principal submatrix of \(P\), of rank at most \(r\).
By [C1741 (1)](Yin_C_A1741_v1.md#statement) and its singular mass consequence, the full shift has exponent at least \(1/(2rD)\), using a gap if \(B=0\).
The comparison [C1740 (3)](Yin_C_A1740_v1.md#passing-to-a-full-submatrix) transfers the bound to \(P-uI\), proving (3).

### The algebraic transform

It suffices to work on the subgroup of the letters occurring, since restriction to this free subgroup preserves the trace law.
Take a selfadjoint free group matrix \(A\).
We recall the algebraicity at the step of [Sauer, Theorems 5.21 and 5.29](../literature/pdf/Sau02--thesis.pdf#page=83) passing from the rational series to the Cauchy transform.
Here is a direct proof in this case.

Choose an integer \(l\ge1\) at least the maximum word length of \(A\).
Represent each term in entry \((i,j)\) by a directed path of length \(l\) from \(j\) to \(i\), using separate intermediate vertices.
Take the letters from right to left, padding by identity steps.
Put its coefficient on one step and coefficient one on the others.
Let \(T\) be the resulting adjacency matrix, with targets in rows, writing \(T=\sum_b T_b b\) for \(b\) a signed basis letter or the identity \(e\).
On the original vertices the compression of \(T^{kl}\) is \(A^k\), and other positive powers compress to zero.

For a signed letter \(a\), let \(H_a(z)\) sum the matrix weights of all walks on the free group tree from the identity back to it with the edge to \(a\) deleted.
Use \(zT_b\) on a step of left multiplier \(b\), including identity loops, with later factors on the left.
Separate the last return segment, either a loop or an excursion beginning with \(b\) and ending with \(b^{-1}\).
Translation of the portion between these steps by right multiplication gives the same tree with the edge to \(b^{-1}\) deleted.
Thus the formal series with constant terms \(I\) satisfy
\[
           H_a=I+\left(zT_e+
                   \sum_{b\ne e,a}z^2 T_{b^{-1}} H_{b^{-1}}T_b\right)H_a .
\]
For the unrestricted series use the same equation with no letter excluded apart from \(e\) in the sum.
The empty alphabet just gives a geometric series.

All entries are algebraic over \(\mathbb C(z)\).
Indeed after bringing the right sides to the left the Jacobian in the unknown entries is the identity at \(z=0\).
At the solution it is therefore invertible in the field generated by the entries over \(\mathbb C(z)\).
Any derivation over \(\mathbb C(z)\) must annihilate all entries by differentiating the equations.
If a maximal algebraically independent subset of the entries were nonempty, differentiation in one of those variables would extend to this field, a contradiction.
For the extension, adjoin each remaining algebraic element \(\alpha\) successively and use the derivative of its minimal polynomial relation to prescribe its derivative.
The coefficient of that derivative is the nonzero polynomial derivative at \(\alpha\) by characteristic zero.
This rule respects the ideal of the relation and extends by the quotient rule.

Taking the diagonal sum at the original vertices in the unrestricted series gives \(\sum_{k\ge0}\mathrm t(A^k) z^{kl}\), algebraic also over \(\mathbb C(z^l)\) by finite extension.
Hence
\[
                        G(w)=\int\frac{d\mu_A(x)}{w-x}
\]
is algebraic over \(\mathbb C(w)\) by its convergent series at infinity and analytic continuation in the upper half-plane.

### From boundary values to monotonicity

Outside the finitely many real zeros of the leading coefficient and discriminant of a minimal polynomial of \(G\) cleared of denominators, the upper half-plane branch extends holomorphically across each real point.
Indeed the distinct simple roots continue separately in a disk by the implicit function theorem, and one matches \(G\) on the connected upper half-disk.
On each remaining interval the measure has real analytic density
\[
                         f(x)=-\pi^{-1}\operatorname{Im}G(x)
\]
with this continuation, as in [Sauer (5.5)](../literature/pdf/Sau02--thesis.pdf#page=89).
To see the measure identity, \(-\pi^{-1}\operatorname{Im}G(x+iy)\) is convolution with \(y/(\pi(x^2+y^2))\).
Against continuous functions of compact support this converges to the measure since the kernels have integral one and mass outside any fixed neighborhood of zero tending to zero.
Within a continuation interval it also converges locally uniformly to \(f\).
Only atoms can remain at the discarded points.

Both \(f\) and its derivative are algebraic on the interval.
For \(f\) combine the branch with the conjugate branch obtained by reflection, and for its derivative differentiate the polynomial relation in characteristic zero.
If the derivative is not identically zero, its minimal polynomial after clearing denominators has a nonzero constant coefficient as a polynomial in the function variable.
The zeros of the derivative are among the finitely many zeros of this coefficient.
Consequently on a compact interval containing the spectrum we can cut at finitely many points so that each open piece has monotone density.

For \(A=P\) selfadjoint apply (3) at these finitely many endpoints.
On each piece an interval of length \(s\le1\) or less has mass for the continuous part at most that of the corresponding length placed against the endpoint of greater density, by monotonicity.
The endpoint itself has been removed.
Summing gives (1), with larger lengths handled by the total mass.
For \(A=P^*P\), the rank is \(r\) and lengths are at most \(2D\).
The square root transports the continuous part since it is one-to-one on the nonnegative half-line.
Applying (1) gives the first estimate in (2).
For the second first intersect with \([0,\|P\|]\), where the square map is Lipschitz.

### Optimality for a selfadjoint matrix

On the circle write \(x\) for the generator, \(R\) for the permutation reversing \(r\) coordinates and \(J_r\) for the superdiagonal matrix with ones.
For \(l\ge1\) set
\[
                   A_l=R\big((2-x-x^{-1})^l I_r+J_r\big).
\]
This is integral selfadjoint since \(R=R^*\) and \(RJ_r\) is real symmetric.
The rank is \(r\).
At \(x=e^{i\theta}\) near one the smallest absolute eigenvalue is comparable to \(|\theta|^{2lr}\), since the determinant in modulus is \((2-2\cos\theta)^{lr}\) and the other \(r-1\) singular values stay bounded above and away from zero.
There are no atoms.
Indeed for each fixed scalar \(a\), the determinant of \(A_l-a I_r\) is a polynomial with nonzero leading term in the nonconstant scalar \((2-x-x^{-1})^l\).
It has only finitely many zeros on the circle.
Taking \(l=D\) proves optimality of (1).

### Optimality at a positive singular value

Take \(l=2D\).
There is an integral rectangular matrix \(P\) of word length at most \(D\) with
\[
                         P^*P=K I_r+A_{2D}                                \tag{4}
\]
for a sufficiently large positive integer \(K\).
To see this, pair each Laurent monomial \(x^k e_{ij}\) apart from the constant diagonal terms with \(x^{-k} e_{ji}\), including the case \(i=j,\ k\ne0\) and also \(i\ne j,\ k=0\).
For a common nonzero integer coefficient \(b\), take \(|b|\) rows
\[
                      x^p e_i^{\mathsf T}+
                     \operatorname{sign}(b)x^q e_j^{\mathsf T}
\]
where \(-D\le p,q\le D\) and \(q-p=k\).
Such choices exist by \(|k|\le2D\).
In the Gram matrix the cross terms give this pair and the remaining contributions are constant diagonal integers.
Add single coordinate rows to reach the required diagonal, choosing \(K\) large enough for each difference to be nonnegative and for \(K>\|A_{2D}\|\).
This proves (4).

One can also take a square complex \(P\) by [Dritschel and Rovnyak, Theorem 2.1, p. 4](../audits/literature/DR10/Yin_U002.md#dr10-u002).
The positive Laurent matrix on the right of (4) has degree at most \(2D\), so use its square factor \(H\) of degree at most \(2D\) with \(H^*H\) equal to that matrix and set \(P=x^{-D}H\).

In both cases the singular measure is the pushforward of the atomless eigenvalue measure of \(A_{2D}\) by \(v\mapsto\sqrt{K+v}\).
This map and its inverse are Lipschitz on the respective compact spectral intervals.
Thus an interval of radius \(s\) about \(\sqrt K\) has mass at least a constant times \(s^{1/(4rD)}\) for small positive \(s\), proving optimality in (2).

## Current assessment

[Selected decision](#decision-reviewed-uniform-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:48 |
| status | open |
| reason | The uniformity in the center and the optimal examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform continuous spectral and singular interval bounds, sharpness for every rank and length and the integral and square examples. |
| argument | [Argument](#argument) | Principal submatrices of shifts, algebraic return series and monotonicity of the density, positive shifts and the two Gram constructions. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure in the argument at atoms. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular estimate at zero and the full submatrix comparison. |
| dependency | [C1741](Yin_C_A1741_v1.md#decision-reviewed-support-diameter) | Rank-sensitive estimate for the full shift. |
| dependency | [DR10, Theorem 2.1](../audits/literature/DR10/Yin_U002.md#dr10-u002) | Accepted matrix polynomial factorization at statement level for the square example only. |
| support | [Sau02, Chapter 5](../audits/literature/Sau02/readme.md#yin) | Qualitative comparison and Cauchy transform method, proved here at the needed scope. |

### Decision reviewed-uniform-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:53 |
| status | proved |
| reason | I accept both estimates and both sharpness constructions after R1702 confirmed the rank comparison for shifts, the monotonicity argument and the degree bounds for the Gram factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform continuous spectral and singular interval bounds, sharpness for every rank and length and the integral and square examples. |
| argument | [Argument](#argument) | Principal submatrices of shifts, algebraic return series and monotonicity of the density, positive shifts and the two Gram constructions. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure in the argument at atoms. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular estimate at zero and the full submatrix comparison. |
| dependency | [C1741](Yin_C_A1741_v1.md#decision-reviewed-support-diameter) | Rank-sensitive estimate for the full shift. |
| dependency | [DR10, Theorem 2.1](../audits/literature/DR10/Yin_U002.md#dr10-u002) | Accepted matrix polynomial factorization at statement level for the square example only. |
| support | [Sau02, Chapter 5](../audits/literature/Sau02/readme.md#yin) | Qualitative comparison and Cauchy transform method, proved here at the needed scope. |
| review | [R1702](../audits/reviews/Yin_R_A1702_v1.md#finding) | Independent inspection of both uniform estimates, optimal examples and cited interfaces. |
