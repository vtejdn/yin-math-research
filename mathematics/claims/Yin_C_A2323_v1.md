---
author: Yin
---

# An inverse-free coefficient formula with one shift

I obtained this formula for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The column correction is from [C1322](Yin_C_A1322_v1.md#projection-away-from-fixed-columns).
Changing the operator norm in [C2321](Yin_C_A2321_v1.md#statement) to a coefficient sum of squares allows one shift and direct products throughout.
A penalty for the approximate inverse leaves a fixed polynomial in group-ring inputs, with one rational scale and no conditions on the inputs.

## Statement

Take a discrete group \(G\) and a column \(b\in(\mathbb QG)^l\) with an \(l\)-row matrix \(B\) over the same ring, allowing no columns.
Use left convolution, the group trace \(\tau\), and \(\|\cdot\|_2\) given by the square root of the sum of squares of all coefficients in all entries.
Let \(p\) be the projection onto the closure of the range of \(B\) and put
\[
             y=(1-p)b,\qquad d(b,B)=\exp(\tau\log(y^*y)).
\]
Here zero counts, so the value is zero if \(y\) has nonzero kernel or its logarithmic integral diverges.

Place \(G\) at site zero in \(H=\bigoplus_{i\in\mathbb Z}G_i\) and let \(\alpha\) shift sites by one.
For any \(a,d\in\mathbb QH\), any compatible column \(z\) over \(\mathbb QH\), and \(t=1/N\) with \(N\ge1\) integral, set \(w=(b-Bz)^*\).
Use the following rational number.
\[
 \begin{split}
 \mathcal E_t(a,d,w)
  ={}&(1+t)^2(1+t^{-5}\|1-ad\|_2^2)\\
    &{}\cdot\left(\|\alpha(a)d w\|_2^2+t^2\|d w\|_2^2
                      +t(\|a\|_2^2+t^2)\|w\|_2^2\right).
                                                                    \tag{1}
 \end{split}
\]
Then
\[
               \boxed{\quad d(b,B)=\inf_{N,a,d,z}
                                 \mathcal E_{1/N}(a,d,w).\quad}        \tag{2}
\]
One may require \(z\) over \(\mathbb QG\) and \(a,d\) products of rational group-ring squares \(u^*u\) on finitely many nonnegative sites, one factor per site in each product.
The two inputs on any one site can be required to commute.
The lower bound by \(d(b,B)\) holds also on **any** overgroup with any group automorphism there in place of the shift, including conjugation by any single group element.
All supports and the scale are unrestricted.
The degree and number of group-ring operations in (1) are independent of them.

### Two lower-bound questions and the domain assertion

Take an integral \(m\)-by-\(n\) matrix \(M\) on a torsion-free group, using the trace summed on matrix diagonals for its omitted-zero logarithm \(\mathcal P_G(M)\).
For \(1\le j\le n\) form
\[
        b_j=\binom{M e_j}{e_j},\qquad
        B_j=\left[\ b_1\ \cdots\ b_{j-1}\quad \binom0{M^*}\ \right].
\]
Then
\[
                    \exp(2\mathcal P_G(M))=\prod_{j=1}^n d(b_j,B_j).
                                                                    \tag{3}
\]
Each finite trial on these data is strictly positive.
For injective matrices one may take just the columns and their predecessors, without the extra rows and final block.

Consequently the two torsion-free conclusions of A0006 have the following respective equivalent formulations.

- For each fixed integral matrix on each finitely generated torsion-free group, the numbers (1) for its corrected columns have a strictly positive lower bound.
- At each fixed size and bound on the total absolute coefficient sum, these numbers have a common strictly positive lower bound over all torsion-free groups.

In both formulations one may use just the group of the matrix and conjugation by a group element in it instead of the direct sum.
In the first formulation the element may be fixed along all trials, with the assertion required for every such choice.
For the second it suffices to test all the inputs and conjugating elements in the single finitely presented torsion-free universal group of [C413](Yin_C_A0413_v1.md#statement).

The assertion of A0002 is equivalent to
\[
            \boxed{\quad\mathcal E_t(a,d,b^*)\ge1\quad}              \tag{4}
\]
for every nonzero \(b\in\mathbb ZG\) on a finitely generated torsion-free amenable group, with no \(B\), and all trials in (2).
It is equivalent also to testing (4) just within such groups with conjugation by one element.
Failure gives infimum zero even for an integral scalar square of rank \(1/2\).
The formulas provide no decision of any of the three questions.

## Argument

### Controlling the inverse error

The lower bound works in a finite von Neumann algebra with a faithful normal tracial state, using a trace-preserving star automorphism \(\alpha\).
Write \(\Delta(X)=\exp(\tau\log|X|)\) for the ordinary determinant of a bounded scalar operator, and \(\|X\|_2^2=\tau(X^*X)\), summing on diagonals for rows or columns.
Use [bounded multiplicativity and unitary polar decomposition](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
For \(\delta,\eta>0\) put
\[
 P=a^*a+\delta^2 I,\qquad Q=dd^*+\eta^2 I,\qquad
 L=P^{1/2}Q^{1/2},\qquad K=\alpha(P)^{1/2}Q^{1/2}.
\]
Thus \(\Delta(K)=\Delta(L)\).
All singular values of \(L\) are at least \(\delta\eta\) by the inverse norm bound, and
\[
                      ad=(aP^{-1/2})L(Q^{-1/2}d)
\]
has contractions on both sides.
So the singular law of \(L\) dominates that of \(ad\) at every upper threshold.
For a contraction on the left this follows by intersecting the strict upper space for the product with the complementary spectral space for the original operator.
For a contraction on the right take adjoints and use polar decomposition.

Write \(r=\|1-ad\|_2\).
By the trace inequality \(\operatorname{Re}\tau(ad)\le \tau|ad|\), obtained by Cauchy–Schwarz with the polar unitary and \(|ad|^{1/2}\), we have
\[
           \tau(1-|L|)_+^2\le\tau(1-|ad|)_+^2
                         \le\tau(1-|ad|)^2\le r^2.                    \tag{5}
\]
For \(s\ge\delta\eta\) we have \(s^{-1}\le1+(1-s)_+/(\delta\eta)\).
The geometric mean is bounded by the arithmetic mean, hence
\[
             \Delta(K)^{-1}\le 1+r/(\delta\eta).                      \tag{6}
\]

Take a unitary \(V\) with \(d=(dd^*)^{1/2}V\).
The row \(K V w\) has absolute value on the output side with determinant
\[
                \Delta(K)\Delta(ww^*)^{1/2}.
\]
Indeed its squared output modulus is \(KVww^*V^*K^*\).
Bound that determinant of the modulus by its trace.
For rows write \(\|Z\|_{1,\tau}=\tau((ZZ^*)^{1/2})\).
This is the supremum of \(|\tau(ZJ)|\) over contraction columns \(J\), by polar decomposition and Cauchy–Schwarz with the square root of the modulus.
Consequently it is subadditive and \(\|S w\|_{1,\tau}\le\|S\|_2\|w\|_2\) by Cauchy–Schwarz, using \(JJ^*\le I\).

Since \(\|Q^{1/2}V-d\|\le\eta\) by scalar calculus, we obtain
\[
 \begin{split}
 \Delta(K)\Delta(ww^*)^{1/2}
    &\le \|KVw\|_{1,\tau}\\
    &\le \|\alpha(P)^{1/2}d w\|_2
                    +\eta\|\alpha(P)^{1/2}\|_2\|w\|_2\\
    &=\left(\|\alpha(a)d w\|_2^2+\delta^2\|d w\|_2^2\right)^{1/2}
                    +\eta(\|a\|_2^2+\delta^2)^{1/2}\|w\|_2 .          \tag{7}
 \end{split}
\]
Set \(\delta=\eta=t\) in (6) and (7).
Squaring each bound using
\((u+v)^2\le(1+t)(u^2+v^2/t)\)
gives exactly \(\Delta(ww^*)\le\mathcal E_t(a,d,w)\).
For the stated row \(w\) the projection of \(w^*\) off the range of \(B\) equals \(y\), hence \(ww^*\ge y^*y\).
Trace comparison of the spectral spaces and integration of the logarithm give the lower bound.
In a group extension all original operators, projections and laws are preserved by right coset decomposition.

### An ordered product in commuting copies

First fix \(z\) over \(\mathbb QG\) and set \(C=(ww^*)^{1/2}\).
We show that the infimum involving \(a,d,N\) alone is \(\Delta(C)^2\).
Use \(C_T=\max(C,e^{-T})\), \(T>0\), without a normalization on \(\|C\|\).
On the successive sites write \(F_i\) for the copy of \(C_T^{1/n}\) with \(n\ge1\).
In the von Neumann algebra of \(H\) take
\[
           a=\prod_{i=0}^{n-1} F_i^{\,n-i},\qquad d=a^{-1}.
\]
All indicated factors commute, so
\[
                     \alpha(a)d=F_n\cdots F_1 C_T^{-1},
\]
where the last factor is at site zero.
Independence in the group trace on the direct sum gives
\[
 \|\alpha(a)d w\|_2^2
       =(\tau C_T^{2/n})^n\,\tau(C^2 C_T^{-2})
       \le(\tau C_T^{2/n})^n .
\]
For fixed \(T\) the upper bound tends to \(\Delta(C_T)^2\) by expanding the exponential of the bounded \((2/n)\log C_T\).
Then \(\Delta(C_T)\downarrow\Delta(C)\) by monotone convergence of the negative logarithm.

For fixed \(n,T\), \(a,d\) are bounded products of positive continuous functions of the individual copies of \(ww^*\).
Approximate the square roots of these functions uniformly by rational polynomials on a fixed compact interval with rational endpoints containing the nonnegative spectrum, using the [Bernstein approximation in C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) after rescaling.
Take the interval to start at zero even if the spectrum consists of zero alone.
Squaring the approximations gives the required group-ring squares, with the two factors commuting at each site.
For each \(t=1/N\) take the final uniform operator errors for \(a,d\) at most \(t^4\).
The resulting \(r\) is \(O_{n,T,w}(t^4)\).
Hence \(t^{-5}r^2\to0\) while the norms of the two inputs remain bounded for these fixed data.
Thus (1) approaches the preceding squared norm.
This proves the assertion for the fixed \(z\).

To vary \(z\), let \(p_\epsilon=B(B^*B+\epsilon I)^{-1}B^*\) for \(\epsilon>0\), using zero for an empty matrix.
These contractions converge strongly to \(p\) by the scalar formula on \(BB^*\).
Hence \(b^*(1-p_\epsilon)^2b\) converges strongly to \(y^*y\).
For a sequence \(\epsilon\downarrow0\) approximate the column
\((B^*B+\epsilon I)^{-1}B^*b\)
by rational group-ring columns with norm errors tending to zero, again by polynomial approximation on a fixed bounded interval for \(B^*B\).
Then \(ww^*\) is uniformly bounded and converges strongly to \(y^*y\).
The ordinary determinant on these positive inputs is upper semicontinuous along this sequence.
Indeed each \(\tau\log(X+\gamma I)\), \(\gamma>0\), is continuous here by bounded polynomial approximation and the group trace at the identity, and their infimum as \(\gamma\downarrow0\) gives the logarithm.
This proves the matching upper bound in (2).

### The corrected columns and the group choices

By [C1322 (5)–(6)](Yin_C_A1322_v1.md#projection-away-from-fixed-columns), for each corrected column \(y_j=(1-p_j)b_j\) the initial support is one and (3) holds, including the case of zero determinant.
The last block in \(B_j\) removes the orthogonal complement of the kernel of \(M\) on the extra coordinates.
This first gives the injective stack of \(M\) with its kernel projection before orthogonalizing its columns.
C1322 also gives the shorter prescription when \(M\) is injective.
The full initial support implies \(w\ne0\) even after passing to an overgroup, so \(t^3\|w\|_2^2>0\) ensures positivity of every trial.

For fixed \(M\) the product of the finitely many infima is positive exactly when all of them are.
At fixed size and bounded coefficient sum the individual infima are bounded above uniformly, for instance by taking \(N=1,\ a=d=1,\ z=0\).
Thus the product is uniformly bounded below by a positive constant exactly when all the individual terms are.
Passing to the finitely generated support subgroup preserves the trace laws by right cosets.

Given a group \(G\) as in either test, replace it if necessary by the restricted wreath product
\[
                      G\wr\mathbb Z=H\rtimes\mathbb Z .
\]
This retains finite generation, torsion-freeness and amenability whenever present, by generation from site zero and the shift, projection onto the shift, and the closure of amenability under increasing unions, finite products and extensions.
The shift is conjugation by one fixed element there.
The original matrix and corrected columns remain at site zero.
So every infimum in (2) is achieved as an infimum with the inner action on one such group, while any ambient trials still satisfy the lower bound.
This proves the asserted equivalences with the group of the matrix allowed to range as stated.

For the uniform assertion, write all labels in a single finite trial as generators and record the finitely many word equalities and inequalities determining the collected coefficients of the input and the terms in (1).
All sums of squares in that trial are determined by this pattern.
Use the [recursive torsion-free quotient and universal group of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Specifically, close the equalities normally and under extraction of positive roots by enumerating the finite proofs, now on the finite list of labels.
The quotient maps to the original torsion-free group on these labels, so the inequalities survive, and it embeds in the universal group.
Consequently the finite trial has the very same value there, preserving the coefficient bounds.
This argument may change the marking between trials and gives the stated uniform test.

Finally under A0002, every nonzero \(b\in\mathbb ZG\) on the amenable class is injective by [C2189](Yin_C_A2189_v1.md#the-scalar-case).
The [integral determinant sign recalled in C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) gives \(\exp(\tau\log(b^*b))\ge1\), proving (4).
Under failure [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question) supplies an integral scalar square of rank \(1/2\).
With no correction its determinant counting the kernel is zero.
Thus (2) gives the claimed vanishing infimum, including for the inner action by passing to the indicated amenable wreath product.

## Current assessment

[Selected decision](#decision-reviewed-one-shift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:09 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite coefficient formula, restrictions on the inputs, the two lower-bound tests and the amenable scalar test. |
| argument | [Argument](#argument) | Regularizing both factors, controlling the error, scalar roots on independent sites, corrected columns and finite patterns. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial multiplicativity for bounded operators including determinant zero and the unitary polar decomposition. |
| dependency | [C1322](Yin_C_A1322_v1.md#projection-away-from-fixed-columns) | Corrected stack, full initial support of each residual and product of its scalar determinants. |
| dependency | [C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Positive rational Bernstein approximation for continuous functions on a compact interval. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Realization of any finite torsion-free pattern in the single finitely presented group. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Regular injectivity from the amenable domain assertion. |
| dependency | [C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) | Nonnegative omitted-zero integral logarithm on amenable groups. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Integral scalar square of rank one half on a finitely generated torsion-free amenable group under failure. |

### Decision reviewed-one-shift

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:12 |
| status | proved |
| reason | The two regularized factors give a lower bound using the inverse residual in coefficient norm alone. Independent commuting copies attain the bound in the limit. R2291 confirms the penalty exponents, the correction for kernels, the uniform transfer and the amenable equivalence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite coefficient formula, restrictions on the inputs, the two lower-bound tests and the amenable scalar test. |
| argument | [Argument](#argument) | Regularizing both factors, controlling the error, scalar roots on independent sites, corrected columns and finite patterns. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial multiplicativity for bounded operators including determinant zero and the unitary polar decomposition. |
| dependency | [C1322](Yin_C_A1322_v1.md#projection-away-from-fixed-columns) | Corrected stack, full initial support of each residual and product of its scalar determinants. |
| dependency | [C2321](Yin_C_A2321_v1.md#realizing-the-ordered-product-by-two-shifts) | Positive rational Bernstein approximation for continuous functions on a compact interval. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Realization of any finite torsion-free pattern in the single finitely presented group. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Regular injectivity from the amenable domain assertion. |
| dependency | [C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms) | Nonnegative omitted-zero integral logarithm on amenable groups. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Integral scalar square of rank one half on a finitely generated torsion-free amenable group under failure. |
| review | [R2291](../audits/reviews/Yin_R_A2291_v1.md#finding) | Independent inspection of all estimates, approximations and consequences at their input interfaces. |
