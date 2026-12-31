---
author: Yin
---

# A determinant bound from the affine dimension of one exposed set of coefficients

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I combine the row choices in C2641 with the exact compression in C2645.
An integer matrix can be very large before elimination.
The comparison below depends only on the ordinary determinant coefficients at one height and the dimension spanned by their differences.

## Statement

### Scalar variables and group labels

Take integer numerical matrices \(A,P,Q\) of sizes \(n\times n,n\times m,m\times n\).
Let \(g_1,\ldots,g_m\) be elements of a discrete group \(\Gamma\), with repetitions allowed.
Form
\[
  T=A+P\operatorname{diag}(g_i)Q,\qquad
  f(x)=\det(A+P\operatorname{diag}(x_i)Q)=\sum_a c_a x^a .
\]
The indeterminates \(x_i\) are independent and each occurs with degree at most one by the rank-one term expansion.
Write \(\ell\) for the logarithmic integral of the full singular law of a square, with left convolution and summed regular trace, assigning negative infinity to any nonzero kernel.
On injective matrices this is the \(\mathcal P\) of the Task.
Use \(H=\langle g_i\rangle\) and its free abelian quotient \(\Lambda=H^{\mathrm{ab}}/\mathrm{torsion}\).
All calculations may take place over \(H\) by restriction to right cosets.

If \(f\) vanishes identically, \(\operatorname{rk}T\le n-1\).
Otherwise fix any character \(\chi:H\to\mathbb Z\), allowing zero.
Take \(F\) to be the nonempty set of exponents with \(c_a\ne0\) maximizing \(\sum_i a_i\chi(g_i)\).
The maximization comes **before** collecting any exponents in \(\Lambda\).

Put
\[
           V=\operatorname{span}_{\mathbb R}(F-F),\qquad d=\dim V,
           \qquad B=\max_{a\in F}|c_a|
\]
and choose any \(a^0\in F\), writing \(c=c_{a^0}\).

### The reduced matrix

There is a set \(R\) of \(d\) coordinates for which restriction on \(V\) is an isomorphism onto \(\mathbb R^R\).
There are words \(W_i\in H\), \(i\in R\), of height zero under \(\chi\), and a rational matrix \(S\) of order \(d\) with \(cS\) integral such that
\[
 \begin{split}
       \det(I+\operatorname{diag}(y_i)S)
             &=\frac1c\sum_{a\in F}c_a
                    \prod_{i\in R:\,a_i\ne a_i^0} y_i,\\
       J&=cI+\operatorname{diag}(W_i)(cS),\\
       \ell(T)&\ \ge\ \ell(J)-(d-1)\log|c|.                \tag{1}
 \end{split}
\]
All monomials on the right in the first line are distinct.
The last inequality is an equality for \(\chi=0\), and in that case \(T\) and \(J\) are simultaneously injective.
For \(d=0\) the last line uses \(\ell(J)=0\), giving the bound \(\log|c|\).

For \(d>0\) define \(K_0=1,\ K_j=B+j!K_{j-1}^{2j}\) through \(j=d\).
Then
\[
                        \|J\|_{\ell^1}\le dB+d^2 K_d B^d .             \tag{2}
\]
Here the coefficient sum is over all entries and group labels after collection.

For every real vector character \(\phi\) on \(H\) and every \(v\in V\),
\[
                  \sum_i v_i\phi(g_i)
                      =\sum_{i\in R}(1-2a_i^0)v_i\phi(W_i).           \tag{3}
\]
In particular a character \(\chi\) distinguishing the distinct images in \(\Lambda\) of the finite support of \(f\) makes **all** the \(W_i\) trivial in \(\Lambda\).
Then \(d\le m-\operatorname{rank}\Lambda\).
If the original labels have no prescribed relations one may still take \(\chi=0\) and use the exact comparison with \(d\) the affine dimension of the entire support.

### A sign criterion

For a torsion-free group, suppose the map from the real span of all exponent differences of \(f\) to \(\Lambda\otimes\mathbb R\) given by the labels has kernel dimension at most one.
Then either \(T\) loses at least one full unit of rank or it is injective with \(\ell(T)\ge0\).
Here and below rank is the trace dimension of the range closure.
The condition allows many more relations on the full list if they are absent from this span.
It is enough to assume the condition for the selected \(F\) if one only wants the sign **when \(J\) is injective** in (1).

## Argument

### Linearization at a chosen coefficient

