---
author: Yin
---
# Intertwiners of two-layer representations and the three-arrow test

## Finding

At 2026-12-26T14:46 UTC I independently reviewed the full statement and argument of [C1966 v1](../../claims/Yin_C_A1966_v1.md#decision-initial) for Yin.
I was a separate agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant contract and the applicable rules, without development discussions, defenses or prior verdicts on C1966.
I then checked the selected decisions and review coverage of its two direct dependencies.
I find the argument valid, including the quantifiers on the extension bases, the perturbation allowance and both examples.
The general length problem and deletion in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) remain outside this conclusion.

### Extension coefficients and ranks

Averaging a section separately for each generator preserves its projection to the identity.
The difference of the two sections changes by an arbitrary element of the sum of the two spaces of single-generator maps.
Taking complements on the simple factors commutes with adjoining the multiplicity matrices, so (3) uses exactly the remaining coefficients.
Each generator in (3) has the prescribed order relation and the free product imposes no further relation.

The radical quotient embeds into finitely many simple quotients, since intersections of kernels stabilize after finitely many strict drops.
Submodules and quotients of these sums are semisimple by the complement argument in C1940.
Composing a map to \(Y\) with the projection onto \(A_Y\) kills \(\operatorname{rad}X\).
The restriction to \(\operatorname{rad}X\) now maps into \(B_Y\), hence kills \(\operatorname{rad}^2 X\).
Precomposition with the quotient onto the resulting two layers is bijective on these Hom spaces and preserves image and rank.

For a filtration-preserving map the diagonal entries act on multiplicities by simplicity over \(\mathbb C\).
In the two splittings the off-diagonal entries are \(h\) and \(h+wL_X-L_Yz\).
Their difference belongs both to the chosen complement and to the removed sum, so it is zero.
This proves (4) in both directions, including independence of \(h\).
A rank-one multiplicity map from the source top to the target bottom has actual rank \(d_u\).
Thus common types there satisfy \(d_u\ge R\), bounding the dimension contributed by \(h\) by \((D/R)^2\).
When \(D>10/(\rho\delta)\), such a type cannot have multiplicity at least \(\delta D/8\) in both layers, which would give \(d_u\le 8/\delta<R\).
With \(h=0\) the rank equals precisely the weighted sum in (5).

### The weighted estimate

Completing a path to an alternating cycle with zero spaces leaves the old representations and morphisms intact.
In the repeated pair of assembled maps the first color preserves labels and the second advances the label and the position together.
Thus each offset gives a subrepresentation and offset zero splits off.
The finite rectangular pair of C1000 admits the same two basis changes at every position.
The shifted identities and the identity paired with a nilpotent Jordan block have path graphs, including the isolated rectangular endpoint cases.
Every edge of a path determines its lift uniquely in either direction, so the lifted copies are disjoint.
Collecting the two colors of a single lift gives the original indecomposable block, and any nontrivial splitting would survive this operation.

For an indecomposable summand of the original representation, the composites through the enlarged pieces sum to its identity.
A noninvertible endomorphism has only eigenvalue zero, since its generalized eigenspaces across the vertices split the representation.
Such endomorphisms cannot all sum to the identity by trace over \(\mathbb C\).
An invertible composite therefore gives a split inclusion into one piece.
This recovers a whole lifted path or a summand on which every edge is invertible.
In the latter case transporting bases along the cycle minus one edge leaves a single invertible matrix up to similarity.
More than one Jordan block would split the summand.
The diagonal entries of the one block complete the cycles and its adjacent entries give just one link per neighboring pair.
This description applies also to the cycle of two parallel arrows.

In a list of total weight \(W\), two consecutive greedy groups weigh at least \(R\) together, even with a singleton of weight at least \(R\).
Each group enters at most two such sums, bounding the number of cuts by \(2W/R\).
Deleting only top coordinates keeps a subrepresentation and removes every chosen crossing.
For cycles lighter than \(R\) the groups can consist of whole cycles.
Otherwise deleting the distinguished top coordinate of each cycle removes all links and opens every cycle at cost at most \(W/R\), before at most \(2W/R\) further path cuts.
Thus at most \(3D/R\) rows must vanish, each costing at most \(D\) scalar conditions.
Projection onto any surviving component lighter than \(R\), followed by inclusion, would give a forbidden map if nonzero.
At most \(D/R\) heavy isolated coordinates remain, each receiving at most \(D/R\) parameters.
This gives (6) for \(R\ge1\) and then (2) on adding the contribution of \(h\).
For \(R<1\) the ambient dimension bound \(D^2\) suffices.

