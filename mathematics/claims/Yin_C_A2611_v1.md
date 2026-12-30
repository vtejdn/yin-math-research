---
author: Yin
---

# An orbit average at arbitrary rank with only the denominator and continuous costs

On 30 December 2026 UTC I developed this bound with a delegated researcher for Yin on the independent factors in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
[C471 (1)](Yin_C_A0471_v1.md#statement) bounds a sum over embeddings with an extra term for the number of coefficients when the matrix is singular.
Forming the Gram product **before** applying the embeddings eliminates that term even at deficient rank.
The embedded product need not be positive.
Its powers retain their rank, and the adjoints pair with a permutation of the embeddings.
This works also in the presence of the continuous parameters of [C2609](Yin_C_A2609_v1.md#statement).

## Statement

Let \(H\) be a discrete group satisfying \(D(H)\), nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) of every square integral group matrix.
Use left convolution and the group trace summed on matrix diagonals.
Let \(K\subset\mathbb C\) be a number field of degree \(d\) with ring of integers \(O\).
Let \(A(z)\) be a rectangular matrix polynomial over \(KH\) in \(b\ge0\) central variables of respective degrees at most \(e_i\).
Take any nonzero integral ideal \(I\) of \(O\) with \(I a\subset O\) for each scalar coefficient \(a\), including all entries, group labels and monomials separately.
Let
\[
           r=\max_{z\in\mathbb C^b}\operatorname{rk}A(z)
\]
in the regular representation.

For each \(i\) use a conjugation-invariant probability \(\mu_i\) on \(\mathbb C\) with finite \(\int\log(1+|z|)\,d\mu_i\) and full tests
\[
           \int\log|q(z)|\,d\mu_i(z)\ge-c_i\deg q
                 \qquad(0\ne q\in\mathbb Z[z]),\qquad 0\le c_i<\infty .
\]
Write \(\mu=\bigotimes_i\mu_i\) and \(C=\sum_i e_i c_i\), with no integration needed and \(C=0\) if \(b=0\).
Every embedding of \(K\) into \(\mathbb C\) acts only on the scalar coefficients.
The maximum rank is the same at each embedding and is attained \(\mu\)-almost everywhere.
Then
\[
        \boxed{\quad\frac1d\sum_{\sigma:K\hookrightarrow\mathbb C}
                   \int\mathcal P((\sigma A)(z))\,d\mu(z)
                 \ \ge -r\left(\frac{\log[O:I]}{d}+C\right).\quad}     \tag{1}
\]
Every integral is finite.
For \(b=0\) and algebraic integer coefficients this gives nonnegative average logarithm, with no restriction on the field or the rank.
The denominator term is attained by \(A=p^{-1}I_k\) over \(\mathbb Q\) with the ideal \((p)\) for any rational prime \(p\).

Here is the form for adjoining several atomic coordinates.
Let \(P(x,z)\) be a rectangular polynomial matrix over \((\mathbb Z[\mathrm i])H\) with \(s\) additional central variables \(x_j\) of respective degrees at most \(d_j\), retaining \(z,\mu,C\) with the same degree bounds in \(z\).
For \(1\le j\le s\) fix an algebraic number \(\lambda_j\) and put
\[
          h_f(\lambda_j)=\frac{\log a_j}{[\mathbb Q(\lambda_j):\mathbb Q]}
\]
for the positive leading coefficient \(a_j\) of its primitive irreducible integer polynomial.
Take \(\omega\) the product of the uniform probabilities on the separate conjugate orbits of the \(\lambda_j\).
Write \(r(x)=\max_z\operatorname{rk} P(x,z)\).
Then
\[
    \int\!\!\int \mathcal P(P(x,z))\,d\mu(z)d\omega(x)
      \ge-\left(\sum_{j=1}^s d_j h_f(\lambda_j)+C\right)
                                                 \int r(x)\,d\omega(x).
                                                                         \tag{2}
\]
The right hand rank integral is the actual rank averaged over the same product as on the left.
It may be less than the maximum over all complex parameters.
For example \(P(x)=x-\mathrm i\) on the orbit \(\{\mathrm i,-\mathrm i\}\) has average rank \(1/2\).
There is no linear disjointness requirement on the fields of the different coordinates.
Equation (2) also holds when \(s=0\).

## Argument

### Embeddings of a product with its adjoint

Take a finite Galois extension \(L\) of \(\mathbb Q\) containing \(K\), write \(g=[L:\mathbb Q]\), \(\Gamma=\operatorname{Gal}(L/\mathbb Q)\), and let \(c\in\Gamma\) be complex conjugation.
Restricting all \(\gamma\in\Gamma\) to \(K\) repeats every embedding \(g/d\) times, by the extension of embeddings and the stabilizer count.
Write \(A_\gamma=\gamma A\).
For a polynomial \(A(z)=\sum_\alpha A_\alpha z^\alpha\) put \(A^\sharp(w)=\sum_\alpha A_\alpha^* w^\alpha\) in separate central variables.
Set
\[
                B(z,w)=A^\sharp(w)A(z).
\]
The maximum rank of \(B(z,w)^l\) is \(r\) for every \(l\ge1\).
Indeed the last factor bounds the rank above, and \(w=\bar z\) at a maximizing \(z\) gives the \(l\)-th power of a positive Gram matrix of that rank.

The maximum rank of **any** polynomial matrix over \(LH\) stays unchanged on applying \(\gamma\) to its coefficients.
For a constant matrix this is [C469, part 1](Yin_C_A0469_v1.md#statement).
For a positive number of variables use [C1512 (3)](Yin_C_A1512_v1.md#statement).
The maximum is the limit of the ranks of the finite coefficient multiplication matrices divided by the counts of input monomials, since the ratio of counts with a fixed increase in the degree cutoff tends to one.
The coefficient multiplication matrices are over \(LH\), so C469 applies before taking this limit.

In particular \(A_\gamma\) and \((\gamma B)^l\) all have maximum rank \(r\).
We have
\[
                 \gamma B=A_{c\gamma c}^\sharp(w) A_\gamma(z),       \tag{3}
\]
since group inversion and transposition are unchanged and \(c(c\gamma c)=\gamma c\).
For \(b>0\) the measures are atomless by C2609 and their product, including two independent copies, charges no proper algebraic hypersurface.
Thus all these maxima, including that of \(A_{c\gamma c}^\sharp\), are attained almost everywhere by C1512.
The same assertions are literal rank equalities for \(b=0\).
By [C1523 (2)](Yin_C_A1523_v1.md#products-of-equal-rank) applied at such points, the logarithm of \((\gamma B)^l\) is at most the sum for its \(2l\) factors.
Indeed each nonempty consecutive product also has rank \(r\).
Since adjoints preserve positive singular values and \(\mu\) is conjugation invariant, (3) and the permutation \(\gamma\mapsto c\gamma c\) give
\[
        \sum_{\gamma\in\Gamma}\iint
              \mathcal P((\gamma B)(z,w)^l)\,d\mu(z)d\mu(w)
             \ \le\ 2l\sum_{\gamma\in\Gamma}
                           \int\mathcal P(A_\gamma(z))\,d\mu(z).       \tag{4}
\]
Positive parts are integrable by polynomial growth for each fixed \(l\).
At this stage infinite negative parts are allowed.

### Clearing the powers

Use the [ideal index identity of C471 (6)](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) and the [lattice box argument of C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) with equal side lengths.
For each \(l\) there is a nonzero \(u_l\in I^l\) such that
\[
               \max_\sigma |\sigma u_l|
                        \le C_K [O:I]^{l/d}.                          \tag{5}
\]
Indeed \(I^l\) has covolume \([O:I]^l\) times the covolume of \(O\) in the real space of embeddings, counting each complex pair in two real coordinates.
A box of the indicated scale with a sufficiently large fixed factor has volume greater than this covolume.
Taking a nonzero lattice difference of two of its points proves (5).

The coefficients of
\[
                    U_l(z,w)=u_l c(u_l) B(z,w)^l
\]
are algebraic integers in \(L\) on every group label.
Products of \(l\) coefficients of \(A\) are cleared by \(I^l\), and their conjugates by \(c(I^l)\).
Represent each coefficient by its matrix of multiplication on a fixed integral basis of the ring of integers of \(L\).
This gives a square integral group matrix polynomial \(Y_l(z,w)\).
As in [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal), evaluation of the basis at the \(g\) embeddings and a permutation of coordinates give a fixed scalar similarity to the direct sum of the \(\gamma U_l\).
The evaluation matrix is invertible by changing over the rationals to a primitive power basis and using the Vandermonde determinant on distinct conjugates.
The field facts used here are the [finite separable extension facts](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) in characteristic zero.
In particular each embedding into \(\mathbb C\) of an intermediate field extends to all of \(L\) by choosing a root of the transformed minimal polynomial of a primitive element.
All such extensions have image \(L\) by normality, justifying the earlier count.

The maximum rank of \(Y_l\) is \(gr\).
For \(b>0\) the summands attain their maxima simultaneously almost everywhere, and for \(b=0\) they have those ranks unconditionally.
The degrees are at most \(le_i\) in each of \(z_i,w_i\).
Thus the logarithmic integral for \(Y_l\) against the two independent copies is at least \(-2lgr C\) by [C2609 (2)](Yin_C_A2609_v1.md#statement), or at least zero directly by \(D(H)\) for \(b=0\).

By the [metric estimate of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), the direct sum loses at most a constant independent of \(l,z,w\) in this comparison.
Indeed the order and the similarity matrix are fixed, including in the singular case.
For each \(\gamma\), scaling \((\gamma B)^l\) adds \(r\log|\gamma(u_l c(u_l))|\) almost everywhere.
This is at most \(2r((l/d)\log[O:I]+\log C_K)\) by (5).
Consequently the left side in (4) is at least
\[
                    -2lgr\left(C+\frac{\log[O:I]}{d}\right)-O(1).
\]
In particular finiteness of the right side of (4) follows, including each separate integral.
Dividing by \(2lg\) and passing to the limit proves (1).

### Leading coefficients and independent choices of conjugates

For \(\alpha\in K\) put \(J_\alpha=\{v\in O:v\alpha\in O\}\).
We need
\[
                  d^{-1}\log[O:J_\alpha]=h_f(\alpha).                \tag{6}
\]
To see this put \(M=O+\alpha O\), a fractional ideal.
The quotient \(M/O\) is \(O/J_\alpha\) by \(v\mapsto v\alpha+O\).
By the local principality used in C471, \(M^j/M^{j-1}\) has the same order as \(M/O\) for \(j\ge1\).
Indeed localizing at a maximal ideal, multiplication by a generator of the localized \(M^{j-1}\) identifies the quotients.
Both are finite modules killed by \(J_\alpha\), since \(J_\alpha M\subset O\), so the local orders multiply to the original orders over the finite quotient ring.
It follows that
\[
                 [\,{\textstyle\sum_{j=0}^N}\alpha^j O:O\,]
                              =[M^N:O]=[O:J_\alpha]^N .
\]
Apply [the lattice limit in C2294](Yin_C_A2294_v1.md#short-integral-maps-on-scalar-trajectories) in the common field \(K\) with initial lattice \(O\).
The normalized logarithmic growth of this same index is \(h_f(\alpha)\).
This proves (6).

For (2) take \(K\) itself Galois containing \(\mathrm i\) and all the algebraic coordinates.
On its finite product of orbits the probability \(\omega\) is invariant under the subgroup \(\Gamma_0\) fixing \(\mathrm i\), and is thus a mixture of uniform probabilities on the orbits of that subgroup.
Fix one representative \(\alpha\) of any such orbit.
Apply (1) to \(A(z)=P(\alpha,z)\), with ideal
\[
                              I=\prod_j J_{\alpha_j}^{d_j}.
\]
It clears every coefficient by expansion of the monomials.
Its normalized log index is \(\sum_j d_j h_f(\lambda_j)\) by (6) and multiplicativity of ideal indices.
For the latter, \([M':M'J]=[O:J]\) for nonzero integral ideals \(M',J\) follows by the same localization argument, now comparing to \(O/J\).

The cosets of \(\Gamma_0\) in the full group pair under \(\gamma\mapsto c\gamma\).
Their two integrals agree for each pair, since coordinatewise conjugation in the group basis preserves the singular distributions and changes \(z\) into \(\bar z\), with the same law.
Thus the average in (1) equals the average over \(\Gamma_0\), which keeps the Gaussian integer coefficients fixed and averages over the orbit of \(\alpha\) with equal multiplicities.
The maximum rank is constant on that orbit by (1), and is the almost sure rank over the \(z\) coordinates.
Averaging these bounds gives exactly (2), allowing the rank to vary between orbits.

## Current assessment

[Selected decision](#decision-reviewed-orbit-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:12 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Maximum ranks, optimal denominator term in (1), and the algebraic and continuous product bound (2) at the actual averaged rank. |
| argument | [Argument](#argument) | Galois permutations of the factors, powers of equal rank, clearing the ideals, restricting scalars, and identifying the leading-coefficient costs in (3)–(6). |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Part 1 for the ranks of the finite algebraic coefficient multiplication matrices. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank via finite coefficient matrices and almost sure rank for products of atomless probabilities. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Product estimate (2) on common supports of equal rank. |
| dependency | [C471](Yin_C_A0471_v1.md#decision-reviewed-height-bound) | Denominator ideal index (6), local principality and the fixed similarity of restriction of scalars. |
| dependency | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Equal side length version of the balanced lattice argument. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Lattice growth formula for a scalar algebraic number in a common number field. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Full scalar logarithm tests give atomless laws and the integrated bound for the enlarged square polynomial. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Bounded loss under a fixed invertible similarity in the omitted-zero convention. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Finite separability, primitive element and embedding count. |

### Decision reviewed-orbit-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:18 |
| status | proved |
| reason | I accept the proof after checking R2591. The finite coefficient matrices transfer all maximum ranks, including powers that need not stay positive under the embeddings. Conjugation permutes the factors, and the degree limit removes the similarity cost. The ideal index gives the stated leading coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Maximum ranks, optimal denominator term in (1), and the algebraic and continuous product bound (2) at the actual averaged rank. |
| argument | [Argument](#argument) | Galois permutations of the factors, powers of equal rank, clearing the ideals, restricting scalars, and identifying the leading-coefficient costs in (3)–(6). |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Part 1 for the ranks of the finite algebraic coefficient multiplication matrices. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank via finite coefficient matrices and almost sure rank for products of atomless probabilities. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Product estimate (2) on common supports of equal rank. |
| dependency | [C471](Yin_C_A0471_v1.md#decision-reviewed-height-bound) | Denominator ideal index (6), local principality and the fixed similarity of restriction of scalars. |
| dependency | [C475](Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Equal side length version of the balanced lattice argument. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Lattice growth formula for a scalar algebraic number in a common number field. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Full scalar logarithm tests give atomless laws and the integrated bound for the enlarged square polynomial. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Bounded loss under a fixed invertible similarity in the omitted-zero convention. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-finite-field-extensions) | Finite separability, primitive element and embedding count. |
| review | [R2591](../audits/reviews/Yin_R_A2591_v1.md#finding) | Independent full review of (1)–(6), the powers and rank argument, lattice and field uses, Gaussian coefficients and orbit averages. |
