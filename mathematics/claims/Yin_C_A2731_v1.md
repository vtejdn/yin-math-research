---
author: Yin
---

# What the single coordinate of a uniformly surjective system forces

For A0006 v2 on S49, [C1702](Yin_C_A1702_v1.md#statement) separates the uniform question into a two-coordinate quantile and a one-coordinate logarithm.
We isolate what could be lost by keeping only the latter condition.
It forces complex strong Atiyah even beyond the finitely presented groups.
Any remaining failure has a positive two by two matrix of rational expressions whose rank drops from two to one.
The last scalar inverse in testing this drop cannot have a common bound.

## Statement

### Single coordinate

Fix a finitely presented torsion-free \(U\) containing all finitely presented torsion-free groups, as in [C413](Yin_C_A0413_v1.md#statement).
Use left convolution, regular probability trace \(\tau\), its sum \(\mathrm t\) on matrix diagonals, and \(L_-(X)\) the integral of the negative part of the logarithm on the strictly positive singular spectrum.
Write \(\nu(X)\) for kernel dimension and \(N_X(s)=\mathrm t\mathbf1_{[0,s]}(|X|)\), including the kernel.
Bounded complexity of integral matrices means bounded dimensions and bounded total absolute coefficient sum over all entries.

Consider the following single-coordinate condition on \(U\).
For integral systems
\[
           K=[T\ \ e],\qquad T\in M_m(\mathbb ZU)
           \ \text{injective},\qquad e\in M_{m,1}(\mathbb ZU),
           \qquad KK^*\ge\lambda I,                                     \tag{1}
\]
require a uniform finite bound on \(L_-(D)\) at each bounded complexity and fixed \(\lambda>0\), where \(D=(\pi_{\ker K})_{m+1,m+1}\).
Equivalently one can use just [C1702 (3)](Yin_C_A1702_v1.md#statement) with any of its choices of \(\delta,\sigma\).

### Three consequences which also suffice

Use any sequence of finite tuples of a common length in \(U\) converging in marked groups to a marking of \(G\).
Take the generated groups, with convergence meaning eventual agreement on each word equality.
Thus \(G\) is torsion-free.
Use the subscript \(i\) for the sequence and \(\infty\) for the limit.
An expression with **uniformly bounded inverses** here is a fixed matrix expression in these labels with rational coefficients, arithmetic, blocks, adjoints and ordinary square inversions, all the inversions having bounded operator norms uniformly on this sequence and at the limit.
In particular the values are bounded operators of uniformly bounded norm.

The condition (1) on the logarithm is equivalent to the following three assertions together.

1. Every complex group-ring matrix on every torsion-free group has integer regular rank.
2. On every such convergent sequence, for each fixed integral square word matrix \(Y\) injective at all indices including \(\infty\), one has \(\sup_i L_-(Y_i)<\infty\).
3. On every such sequence, each scalar expression \(f\) with uniformly bounded inverses satisfies
   \[
                         f_\infty=0\quad\Longrightarrow\quad
                                  f_i=0\text{ eventually}.                \tag{2}
   \]

In addition (1) on the logarithm gives a uniform bound on \(L_-(f_i)\) for **every** such scalar expression along the sequence.
It does not require the scalar itself to be boundedly invertible.
In particular one can impose fixed complexity and common inverse bounds without prescribing the convergent sequence.

### The remaining test

The uniform assertion in A0006 v2 on all torsion-free groups is equivalent to the condition on (1) together with the following requirement on the same sequences.
For every positive matrix
\[
                      B=\begin{pmatrix}a&b\\ b^*&d\end{pmatrix}         \tag{3}
\]
of scalar expressions with uniformly bounded inverses, injectivity at each finite index must imply injectivity at the limit.

More precisely, suppose the condition on (1) holds but the uniform assertion fails.
Then there is a matrix (3) with the following simultaneous properties.

* \(B_i\) is injective for every finite \(i\), while \(\operatorname{rk}B_\infty=1\).
  Both diagonal entries are injective even at the limit.
  The quantities \(L_-(B_i)\) tend to infinity, but \(L_-(a_i)\) and \(L_-(d_i)\) stay bounded.
* For every two-entry column \(v\) of expressions with uniformly bounded inverses,
  \[
                          \inf\operatorname{spec}(v_i^* B_i v_i)
                                             \longrightarrow0.          \tag{4}
  \]
  One can pass to any subsequence and add finitely many labels of \(U\), provided the enlarged tuples converge in marked groups.
* The scalar \(d-b^*a^{-1}b\), using the affiliated inverse of \(a\), is injective at every finite index and zero at the limit.
  Thus in the presence of (1) it is enough to extend (2) to this form using just one additional affiliated inverse.

All equivalences in this statement are qualitative.
The condition on (1) itself and the exclusion of (3) under that condition are left open.

## Argument

### Passing to the prescribed row bounds

In (1), \(D\) is a positive injective contraction by [C1699 (1)](Yin_C_A1699_v1.md#statement).
Conversely in a surjective system with one extra column that result gives \(\nu(D)=\nu(T)\).
The tests in C1702 (3) have bounded complexity at each \(h\) by [C1700 (1)](Yin_C_A1700_v1.md#statement), including the bound on the number of rows since each is nonzero.
They have the requisite positive lower bound at that \(h\).

For the reverse passage, pad \(T\) by an identity and the column by zeros up to a power of two at least two.
This preserves \(D\), reduces the lower bound at most to \(\min(1,\lambda)\) and changes the complexity by a bounded amount.
Use a smaller positive rational lower bound and [C1700 (2)](Yin_C_A1700_v1.md#statement).
It gives a common \(h\) and integral row systems with the same kernel projections satisfying the prescribed bounds.
This proves the equivalence of the two single-coordinate conditions.

### A strict margin at one spectral cutoff

Assume the condition on (1).
Consider any family of injective integral squares \(Y\) on \(U\) of bounded complexity such that for one \(s>0\) and \(\eta>0\) we have
\[
                               N_Y(s)\le1-\eta.                        \tag{5}
\]
Then \(L_-(Y)\) is bounded throughout the family.

Indeed take \(l\ge1\) integral bounding the coefficient sums and pad \(Y/l\) with an identity to a common power of two \(m\ge2\), writing \(A\) for the resulting contraction.
Use \(s_0=\min(s/l,1/2)\).
Take the single free column \(E\) of [C1699 (2)](Yin_C_A1699_v1.md#statement) for \(A\), over the free product of \(U\) with a free group on two generators.
As \(N_A(s_0)\le1-\eta\), this gives
\[
            K_0=[A\ \ E],\qquad K_0K_0^*\ge\gamma^2 I,\qquad
                  \gamma=s_0(\sqrt{1+\eta/m}-1)>0 .
\]
Multiplying by \(ml\) gives integral systems of bounded complexity with unchanged kernel, since \(mE\) has coefficient sum at most \(m^2\).
The free product is finitely presented and torsion-free by adding free generators and using the free product normal form.
Embed it in \(U\).
Right cosets preserve the regular laws, kernel projections and gaps.

Thus for \(D\) the last diagonal entry of the projection onto the kernel of \(K_0\), \(L_-(D)\) is uniformly bounded.
C1699 (1) gives \(N_A(\gamma v)\le N_{D^{1/2}}(v)\) for \(0<v<1\).
Integrating below \(\gamma\) and using total trace above it yields
\[
            L_-(Y)\le L_-(A)\le m\log(1/\gamma)+L_-(D)/2 .             \tag{6}
\]

In particular every single injective integral square on \(U\) has finite negative logarithmic integral by choosing its own cutoff.
By [C1397, part 3](Yin_C_A1397_v1.md#statement), failure of complex strong Atiyah on finitely presented torsion-free groups would instead give an injective integral Gram matrix on \(U\) of infinite loss.
This proves integer ranks on that class.

### A noninteger rank in a limiting group

For fixed word matrices on a convergent sequence the singular measures converge weakly.
Indeed the Gram moments agree eventually at each degree by the word tests, the norms are bounded and polynomials approximate continuous functions on the common compact spectral interval.
Hence at every positive continuity point of the limiting distribution the counts \(N_{Y_i}\) converge.

Suppose assertion 1 fails.
By [C1603 (2)](Yin_C_A1603_v1.md#two-scopes) with \(n=1,\ \lambda=1\) in the all-groups scope, there is an integral square word matrix \(Y\) at a finitely generated torsion-free marking with
\[
                               0<\nu(Y_\infty)<1 .
\]
Approximate this marking by tuples in \(U\), as in [C1398](Yin_C_A1398_v1.md#an-injective-sequence-on-the-universal-group), taking the word tests through length \(i\) at step \(i\).
Choose a positive continuity point \(s<1\) with \(N_{Y_\infty}(s)<1\).
Thus (5) holds eventually with a common \(\eta>0\).
The matrices \(Y_i\) are then injective by integer ranks on \(U\), so (6) applies.
Yet at arbitrarily small positive continuity points \(u\) we have
\[
     \liminf_i L_-(Y_i)\ge
           \lim_i N_{Y_i}(u)\log(1/u)\ge\nu(Y_\infty)\log(1/u).
\]
This is impossible, proving assertion 1.

When \(Y\) is injective also at the limit, use a positive continuity point with limiting count less than \(1/2\).
This gives assertion 2 by (6) and individual finiteness at the finitely many earlier indices.

### Uniformly bounded inverses

Along any convergent sequence every expression of the specified kind has convergent trace moments, with the values at the limit obtained by the same formulas.
To see this, approximate the inverse of each square \(a\) by approximating the function \(1/t\) on a common positive spectral interval for \(a^*a\) and multiplying the resulting polynomial in \(a^*a\) on the right by \(a^*\).
Proceed inductively, using uniform boundedness at each step.
Thus the expressions admit uniform norm approximation by word polynomials, whose trace moments converge.
If common bounds on inverses are known only at the finite indices, they persist at the limit.
Indeed at each step the same closed interval contains the limiting Gram spectrum by weak convergence and faithfulness, and a square bounded below is invertible in a finite von Neumann algebra.

We will use the elementary system representation
\[
                          f=d-c a^{-1}b                               \tag{7}
\]
with integral word matrices and a common bound for \(\|a^{-1}\|\), taking an unused identity block when needed.
For clarity, for an input \(u\) solve \(a y=b u\) for the auxiliary column and output \(d u-cy\).
Fixed rational polynomial matrices admit such a system with a constant positive integer multiple of an identity as denominator.
Addition and blocks juxtapose the auxiliary systems with appropriate input repetitions and output selections.
Products feed the first output to the second system, giving block triangular auxiliary matrices whose inverse blocks are products and sums of uniformly bounded matrices.
Taking the adjoint exchanges \(c,b\) and takes adjoints of the blocks.
For inversion prescribe the old output, include the old input as an unknown and use the square system with rows \([a,-b]\) and \([-c,d]\).
Its Schur complement is \(f\), and its inverse is uniformly bounded by block elimination if \(f^{-1}\) is.
This proves (7) for any specified expression, using selections or sign changes for the new output.

Now take a scalar expression \(f\) with \(f_\infty=0\).
Use the integral systems
\[
        K=\begin{bmatrix}a&b&0\\c&d&1\end{bmatrix},\qquad
        T=\begin{bmatrix}a&b\\c&d\end{bmatrix}.
\]
The right inverse sending \((u,v)\) to \((a^{-1}u,0,v-ca^{-1}u)\) has uniformly bounded norm, so \(KK^*\) has a common positive lower bound.
The kernels consist of columns \((-a^{-1}b\,y,y,-fy)\).
Consequently the last diagonal entry \(D\) of \(I-K^*(KK^*)^{-1}K\) vanishes at the limit, and \(\tau(D_i)\to0\) by the approximation argument.

The rank of \(T\) is the order of \(a\) plus the rank of \(f\), by block elimination.
By assertion 1 this last rank is either zero or one, at each index including the limit.
If \(f_i\ne0\) for infinitely many \(i\), then \(T_i\) is injective there, and so is \(D_i\).
The bound \(L_-(D_i)\ge-\log\tau(D_i)\) by scalar Jensen for the positive contraction contradicts (1).
This proves assertion 3.

For the additional bound, if \(f_\infty=0\) use assertion 3 and treat each nonzero exception separately.
If \(f_\infty\ne0\), then \(\tau(f_i^*f_i)\) has positive limit, so \(T_i\) is eventually injective and \(T_\infty\) is injective.
Assertion 2 bounds \(L_-(T_i)\) there.
For every single nonzero exceptional value the same finiteness follows from the individual conclusion for \(T_i\).
Block elimination gives \(\operatorname{diag}(a_i,f_i)\) from \(T_i\) by left and right triangular factors whose inverses have uniformly bounded norm.
Thus for injective \(T_i\) we have
\(N_{f_i}(u)\le N_{T_i}(C u)\) for \(u>0\) and a fixed \(C\ge1\).
Indeed map the low spectral space of the diagonal matrix through the right factor, retaining dimension, and use the two inverse norm bounds to control \(T_i\) on the result.
Integration proves the claim with additional cost at most the order of \(T\) times \(\log C\).
Zero values of \(f_i\) cost zero.
If a bound failed at fixed expression complexity and common inverse bounds, take one pattern and a convergent subsequence of markings with unbounded losses.
Here fixed complexity bounds the number and dimensions of operations and the rational numerators and denominators, using one letter per group label occurrence.
The subsequence exists by diagonal selection over the word equalities, and the common inverse bounds persist, contradicting the result just proved.

### Converse for the single coordinate

Assume assertions 1–3.
In a contrary sequence for (1) with \(L_-(D_i)\to\infty\), take a common integral pattern and a convergent subsequence of markings.
The lower bound for \(KK^*\) persists at the limit.
If \(T_\infty\) is injective, assertion 2 and \(N_{D_i^{1/2}}(v)\le N_{T_i}(\sqrt{b_0}v)\) for \(0<v<1\) by C1699 (1), with \(b_0\ge1\) a common norm bound for \(KK^*\), give
\[
                        L_-(D_i)\le 2L_-(T_i)+m\log b_0 .
\]
Otherwise \(\nu(T_\infty)\ge1\).
The entire kernel of \(K_\infty\) has dimension one by surjectivity, and contains that of \(T_\infty\) with zero last coordinate.
Thus the last diagonal entry \(D_\infty\) vanishes.
It is an expression with uniformly bounded inverses, so assertion 3 contradicts injectivity of \(D_i\).
This completes the first equivalence.

### Only two coordinates remain

Suppose first that the uniform assertion in A0006 v2 holds.
The comparison in the preceding paragraph gives (1) on the logarithm since the positive logarithms of \(T\) are bounded at fixed complexity.
For a matrix \(B\) of (3) injective at the finite indices, write the matrix version of (7), with the output now of order two.
The enlarged integral squares \(T_i\) are injective.
Their limit is injective, since any kernel mass there would force unbounded loss on \(T_i\) by the continuity-point argument after (6).
Block elimination proves injectivity of \(B_\infty\).

Conversely suppose the uniform assertion fails while the bound in (1) holds.
By C1397, part 3, there are injective integral squares on \(U\) of bounded complexity with losses tending to infinity.
Passing to a common pattern and a convergent sequence yields a singular limit by assertion 2.
Among all convergent sequences of integral squares injective at the finite indices on \(U\) and singular at the limit, take one \(Y\) of least order \(k\).
One has \(k\ge2\).
Indeed a singular scalar in the limit would be zero by assertion 1, and vanishing of a fixed group-ring scalar is preserved on the sequence by finitely many word tests.

For the first \(k-1\) columns of \(Y\), the square Gram matrix is injective along the sequence and by minimality at the limit.
Thus \(Y_\infty\) has rank at least \(k-1\), hence exactly \(k-1\) by assertion 1.
Set \(A=(Y^*Y)\oplus I_{m-k}\) for a power of two \(m\ge k\).
The count of \(A_\infty\) near zero tends to one.
At a sufficiently small positive continuity point \(s\) of its distribution, the counts of \(A_i\) are at most \(3/2\) after discarding finitely many indices, including the same bound at \(\infty\).

Conjugate \(A\) by the rational unitary \(W\) in [C1693 (1)](Yin_C_A1693_v1.md#statement), working over the free product with two fresh free generators.
Use a fixed embedding of \(U*\mathbb F_2\) in \(U\) at the finite indices.
The enlarged tuples converge to the free product marking of \(G*\mathbb F_2\), since the normal form of each fixed word is decided by finitely many old word tests.
Set \(H=W^* A W\).
Its spectral projections are free from the constant matrix algebra for the normalized matrix trace.

Compress \(H\) to the first \(m-2\) coordinates.
If \(m>2\), the projection \(Q=\mathbf1_{[s,\infty)}(H)\) has normalized trace at least \(1-3/(2m)\), greater than \((m-2)/m\) by at least \(1/(2m)\).
Hence the compression \(C\) satisfies
\[
                        C\ge s(\sqrt{1+1/(2m)}-1)^2 I
\]
by [C1694 (4)](Yin_C_A1694_v1.md#bounded-inverses-in-the-required-corners).
Take \(B\) to be the Schur complement of \(C\) in \(H\), or \(H\) itself if \(m=2\).
It is positive and of the form (3), since \(W\) has rational coefficients in this size and the only required inversion so far has a common bound.
Block elimination gives rank two at finite indices and rank one at the limit, returning to the summed trace convention.
The count argument at (6) applies to \(B\) by the uniform polynomial approximations, so \(L_-(B_i)\to\infty\).
The two diagonal entries are injective at each finite index by positivity and injectivity.
Neither can vanish at the limit by assertion 3.
They come from (7), hence are injective there by assertion 1 and block elimination.
The scalar conclusion proved above controls both negative logarithmic integrals.

### All choices of the first column

Suppose that along a subsequence \(v_i^* B_i v_i\) is bounded below by a common positive constant.
Allow any convergent enlargement as in (4).
The limiting original subgroup embeds in the new limiting group because the tests involving only its letters are unchanged.
All previous ranks persist by right cosets.
The lower bound for the compression persists at the limit by weak convergence and faithfulness.

The column \(v_i\) has rank one.
Some standard column \(e_j\) makes \([v_i\ \ e_j]\) of rank two.
Indeed its rank is an integer by (7) and assertion 1, and if neither choice increased rank both standard columns would lie in the closed range of \(v_i\).
Take a further subsequence with the same \(j\).
The positive matrix
\[
                [v\ \ e_j]^* B [v\ \ e_j]
\]
is injective at each finite index and has rank at most one at the limit.
Its first entry has uniformly bounded inverse, so the scalar Schur complement has uniformly bounded inverses in its construction.
It is nonzero at the finite indices but zero at the limit, contrary to (2).
This proves (4).

Finally \(a\) has an affiliated inverse at every index by its injectivity.
Eliminating \(a\) in (3) over affiliated operators adds one to the rank of the scalar \(d-b^*a^{-1}b\).
That scalar therefore has rank one before the limit and zero at it.
By (4) applied to the first standard column, no subsequence at the finite indices can provide a common bounded inverse for \(a\).
This identifies the remaining issue even after the single-coordinate condition.

## Current assessment

[Selected decision](#decision-reviewed-single-coordinate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The one-coordinate equivalences and the positive two by two obstruction to the full uniform assertion. |
| argument | [Argument](#argument) | Single free column at a strict margin, elimination of fractional ranks, zero identities, and free elimination down to two coordinates. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of a fixed torsion-free finitely presented group containing the required groups. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 3 on injective tests on this group, including the failure alternative. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Approximation by markings on the universal group in the proof of the injective sequence. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral witness of nullity strictly between zero and one from any failure of complex strong Atiyah. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Rational unitary with free conjugated algebra in power of two sizes. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Quantitative gap in a compression in (4). |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Projection block spectrum, free column, integrality after scaling and both gap estimates. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Row normalization with unchanged kernel and coefficient bounds. |
| support | [C1702](Yin_C_A1702_v1.md#decision-reviewed-quantile-separation) | The comparison test (3) with the parameters and row restrictions of (1). |

### Decision reviewed-single-coordinate

| Field | Value |
| --- | --- |
| date | 2026-12-31T11:28 |
| status | proved |
| reason | The strict margin below one unit excludes fractional limiting nullity. The independent review confirms both qualitative equivalences, the scalar logarithm estimate, the compression to order two and the obstruction for all additional columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The one-coordinate equivalences and the positive two by two obstruction to the full uniform assertion. |
| argument | [Argument](#argument) | Single free column at a strict margin, elimination of fractional ranks, zero identities, and free elimination down to two coordinates. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of a fixed torsion-free finitely presented group containing the required groups. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 3 on injective tests on this group, including the failure alternative. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Approximation by markings on the universal group in the proof of the injective sequence. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Integral witness of nullity strictly between zero and one from any failure of complex strong Atiyah. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Rational unitary with free conjugated algebra in power of two sizes. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Quantitative gap in a compression in (4). |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Projection block spectrum, free column, integrality after scaling and both gap estimates. |
| dependency | [C1700](Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Row normalization with unchanged kernel and coefficient bounds. |
| support | [C1702](Yin_C_A1702_v1.md#decision-reviewed-quantile-separation) | The comparison test (3) with the parameters and row restrictions of (1). |
| review | [R2716](../audits/reviews/Yin_R_A2716_v1.md#finding) | Full independent review including the passage to arbitrary torsion-free groups and the precise one-inverse obstruction. |
