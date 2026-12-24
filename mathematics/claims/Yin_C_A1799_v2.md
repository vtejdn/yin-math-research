---
author: Yin
---

# Sharp uniform convergence of Mahler measures under monomial substitution

A Laurent polynomial with \(k\) terms and support diameter \(D\) changes logarithmic Mahler measure by at most \(C_k D/\rho\) under a monomial substitution whose shortest new relation has length \(\rho>D\).
Neither the dimensions nor the coefficients enter the constant.
Already with three fixed exponents, varying integral coefficients force this order of error.
The same upper bound works for convex Lipschitz functions of a vector of logarithms, whereas a single coupling that controls the absolute change of that vector needs one logarithm in general.

I obtained the sharp bounds on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They replace the two-logarithm loss of [v1](Yin_C_A1799_v1.md#statement) by the conditional drift estimate of [C1803](Yin_C_A1803_v1.md#statement).
I give an exact computation for the varying trinomial of v1 and a separate example for the cost of joint coupling.
The fixed-polynomial asymptotics of v1 retain their own proof and scope.
For comparison, [Brunault, Guilloux, Mehrabdollahei and Pengo, Theorem 4.1 on p. 1420](../literature/pdf/BGMP24.pdf#page=15) have an explicit error
\(8(36ek)^{n-1}\log^n(\rho)(D/\rho)^{1/(k-1)}\)
for \(k,n\ge2\) above their threshold (2.2).
Their section 4.1 gives faster convergence in the absence of torus zeros.
Neither comparison is a premise here.

## Statement

Let \(P_1,\ldots,P_d\) be nonzero complex Laurent polynomials in \(n\) variables with at most \(k\) terms in total.
Let \(D\) be the largest of the diameters of the individual supports in the maximum norm.
For an integral \(m\times n\) matrix \(A\), form \((P_i)_A\) by replacing each exponent \(a\) by \(Aa\), and set
\[
           \rho=\min\{\|v\|_\infty:0\ne v\in\mathbb Z^n,\ Av=0\}
\]
with minimum \(+\infty\) for the empty set.
Let \(F\) have the joint law of \((\log|P_i|)_{i=1}^d\) at one Haar point on the original torus and \(F_A\) the corresponding law after the substitution.

Suppose \(\rho>D\).
The laws coincide for \(D=0\) or \(\rho=\infty\).
Otherwise put \(h=D/\rho\).
For a convex \(1\)-Lipschitz function \(\Phi\) on \(\mathbb R^d\) with the \(\ell^1\) norm,
\[
                 |\mathbb E\Phi(F_A)-\mathbb E\Phi(F)|\le C_k h .     \tag{1}
\]
In particular for \(P\) alone, using the logarithmic Mahler measure \(m(P)=\int\log|P|\),
\[
                       \boxed{|m(P_A)-m(P)|\le C_k D/\rho}.           \tag{2}
\]
One coupling of the two vector laws satisfies
\[
       \mathbb E\|F_A-F\|_1\le C_k h\log(2/h),\qquad
       \mathbb E\|F_A-F\|_1^p\le C_{k,p} h\quad(1<p<\infty).           \tag{3}
\]
The three orders in (1)–(3), including both costs in (3), are sharp in general.
For (2) a sequence of trinomials suffices, and for (3) two fixed binomials suffice.

## Argument

### Coupling and convexity

Remove one monomial of coefficient one at a support exponent of each polynomial by division, leaving at most \(k-d\) nonconstant labels \(b_j\) across the lists, each of maximum norm at most \(D\).
This preserves all moduli before and after substitution.
The lists remain individually free of collisions by \(\rho>D\).
Normalize each maximum coefficient modulus to one, translating the two random vectors by the same constant vector and adjusting \(\Phi\) by translation of its input.
The assertions are unchanged.
If \(D=0\), all the logarithms are constant.
For \(D>0\) use the two image groups in the torus of the labels, as in [v1](Yin_C_A1799_v1.md#passing-to-the-torus-of-the-terms).
They are the images under the lists of characters with labels \(b_j\) and \(Ab_j\) respectively, hence compact connected with Haar pushforwards.
A character with label \(u\) is trivial on the second group just when \(A\sum_j u_j b_j=0\).
If \(D\|u\|_1<\rho\) this is equivalent to triviality on the first group.
This proves equality of laws at \(\rho=\infty\) by Fourier uniqueness.

For \(\rho\ge3D\) finite, apply [C1803](Yin_C_A1803_v1.md#statement) with \(N=\lceil\rho/D\rceil-1\).
Each polynomial uses some of the common coordinates and perhaps the constant.
The coupling of the two image points \(Y,Y_A\) is independent of every polynomial.
The sum of their individual bounds (1) there gives
\[
       \mathbb E\|\mathbb E(F_A-F\mid Y)\|_1+
       \mathbb E\|\mathbb E(F_A-F\mid Y_A)\|_1\le C_k h .
\]
Conditional Jensen gives
\[
 \mathbb E\Phi(F_A)
     \ge \mathbb E\Phi(F+\mathbb E(F_A-F\mid Y))
     \ge \mathbb E\Phi(F)-C_k h.
\]
Interchanging the two points proves (1), and taking one polynomial and the identity function gives (2).
Estimate (3) follows from C1803 (2) and the elementary inequality \((\sum |a_i|)^p\le d^{p-1}\sum |a_i|^p\).
For \(D<\rho<3D\) all upper bounds follow by independent sampling and the Lipschitz condition since each normalized logarithm has bounded moments of every fixed positive order by [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).

### An exact difference for three terms

Take \(A_N=(1,N)\) for integers \(N\ge2\), so \(\rho=N\), and take
\[
                       P_N(z,w)=N+1-w^{-1}-Nz,\qquad D=1.
\]
Apply [the ordinary circle mean formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) first in \(z\).
Since \(|N+1-w^{-1}|\ge N\), a second application in \(w\) gives \(m(P_N)=\log(N+1)\).
After substitution and multiplication by \(z^N\) we get
\[
                (N+1)z^N-1-Nz^{N+1}
                    =(z-1)\left(\sum_{j=0}^{N-1}z^j-Nz^N\right).
\]
No root has modulus greater than one by the triangle inequality for the second factor.
The leading coefficient has modulus \(N\), so the substituted mean is \(\log N\).
This gives the exact difference \(-\log(1+1/N)\) and proves sharpness of (1) and (2).

### Two fixed binomials and all couplings

Use the same substitution with \(1-z,1-w\), again with \(D=1\).
Write \(\|t\|\) for the distance to the nearest integer and put
\[
                    L(t)=\log(2\sin(\pi t)),\qquad 0<t\le1/2.
\]
The two original coordinates are \(L(t),L(b)\) with independent \(t,b\) uniform on \([0,1/2]\).
The substituted pair has the form \(L(t'),L(\|Nt'\|)\).
These parametrizations hold under any coupling almost surely since \(L\) is strictly increasing with a measurable inverse and \(\|Nu\|=\operatorname{dist}(N\|u\|,\mathbb Z)\) for integer \(N\).

For each \(1/N\le t\le1/8\), a proportion bounded below of \(b\)'s satisfy
\[
                       1/8\le b\le1/4,\qquad
                              |b-\|Nt\||\ge 1/32 .
\]
Indeed the excluded subinterval within this range has length at most \(1/16\).
For these pairs the cost in \(\ell^1\) is at least \(c/(Nt)\) for every \(t'\).
If \(|t'-t|\ge1/(64N)\), integrate \(L'(x)=\pi\cot(\pi x)\) for the first \(1/(64N)\) from \(t\) towards \(t'\).
There \(L'(x)\ge c/t\) since \(t\ge1/N\) and \(t\le1/8\).
If \(|t'-t|<1/(64N)\), then \(|b-\|Nt'\||\ge1/64\) by the Lipschitz bound for distance to the integers.
The second logarithm changes by at least an absolute positive constant by integrating \(L'\) on the first \(1/64\) from \(b\) in the appropriate direction.

Integrating the cost over \(1/N\le t\le1/8\) gives a lower bound of order \((\log N)/N\) for large \(N\).
Integrating its \(p\)-th power just over \(1/N\le t\le2/N\) gives a lower bound of order \(1/N\).
These apply to every coupling, proving the claimed sharpness of (3).

## Current assessment

[Selected decision](#decision-reviewed-sharp-mahler)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:49 |
| status | open |
| reason | The new sharp bounds, joint coupling and lower examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform bounds for logarithmic Mahler measure, convex tests of joint logarithms and vector coupling costs. |
| argument | [Argument](#argument) | Use conditional drift in the common torus of the terms. Exact circle means and the geometry of a pair of logarithms give the lower bounds. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-initial) | The same coupling in (1) and (2) for the entire list of logarithms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) for all normalized logs at bounded ratios. |
| dependency | [Den09 U1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | One-variable circle mean formula including unit circle roots. |

### Decision reviewed-sharp-mahler

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:52 |
| status | proved |
| reason | I accept the sharp rate. The same coupling supplies both conditional mean bounds for the convex test, while the two fixed binomials force the additional logarithm for joint absolute cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform bounds for logarithmic Mahler measure, convex tests of joint logarithms and vector coupling costs. |
| argument | [Argument](#argument) | Use conditional drift in the common torus of the terms. Exact circle means and the geometry of a pair of logarithms give the lower bounds. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | The same coupling in (1) and (2) for the entire list of logarithms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) for all normalized logs at bounded ratios. |
| dependency | [Den09 U1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | One-variable circle mean formula including unit circle roots. |
| review | [R1766](../audits/reviews/Yin_R_A1766_v1.md#finding) | Independent inspection of all bounds, the two lower examples, the cited inputs and the comparison with the journal theorem. |
