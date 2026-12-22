---
author: Yin
---

# Independent review of the commutator lift and simultaneous subgroup restrictions

## Finding

At 2026-12-22T23:53 UTC I independently reviewed for Yin the [initial C1331 v1](../../claims/Yin_C_A1331_v1.md#decision-initial) registered at 2026-12-22T23:49 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the statement, argument, necessary dependencies, applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed my findings on the proof before consulting the independent reviews of the inputs.
I received no development dialogue, author defense or earlier review of this claim.

**The full argument proves the statement.**
For each admissible profile and each fixed number of lifts, one representation suffices for all finite lists by changing the marking.
The nonregular trace and the moving witnesses leave the lower bounds for the regular trace in A0006 outside this conclusion.
I make no Task completion assessment.

### The trace and the marked group algebra

The finite free products have consistent moments on inclusion, hence consistent trace Hilbert spaces.
On their union the right actions commute with the left actions and have cyclic trace vector, so the vector separates the von Neumann algebra of the left actions.
The vector state is normal and the trace identity extends separately in the two bounded arguments.
The shift of copies preserves all moments.

For the substitution \(a_i\mapsto u_i a_i\), the two orientations of consecutive inverse letters separated by a centered coefficient \(c\) retain \(c\) or \(u_i^*cu_i\) between them.
Both are centered, even when the \(u_i\) have arbitrary relations in the algebra of the copies.
No inverse neighbors occur inside a reduced word.
Thus on expanding the other coefficients, each surviving block of letters is a nonempty reduced word in free Haar unitaries.
Its trace is zero and freeness kills the alternating centered product, also when scalar endpoints disappear.
This checks the Haar law and freeness from the copies together.
The copies and new letters recover the original letters, so the moment identification in C1299 is onto.
Composing in the specified order gives (2).

On the discrete coordinate, powers of \(t\) take the trace vector at zero to the trace vector at the corresponding integer.
The left action of \(M\) then spans a dense subspace in each fiber.
For two Laurent monomials only opposite exponents contribute, and
\(\tau(f\alpha^n(g))=\tau(g\alpha^{-n}(f))\) by traciality and invariance.
This gives a normal tracial vector state by the same continuity argument.
If \(A\) kills its cyclic vector, \(\tau(B^*A^*AB)\leq\|B\|^2\tau(A^*A)=0\) for every bounded \(B\) in the algebra, giving faithfulness.
In particular \(t a_i t^{-1}a_i^{-1}=w_{i,0}\).

In the free kernel of the exponent map, put \(d_{i,j}=b_{i,j+1}b_{i,j}^{-1}\).
The recursions \(b_{i,j+1}=d_{i,j}b_{i,j}\) and \(b_{i,j}=d_{i,j}^{-1}b_{i,j+1}\) give inverse changes of generators from the origin in both directions.
Together with the shift presentation this proves the basis assertion and injectivity of (1).
The images of the \(d_{i,j}\) are \(w_{i,j}\) for all integers \(j\).
Consequently the restriction via (1) is precisely the original copy at zero.

Each kernel group algebra element and each finite matrix uses finitely many free factors.
The centered tensor decomposition of C1330 embeds the algebraic free product of the faithful factor algebras, since inner products on matching reduced tensors factor and distinct patterns are orthogonal.
For the trace support, expand the zero trace of the product of centered syllables of a reduced alternating word.
A nonzero original trace forces a term deleting at least one syllable with all deleted traces nonzero and with remaining product of nonzero trace.
In the quotient by the normal closure of the carrying subgroups the deletion changes nothing.
Reduction and induction apply also to a single syllable or an empty remainder.
The Haar factor contributes only the identity, and the other carrying subgroups are \(t^j\psi(N)t^{-j}\).
Together with vanishing at nonzero exponent this gives the asserted normal closure in the full group.
Killing \(t\) kills \(\psi(F_m)\), and \(\psi(F_m^{(d)})\subset F_{m+1}^{(d+1)}\) by (1) and induction.
Normality of each derived subgroup permits passing to the normal closure.

### All matrix ranks

For the rank transfer in C1330, the added unit pivots and the identity block in the two-row reduction contribute known integers to the summed rank.
The two positive Gram matrices are free over the complex matrix algebra of the stack's input width by entrywise centering.
For a projection \(p\) there, the nullity of \(L_i\) restricted to \(p\) is \(\operatorname{Tr}p-\operatorname{rk}(L_i p)\).
Thus C515 (2) maximizes \(\operatorname{Tr}p-\sum_i\operatorname{rk}(L_i p)\) over the same projections in every realization.
Each term is fixed by the marked complex factor ranks and integral under the hypotheses.
For a Haar generator the generic Laurent minor computes the rank off a finite set, with the zero case immediate.
This gives integral, determined kernel ranks for rectangular matrices of every finite size.

For a defined scalar expression \(bA^{-1}c\), the border with last row \((-b,0)\) and last column above zero equal to \(c\) adds the rank of the expression to that of \(A\).
The block formulas in C1330 thus detect zero, equality by subtraction and every next inversion by the original ranks.
A nonzero scalar has rank one and is an affiliated unit.
The resulting marked division ring \(E\) is mapped onto itself by \(\alpha\) and its inverse, since both act on the kernel group algebra by the shift presentation.
The marked identification for equal input ranks intertwines these actions on generators and hence throughout \(E\).

For a nonzero formal Laurent sum, the diagonal circle unitaries fix the copy of \(M\), its affiliated operators and the trace vector.
They multiply \(t^n\) by \(z^n\), giving constant kernel trace on the circle.
The extreme terms need no combination of coefficients.
After removing the lowest scalar power the leading coefficient is a nonzero element of \(E\) times a shift, so normalization on the left preserves the right kernel.
Degree zero already gives a unit.
For degree \(h>0\), the column \((v,zv,\ldots,z^{h-1}v)^{\mathsf T}\) embeds each right kernel in the companion eigenspace at \(z\).
The interpolation polynomials use central complex scalars, so they separate any finite family of these images without requiring commutativity of \(E\).
The combined column map is injective on the direct sum of the kernel modules.
Its initial support there has trace equal to the sum of their nullities and its final support has trace at most \(h\).
Indeed polar decomposition and the spectral inverse on the support identify the affiliated kernel and image with the complementary initial and the final projection modules, respectively.
Arbitrarily many distinct circle points force constant nullity zero.
Finiteness and faithfulness now give an affiliated unit and hence injectivity of the formal sum representation.

Moving coefficients through the shifts makes the interval of exponents \([-n,n]\) a right space of dimension \(2n+1\) over \(E\).
Left multiplication by either nonzero sum is injective and right linear.
For a fixed support enlargement \(C\), \(2(2n+1)>2(n+C)+1\) eventually, so the two images meet nontrivially.
The resulting common right multiples permit common denominators and the rule \(B^{-1}C'=UV^{-1}\) when \(BU=C'V\ne0\).
Equality of fractions therefore reduces to equality in the marked Laurent ring.
This proves invariance of the marked fraction ring.
Elimination over it preserves the actual summed rank by the affiliated kernel and image identities and leaves an identity block and zeros.
Thus the full group algebra embeds and all its complex matrix ranks have the stated integrality and dependence.

### The simultaneous projection

The finite union of generator loops in each coset graph carries every reduced subgroup word, since reduction simply erases backtracking.
For a positive word the path map is a partial injection.
If a power longer than the total number of vertices is defined at a vertex, iterating the map repeats a vertex and injectivity puts the starting vertex on the cycle.
Conversely every cycle permits all powers.

The minimizing positive basis exists because the old basis is eligible and the counts are nonnegative integers.
Replacing a different member \(b\) by \(a^D b\) has inverse substitution using \(a^{-D}\).
Positivity ensures that a path for the replacement really begins with the entire path for \(a^D\).
Its cyclic vertices are consequently contained in \(S\), and minimality for the new distinguished member forces equality.
Since \(a^D\) permutes \(S\), so does \(b\).
In the full coset actions the whole basis would then permute \(S\), impossible for a nonempty finite set in a disjoint union of infinite transitive orbits.
A conjugate of a nonzero power in a listed subgroup would, upon taking powers and inverting if necessary, leave arbitrarily long runs of complete positive copies of \(a\) after at most \(2|g|\) letters of cancellation.
This contradicts \(S=\varnothing\).
Rebuilding the finite graphs in this basis therefore gives a common run bound \(K\) for both signs.

Rank at least three supplies distinct \(a,b,t\).
Writing \(c=a^D b a^D\) with \(D>K\), the change \(t\mapsto tc^{-1}\) fixing the other letters is invertible, and (3) kills that new member and fixes the rest.
For an intervening word containing another letter, the end runs absorbed on either side leave at least \(D-K\) letters of each new run.
The interior remains reduced between them.
For a pure run \(a^j\), equal signs leave absolute exponent at least \(2D-K\) and opposite signs leave \(j\ne0\) by reduction.
The two outer ends can consume at most \(K\) letters of the adjacent new run.
Thus every substituted middle \(b^{\pm1}\) survives, and a word with no substitution already survives.
This proves injectivity separately on every subgroup, including trivial subgroups, with the empty list imposing no condition.

### Iteration and witnesses

C1330 supplies one common marking of \(F_{50}\) for the ranks and two fixed integral matrices across all admissible \(\phi\).
The five unitaries in C1329 recover \(X,Y\) over the rationals using the fifth for \(i\).
The uniformly invertible denominators and the estimate C1192 (3) give the two injective borders of C1330 with costs differing from those of the contractions by bounded amounts.
Both \(\phi(T)\) and \(T/\phi(T)\) diverge, so the stated orders imply logarithmic integral \(-\infty\) in each case.
The power series in C1330 (4) has constant term \(1/2\), giving the required nonidentity element.

Starting at \(N=F_{50}\), each lift adds one generator and increases the guaranteed derived depth by one.
The trace-preserving normal inclusion at zero preserves spectral laws, rational inversions and the nonzero scalar commutation relation \(XY=YX/2\).
The substitutions are fixed injections, so they preserve integral coefficients, sizes and absolute coefficient sums.

Let \(P\) be the projection from (3) and \(Q\) the last lift's projection.
A basis bijection \(\beta\) taking the killed member for \(P\) to the killed member for \(Q\) takes \(\ker P\) onto \(\ker Q\).
Thus for \(1\ne h\) in any listed subgroup, \(\beta(h)\notin\ker Q\).
Precomposition with \(\beta\) gives the regular trace there, independently of \(\phi\).
The derived series is characteristic and applying \(\beta^{-1}\) to the witnesses restores their original evaluations, including the element of trace \(1/2\).
This also preserves each entry's absolute coefficient sum.
An omitted basis letter gives an infinite cyclic quotient killing a proper sublist, and a cyclic subgroup has infinite-index image in the abelianization.
Thus all proper sublists and all cyclic tests from a finite ball fit a finite list.
Finite generating tuples form a countable set, so exhausting the subgroups by increasing finite lists gives eventual exact agreement on each entire subgroup in one orbit for fixed \(k,\phi\).

### Sources and limits

I found the source coverage adequate at the uses checked.
I used [R1250](Yin_R_A1250_v1.md#finding) for C1299 and the [normal inclusions of C1279](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal), and [R1283](Yin_R_A1283_v1.md#finding) for the unchanged C1330 inputs.
I checked the [GY19 inspection](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra), arXiv v1, Appendix A, pp. 30–32.
With scalar base, the expectations to the factors preserve the product state, so bimodularity puts each factor in its centralizer and generation gives traciality.
The construction requires no separability assumption.

For C515 (2) I checked [R458](Yin_R_A0458_v1.md#finding), [C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) and [R20 v13](Yin_R_A0020_v13.md#whole-finding) against the [BBL21 boundary hypotheses](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) and [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint), arXiv v2, pp. 6–8.
For the joint kernel \(p_0\) and \(q=s(E(p_0))\), the enlarged meet \(p_0+I-q\) has invertible expectation by finite dimensionality, even when \(p_0=0\).
This is the bounded-inverse case of the cited calculation.
For the support conventions I checked [R340](Yin_R_A0340_v1.md#whole-finding) and the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), pp. 476–481.
The polar decomposition argument above applies in the present finite tracial algebra.

I checked the relevant scopes of [R1281](Yin_R_A1281_v1.md#finding), [R1282](Yin_R_A1282_v1.md#finding) and [R1143](Yin_R_A1143_v1.md#finding) for the original shifts, ranks, growth orders and coordinate changes.
The circle and fraction arguments over noncommuting coefficients and the simultaneous projection were checked directly here.
I accepted the external statements at their recorded scopes without re-auditing the original proofs.
The comparison with SS15 in C1330 supplies no premise here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1331 v1 statement](../../claims/Yin_C_A1331_v1.md#statement) | All hypotheses and conclusions, including the two rank assertions, derived depth, simultaneous restriction, orbit and quantifiers on witnesses. |
| [Finding](#finding) | [C1331 v1 argument](../../claims/Yin_C_A1331_v1.md#argument) | Whole proof, equations (1)–(3), both algebra embeddings, trace support, all matrix ranks, projection, iteration and transport. |
| [Finding](#finding) | [C1299 v1](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Scalar free products and normal identification by moments. |
| [Finding](#finding) | [C1330 v1 ranks](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Algebraic injectivity, integral and determined rectangular ranks and marked scalar inversions. |
| [Finding](#finding) | [C1329 v1 shifts](../../claims/Yin_C_A1329_v1.md#finite-sums-of-shifts) | Circle action and companion kernel argument for the noncommutative extension. |
| [Finding](#finding) | [C1329 v1 fractions](../../claims/Yin_C_A1329_v1.md#a-common-division-ring) | Common right multiples, equality of fractions, ranks and the original five unitaries. |
| [Finding](#finding) | [C1330 v1 witnesses](../../claims/Yin_C_A1330_v1.md#fixed-integral-witnesses) | Faithful starting algebra, rational recovery, fixed integral borders and the logarithmic estimates. |
| [Finding](#finding) | [C1330 v1 rates](../../claims/Yin_C_A1330_v1.md#a-consequence-for-two-integral-matrices) | Both orders in (2), summed trace and common markings across profiles. |
| [Finding](#finding) | [C1330 v1 generators](../../claims/Yin_C_A1330_v1.md#a-list-with-independent-short-products) | Trace of the nonidentity generator in (4). |
| [Finding](#finding) | [C1328 v1 profiles](../../claims/Yin_C_A1328_v1.md#statement) | Admissibility and divergence of both target functions. |
| [Finding](#finding) | [C1328 v1 shifts](../../claims/Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) | Faithful tracial vector state and original realization. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Nullity formula (2) on the amplified scalar base. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Linearization and kernels, images and ranks on affiliated columns. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Estimate (3) in the bounded changes of coordinates of the original borders. |
