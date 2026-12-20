---
author: Yin
---

# Sharp width two for an extreme reduced graph rank

## Finding

At 2026-12-20T16:55 UTC I independently reviewed for Yin the entire statement and argument of [C989 v1 registered at 2026-12-20T16:51 UTC](../../claims/Yin_C_A0989_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed proposal, its named inputs, the applicable rules and the human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the proposal and necessary mathematics before consulting the review records of the dependencies.
I received no development discussion, author defense or prior verdict on C989.

The full claim holds for every \(0<\alpha<1\) and every integer \(k\ge1\).
The fractional value occurs for a different tracial law on the same group algebra.
The vertex restrictions agree with the regular ones in all matrix ranks, while their traces differ.
This is a separation result within A0009 and leaves the regular group calculation integral.

### The two canonical rank comparisons

Both presentations of \(G\) have just the two commuting relations with \(x\) on \(u,v\).
The two factors of \(G_0*\langle z\rangle\) are torsion-free, and a cyclically reduced word using both has powers of strictly increasing reduced length.
The map \(G_m\to\mathbb Z^2\) sending \(u,v\) to the same basis vector and \(x\) to the other detects each vertex and sends \(h\) to \(m\) times the first vector.
The common subgroup in (1) is therefore embedded.

In the regular abelian models, successive one-variable polynomial tests give full support to each nonzero Laurent polynomial.
The scalar regular closure is the rational function field, already rank closed since distinct elements have distance one.
The rotations used in the proof preserve the trace and fix the entire analytic edge algebra.
They preserve the objective of C932 for any analytic input projection over the edge and carry its largest maximizing projection to itself, including at ties.
For finite rotations the basis by exponents modulo \(m\) puts each invariant entry in the edge field.
For all rotations the Laurent series at zero has only its constant coefficient.
The edge trials are a subset of the vertex trials with unchanged intersection dimensions, so the largest maximizing projections agree.
This gives zero gains on both ends, also on the identity leaf where the two conditioning rings coincide.
C987 and the lattice assertion of C983 thus give greatestness and integrality on \(G_0\) and every \(G_m\), with the canonical reduced traces of C839.

The regular law on \(G\) is the scalar free product law by reduced words.
C977 gives integrality and greatestness with the restriction on \(G_0\) fixed.
Any competitor with the two vertex ranks in the statement restricts to a rank on \(G_0\) bounded above by its regular rank.
The scalar pullback is fixed by elimination, so C983 applied to the single scalar loop for \(z\) gives the needed inequality also when that restriction varies.

### Finite observations

The kernel of \(G_m\to C_m*C_m\) is the normal closure of \(x,h\), equal to their subgroup by centrality.
The preceding abelian map separates its nonidentity elements after suitable finite reduction.
For a nonidentity image in the free product the two finite lists of full generator cycles along the regular path lie in one finite union.
For each generator its own cycles are disjoint and can be completed by fixed points on that union.
The resulting permutations have orders dividing \(m\) and preserve every forward and inverse step along the path, whose endpoints differ.
These finite representations separate all nonidentity elements.
A nonempty reduced word in \(u,v\) of length less than \(m\) has every nonzero syllable exponent of absolute value less than \(m\).
Its image survives in the cyclic free product, and \(x\) alone is detected by the abelian map.
Thus relations on each fixed ball eventually agree, and separation descends to a finite quotient for each nonidentity element of \(G_0\) as well.
Products of finitely many quotients give the sofic models by the regular action, with every site correct on the tested ball.

C974 part 3 applies with three marked generators and denominator one.
In particular its coefficient supremum precedes the comparison with the integer spacing.
For the final group, expand every entry with a slot for each word through length \(k\).
The C977 calculation uses boundedly many coordinates depending only on \(k\), with a unit pivot even for multiplication by \(z^{-1}\).
In the resulting pencil \(Y_0+Y_1(I_b\otimes z)\), the C976 trials use \([Y_0\ Y_1](e_V\oplus e_V)\).
Multiplication by these scalar projections changes neither the size bound nor the old word support bound.
There are finitely many required shapes and supports.
One \(m>k\) therefore suffices for every trial and every input matrix by C974 and (2) of C989.
The minima agree and the same integer shift is removed.
Likewise scalar free centering only multiplies old words of total length at most the initial length, so the old moment agreement extends through length \(k\).

### The represented law and its rank

The excluded split points for \(E\) form a countable set, even for rational \(\alpha\).
On each interval the surviving nonconstant powers of \(s_i r\) integrate to zero because \(h\) runs once around the circle.
On the complement both generators are Haar.
The edge contains the interval projections and the scalar multipliers, so centering the original abelian vertices over \(D\) is fiberwise centering.
The two group free products give alternating vanishing there.
Short words with nonempty reduced \(u,v\) part have zero fiber trace by the syllable test.
For the remaining words the integral uses the full Haar parameter \(x\).

For each fixed rectangular matrix separately the Laurent parameters can be cleared by a scalar monomial invertible on the tested sets.
C128 applies to bounded coefficients in the fixed group von Neumann algebra on each component.
The exceptional subvarieties are null for the independent Haar parameters by successive integration.
On either interval distinct Laurent monomials have distinct frequencies \(j+l/(am)\), since \(a\) is irrational.
The Vandermonde determinant for these frequencies gives a nonzero analytic function for every nonzero Laurent polynomial, so the countable exceptional union is null there too.
On the complement one variable suffices.
Bounded increasing support approximants justify integration of the ranks, without a common exceptional set for all matrices.
Independent Haar parameters give exactly the regular law of \(G_m\) since the only surviving group terms before integration are \(x^j h^l\) with scalar values \(x^j r^{ml}\).
The analogous one-variable law on the free pair gives the regular law of \(G_0\).
This verifies (2), and the positive regular weight forces every nonzero group-ring element of \(G_0\) to have positive rank.

The scalar free product preserves algebraic injectivity by the positive definite inner products on alternating centered tensors in C977.
That argument for bounded coefficients requires no factor hypothesis.
Both abelian ranks are regular by restriction of (2), so C977 gives the same greatest rank as the regular law on the enlarged first vertex.
In both vertices the power expectation \(1_Eh\) differs from zero, detectable against a Laurent monomial in \(x\) by completeness of the Fourier characters.

For the enlarged first vertex, a reduced word containing \(z\) has zero expectation onto the whole old algebra by testing against an arbitrary old coefficient and using scalar freeness.
In a product alternating with centered second-vertex letters, two successive powers from different such words enclose a block with at least one centered second-vertex letter.
Splitting its two optional first-vertex endpoints over \(D\) and absorbing the resulting \(D\) factors leaves centered alternating words, hence a block of scalar mean zero.
Within a single word the separating coefficients already have scalar mean zero.
Left multiplication by \(d\in D\) changes only the outside coefficient, so scalar freeness gives zero pairing for every \(d\), including the case of one power.
Separate normality extends this calculation from the centered spans.
This proves the asserted amalgamated law for the actual traces.

C977 identifies the full rank with the greatest extension of (2) by the free unit.
C988 applies over \(\mathbb C\) with no countability condition for extremality.
Its saturated rational threshold inequalities force both components of any proper decomposition to restrict to (2), after which greatestness forces equality everywhere.
The additive group stays within \(\mathbb Z+\alpha\mathbb Z\) by C977.
The kernel of \(u^m-v^m\) is exactly \(1_E\) because \(v^{-m}u^m\) is Haar on the complement, as it is in the regular model.
Thus the ranks include \(1\) and \(1-\alpha\), giving the asserted group and both nullities.

### Equality at both steps

The kernel projection of \(T\) before adjoining \(z\) is
\[
             p=\tfrac12 1_E
                   \begin{pmatrix}1&\bar h\\ h&1\end{pmatrix}.
\]
Normal trace-preserving inclusion preserves this spectral projection.
It has summed trace \(\alpha\), lies over \(D\) and hence is the least optimizer by C981 (4).
The canonical rank is two by the regular nullity calculation and is the greatest rank with these vertex restrictions.
The reduced rank is \(2-\alpha\).

Every nonvertical rational edge line has slope in \(\mathbb C(x)\), which cannot equal \(r^m\) on a set of positive measure in either interval by the same frequency calculation after clearing the denominator.
The vertical line also has zero meet with \(p\).
Thus the trial values in dimensions zero, one and two are \(0,-t,\alpha-2t\).
At a vertex the graph projection \(q\) of the corresponding power has dimension one and contains \(p\).
The regular-expression dimension formula of C837 and rank continuity give integrality on the vertex rank closure from the represented group-ring ranks alone.
Two distinct dimension-one trials containing \(p\) would have a meet of positive integral dimension, forcing equality.
The best values are now \(0,\alpha-t,\alpha-2t\).
For \(t>0\) the largest edge cut is \(I_2\) through \(\alpha/2\) and zero thereafter, and the largest vertex cut is \(q\) through \(\alpha\) and zero thereafter.
This includes the upper endpoint ties in C984.
The difference has rank one on each of \((0,\alpha/2]\) and \((\alpha/2,\alpha]\), zero above.
At each incidence the integral is \(\alpha\), and the conditional operators \((\alpha/2)I_2,\alpha q\) give gain \(\alpha^2/2\).
Consequently both half-sums in C987 (3) equal the rank difference \(\alpha\).

### Source coverage

I found no unresolved source use.
I checked the pertinent arguments and used the unchanged coverage of [R939](Yin_R_A0939_v1.md#finding), [R945](Yin_R_A0945_v1.md#finding), [R890](Yin_R_A0890_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding) and [R793](Yin_R_A0793_v1.md#finding) for the graph and conditioning inputs.
I used [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support), [R932](Yin_R_A0932_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding) and [R946](Yin_R_A0946_v1.md#finding) at the scalar parameter, approximation and free extension interfaces.
For fixed complex matrices I accepted [JZ19, Section 6.3 and Theorem 10.1](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) at the recorded inspection depth with the [C2 correction](../../claims/Yin_C_A0002_v1.md#source-corrections-and-scope).
Uniformity uses the project argument in C974 with C972 and C958.
I did not re-audit the original external proofs.
C834 supplies only the complementary comparison with regular vertex traces and bounded alternation.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0989_v1.md#statement) | Entire marked group and tracial assertion, all parameters and finite tests, both rank comparisons, extremality, additive group and both sharpness claims. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0989_v1.md#argument) | Whole proof including the auxiliary groups, models, generic integration, free adjoining, centered products, uniformity and both incidence computations. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#decision-reviewed-incidence) | Least analytic optimizer and kernel support on the single edge. |
| [Finding](#finding) | [C987](../../claims/Yin_C_A0987_v1.md#decision-reviewed-incidence-defect) | Both ranks, the identity leaf, rank closure integrality and both bounds with summed traces. |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#conditional-dimensions) | Largest maximizing projections and intersection dimensions. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank, linearization, lattice and monotonicity with the scalar edge fixed. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Common coefficient comparison on finite supports with denominator one. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic ranks for polynomial matrices with bounded coefficients in one or two scalar parameters. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Canonical group law and reduced tracial product with its conditional expectations. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) | Scalar trials at a free Haar letter over arbitrary tracial coefficients. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Free greatest rank, unit pivots, bounded injectivity and additive rank group. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | One free unit and extremality among all normalized Sylvester matrix ranks. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) | Comparison of the trace and alternation requirements only. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#conditional-spectral-projections) | Closed upper cuts and the two second moments for an event projection. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular-expression graphs and dimensions by projected equations. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#the-extension) | Stack comparison used by the threshold tests and graph construction. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#a-pointwise-criterion) | Moving coefficients with the fixed regular tuple as target. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#a-uniform-test) | Ranks of bounded word templates with both signs listed. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Fixed complex matrices, free cofinite orbits and the one-orbit normalization. |
| [Finding](#finding) | [C2](../../claims/Yin_C_A0002_v1.md#source-corrections-and-scope) | Distinct parameters and full tensor codomain in the retained source correction. |
