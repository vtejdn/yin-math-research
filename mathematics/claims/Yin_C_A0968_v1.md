---
author: Yin
---

# Uniform tracial comparison on irreducible matrix blocks

When the dimensions of the irreducible summands are under control, one can test the entire uniform affine comparison on scalar functions of traces of words in each summand.
The tests retain relative scales and exact zeros.
In particular they separate the different summand dimensions even in the presence of almost reducible tuples.

## Statement

### Trace polynomials on one block size

For a fixed \(g\ge1\) and each \(d\ge1\), let \(\mathcal I_d\) consist of the complex matrix \(g\)-tuples of size \(d\) generating \(M_d(\mathbb C)\) as a unital star algebra.
Consider probabilities \(\mu_j,\nu_j\) on the disjoint union of these spaces with their Borel sets.
Use their restrictions to \(\mathcal I_d\) as subprobabilities, denoted \(\mu_{j,d},\nu_{j,d}\).
Assume
\[
           \lim_{H\to\infty}\limsup_j
            \sum_{d>H}(\mu_{j,d}+\nu_{j,d})(\mathcal I_d)=0 .       \tag{1}
\]
There are no norm bounds on the letters.
Use the tracial realizations by the tuples on these spaces with the integral of the normalized block traces.
For finite lists of blocks coming from one matrix tuple of size \(n\), give each irreducible copy of size \(d\) mass \(d/n\), including all multiplicities.
Bases in the blocks need not be identified.

For a word \(w\) in the letters and their adjoints write
\[
                        t_w(Z)=d^{-1}\operatorname{Tr} w(Z,Z^*).
\]
Call a polynomial of degree at most \(l\) in the \(t_w\) with \(|w|\le l\) a trace polynomial of bound \(l\).
Complex conjugation of a coordinate gives another word coordinate.
The following conditions are equivalent.

