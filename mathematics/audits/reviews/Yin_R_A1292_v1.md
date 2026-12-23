---
author: Yin
---

# Independent review of the valuation for a Weyl pair and its adjoints

## Finding

At 2026-12-23T00:50 UTC I independently checked the full [statement](../../claims/Yin_C_A1339_v1.md#statement) and [argument](../../claims/Yin_C_A1339_v1.md#argument) registered for Yin at 2026-12-23T00:47 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
For this initial review I received the fixed claim, its necessary inputs, the applicable rules and the assignment scope.
I read the claim first and checked the cited mathematics at its uses, without proposer discussion, defenses or prior findings on this claim.

I find the embedding (2), its valuation and the conclusions concerning (4) and (5) proved under their stated hypotheses.
The valuation uses the two rank hypotheses and the given factors.
The conclusions about products use the additional assumptions on \(F\).
This finding establishes neither existence of such a pair of rings nor completion of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Rational expressions and translations

An isomorphism on each factor preserves the ranks on every scalar subspace, so (1) determines identical stack ranks on the two sides.
The [C398 pivot](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) has Schur complement equal to the old matrix and increases rank by one.
After all products are split, projection to \(x\) identifies the kernel of the enlarged stack with that of the sum, since each \(y_i=Z_i x\) is uniquely prescribed.
This works for rectangular matrices and also when there are no extra unitaries.
For \(bA^{-1}c\) the [C1330 border](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) has rank \(\operatorname{rk} A+\operatorname{rk}(bA^{-1}c)\).
Its inverse, when defined, has lower right entry \((bA^{-1}c)^{-1}\).
Together with the block diagonal sum and triangular product formulas this tests every intermediate inversion and every equality in both directions.
Thus there is no assumption of independence of mixed rational expressions hidden in the substitution.

Each separate translation gives factor automorphisms because the commuting generators in each pair are algebraically independent, also after taking adjoints.
Hence the preceding test extends each translation to \(F\).
For central polynomials the common multiple argument of [C1329](../../claims/Yin_C_A1329_v1.md#a-common-division-ring) applies since two injective left multiplications on the right space of degree at most \(n\) have images of dimension \(n+1\) in dimension at most \(n+1+d\) for fixed degree increase \(d\).
In a finite fraction calculation scalar Vandermonde interpolation excludes only finitely many specializations of nonzero polynomials.
A translated zero thus has zero numerator, while every originally defined inversion has invertible constant term.
The linear coefficient obeys Leibniz's rule.
The derivation commutators vanish on generators and the adjoint exchanges the indicated derivatives, including on the unitaries since their inverses also have zero derivative.
The inverse rule extends both checks to \(F\).

### Multiplication and residues

At each power of \(z\) the lower bounds on the input degrees bound the exponential degree and leave finitely many coefficient products.
In either association Leibniz's rule gives the same three commuting operators on the ordered triple, with the original multiplication in that order.
Reversal with adjoints interchanges the two summands in (6).
The constant scalars and \(z\) are central, and the degree zero term of the exponential gives the ordinary product of initial coefficients.
This proves additivity of the valuation.
After shifting the lowest degree to zero the next unknown inverse coefficient is multiplied on the appropriate side by the initial unit.
The two recursions therefore give coincident inverses by associativity.
Coefficient stabilization gives completeness and reduction on the valuation ring gives \(F\).

Only \(p\star q_0\) acquires the correction \(z\) in the first commutator, and adjunction gives the second in reversed order.
The specified ordered monomials have no differentiation correction.
For a finite relation over \(K\), absorbing the powers of \(z\) into the coefficients and taking the lowest degree would give a nonzero polynomial relation in the corresponding commuting residue pair.
The [C1336 dimension argument](../../claims/Yin_C_A1336_v1.md#passing-to-fractions) applies since twice the dimension in degree at most \(k\) exceeds that in degree at most \(k+d\) for large \(k\).
Hence all fractions have leading coefficients in the indicated rational fields, and rescaling the generators realizes both residue generators in each case.
The same reasoning in one variable applies to each \(v_i\), whose powers are undeformed.

### Rank transfer and scalar field

In [C1338 (3)–(4)](../../claims/Yin_C_A1338_v1.md#a-consequence-in-a-common-division-ring) take \(D=L\), the displayed \(K\)-subrings as \(D_i\), \(k=\mathbb C\) and \(d=F\).
All valuations extend the one on the complete central subfield \(K\) with common uniformizer \(z\).
The residue hypothesis is exactly (1) for \(F\).
The scalar graph limit in [C1338 (7)](../../claims/Yin_C_A1338_v1.md#an-infinite-sequence-gives-a-subspace) needs no completeness in a factor, since the right inverse on fixed columns converges and the projection \(I-R_{ij}P_i Z_j\) onto the kernel of \(P_i Z_j\) removes the varying row shear.

Scalar extension preserves all ranks by elimination.
For the converse, the basis columns and the original coefficients involve only finitely many field generators.
The field of coefficients to be fixed is countable, so a finite transcendence basis can be embedded in \(\mathbb C\) over it and the finite algebraic extension then embeds as well.
The normal forms over both fields ensure injectivity on each separate fraction ring.
Thus all image ranks and the column rank are preserved simultaneously, with no conjugation of the basis columns required.
This gives equality of the maxima, including zero defect.
The joint substitution now applies over \(\mathbb C\), and it respects adjoints on all generators.
The value \(-1\) on \(a\) gives the full integer value group.
On elements of nonnegative value the constant coefficient map has kernel precisely the elements of positive value together with zero, yielding the asserted residue embedding.

### Products and order

If nonzero leading coefficients \(w_i\) had zero sum of hermitian squares, replacing each \(w_i\) by \(w_i w_1^{-1}\) would contradict nonvanishing in \(F\).
Thus the minimum in the proof is attained without cancellation, including when the constant one contributes or the list is empty.
All factors of the indicated positive form have nonpositive valuation.
In (4) they must all have value zero, since commutators and \(2\) have value zero.
Leading coefficients are multiplicative on all units, so (3) would give \(0\ge h\log 2\).
This excludes exactly the scalar identity compared with [C1326 (2)](../../claims/Yin_C_A1326_v1.md#statement).

For \(x=(1+a^*a)(1+b^*b)\), [C1335 (2)](../../claims/Yin_C_A1335_v1.md#ordered-determinant-classes) applies with \(l=1\) after nonvanishing has been proved in \(E\).
In the [rationalized classes](../../claims/Yin_C_A1324_v1.md#scalar-classes), \([x^*x]=2[x]\ge(m-10)e_2\) for every positive integer \(m\).
The [C1325 denominator and torsion argument](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) gives unbounded ratios for the [exact identities](../../claims/Yin_C_A1325_v1.md#a-product-identity).
A homomorphism \(m_E\) as in (3) would bound each ratio above by \(m_E(x^*x)/\log 2\), without any assumption of invariance of \(m_E\) under adjoints.

### Source completeness

I checked the [GZ98 identification](../literature/GZ98/readme.md#unaudited-discovery-overview) and [Giaquinto and Zhang, arXiv v1, Theorem 2.1 and proof, pp. 13–14](../../literature/pdf/GZ98--arxiv-v1.pdf#page=13).
Over \(\mathbb C\) the enveloping bialgebra of the abelian Lie algebra spanned by the four derivations is commutative and the four derivations are primitive, as required for the exponential formula.
The local calculation independently checks associativity and handles adjoints and Laurent series.
I found no missing source at the uses reviewed here.
The check of earlier claims concerns their cited arguments and applications only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1339_v1.md#statement) | Both lists and all rank hypotheses, the valuation and residue embedding, nonvanishing, scalar exclusion, infinite supremum and obstruction to a homomorphism. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1339_v1.md#argument) | Whole proof including rational substitutions, derivations, (6), inversion, normal forms, fractions, residue rank lifting, scalar descent and order comparisons with the cited inputs at their uses. |
