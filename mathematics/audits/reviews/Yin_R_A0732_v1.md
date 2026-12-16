---
author: Yin
---

# Fixed marked groups, simultaneous spectral values and sparse rank tests

## Finding

At 2026-12-16T12:48 UTC I independently reviewed for Yin the entire [C781 proposal](../../claims/Yin_C_A0781_v1.md#decision-initial) at Git blob `664723bfc0fa6e04235a641fe9a59e2e8fd181bc`.
I worked in a separate agent context and took no part in proof development or repair.
I received the fixed proposal and assignment without development dialogue, defenses or prior findings on the proposal.
I checked the proof, the relevant Task contracts and the mathematical inputs and reported my initial finding before consulting earlier project reviews of those inputs.

**The argument establishes both statements**, including uniformity in \(M\), the simultaneous closure with word constraints and the eventual interval assertion.
It gives reductions of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v1.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
For [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) it preserves the infima at the specified complexities and templates.
Equality of closures leaves attainment of \(-\infty\) open.
This finding makes no Task completion judgment.

### Simultaneous approximation

A tuple of words with pairwise distinct values satisfying a finite group table in the quotient embeds that group, since the image of its identity is idempotent and hence the identity.
Conversely every finite subgroup has such a tuple in any generating marking.
For \(M>0\) precisely the orders failing divisibility must therefore be forbidden, with no test at \(M=0\).
The [finite tree test](Yin_R_A0356_v1.md#fixed-word-problem) works unchanged with these extra enumerated cylinders.
An empty level certifies emptiness even after fixing a prefix, so the same \(0'\) decides every next choice and the initial fallback.
This uses no oracle for an arbitrary tuple being approximated.

Each coefficient times a matrix unit and a group element contributes at most its absolute value to the operator norm.
Thus \(0\le I-B^*B/D\le I\), and taking the trace **after** the power gives
\[
  \operatorname{tr}\big((I-B^*B/D)^h\big)\downarrow
  \operatorname{tr}(\mathbf 1_{\{0\}}(B^*B)).
\]
The [polynomial test](Yin_R_A0410_v1.md#finding) uses \(h\ge D\) with this same bound.
Its polynomials vanish at zero and \(p_D-p_h\) increases to the deficit from \(p_D\), so monotone convergence applies even at infinite loss.
The factor \(1/2\) converts the logarithm of the positive Gram spectrum to that of the positive singular values.
For \(B=0\) the two limits are respectively the matrix size and zero.

Each weak rational lower bound is an intersection of finite word tests.
Each strict upper bound holds as soon as one finite test witnesses it.
Intersect the finitely many upper witnesses with the given word conditions and impose all lower tests together, omitting a lower test at \(-\infty\).
The resulting class has a finite description and contains the original marked subgroup.
Its chosen point meets the whole neighborhood simultaneously.
For left convolution the copies on right cosets agree and the identity vector is in the subgroup copy, so the trace and both spectral quantities survive every subgroup inclusion.

### The marked groups

The factors have computable indices and marking lengths even when their word problems need \(0'\).
Reduction of finite free product words uses only this oracle.
In [the countable HNN construction](Yin_R_A0726_v1.md#finding), the first projected list requires total \(u\)-exponent zero and nonpositive prefix \(u\)-exponents at the \(x\)-runs.
Telescoping recovers the indices as the negatives of these exponents, including index zero.
Exchange \(u,x\) for the second list.
Collecting consecutive equal indices proves freeness in both projections, so comparison with the unique lift decides each membership question, even at empty projection.
Each pinch removes two stable letters.
Solving the \(j\)-th relation for \(h_j\) by right multiplication by \(x^{-j}u^{-1}x^j\) recovers every factor generator.
In particular the computable indices of the \(z_i\) give tests for \(i\in0'\), proving the reverse degree bound.

The product with the fixed finitely presented \(\Gamma\) still uses only \(0'\), by enumeration of its relators' normal closure.
The finite marking of the product has length independent of \(M\), so [C561's two lists and word tests](Yin_R_A0506_v1.md#finding) give uniform reductions in both directions.
The specified commutators \(h,h'\) in C561 die in any finite-dimensional linear image by equality of the nested centralizers of conjugate matrices \(J,J^2\).
The third and fourth edge relations then kill both generators.
The first vertex group fixes only its vertex since the edge subgroup meets the pure cyclic factor in a proper subgroup.
A central element must preserve that vertex and hence belong to the center of its stabilizer, which is trivial by free product reduction.
The permutation action on a finite conjugacy class is trivial by the representation property, proving the claimed conjugacy condition as in [R731](Yin_R_A0731_v1.md#finding).

In the HNN and amalgam trees the center of the finite hull of an orbit gives a fixed vertex for a finite subgroup, since there are no inversions.
In a countable free product that subgroup already lies in a finite subproduct by finite support.
Projection away from \(\Gamma\) is injective on finite subgroups by torsion-freeness.
These facts preserve divisibility by \(M>0\), and the cyclic factor realizes \(M\) itself, including \(M=1\).
Every selected representative embeds in \(K_M\) and hence in \(J_M\), while \(J_M\in\mathcal G_M\) gives the reverse inclusion of spectral sets before taking closures.
Distinct variables for the distinct support labels, with pairwise inequalities, preserve every coefficient and the exact sum of absolute values.
The zero matrix requires no labels.
The infimum assertion follows by approximation from above at every finite threshold strictly above the infimum.

### Sparsity and the determinant

In [C560 at \(t=2\)](Yin_R_A0505_v1.md#finding) the integral auxiliary Gram matrix \(S\) has augmentation \(I_2\) and support trace one.
On its kernel the new matrix is \(B^*B\) with trace factor one.
At a positive spectral parameter \(\lambda\ne1\) the added square contributes \(\lambda^2(1-\lambda)^2 I\), and at \(\lambda=1\) the first term is the identity.
Thus the new nullity is exact, with identity augmentation, including for singular \(B\).
The ambient two-generator group has trivial abelianization since every nonzero finitely generated abelian group has a nontrivial finite quotient.
Products of commutators therefore supply the balanced words.

Distinct leaves for repeated terms and distinct inputs to each binary addition prevent any scalar coefficient from doubling.
A tree vertex has at most two children, and a final leaf or later output feeds at most one further operation.
With at most one defining equation this gives the column bound, while a binary addition attains the row bound three.
An empty word uses its leaf directly.
The final constraint per original row and one equation per new coordinate preserve squareness.
A positive step places the letter on a fresh source copy and a negative step on a fresh output.
Even adjacent inverse steps therefore give a matching of the letter positions, which the two permutations put on disjoint parts of the main diagonal.

The triangular auxiliary equations have unique solutions over the group ring for prescribed inputs.
Projection to the inputs maps the enlarged kernel onto \(\ker T\) with zero auxiliary kernel.
The support calculation in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) thus equates the summed dimensions without assuming invertibility of \(T\).
In the commuting Laurent ring the same elimination gives the balanced word value one and hence Schur complement \(I\).
Only negative steps put a variable on an auxiliary pivot, always to the first positive power, giving precisely the signed polynomial monomial in (1).

For a finitely presented torsion-free input the product and C561 extension remain finitely presented and torsion-free.
Their final generating pair consequently qualifies for [the odd orbit in C413](Yin_R_A0355_v1.md#conjugacy-orbit).
Substitution before linearization acts linearly on exponent vectors and preserves zero.
The subgroup generated by the two orbit elements contains the prescribed embedded marking via the two fixed words.

### Quantifiers in the interval tests

By [C779 (3)](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests), failure in each class supplies an integral square witness with \(0<\beta=L\nu(B)<1\) in that class.
The product of the coordinate kernel projections is their meet and has summed trace \((\beta/L)^j\).
It is the kernel projection of the positive sum.
Projection into the coordinate finite subgroups bounds orders by divisibility by \(L^j\), and taking a product of \(j\) subgroups realizing any one prime part gives the reverse divisibility prime by prime.
Inside the prescribed interval choose a bounded subinterval \((c,d)\) with \(0<c<d\).
Take \(\beta^j<d-c\) and \(q=\lfloor c/\beta^j\rfloor+1\), so \(c<q\beta^j<d\).
For the torsion-free classes the construction now suffices, using finite presentation of finite powers for the orbit version.
Intervals arbitrarily close to zero also give density at zero.

For the general lattice both \(j,q\) are fixed before \(n\).
Once \(L^j\mid n!\), the cyclic coordinate of order \(h=n!/L^j\) multiplies the least common multiple by \(h\), even for common prime factors.
The matrix of \(q\) copies is positive, so adding the cyclic difference square intersects its kernel with the last constant subspace of trace \(1/h\), also for \(h=1\).
Multiplication by \(n!\) now gives \(q\beta^j\).
Only the strict interval divided by \(n!\) needs to survive approximation separately for each \(n\).
Conversely the affirmative lattices give integers after the prescribed scaling, which miss every \((a,b)\subset(0,1)\).
Eventual intersection under failure therefore excludes even infinitely many omissions.

### Source scope

I found no unresolved mathematical or source input at these uses.
I checked C779 at blob `4abeec43f83bb50070a0db00840599dc571d0b7b` against R731 and the other bound inputs at commit `695d1157b6fde220f97222a11c14bb88fc1c6513` against the findings above.
The later clarifications of C561 about filtrations and positive powers leave its two lists, word tests and representation argument unchanged.
I used the recorded [DW13 v3 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [tree action](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) for injective edge maps, [Milnor's Lemma 3.1](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) at \(2,3,7\), Chiodo v4 Theorem 3.9 at the [scope of R355](Yin_R_A0355_v1.md#source-completeness-and-limits) and the [JZ19 matrix support conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I checked their applicability using the recorded inspections without repeating the original source audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed groups](../../claims/Yin_C_A0781_v1.md#statement) | All group properties, joint closure with finite constraints and exact complexity and template infima. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Pencil conditions, three equivalences, density and eventual intersection. |
| [Finding](#finding) | [Closed classes](../../claims/Yin_C_A0781_v1.md#closed-conditions-on-marked-groups) | Effective restrictions, joint finite witnesses, both spectral limits and the infinite loss endpoint. |
| [Finding](#finding) | [Representatives](../../claims/Yin_C_A0781_v1.md#realizing-the-representatives) | Product and extension constructions, both oracle reductions, finite subgroups, conjugacy, linear images and infima. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Augmentation, kernel isomorphism, row and column counts, commuting determinant and orbit substitution. |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_A0781_v1.md#filling-an-interval) | Class hypotheses, tensor and cyclic scaling, direct sums, order of choices and both implications. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | Small positive integral nullities in all three classes and the vertex argument for conjugacy classes. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#choosing-a-single-low-oracle) | Coding and finite certificates of emptiness only. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational decreasing polynomials and the omitted zero atom. |
| [Finding](#finding) | [C774](../../claims/Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails) | Countable HNN rewriting, recovery by (7) and the letter substitutions. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Integral identity augmentation at size factor two, nullity and the auxiliary group. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embedding, finite subgroups, linear representations, presentations and uniform word tests. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Odd orbit realization for recursively presentable torsion-free pairs and the ambient group. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate projection, auxiliary kernel and equality of support traces. |
