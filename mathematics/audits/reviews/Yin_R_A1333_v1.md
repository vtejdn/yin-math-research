---
author: Yin
---
# Dyadic trace divisibility and simultaneous equations for sign zero products

## Finding

At 2026-12-23T08:26 UTC I completed an initial independent mathematical review for Yin of [C1377 v1 through its initial decision](../../claims/Yin_C_A1377_v1.md#decision-initial).
I worked in an isolated agent context with no role in developing the argument.
I read the submission and checked its obligations against the cited inputs without access to proposer discussion, defenses or prior findings on the submission.
I find the entire statement, proof and scope discussion mathematically valid.

### Trace and valuation

The trace counts based words with the unnormalized matrix trace, so a primitive block of length \(b\) repeated \(dl\) times contributes exactly \(b\) rotations to degree \(bdl\).
Matching indices across the join closes the block, and changing the base point conjugates its group product.
Its order \(d\) divides a return multiplicity and must be odd, since an element of even order would give an involution.
Thus the denominator after counting rotations is \(dl\), giving precisely the stated \(d\)-th root.
The coefficient recursion divides only by the unit \(d\), and the finite alphabet bounds the number of contributing classes in each degree.

After scaling a nonzero matrix to minimum valuation zero, \(W^\chi=2B-W\) gives the ordered powers in the proof without commuting factors.
The odd part makes no contribution to the trace of \(B^{m-1}W\), so doubling the logarithm of \(D_W\) gives that of \(D_B(2t)\).
The linear terms cancel in \(D_B(2t)-1-2U\).
For nonzero \(U\), reduction of its scaled square gives \(2\delta\ge\min(2e,e+\delta)\), which rules out every \(\delta<e\), including at ramified places.
The zero series, zero matrix and rescaling give exactly (1).
If the odd minimum is strictly smaller, the even part of the product equation gives a nonzero odd square-zero reduction.
For scalars the odd coset factorization works because conjugation by its representative preserves \(L\), so a domain \(k[L]\) excludes this case.

### Simultaneous equations

The original relations and their twists give \(h_{ji}=(y_j)_+x_i=y_j(x_i)_+\), and each summand of \(W^\chi W\) contains a vanishing middle pair.
Cycling finite products identifies the prescribed scalar with \(\tau(W)/2\).
For nonzero \(W\) the identity coefficient has strictly larger valuation than the minimum by (1).
Hence (2) holds, including the congruence, and failure on the even subset forces the strict odd minimum used above.
The zero sum satisfies both inequalities with the empty-minimum convention.

Testing a coefficient at \(g\) inserts \(g^{-1}\) between \(x_i\) and \(y_j\), and the row at coordinate \(s\) pairs with \(f_{s^{-1}}\).
Both allowed coordinate sets are inverse closed.
Consequently finite linear combinations are exactly (6), and an integral solution gives the corresponding bound.
Conversely the bound on zero rows ensures consistency over \(F\).
Normalizing at a least-valuation coordinate keeps each successive pivot row integral, and clearing later pivots uses integral multiples, so the resulting coordinate values are integral by the same bound.
This includes a zero-dimensional row span.
In coordinates over \(\mathbb Q_2\) the ultrametric inequality gives continuity of the absolute value, and its positive minimum on the compact coordinate sphere bounds the closed valuation ring in a compact ball.
Each coefficient constraint is closed in the product \(\mathcal O^D\) because it uses finitely many coordinates.
The product compactness and finite intersection argument therefore works for arbitrary families, also when the allowed coordinate set is empty.

### Half rank and limits

The normalized support in C1357 meets the least-support assumptions of C1092, whose sign case exchanges the two projections and gives trace \(1/2\).
Any smaller zero-product rectangle on the inverse support and support would yield a smaller left factor with a right annihilator, directly or by taking adjoints.
This checks C103's minimality for all coefficient choices, and normalization at the identity in both factors allows its algebraicity conclusion.
Adjoining the finitely many conjugates still gives a number field.
Orthogonality against all right translates gives every mixed zero product, with conjugation performed over that field before extension to each completion.

For finite \(f\), the equation makes the compression of \(f-1/2\) vanish on a dense range and hence on the closed range space.
Evenness gives the complementary compression by twisting, and traciality kills the off-diagonal blocks, forcing \(f_1=1/2\).
Finite linear systems over \(K\) preserve ranks and forced coordinates under both field extensions, so this value excludes integrality above two.
Inconsistency on \(T^{-1}\) yields a row relation over \(K\) vanishing on \(T\) with nonzero right side.
Normalizing its identity coefficient gives (4), for which the valuation of the right side of (6) is \(-e\) at each place.
This proves both location assertions, with the stronger one conditional on the residue hypothesis.

In the residue comparison, \(Y_+X=YX_+\) puts \(XRY\) at the start of the square, and inverse pairs cancel at the identity in characteristic two.
The involution example has left valuation zero and right minimum \(e>0\).
The local vanishing in C1365 allows nonzero mixed products, and the proof here requires no strict improvement of the exterior rank in C1357.
Compactness alone supplies no bounded convolution operator, so the finite-support obstruction leaves the general even case and the zero-divisor question unresolved.

### Source completeness

I found no missing substantive source at the stated scope.
I checked the accepted statements and relevant arguments of C103 and C1092 and the comparison statements of C1357 and C1365 at the versions below.
I used [Keh25 U001](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) for Proposition 1.21 and Theorem 1.22 on arbitrary compact products and closed families with the finite intersection property.
I verified the trace convention and attribution against L15 (18), which records Kontsevich, arXiv:1109.2469v1, Section 1, Step 1, and [Kassel and Reutenauer](../literature/KR14/readme.md#yin), arXiv:1303.3481v5, Sections 2 and 4.
The odd-torsion extension is proved locally.
I relied on the recorded source inspections and did not re-audit the original literature proofs or the full dependency trees of the accepted Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1377_v1.md#statement) | All matrix, scalar, simultaneous and half-rank conclusions with their stated hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1377_v1.md#argument) | Whole proof from the return words through the finite-support obstruction and valuation assertions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1377_v1.md#scope-for-the-zero-divisor-question) | Residue comparison, involution example, exterior rank and infinite-support limits. |
| [Finding](#finding) | [Keh25 U001](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Product compactness and closed constraints for arbitrary index sets. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Geometric inclusion-minimality and algebraicity of the normalized factors. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Half rank and the action of the sign twist on the projection. |
| [Finding](#finding) | [L15](../../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction) | Primitive-word normalization and recorded source checks for (18). |
| [Finding](#finding) | [C1357](../../claims/Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Least-support setting and comparison with the exterior rank on the original support. |
| [Finding](#finding) | [C1365](../../claims/Yin_C_A1365_v1.md#decision-reviewed-local-products) | Local vanishing with nonzero full mixed products. |
