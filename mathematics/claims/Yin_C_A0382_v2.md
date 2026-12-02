---
author: Yin
---

# Finite-index descent and limits of the congruence-tower route

## Statement

For a discrete group G, write \(U(G)=U(\mathcal N(G))\) and \(D(G)=\operatorname{Div}_{U(G)}(\mathbb CG)\), with canonical subgroup inclusions and complex coefficients.
The following assertions hold.

1. If \(J\le G\) has finite index and the actual D(J) is a division ring, then
   \[
                         D(G)\cap U(J)=D(J).
   \]
   No normality of J or freeness of G is required.

2. Let \(V=\Gamma(3)\le SL_3(\mathbb Z)\), \(b=I+3E_{12}\), \(H=\langle b\rangle\), and let \(q_n\) be reduction modulo \(3^n\).
   For \(H_n=q_n^{-1}(q_n(H))\), the subgroups H_n have finite index in V, decrease from \(H_1=V\), and satisfy
   \[
       \bigcap_{n\ge1}H_n=H,\qquad
       D(V)\cap U(H)=\bigcap_{n\ge1}D(H_n).
   \]
   The second intersection is not identified with \(D(H)=\mathbb C(b)\) by this assertion.

3. The cyclic subgroup H is not a retract of any finite-index subgroup \(L\le V\) containing H, and therefore is not a free factor of any such L.

4. Put \(u=I+3E_{21}\), \(m_n=3^{n-1}\), and \(x=(2-u)^{-1}\in\mathcal N(V)\).
   For the actual trace-preserving conditional expectation \(E_{H_n}:\mathcal N(V)\to\mathcal N(H_n)\),
   \[
     E_{H_n}(x)=\frac{2^{m_n-1}}{2^{m_n}-u^{m_n}},\qquad
     \left\|E_{H_n}(x)-\frac12\right\|
          \le\frac{2^{-m_n-1}}{1-2^{-m_n}}\longrightarrow0.
   \]
   These scalar fractions have two denominator support labels, one of which changes with n.

5. There are no fixed \(N\ge1\) and finite-dimensional complex space \(F\subset\mathbb C[u,u^{-1}]\) which realize every term in assertion 4 as one selected inverse-matrix entry or one fixed complex compression of actual units \(L_n\in M_N(F)\).
   More precisely, if all elements of F have Laurent support in \([-d,d]\), each such inverse entry or compression has at most \(2Nd\) distinct nonzero finite poles in its cyclic rational-function realization, while the n-th term in assertion 4 has \(m_n\) such poles.
   This is a restriction on cyclic coefficient realizations, not a lower bound for all noncommutative realizations over \(\mathbb CV\).