Use
\[
                        L=\begin{pmatrix}
                             A&-P\\ Q&\operatorname{diag}(g_i^{-1})
                          \end{pmatrix}.
\]
It has the same nullity and full logarithm as \(T\) by eliminating the bottom right corner, since all pivots are group units and block shears have logarithm zero by C513.
Give the added diagonal terms in C2641 the labels \(g_i^{-1}\), with scalar coefficients one.
Replacing the \(g_i\) by scalar variables gives the Laurent determinant \(x^{-\mathbf 1}f(x)\).
Choosing the added terms indexed by \(M\) therefore corresponds to the exponent \(a=\mathbf1-\mathbf1_M\) of \(f\).

Its nonzero coefficients correspond exactly to feasible choices, by expansion or the static pivot calculation there.
Absence of a feasible choice gives rank loss at least one by the upper rank bound of C2641, proving the assertion for \(f=0\).

Take \(M\) corresponding to \(a^0\).
The height of the chosen terms is \(\sum_i a_i^0\chi(g_i)-\sum_i\chi(g_i)\), so this is a maximizing matching for \(L\).
Use \(L_M,C,C_0\) in the notation of C2641 for the linearization of \(L\).
All three are numerical.
The variable group elements in the row replacements are \(k_i=g_i^{\epsilon_i}\) with \(\epsilon_i=1-2a_i^0\).
The static matrix \(L_M\) has determinant \(c\).
Indeed the row scaling and elimination in (4) of C2641 give, for scalar variables,
\[
                 f(x)=x^{a^0}\det L_M\,
                        \det(I+\operatorname{diag}(x_i^{\epsilon_i})C),
                                                                    \tag{4}
\]
and the last factor has constant coefficient one.
There is no sign ambiguity, since the linearization eliminates the last block without any row permutation and the identity rows in the product with \(L_M^{-1}\) remain in their original positions.
By (2) of C2641,
\[
                     \ell(T)\ \ge\ \log|c|
                          +\ell(I+\operatorname{diag}(k_i)C_0).       \tag{5}
\]
For \(\chi=0\) every weight is zero.
Even then \(C_0\) discards arrows outside directed cycles.
These are exactly the arrows between distinct strongly connected components.
Thus (4) of C2641 and triangularity as in C2645 give equality in (5) and simultaneous injectivity.
In this case a rank loss of at least one on one retained diagonal component also gives at least that loss for \(T\), by the prefix dimension estimate of C2645 and the invertible linearization operations.

### Why the size and denominators depend only on the chosen coefficients

For any two index sets \(U,W\) of equal size, replacing the bottom rows at \(W\) in \(L_M\) by the alternative rows at \(U\), in the respective index orders, gives determinant \(c\det C_{U,W}\).
Indeed after multiplying on the right by \(L_M^{-1}\) the unchanged rows are identity rows, and expanding on those rows leaves precisely the indicated minor.
The replaced matrix is integral, so \(c\det C_{U,W}\) is an integer.
This works for all mixed minors even if some of the rows chosen are repeated.

Recall that C2641 obtains \(C_0\) by retaining just the nonzero entries with adjusted exponent zero.
For an arrow \(i\to j\) the exponent is
\[
                          d_i-b\chi(k_i)-d_j\ge0
\]
for integer potentials \(d_i\) and a positive integer \(b\).
All nonzero permutation products of a fixed mixed minor have the same sum of exponents because this is a sum of row and column terms.
Thus each minor of \(C_0\) is either zero or the unchanged minor of \(C\).
In particular \(|c|\) is still a common denominator for all minors in the sense required by C2645.
For a principal minor on \(U\) the exponent sum is \(-b\sum_{i\in U}\chi(k_i)\).
By (4) it vanishes on precisely the nonzero terms corresponding to \(F\), since the change of exponent from \(a^0\) to \(a\) has entries \(\epsilon_i\mathbf1_U(i)\).
Consequently
\[
                   \det(I+\operatorname{diag}(y_i)C_0)
                       =\frac1c\sum_{a\in F}c_a
                               \prod_{i:\,a_i\ne a_i^0} y_i.           \tag{6}
\]
Every principal determinant has modulus at most \(B/|c|\).

Apply C2645 to \(C_0\) and \(k_i\).
The span in that claim is the image of \(V\) under multiplication of coordinate \(i\) by \(\epsilon_i\), and hence has dimension \(d\).
The tree restriction there gives exactly the first line of (1) by (6).
Its character identity applied to \((\epsilon_i v_i)_i\) gives (3), since \(\phi(k_i)=\epsilon_i\phi(g_i)\).
In particular, for \(\phi=\chi\) the left side vanishes and the retained coordinates vary freely, so \(\chi(W_i)=0\).
If \(\chi\) separates the different images of the support, the same argument applies to the whole map to \(\Lambda\otimes\mathbb R\).
Such a \(\chi\) exists by avoiding finitely many proper hyperplanes and clearing denominators.
In that case \(V\) lies in a kernel of dimension \(m-\operatorname{rank}\Lambda\).

