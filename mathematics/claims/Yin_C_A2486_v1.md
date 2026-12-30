---
author: Yin
---

# Bounding the first height of a product by its regular rank

I obtained this result for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
With an additive height the truncation estimate of [C2460](Yin_C_A2460_v1.md#statement) bounds how long a product can vanish in a series expansion.
The bound counts internal variables once per factor.
Applied to the scaling equation of [C2246](Yin_C_A2246_v1.md#statement), it excludes every multiplier of infinite order for affiliated units with the indicated denominators.
No injectivity hypothesis on the initial coefficients is needed.

## Statement

### Expressions at a character

Let \(G\) be a discrete group with an additive homomorphism \(\phi:G\to\mathbb R\), possibly zero.
Use the [Novikov ring](../audits/literature/HK26/Yin_U001.md#hk26-u001) over \(\mathbb C\), with just finitely many labels below each fixed height.
Use \(v_\phi\) for the least height in a matrix of such series, with value \(+\infty\) for zero.
Form matrix expressions from finite matrices over \(\mathbb C G\) by block assembly, addition, multiplication and inverses of square expressions invertible in this ring.
Write \(F_{\rm s}\) for the series and \(F_{\rm a}\) for evaluation by left convolution in the affiliated algebra with the regular trace summed on matrix diagonals.
Use \(r\) for the trace of the range projection.

The affiliated evaluations always exist and
\[
                        F_{\rm a}=0\quad\Longleftrightarrow\quad F_{\rm s}=0 .
                                                                        \tag{1}
\]
For every fixed finite list of expressions there are constants \(h,C\ge0\) such that every nonzero compatible product \(W\) of \(l\ge1\) members satisfies
\[
               0\le \big(v_\phi(W_{\rm s})+hl\big)\, r(W_{\rm a})
                        \le C l .                                       \tag{2}
\]
In particular the first height of products of affiliated units grows at most linearly, even if none is invertible in the series ring.

### Consequences for scaling

Let \(P,Q\) be square expressions of the same positive size.
If
\[
            P_{\rm a} Q_{\rm a}=\lambda Q_{\rm a} P_{\rm a},\qquad
            \lambda\in\mathbb C^\times
                   \text{ of infinite multiplicative order},            \tag{3}
\]
then for all \(n,m\ge1\)
\[
                 r(P_{\rm a}^n Q_{\rm a}^m)
                           \le C(1/n+1/m).                              \tag{4}
\]
If all inversions are of \(1-g\) with \(\phi(g)\ne0\), the bound improves to
\[
                 r(P_{\rm a}^n Q_{\rm a}^m)
                          \le C\exp(-c\,nm/(n+m)),\qquad c>0.           \tag{5}
\]
The constants here and below can depend on the expressions and multiplier.
In particular for two affiliated units any nonzero multiplier must be a root of unity.

There is also a version without a character on \(G\).
Allow arbitrary sums, blocks and products of finite matrices and inverses of nonzero group-ring elements each supported in an abelian subgroup, possibly different for each denominator.
For each ratio \(x\) of two different support labels of any one denominator require a finite-index subgroup of \(G\) containing a positive power of \(x\) and a real character of that subgroup nonzero at this power.
The subgroups and characters can be chosen separately.
Then all inverses exist in the affiliated algebra and (3) implies (4).
For denominators \(1-g\) under this condition it implies (5).
It suffices throughout to work in a common subgroup containing all labels.
No torsion assumption on \(G\) is used.

## Argument

### Finite presentations and the choice of heights

Over the series ring, each expression has a presentation
\[
                 F=D+C A^{-1}B                                         \tag{6}
\]
with all four matrices finite over the group ring and \(A\) square invertible over the series ring.
Indeed the auxiliary equations are \(Au=Bx,\ y=Dx+Cu\), starting with no auxiliary variables.
Run systems in parallel for block assembly and sums.
For a product substitute the first output into the second system, giving a triangular auxiliary matrix with invertible diagonal blocks.
To invert a square output use
\[
            \begin{pmatrix} A&-B\\ C&D\end{pmatrix}
            \binom u x=\binom 0 y
\]
and return \(x\).
Eliminating \(u\) gives the invertible Schur complement \(F\).
Use these presentations also for all subexpressions.

For each such \(A\), truncate its series inverse to a finite matrix \(V\) so far that
\[
                      R=I-AV,\qquad R'=I-VA
\]
have only strictly positive heights.
This works by the fixed lower bound on the heights of entries of \(A\).
Then \(A^{-1}=V\sum_{j\ge0}R^j\), with a left inverse also given by the other residual.
We can thus work on the finitely generated subgroup containing the finite data.
The copies on its right cosets give the same traces for convolution and the same affiliated identities by spectral calculus and closed operations.

Choose an integer character \(\psi\) on this subgroup keeping all the finitely many residual labels strictly positive.
Indeed real characters are real linear forms on the free abelian part of the abelianization, and we can approximate by rational forms and clear denominators.
Both geometric expressions for each inverse work equally for \(\psi\).
The resulting coefficients at each label are identical for the two characters since the same sums are locally finite at each label.
This also gives the presentations recursively over the second ring, including the inverse step by elimination.
Moreover there is \(b\ge1\) such that \(\phi(x)\le b\psi(x)\) for every residual label.
The other finite labels in (6) and \(V\) have bounded differences \(\phi(x)-b\psi(x)\).
Expanding a word using (6) and the residuals therefore gives
\[
                 v_\phi(W_{\rm s})\le b v_\psi(W_{\rm s})+O(l)         \tag{7}
\]
whenever the series is nonzero.
Indeed any surviving label at minimum \(\psi\) admits at least one path with only \(O(l)\) nonresidual factors.
There is also a linear lower bound for either height by additivity.

### Computing rank by truncation

For a finite matrix \(T\) write \(T(z)\) for the substitution \(g\mapsto z^{\psi(g)}g\).
On the unit circle this is the trace preserving twist implemented by multiplying the standard basis at \(x\) by \(z^{\psi(x)}\).
For series the same notation gives formal Laurent series with finite group-ring coefficients.
This substitution is injective.

The truncations of \(I-R(z)\) modulo \(z^L\), \(L\ge1\), are invertible triangular matrices with identity diagonal.
By [C2460 (2)](Yin_C_A2460_v1.md#truncated-products), \(I-R(1)\) has full rank.
Thus \(A\) is invertible in the affiliated algebra, since \(AV\) has full rank and these are square matrices over a finite algebra.
This applies also to the bordered matrices used above.
By induction and Schur elimination every affiliated evaluation exists with formula (6).

In (6) replace \(A\) by \(I-R\) and \(C\) by \(CV\), preserving both values.
In the twisted system multiply \(B(z)\) by \(z^s\), the new \(C(z)\) by \(z^s\) and \(D(z)\) by \(z^{2s}\), using one nonnegative integer \(s\) large enough for the finite list.
All coefficients of the system are now polynomials of degrees at most a fixed \(d\).
The formal output operator becomes \(z^{2s}F_{\rm s}(z)\).
On the circle the affiliated output operator is the twist of \(F_{\rm a}\) times \(z^{2s}\).

Cascade \(l\) such systems in the order of application.
Keep each intermediate output as a variable with its defining equation.
Thus at stage \(i\), with shifted coefficients denoted by tildes, use
\[
     (I-R_i(z))u_i-\widetilde B_i(z)y_{i-1}=0,\qquad
     y_i-\widetilde C_i(z)u_i-\widetilde D_i(z)y_{i-1}=0 .
\]
Use \(y_0\) as external input and at the last stage return
\(\widetilde C_l(z)u_l+\widetilde D_l(z)y_{l-1}\) in place of the second equation.
Write \(T(z)\) for the rectangular polynomial matrix giving the internal left sides and final output, with all internal variables and \(y_0\) as columns.
Its degree is at most \(d\), its dimensions at most \(M l\) for a fixed \(M\), and its internal square part of size \(a\) is block triangular.
On the circle \(T(z)\) is a twist of \(T(1)\) up to row and column phases.
Indeed give \(y_i\) weight \(2is\) and \(u_i\) weight \((2i-1)s\), using the corresponding variable weight for each equation and \(2ls\) for the returned output.
Every extra power is the row weight minus the column weight.
At \(1\), elimination gives \(r(T(1))=a+r(W_{\rm a})\).

Modulo \(z^L\) the internal part is invertible by the triangular structure and the identity constant diagonals.
Eliminating it leaves precisely multiplication by \(z^{2sl}W_{\rm s}(z)\) modulo \(z^L\).
Call the latter matrix \(U_L\).
The full truncation has rank \(aL+r(U_L)\).
Consequently [C2460 (2) and (3)](Yin_C_A2460_v1.md#truncated-products) give
\[
                  0\le L r(W_{\rm a})-r(U_L)\le d M l .              \tag{8}
\]
If one evaluation vanishes, this forces the other to vanish by taking all \(L\), since a nonzero coefficient acts with positive rank.
For a nonzero product take \(L=2sl+v_\psi(W_{\rm s})\), the number of initial zero coefficients.
If positive, this gives \(Lr(W_{\rm a})\le dMl\), also true when \(L=0\).
Together with (7), the linear lower bound and the fixed bound on output rank this proves (1) and (2).

### Counting all intermediate swaps

By (1), (3) holds as an identity of series.
Suppose \(P^n Q^m\) is nonzero and set \(l=n+m,\ N=nm,\ H=\max(0,v_\psi(P^n Q^m))\) in series.
Starting at \(Q^m P^n\) and moving the \(P\)'s left one step at a time gives \(N+1\) words.
At a common label of minimum height and in a common matrix entry their coefficients are
\[
                            \lambda^j u,\qquad 0\le j\le N,\quad u\ne0 .
                                                                        \tag{9}
\]
We give the arithmetic details since taking all these coefficients also treats multipliers of modulus one.

Use the [coefficient count in C2246](Yin_C_A2246_v1.md#counting-coefficients-at-a-fixed-height) as follows.
Take the finitely generated field of the finite scalar data including \(\lambda\).
Use \(k=\mathbb Q(\lambda)\) for algebraic \(\lambda\), otherwise \(k=\mathbb Q\).
Choose a transcendence basis \(t\) over \(k\) including \(\lambda\) when transcendental.
Represent scalars by multiplication matrices in a basis over \(k(t)\), which has finite extension degree in our field.
For algebraic \(\lambda\) use the power basis of \(k\) over \(\mathbb Q\) for scalar coordinates.
After multiplying all the matrices for (9) by the same nonzero polynomial in \(t\), the entries are polynomials with integer coordinates in this basis.
Their degrees and the logarithms of the maximum absolute coordinates, with maxima taken at least one, are bounded by
\[
   E=C_0(l+H),\qquad\text{or in the case of (5) by}\qquad
   E=C_0 l\big(1+\log(1+H/l)\big).                                    \tag{10}
\]

Indeed expanding the presentations uses \(O(l)\) finite factors and geometric series, with at most exponentially many choices of terms in \(l\) before selecting their exponents.
Those exponents sum to at most \(H+O(l)\), since every residual step adds at least one and all finite factors have a fixed lower bound.
This counts at most \(\exp(O(l+H))\) choices by weak compositions.
Expanding the powers gives at most that order of terms, each with \(O(l+H)\) scalar factors.
For (5) use the original expressions, choosing \(\psi\) also to preserve the strict signs at the relevant \(g\)'s.
Orient each inverse by reversing a negative label and taking out a signed monomial.
The unbounded powers now carry no scalar factors, so the lengths are \(O(l)\) and the number of terms is bounded by the exponential of \(O(l(1+\log(1+H/l)))\), by the binomial bound \(\binom ab\le(ea/b)^b\) for \(a\ge b\ge1\).
Pad by identities to a common length.
Use a common polynomial denominator for the fixed scalar matrices at each step, including an integer multiple clearing the rational structure constants of the power basis as well as coordinates.
In detail, one can take every cleared coordinate divisible by a common denominator of those structure constants, a property preserved by products.
Coefficient sums in absolute coordinates grow at most by a fixed factor times the product of the sums at each multiplication.
This proves (10) with one common clearing factor, without a norm hypothesis on residual powers.

If \(\lambda\) is transcendental the degree shift in (9) gives \(N\le E\).
Otherwise take a nonzero polynomial coefficient in an entry of the first cleared matrix.
The corresponding coordinates for all words give vectors
\[
                 b_j=\operatorname{coord}(\lambda^j\beta)
                        \in\mathbb Z^f,\qquad
                 f=[k:\mathbb Q],\quad \beta\ne0,\quad
                 \|b_j\|_\infty\le e^E .                              \tag{11}
\]
We can take \(N\ge f\), absorbing smaller values into constants.
The first \(f\) columns are independent, with absolute determinant at most \(f! e^{fE}\).
If \(\lambda\) is not an algebraic integer, every further column strictly enlarges the lattice generated by its predecessors, since equality would give a monic integral relation after division by \(\beta\).
Each enlargement lowers its index in \(\mathbb Z^f\) by a factor at least two.
Hence \(N=O(E)\).

If \(\lambda\) is an algebraic integer of infinite order, some conjugate has absolute value greater than one.
Otherwise the characteristic polynomials of multiplication by its positive powers in the power basis would be monic integral of fixed degree with bounded coefficients, so only finitely many powers could occur among their roots.
Let \(L\) be multiplication by \(\lambda\) in this basis.
The matrix \(L^{N-f+1}\) is the last \(f\) columns in (11) times the inverse of the first \(f\) columns.
The determinant lower bound one and the cofactor formula bound its norm by \(\exp(O(E))\).
Its spectral radius now gives \(N=O(E)\) again.

For (4), if \(N/l\) is large enough, (10) forces \(v_\psi(P^n Q^m)\ge c_1 N\).
For (5) it forces \(v_\psi(P^n Q^m)\ge c_2 l\exp(c_2 N/l)\) in that range.
Apply (8) at the initial zero length as before.
Bounded \(N/l\) costs only a change of constants by the fixed matrix size.

### Passing to a common finite cover

Restrict first to the finitely generated support subgroup, intersecting with each given subgroup and restricting its character.
Take a common finite-index normal subgroup \(K\) by intersecting the kernels of the finitely many coset actions.
Write \(q=[G:K]\) in this reduced group.
Each \(x^q\) belongs to \(K\) and remains detected by the corresponding character, by taking a common multiple of the two exponents.
Every \(r^{-1}x^q r\) for \(r\) a representative in \(G/K\) is then detected by some character of \(K\) by conjugation.
A single real character \(\chi\) of \(K\) avoids zero on all these labels since a real vector space is not a finite union of proper linear hyperplanes.
Changing representatives has no effect, by invariance under conjugation in \(K\).

Use the [finite cover representation of C1496](Yin_C_A1496_v1.md#statement), writing \(G\) as the union of \(rK\).
The resulting regular matrix ranks over \(K\) are multiplied by \(q\), since each diagonal site has the original trace and the representation is unitary after reindexing.
The same applies to affiliated operations by spectral calculus and closed sums and products.

Let a denominator have support in an abelian subgroup \(J\).
On each \(J\)-orbit of \(G/K\) choose a starting coset \(rK\).
There is an additive character on \(J\) given by
\[
                        \eta(y)=q^{-1}\chi(r^{-1}y^q r).
\]
The support has a unique minimum for \(\eta\), since all ratios of distinct labels have nonzero height.
Thus the denominator is a series unit over \(J\), by factoring its minimum monomial and using the geometric series on the remaining strictly positive part.
This inverse gives a matrix of series over \(K\) on the orbit.
Indeed use coset representatives \(y_i r\) with \(y_i\in J\).
A term \(y\) sending coset \(i\) to \(j\) gives the label \(r^{-1}y_j^{-1}y y_i r\in K\) of height
\(\eta(y)-\eta(y_j)+\eta(y_i)\).
The shifts are fixed per entry, so the cover representation extends by locally finite sums and respects products.
Changing representatives conjugates by a monomial matrix.
All the denominator matrices are therefore invertible at the same character.
Apply (1) and (4) over \(K\).
For \(1-g\) first use the finite geometric sum up to exponent \(q-1\) and the inverse of \(1-g^q\).
The latter is diagonal on the cover with all directions detected, so (5) applies as well.

This excludes the scaling construction at \(1/64\) with these denominators.
It does not settle divisors invisible to finite-index characters or the full torsion-free lower bounds.

## Current assessment

[Selected decision](#decision-reviewed-first-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:59 |
| status | open |
| reason | Independent verification is pending for truncation, rank decay and simultaneous passage to the finite cover. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both evaluations, the product estimate, the scaling bounds and the finite-index version. |
| argument | [Argument](#argument) | Auxiliary variables, two heights, truncated elimination, the swap lattice and the orbitwise inverses. |
| dependency | [C2460](Yin_C_A2460_v1.md#decision-reviewed-successive-weights) | Rank and total deficit estimates (2) and (3) for polynomials with fixed boundary law. |
| dependency | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Coefficient expansion and clearing of denominators in the proof of (14) and (15), with the needed count given here. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Regular matrix representation by cosets in the statement and argument. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Convention for Novikov series at an additive character with complex coefficients. |

### Decision reviewed-first-heights

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:04 |
| status | proved |
| reason | The truncated rank estimate and all intermediate swaps give the stated decay, including simultaneous passage to the finite cover. The algebraic integer step proved here is the classical Kronecker theorem recalled in [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1), checked for attribution only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both evaluations, the product estimate, the scaling bounds and the finite-index version. |
| argument | [Argument](#argument) | Auxiliary variables, two heights, truncated elimination, the swap lattice and the orbitwise inverses. |
| dependency | [C2460](Yin_C_A2460_v1.md#decision-reviewed-successive-weights) | Rank and total deficit estimates (2) and (3) for polynomials with fixed boundary law. |
| dependency | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Coefficient expansion and clearing of denominators in the proof of (14) and (15), with the needed count given here. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Regular matrix representation by cosets in the statement and argument. |
| support | [HK26, Yin U001](../audits/literature/HK26/Yin_U001.md#hk26-u001) | Convention for Novikov series at an additive character with complex coefficients. |
| review | [R2459](../audits/reviews/Yin_R_A2459_v1.md#finding) | The two evaluations, all product and scaling bounds, and the finite cover, including the local algebraic integer argument. |
