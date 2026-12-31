---
author: Yin
---

# Primitive Laurent denominators in sums on abelian cosets

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), an issue in using several small residuals at once is whether adding fractions can introduce a new integer denominator.
[C2333](Yin_C_A2333_v1.md#subgroups-and-integral-coefficients) keeps integer coefficients and directions for inverse differences.
Here we keep the coefficient group for every primitive Laurent denominator and allow the directions and denominators to change.
The proof also gives an additive space of fractions in prime characteristic with no additional relations on any prescribed finite list of cosets.

## Statement

### Coefficients and intersections

Take any discrete group \(G\), with affiliated algebra \(U_G\) in the left regular representation, and any additive subgroup \(\Lambda\) of \(\mathbb C^n\) for \(n\ge1\).
A lattice here is a finitely generated free abelian subgroup, including the trivial one.
For a left coset \(C=gH\) of a lattice put
\[
  W_\Lambda(C)=
   \left\{g\,\frac{a}{b}: a\in\Lambda[H],\quad b\in\mathbb Z H
                       \text{ primitive}\right\}\ \subseteq U_G^n ,
\]
where \(\Lambda[H]\) denotes finite sums with vector coefficients in \(\Lambda\).
Primitive means that the greatest common divisor of the coefficients is one.
Inverses of nonzero Laurent polynomials exist by torus Fourier transformation and restriction to right cosets.
Products of primitive elements are primitive, by reducing modulo each prime in the Laurent domain.
Thus these are additive groups, independent of the representative.
For a left coset \(B=xK\) of an arbitrary subgroup put \(V(B)=x U_K^n\).
Use zero spaces for empty intersections.

For finite lists of the two kinds one has
\[
       \boxed{\quad
        \left(\sum_i W_\Lambda(C_i)\right)\cap
        \left(\sum_j V(B_j)\right)=
                     \sum_{i,j} W_\Lambda(C_i\cap B_j).
                    \quad}                                               \tag{1}
\]
Every zero relation on the first list is a sum of transfers on pairwise intersections with the same coefficient group and primitive denominators.
A transfer adds a term from the intersection space at one position and subtracts it at the other.
In particular, writing \(\mathcal W_\Lambda(G)\) for the union of such finite sums, one has
\[
 \begin{split}
       \mathcal W_\Lambda(G)\cap U_K^n &= \mathcal W_\Lambda(K),\\
       \mathcal W_\Lambda(G)\cap (\mathbb CG)^n&=\Lambda[G].             \tag{2}
 \end{split}
\]
In the first line \(K\) is any subgroup.
All fractions on the right can use the actual intersections in (1).

### Prime characteristic

For a prime \(p\), define \(M_p(G)\) as the additive direct sum, over all left cosets \(gH\) of lattices in \(G\), of copies \(g\,\mathbb F_p(H)\) of the fraction fields of the corresponding Laurent rings, modulo all transfers on intersections.
Changing representatives uses translation of the rational function inside \(H\).
Inclusion from a subcoset uses that translation and the inclusion of fraction fields.
This is an \(\mathbb F_p\)-vector space.
Then
\[
           \mathcal W_{\mathbb Z}(G)/p\mathcal W_{\mathbb Z}(G)\simeq M_p(G)
              \quad\text{by reduction of the fractions}.                \tag{3}
\]
Every relation in \(M_p(G)\) on a finite list already follows by transfers on pairwise intersections of that list.
The singleton cosets give an injection \(\mathbb F_pG\to M_p(G)\), and \(M_p(K)\to M_p(G)\) is injective for any subgroup \(K\).
The presentation concerns addition and group translations.
It does not assert a product of two arbitrary members or injectivity into a universal ring localization.

## Argument

### Series on a lattice

Here are details of the [compatible retractions of C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) over any field \(k\) on a single lattice \(H\).
Fix a real height injective on the integer lattice, using rationally independent values on a basis.
Take formal series whose support below each real bound is finite.
They form a field with convolution, since each nonzero series has a least term and division by that term followed by geometric inversion uses strictly positive heights bounded away from zero in the remaining series.
Every bounded interval of output heights uses finitely many powers and finitely many terms for each.
This includes the rank zero case directly.
Use the restricted height on all sublattices.

For a finite family of sublattices closed under intersections, containing \(H\) and \(1\), let \(E_J\) denote these series on \(J\).
Take \(k(J)\)-linear retractions \(P_J:E_J\to k(J)\), compatible on all inclusions in the family.
Indeed construct them by increasing inclusion, starting with the identity on \(k\).
On finite sums of translates of the smaller series prescribe \(P_J(t f)=tP_I(f)\) for \(f\in E_I,\ I<J,\ t\in J\).
In any zero sum partition the supports according to membership in its finite list of cosets.
In each nonempty part choose \(s\) there.
All its restricted summands are translates by \(s\) of series on the common intersection subgroup \(L\).
The prescription on each such summand \(s y\) gives \(sP_L(y)\) by compatibility and linearity over each smaller fraction field.
They therefore sum to zero.
Reassembling proves that the prescription is well defined.
It is linear over \(kJ\) and fixes this ring.
Extend first to the \(k(J)\)-span by clearing common denominators in any relation, then to the full space by a linear complement.
This proves the assertion.

Two consequences will be used with the same cosets.

* If the series of a rational function is supported in a finite union of sublattice cosets, split the series among these cosets and apply the retractions.
  This writes the function as a sum of rational functions on those cosets.
* For a zero sum of rational functions on cosets in \(H\), partition by membership as above.
  The retracted pieces reassemble to the original rational functions and sum to zero on each common intersection.
  Transfer each piece to one participating position to obtain the original tuple as a sum of pairwise transfers.
  This works in particular for \(k=\mathbb F_p\).

### Keeping the coefficients

Suppose in one lattice \(H\) that a fraction with numerator in \(\Lambda[H]\) and primitive denominator has series supported in a finite union of cosets \(t_i H_i\) inside \(H\).
The numerator coefficients generate a finitely generated torsion-free additive group, so choose an integral basis for it.
This basis is linearly independent over \(\mathbb Q\) in \(\mathbb C^n\).
The series coefficients in the basis are rational.
Hence each coordinate series is supported on that same union.
Work on one coordinate \(f\), using the first consequence with \(k=\mathbb Q\).
After clearing integer denominators there is an integer \(m\ge1\) such that
\[
                   m f=\sum_i t_i f_i,\qquad
                   f_i\in W_{\mathbb Z}(H_i).                            \tag{4}
\]
Here each \(H_i\) is used as a single coset.
Indeed write each rational function with integral numerator and denominator and collect the positive contents of all denominators into \(m\).

If \(p\mid m\), reduce (4) modulo \(p\).
On a lattice, reduction of these fractions into \(k(H)\) for \(k=\mathbb F_p\) is well defined by cross multiplication and has kernel the multiples of \(p\), since every denominator survives.
The right side now gives a zero relation on the same cosets.
By the second consequence it is a sum of transfers on their pairwise intersections.
Lift each transfer in the intersection field to a fraction with primitive integral denominator.
Indeed a nonzero modular denominator has an integral lift with at least one coefficient prime to \(p\).
In positive rank adjoin the coefficient \(p\) on a fresh monomial, giving content one without changing the reduction.
In rank zero just lift the field element as an integer.
Use the same lift with opposite signs in the two positions.

Subtracting these transfers from the right side of (4) preserves the identity and makes each position separately zero modulo \(p\).
Now divide each by \(p\) within the same group of fractions.
This replaces \(m\) by \(m/p\).
Iteration gives \(m=1\).
Recombining the coordinates, taking products of the primitive denominators on each coset, proves the assertion with the original coefficient group.

### Isolating a coset without an order on the whole group

Take a term \(g f\) on \(C=gH\) from a zero sum of the two kinds of terms in (1).
By [C2062 (3)](Yin_C_A2062_v1.md#subgroups-of-an-arbitrary-group) with just this coset on the first list, \(g f\) is a sum of affiliated vectors on its intersections with the other cosets.
Indeed \(H\) is virtually abelian and the other subgroups may be arbitrary.
Apply that identity coordinatewise, including all intersections.
Translate by \(g^{-1}\) and write the resulting nonempty intersection cosets as \(t_j H_j\subseteq H\).
Thus \(f\) is a sum of terms on these cosets in \(U_H^n\).

Here we use the character test from [C2041](Yin_C_A2041_v1.md#passing-to-actual-intersections) only inside \(H\).
For a unitary character \(\chi_j\) of \(H\) trivial on \(H_j\), write \(T_{\chi_j}\) for the action multiplying each monomial \(h\) by \(\chi_j(h)\).
On the compact dual this is a translation, so is defined on all measurable functions and fixes \(U_{H_j}\).
The commuting product
\[
                        \prod_j(1-\chi_j(t_j)^{-1}T_{\chi_j})
\]
kills the sum just obtained.
On \(f\) this is a rational identity, since on clearing the denominators a Laurent polynomial zero almost everywhere has zero Fourier coefficients.
The same character actions operate diagonally on the formal series of \(f\) in the chosen height, respecting multiplication and inversion.
For each \(h\) outside the union of \(t_jH_j\), choose the characters so that \(\chi_j(h t_j^{-1})\ne1\) for every \(j\), using separation in the finitely generated abelian quotients \(H/H_j\).
This forces the coefficient at \(h\) to be zero.
An empty intersection list forces \(f=0\).

The preceding integral decomposition therefore applies on the actual intersections.
Transfer the resulting terms to the corresponding other positions to eliminate \(g f\).
On another lattice coset every such transfer preserves the primitive denominator condition, by inclusion of the sublattice and translation of the numerator.
On an arbitrary coset it gives a member of its affiliated space.
Iterating through the first list proves the nontrivial inclusion of (1), since every term transferred out to the second list was on a first-list coset and a second-list coset.
The reverse inclusion follows by the same inclusions of coefficient spaces.
If all the positions are lattice fractions, use no second list and this elimination gives precisely the stated transfer description of a zero relation.
Taking a single \(K\) or taking singletons for the second list gives (2).

### Reduction of the presentation

Apply the transfer description with \(n=1,\ \Lambda=\mathbb Z\).
The additive direct sum on all cosets maps onto \(\mathcal W_{\mathbb Z}(G)\) and its kernel is generated by the indicated transfers since each relation is finite.
Reducing this presentation modulo \(p\) means quotienting by the transfers and by the multiples of \(p\) in the direct sum.
On each individual coset reduction gives exactly the translated fraction field by the primitive lifts and kernel computation in (4).
Every transfer on any pair in that field lifts integrally by the same calculation on the intersection.
This proves (3).

Suppose a tuple of fractions on a prescribed finite list has zero total in \(M_p(G)\).
Choose integral lifts on the same list.
Their sum is \(p x\) for \(x\in\mathcal W_{\mathbb Z}(G)\).
Since \(x\) belongs to the sum of the affiliated spaces of the prescribed list, (1) with any fractional presentation of \(x\) on the first list and the prescribed list on the second puts \(x\) in the sum of the integral fraction spaces of the prescribed list itself.
Subtract \(p\) times this presentation from the lifted tuple.
It now has zero sum as an affiliated operator without changing its reduction.
The integral transfer description on this list gives the claimed finite-list assertion on reducing.
For distinct singleton positions there are no intersections, proving the group algebra injection.
A relation on cosets inside \(K\) uses only their pairwise intersections there, proving the subgroup injection.

## Current assessment

[Selected decision](#decision-reviewed-primitive-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral Laurent denominators, finite sums on actual intersections, subgroup descent and the additive presentation over every prime field. |
| argument | [Argument](#argument) | Compatible retractions, integral decomposition by lifting transfers, isolation in an arbitrary group and reduction of the presentation. |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Equation (3) for one lattice coset and arbitrary others. |
| support | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible retraction argument, repeated over arbitrary fields inside each lattice. |
| support | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Character test on a lattice, proved here after using the measurable intersection theorem. |
| support | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Earlier coefficient and direction assertion for inverse differences. |

### Decision reviewed-primitive-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:17 |
| status | proved |
| reason | I accept the proof. Reducing the cleared identity at one prime and lifting the intersection transfers removes that prime from the common integer factor while keeping each denominator primitive. The same intersection assertion prevents extra modular relations on a prescribed list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral Laurent denominators, finite sums on actual intersections, subgroup descent and the additive presentation over every prime field. |
| argument | [Argument](#argument) | Compatible retractions, integral decomposition by lifting transfers, isolation in an arbitrary group and reduction of the presentation. |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Equation (3) for one lattice coset and arbitrary others. |
| support | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible retraction argument, repeated over arbitrary fields inside each lattice. |
| support | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Character test on a lattice, proved here after using the measurable intersection theorem. |
| support | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Earlier coefficient and direction assertion for inverse differences. |
| review | [R2784](../audits/reviews/Yin_R_A2784_v1.md#finding) | Independent review of the full statement and argument, including formal series in every characteristic, additive coefficients and the two injections. |
