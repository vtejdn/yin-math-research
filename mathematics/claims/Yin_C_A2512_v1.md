---
author: Yin
---

# Recovering a monic integral polynomial at norm two without a path assumption

I worked out this proposed application of the Laurent family in [C2511](Yin_C_A2511_v1.md#statement) for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
It would remove the shortest segment hypothesis of [C2505](Yin_C_A2505_v1.md#recovering-integer-coefficients) at the expense of restricting to torsion-free groups and allowing the near-equality tolerance to depend on matrix size.
Both the Laurent family and the argument below need review.

## Statement

Let \(G\) be torsion-free and \(X=X^*\in M_k(\mathbb ZG)\) have infinite spectrum \(K\) in the regular representation.
Let \(P\) be a real monic polynomial of degree \(d\ge1\).
If \(\|P(X)\|\le2\), then \(P\in\mathbb Z[t]\).

For fixed \(k,d\) and \(L\ge1\), there should also be a uniform \(\eta_*>0\) such that whenever \(\|X\|\le L\) and \(\|P(X)\|\le2+\eta\) for \(0\le\eta\le\eta_*\), there is a monic \(Q\in\mathbb Z[t]\) of degree \(d\) with
\[
             \|Q(X)\|\le2,\qquad
             \|P(X)-Q(X)\|\le(2d-1)\eta.                              \tag{1}
\]
The infinitude hypothesis remains in force.
This would give [C2498 (4)–(6)](Yin_C_A2498_v1.md#one-polynomial) with \(Q\) and allow [C2503](Yin_C_A2503_v1.md#group-matrices) for commuting inputs satisfying the test individually.

## Argument

### Two averages

At equality, [C2505](Yin_C_A2505_v1.md#the-full-inverse-image) gives \(K=P^{-1}([-2,2])\), with all preimages real.
The last argument of [C2510](Yin_C_A2510_v1.md#the-spectral-test) bounds the number of new group elements per power uniformly, since the monic cosine polynomials are bounded by two on \([-2,2]\) at every degree.
Use [C2511](Yin_C_A2511_v1.md#statement) to take an irreducible monic \(F(t,z)\) of degree \(b\) in \(t\), depending on \(z\), with all roots in \(K\) on the unit circle.
Write
\[
                 F(t,z)=\sum_{j=-r}^r f_j(t)z^j,\qquad
                 f_{-j}=f_j\in\mathbb Z[t],\qquad f_r\ne0,\quad r>0.
\]

Write \(m\) for Haar probability on the circle, and let \(\mu\) be the probability obtained by taking all \(d\) roots of \(P(t)=z+z^{-1}\) with equal weights for \(z\) of law \(m\), including multiplicity.
It has support \(K\).
Its logarithmic potential at \(x\) equals
\[
        \int \log|x-t|\,d\mu(t)
          =\frac1d \int\log|P(x)-z-z^{-1}|\,dm(z)
          =\frac1d G_0(P(x)),
\]
where \(G_0(u)=\log\max\{|z|:z^2-uz+1=0\}\) as in [C2498](Yin_C_A2498_v1.md#one-polynomial).
The identities follow from monicity and Jensen's formula.

Integrate \(\log|F(t,z)|\) against \(\mu\times m\).
For each \(z\) on the circle the first integral in \(t\) is zero by the root condition and monicity.
The positive part is bounded, so the order can be reversed.
Jensen in \(z\) now gives
\[
        0\ge \int\log|f_r(t)|\,d\mu(t)\ge0,
\]
since \(f_r\) has nonzero integer leading coefficient and the potential is nonnegative.
All its roots lie in \(K\) and its leading coefficient is a unit.
For \(\mu\)-almost every \(t\), all roots of \(z^r F(t,z)\) have modulus one, using equality in Jensen and the reciprocal symmetry.
Thus \(|f_j(t)|\le 2^{2r}|f_r(t)|\) throughout \(K\) by continuity.
A root of \(f_r\) would give a common algebraic root of all \(f_j\), contradicting irreducibility over \(\mathbb Q(z)\) and the nonconstant dependence on \(z\).
So \(f_r=\pm1\), and the unit circle root condition holds everywhere on \(K\).

### The product of outer roots

For \(t\notin K\) let \(U(t)\) be the product of the \(r\) roots outside the circle of \(z^r F(t,z)\).
There are no unit roots there by the defining property of \(F\).
The product is holomorphic and nonzero since the two clusters are separated, and it is integral over \(\mathbb Z[t]\) along with its inverse since both end coefficients are units.
By Jensen,
\[
                 \log|U(t)|=\int\log|F(t,z)|\,dm(z).
\]
It goes continuously to zero at \(K\) by the unit root conclusion and behaves as \(b\log|t|+o(1)\) at infinity.
Consequently \(\log|U(t)|=(b/d)G_0(P(t))\) by the maximum principle applied to the difference.
With \(\phi(u)\) the root of \(z^2-uz+1=0\) of modulus larger than one, this gives near infinity
\[
                      U(t)^d=\pm\phi(P(t))^b.
\]
The ratio has constant modulus one and is real on the large positive ray.

The Laurent expansion of \(U\) at infinity has rational coefficients.
Indeed for large positive \(t\) the expansion of its logarithmic modulus is
\[
 b\log t-\sum_{j\ge1}\frac{t^{-j}}j
           \int\sum_{F(x,z)=0} x^j\,dm(z).
\]
The inner power sums are integral Laurent polynomials by Newton's identities, so their circle means are integers.
Exponentiating and choosing the sign on that ray yields the rational expansion.
Writing \(C_b(z+z^{-1})=z^b+z^{-b}\) gives
\[
                  C_b(P(t))=\pm(U(t)^d+U(t)^{-d}).
\]
The polynomial on the left therefore has rational coefficients and is integral over \(\mathbb Z[t]\), hence belongs to \(\mathbb Z[t]\).
Comparing successive top coefficients in this monic composition gives \(P\in\mathbb Q[t]\).
The same integrality argument using monicity of \(C_b\) gives \(P\in\mathbb Z[t]\).

### Uniform recovery

The proposed compactness step for (1) takes a sequence of counterexamples with \(\eta\to0\).
The number of group labels and the absolute coefficients of the matrices are bounded by the fixed size and norm bounds.
Pass to the subgroups generated by the labels, with a fixed pattern of coefficients and a converging sequence of marked groups.
This amounts to stabilizing each word relation on a diagonal subsequence.
The limit is torsion-free since each relation \(w^m=1\), \(m\ge1\), forces \(w=1\) throughout the sequence whenever it holds.
The limiting matrix has infinite spectrum since at each fixed degree the coefficient arrays of the powers stabilize up to relabeling, preserving their linear independence.
For the same reason the polynomials \(P\) have bounded coefficients, by inverting a fixed nonsingular minor of the arrays through degree \(d\) and using the bounded norm of \(P(X)\).

Take a coefficient limit \(Q\).
Testing on finitely supported vectors gives norm at most two for this polynomial of the limiting matrix, so \(Q\) is monic integral by the exact case.
On the original sequence the norm of \(Q\) evaluated on the matrices is at most \(2+o(1)\).
The gap in [C2503](Yin_C_A2503_v1.md#diameter) forces this norm to be at most two eventually.
Now [C2505 (3)](Yin_C_A2505_v1.md#the-full-inverse-image) yields (1), contradicting the counterexamples.

## Current assessment

[Selected decision](#decision-reviewed-integral-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:57 |
| status | open |
| reason | The proposed proof needs inspection, including the Laurent family used as input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact integrality, uniform recovery and consequences for commuting matrices. |
| argument | [Argument](#argument) | Two averages, product of outer roots and compactness argument. |
| dependency | [C2511](Yin_C_A2511_v1.md#decision-initial) | Proposed Laurent family for an infinite spectrum and a linearly growing union of supports. |
| dependency | [C2510](Yin_C_A2510_v1.md#the-spectral-test) | Bound for new positions at every degree when the norm is at most two. |
| dependency | [C2505](Yin_C_A2505_v1.md#decision-reviewed-one-segment) | Full inverse image and sharp stability (3). |
| dependency | [C2503](Yin_C_A2503_v1.md#decision-reviewed-diameter) | Uniform gap above two for integral symmetric matrices and commuting family conclusions. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single matrix spectral law and logarithmic bound. |

### Decision reviewed-integral-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:18 |
| status | proved |
| reason | Reciprocity and the two logarithmic averages force both extreme coefficients to be units. The resulting product of outer roots recovers the polynomial, and the integral norm gap then makes the compactness argument uniform. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact integrality, uniform recovery and consequences for commuting matrices. |
| argument | [Argument](#argument) | Two averages, product of outer roots and compactness argument. |
| dependency | [C2511](Yin_C_A2511_v1.md#decision-reviewed-laurent-family) | Laurent family for an infinite spectrum and a linearly growing union of supports. |
| dependency | [C2510](Yin_C_A2510_v1.md#the-spectral-test) | Bound for new positions at every degree when the norm is at most two. |
| dependency | [C2505](Yin_C_A2505_v1.md#decision-reviewed-one-segment) | Full inverse image and sharp stability (3). |
| dependency | [C2503](Yin_C_A2503_v1.md#decision-reviewed-diameter) | Uniform gap above two for integral symmetric matrices and commuting family conclusions. |
| dependency | [C2498](Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single matrix spectral law and logarithmic bound. |
| review | [R2486](../audits/reviews/Yin_R_A2486_v1.md#finding) | Independent verification of the full statement and argument, the input interfaces, exact integrality and the uniform approximation including its applications. |