1. The uniform affine comparison [C958, (1)](Yin_C_A0958_v1.md#a-uniform-test) holds between the two tracial realizations with **all adjoint letters included**, for each fixed size.
2. For every fixed \(d,l\),
   \[
        \sup_{p,q}\left|\int_{\mathcal I_d}
            \frac{|p|^2}{|p|^2+|q|^2}\,d(\mu_{j,d}-\nu_{j,d})\right|
                                  \longrightarrow0 ,               \tag{2}
   \]
   where \(p,q\) range over trace polynomials of bound \(l\), using zero at a common zero.
   All coefficients may vary with the index.

In particular the weights of each size have differences tending to zero.
Moreover for a fixed \(d,l\) and a fixed finite bound \(C\), the integrals of \(p/q\) also have differences tending to zero uniformly for trace polynomials of this bound \(l\) such that \(p=0\) at \(q=0\) and \(|p/q|\le C\) elsewhere on the two lists, almost surely.
Use zero where \(q=0\).

## Argument

For clarity these tracial realizations use the finite von Neumann algebra of essentially bounded measurable fields of matrices on the disjoint union, with pointwise operations modulo null sets.
The measurable finite matrix entries give affiliated operators by spectral truncation.
All projections and relative inverses in finite systems are computed pointwise by finite matrix calculus, since the four defining equations hold fibrewise.
They are measurable, for instance by the regularized inverses in the support formulas of [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The scalar trace is faithful and normal by the finite-dimensional trace on each block and integration.

### Detecting dimension

Fix \(H\).
For blocks of size \(d\le H\), the words of length at most \(H^2\), including adjoint letters and the empty word, span the full matrix algebra.
Indeed the spans grow until they stabilize, and stabilization makes the span invariant under left multiplication by all letters.
This also gives a Borel test for membership in \(\mathcal I_d\) at \(H=d\).

For \(h\ge1\) form the alternating expression
\[
 F_h(Y,Z)=
     \sum_{\pi\in S_h}\operatorname{sgn}(\pi)
                  Z_0Y_{\pi(1)}Z_1\cdots Z_{h-1}Y_{\pi(h)}Z_h .
\]
This is the [Capelli polynomial](../literature/pdf/KSV18--arxiv-v2.pdf#page=7) with two extra outer factors.
Evaluate it on every list of words of length at most \(H^2\) in these slots.
Write \(F\) for the individual outputs and put
\[
                      Q_h=\sum_F F^*F,\qquad P_h=Q_h^\dagger Q_h .
\]
On a block of size \(d\le H\), \(P_h=I\) if \(h\le d^2\) and \(P_h=0\) otherwise.
For \(h>d^2\) use alternation.
For \(h\le d^2\), allow arbitrary matrices in the slots by multilinearity.
Take \(Y_l=E_{a_l b_l}\) to be distinct matrix units.
Use
\[
       Z_0=E_{r a_1},\qquad Z_l=E_{b_l a_{l+1}}\ (1\le l<h),
                                  \qquad Z_h=E_{b_h s}.
\]
Only the identity permutation contributes, giving \(E_{rs}\).
Thus the word outputs span all matrix units and have zero common kernel.
This proves the claim.

### Extracting a word trace

For \(d\le H\) put \(h=d^2\) and use the selector \(P_h-P_{h+1}\), which on all blocks of sizes at most \(H\) is the identity precisely at size \(d\) and zero otherwise.
For any word \(w\) let \(A\) denote its evaluation.
For each list in \(F_h\), let \(F[A]\) be the sum of the \(h\) expressions replacing one \(Y_i\) at a time by \(A Y_i\).
On a size \(d\) block,
\[
                 F[A]=d\operatorname{Tr}(A) F=h\,t_w F .            \tag{3}
\]
This is the [trace identity in Belov, Theorem 1.5(b), (6)](../audits/literature/Bel04/readme.md#yin), with right multiplier the identity.
For a direct proof replace every \(Y_i\) by \((I+t A)Y_i\) and take the coefficient of \(t\).
Since the alternating part is multilinear of top degree on the space of \(d\)-square matrices, its value is multiplied by the determinant of left multiplication by \(I+tA\) on this space.
On each of the \(d\) columns left multiplication is the same linear map \(I+tA\).
The determinant is \(\det(I+tA)^d\), whose linear coefficient gives (3).
The two outer factors are unchanged.

Consequently
\[
                        h^{-1} Q_h^\dagger \sum_F F^* F[A]
\]
is the scalar \(t_w I\) in each block of size \(d\).
All computations use fixed templates for fixed \(H,d,l\).
Substitute the expressions for the word traces in \(p,q\) in any fixed monomial ordering, and multiply both outputs on the left by the selector.
Use the orthogonal projection onto the image of the resulting column with two entries.
On blocks of size at most \(H\) its first diagonal entry is precisely the test of (2) times the identity at size \(d\), and zero at other sizes.
On all larger blocks that entry is a positive contraction, regardless of the norms before the final projection.

Condition 1 gives comparison of the normalized traces of these entries uniformly over the coefficients by [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes).
Indeed the graph of any template with adjoints and relative inverses has a fixed system of equations and we retain its output to get the image.
The upper limit of the supremum in (2) is therefore at most the upper limit of the tail in (1) at \(H\).
Now let \(H\to\infty\).

### Bounded quotients

Condition 2 recovers the mass differences by \(p=1,\ q=0\).
For \(p/q\) as in the statement, set \(z=p/q\) with the stated zero convention and take real \(t\) near zero.
Then
\[
    \frac{|q+t p|^2}{|q+t p|^2+|q|^2}
                   -\frac{|q|^2}{2|q|^2}
                      =\frac{t}{2}\operatorname{Re} z+O_C(t^2).
\]
The two fractions are assigned zero at a common zero of their entries.
There \(p=0\) as well and the identity holds.
Away from it divide by \(|q|^2\) and expand on the fixed bounded range of \(z\).
Condition 2 applies to both terms on the left at each fixed \(t\).
Divide by \(t\), take the upper limit of the supremum of the integral differences and then let \(t\) decrease to zero.
Use \(-i p\) as well to get the assertion for complex quotients.

### Returning to affine slopes

For a fixed size \(s\) and block size \(d\), put \(K=L(Z,Z^*)^* L(Z,Z^*)\) and
\[
                    \det(I+tK)=\sum_{r=0}^{sd} a_r t^r.
\]
Every coefficient is a trace polynomial of bounded complexity depending only on \(s,d,g\).
Indeed the ordinary traces of \(K^u\) are linear combinations of the \(t_w\) with word lengths at most \(2u\), by multiplying the blocks.
The recursion
\[
              r a_r=\sum_{u=1}^{r}(-1)^{u-1}a_{r-u}\operatorname{Tr} K^u,
                    \qquad a_0=1
\]
follows by expanding the logarithmic derivative at zero on eigenvalues.
The same derivative at one gives
\[
       d^{-1}\operatorname{Tr}(I+K)^{-1}
                  =\frac{\sum_r (sd-r)a_r}{d\sum_r a_r}.
\]
This is a nonnegative quotient bounded by \(s\), with nonzero denominator.
The preceding comparison applies uniformly over \(L\) at every fixed \(d\).
Summing over \(d\le H\), then using (1) and the uniform bound \(s\) for the other blocks, proves condition 1.

## Current assessment

[Selected decision](#decision-reviewed-trace-polynomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:58 |
| status | open |
| reason | Identify the exact scalar tests on irreducible matrix blocks that control the uniform comparison with adjoint letters, including a tail of growing block dimensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two equivalent uniform tests for Borel mixtures with small dimension tails, recovery of block weights and comparison of bounded quotients with a zero convention. |
| argument | [Argument](#argument) | Alternation for dimension and trace extraction, a bounded image projection on the uncontrolled tail, the difference quotient and the reverse determinant calculation. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform tracial comparison for projected solution systems with adjoints and relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support and image computations in the affiliated algebra. |
| support | [KSV18](../literature/pdf/KSV18--arxiv-v2.pdf#page=7) | First display of the proof of Proposition 2.3 for the Capelli polynomial, with both outer factors added here. The spanning test is proved directly. |
| support | [Bel04](../audits/literature/Bel04/readme.md#yin) | Theorem 1.5(b), (6), p. 1710, for Razmyslov's trace identity. Its needed specialization is proved in (3). |

### Decision reviewed-trace-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:01 |
| status | proved |
| reason | The selector and normalized word trace formula are exact up to the fixed cutoff. A contraction bounds the contribution of the tail uniformly in the parameters, and the bounded quotient test recovers every affine slope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two equivalent uniform tests for Borel mixtures with small dimension tails, recovery of block weights and comparison of bounded quotients with a zero convention. |
| argument | [Argument](#argument) | Alternation for dimension and trace extraction, a bounded image projection on the uncontrolled tail, the difference quotient and the reverse determinant calculation. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform tracial comparison for projected solution systems with adjoints and relative inverses. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support and image computations in the affiliated algebra. |
| support | [KSV18](../literature/pdf/KSV18--arxiv-v2.pdf#page=7) | First display of the proof of Proposition 2.3 for the Capelli polynomial, with both outer factors added here. The spanning test is proved directly. |
| support | [Bel04](../audits/literature/Bel04/readme.md#yin) | Theorem 1.5(b), (6), p. 1710, for Razmyslov's trace identity. Its needed specialization is proved in (3). |
| review | [R926](../audits/reviews/Yin_R_A0926_v1.md#finding) | The two uniform comparisons, fibre normalization, one-sided mass calculations, bounded quotients, direct calculations and sources. The finding concerns the supplemental test only. |