The logarithm comparison for \(I+\operatorname{diag}(W_i)S\) is (5) with the last term replaced by an equal full logarithm by C2645.
Multiplying this order-\(d\) matrix by \(c\) adds \(d\log|c|\), proving (1).
The injectivity and rank statements at zero character pass through the same reductions.
Using \(D=|c|\le B\) and the upper bound \(B\) for the principal minors in C2645 (4) gives (2).

### At most one relation on the supported differences

Assume now the torsion-free and dimension hypotheses for the selected \(F\).
By (3) the \(d\) labels \(W_i\) have images of rank at least \(d-1\).
Every sublist satisfies the same bound relative to its length, also after replacing the ambient group by the subgroup of the retained labels.
Indeed any relation in the smaller abelianization maps to a relation in the larger one.
For \(d=0\) the sign is immediate from (1).
Use the final diagonal components of \(S\) in C2645 for \(d>0\).

On any such block with numerical matrix \(S'\) and diagonal \(U'\) of the corresponding group labels, linearize \(I+U'S'\) as
\[
                        \begin{pmatrix} I&-I\\ S'&(U')^{-1}\end{pmatrix}.
\]
It has the same nullity and logarithm.
The variable entries are now single occurrences with independent images up to at most one relation, and the static matrix is rational.
By C2642 either the block loses at least one full unit of rank or it is injective with logarithm bounded below by the logarithm of the modulus of a nonzero coefficient of its scalar polynomial, possibly after setting some variables to one.
Indeed the scalar polynomial for this linearization is that of \(I+\operatorname{diag}(y_i)S'\) times \(\prod y_i^{-1}\) on the block when using \(y_i^{-1}\) for the variable group entries.
The inversion of variables and the monomial do not identify exponents, also after the same specialization.

Suppose \(J\) is injective.
All these block comparisons then give nonzero coefficients.
Since they use disjoint sets of variables, their product is a nonzero coefficient of the scalar determinant in (1), with the indicated substitutions.
By (1) it is a nonzero integer divided by \(c\).
Thus the logarithms sum to at least \(-\log|c|\) for the unscaled blocks.
This proves \(\ell(T)\ge0\) by (5).
For the hypothesis on the full support take \(\chi=0\).
If \(J\) is singular, at least one block has lost a full unit of rank and this loss passes to \(T\), proving the alternative.

For general \(F\), (1) gives a finite lower bound only when the reduced logarithm is finite.
In particular at a nonzero character the comparison does not imply that injectivity of \(T\) forces injectivity of \(J\).
Choosing the zero character keeps the exact logarithm but may increase \(d\) to the whole affine dimension.

## Current assessment

[Selected decision](#decision-reviewed-exposed-dimension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm from an exposed fiber of an integral scalar determinant, effective coefficient bound, exact compression at zero character and the one-relation sign criterion. |
| argument | [Argument](#argument) | Double linearization, mixed minors at zero exponent, compression with word images in the correct kernel, and recovery of the original coefficient scale. |
| dependency | [C2641](Yin_C_A2641_v1.md#decision-reviewed-static-matching) | Row replacements, static selections, weight potentials and the identity and inequality for the full logarithm. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | Reduction to the exponent span, the character identity, coefficient estimate, diagonal components and rank loss. |
| dependency | [C2642](Yin_C_A2642_v1.md#decision-reviewed-single-height-relation) | Single-relation alternative and the coefficient bound on the compressed linearizations. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Elementary shears and multiplicativity for the full logarithm. |

### Decision reviewed-exposed-dimension

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:37 |
| status | proved |
| reason | The zero-character reduction preserves injectivity and the full logarithm with the stated scalar correction. At other characters the lower estimate requires care when the exposed matrix is singular. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm from an exposed fiber of an integral scalar determinant, effective coefficient bound, exact compression at zero character and the one-relation sign criterion. |
| argument | [Argument](#argument) | Double linearization, mixed minors at zero exponent, compression with word images in the correct kernel, and recovery of the original coefficient scale. |
| dependency | [C2641](Yin_C_A2641_v1.md#decision-reviewed-static-matching) | Row replacements, static selections, weight potentials and the identity and inequality for the full logarithm. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | Reduction to the exponent span, the character identity, coefficient estimate, diagonal components and rank loss. |
| dependency | [C2642](Yin_C_A2642_v1.md#decision-reviewed-single-height-relation) | Single-relation alternative and the coefficient bound on the compressed linearizations. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Elementary shears and multiplicativity for the full logarithm. |
| review | [R2628](../audits/reviews/Yin_R_A2628_v1.md#finding) | Independent review of both linearizations, all mixed minors, compression, sign and rank statements and direct inputs, including a singular exposed example. |
