---
author: Yin
---

# Extremal logarithmic loss for character submatrices of abelian prime power groups

On 15 December 2026 UTC I investigated the trace cost of using a single rational expression for all the diagonal labels in [C616](Yin_C_A0616_v1.md#selecting-one-summand-in-each-column).
The [prime interval calculation in C672](Yin_C_A0672_v1.md#statement) suggests comparing two choices of coordinates in the same representation.
The cyclic elementary divisors are those of [Künzer and Weber, Proposition 3.15](../literature/pdf/KW01--author.pdf#page=21).
The purpose here is to optimize the real logarithm with zero omitted, including arbitrary singular submatrices, and transfer the result to [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For binary coordinates a fixed positive fraction of the singular values can be made exponentially small in the square root of the number of coordinates.
This also gives a test for projections specified only up to a fixed relative rank error.

## Statement

Let \(p\) be prime and \(m_1,\ldots,m_d\ge1\) integers, \(d\ge1\).
Put
\[
 q_i=p^{m_i},\quad q=\max_i q_i,\quad b=\sum_i m_i,\quad
 V=\prod_i\mathbb Z/q_i,\quad D=|V|=p^b,\quad B=\sum_i m_i^2 .
\]
Use representatives \(0,\ldots,q_i-1\) in each component and write \(\varphi(p^a)=p^{a-1}(p-1)\) for \(a\ge1\).
For \(t\in(\mathbb Z/q)^\times\) take the unitary Fourier matrix
\[
                 H_t(x,y)=D^{-1/2}
                  \exp\left(2\pi\mathrm i t\sum_i x_i y_i/q_i\right)
                    \quad (x,y\in V).
\]
For \(x\in V\) use the weights
\[
 w(x)=\sum_i w_{m_i}(x_i),\qquad
 w_m(a)=\frac{1}{\varphi(p^m)}\sum_{j=1}^a p^{v_p(j)}.
\]
Let \(w_1^*\le\cdots\le w_D^*\) list these weights with multiplicities.
For a matrix \(T\), let \(L(T)\) be the sum of \(\max(0,-\log s)\) on **positive** singular values, with multiplicities.
In the left regular representation of a discrete group use the integral with respect to the group trace summed on matrix diagonals.
Use the same trace for rank.

1. For arbitrary row and column sets \(I,J\subseteq V\), the rank \(k\) of \(H_t[I,J]\) is independent of \(t\), and
   \[
        \mathbb E_t L(H_t[I,J])
               \le \left(kb/2-\sum_{h=1}^k w_h^*\right)\log p.        \tag{1}
   \]
   The expectation is uniform on the units.
   For every \(k\), equality holds on the square submatrix with \(I=J\) given by the \(k\) smallest weights, breaking ties arbitrarily.
   Consequently the largest possible left side divided by \(D\) is
   \[
               M(V)=\tfrac12\mathbb E_x|w(x)-b/2|\log p,\qquad
          \frac{\sqrt B}{16}\log p\le M(V)\le
                      \frac{\sqrt B}{4}\log p,                        \tag{2}
   \]
   where \(x\) is uniform on \(V\).
   One optimal choice is \(S=\{x:w(x)<b/2\}\).
2. In the binary case \(p=2,\ m_i=1\) for all \(i\), this \(S\) is the set of bit strings of weight strictly below \(d/2\).
   The matrix \(H_1[S,S]\) has more than \(D/4096\) positive singular values at most \(\exp(-\sqrt d/32)\).
3. Let \(K\) be the finite group with central \(z\) of order \(q\), commuting \(Z_i\) of orders \(q_i\), and commuting \(X_i\) of orders \(q_i\) acting by
   \[
                  X_i Z_j X_i^{-1}=z^{-\mathbf1_{i=j}q/q_i} Z_j .
   \]
   This denotes the semidirect product with base the direct product on \(z,Z_i\).
   Let \(e\) project to the primitive characters of \(z\).
   For \(x\in V\) let \(e_x\) project within \(e\) to \(Z_i=z^{x_i q/q_i}\) for all \(i\).
   These projections are in the algebra of the abelian base.
   Write \(Q=\sum_{x\in S}e_x\).

   Let \(L_0\) be any discrete group and \(E\in M_n(\mathcal N(L_0))\) any projection, with \(\delta=\operatorname{tr} E\).
   In any group containing \(K\times L_0\), use \(Q E\) for the corresponding projection on \(n\) coordinates.
   After adding one group label \(u\) by an HNN extension we have
   \[
                        L(Q E\,u Q E\,u^{-1})
                        =\delta(1-1/p)M(V).                         \tag{3}
   \]
   The label acts on all coordinates.
   In particular in the binary case, if \(F\) is any projection in this matrix algebra over the original overgroup with
   \[
                           \operatorname{rk}(F-Q E)\le\delta/65536 ,
   \]
   then
   \[
                         L(F u F u^{-1})\ge
                                   \delta\sqrt d/524288.             \tag{4}
   \]
   This last assertion only needs the original overgroup to contain the product of the abelian base with \(L_0\).
   One may adjoin \(K\times L_0\) by amalgamation first.

   A further application uses an overgroup containing
   \(K\times L_0\times F(c_x:x\in V)\), with the last factor free on the indicated letters.
   If a fixed rational regular expression gives the matrix
   \[
                          C=\sum_{x\in V}e_x c_x E,                  \tag{5}
   \]
   then a fixed such expression in an extension gives \(Q E\).
   Thus if every integral group-ring matrix over every discrete group is of determinant class, every fixed expression realizing (5) satisfies
   \[
                              \delta\sqrt B\log p=O(1).              \tag{6}
   \]
   The constant depends only on the expression.
   In the binary case a fixed expression for \(F\) as in (4) forces \(\delta\sqrt d=O(1)\) under the same hypothesis.
   An unbounded sequence in either test gives a fixed square integral word matrix with omitted-zero logarithms unbounded below, and a single injective positive integral Gram matrix with logarithm \(-\infty\) over a finitely generated group.
   The rational regular expressions here use group labels, rational scalars, addition, multiplication, adjoints and relative inverses in the affiliated algebra, with fixed sizes and syntax.
   No sequence violating either bound has been constructed.

## Argument

### Divisibility and the principal submatrices

Use a primitive \(q\)-th root \(\zeta\) and its powers \(\zeta_i=\zeta^{q/q_i}\).
The unnormalized Fourier matrix at \(t=1\), taking \(\zeta=\exp(2\pi\mathrm i/q)\) over the complex numbers, has entries \(\prod_i\zeta_i^{x_i y_i}\).
All choices of \(t\) are the conjugates in the same cyclotomic field, so the ranks agree by the minor criterion.
Use the [cyclotomic valuation of C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) on the field generated by a primitive \(q\)-th root over \(\mathbb Q_p\), normalized by \(v(p)=1\).
In particular it is invariant under the unit substitutions on \(\zeta\), and
\[
                     v(1-\zeta_i^j)=p^{v_p(j)}/\varphi(q_i)
                            \qquad(0<j<q_i).
\]
Indeed the order of the root on the left is \(q_i/p^{v_p(j)}\).
Its cyclotomic polynomial at one is \(p\) and all the conjugates of the difference have the same valuation.
The same reasoning shows that the mean of the complex logarithms of the absolute values of these differences over \(t\) is the displayed valuation times \(\log p\).

View the matrix as evaluation of monomials at tuples of roots.
Replace its column \(y\) by the evaluations of
\[
                 \prod_i \prod_{a=0}^{y_i-1}(T_i-\zeta_i^a).
\]
This change and its inverse are triangular integral matrices over \(\mathbb Z[\zeta]\) with diagonal one, ordering the tuples by any linear extension of coordinatewise comparison.
An entry of the new column vanishes unless \(x_i\ge y_i\) for every \(i\).
Otherwise it has valuation at least \(w(y)\), with equality for \(x=y\).
In coordinate \(i\) its valuation is the sum of the values for differences indexed by the \(y_i\) consecutive integers ending at \(x_i\).
Such an interval contains at least \(\lfloor y_i/p^s\rfloor\) multiples of \(p^s\) for every \(s\ge1\).
Use \(p^{v_p(j)}=1+\sum_{s=1}^{v_p(j)}(p^s-p^{s-1})\) and compare to \(1,\ldots,y_i\).

It follows that each minor of order \(k\) has valuation at least \(\sum_{h\le k}w_h^*\), also before the column change by expansion with its integral inverse.
In the cyclic case these are precisely the partial sums of the valuations in [Künzer and Weber, Proposition 3.15](../literature/pdf/KW01--author.pdf#page=21), divided by \(\varphi(p^m)\) to change their uniformizer convention.
For example for \(a=\sum_{h=0}^{m-1}a_h p^h\) the interval count gives
\[
              w_m(a)=\sum_{h=0}^{m-1}
                   a_h p^{h-m}\big(h+p/(p-1)\big).                   \tag{7}
\]
Indeed the count before dividing by \(\varphi(p^m)\) is
\(a+\sum_{s=1}^{m-1}(p^s-p^{s-1})\lfloor a/p^s\rfloor\).
This gives (7) by collecting each digit.

Take a nonzero minor of order \(k\) inside the specified rows and columns of the unnormalized matrix.
The product of its conjugates is a nonzero rational integer.
Its \(p\)-valuation is at least \(\varphi(q)\sum_{h\le k}w_h^*\), so the average logarithm of its absolute values is at least \((\sum_{h\le k}w_h^*)\log p\).
After normalization, the absolute value of each conjugate minor divided by \(D^{k/2}\) is bounded above by the product of the \(k\) positive singular values of the corresponding submatrix of \(H_t\).
This follows by taking the norm of the \(k\)-th exterior power.
All singular values are at most one by compression of a unitary.
This proves (1), with the empty minor convention if \(k=0\).

The \(k\) smallest weights form a set closed under decreasing each coordinate, since every strict coordinatewise decrease lowers the weight.
Thus the same column change applies inside that principal submatrix.
The transformed submatrix is triangular with nonzero diagonal, whose factors, up to roots of unity, are just the differences used above.
Their complex means give equality in (1).

### Size of the loss

Equation (7) writes the weight of a uniform coordinate as a positive linear combination of independent uniform digits.
The largest value is \(m\), since for each \(0\le h<m\) there are \(\varphi(p^{m-h})\) integers \(1\le j<p^m\) with \(v_p(j)=h\).
Reflecting every digit about its mean gives symmetry about \(m/2\).
Consequently the largest right side in (1) is obtained by adding terms with \(w(x)<b/2\), and its value is \(D M(V)\) in (2).

The variance of each coordinate weight is at most \(m^2/4\).
The highest digit alone has variance contribution
\[
           \frac{(m+1/(p-1))^2}{p^2}\frac{p^2-1}{12}\ge m^2/16 .
\]
Thus for \(X=w(x)-b/2\), the variance \(\sigma^2\) is between \(B/16\) and \(B/4\).
The fourth moment of each centered coordinate weight is at most \(m^2/4\) times its variance, hence at most four times the square of that variance.
Expanding the fourth moment of the independent centered sum gives
\(\mathbb E X^4\le4\sigma^4\), since each cross product of two variances has coefficient six.
Hölder's inequality on \(|X|^{2/3}|X|^{4/3}\) gives
\[
       \tfrac12\sigma\le \sigma^3/(\mathbb E X^4)^{1/2}
                                    \le\mathbb E|X|\le\sigma.
\]
This proves (2).

### A positive fraction of small singular values

In the binary case \(X\) is the sum of \(d\) independent uniform signs divided by two, so \(\sigma^2=d/4\) and \(\mathbb E X^4\le3\sigma^4\) by the same expansion.
For \(H=H_1[S,S]\),
\[
                     L(H)\ge D\,\frac{\log 2}{4\sqrt3}\sqrt d
                                  > D\sqrt d/16 .                    \tag{8}
\]
To see that a few exceptional singular values cannot account for this, identify bit strings with subsets and put \(Z_{xy}=\mathbf1_{y\subseteq x}\) on \(S\).
Expanding \((-1)^{|x\cap y|}\) by subsets gives
\[
 H=2^{-d/2} Z\operatorname{diag}\big((-2)^{|x|}\big)Z^{\mathsf T},
 \qquad
 H^{-1}=Z^{-\mathsf T}\operatorname{diag}
                   \big(2^{d/2}(-2)^{-|x|}\big)Z^{-1}.
\]
All needed subsets lie in \(S\).
By the binomial identity, \(Z^{-1}\) has entries
\((-1)^{|x|-|y|}\mathbf1_{y\subseteq x}\).
It is therefore a compression of
\(\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)^{\otimes d}\)
on all \(D\) indices.
The singular values of the matrix in parentheses are \(\lambda=(1+\sqrt5)/2\) and \(\lambda^{-1}\).
By tensoring singular value decompositions, the sum of squared singular logarithms of the tensor power is \(D d(\log\lambda)^2\).
For the middle diagonal factor extended to all \(D\) indices this sum is \(D d(\log 2)^2/4\).

For any \(h\) between one and \(|S|\), take norms on the \(h\)-th exterior power of the displayed formula for \(H^{-1}\).
The norm is the product of the \(h\) largest singular values, and compression by coordinate isometries cannot increase it.
Cauchy–Schwarz on the corresponding \(h\) logarithms of each uncompressed factor now bounds the sum of the \(h\) largest singular logarithms of \(H^{-1}\) by
\[
                   (2\log\lambda+\tfrac12\log 2)\sqrt{h Dd}
                                  <2\sqrt{h Dd}.                     \tag{9}
\]
All the logarithms for \(H^{-1}\) are nonnegative.
If at most \(D/4096\) of them were at least \(\sqrt d/32\), their sum on that part would be at most \(D\sqrt d/32\) by (9), also in the empty case.
The others would contribute at most \(D\sqrt d/32\).
This contradicts (8).

### Realization on two choices of coordinates

The simultaneous character eigenspaces of the base of \(K\) have projections of trace \(1/(qD)\).
For a fixed primitive character \(z=\exp(2\pi\mathrm i t/q)\), the \(e_x\) split its projection into \(D\) of these spaces.
Conjugation by \(\prod_i X_i^{a_i}\) translates their labels by \(a\).
In this summand the shifts and the projection at zero supply all matrix units, by applying a shift and an inverse shift on the two sides of that projection, just as in [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations).
The shifts have no additional phases because they form the indicated abelian subgroup.
The matrix units span the summand since they contain the restrictions of all group generators in their linear span.
Its normalized trace is the ordinary matrix trace divided by \(D\).

Use the automorphism of \(K\) fixing \(z\), sending \(Z_i\) to \(X_i\) and \(X_i\) to \(Z_i^{-1}\).
The defining conjugation relation follows on the images from \(Z_i^{-1}X_i Z_i=z^{-q/q_i}X_i\), and the images generate.
Adjoin a stable letter \(u\) implementing this automorphism and fixing \(L_0\) on the indicated product subgroup.
The [HNN normal form](Yin_C_A0377_v3.md#normal-form-source) embeds the original overgroup.
When only the abelian base is given, first use the [amalgam normal form](../literature/pdf/Rob96.pdf#page=203) to adjoin \(K\times L_0\) along the product of that base with \(L_0\).
Right cosets preserve the regular distributions of all old group operators in each inclusion.

On the primitive summand at \(t\), the projection \(Q\) selects the coordinates \(S\).
The transformed projection selects the joint eigenspaces of the shifts with the corresponding eigenvalues.
Their orthonormal eigenvectors are the columns of \(H_{-t}\) on \(S\), since a shift acts on a function by subtracting its displacement from the argument.
Thus the positive singular values of the product of projections are those of \(H_{-t}[S,S]\).
Indeed the product factors as the coordinate inclusion, the indicated submatrix and the adjoint of the Fourier column inclusion.
The extra projection \(E\) multiplies the singular measure off zero by its trace, by the product trace of \(K\times L_0\).
The nonprimitive summands contribute nothing, and the primitive ones have total mass \(1-1/p\).
This proves (3).

For two bounded matrices \(A,A'\) of the same size, with rank of the difference at most \(r\), the positive singular counts below or at \(s>0\) differ by at most \(2r\).
Indeed the traces of the spectral spaces of \(|A|,|A'|\) on \([0,s]\) differ by at most \(r\), by intersecting with the kernel of the difference and using the variational characterization, then reversing the roles.
For this characterization any subspace with norm bound \(s\) on its vectors has zero intersection with the spectral space on \((s,\infty)\), hence has trace at most that of the spectral space on \([0,s]\).
The same reasoning applies at zero.
Subtract these two count comparisons.

In (4) the products for \(Q E\) and \(F\) have difference of rank at most \(2\delta/65536\), by expanding one change at a time.
If \(\delta>0\), part 2 and the factor \(\delta/2\) give more than \(\delta/8192\) positive singular mass at or below \(\exp(-\sqrt d/32)\) for the first product.
At least \(\delta/16384\) remains for the second.
Integrating the loss gives (4), also trivial at \(\delta=0\).

### Reading a subset from the diagonal labels

For (5) adjoin another stable letter \(v\) fixing \(K\times L_0\) and sending
\[
                          c_x\longmapsto z^{\mathbf1_{x\in S}}c_x
\]
on the product subgroup, as in the [free label construction of C616](Yin_C_A0616_v1.md#selecting-one-summand-in-each-column).
The new labels commute with the first two factors, and using the negative exponents gives the inverse on the subgroup.
This again embeds the old group by the HNN normal form.
We have
\[
                    C^*C-C^*v C v^{-1}=(1-z)Q E .
\]
The right support projection of this element is \(Q E\) since \(1-z\) has zero kernel on \(e\).
The support is the product of the relative inverse with the element, in that order.
Neither \(E\) nor the individual character projections nor the list of labels has to be supplied separately in the formula.
The label \(u\) can be adjoined after this step.
The two conjugations and the extraction of the support have fixed syntax for all data.

Now if \(\delta\sqrt B\log p\) is unbounded, (2)–(3) give a fixed expression with unbounded \(L\) since \(1-1/p\ge1/2\).
The same conclusion follows from (4) in the binary test when \(\delta\sqrt d\) is unbounded.
The [integral graph of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) bounds \(L\) above by the negative logarithmic integral of a single fixed integral word matrix, padded by zeros if needed.
The positive logarithmic integral of this matrix is uniformly bounded by its size and sum of absolute coefficients.
As in [the final step of C672](Yin_C_A0672_v1.md#the-fixed-word-matrix-and-an-individual-divergence), use [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) and [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) to obtain the individual injective witness.
This proves all the implications.

For \(V=C_p\), formula (1) on an interval of length \(k\) and the mass factor in (3) recover \(k(p-k)\log p/(2p^2)\) when \(\delta=1\).
For \(V=C_{2^d}\) the optimal loss in (2) has order \(d\).
For \(V=C_2^d\), of the same order, it has order \(\sqrt d\), and (9) makes the binary comparison stable under a fixed small error in rank.
The formula for one cyclic factor in (7) is included to explain the dependence on the group structure.
The argument uses torsion at the realization step and gives no torsion-free construction.

## Current assessment

[Selected decision](#decision-reviewed-character-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:20 |
| status | open |
| reason | The cyclic valuations give an upper estimate for the mean loss. The proposed simultaneous attainment, stability in the binary case and the applications to fixed expressions need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ranks and row and column sets, optimal averaged loss, the binary count, the two group realizations, the relative rank error and the conditional determinant conclusions. |
| argument | [Argument](#argument) | Column changes and conjugate products, digit moments, inverse singular logarithms, finite coordinates, stability, free label selection and integral transfer. |
| dependency | [C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Valuation and ramification for the primitive roots. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Normal form and embedding at each HNN extension. |
| dependency | [Robinson](../literature/pdf/Rob96.pdf#page=203) | Normal form over a common subgroup. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral system for the fixed regular expression with the required comparison of the negative logarithmic integral. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Passing from the unbounded template to one divergent matrix. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unrestricted case and conversion to an injective Gram matrix. |
| support | [Künzer and Weber](../literature/pdf/KW01--author.pdf#page=21) | Proposition 3.15 for the cyclic elementary divisors in uniformizer units. |
| support | [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | Binary matrix units and coordinate trace. |
| support | [C616](Yin_C_A0616_v1.md#selecting-one-summand-in-each-column) | Free labels and the sign choice by an automorphism. |
| support | [C672](Yin_C_A0672_v1.md#statement) | Previous calculation for the prime interval and the unbounded template argument. |

### Decision reviewed-character-loss

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:35 |
| status | proved |
| reason | Independent review validates the sharp mean for each rank, the bounds over every abelian group of prime power order and the binary stability estimate. I accept the conditional consequences for fixed expressions. They do not assert the existence of expressions violating (6) or its binary counterpart. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All ranks and row and column sets, optimal averaged loss, the binary count, the two group realizations, the relative rank error and the conditional determinant conclusions. |
| argument | [Argument](#argument) | Column changes and conjugate products, digit moments, inverse singular logarithms, finite coordinates, stability, free label selection and integral transfer. |
| dependency | [C595](Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Valuation and ramification for the primitive roots. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | Normal form and embedding at each HNN extension. |
| dependency | [Robinson](../literature/pdf/Rob96.pdf#page=203) | Normal form over a common subgroup. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral system for the fixed regular expression with the required comparison of the negative logarithmic integral. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Passing from the unbounded template to one divergent matrix. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unrestricted case and conversion to an injective Gram matrix. |
| support | [Künzer and Weber](../literature/pdf/KW01--author.pdf#page=21) | Proposition 3.15 for the cyclic elementary divisors in uniformizer units. |
| support | [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | Binary matrix units and coordinate trace. |
| support | [C616](Yin_C_A0616_v1.md#selecting-one-summand-in-each-column) | Free labels and the sign choice by an automorphism. |
| support | [C672](Yin_C_A0672_v1.md#statement) | Previous calculation for the prime interval and the unbounded template argument. |
| review | [R633](../audits/reviews/Yin_R_A0633_v1.md#finding) | All mathematical assertions and sources, including the cyclic valuations, nonzero singular count and the fixed expression transfer. |
| support | [Ershov and Jaikin-Zapirain](../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) | Section 4.1 for the prime diagonal and shift representation at a nontrivial central character. |
| support | [Lück](../literature/pdf/Luc02--book-manuscript.pdf#page=86) | Definition 2.1, Lemmas 2.2(2) and 2.3 on the variational characterization at nonnegative thresholds. |
