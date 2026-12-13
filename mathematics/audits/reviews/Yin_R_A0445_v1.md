---
author: Yin
---

# Independent review of complex nullities as rational combinations of integral nullities

## Finding

At 2026-12-13T22:08 UTC I reviewed the [initial C502 v1 candidate](../../claims/Yin_C_A0502_v1.md#decision-initial) of 2026-12-13T22:02 UTC for Yin.
The unfiltered Git blob hash was `26e65d7b42b44486d8e0b18355f72f277a75de2c`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope and review instructions without the proposer's dialogue, defenses or prior findings on C502.
I formed my initial findings from the candidate and the mathematical inputs before consulting the independent reviews of those inputs.

**Verdict.** The whole argument establishes both assertions for the class of all finite constructions specified in the statement.
The representation in (1) can depend on the input, whereas a single enumeration works for all inputs under the hypotheses of part 2.
This numerical result leaves the determinant bounds of [A0006](../../tasks/Yin_T_A0006_v2.md#contract) and the deletion question of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Regular closures and graphs

The involution on \(KJ\) stays in \(KJ\) by conjugation stability, and its positive definiteness is inherited from \(U(J)\).
The union of the finite stages is closed under relative inverses since each element already occurs at one stage.
Matrix regularity and uniqueness give the ambient relative inverse, also for rectangular matrices by adjoining zero blocks.
Every subgroup inclusion preserves these operations and the kernel traces by the identical representations on right cosets.
Thus each finite expression remains valid in the larger regular closure, with no assertion about descent to a subgroup.
In particular finite products realize finitely many scalars from (2) simultaneously, and the relative inverse of a nonzero scalar realizes its reciprocal.
This proves the field assertion even for an infinite family.

For \(y\in\operatorname{im}A^*\), the equation \(A^*(Ay-x)=0\) prescribes \(Ay\) as the range projection applied to \(x\).
On this initial support module \(A\) is bijective onto its image, so \(y\) is unique even if its auxiliary preimage under \(A^*\) is not.
Expanding the graphs of the entries and their adjoints therefore leaves a finite system over \(KJ\).
After imposing zero output, the coordinate map on the solution module has the required kernel of the original matrix as image.
Its own kernel is the solution module with those input coordinates zero.
Polar equivalence of the two supports of the coordinate map gives exactly the difference of the two trace dimensions.

### The finite rank sublevels

Polynomial linearization identifies kernels by the first coordinate, and padding a rectangular pencil changes the nullity by a constant.
For a square pencil of size \(h\), the evaluation argument of C488 bounds the sum of rank deficits on every finite list of distinct points by \(h\).
It uses only bounded coefficients, since spectral truncation gives an open set of near-maximizers supplying arbitrarily many distinct evaluation points.
Consequently each positive lower bound on the deficit leaves finitely many points, and the union for bounds \(1/n\) is countable.
Constant matrices have no nonempty proper sublevels.

For a cut \(\nu\ge c>\nu_0\) on the padded pencil, the points with \(\nu\ge(c+\nu_0)/2\) are finite.
Choose \(\ell/b\) strictly between \(c\) and the maximum of the midpoint and all listed values below \(c\).
Then \(b\nu>\ell\) includes equality at the original threshold.
The [free row formula](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) applies to each bounded specialization on the same successive free products, including groups with torsion.
After the first \(\ell\) rows the nullity is \(\eta:=\max(0,b\nu-\ell)\), so the adjoint has nullity \(\ell+\eta\).
The second \(\ell\) rows leave \(\eta\) in square size, and taking the adjoint back keeps the \(z\) dependence of the initial pencil.
There is no need to replace a starting group by a finitely generated subgroup.

Since \(B(a)\) has full rank, its relative inverse is its inverse.
Thus \(B(a)^{-1}B(z)=I-(z-a)T\) gives precisely the asserted nonzero eigenvalues.
Both tensor coordinates embed in the regular closure on \(J_1^2\).
In particular \(p=I-D^\dagger D\) and \(q=I-DD^\dagger\) already lie there as matrices.
The supplementary groups of C497 play no role.

I checked that [C497, (6)](../../claims/Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) concerns arbitrary affiliated matrices with finite nonempty eigenvalue set \(\Lambda\).
Write \(X:=T\otimes I\) in this calculation.
On equal-root chain pairs the commutator with the level operator puts \((f(X)-f(\lambda))\ker D\) in the image of \(D\) on that pair.
For a strict drop in the root dimension increments, the equal-length pair has a kernel antidiagonal of fixed positive dimension disjoint from the image on the truncation.
The trace tails for \(\ker D\) and \(\ker D^2\) control respectively the missed kernel and the extra intersection with the full image, since \(\ker D\cap\operatorname{im}D=D(\ker D^2)\).
This yields both implications without restrictions on coefficients or chain lengths.

For \(m:=|\Lambda|\), no nonzero polynomial of degree less than \(m\) vanishes on \(\Lambda\).
Thus the matrices \(B_j:=qX^jp\) for \(0\le j<m\) are independent and give a nonzero alternating tensor on separate matrix and group coordinates.
The common bounded left multiplier in C497 tests nonvanishing only, so it need not lie in the regular closure.
Replacing \(B_j\) by \(-qX^mp\) in the list isolates the corresponding polynomial coefficient \(c_j\).
Here \(v\) is a single affiliated entry and may have a kernel.
For its free conjugates \(v_i\), the rank of \(\sum_{i=1}^l v_i^*v_i\) is \(\min(1,l\operatorname{rk}v)\), including equality at one.
The mixed sum with \(c_jv_i\) in the second position equals \(c_j\) times this unit for sufficiently large \(l\), which recovers \(c_j\) within the permitted class.
After removing a possible zero root, the polynomial \(g\) has \(g(0)\ne0\).
Clearing the reciprocal substitution gives value one at \(a\) and leading coefficient \(g(0)\), so monic normalization introduces no new root.

### Descent and enumeration

On the circle, the kernel projections are the decreasing limits of the bounded resolvents \((I+nA(t)^*A(t))^{-1}\).
The group trace on the product integrates their fiber traces, and bounded convergence passes to the limit.
The countable exceptional set has Haar measure zero, giving the infimum even when the chosen point lies off the circle.

Any nongeneric point is algebraic over \(F_K\) because it is a root of the polynomial of its finite rank sublevel.
Its monic irreducible polynomial over \(F_K\) divides that polynomial.
Every conjugate therefore has rank at most that of the point.
A strictly smaller rank at one conjugate would give a second proper sublevel whose polynomial has the same irreducible factor, forcing the original point into that smaller sublevel.
Separability gives \(d\) distinct roots, and evaluation at them diagonalizes multiplication in the power basis by an invertible Vandermonde matrix.
The sum trace gives \(d\) times the original nullity, including \(d=1\).
Realizing the finitely many companion coefficients on a product and applying the graph calculation returns group-ring systems over \(K\).

At each subsequent step the coefficient field before eliminating a real parameter \(x\) is \(K(x)\), with \(K\) generated by the remaining parameters and \(\mathrm i\) over \(\mathbb Q\).
Any finitely many coefficients in \(K(x)\) admit a common polynomial denominator nonzero at the actual \(x\).
Multiplying the matrix by that scalar preserves its kernel there and supplies a polynomial matrix for the next application, even with algebraic relations among the parameters.
Each \(K\) is conjugation-stable, and the final parameter \(\mathrm i\) can be treated over \(\mathbb Q\).
This finite induction requires no uniform choice of the intermediate fields \(F_K\).

Adding zero columns adds exactly their number to nullity, and adding zero rows leaves it unchanged.
An integral zero matrix supplies the integer correction, including the input dimension for rank.
Common denominators and direct sums of the two signs give (1) on one finite product, with an identity block supplying zero nullity.
Direct products preserve torsion-freeness, and a cyclically reduced word of length at least two in a free product has reduced powers of unbounded length.
The division by \(d\) gives no integrality conclusion.

The finite construction trees, integral word matrices and positive denominators admit a single effective enumeration with repetitions.
Word equality, if needed, reduces recursively to the given oracle procedures by product coordinates and free product reduction.
For precision \(2^{-n}\), approximating each of the two integral nullities to \(2^{-n-1}\) suffices after subtraction and division by \(d\ge1\).
Every representation occurs without selecting one from a complex input or testing scalar membership.
The sequence may contain negative terms.

### Source coverage and limits

I found no missing substantive source input.
I used [R172 v2](Yin_R_A0172_v2.md#whole-finding) for the unchanged graph and inclusion facts, [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) for interpolation, [R395](Yin_R_A0395_v1.md#tensor-differences) for affiliated modules, chains and circle integration, and [R439](Yin_R_A0439_v1.md#finding) for the unchanged free row, tensor and scalar recovery steps.
I accept the recorded [JZ19 regularity input](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [CK14 free projection formula](../literature/CK14/Yin_U001.md#ck14-u001) at their inspected scopes without a fresh audit of the original source proofs.
The review covers the conditional enumeration argument and makes no assertion that the integral nullity algorithm exists for any particular starting family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0502_v1.md#decision-initial) | The dated candidate and all six declared dependencies at the inspected hash. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0502_v1.md#statement) | Both parts, all finite constructions, ranks and nullities, (1), torsion and the uniform oracle quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0502_v1.md#argument) | Whole proof including (2), finite sublevels, the two projections, field changes and enumeration. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse graphs over conjugation-stable coefficients and coordinate images on affiliated columns. |
| [Finding](#finding) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, positive definite involution, relative inverses, iteration and finite matrix regularity. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations, preservation of supports, inverses and trace, and inclusion of the resulting regular expressions. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The total loss estimate for bounded pencils and its use after polynomial linearization and padding. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Finite strict cut, (6), alternation, free conjugates and the reciprocal substitution with the regular closure in place of supplementary groups. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil) | Fiber nullities and Haar integration in (9) for the cyclic extension. |
