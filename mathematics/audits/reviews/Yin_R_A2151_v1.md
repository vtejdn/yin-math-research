---
author: Yin
---

# Independent review of reduction at a prime for abelian denominators

## Finding

At 2026-12-28T11:12 UTC I reviewed the full [initial proposal of C2186 v1](../../claims/Yin_C_A2186_v1.md#decision-initial) for Yin as a separate agent outside proof development.
I read the fixed statement and proof, then the relevant mathematics of the three cited Claims, without development dialogue, author defenses or prior review findings.
The argument establishes the stated conclusions for finite sums and the specified fractions of affiliated units.

Minimum coefficient valuations add under multiplication because normalized Laurent polynomials have nonzero product after reduction.
Monomial translations and subgroup inclusions preserve it.
Inside one lattice the lexicographic series construction works over either field since the first coordinates are bounded below and each fiber is again well ordered.
In the retraction argument a piece through \(w\) in \(Ju\) on the common intersection subgroup \(L\) has the form \(yw\) with \(y\) a series on \(L\).
Since \(wu^{-1}\in J\), the prescribed value is \(P_J(ywu^{-1})u=P_L(y)w\).
This proves compatibility even for overlapping cosets, and clearing denominators preserves the prescription on the fraction span.
Thus the use of C1419 needs an order only inside one lattice.
At minimum valuation \(-h<0\), reduction after multiplication by \(p^h\) gives a zero sum there.
Lifting each transfer on its own intersection cancels the residue in every position and preserves the total before division by \(p^h\), so the valuation improvement terminates.

In C2041 the adjoint of a summand on \(g_i^{-1}hE\) lies on \(Eh^{-1}g_i\).
Taking adjoints of the finite decomposition therefore gives the required support after expansion in \(H_i\), without reversing an infinite series.
The original rational fraction has the same expansion over the larger coefficient field.
This justifies elimination with integral transfers even when the remaining singleton coefficients initially lie in \(\mathbb C\).
Distinct singleton labels are linearly independent in the regular representation.
Over the residue field, transfers among the contributions at a zero position use triple intersections, which embed in the surviving pairwise intersections.
Consequently zero positions can be deleted, and expansion onto singletons gives coefficientwise equality for polynomial terms and uniqueness of the reduced value.
The argument also works entrywise.

Pulling a cell back to \(H\) identifies its intersection denominators with Laurent polynomials on the respective subgroups up to units.
Widths add even in positive characteristic because the extreme parts have nonzero product.
The common kernel of real coordinates vanishing on \(E\) is \(H\cap\operatorname{span}_{\mathbb Q} E\) inside the rationalized lattice.
Thus the product of the intersection denominators is coprime to \(D\), so clearing them gives \(D\mid X_iY_j\) for every cell.
For each factor of multiplicity \(m\), assigning \(\min(m,\min_i v(X_i))\) copies to \(D_1\) leaves at most \(v(Y_j)\) for every \(j\), where \(v\) counts that factor.
This includes repeated factors and the empty factor list.
The disjoint cosets preserve nonvanishing after division, and the polynomial assertion yields (3).
The single-coset and uniquely represented product exclusions follow respectively from freeness over \(kH\) and a nonzero individual coefficient.
For cyclic \(H\) an infinite intersection forces finite index in both conjugates, and cells in the same row are disjoint.

Clearing on the left by \(ac\) in the first form and on the two sides by \(a,c\) in the second gives the displayed products in their asserted order.
The normalized denominators, including \(ca\), have nonzero reduction.
The surviving scalar is invertible modulo \(p\) by coprimality, and deleting the zero positions leaves exactly the cells of the reduced outside factors.
Multiplication by nonzero members of \(kH\) preserves their nonvanishing.
All four rows follow, with ordinary vanishing for the polynomial row independently of the cell condition.
The ring map respects intersection inverses and conjugation, so making both reduced numerators units would force a unit to vanish.
For (5), \(a d^n a^{-1} b\) is polynomial by (4) and integral at every prime by primitivity of \(a\).
It follows from \(s^n a d^n a^{-1} b=t^n b d^n\) that \(s^n\) divides every coefficient of \(b d^n\).
Affiliated invertibility excludes zero, and \(n=1\) gives the final reduction.

The cited project inputs cover the uses checked here.
The comparison cited in the introduction comes from C2171 v2, part 5, for integral elements invertible in the affiliated algebra, so the products compared after \(n^2\) interchanges are nonzero.
It supplies context only.
I found no missing substantive source for the local argument.
This review covers the cited interfaces and does not re-audit the underlying external sources, other parts of those Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2186 v1 initial decision](../../claims/Yin_C_A2186_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2186_v1.md#statement) | All transfer, polynomial, cell, scaling and power assertions with their hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2186_v1.md#argument) | Whole proof, including both characteristics, deletion and the four reductions. |
| [Finding](#finding) | [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Part 1 and the actual intersection decomposition (7) applied by adjoints. |
| [Finding](#finding) | [C1419 v1](../../claims/Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible retractions inside one ordered lattice and the local extension to positive characteristic. |
| [Finding](#finding) | [C2171 v2](../../claims/Yin_C_A2171_v2.md#decision-reviewed-automorphism-cofactor) | Part 5, scalar power comparison for affiliated units in the introduction. |
