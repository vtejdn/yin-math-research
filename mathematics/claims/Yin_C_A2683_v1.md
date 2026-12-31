---
author: Yin
---

# Two halving equations force exponential inverse cost at a single coordinate

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the test (1) of [C2006](Yin_C_A2006_v1.md#statement) asks for a small inverse cost on a translated row.
Two new equations preserve the large negative logarithm up to an additive constant while forcing almost the full exponential cost on every such row.
The test uses parity at just one entry, irrespective of how many group positions coincide.

## Statement

### Setup

Use the actual cubic matrices \(B\) for the indicator of the first unit interval from [C2006](Yin_C_A2006_v1.md#the-finite-input-columns) over \(\Gamma\), of order \(N=L^{O(1)}\).
Use its \(P\asymp\sqrt L,\ \log Q\asymp P,\ r=\lceil L/(2\log Q)\rceil\), and \(h=2-\zeta_1-\zeta_2\) with the two free generators in that construction.
Take any one of the indicated trial columns \(V\) and its retained index \(i\) with \(V_i=a-1\), where \(a\in\Gamma\) has infinite order.
Then \(\|B V\|\le e^{-L/2+o(L)}\).
Over any overgroup \(G\) use left convolution, regular trace summed on matrix diagonals, \(\|X\|_2^2=\mathrm t(X^*X)\) and \(\mathcal P\) for the logarithmic integral on positive singular values.

Adjoin two unknowns with two equations by taking
\[
             \widetilde B=
             \begin{pmatrix}
                   B&0&0\\
                   -e_i^{\mathsf T}&2&0\\
                   0&-1&2
             \end{pmatrix},\qquad
             \widetilde V=
             \begin{pmatrix} V\\ (a-1)/2\\ (a-1)/4\end{pmatrix}.     \tag{1}
\]
Here \(e_i\) is the numerical coordinate column.
Then \(\widetilde B\) is boundedly invertible, has absolute row sums at most three and absolute column sums at most four, and
\[
                     \mathcal P(\widetilde B)=\mathcal P(B)+2\log 2 .
\]
In particular its loss per coordinate remains unbounded by [C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms).
No cubic graph condition is imposed after this change.

### Inverse cost

Let \(Z\) be an integral row over \(G\) of width \(N+2\) whose last entry is nonzero modulo two.
Write \(K\ge1\) for its total number of nonzero group coefficients across all entries.
There is no bound on their magnitudes.
For an absolute constant relative to this fixed construction and all large \(L\),
\[
 \begin{split}
   -\log\|Z\widetilde V\|_2
       &\le C\big(\sqrt L\log(2K)+\log^2(2K)\big),\\
   \log\|Z\widetilde B^{-1}\|_2
       &\ge L/2-o(L)-C\big(\sqrt L\log(2K)+\log^2(2K)\big).           \tag{2}
 \end{split}
\]
More precisely the scalar \(Z\widetilde V\) cannot be written as \(E h^m\) with \(E\in\mathbb QG\) and \(2^{m-1}>2K\), \(m\ge1\).

Consequently for any row \(W\) of \(N+2\) group elements of \(G\), allowing repetitions and any cosets, and every nonzero \(Y\in\mathbb ZG\) with \(\log(2|\operatorname{supp}Y|)=o(\sqrt L)\), one has
\[
                        \|Y W\widetilde B^{-1}\|_2
                                      \ge e^{L/2-o(L)} .             \tag{3}
\]
The support restriction concerns a sequence as \(L\to\infty\).
Neither torsion-freeness of \(G\) nor injectivity of \(Y\) is required.
In particular the analogue of the small inverse bound in C2006 (1) fails on the modified inputs.
This conclusion alone does not exclude it on the unmodified matrices.

## Argument

### Denominators in the lifted vector

The norm and logarithm facts about (1) follow by block elimination with boundedly invertible pivots \(B,2,2\), using multiplicativity and unit triangular factors as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The two new rows contribute zero on \(\widetilde V\).
All singular laws of the original matrices persist under subgroup inclusion by right cosets.
In particular \(\|\widetilde B\widetilde V\|=\|B V\|\).

The input expansion [C2006 (7)](Yin_C_A2006_v1.md#the-finite-input-columns) uses
\[
                       d_L=9|\det D_g|,\qquad
               D_g=C_g-e_\alpha e_\beta^{\mathsf T}
\]
for the last link in the cubic construction.
Here \(C_g\) is invertible modulo two by [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements), and
\(\det D_g=(2/3)\det C_g\) by [C1483](Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth).
Thus \(d_L\) has two-adic valuation one, and \(\log d_L=O(1+l_g)=o(\sqrt L)\) by the stated size of the links in C1484.
The prime product \(Q\) is odd by [C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights).
Every coefficient of \(V\) therefore has denominator with two-adic valuation at most one.
In particular in the group ring over \(\mathbb Z_{(2)}\), the rationals with odd denominator,
\[
                 4 Z\widetilde V \equiv Z_{N+2}(a-1)\pmod 2 .         \tag{4}
\]
The right side is nonzero because a finitely supported nonzero function cannot be invariant under right translation by an infinite-order element.
It has at most \(2K\) terms.

### A support bound after reduction

For any prime \(p\) and exponent \(b\ge1\), a nonzero element \(f\) of the finite-support group ring \((\mathbb Z/p^b)G\) has
\[
                        |\operatorname{supp}(f h^m)|\ge 2^{m-1}
                                       \quad (m\ge1).                 \tag{5}
\]
As in [C2006](Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent), work on one left coset of the free subgroup, removing its representative.
Append to a longest word in the support any positive word of length \(m\) with no cancellation at that word.
At least \(2^{m-1}\) choices work.
Each coefficient at the resulting length comes from that prefix and the exact appended suffix, with sign \((-1)^m\).
This is a unit multiplier even in characteristic two and over prime power coefficient rings.
Distinct left cosets never interact.

If a rational group sum \(E\) satisfies \(E h^m\in\mathbb Z_{(p)}G\), then \(E\in\mathbb Z_{(p)}G\).
Otherwise multiply by the least positive power of \(p\) clearing the excess denominator and reduce modulo \(p\).
This gives a nonzero multiplier with zero product, contrary to (5).
Applying this to \(4 Z\widetilde V\) in (4) proves the stated impossibility of divisibility.

### Quantitative passage from a small norm to division

Choose \(m=\lfloor\log_2(2K)\rfloor+2\).
Use \(d'=2d_L\), divisible by four.
By the same expansion before translating in C2006, \(Z\widetilde V\) is a sum of at most \(A=K L^{C_0}\) terms for some fixed \(C_0\), of the form
\[
                        \frac{c}{d' Q^{i+1}}g h^i,\qquad
                   c\in\mathbb Z,\quad g\in G,\quad 0\le i<r .
\]
Indeed each individual old input row uses polynomially many terms before expanding the powers, and every new input uses two at \(i=0\).
Each coefficient slot of \(Z\) translates just one input row and multiplies by an integer.

Group these terms into connected components under intersection of their possible supports \(g\{1,\zeta_1,\zeta_2\}^i\).
Different components have disjoint supports.
Remove the common left translate at a chosen center of each component.
The resulting words in the free group have length at most \(M=2+2r(A+1)\), since intersecting centers have distance at most \(2r\).
Apply the two integral coefficient maps \(D_1,D_2\) of [C2006 (8)](Yin_C_A2006_v1.md#exact-division-in-the-free-group) to the translated component sum \(f\).
They preserve this ball and have coefficient sum norm at most \(M\).
The identity
\[
      f=\varepsilon(f)+(D_1-D_2)(f)(1-\zeta_1)+D_2(f)h
\]
gives the tests \(\varepsilon D_2^j f\) and \((D_1-D_2)D_2^j f\) for \(0\le j<m\).
If all tests vanish on every component, iteration gives a right factor \(h^m\) throughout, which we have excluded by (4) and (5).
Thus some coefficient of some test is nonzero.
It has modulus at least \(1/(d' Q^m)\), since terms with \(i>j\) give zero by \(D_2(fh)=f\) and the other two components vanishing on right factors \(h\).

Each test coefficient is bounded above by \(2M^m\|f\|_{\ell^1}\).
Also \(\|f\|_{\ell^1}\le\sqrt{A3^r}\,\|Z\widetilde V\|_2\) by the support bound, disjointness and Cauchy–Schwarz.
Consequently
\[
        \|Z\widetilde V\|_2
               \ge \big(2d' Q^m M^m\sqrt{A3^r}\big)^{-1}.
\]
Taking logarithms, using \(r,\log Q=O(\sqrt L)\), \(\log M=O(\log L+\log(2K))\) and \(m=O(\log(2K))\), proves the first part of (2).
For the second use
\[
             \|Z\widetilde V\|_2
                  \le\|Z\widetilde B^{-1}\|_2
                                  \|\widetilde B\widetilde V\|
                  \le\|Z\widetilde B^{-1}\|_2\,e^{-L/2+o(L)} .
\]

Finally remove the greatest common power of two from the nonzero coefficients of \(Y\), calling the resulting polynomial \(Y_0\).
The last entry of \(Z=Y_0 W\) is nonzero modulo two, and \(K=(N+2)|\operatorname{supp}Y|\) for this row.
The logarithm of \(2K\) is still \(o(\sqrt L)\), and restoring the common factor cannot decrease the norm.
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-halving)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:56 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential inverse cost on the two-row extension of the specified cubic input, with arbitrary integral rows subject to the parity test and without a coefficient height or coset restriction. |
| argument | [Argument](#argument) | Exact two-adic denominator, longest words over prime powers, and quantitative cluster tests for divisibility by the free difference. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Original cubic trial column, expansion, free coefficient maps and length test. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Logarithmic loss, invertibility modulo two of the link before deletion and size bound. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Exact determinant of the deleted link. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Primes larger than the circuit scale in the denominator product. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the boundedly invertible blocks and elementary shears. |

### Decision reviewed-halving

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:02 |
| status | proved |
| reason | The parity witness on the second added variable survives arbitrary translations and combines with the free support bound and integral tests to force the stated inverse cost. The unmodified input is not covered. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential inverse cost on the two-row extension of the specified cubic input, with arbitrary integral rows subject to the parity test and without a coefficient height or coset restriction. |
| argument | [Argument](#argument) | Exact two-adic denominator, longest words over prime powers, and quantitative cluster tests for divisibility by the free difference. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Original cubic trial column, expansion, free coefficient maps and length test. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Logarithmic loss, invertibility modulo two of the link before deletion and size bound. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Exact determinant of the deleted link. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Primes larger than the circuit scale in the denominator product. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the boundedly invertible blocks and elementary shears. |
| review | [R2666](../audits/reviews/Yin_R_A2666_v1.md#finding) | Independent check of both estimates, the modified determinant, the division argument and the translated-row application in full. |
