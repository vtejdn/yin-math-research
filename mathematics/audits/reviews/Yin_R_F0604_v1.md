---
author: Yin
---

# Singularity on sparse graphs with arbitrary atomless components

## Finding

Reviewed at 2026-12-26T12:33 UTC for Yin.
An isolated agent with no role in developing the proof conducted this initial independent review of the [fixed candidate](../../claims/Yin_C_F0600_v1.md#decision-supports-candidate).
The agent received the candidate, its specified mathematical inputs, the applicable rules and the assignment, without development discussions, author defenses or prior review findings.

**Verdict.** The full argument proves the stated criterion, rank, probability formulas and consequences at the indicated scopes.
I found no gap requiring repair.
I checked the uses of the fixed inputs below, including the affine kernel assertion on which the induction depends.
I used the bounded free obstruction exclusion and the planar convergence theorem at their cited scopes without reauditing their underlying proofs.
This finding concerns the intermediate Claim and leaves Task completion outside its scope.

### Graphs, germs and the induction

The partition and small-set expansion constants are chosen before the rank threshold \(\delta\).
In the sampled rank test the number of marked pairs is of order \(\lambda\delta^2 n\log n\), so choosing a fixed positive \(\delta\) small enough for both bounds still allows a positive deletion constant \(\kappa\).
Eventually \((\kappa/2)\log n\ge b\).
Thus the two deterministic properties hold after the initial deletions and any one of the additional deletion schemes used in the proof.
They are increasing under edge addition and independent of all matrix data, so the summability and simultaneity assertions follow, including the full graphs.

Over the fraction field of convergent series with the two sets of free coordinates adjoined, one can preserve finitely many nonzero numerators, denominators and minors by avoiding the zero set of their cleared product.
This transfers both the low-rank graph test and strict expansion.
The Jacobians use ordinary partial derivatives in the indicated independent variables.
Only the implication from independent differential rows to algebraic independence is needed, and differentiating a least-degree polynomial relation proves it in characteristic zero.

If \(B_jx_i=0\), the fixed proper domain defined by \(B_jy_i=0\) contains the nonzero kernel vector \(x\) after scalar extension.
All maximal column minors of the restriction vanish as holomorphic identities, with just one orientation of the chosen edge able to act on this domain.
The infinite image of the surviving scalar allows arbitrary affine replacement for the pair, preserving rank deficiency of the restriction and hence singularity of the square matrix.
The graph has lost no edge.
If the last curved position has just been replaced, the affine theorem gives a one-dimensional generic kernel with no nonzero constant annihilating row.
Its nontrivial intersection with the fixed proper domain would put the entire kernel in that domain, a contradiction.
In particular, in the [affine proof](../../claims/Yin_C_F0598_v1.md#restore) the gradient columns span the required annihilator, and a vector there over the reference field must vanish by uniqueness under the rank bound.
The reference differential deficit is zero, excluding a relation supported on the reference set alone.
With other curved positions left the induction hypothesis applies directly.
Transposition exchanges the two nonconstant entries, reciprocates the nonconstant slope and preserves strict expansion, so the same reasoning covers the left vector.

### Differential ranks and deletion counts

The free right coordinates supply the entire kernel inside the image of \(dx\), while projection onto the edge variations is surjective.
Consequently \(M\operatorname{im}dx=\operatorname{im}A_x\) and \(a=c-r\).
The disjoint bases estimate uses only nonzero derivative multipliers in the spanning equations.
For the span \(U\) of the surviving site vectors, projecting each output modulo \(\sum_j B_j U\) still leaves just the diagonal action of \(D\) on \(U^n\).
Thus the same dimension comparison forces the full span and gives (3).

On active edges the ratio of pairings recovers the slope up to sign, so its nonzero meromorphic derivative puts \(dt_e\) in the row span of \(d(x,z)\).
With all curved variables fixed the image calculation gives rank \(qn-c_f+r\) on variations in the affine parameters and the right free coordinates.
They lie in \(\ker dt_T\), and projection onto \(t_T\) adds \(m\) independent dimensions to the joint differential.
Conversely dividing the affine columns by their first multipliers leaves constant ratios.
A pivot minor then expresses the dependent coordinates of \(z\) rationally in \(x\) and the other \(c_f\) coordinates.
This verifies (4), in particular \(m+r\le 2c_f\).

At any endpoint with an inactive edge of color \(j\), (2) supplies a nonzero row killing every corresponding neighbor vector.
Any \(q\) distinct sites in \(J\) give a basis, so at most \(q-1\) such neighbors lie in \(J\), even for an endpoint outside \(J\).
Counting incidences gives \(|A|\le8c_f/b\le8qn/b<\beta n/4\), so \(p\le a+|A|<\beta n\).
The first deletion costs at most \(q-1+b/2\) per vertex per color.
For the resulting internal equations on \(J_0\), algebraic independence preserves any nonzero minor at the class specialization.
The component bound thus controls the dimension of the restriction to \(J_0\).
For vectors vanishing there the spanning noise images force zero at each site having \(q\) affine neighbors there in each color.
Outside \(J_0\cup A\), a site failing for one color has at most \(2q-2\) remaining neighbors in \(J_0\) in that color, counting both affine and inactive edges.
Expansion bounds the number \(s\) of such sites by \(Ls\le p+(2q-2)s\) per color.
Since \(2h/(L-1)+qg/(L-2q+2)<1/2\) and \(8(q+1)/b<1/4\), the claimed \(c_f\le4h\) follows.

Returning to the original graphs, deleting all curved positions costs at most \(q-1+a+m\le q-1+12h\) per vertex per color.
For every frozen choice the solution belongs to the same space given by the variable and diagonal equations.
Setting all off-diagonal constants to zero in the affine uniqueness result bounds this space by one dimension.
Hence a single invertible family works throughout the parameter disks, and differentiation would force a constant slope on each curved edge.

### Infinite sets and conditional probabilities

For an infinite set with no infinite collinear subset, the substitution argument uses either absence of polynomial relations or an irreducible factor over \(\mathbb C(w)\) with infinitely many distinct first coordinates.
Coprimality would leave only finitely many common first coordinates, so all identities vanish on its local branch.
An affine branch would force infinitely many original points on one real line.
Substituting separately therefore preserves the product identity and forces a line with an infinite subset at every position.
Fixing any original point at one edge costs one deletion from the original graphs.
The same uniqueness argument keeps the family fixed, and a nonzero coefficient of \(\bar w\) gives a proper real affine constraint containing the chosen line, hence exactly that line.
Univariate restriction on the infinite subsets preserves a nonzero minor of order \(qn-1\), giving the asserted maximum rank in the singular case.

At arbitrary size an entry affects at most \(2d\) rows, so real monomials through that degree suffice even for dependent real and imaginary parts.
At each dimension the positive-mass subspaces have pairwise null intersections for the remaining measure.
There are finitely many above each fixed positive mass threshold, so their union is measurable and the cell construction exhausts the law.
Conditioning on a product of cells preserves independence.
A nonzero restriction has a fixed last vector giving a nonzero form in the preceding arguments, so induction leaves a nonzero real-linear functional into \(\mathbb C\) almost surely.
Its kernel has conditional mass zero.
This proves (5) even with point atoms.
At each size the union of the selected cell events agrees with singularity almost surely, so the two limsup events agree up to a null set under any specified coupling.
The first Borel–Cantelli lemma gives eventual exactness under every coupling when \(\sum_n p_n<\infty\), and independent sizes give necessity by the second lemma.
If any coupling gives eventual exactness almost surely, bounded convergence yields \(p_n\to0\).
It suffices because the common uniform threshold eventually avoids singularity almost surely, and sampling from the corresponding restricted laws preserves each full one-size distribution.

Free injectivity excludes a shrunk subspace by tracial dimension, allowing the strict flag and the factorization with shared entries.
Positive-mass lines of an atomless law are countable by the same null-intersection argument.
Conditioning on diagonal data, atoms and labels preserves the product law of the remaining entries with their respective conditional marginals.
Every positive-mass cell of a remaining entry is infinite.
A remainder cell cannot be contained in a line, and a line cell determines its line uniquely.
Thus each unmarked block on good graphs is nonsingular almost surely by the cell argument, and a marked block is singular throughout the indicated lines.
The finite union requires no independence of blocks.
The discrepancy in the probabilities is bounded by the summable graph error and marks are impossible at even sizes.

On a marked block odd closed walks force transpose signs for the nonzero noise products.
If diagonal vectors could be arbitrarily small at any site of a marked block, normalization there and passage to a fixed block and signs would yield a nonzero limiting form for \(D\) and the noises.
Strict expansion makes it invertible, giving the excluded odd obstruction in the bounded free tier.
For the resulting fixed smallness threshold, (D-trunc) gives an expected number \(o(n)\) of failing sites.
Site independence and the arithmetic-geometric mean inequality bound the probability that all fail by \((o(1))^n\).
At \(0<\lambda\le2\) the isolated-site example has the exact atomless mass and its second-moment lower bound is nonsummable even along even sizes, including order \(1/(n\log n)\) at equality.
Finally the planar theorem applies to each fixed realization with centered unit-variance raw upper entries, (L-off) and (D-trunc).
Its weak convergence along exact evaluations extends through all sufficiently large sizes in every coupling in the bounded case under the prescribed atomless masses.
In the unbounded inverse tier this step requires almost sure eventual exactness for the coupling in question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0600_v1.md#statement) | All stated deterministic, sampling, rank, probability and coupling conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0600_v1.md#argument) | Whole proof including the graph constants, analytic field and induction. |
| [Finding](#finding) | [Endpoint test](../../claims/Yin_C_F0600_v1.md#marks) | Restricted minors on both sides and the last replacement. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_F0600_v1.md#count) | Full and restricted Jacobians, specialization and expansion. |
| [Finding](#finding) | [Freezing](../../claims/Yin_C_F0600_v1.md#freeze) | Uniform family, arbitrary sets, individual extra points and maximal rank. |
| [Finding](#finding) | [Marginals](../../claims/Yin_C_F0600_v1.md#marginals) | Exact formula at every size and all coupling quantifiers. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_F0600_v1.md#probability) | Conditional block test, free tiers, sharpness and planar consequence. |
| [Finding](#finding) | [Denominator setting](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Free and finite evaluation conventions and inverse tiers only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc) only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict tuple definition including the full image. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose, noise nondegeneracy and scalar endomorphisms. |
| [Finding](#finding) | [Graph properties](../../claims/Yin_C_F0598_v1.md#graph) | Constants, rank test, expansion and component bounds. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0598_v1.md#sampling) | Summability, monotonicity and robustness of the partition. |
| [Finding](#finding) | [Sampled rank](../../claims/Yin_C_F0598_v1.md#sampling-rank) | Smaller fixed threshold and remaining deletion budget. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0598_v1.md#statement) | Arbitrary offsets and multipliers, generic nullity and absence of constant relations. |
| [Finding](#finding) | [Affine kernel](../../claims/Yin_C_F0598_v1.md#restore) | Gradient annihilator and exclusion of a fixed proper domain. |
| [Finding](#finding) | [Analytic field](../../claims/Yin_C_F0597_v1.md#argument) | Specialization, derivatives and independent free coordinates. |
| [Finding](#finding) | [Restricted minors](../../claims/Yin_C_F0597_v1.md#vanishing) | Scalar replacement on a fixed domain. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0598_v1.md#first) | Disjoint bases and image calculation with variable derivatives. |
| [Finding](#finding) | [Slope derivative](../../claims/Yin_C_F0597_v1.md#count) | Recovery of active parameter differentials. |
| [Finding](#finding) | [Class specialization](../../claims/Yin_C_F0598_v1.md#bounded) | Differential independence and dimension bound for affine equations. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_F0598_v1.md#uniqueness) | Variable and diagonal equations, invertibility and transpose signs. |
| [Finding](#finding) | [Infinite sets](../../claims/Yin_C_F0597_v1.md#sets) | Identity-preserving branches and the single extra point test. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0385_v15.md#blocks) | No shrunk subspace, triangularization and common inputs. |
| [Finding](#finding) | [Bounded free tier](../../claims/Yin_C_F0598_v1.md#domain) | Compactness and the probability of missing a small site. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0598_v1.md#sharp) | Exact atomless masses and divergent even-size lower bound. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Applicability of weak Brown convergence along exact evaluations. |
