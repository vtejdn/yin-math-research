---
author: Yin
---

# Laurent series, terminal coefficients and the greatest scalar extension

For polynomial entries [Jiang and Li, Lemma 9.3](../audits/literature/JL21/readme.md#comparison-for-field-extensions) allow quotients by arbitrary monic polynomials of growing degree.
The use of truncated multiplication for formal series in a regular rank ultraproduct occurs in [Jaikin-Zapirain and López-Álvarez, §3](../audits/literature/JZLA20/Yin_U001.md#natural-extensions).
Here arbitrary series have increasing normalized ranks for every abstract Sylvester rank.
On extending the scalar field to the **entire** Laurent series field, the result is the greatest extension.

## Statement

Let \(R\) be a unital algebra over any field \(k\), with a normalized Sylvester matrix rank \(r\).
Use one central variable \(t\), and set \(L=k((t))\).
For a matrix \(X=\sum_{i\ge0}X_i t^i\) of size \(m\)-by-\(b\) over \(R[[t]]\), put
\[
           T_n(X)=(X_{i-j})_{0\le i,j<n},\qquad
           a_n=r(T_n(X)),\quad a_0=0,\qquad d_n=a_n-a_{n-1},
\]
with zero coefficients at negative indices.

1. Both \(d_n\) and \(a_n/n\) increase weakly to the same limit \(v(X)\), bounded by \(\min(m,b)\).
   The function \(v\) is a normalized Sylvester rank on \(R[[t]]\), with \(v(X)\ge r(X_0)\), and extends uniquely to \(R((t))\) by clearing powers of \(t\).
   Each substitution of \(t\) by a scalar series of order one preserves \(v\).
2. On the subring \(R\otimes_k L\subseteq R((t))\) this rank is the [natural scalar extension of Jiang and Li](../audits/literature/JL21/Yin_U002.md#jl21-u002).
   It is greatest among all normalized ranks on that subring extending \(r\).
3. If all \(r\)-values belong to \(D^{-1}\mathbb Z\) with \(D\) a positive integer, then for every individual \(X\) the sequence \(d_n\) stabilizes and
   \[
                       a_n=n v(X)-c_X\quad(n\text{ large})
   \]
   for some \(c_X\in D^{-1}\mathbb Z_{\ge0}\).
   In particular the entire formal Laurent rank has the same additive rank group as \(r\).

The tensor subring consists of series with coefficients in a finite-dimensional \(k\)-subspace of \(R\), with such a subspace chosen separately for each series.
Greatestness is asserted there only.

## Argument

### The terminal output

On every left \(R\)-module use the image of \(T_n(X)\), viewed as the first \(n\) output coefficients on an arbitrary input of length \(n\).
Projection onto the first \(n-1\) entries gives the image of \(T_{n-1}(X)\) since those entries do not depend on the last input.
The kernel of this projection identifies with the possible final coefficient after requiring all earlier outputs zero.
This is a finite projected system of equations.
By [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) it has dimension \(d_n\).
This is the terminal coefficient calculation of [C427](Yin_C_A0427_v1.md#two-finite-matrices-at-each-order) for one variable, now on arbitrary modules.
Delaying every input by one position preserves that coefficient in the next terminal position, so \(d_n\le d_{n+1}\) by inclusion.
These dimensions are bounded by \(m\) and the averages by \(\min(m,b)\).
Thus the averages increase to the common limit and it has the stated bound.

The truncated multiplication map \(R[[t]]\to M_n(R)\) is a unital homomorphism, with \(T_n\) its matrix version after permutations.
Thus \(a_n/n\) gives a normalized rank for each \(n\), and the limit gives a rank.
The first term is \(r(X_0)\).
The shift has \(a_n=n-1\), so \(t\) has full rank.
The [full denominator argument of C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) extends the rank uniquely by clearing powers of this central element.
An order one substitution makes an invertible triangular change of scalar basis in every truncation, conjugating the multiplication operators.
It thus preserves the rank, also on Laurent series since the substituted \(t\) is a unit there.

A finite \(k\)-linearly independent list in \(R\) stays independent over \(L\) inside \(R((t))\) by comparing coefficients of each power.
This proves the claimed tensor identification.
Finally the discrete hypothesis puts the nondecreasing bounded \(d_n\) in the prescribed lattice, hence gives eventual constancy.
The eventual difference \(nv(X)-a_n\) is the sum of the finitely many deficits \(v(X)-d_j\).
The limit \(v(X)\) itself is a difference of two original ranks.
Clearing powers of \(t\) then proves part 3, using the constant matrices for the reverse inclusion of groups.

### Descent by a change of variable

First assume \(k\) algebraically closed.
The substitution \(\xi:t\mapsto t+t^2\) is an automorphism of \(L\) fixing \(k\), since a series with unit linear coefficient and zero constant term has a composition inverse by successive solution for its coefficients.
Its fixed field is exactly \(k\).
Indeed the positive iterates are polynomials of degrees \(2^j\), hence all distinct in any characteristic.
If a nonconstant Laurent series were fixed, inversion for negative order or subtraction of its constant term at order zero would yield a nonzero fixed series \(g\) of order \(l>0\).
The field \(L\) has finite degree over \(k((g))\).
In fact \(1,t,\ldots,t^{l-1}\) form a basis, since the series \(g^q t^i\), \(q\in\mathbb Z,\ 0\le i<l\), have precisely one leading term order at each integer.
Eliminating successive leading coefficients, starting at the order of the input, gives the expansion, and the least order gives uniqueness.
Substitution is continuous for the topology given by order of vanishing.
Thus every iterate fixes \(k((g))\) and sends \(t\) to a root of a fixed nonzero polynomial over that field.
This contradicts distinctness.

Let \(D(x)\) be a polynomial matrix in finitely many scalar variables with coefficients in \(R\).
On \(L^s\), each sublevel of \(v(D(x))\) is Zariski closed by [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) applied to \(R\otimes_k L\).
It is invariant under \(\xi\).
In the space of polynomials of each bounded degree vanishing there, the reduced echelon basis for a fixed monomial order is therefore fixed entrywise by \(\xi\), as in [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition).
Consequently the sublevel is defined over \(k\).

For \(z\in L^s\) write \(V_z\) for the common zero set in \(L^s\) of the polynomials over \(k\) vanishing at \(z\).
The sublevel at \(v(D(z))\) contains \(V_z\), so
\[
                         v(D(z))\ \ge\
                    \sup_{y\in V_z\cap k^s}r(D(y)).                \tag{1}
\]
On the other hand every normalized rank \(w\) on \(R\otimes_k L\) extending \(r\) has Zariski closed sublevels over \(L\) by C1022.
The sublevel at the supremum in (1) contains \(V_z\cap k^s\), whose closure contains \(z\).
For the latter assertion, if an \(L\)-polynomial is nonzero at \(z\), expand it in a basis of the finite \(k\)-span of its coefficients.
Some component \(p\) over \(k\) is nonzero at \(z\).
By the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) specialize \(k[z,1/p(z)]\) to \(k\).
The resulting point belongs to \(V_z\) and the \(L\)-polynomial is nonzero there by linear independence.
This also gives nonemptiness.
Thus \(w(D(z))\) is at most the right side of (1), with equality for \(v\).
Every matrix on the tensor subring can be so expressed.
The greatest rank is the natural one by [C1028](Yin_C_A1028_v1.md#maximal-extensions).

### Arbitrary ground field

Take an algebraic closure \(\bar k\) and the natural extension of \(r\) to \(R\otimes_k\bar k\).
Every truncated matrix over \(R\) has unchanged rank there.
Apply the preceding case over \(\bar k\), obtaining the natural rank over \(\bar k((t))\).
By [composition in field towers, Jiang and Li, Proposition 9.1](../audits/literature/JL21/Yin_U002.md#jl21-u002) this is the natural rank from \(k\) through \(\bar k\), hence also from \(k\) through \(k((t))\).
Restriction to \(R\otimes_k k((t))\) therefore gives its natural rank, equal to \(v\) by the unchanged truncations.

The field \(k\) is relatively algebraically closed in \(k((t))\).
Indeed a nonzero series of positive order cannot satisfy a polynomial over \(k\), since the least nonzero term has uniquely lowest order after substitution.
Inversion and subtraction as above exclude all nonconstant series.
Thus [C1028](Yin_C_A1028_v1.md#maximal-extensions) proves greatestness also over the original \(k\).

## Current assessment

[Selected decision](#decision-reviewed-laurent-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:19 |
| status | open |
| reason | Check the entire formal series construction and the identification on the tensor subring in arbitrary characteristic. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monotone rank differences and averages, substitutions, greatest extension on the tensor product with the Laurent field and the additive groups in the discrete case. |
| argument | [Argument](#argument) | Terminal projected images, the fixed field of a substitution of infinite order, descent of rank sublevels and a comparison of both field towers. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Monotonicity and projection of the terminal coefficient equations. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing powers of the central shift. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed scalar sublevels even over fields that are not algebraically closed. |
| dependency | [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent by reduced echelon bases. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specialization of a finite tuple over an algebraically closed field. |
| dependency | [C1028](Yin_C_A1028_v1.md#maximal-extensions) | Greatestness of the natural extension at a relatively algebraically closed field. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition of natural extensions in field towers. |
| support | [JL21 on polynomials](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Earlier normalized polynomial truncations in Lemma 9.3. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | Formal series and truncated multiplication at regular coefficients. |
| support | [C427](Yin_C_A0427_v1.md#two-finite-matrices-at-each-order) | Prior terminal coefficient calculation for rational affine extensions. |

### Decision reviewed-laurent-rank

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:24 |
| status | proved |
| reason | Projection to the earlier coefficients identifies the increasing increments. An infinite order substitution descends the sublevels, and composition with the algebraic closure identifies the natural extension over every field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monotone rank differences and averages, substitutions, greatest extension on the tensor product with the Laurent field and the additive groups in the discrete case. |
| argument | [Argument](#argument) | Terminal projected images, the fixed field of a substitution of infinite order, descent of rank sublevels and a comparison of both field towers. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Monotonicity and projection of the terminal coefficient equations. |
| dependency | [C1020](Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing powers of the central shift. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Closed scalar sublevels even over fields that are not algebraically closed. |
| dependency | [C1024](Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Descent by reduced echelon bases. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Specialization of a finite tuple over an algebraically closed field. |
| dependency | [C1028](Yin_C_A1028_v1.md#maximal-extensions) | Greatestness of the natural extension at a relatively algebraically closed field. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition of natural extensions in field towers. |
| support | [JL21 on polynomials](../audits/literature/JL21/readme.md#comparison-for-field-extensions) | Earlier normalized polynomial truncations in Lemma 9.3. |
| support | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | Formal series and truncated multiplication at regular coefficients. |
| support | [C427](Yin_C_A0427_v1.md#two-finite-matrices-at-each-order) | Prior terminal coefficient calculation for rational affine extensions. |
| review | [R1005](../audits/reviews/Yin_R_A1005_v1.md#finding) | All statements in every characteristic, with the specified difference between the full Laurent series ring and the tensor subring. |