The infinite-index rational intersection and the canonical matrix ranks of the scaling HNN extension remain unresolved here.
The expectation example converges to a rational constant and is not an element assumed to lie in U(H); it does not refute descent for that special class.
The complete version was independently checked in [R322](../audits/reviews/Yin_R_A0322_v1.md#whole-finding).

## Inputs and exact problem

Use the actual arithmetic vertex and cyclic subgroup from [C382](Yin_C_A0382_v1.md#statement):
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\qquad
 b=I+3E_{12},\qquad H=\langle b\rangle,\qquad D=D(V).
\]
All division closures have complex coefficients and are inside the actual affiliated algebras.
The [accepted congruence-vertex input](../ledger/Yin_L_A0001_v2.md#exact-source-input) makes D a division ring.
The question needed for C382's shortest cancellation remains
\[
 E=D\cap tDt^{-1}
   =\{f(b)\in U(H): f(b),f(b^2)\in D\}
                 \stackrel{?}{=}\mathbb C(b).
\]
The stronger equality \(D\cap U(H)=D(H)=\mathbb C(b)\) would suffice.
The arguments below establish the five assertions, including finite-index descent, the exact decreasing-intersection formulation and two concrete limits of possible methods.
They do not prove either displayed infinite-index equality.
The independent finding covers these exact local deductions and their original-source interfaces.

## Argument

### Finite-index descent does not require normality

Let J be a subgroup of finite index n in a discrete group G, and suppose the actual D(J) is a division ring.
Then
\[
                         D(G)\cap U(J)=D(J).                 \tag{1}
\]
This is the finite-index argument of [C169](Yin_C_A0169_v1.md#finite-index-and-free-factors) with its precise algebraic hypothesis isolated; neither freeness nor normality is used in this part of that proof.

Choose representatives \(s_1=1,\ldots,s_n\) for the left cosets \(s_iJ\).
Identify \(\ell^2(G)\) with \(\bigoplus_i\ell^2(J)\) by \(\delta_{s_i j}\mapsto\delta_j\) in the i-th summand.
For \(g\in G\), its left translation becomes a permutation matrix whose nonzero entry in position \((k,i)\) is the left translation by \(s_k^{-1}g s_i\in J\), where \(g s_iJ=s_kJ\).
This defines a normal unital inclusion
\[
 \mathcal N(G)\longrightarrow M_n(\mathcal N(J))
\]
and the same Hilbert-space identification extends it to the actual affiliated rings by spectral calculus and polar decomposition.
The image lies in the indicated matrix algebra; it need not be all of it.

A square matrix over the division ring D(J) which is invertible over U(J) has its inverse over D(J).
Otherwise linear algebra over D(J) would give a nonzero right kernel column, which survives in U(J), contradicting that actual invertibility.
Induction over every scalar inverse in a rational expression over \(\mathbb CG\) therefore places the image of D(G) in \(M_n(D(J))\).

For \(x\in U(J)\), the first Hilbert summand \(\ell^2(J)\) reduces x and recovers x as the first diagonal entry.
For bounded x this follows from invariance under the subgroup and its inverses; for affiliated x it follows from the same reducing projection and affiliated functional calculus.
Thus x in the left side of (1) lies in D(J).
The reverse inclusion is the [canonical subgroup inverse-closure inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

For the current V, every subgroup J has D(J) a division ring.
Indeed its canonical image lies in the division ring D(V); every nonzero member is then an actual unit in U(V), hence an actual unit in U(J) by reflection of subgroup supports, and its inverse belongs to D(J) by definition.
Thus (1) applies to every finite-index subgroup of V without a separate normality premise.
The inspected [LL18 source interface](../audits/literature/LL18/Yin_U001.md#finite-index-closure) gives a related crossed-product argument only for normal subgroups; it is not substituted for the nonnormal argument just supplied.

### The actual decreasing congruence chain

For \(n\ge1\), let \(q_n:V\to SL_3(\mathbb Z/3^n\mathbb Z)\) be reduction and put
\[
                         H_n=q_n^{-1}(q_n(H)).               \tag{2}
\]
Each H_n is a subgroup of finite index in V, it contains H, and \(H_{n+1}\subseteq H_n\).
No normality of H_n is asserted.
The chain starts with \(H_1=V\).

An integer matrix in every H_n has all entries except its \(12\)-entry equal to the corresponding identity entries, since their differences are divisible by \(3^n\) for every n.
Its \(12\)-entry is a multiple of three because it lies in V.
It is therefore \(I+3kE_{12}=b^k\) for an integer k, proving
\[
                            \bigcap_{n\ge1}H_n=H.            \tag{3}
\]
For any decreasing chain of discrete subgroups, Fourier support gives the corresponding intersection identity for their group von Neumann algebras.
For an affiliated x in all U(H_n), the bounded transforms
\[
           h=(1+x^*x)^{-1/2},\qquad xh
\]
belong to all the bounded subgroup algebras, hence to \(\mathcal N(H)\) by (3).
The positive h has zero kernel, so its inverse is in U(H), and \(x=(xh)h^{-1}\in U(H)\).
Consequently (1)--(3) give the exact identity
\[
                         D(V)\cap U(H)=\bigcap_{n\ge1}D(H_n).\tag{4}
\]
The inclusion from right to left uses \(D(H_n)\subset D(V)\) and the affiliated intersection; the reverse inclusion uses (1) at every n.
Equation (4) does not identify its right side with D(H).
Interchanging division closure and the infinite intersection is precisely the missing further assertion.

### No finite-index retraction onto the cyclic edge

Let L be any finite-index subgroup of V containing H.
Put \(c=I+3E_{13}\) and \(z=I+3E_{32}\), so \([c,z]=b^3\), with b central in \(\langle b,c,z\rangle\).
Finite index makes some common positive powers \(c^m,z^m\) belong to L: each cyclic subgroup has finite-index intersection with L, regardless of normality of L.
Direct matrix multiplication gives
\[
                          [c^m,z^m]=b^{3m^2}.                \tag{5}
\]
Any homomorphism from L to the abelian group H kills the left side.
A retraction restricting to the identity on H would send the right side to the same nontrivial power of b, a contradiction.
Thus H is not a retract of any such L and in particular is not a free factor of one.
This rules out copying C169's finite-index/free-factor argument at this actual cyclic subgroup, without a property-(T) citation.
It does not rule out a different ring-theoretic descent or prove failure of (4)'s desired simplification.

### A fixed input has unbounded cyclic complexity along the tower

Let \(u=I+3E_{21}\in V\) and set \(m_n=3^{n-1}\).
Since \(u^k=I+3kE_{21}\), comparison with the upper-triangular cyclic image in (2) gives
\[
                         H_n\cap\langle u\rangle
                            =\langle u^{m_n}\rangle.         \tag{6}
\]
The actual bounded rational element
\[
                     x=(2-u)^{-1}
                          =\sum_{k\ge0}2^{-k-1}u^k
\]
has a norm-convergent geometric series.
The trace-preserving conditional expectation \(E_{H_n}:N_V\to N_{H_n}\) retains precisely the terms in (6), so
\[
 E_{H_n}(x)=\sum_{j\ge0}2^{-jm_n-1}u^{jm_n}
          =\frac{2^{m_n-1}}{2^{m_n}-u^{m_n}}.                \tag{7}
\]
It follows directly that
\[
 \left\|E_{H_n}(x)-\frac12\right\|
                  \le \frac{2^{-m_n-1}}{1-2^{-m_n}}
                        \longrightarrow0.                  \tag{8}
\]
The limit is already rational.
The example is not an element assumed to lie in U(H) and is not a counterexample to the desired descent for such elements.

Each expression (7) has a scalar denominator and just two denominator support labels, but its label \(u^{m_n}\) changes with n.
These denominators do not lie in a fixed finite-dimensional group-ring space.
More strongly, no fixed matrix size N and fixed finite-dimensional space \(F\subset\mathbb C[u,u^{-1}]\) can realize all (7) as one selected inverse entry or fixed complex compression of invertible matrices in \(M_N(F)\).
To see this, choose d so every element of F has Laurent support in \([-d,d]\).
The determinant of such a matrix has Laurent support in \([-Nd,Nd]\), so, after multiplying by \(u^{Nd}\), it has at most \(2Nd\) distinct nonzero complex roots.
By the adjugate formula each selected entry or constant compression of the inverse has at most that many distinct nonzero finite poles.
In contrast, the rational function \(2^{m-1}/(2^m-w^m)\) has m distinct nonzero finite poles, with no numerator cancellation.
Rational functions agreeing on the Haar circle agree identically, so these pole counts apply to the actual cyclic affiliated evaluations.
Taking \(m=m_n>2Nd\) proves the stated impossibility.
This restriction concerns cyclic coefficient realizations; it is not a lower bound for every noncommutative realization over \(\mathbb CV\).

Thus the finite-index conditional expectations do not automatically produce the fixed coefficient space and fixed matrix size required by [C385](Yin_C_A0385_v1.md#statement).
Neither finite support cardinality nor scalar realization size alone supplies that hypothesis.
Equation (8) additionally prevents interpreting this complexity failure as a failure of rationality of the limit.

## The remaining discriminating test

The bounded source search did not verify an actual affiliated-intersection theorem for this already strong-Atiyah arithmetic vertex.
The known Linnell transversal independence, the inspected Hughes-free uniqueness statements and the finite-index results above do not by themselves prove the missing infinite-index equality.
This is the scope of the present inspection, not a claim that no stronger theorem exists.

A concrete next matrix-denominator test is
\[
 a,b_0,c_0,d\in\mathbb CV,\quad d\ne0,\quad
 s=a-b_0d^{-1}c_0\ne0,\quad s\in U(H)
                  \quad\Longrightarrow\quad s\in\mathbb C(b)?
                                                               \tag{9}
\]
All inverses in this question are actual, since D(V) is a division ring.
Equivalently it tests the \((1,1)\)-entry of an invertible two-by-two vertex matrix when the lower-right entry is nonzero and the indicated Schur complement lies in U(H).
The scalar-fraction result of C382 settles the cases admitting a nonzero scalar group-ring denominator on either side; it does not produce such a denominator for (9).
A positive answer would cover this first matrix-denominator class, not arbitrary realization sizes or canonical ranks of the scaling HNN group.
A negative answer would still need the separate condition \(s(b^2)\in D(V)\) before producing C382's two-term kernel tensor.
The finite-index tower and retraction obstructions give no answer to (9), so no further tower enumeration is allocated here.

## Assessment history

### Decision tower-interface-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:17 |
| status | open |
| reason | The generalized finite-index argument, actual descending chain, absence of finite-index retractions and exact expectation complexity control await independent whole-chain inspection; the infinite-index intersection remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with their actual rings, nonnormal finite-index scope, descending intersection, universal finite-index retraction exclusion and cyclic-only realization restriction. |
| argument | [Argument](#argument) | Whole coset-matrix inverse argument, actual subgroup and affiliated intersections, explicit integer-matrix chain, commutator obstruction, conditional-expectation series, norm limit and pole count. |
| dependency | [Finite-index mechanism](Yin_C_A0169_v1.md#finite-index-and-free-factors) | Only the concrete finite-index coset-matrix proof, whose division-ring hypothesis is isolated and whose extension is fully supplied here; no free-factor or arbitrary-subgroup theorem is imported. |
| dependency | [Actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Canonical affiliated inclusion and preservation/reflection of units and supports, giving actual subgroup division rings inside D(V). |
| dependency | [Congruence-vertex input](../ledger/Yin_L_A0001_v2.md#exact-source-input) | Complex strong Atiyah for the containing torsion-free analytic pro-three group, applied to V at the retained source and review scope; the actual D(V) is a division ring. |
| dependency | [Original cyclic interface](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | The actual arithmetic group and cyclic edge, shortest two-term criterion and scalar-fraction exclusion, used only to state the remaining problem and its next matrix test. |
| dependency | [LL18 source interface](../audits/literature/LL18/Yin_U001.md#ll18-u001) | Only the inspected normal crossed-product and finite-index closure statements, their normality and localization limits, and the explicit distinction from the nonnormal argument supplied here. |

### Decision reviewed-tower-boundaries

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:41 |
| status | proved |
| reason | Independent whole-chain review verifies all five finite-index, congruence-intersection, retraction and cyclic-complexity assertions, without establishing the remaining infinite-index descent or canonical HNN ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five assertions with their actual rings, nonnormal finite-index scope, descending intersection, universal finite-index retraction exclusion and cyclic-only realization restriction. |
| argument | [Argument](#argument) | Whole coset-matrix inverse argument, actual subgroup and affiliated intersections, explicit integer-matrix chain, commutator obstruction, conditional-expectation series, norm limit and pole count. |
| dependency | [Finite-index mechanism](Yin_C_A0169_v1.md#finite-index-and-free-factors) | Only the concrete finite-index coset-matrix proof, whose division-ring hypothesis is isolated and whose extension is fully supplied here; no free-factor or arbitrary-subgroup theorem is imported. |
| dependency | [Actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Canonical affiliated inclusion and preservation/reflection of units and supports, giving actual subgroup division rings inside D(V). |
| dependency | [Congruence-vertex input](../ledger/Yin_L_A0001_v2.md#exact-source-input) | Complex strong Atiyah for the containing torsion-free analytic pro-three group, applied to V at the retained source and review scope; the actual D(V) is a division ring. |
| dependency | [Original cyclic interface](Yin_C_A0382_v1.md#decision-reviewed-single-letter-interface) | The actual arithmetic group and cyclic edge, shortest two-term criterion and scalar-fraction exclusion, used only to state the remaining problem and its next matrix test. |
| dependency | [LL18 source interface](../audits/literature/LL18/Yin_U001.md#ll18-u001) | Only the inspected normal crossed-product and finite-index closure statements, their normality and localization limits, and the explicit distinction from the nonnormal argument supplied here. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0322_v1.md#whole-finding) | Entire statement and proof, all declared inputs, exact examples or certificate directions, source applicability and original Task boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-tower-boundaries)
