---
author: Yin
---

# Retaining the directions and the integral coefficients of abelian fractions

This deduction for Yin on 29 December 2026 UTC develops the [S49](../strategies/Yin_S_A0049.md#route) test for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2332](Yin_C_A2332_v1.md#statement) separates the parts of an affiliated relation supported on maximal rank abelian subgroups.
The definition of the lower rank space in that result allows new denominator directions and arbitrary complex coefficients.
We will remove both freedoms.
This matters when transferring a relation to a different group, where a new denominator might vanish.

## Statement

### Lattice directions

Use the additive notation of [C2330](Yin_C_A2330_v1.md#statement) for a free abelian group \(B\) of rank \(r\ge1\).
Let \(V\) be a finite dimensional complex vector space and \(\Lambda\) any additive subgroup of \(V\).
Consider a finite sum
\[
       F(z)=\sum_\alpha v_\alpha z^{b_\alpha}
                         \prod_{j=1}^{k_\alpha}(1-z^{d_{\alpha j}})^{-1},
       \quad v_\alpha\in\Lambda,\quad b_\alpha\in B,\quad
                       0\ne d_{\alpha j}\in B .                       \tag{1}
\]
If \(F\in\mathcal L_{<}(B)\otimes V\), then it admits a representation of the same form with the following properties.

* The new coefficients are integer combinations of the \(v_\alpha\).
* For each new term, its denominator directions are nonzero integer multiples of directions in a **single** original term.
  Their rank is strictly less than \(r\).
  The number of factors, counted with multiplicity, is at most that of the corresponding original term.
  One may take the new coefficient in this term to be an integer multiple of the corresponding \(v_\alpha\).

### Subgroups and integral coefficients

Use \(U_G\) with the conventions of [C2332](Yin_C_A2332_v1.md#statement) for any discrete group \(G\).
An abelian fraction of length \(k\) has the form
\[
                     \left(\prod_{j=1}^{k}(1-u_j)^{-1}\right)x ,
       \quad x\in G,\quad u_j\in G\ \text{of infinite order},
                           \quad [u_j,u_l]=1 .                       \tag{2}
\]
Allow \(k=0\) and repeated directions.
The endpoint need not commute with the directions, and there is no commutation hypothesis between terms.
For an additive subgroup \(D\le\mathbb C\), let \(\mathcal A_{D,d}(G)\) be the sums of these fractions with coefficients in \(D\) and lengths at most \(d\), where \(d\ge0\) is an integer.
For every \(H\le G\),
\[
          \boxed{\quad \mathcal A_{D,d}(G)\cap U_H
                            =\mathcal A_{D,d}(H).\quad}               \tag{3}
\]
The finite group ring part of \(\mathcal A_{D,d}(G)\) is precisely the set of finite sums with all coefficients in \(D\).
In particular no choice of group, number of summands or lengths in (2) gives even a single nonintegral coefficient on an element of \(\mathbb CG\) represented with integer weights.

### Positive word tests

Fix \(H\), operators \(\eta_i\in U_H\), and complex scalars \(c_i\).
In any group \(G\) containing \(H\) choose a finite list \(a_i\) as in (2) with prescribed lengths.
Whenever
\[
                                  \sum_i c_i a_i\eta_i=0             \tag{4}
\]
in \(U_G\), there are finitely many word equalities **true** on these labels and named constants in \(H\) which imply (4) in every other overgroup with the same \(H\) and coefficients, subject to the promises in (2).
No further inequalities or infinite-order promises are necessary.
For example (4) passes along any homomorphism fixing \(H\) that preserves the infinite orders of the listed \(u_j\).
This does not require extending the homomorphism to affiliated operators.

## Argument

### Making the denominator directions independent

The following reduction and the coefficient formula below are standard in partial fractions for vector partition functions.
See [Mil09, Lemma 2.1(b,c)](../literature/pdf/Mil09.pdf#page=6), [Lemma 2.2](../literature/pdf/Mil09.pdf#page=8) and [equation (5)](../literature/pdf/Mil09.pdf#page=10).
We give the calculations to keep track of the integral coefficients and lengths.
The comparison uses arXiv v3 as described in the [edition note](../audits/literature/Mil09/readme.md#yin), without relying on a chamber theorem.

Work on one term in (1).
Orient all directions to be positive under a single real linear functional nonzero there, using
\((1-z^{-d})^{-1}=-z^d(1-z^d)^{-1}\).
We may choose the functional injective on the lattice.
Combine parallel directions by raising to a common positive multiple using finite geometric sums in the numerator.
For a minimal dependent family of distinct directions choose a relation
\[
                   N d_0=\sum_{j=1}^{h} n_j d_j,\qquad
                   N\ge1,\quad 0\ne n_j\in\mathbb Z .
\]
Raise every occurrence of \(d_0\) to \(N d_0\) in the same manner.
By telescoping the product on the right,
\[
                 1-z^{N d_0}=\sum_{j=1}^{h} P_j(z)(1-z^{d_j})
\]
with integral Laurent polynomials \(P_j\), also for negative \(n_j\).
Multiply the fraction by the right side divided by the left side and cancel.
In each new term one multiplicity at \(d_j\) has decreased by one and the one at \(N d_0\) has increased by one.
Continue with the same identity until some \(d_j\) disappears.
This takes finitely many steps since the sum of those \(h\) multiplicities decreases.
Restart with fewer distinct directions, expanding all finite numerators into monomials.
Thus each remaining fraction has independent distinct directions with positive multiplicities, integral operations on the original coefficient and unchanged total number of denominator factors.

### Removing all the full dimensional cones

Use the formal series with powers in \(B\) whose support meets every half space below a fixed height for the chosen functional in a finite set.
A nonempty support has a least height.
This gives well-defined sums and products and permits the positive geometric expansions.
The resulting map on \(\mathcal L(B)\) is injective by multiplication with the denominators.
Equality almost everywhere gives the same rational identities since clearing denominators gives Laurent polynomial identities.
A translate of a function on a smaller rank subgroup has formal support in one coset of that subgroup.
Thus the support of \(F\) lies in finitely many proper affine subspaces of \(B_{\mathbb R}=B\otimes\mathbb R\) under the lower rank hypothesis.

Keep the terms of smaller rank from the preceding decomposition.
The support of the sum of all remaining terms still lies in a finite union of proper affine subspaces.
For each remaining term take \(d_1,\ldots,d_r\) its independent directions and \(m_j\ge1\) their multiplicities.
With its coefficient \(v\) and translate \(b\), the coefficient at \(y\in B\) is
\[
           v\prod_{j=1}^r {q_j+m_j-1\choose m_j-1}
            \quad\text{if}\quad y=b+\sum_j q_j d_j,\quad
                                    q_j\in\mathbb Z_{\ge0},          \tag{5}
\]
and zero otherwise, by the binomial series.
Write \(L=\sum_j\mathbb Z d_j\), and \(\ell_j\) for the real dual coordinates of this basis of \(B_{\mathbb R}\).
On \(b+L\) the displayed expression with \(q_j=\ell_j(y-b)\) defines a polynomial times \(v\) without the sign restrictions.
Retain that polynomial on this coset and replace the restrictions by
\[
                  \ell_j(y+t w)>0
                     \quad\text{for all sufficiently small }t>0,     \tag{6}
\]
where one \(w\in B_{\mathbb R}\) is chosen off all the finitely many hyperplanes \(\ell_j=0\) from all terms.
Keep zero off the coset.

The sum of these modified coefficients is zero at **every** \(y\).
To prove this, fix a coset of the common finite-index intersection of the \(L\)'s.
It decides membership in all the original cosets.
In each open chamber cut out by all the homogeneous hyperplanes, add the polynomials of the terms on this coset whose coordinates have the positive signs there.
The resulting polynomial vanishes identically.
Indeed choose a smaller open cone of directions in the chamber avoiding also the directions parallel to the finitely many affine subspaces supporting the sum.
One can take a closed ball of directions on the unit sphere inside that open set, with nonempty relative interior.
Far out in these directions the signs of \(\ell_j(y-b)\) match those of \(\ell_j(y)\), and \(y\) avoids all the affine subspaces.
The polynomial therefore vanishes on the chosen lattice coset in this region by (5).
These points include grids of arbitrary finite side length in a fixed lattice basis, by taking balls of arbitrarily large radius contained in the region.
Successive one-variable interpolation proves the polynomial identity.
At an arbitrary \(y\), even on the walls, (6) selects exactly the summands of the chamber containing \(y+t w\) for small positive \(t\).
Evaluate its polynomial identity at \(y\).

For each term separately the replacement costs only fractions of smaller rank with its own directions.
In fact on \(b+L\) condition (6) changes the bounds \(q_j\ge0\) to \(q_j\ge a_j\) for fixed integers \(a_j\).
Telescope the difference one coordinate at a time.
Each piece fixes one coordinate in a finite interval, with the others ranging independently over integer rays.
The fixed coordinate contributes an integer binomial value, even for a negative index \(q_j\), since the lower argument in (5) is a nonnegative integer.
In a remaining coordinate the series
\[
                    \sum_{q\ge a}{q+m-1\choose m-1} X^q
\]
is \((1-X)^{-m}\) plus an integral Laurent polynomial by comparison with the series from zero.
Substitute \(X=z^{d_j}\) and expand.
Every term uses a strict subset of the directions, at most their old multiplicities and only integer multiples of the old coefficient.
The modified sum was zero and all these series are bounded below in height with only finitely many terms below each bound.
Injectivity gives the representation required after (1).

### Removing intersections with the right subgroup

In (4) work first on one term
\[
                         \prod_j (1-u_j)^{-1}x\eta .
\]
Here \(\eta\) can include its scalar coefficient.
The group generated by these directions is finitely generated abelian.
Raising each direction to a common positive power killing the finite torsion subgroup puts all denominators in a free abelian subgroup \(B\).
Use the geometric sums again and absorb monomials into the endpoint.
In this step and below shrink \(B\) if necessary to the subgroup generated by the current denominator directions, with repetitions allowed.

If \(B\cap xHx^{-1}\ne\{1\}\), take \(1\ne b=xhx^{-1}\) in that intersection.
It has infinite order.
Express \(b\) as a product of integer powers of the directions.
Telescope again to write
\[
                         1-b=\sum_j P_j(1-u_j)
\]
with integral Laurent polynomials in the current directions \(u_j\).
Multiply by this expression times \((1-b)^{-1}\), cancel one factor in every term, and move \((1-b)^{-1}\) through \(x\) to become \((1-h)^{-1}\) on the right.
Each new endpoint is a translate of \(x\) by a member of the current abelian subgroup.
Continue, with the number of left factors strictly decreasing.
The absorbed \(h\)'s on any one branch commute.
Indeed every new endpoint is \(a x_{\rm orig}\) with \(a\) in the original abelian group, so all these \(h\)'s belong to its conjugate by \(x_{\rm orig}^{-1}\).
We arrive at transverse terms, satisfying [C2332 (2)](Yin_C_A2332_v1.md#statement), with at most the initial length when the absorbed factors are counted too.

### Reducing the transverse terms

In a relation with only transverse terms, take the largest rank.
If positive, normalize there by finite-index splitting and collection as in [C2332](Yin_C_A2332_v1.md#setting-up-the-induction).
Only powers of the current directions occur in the new denominators.
The absorbed group labels on the right act on the left of the current coefficients in \(U_H\).
For a common group and endpoint, apply C2332 (3) and the result after (1) to the vector with these right coefficients.
Use their complex span for \(V\) and their additive span for \(\Lambda\).
Thus the collected sum can be rewritten with strictly smaller ranks and with integer operations on the coefficients.
Each piece retains the length bound for its own original term and denominators only on powers of its own directions.
The monomial in a piece can be incorporated into its endpoint without losing transversality, since it is in the common abelian group.
In particular no new absorption of inverse factors on the right is needed.
Repeating eventually leaves only terms \(x\eta\), with \(x\in G,\ \eta\in U_H\).
On each coset \(xH\) the coefficients sum to zero after moving the right group labels into \(U_H\), by the rank zero case of C2332.

Apply this reduction to an expression for \(T\in\mathcal A_{D,d}(G)\cap U_H\) minus \(T\) itself, using \(T\) as a single rank zero coefficient in \(U_H\).
Keep this last term aside throughout the positive rank steps.
On the coset \(H\), each other contribution is an element of \(D\) times a group element of \(H\) followed by at most \(d\) commuting inverse differences in \(H\).
Indeed after absorption all that was done to the right coefficients was left translation by \(H\) and taking integer multiples and sums.
Conjugating by the left group element puts each contribution in the form (2) over \(H\).
Their sum equals \(T\), proving (3) since the reverse inclusion is immediate.
If the target is a finite group ring element over \(G\), use \(H=\{1\}\) instead, keeping the finitely many target terms aside as rank zero terms until the last step.
Every coefficient of the target is then a sum of elements of \(D\).
Conversely all finite such sums are available at length zero.

### Transferring the relation

To verify the assertion about (4), name each intermediate label by a word in the original labels and constants in \(H\).
In particular finite-index representatives, lattice bases and the translates used in the proof belong to the subgroup generated by the labels and \(H\), since every abelian group used for a term is generated by current directions or contained in such a group.
Keep the finitely many group equalities used in these operations, including commutations, equalities of powers, the returns \(b=xhx^{-1}\), and the changes of coset representatives.

For a replacement furnished by the result after (1), use coordinates in a basis of the free abelian group where it was obtained.
Keep the commutations of the basis and the expressions of all the directions and monomials in that basis.
The rational identity is a finite Laurent polynomial identity on clearing the denominators, with coefficients in a finite span of fixed elements of \(U_H\).
Equivalently one works with vector coefficients in the complex tensor product and evaluates \(f\otimes\eta\) at the common endpoint \(x\) by \(f x\eta\).
In a new realization one can still use the polynomial identity by substitution, even if the basis acquires relations.
Every denominator to be inverted on the left is guaranteed by the equalities to be on a nonzero power of an original infinite-order label.
Each inverse moved to the right is on a fixed infinite-order element of \(H\).
Consequently all the cleared identities can be evaluated there.
In particular one need not test equality of any infinite subgroups, transversality or absence of additional coset identifications.
The final coefficient identities live entirely in \(U_H\) and still hold.
This proves (4) by finitely many true equalities.

The argument extends the cyclic subgroup assertion of [C764 (11)](Yin_C_A0764_v1.md#what-survives-on-a-subgroup) in the directions and coefficient control stated here.
The rational functions are restricted to products of inverse differences.
The search on 29 December 2026 UTC covered vector partition functions, partial fractions, cones and support on lower dimensional subspaces, together with the affiliated relation search in C2332.
No claim of priority for the lattice assertion is needed.

## Current assessment

[Selected decision](#decision-reviewed-retained-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:11 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preserving directions, integer operations and length, subgroup descent and transfer by true word equalities. |
| argument | [Argument](#argument) | Lattice cones, correction of their boundaries, absorption and iteration of abelian separation. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus, normalization, transverse reduction and separation of cosets at rank zero. |
| dependency | [C2330](Yin_C_A2330_v1.md#statement) | Definition of the rational function spaces and the lower rank span. |
| support | [Mil09](../audits/literature/Mil09/readme.md#yin) | ArXiv v3, Lemma 2.1(b,c), Lemma 2.2 and equation (5) for the standard partial fraction and coefficient calculations proved here. |
| support | [C764](Yin_C_A0764_v1.md#what-survives-on-a-subgroup) | Cyclic comparison in (11). |

### Decision reviewed-retained-directions

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:14 |
| status | proved |
| reason | R2301 verified the common chamber perturbation, corrections by integral strips and control of each denominator under transfer. The resulting reduction preserves the stated lengths and coefficient groups, including the subgroup and group ring conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preserving directions, integer operations and length, subgroup descent and transfer by true word equalities. |
| argument | [Argument](#argument) | Lattice cones, correction of their boundaries, absorption and iteration of abelian separation. |
| dependency | [C2332](Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus, normalization, transverse reduction and separation of cosets at rank zero. |
| dependency | [C2330](Yin_C_A2330_v1.md#statement) | Definition of the rational function spaces and the lower rank span. |
| support | [Mil09](../audits/literature/Mil09/readme.md#yin) | ArXiv v3, Lemma 2.1(b,c), Lemma 2.2 and equation (5) for the standard partial fraction and coefficient calculations proved here. |
| support | [C764](Yin_C_A0764_v1.md#what-survives-on-a-subgroup) | Cyclic comparison in (11). |
| review | [R2301](../audits/reviews/Yin_R_A2301_v1.md#finding) | Statement, argument, direct inputs and Mil09 comparison. |
