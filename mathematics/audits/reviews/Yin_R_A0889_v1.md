---
author: Yin
---

# Twisted ranks and complete flags in C931

## Finding

At 2026-12-20T11:12 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0931_v1.md#statement) and [argument](../../claims/Yin_C_A0931_v1.md#argument) in the [open revision of 2026-12-20T11:06 UTC](../../claims/Yin_C_A0931_v1.md#decision-initial).
I was a separate Codex reviewer with no role in proof development.
I first read the claim, checked the mathematical inputs and the scope of the three Tasks, then consulted the independent findings on the supporting claims at the uses below.
I received no proposer discussion, defense or earlier review of C931.

The argument establishes (1), (2), the extension and graded assertions, the equivalence of the three conditions and all three sufficient hypotheses.
The last example excludes the changes of coordinates in (3) for that pair.
No mathematical gap remains in this scope.
I used [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope and trace conventions only.
The comparison gives no absolute rank lattice and this finding assesses no Task completion.

### The two extrema and the triangular regions

The flag conditions on the orthogonal projections are closed in a bounded finite-dimensional set.
The action is continuous since the image of a local frame has full column rank and the orthogonal projection onto its span depends continuously on that frame.
Regularity allows approximation of an indicator in the sum of the two measures by continuous functions between zero and one.
The supremum of the resulting continuous differences is lower semicontinuous, so the nonnegative finite weighted sum has a minimum on the compact space of probabilities.
The density of \(m\) cancels the real Jacobian of left multiplication on the \(d\) complex columns.
The two uniform laws on \(F\) and its translate have equal density on their intersection, leaving total variation equal to half the relative symmetric difference.
The equivariant map to \(K\) contracts this distance, giving the lower bound on the infimum in (1).

The first nonzero projected basis vector on each rank-one difference is a Borel choice.
The two unitary factors in \(b(s,E)\) preserve the norm bounds on \(\theta(s)\) and its inverse.
Triangularity gives reciprocal diagonal entries in the inverse, so both the logarithmic diagonal parameters and the entries after division by the diagonal are bounded independently of \(E\).
For \(D=\operatorname{diag}(D_i)\) and \(i<j\), I obtain the increment
\[
  (D^{-1}W'DW-W)_{ij}
      = D_i^{-1} D_j W'_{ij}
       +\sum_{i<k<j} D_i^{-1}D_k W'_{ik}W_{kj}.
\]
Thus only earlier superdiagonals enter each translation.
This verifies invariance of the stated product measure and bounds the increment in absolute value by \(Ce^{2n}(1+\sum_{1\le b<j-i} R_b)\), within the chosen allowance.
The enlarged volume divided by the original is
\[
                (1+C/n)^d(1+1/n)^{d(d-1)} .
\]
Each complex disk contributes two real dimensions.
The original and translated regions have equal measure, so their total variation is at most this ratio minus one.
This proves uniformity in (5), even though the radii grow with \(n\).
When \(d=1\) the disk factor is absent.

### Lifting and taking levels

The identity \(\theta(s)k(E)B=k(\theta(s)E)b(s,E)B\) permits replacement of the conditional law of \(b(s,E)B\) by \(\beta_n\) at cost at most the supremum in (5).
The remaining change uses the same probability kernel on both base laws and costs at most their variation.
This argument applies to singular \(\nu\) as well.
Right multiplication by a common independent variable commutes with the left translations and contracts variation.
For a smoothing probability of density \(h\) the new density is \(\int h(Y^{-1}X)\,d\rho_n(Y)\) by left invariance.

For \(t>0\), \(m(F_t)\le 1/t\), and null levels have zero translated difference.
The level weight \(m(F_t)\,dt\) has mass one.
Integrating the absolute difference of the two level indicators in \(t\) gives the absolute difference of the densities.
Consequently the weighted sum of smoothed variations is the average, with that level weight, of the entire sum on the right of (1).
The same set at each level serves every \(s\).
The infimum is bounded by the average, and the total lifting error is bounded by the supremum in (5) times \(\sum_s w_s\).
This gives the other inequality with the claimed factor \(1/2\), without assuming an optimizing set.
Zero weights cause no division, and the empty list gives zero on both sides.

### The rank comparison and its scope

The finite support generates a countable subgroup.
For each affiliated entry the bounded transform retains the polar factor and determines the modulus by inverse functional calculus on \([0,1)\), with zero spectral projection at \(1\).
In the resulting finitely generated von Neumann algebra the cyclic closure of the star polynomials is reducing for the generators, so it contains the whole tracial square space.
Rational complex coefficients suffice for separability.
The predual is separable since it is a quotient of the trace class on this separable tracial representation.
The subgroup trace agrees on the identity coset, and the coefficient inclusion preserves the trace as well.
I checked the spectral projections and passage from bounded cuts in [C836](../../claims/Yin_C_A0836_v1.md#inclusions) and the corresponding part of [R790](Yin_R_A0790_v1.md#finding).
Thus both reductions preserve the ranks of the affiliated sums.

I checked [C930 (2)](../../claims/Yin_C_A0930_v1.md#an-auxiliary-action) and its [proof](../../claims/Yin_C_A0930_v1.md#argument), using [R888](Yin_R_A0888_v1.md#finding) for the unchanged comparison and affiliated limit.
The identity group coordinate in the [unitary amplification](../../claims/Yin_C_A0674_v1.md#testing-a-compression) gives the compressed support trace on either side.
Moving the auxiliary shift to the left evaluates the output multiplier at \(sX\).
The [product rank bound](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) and [finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) apply to the finite matrix sizes here.
In particular no uniform norm bound on \(X\) or its inverse is required.

The measure on \(H\) is sigma-finite by exhaustion with compact sets away from the determinant zero locus.
At sizes \(pd,qd\), the two block multipliers are continuous and invertible, and both interior products equal \(A_s\otimes\theta(s)X\).
Each coefficient has rank \(d w_s\) since the internal factor is invertible.
The untwisted sum with internal identity likewise has \(d\) times the original rank.
The boundary measures add to \(m(s^{-1}F\triangle F)=m(sF\triangle F)\).
Division by \(d\,m(F)\) therefore leaves twice the expression under the infimum in (1), giving exactly (2).

For scalar coefficients and an invariant law this gives equality for every rectangular matrix over \(\mathbb CG\) with the internal trace divided by \(d\).
The representation law gives a unital algebra map into \(M_d(\mathbb C)\bar\otimes\mathcal N(G)\).
I checked the [representation theorem](../../claims/Yin_C_A0922_v1.md#a-representation-without-an-involution-requirement) and [graph argument](../../claims/Yin_C_A0922_v1.md#dimension-and-transport-of-systems) with [R880](Yin_R_A0880_v1.md#finding).
The [affiliated column systems](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and [relative inverse equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) use the source adjoint and the [support inverse](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The visible dimensions are determined by the original ranks, so the graphs still have full input and unique output after transfer.
Solutions at the standard input columns force uniqueness on the actual star-regular closure even for a nonunitary twist.
No derivative assertion is used.

In the graded case a term of a power of the squared modulus has degree \(s_1^{-1}t_1\cdots s_k^{-1}t_k\), also when the scalar twist matrices occur.
The added group trace leaves the identity degree unchanged and deletes every term of nonidentity degree, each of which already has zero coefficient trace.
The moments agree separately for each sum before and after the group factors are added.
Boundedness gives compactly supported spectral measures, so polynomial approximation identifies the measures and hence their masses at zero.
This argument needs no continuity of an indicator at zero.

### Full group and sufficient hypotheses

Unit weights in (1) control every difference simultaneously, and the field \(T(X)=X\) on \(H\) makes the integral in (3) zero.
Conversely the unmatched terms in the two indicator integrals each lie between zero and \(\mu(sF\triangle F)/2\).
Their difference in absolute value is bounded by this same quantity.
On the overlap, different flags require a nonzero matrix error of integer rank at least one.
Thus (3) gives variation below \(\epsilon\) for the same law for every element of the list.
Letting \(\epsilon\) tend to zero and taking a weak limit point gives a law fixed by the finite list.
The closed sets of laws fixed by individual group elements therefore have the finite intersection property and intersect by compactness.
No countable exhaustion of \(G\) is needed.

For a block filtration the inverse images of the quotient flags transform by the diagonal blocks.
The Gaussian laws are invariant under the unitary parts and the scalars fix subspaces.
Left multiplication permutes the cosets with a subgroup factor on the right, validating the average without normality.
In (4) the determinant normalization is multiplicative and leaves the flag action unchanged.
The extreme singular values bracket one, so the condition number controls both norms.
On \(F_n\) the density is uniformly bounded above by the determinant bound on \(J\), the containing ball has subexponential volume in real dimension \(2d^2\), and \(m(J)>0\) gives the lower bound.
For fixed \(l\), a ratio eventually bounded below by \(1+\delta\) would force exponential growth in steps of \(l\).
On the subsequence with ratio tending to one the relative differences are at most \(2(m(F_{n+l})/m(F_n)-1)\) simultaneously for lengths at most \(l\).
Every finite list lies in such a ball in its own finitely generated subgroup.
The invariant mean hypothesis works because the orbit functions are bounded continuous and the induced functional on \(C(K)\) is positive, unital and invariant.

For the two unipotents the projective limits follow from \((I+e_{ij})^n=I+n e_{ij}\).
Bounded convergence forces each invariant law to be the point mass at its respective fixed line.
Their incompatibility and attainment imply strict positivity for two positive weights.
This obstructs (3) and gives no positive lower bound for the absolute rank discrepancy.

### Source coverage

I checked [Bekka, de la Harpe and Valette, 23 February 2007 draft, §A.3, p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322) for regularity and Riesz representation.
Every open set in the compact metric flag space is sigma-compact and \(C_c(K)=C(K)\).
[Blackadar, 8 February 2017 text, II.6.2.3(ii), p. 110](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=118) and [II.6.2.7, p. 112](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=120) identify probability measures with states and give weak-star compactness for the unital algebra \(C(K)\).
The Baire and Borel sigma-algebras coincide here since closed sets are zero sets of continuous distance functions.
I accept these foundational statements at those uses and the recorded FK86 and JZ19 inputs at their cited scopes.
I did not re-audit the underlying source proofs.

I checked the extracted text of [Boschheidgen and Jaikin-Zapirain, arXiv:2201.03268v2, Conjecture 2, p. 1](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) and [Theorem 1.1, p. 2](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=2).
They use the factor \(d\) for the summed von Neumann rank of the twist and establish the conjecture for sofic groups.
This is a comparison only.
I found no unresolved source dependency in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0931_v1.md#statement) | All weights and groups in (1), affiliated and graded forms of (2), the algebra extension, all three conditions and the three sufficient hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0931_v1.md#argument) | Whole proof including (3)–(5), uniformity, extrema, trace and subgroup reductions, the two unipotents and the limits of the criterion. |
| [Finding](#finding) | [C930](../../claims/Yin_C_A0930_v1.md#an-auxiliary-action) | Auxiliary action estimate (2) with the indicated sizes, fields and affiliated coefficients. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#inclusions) | Preservation of trace, support and affiliated operations by both inclusions. |
| [Finding](#finding) | [C922](../../claims/Yin_C_A0922_v1.md#decision-reviewed-graph-transport) | Unique representation extension using all rectangular ranks with normalized internal trace. |
| [Finding](#finding) | [BJZ24](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Comparison with Conjecture 2 and Theorem 1.1 on pp. 1–2. |