### Restrictions, perturbations and size

On the solution space the two sides of each discarded equation already agree, so the cost of making both zero is bounded by the smaller image dimension in (8).
Factoring \(w_v\) through the quotient by the discarded images and restricting the codomain of \(z_u\) to the intersection of discarded kernels preserves rank.
Lifting by the quotient maps and inclusions restores every equation, so the new space is the full morphism space required in (6).
This includes discarding zero target arrows for free.

For a perturbation the two left annihilation conditions cost at most \(eD\).
The sum of submodules of the changed representation in the common kernel gives exactly the target for the surviving maps, since the two actions agree there.
Its intersection with the changed bottom and its image in the changed top are semisimple.
Both layer maps of the inclusion are injective, so (4) forces each absent target arrow to vanish in the submodule.
The original rank bound still applies there.
Ordinary transposition reverses the equations, preserves ranks and, after reversing the layers, sends the section difference to \(-L^{\mathsf T}\).
The transposed simple modules are simple by annihilators and the transposed complements give the reversed arrows.

For any common extension bases, vanishing on vertices with a small multiplicity costs at most \(2\epsilon D^2\), where \(\epsilon=\delta/8\).
Zero extension at these vertices together with the preceding restrictions and quotients gives the full remaining system.
Before quotienting, the retained source multiplicities give total vertex weight at most \(1/\epsilon\).
The product of top and bottom weight sums therefore bounds the number of arrows by \(1/(4\epsilon^2)\).
Removing arrows with either original rank below \(\delta\epsilon^2D\) costs at most \(\delta D^2/4\), since neither restriction nor quotient raises rank.
Degree at most two would now give at most \(\delta D^2/2+5D/\rho<\delta D^2\).
This forces the three incident arrows with both ranks at least \(\delta^3D/64\).

For \(e\le\delta D/2\), one off-diagonal comparison at the perturbed target gives \(\delta D^2/2\le5D/\rho\), hence \(D\le10/(\rho\delta)\).
For equal square sizes, each diagonal injective system admits a nonzero minor of order \(D^2\).
Its polynomial vanishes at every other source by the positive off-diagonal dimension.
Evaluation proves independence, and monomials of degree at most \(D^2\) in \(2D^2\) variables give the stated binomial bound.

### Examples and input scope

The product \(st\) cycles \(1,4,3,5,2\) in that order.
The supports of the two indicated stabilizer cycles overlap and cover the four letters other than \(2\).
Double transitivity makes every commuting projection scalar on the zero-sum subspace, proving simplicity.
Twisting by \(\omega\) changes the \(t\)-multiplicities from \((2,1,1)\) to \((1,2,1)\).
The single-generator dimensions are \(8,5\) with zero intersection, leaving three directions.
For a simple submodule projecting nontrivially onto a simple summand of the top, (4) would give \(cz=0\) despite \(z\ne0\).
For a simple quotient detecting the bottom it would give \(cw=0\) despite \(w\ne0\).
Thus for \(c>0\) the bottom is both the sum of the simple submodules and the radical.
All intertwiners preserve the bottom, \(h=0\) by the distinct simple types, and the first equation identifies both multiplicity maps.
The other two equations recover exactly the input pair equations.
Rank and size both multiply by eight while Hom dimension is unchanged, giving the factor \(1/64\).
Continuity at the finite-image unitary pair permits a single positive \(c\) for each finite list.

For the order pairs constructed in C1940 the involution eigenspaces have dimensions \(D/3,2D/3\).
When the coefficient of the order-three matrix is nonzero, at most two of its three eigenvalues make the resulting scalar plus involution singular.
The remaining eigenspace has dimension \(D/3\), giving the required pencil rank in every extension basis.
This last rank assertion uses the specific reduction.
The embedding itself works for arbitrary pairs.

