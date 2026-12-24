---
author: Yin
---

# Arbitrary polynomial weights on two levels with commuting conjugates

Consider the nonzero evaluations of \(f(x)-u g(x)\) with pairwise commuting \(u\)-conjugates of \(x\).
After division by the largest group coefficient modulus \(b\), all negative logarithmic moments below two are uniformly integrable at bounded degree.
The logarithmic determinant is determined up to \(O(R^{-1/2})\) by relations through length \(R\).
These estimates allow all complex coefficients and all cyclic quotient orders.
The roots of the two weights can have arbitrary locations.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the cyclic inverse of C1794](Yin_C_A1794_v1.md#the-least-singular-value), [the local comparison of C1795](Yin_C_A1795_v1.md#statement) and [the derivative bound of C1796](Yin_C_A1796_v1.md#statement).

## Statement

Let \(\Gamma=\langle u,x\rangle\) be torsion-free with \(u,x\ne1\) and
\[
           H=\langle u^{-i}x u^i:i\in\mathbb Z\rangle
                       \quad\text{abelian}.
\]
Fix \(s\ge1\) and let \(f,g\) be arbitrary complex polynomials of degree at most \(s\).
Write
\[
                   X=f(x)-u g(x),\qquad \ell(X)=\tau\log|X|
\]
with regular probability trace, counting a kernel as \(-\infty\).

1. If \(X\ne0\), let \(b\) be its largest group coefficient modulus after combining coincident labels.
   For \(t\ge2\),
   \[
         \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                            \le C_s t^{-2}(1+\log t)^2 .              \tag{1}
   \]
   In particular \(X\) is injective, \(|\ell(X)-\log b|\le C_s\), and the \(p\)-th powers of \((-\log(|X|/b))_+\) are uniformly integrable for \(0<p<2\).
2. For two markings with the same relations through length \(R\ge2s+1\) on \(u,x\) and their inverses, the evaluations of the same \(X\) vanish simultaneously, and otherwise
   \[
                        |\ell(X_1)-\ell(X_2)|\le C_s R^{-1/2}.        \tag{2}
   \]
   Even with integral coefficients the second moment in part 1 can diverge and the order in (2) is optimal.

The constants are independent of the marking, including the order of the quotient by \(H\).
Both conclusions extend to Laurent polynomials supported in a common interval of \(s+1\) consecutive integers, by right translation.

## Argument

### Exceptional coincident labels

The labels in each of the two lists \(x^i,\ u x^i\), \(0\le i\le s\), are individually distinct since \(x\) has infinite order.
An equality between lists holds exactly when \(u=x^a\) for an integer \(|a|\le s\) with the appropriate exponent difference.
This relation costs at most \(s+1\) letters and determines the entire marking since \(x\) has infinite order.
In this case (2) holds with zero error when defined, and [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) gives exponential decay in (1) on nonzero evaluations by the circle law, using at most \(2s+2\) terms.
We may therefore suppose the two lists disjoint.
If both weights vanish there is nothing to prove, and for just one nonzero weight the same circle argument applies and gives identical logarithms.

### Independent shift

For nonzero \(f,g\), factor each polynomial on the unit circle.
For example
\[
                   f(z)=a z^l\prod_j(1+r_j z^{\epsilon_j}),
        \qquad |r_j|\le1,\quad \epsilon_j\in\{-1,1\}
\]
with at most \(s\) factors, by writing \(z-c=z(1-c/z)\) for roots in the disk and factoring out \(-c\) for roots outside.
The scalar \(|a|\) lies between \(2^{-s}\) and \(s+1\) times the largest coefficient modulus of \(f\).
The lower bound follows by expansion and the upper by the mean logarithm on the circle, using [Jensen's formula](Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) and the supremum bound.
The same applies to \(g\).

Write \(\widetilde X\) for the corresponding operator with an independent infinite shift inducing the original action on \(H\).
On the compact dual of \(H\), the log weights are thus sums of constants and binomial logarithms.
Negative exponents give the same log moduli as positive exponents with conjugated coefficients.
In particular the centered variance bound [C1794 (3)](Yin_C_A1794_v1.md#an-infinite-shift-and-one-period) holds unchanged by summing the binomial bounds.
The weight with a coefficient of modulus \(b\) has an exponential lower tail relative to \(\log b\) by C1790 (4).
Using the normalization \((s+1)b\) in [C1789 (3)](Yin_C_A1789_v1.md#statement) therefore gives (1) for the independent shift as in C1794.
This includes the original operator for \([\Gamma:H]=\infty\).

For (2) the two independent shifts retain agreement through \(R\) as in [C1795](Yin_C_A1795_v1.md#restoring-the-infinite-shift).
Replacing each reversed factor by its forward conjugate preserves the two log weights, hence preserves \(\ell(\widetilde X)\) by the stationary determinant formula of C1789.
The extracted monomials have modulus one.
The changed polynomials, with the same change for both markings, have the factorizations of C1794 after padding with constant factors.
Thus [C1795 (1)](Yin_C_A1795_v1.md#statement) gives (2) for the independent shifts.

### The phase on a finite orbit

Suppose \(d=[\Gamma:H]<\infty\), put \(x_i=u^{-i}x u^i,\ v=u^d\), and take \(k=h(v)\) and \(K=|k|\) as in C1794.
On the invariant subgroup of \(H\), \(h\) is injective by the average projection there.
For every \(|j|\le s\),
\[
                 (u x^j)^d=v\prod_{i=0}^{d-1}x_i^j
\]
is an invariant element of \(H\) of image \(k+d j\).
If this integer were zero, torsion-freeness would give \(u=x^{-j}\), excluded by the disjoint lists.
This proves exactly [C1796 (1)](Yin_C_A1796_v1.md#statement).

Use \(Y,B\) from that result with the original \(f,g\).
Writing \(L=1+\log d\), we have
\[
           \|B\|_2\le C_s L^2,\qquad
           |\ell(X)-\ell(\widetilde X)|=\frac{|\mathbb E B|}{d}
                 \le C_s \frac{L^2}{\sqrt{d\max(K,d)}} .            \tag{3}
\]
Indeed the phase identity follows by the same two traces and conditional circle mean as in [C1794](Yin_C_A1794_v1.md#cancellation-over-one-period), since C1796 gives integrability and excludes \(Y=1\) almost surely.
The bounds are [C1796 (2) and (3)](Yin_C_A1796_v1.md#statement).

Because \(L^4\le C d L^2\), the second moment in (3) is sufficient for the [least singular value estimate of C1794](Yin_C_A1794_v1.md#the-least-singular-value).
Specifically, in C1794 (5) take the weight with a coefficient of modulus \(b\) on the diagonal, with \(b\) replacing \(M\).
The maximum of its \(d\) negative logs relative to \(b\) has second moment \(O_s(L^2)\) by the exponential lower tail.
The dyadic interval maximum there has second moment \(O_s(d L^2)\) by the variance bound above.
Thus (3) yields the same bound \(O_s(d L^2)\) for the second moment of \(\log^+(b\|X_\chi^{-1}\|)\) in the \(d\)-site matrices.
Changing the wrap by rank at most one costs at most
\(\min(1/d,C_s L^2/t^2)\) in (1), by the argument following C1794 (6).
As there, splitting at \(d=t^2\) proves (1).

In comparing nonisomorphic markings the identification bound [C1795 (2)](Yin_C_A1795_v1.md#statement) gives \(R\le C(dL+K)\) for each finite quotient.
Multiplying (3) by \(\sqrt R\) therefore costs at most \(C_s L^{5/2}/\sqrt d\), which is bounded in \(d\).
Isomorphic markings have identical logarithms.
This and the independent shift comparison prove (2).

Finally (1) excludes a kernel, bounds the negative logarithmic integral relative to \(b\) and gives the asserted uniform integrability by tail integration.
The upper bound follows from \(\|X\|\le(2s+2)b\).
The [integral Heisenberg example of C1794](Yin_C_A1794_v1.md#consequences) and the [lamp comparison of C1795](Yin_C_A1795_v1.md#restoring-the-infinite-shift) apply with degree one.
This proves both sharpness assertions.

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-polynomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:15 |
| status | open |
| reason | The disjoint label test, branch choices, spectral estimate and local comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform moments below two, the optimal determinant accuracy from a finite radius and both endpoint examples for arbitrary polynomial weights. |
| argument | [Argument](#argument) | The integer obstruction follows from torsion-freeness. The logarithmic derivative estimate controls the single extra singular value and the signed finite quotient cost. |
| dependency | [C1796](Yin_C_A1796_v1.md#decision-initial) | The second moment in (2) and signed estimate (3). |
| dependency | [C1795](Yin_C_A1795_v1.md#decision-reviewed-cyclic-locality) | Independent shift comparison, identification bound and sharp lamp example. |
| dependency | [C1794](Yin_C_A1794_v1.md#decision-reviewed-cyclic-moments) | Variance, average projection, cyclic trace and inverse estimates and critical example. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Circle mean formula. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and stationary tail (3). |

### Decision reviewed-arbitrary-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:18 |
| status | proved |
| reason | I accept the proof and endpoint examples after the independent finding and the separate inspection of C1796. I clarified the nonzero and normalization hypotheses in the introduction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform moments below two, the optimal determinant accuracy from a finite radius and both endpoint examples for arbitrary polynomial weights. |
| argument | [Argument](#argument) | The integer obstruction follows from torsion-freeness. The logarithmic derivative estimate controls the single extra singular value and the signed finite quotient cost. |
| dependency | [C1796](Yin_C_A1796_v1.md#decision-reviewed-orbit-separation) | The second moment in (2) and signed estimate (3). |
| dependency | [C1795](Yin_C_A1795_v1.md#decision-reviewed-cyclic-locality) | Independent shift comparison, identification bound and sharp lamp example. |
| dependency | [C1794](Yin_C_A1794_v1.md#decision-reviewed-cyclic-moments) | Variance, average projection, cyclic trace and inverse estimates and critical example. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Circle mean formula. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4). |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and stationary tail (3). |
| review | [R1759](../audits/reviews/Yin_R_A1759_v1.md#finding) | Independent inspection of the entire result, conditional on the separately reviewed estimates in C1796. |
