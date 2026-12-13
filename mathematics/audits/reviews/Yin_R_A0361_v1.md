---
author: Yin
---

# Independent review of divided differences for subgroup coefficients and traces

## Divided differences

At 2026-12-13T01:45 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T01:42](../../claims/Yin_C_A0419_v1.md#decision-divided-differences).
I received the fixed candidate, the review scope and the human research objective in a separate context.
I took no part in development or repair and read no drafts, development dialogue or proposer defenses.
I reconstructed the argument and reported my first findings before consulting prior review conclusions.
I then checked the earlier findings cited below for the unchanged inputs used here.

The [whole argument](../../claims/Yin_C_A0419_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0419_v1.md#statement).
I found no unresolved mathematical dependency.
In particular, the sampling argument needs measurability only after restriction to the subgroup, and both uses of finite index work without normality.

### The rank estimates and the cocycle representation

All ranks below use the given state and the unnormalized matrix trace.
Multiplication on either side cannot increase rank, including for rectangular affiliated matrices.
The two product differences give left and right block multipliers in the indicated order.
The adjoint after swapping the two lists introduces the invertible scalar factors from \(\overline{z_i-w_j}/(z_i-w_j)=-1/(z_iw_j)\).
In [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) with \(A=a(z_i)\) and \(B=a(w_j)\), the three middle factors are \(A-B,A^*-B^*,A^*-B^*\).
All outside factors on the left depend only on \(i\) and those on the right only on \(j\).
This proves the factor three even when the sampled matrices have nontrivial kernels.
For (9), each of the two error diagonals has rank at most \(N\eta\), irrespective of the norm of the Cauchy matrix.
After division by \(N\), take the upper limit for a fixed approximant and then let \(\eta\) tend to zero.

I checked the action and multiplication in the Anantharaman and Popa draft, [§1.4.2, p. 13](../../literature/pdf/AP18.pdf#page=19) and [§5.2, p. 68](../../literature/pdf/AP18.pdf#page=74).
Writing \(b_g(x)=z^{c(g,x)}\), one has \(w_g b_g w_h b_h=w_{gh}(b_g\circ h)b_h\), as required by (3).
Almost everywhere equality for each given pair suffices in \(L^\infty(X,\mu)\).
The proof also covers probability spaces beyond the standing convention in §1.4.
On the algebraic sums the identity coefficient gives a trace by invariance, and the resulting Hilbert space is the direct sum of the coefficient spaces.
The commuting right action has a cyclic identity vector, so this vector separates the left algebra.
The vector state is normal and extends traciality by weak density and separate weak continuity, with no countability restriction.

After removing the common unitary on the left, the projections of the level sets of the cocycle yield orthogonal scalar matrix problems.
For \(l>0\) the difference quotient of the \(l\)-th powers is a sum of \(l\) separated monomials.
For \(-l\) one multiplies that expression by \(-z_i^{-l}w_j^{-l}\), and exponent zero gives rank zero.
The normalized bound \(\min(1,|l|/N)\) tends to zero under the fixed probability distribution for each group element.
This proves the uniform sampling estimate without an integrability assumption on the cocycle.

In (10) the images of the group elements form an orthonormal basis in the trace Hilbert space of the algebra they generate.
The identification intertwines the left actions and carries the trace vectors to each other, as in [AP18, Exercise 2.15](../../literature/pdf/AP18.pdf#page=55) on the two strongly dense group algebras.
The resulting normal embedding preserves spectral projections, polar decompositions and the relative inverse, with affiliated operations as in [AP18, Theorem 7.2.8](../../literature/pdf/AP18.pdf#page=111).
One can also pass to affiliated operators by bounded spectral truncations, whose discarded supports have traces tending to zero.
The rank bounds for sums and products then identify the extended operations and preserve matrix ranks.
The twist of a group generator is the product of a constant unitary and the trace-preserving copy of \(v_z(g)\).
Thus finite expressions in the regular closure have the estimate in (11), and every rank approximant gives the same error at every \(z\) by (10).
This verifies (11) in every fixed finite size.

### Random rows and joint rationality

If agreement measures approach one, eventually they exceed one half.
The corresponding rational functions coincide since they agree on a set of positive measure, so that one rational function agrees almost everywhere.
This proves strict positivity of \(\delta\) in the complementary case.
Before each of the \(N\) rows, at most \(N-1\) rows are known.
For fixed previous data the annihilating column exists, and a nonzero entry is a nonzero residue of the denominator in the row test.
Outside finitely many points a dependent row therefore forces agreement with one rational function.
The new independent Haar sample increases rank with probability at least \(\delta\).
Rank increments are measurable by minors, so this bound for each fixed configuration integrates without a measurable choice of annihilator.
Summing the increments gives (12).

For joint rationality the zero set of any nonzero polynomial is null by the one-variable root bound and induction on a nonzero coefficient.
The bounded weighted Gram system is singular precisely when \(qF=p\) almost everywhere in the first variable for polynomials of the indicated degrees with \(q\ne0\).
Indeed a relation involving only the first list would force a nonzero polynomial to vanish almost everywhere.
Pivoting on measurable sets of fixed nonzero minors gives measurable coefficients.
The union of the \(B_m\) is conull, so one such set has positive measure.
Fubini and induction in the other variables permit the same \(2m+1\) samples to satisfy both requirements in the proof.

The homogeneous interpolation system over \(\mathbb C(u)\) has \(2m+2\) unknowns, and \(Q=0\) would force \(P=0\) by the root bound.
Outside a null set of specializations, at least one nonzero coefficient of \(Q\) survives and all the rational coefficients are finite.
At each sample the two interpolation equations give \(Pq=pQ\) even if an individual denominator vanishes there.
The degree bound \(2m\) proves equality as polynomials, including when \(m=0\).
Consequently \(P/Q\) agrees with \(F\) almost everywhere on \(\mathbb T\times B_m\).
For almost every first coordinate, the two rational functions of the remaining coordinates agreeing there must coincide by the polynomial zero-set property.
This removes the degree restriction without a uniform bound on the degrees of the original slices.

### Subgroup and graph conclusions

A proper rational span of the characters would annihilate a nonzero integral vector after clearing denominators.
Finite integral combinations therefore supply the separate multiples of coordinate characters.
Inverting the parameter preserves the sampling condition by invertible row and column factors, and a finite tensor product realizes addition by multiplication of commuting trace-preserving copies.
The tracial algebra can depend on the coordinate.

For fixed \(j\), [the abelian Fourier identification](../../literature/pdf/AP18.pdf#page=15) and (10) put every sampled value of \(a\in E_G\cap U_H\) in the same algebra of measurable functions with Haar coordinates.
Choose a Borel representative of \(F\) finite everywhere by changing a null set.
For each fixed sample the formula with \(z^{k_j}t_j\) is correct almost everywhere in \(t\), and the displayed scalar formula is jointly measurable.
Thus integrating the pointwise matrix ranks and then sampling is legitimate even if the original family has no parameter measurability.
By (11) the integral of the expected rank divided by \(N\) tends to zero.
Fatou gives lower limit zero almost everywhere, whereas (12) gives a strictly positive lower bound at every nonrational slice.

The finite rotations preserve the rational representative identically since they preserve it almost everywhere.
Multiplying by the other rotated denominators yields an invariant polynomial denominator and hence an invariant numerator.
Only powers divisible by \(|k_j|\) occur.
For almost every tuple of the other coordinates, fix one good \(t_j\).
Substituting \(z^{k_j}=s/t_j\) yields rationality in \(s\) almost everywhere because the power map followed by translation pushes Haar measure to Haar measure, also for negative \(k_j\).
Joint rationality now gives the claimed fraction.
Nonzero Laurent polynomials have full support, and distinct fractions differ by rank one.
The field is therefore regular and rank closed, and subgroup inclusion gives all equalities in (4).
For rank zero the field is just the scalars.

I checked [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
The fold fixes \(H\), so the intersection proof applies to the countable amalgam of copies, including the trivial subgroup.
This supplies exactly the hypothesis of the converse in part 1 of C417.
No inference from the intersection inside a single copy is needed.

For arbitrary finite index \(m=[K:H]\), the row indexed by \(i\) of \(\rho(u_g)V\) equals \(m^{-1/2}u_{g_i^{-1}g g_j}u_{g_j}^{-1}=m^{-1/2}u_{g_i}^{-1}u_g\), and \(V^*V=I\).
Thus \(e=VV^*\) reduces the amplified input.
At that input the extreme trial lattices have identical values for every \(0<t<1\) by the value criterion of C417, and inclusion gives the intermediate value.
The reflection lies in both larger rings and fixes the largest optimizer by conjugation, also at ties.
This optimizer splits over the two corners, where the objective adds because the input splits too.
Conversely the sum of any two corner trials is admissible.
Both corner maxima can only increase on passing from \(E_K\) to \(E_G\), and their sum is unchanged.
The first corner is identified by \(V\) with the original input problem, preserving meets and the unnormalized trace without a factor \(m\).
This proves equality for \(K\le G\), including \(m=1\).

I checked [the coset calculation](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
For the given free abelian \(H\), matrix ranks over the fraction field are integers and \(m\Lambda(K)\subseteq\Lambda(H)=\mathbb Z\).
Thus \(d(K)\) divides \(m\), \(E_K=R_K\), and \(D_K=R_K\) by finite-index ascent.
Part 1 of C417 now gives the intersection, expected supports and algebraic tensor injection in (5).
At each incidence this argument uses only the chosen subgroup on that side.
The resulting rank closedness at each edge is exactly what part 2 requires for the localization, factorization, projective and homology conclusions with the original regular rings and for (6).
There is no bound required on the vertex denominators.
In the [tree action](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) checked by [R341 v3](Yin_R_A0341_v3.md#whole-finding), a finite cyclic subgroup fixes a vertex by taking the center of a finite orbit hull and using absence of inversions.
Torsion-free vertices therefore give a torsion-free fundamental group, and integer vertex nullities give integer nullities there by (6).

### Coefficients of center-valued dimensions

For \(J=C_G(g)\), commutation with \(\theta_z(u_g)=z^k U\) gives commutation with every fixed spectral projection \(e\) of \(U\).
Thus \(eQ_z\) is a projection.
Clearing the denominators of a column relation for the scalar Cauchy matrix gives a polynomial of degree at most \(N-1\) vanishing at all \(N\) row points.
Hence the original rational function vanishes identically, and its residues give zero for every coefficient of the relation.
Multiplication by this invertible matrix preserves the ranks of the two block diagonals.
The absolute difference of their ranks is bounded by the rank of the displayed difference, giving (13) uniformly over the lists.
For a fixed simple approximation to \(U^*\), division by \(N\) makes the finite sum of bounds tend to zero, leaving at most twice the matrix size times the approximation error.
Letting the error tend to zero gives the required bound for \(U^*\).
Since \(\theta_z(u_g^*)=z^{-k}U^*\), the trace pairing with \(U^*\) is \(z^k\operatorname{tr}(u_g^*Q)\).
The two shrinking arcs give different limiting averages of \(z^k\), forcing the coefficient to vanish.

Here \([G:J]\) is the conjugacy class size.
Coset amplification scales rank by this fixed number and preserves relative inverses, hence sends \(E_G\) into matrices over \(E_J\).
In the diagonal block for \(g_iJ\), the coefficient at \(g\) reads the original coefficient at \(g_i g g_i^{-1}\), once per conjugate.
For the diagonal sum, division by \([G:J]\) therefore gives exactly the coefficient of the center expectation.
Indeed the finite class sums span the square-summable class functions after closure, as infinite classes have zero coefficient.
I checked the orthogonal projection description in [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146).
The [finite conjugacy argument](../../claims/Yin_C_A0406_v2.md#finite-conjugacy-classes-and-the-amenable-case) checked in [R348 v2](Yin_R_A0348_v2.md#finite-reconstruction) makes the torsion part a locally finite subgroup without a common order bound.
The subgroup expectation therefore fixes the remaining Fourier support, proving (7).

In the torsion-free case this leaves just the identity coefficient.
Only the final implication of [C417's comparison](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) is used.
Every character of the center now reads the same nullity group \(\Lambda(G)\), so [C409, (2)–(3)](../../claims/Yin_C_A0409_v1.md#free-quotients-and-amenable-kernels) at the trivial quotient gives (8) even when no finite grid exists.
For finite \(d(G)\) a central block projection would itself have constant center-valued trace and hence be zero or the identity.
The sole block has size \(d(G)\) by the ranks of the minimal summands and the projection trace group.
Its identity is in \(D_G\), so [C412, condition 2](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) gives the ring assertion.
These uses are covered by R359 starting from constancy, without assuming equality of filtrations for the full finite conjugacy subgroup.

### Treeings, sources and limits

I checked [Kida, arXiv 1403.0688v2, Theorem 1.1](../../literature/pdf/Kid17--arxiv-v2.pdf#page=1) and its [groupoid formulation on p. 10](../../literature/pdf/Kid17--arxiv-v2.pdf#page=10).
The central kernel, standard probability space, free quotient action on an invariant conull set and treeable orbit relation match the splitting assertion.
The construction here proves the needed cocycle directly.
Countability permits simultaneous conull restrictions and a measurable search over finite paths.
Inverse labels on reverse edges cancel, so for \(B_g(x)=b(q(g)x,x)\) one has \(B_{gh}(x)=B_g(hx)B_h(x)\).
The factor \(B_g(hx)^{-1}g\) is central, giving \(a(gh,x)=a(g,hx)a(h,x)\), with \(a(h,x)=h\) on the kernel.
In the second construction freeness and infinite order exclude both loops and conflicting reverse labels.
Path addition gives the cocycle, and the successive edges of the \(g\)-orbit give value \(n\) on \(g^n\) for every integer \(n\).

I found the source coverage adequate.
I checked [Mayo and Antoulas, §2.1, p. 1644](../../literature/pdf/MA06.pdf#page=2) for the order of the scalar divided difference only.
The operator estimates and random sampling use no realization or interpolation theorem from that paper.
I inspected the indicated primary passages and reused earlier checks at the cited scopes, without a new full audit of external proofs.

I compared [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and its [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) with [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
The original C131 decision selected self-review.
The unrestricted equation detects \(R_G\) for every affiliated input with existential bounded fractions and a finite-rank tuple for the same input.
Consequently the proved closure equalities give deletion for the finitely generated torsion-free groups covered by them.
For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), the argument from constancy leaves \(d(G)=1\) unresolved, and the required families have not been produced for arbitrary groups.
The nilpotence comparison in the regular closure supplies no zero-divisor pair in the original group algebra for [A0002](../../tasks/Yin_T_A0002_v1.md#contract).
This finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Divided differences](#divided-differences) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Divided differences](#divided-differences) | [Statement](../../claims/Yin_C_A0419_v1.md#statement) | All hypotheses and conclusions (1)–(8), finite enlargement, graph assertions, central coefficients, two treeings and all cardinality, torsion and regularity qualifications. |
| [Divided differences](#divided-differences) | [Argument](../../claims/Yin_C_A0419_v1.md#argument) | Whole proof including (9)–(13), uniformity, specialization, both finite-index arguments, the cocycle constructions and the stated Task implications. |
| [Divided differences](#divided-differences) | [Rank closure](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Relative inverse, value functions, copies, subgroup and graph assertions, final implication from constant center-valued dimensions. |
| [Divided differences](#divided-differences) | [Coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Amplification, rank scaling, finite denominator and equality of closures without normality. |
| [Divided differences](#divided-differences) | [Tree action](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Torsion and vertex stabilizers without inversions. |
| [Divided differences](#divided-differences) | [Finite conjugacy subgroup](../../claims/Yin_C_A0406_v2.md#finite-conjugacy-classes-and-the-amenable-case) | Locally finite torsion subgroup without a uniform order bound. |
| [Divided differences](#divided-differences) | [Tracial crossed product](../../literature/pdf/AP18.pdf#page=74) | Multiplication, covariance and probability trace, including the direct verification for arbitrary cardinalities. |
| [Divided differences](#divided-differences) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs on each finite marking where closure equality holds. |
| [Divided differences](#divided-differences) | [Kida, Theorem 1.1](../../literature/pdf/Kid17--arxiv-v2.pdf#page=1) | Attribution and hypotheses of central splitting, with the local construction checked separately. |
| [Divided differences](#divided-differences) | [Mayo and Antoulas, §2.1](../../literature/pdf/MA06.pdf#page=2) | Classical scalar divided difference convention only. |