In the two-arrow example the recursions determine both maps by multiplication by \(z(1)\), of degree at most \(m\) from \(z(x^{m-1})\).
Each nonzero multiplier is injective, giving \(m+1\) parameters and rank \(4(2m+1)\).
The opposite signs give disjoint spectra \(\{1,\omega^5\}\) and \(\{-1,-\omega^5\}\) for \((st)^5\).
Padding by \(8m\) trivial summands adds no maps to targets with only four-dimensional simple submodules.
Reversing the source order therefore gives the stated zero diagonal and ranks above \(D/2\) at both off-diagonal positions, with vanishing normalized gap as \(m\) grows.

The selected findings for C1940 and C1000 cover the unchanged reduction and finite classification used here.
For the latter I checked the block conventions against the [recorded source inspection](../literature/FRS14/readme.md#yin) of FRS14, arXiv v2, Section 1.1, equations (1)–(3).
Reversing bases accounts for the shift and Jordan conventions.
The local argument in C1000 supplies the classification, with the finite chain and endomorphism computations of C998.
I found no missing source input at these interfaces and did not re-audit the external proof or the analytic results of C1000.
C541 supplies only the context for the tensor comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1966 v1 initial decision](../../claims/Yin_C_A1966_v1.md#decision-initial) | Fixed selection of the statement, argument, dependencies and comparison. |
| [Finding](#finding) | [C1966 v1 statement](../../claims/Yin_C_A1966_v1.md#statement) | All assumptions, degree and rank quantifiers, perturbations on either side, array bounds, embedding and sharp order. |
| [Finding](#finding) | [C1966 v1 argument](../../claims/Yin_C_A1966_v1.md#argument) | Whole argument from the extension splittings through the weighted estimate, restrictions, thresholds and both examples. |
| [Finding](#finding) | [C1940 v1 selected decision](../../claims/Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order-pair construction, individual ranks, scalar plane restriction, complements and perturbations. |
| [Finding](#finding) | [C1940 v1 order pairs](../../claims/Yin_C_A1940_v1.md#three-common-coordinates) | Sizes, relative ranks, normalized gaps and ordinary transpose convention. |
| [Finding](#finding) | [C1940 v1 order construction](../../claims/Yin_C_A1940_v1.md#imposing-the-two-orders) | Amplifications, ranks of nonzero blocks and eigenspace dimensions. |
| [Finding](#finding) | [C1940 v1 plane bound](../../claims/Yin_C_A1940_v1.md#restriction-to-a-scalar-subspace-in-three-coordinates) | Rank of every nontrivial scalar pencil of the constructed pairs. |
| [Finding](#finding) | [C1940 v1 perturbation](../../claims/Yin_C_A1940_v1.md#distance-in-rank-to-completely-reducible-pairs) | Common kernel argument and semisimple submodules and quotients. |
| [Finding](#finding) | [R1907 v1 finding](Yin_R_A1907_v1.md#finding) | Independent coverage of the C1940 inputs at the preceding scopes. |
| [Finding](#finding) | [C1000 v1 selected decision](../../claims/Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Classification of finite rectangular pairs only. |
| [Finding](#finding) | [C1000 v1 blocks](../../claims/Yin_C_A1000_v1.md#the-calculation-on-blocks) | Singular, nilpotent and invertible blocks, including zero-dimensional endpoints. |
| [Finding](#finding) | [C1000 v1 finite classification](../../claims/Yin_C_A1000_v1.md#the-finite-labels-and-multiplicities) | Exhaustion by polynomial chains, duality and the square regular case. |
| [Finding](#finding) | [C998 v1 chains](../../claims/Yin_C_A0998_v1.md#reading-the-two-differences) | Endomorphisms and chain computation used in the finite classification. |
| [Finding](#finding) | [FRS14 source inspection](../literature/FRS14/readme.md#yin) | Identification and conventions of the classical Kronecker list. |
| [Finding](#finding) | [R958 v1 finding](Yin_R_A0958_v1.md#finding) | Independent coverage of the finite classification in C1000. |
| [Finding](#finding) | [C541 v1 comparison](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison only, with no logical premise imported. |
| [Finding](#finding) | [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of this finite-dimensional result relative to the deletion question. |
