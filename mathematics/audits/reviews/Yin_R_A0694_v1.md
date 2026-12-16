---
author: Yin
---

# Independent review of deficient lifts on diffuse groups at a prescribed prime

## Finding

At 2026-12-16T04:14 UTC I independently reviewed for Yin the entire [C743 v1 proposal](../../claims/Yin_C_A0743_v1.md#decision-initial) at Git blob `4a1fbe9267a3d82ccee1794239b7fb6949225f10`.
I worked in a separate agent context and took no part in developing the proof.
I formed my initial findings from the fixed proposal, the relevant [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) contracts, the rules, necessary upstream mathematics and the original Mghirbi and Douglas paper before consulting the earlier independent findings and checking the additional attribution below.
No proposer dialogue, defenses, strategy discussions or working drafts entered the review.

The proof establishes all the assertions for each chosen prime, including the two subgroup constructions and both directions of the equivalences for every indicated ring and power.
The rank loss concerns the constructed extensions.
The choice between the two alternatives remains open for a given base.
I make no Task completion assessment.

### The base and its width

I checked [MD26b, arXiv:2611.36189v1, Proposition 2.1](../../literature/pdf/MD26b.pdf#page=4), Sections 4 and 5 and the choices in Sections 7.1 and 7.3 against [U002](../literature/MD26b/Yin_U002.md#md26b-u002).
The group used is the fundamental group of the finite connected triangle complex before either attachment.
In [Lemma 4.1](../../literature/pdf/MD26b.pdf#page=10) and its proof, a power of every prescribed prime exceeds all four thresholds in Table 2.
The degree mean exceeds \(8r^2\), and the bounds on the probabilities of too many low degrees and too many short cycles sum to at most \(1/2\).
Deleting labels on the short cycles costs at most \(4g^2/Q^3\) of \(m\) in labels and \(4g^2/Q^2\) of \(m\) in affected points, within \(c/2\) and \(1/(4r)\), respectively.
The finite search therefore works, including in characteristic two.
[Section 7.1](../../literature/pdf/MD26b.pdf#page=18) takes the least allowed exponent for a definite presentation.
The same bounds apply to any larger exponent.
Thus \(Nr\ge50m\) and \(\beta=2m+(r-2)|E|\le5m/2\le Nr/20\).

For fixed \(u,v\) the two shifts permute the coordinate pairs in each rectangle.
The triangle boundary gives \(g_x=g_L^{-1}g_R\) in this order, producing one outer product per rectangle.
The degree bound on \(f_j f_k\) kills its full line sum by rescaling the nonconstant powers and using \(Q=0\) for constants.
The deleted point contributes \(\delta_{ij}\delta_{ik}\) on line \(i\).
This checks the sign and the coefficient of every block directly over the group algebra as in [C479](../../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra).
Only this calculation is reused at the original parameters, without C479's lower bound on the prime.

I accept [Lemma 5.2](../../literature/pdf/MD26b.pdf#page=13) and [Corollary 5.6](../../literature/pdf/MD26b.pdf#page=16) for this same complex.
The side lengths at least \(r\) prevent folding at a leg germ and the block partition prevents folding at a line germ.
The girth bound and the tip angle greater than \(1/12\) therefore separate distinct germs of one line at a tip by link distance greater than \(2\pi\) or infinite.
Reduced paths on that line lift to geodesics, giving the required injection.
For diffuseness I checked the use of the length estimates in Lemma 5.4 and Proposition 5.5.
An essential loop of length below three would give a reduced list of block passages with fewer than \(6/\varepsilon<g\) steps in the block and line graph.
The resulting tree has at least two block leaves, requiring two passages between distinct edges of the same line at total cost at least four times the altitude, greater than three.
The translation length bound then exceeds \(\operatorname{arcosh}3\) as required.
I did not reprove the general curvature and four-point inequalities, audit the concentration or combination arguments, inspect Lean proofs or run the finite search.

### Paths and projections

The normalized paths \(x_{iuu}^{-1}x_{iuv}\) and \(x_{iuv}x_{ivv}^{-1}\) go respectively from \(W_u\) to \(W_v\) and from \(V_u\) to \(V_v\).
Both have weight one for \(u\ne v\).
Reversal negates it, and adjacent base paths cancel in traversal order.
A closed walk stays on one line, so trivial label makes its loop null in that graph by the injection just checked, also after changing base vertex.
Reduction in the graph preserves the sum, hence it vanishes.
Inserting paths along a spanning tree and their inverses expresses any closed label as a product of the finitely many based edge labels and their inverses.
The vanishing condition makes the assigned integers consistent on that subgroup, with no character required on \(G_p\).

In [Section 7.3, p. 20](../../literature/pdf/MD26b.pdf#page=20), the labels of the right factor in the factorization of width \(\beta\) generate \(P_T\).
The conclusion of Proposition 7.2 itself concerns \(U_T\) in a different group.
Left multiplication by \(\Delta^{-1}\) preserves that right factor and gives diagonal \(1-e_{i,uu}^{-1}\).
The inverse diagonal letter has degree one and the other letter of each off-diagonal product has degree zero by freeness in (5.2) of the source.
For \(b\in P_T\), \(gb\in P_T\) exactly when \(g\in P_T\), proving (5) termwise even if a whole \(Z_i\) disappears.
The test size \(\lfloor\beta/N\rfloor+1\) exceeds \(\beta/N\) and is at most \(r-1\) since \(r\ge3\) and \(\beta/N\le r/20\).

For the leg graphs \(Nt>b_t\) forces \(T\ne\varnothing\).
There is a regular point and every block joins every retained tip on that side.
Choosing paths in this connected graph puts all its based leg elements in the indicated image, which they generate by cancellation along loops.
Injection of this graph is unnecessary.
The two regular outer products restrict directly, while \(Z(z)_{T,T}I_t\) and \(I_tZ(z)_{T,T}\) keep the respective subgroup factor scalar at exceptional points.
This gives exactly \(b_t\) intermediate positions even when zero is retained.
Normalizing on the opposite side leaves the subgroup factor unchanged.
For left legs the identity \(bg\in H_T\iff g\in H_T\) for \(b\in H_T\) supplies the other module property.
Discarding coefficients on either side only removes walks from the normalized matrix.
All these subgroups are finitely generated, with no membership algorithm or absolute finite presentation needed.

### Extensions, ranks and powers

I checked the independent relationships and bindings in [R421](Yin_R_A0421_v1.md#modular-factorizations), [R691](Yin_R_A0691_v1.md#finding), [R692](Yin_R_A0692_v1.md#finding) and [R693](Yin_R_A0693_v1.md#finding).
The proposal blobs for C479, C740 and C741 matched after restoring each initial selector and omitting later decisions in memory.
C742 matched R693 directly.
I reuse their unchanged coverage only for the interpolation, extensions, comparisons and analytic consequences applied here.

In [C742](../../claims/Yin_C_A0742_v1.md#converting-the-walk-condition) the modified conjugation exponent \(s_u+\chi(b)-s_v\) equals one on every retained edge.
Thus the two differences of [C740](../../claims/Yin_C_A0740_v1.md#the-deficient-pivot) cost \(2w\) each before doubling.
Restriction of scalars gives total width \(8a_0w\), and the rank-one blocks contribute \(a_0d\) at size \(2a_0d\).
The factor lifts and the finite relative presentation for the full base are specified by finite operations.
Taking \(d=Nr\) gives the ratio \((1+8/20)/2=7/10\) as an upper bound.
Taking \(d=Nt\) gives the stated quantitative version for \(8w<d\).
For \(w<d\le8w\) the positive shifts in the coset matrices would force full component ranks for any rank satisfying the comparisons.
This contradicts the width and gives the premise of [C741](../../claims/Yin_C_A0741_v1.md#statement) without additional integral bounds.
Its finite relative presentation and deficient lift suffice without a size estimate.

In both cases the kernel is left orderable and the base embeds by the splitting.
The extension order and restriction give the two order implications.
The finite site arguments of C740 and C741 compare the same power \(j\) and the same unital ring \(R\), including noncommutative coefficients commuting with group labels.
Subgroup inclusion gives the converse.
Diffuseness passes to subgroups, extensions and powers, and excludes nontrivial finite subgroups.
For an extremal \(x=a_1b_1=a_2b_2\) of a product of supports, translation by \(a_1a_2^{-1}\) and its inverse gives \(a_1b_2,a_2b_1\) in the product, forcing \(a_1=a_2\).
Two different extremal points therefore give two nonzero coefficients over every field.
A singleton product forces singleton supports by cancellation and gives a nonzero coefficient too.
This proves the domain and unit conclusions directly.
For attribution, [MD26b, p. 2](../../literature/pdf/MD26b.pdf#page=2) recalls that diffuse groups have unique products.
[Gardam, slide 4](../../literature/pdf/Gar21b.pdf#page=4) states the unit conjecture over fields and [slide 12](../../literature/pdf/Gar21b.pdf#page=12) records that it follows from unique products.
The stronger general implication for unique product groups is unnecessary here.
I found no remaining source identification issue at this scope.

With \(Y=S^*S\), the integral \(Z=(I_h-Y)/p\) has eigenspace \(\ker S\) at \(1/p\), of trace \(h-\operatorname{rk} S\ge3h/10\) on the full construction.
This kernel excludes an affiliated inverse despite the identity reduction.
For the block upper triangular matrix with diagonal \(Y,Y\) and upper entry \(Z^n\), positive fibers have singular-value product \(t^2\) at \(Y=t>0\), while the zero fiber has sole positive singular value \(p^{-n}\).
Thus the omitted-zero logarithm is \(2\mathcal P(Y)-n(h-\operatorname{rk} S)\log p\), including a possible infinite negative term since the positive parts are bounded for fixed \(n\).
This disproves \(D\) without settling individual divergence or bounded-complexity lower bounds.
If \(G_p\) has \(\mathrm{SF}_+^\infty\), so does \(W_p\).
Otherwise the definition supplies a power of the base and a prime field witnessing failure of stable finiteness, with the domain and unit properties still valid.
That field's characteristic need not equal the prescribed prime.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C743 v1 proposal](../../claims/Yin_C_A0743_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0743_v1.md#statement) | All primes, fields, powers, groups, subgroup ranges, dimensions, order and stability equivalences, spectral assertions and alternative. |
| [Finding](#finding) | [Base](../../claims/Yin_C_A0743_v1.md#the-base-matrix) | Parameters, interpolation, closed walks, presentation, rank, diffuseness, units, logarithms and conditional separation. |
| [Finding](#finding) | [Right factor](../../claims/Yin_C_A0743_v1.md#the-right-factor-of-proposition-72) | Subgroup, diagonal normalization, degrees, projection and threshold. |
| [Finding](#finding) | [Legs](../../claims/Yin_C_A0743_v1.md#the-subgroups-from-the-legs) | Both graphs, images, path choices, widths and two module actions. |
| [Finding](#finding) | [MD26b U002](../literature/MD26b/Yin_U002.md#md26b-u002) | Proposition 2.1, Sections 4 and 5 at the scope above, Section 7.1 and the factorization in Section 7.3. |
| [Finding](#finding) | [C479 v1](../../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) | Group algebra identities at the original MD26b parameters. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#statement) | Finite relative presentation, left-orderable kernel, powers, stability, two differences, integral lift and spectral calculation. |
| [Finding](#finding) | [C742 v1](../../claims/Yin_C_A0742_v1.md#statement) | Parts 1 and 2 for unit weights, both module projections and both width regimes. |
| [Finding](#finding) | [C741 v1](../../claims/Yin_C_A0741_v1.md#statement) | Strict deficit without additional integral bounds, relative presentation and permanence. |
| [Finding](#finding) | [Gar21b](../../literature/pdf/Gar21b.pdf#page=12) | Slides 4 and 12 on unique products and trivial units, for attribution. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, signs, evaluation faithfulness, powers and conditional separation. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Omitted-zero logarithm, individual divergence and bounded complexity. |
