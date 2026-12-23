---
author: Yin
---
# Rank reduction with overlapping sets of lamp coordinates

## Finding

At 2026-12-23T09:06 UTC I completed an initial independent mathematical review for Yin of [C1383 v1 through its initial decision](../../claims/Yin_C_A1383_v1.md#decision-initial), dated 2026-12-23T09:04 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and review instructions without author discussion, defenses or prior findings on this submission.
I checked each conclusion against the full argument and the two cited proofs before comparing my checks of those inputs with their existing reviews.

### Mathematical validity

The proof establishes (2) under the overlap hypotheses, the sufficient criterion (3)–(5) and all three assertions for a single term of width four in each orientation.
Both examples have the claimed obstruction to finite parts for their displayed factorizations.
The dependence in (6) is a necessary condition under the stated failure of rank reduction.
The proof leaves its sufficiency and the general rank question open.

Local finiteness at the \(k\) identity positions gives finitely many orbits, and torsion-freeness makes every stabilizer trivial.
The kernel of the integral of graph projections consists of vectors orthogonal to the graphs almost everywhere, so any conull family satisfying the inclusion spans \(P_E\).
In (8) the block for \((i,h)\) goes to \(hg\) by \(\lambda_h\), and in (9) its multiplier at \(g\) is \(\lambda_{h^{-1}}u_i\lambda_h\).
Thus the fixed equations preserve group-ring coefficients when present.
The graph projections and the indicators cutting out \(K_j\) are bounded measurable functions of finitely many shifted lamps at each representative, hence give operators over \(\mathcal N(W)\).
This argument only uses indicators of large component norms and requires no bound on the component maps themselves.

The extra rows defining \(K_j\) have joint rank on \(K\) at most the summed trace of their target projections, namely \(\sum_i r_i\Pr(\|D_{(i,e)}\|>j)\).
Each component map is finite on its fiber, so this tends to zero.
Normality and faithfulness of the trace identify the increasing limit of the projections with \(P_K\), and the countable increasing limit gives density on almost every fiber.
The squared norm of the auxiliary coordinates for a lift from \(K_j\) is at most \(2j^2\sum_i\|C_i\xi\|^2\).
Directness gives injectivity of the coordinate projection from \(Y\), so its dense image in \(K\) suffices for dimension equality by polar decomposition.
For each fixed \(F\), the increasing images \(c_F K_j\) have dense union in the finite-dimensional \(c_F K\) and thus attain every prescribed observation there.

For an observation in \(U_F\), uniqueness of its components kills all competing contributions on \(F\).
Injectivity at a common coordinate kills the entire pair on each other set meeting \(F\).
Fubini therefore supplies lifts after replacement on \(F\) satisfying all original equations (9) away from \(F\).
Finite linear combinations prescribe any pair in the fixed span there without any measurable selection of lifts.
If its local output also vanishes, summing gives \(\xi\in K\).
At positions outside \(F\), disjoint sets retain their original graphs and all competing pairs meeting \(F\) are zero.
Consequently the displayed components at those positions are the true ones.
Every competing set has such an outside position by noncontainment, so compatibility and injectivity force its true tuple to vanish everywhere.
This identifies the prescribed pair with a member of the original graph and proves the local kernel equality.

Countability permits all these conclusions simultaneously.
The single-set outputs span a dense subspace of the Hilbert direct sum of local images, and (9) gives the reverse inclusion for the closed range.
The identity diagonal thus contributes \(l_E-q_E\) per orbit to the rank of \(\Delta P_{\ker M}\).
Subtracting this rank from \(n+\sum_E l_E-\operatorname{rk}_\Gamma M\) gives \(n-\operatorname{rk}_W T\) with the sign in (2), including zero summands and uncovered positions with zero observations.
For group-ring data the integer shift also gives the stated nullity consequence.

In (3), the kernel of \(c_a\) on \(K\) is the orthogonal complement of \(H_a\) in \(K\).
The identification with conjugate-linear functionals therefore gives all of \(H_a^\vee\), and restriction to the direct summands produces the prescribed compatible tuples with injective coordinate maps.
The construction is intrinsic under translation and measurable by finite Gram matrices.
Condition (4) allows arbitrary values on \(L_E\) with zero functional on the other incident spaces, also on \(H_b\) when required.
This realizes the tuple in \(c_E K\) even if \(E=I\), using the version without \(H_b\).
For (5), the separate lifts for different \(F\) remain solutions after changing \(x_b\) and give the same value at \(a\).
That value determines a unique functional on the new \(H_a\), so all the vanishing conditions on the new \(L_F\) hold together.
Equality of dimensions gives equality of the coordinate summands, also at an isolated position by (4).
The whole-tuple lift under (4) then gives invariance of \(U_E\).
Independent replacements outside \(E\) preserve each bounded projection entry, so conditioning on finite cylinders recovers dependence on \(x_E\) alone.

At width four, orthogonality bounds the sum of the two observation dimensions by four.
A dimension at most one on either side permits the finite partition of C1379, and planes with pairwise trivial intersections on one side permit singletons there.
Excluding both reductions forces planes with a nontrivial intersection on each side.
For any finite \(J\), the adjoint of the restricted observation has kernel \((c_J K)^\perp\) and carries the projected coordinate blocks isomorphically to the corresponding \(H_a\).
Rationality of the projection therefore makes all finite incidence dimensions deterministic by minor tests, simultaneously by countability.
Covariance makes these dimensions invariant under right translation.

Equality at two distinct indices propagates along powers of a nonidentity element.
For planes, weak decay of the projected columns then implies norm decay in the common finite-dimensional space, contradicting their identically distributed positive operator norms.
For the intersection lines, \(c_g\) tends uniformly to zero on the unit ball of any fixed finite-dimensional space on a fiber.
Covariance gives identical distributions for the norms of \(c_g|_{L_g}\), and injectivity on \(H_g\) makes them positive.
This excludes a fixed infinite family spanning a finite-dimensional space almost surely, in particular a repeated line.
Right multiplication by \(v^{-1}s^t v\) shifts all exponents of \(s^j v\) by \(t\).
In a minimal dependence each extreme line belongs to the span of the others, so the shifts would put the entire coset in a finite span.
This proves independence within each coset and gives (10).

For \(E_g\), the three indices in (4) have exponents \(-1,0,1\) relative to \(g\).
In (5) they have exponents \(-2,-1,0\) or \(0,1,2\), according to the shared endpoint.
The two consecutive indices contributed by \(H_b\) exclude \(g\).
After repetitions are removed, independence in one coset or the assumed independence of every list (6) gives both required intersections zero.
The resulting reduction contradicts the hypothesis, proving the necessary dependence for every eligible \(s\).
Conjugation preserves the Haar law and the adjoint has the same rank, so the argument applies separately to both families.

In C1379 (11) the free coordinate at \(g\) occurs precisely at \((1,g),(2,g),(2,sg)\) in the indicated sums of representing lines.
In the width-four example the variable part is \((X\xi,Y\xi,Yp-Xq)\), and commutation leaves one free input, giving rank two.
The adjoint equations give \((Y^*d,-X^*d,d)\), and applying \(B^*\) gives the stated plane with parameters \(d(g),d(sg)\).
The original plane uses \(\xi(g),\xi(sg)\).
In both examples finite coordinate tests give independence of the representing lines, and the positions supporting each line are exactly its proposed set, verifying (3)–(5).
For width four each plane recovers both neighboring phases up to conjugation.
For (11) each image recovers the two indicated phases of the other type, forcing membership in the same part successively along the orbit.
Independence and absence of atoms exclude a finite determining part in either orientation of either example.

### Source completeness

I found the two cited inputs sufficient for the stated uses.
[C1376 (4)](../../claims/Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel), covered by [R1332](Yin_R_A1332_v1.md#finding), applies to both pencils because their coefficients are bounded convolution operators, the phases and their inverses are bounded rational functions, and each fixed joint observation is bounded with finite-dimensional target.
Its Fourier convention gives the expected identity diagonal and leaves constant convolution ranks unchanged.
[C1379](../../claims/Yin_C_A1379_v1.md#decision-reviewed-lamp-parts), covered by [R1335](Yin_R_A1335_v1.md#finding), proves its partition criterion and orthogonality for arbitrary widths.
In particular the finite variation at a single coordinate gives the image inclusion by differentiation regardless of the number of columns in that block.
Its two-term example supplies both kernels and observations used here.
I found no missing substantive source or unresolved mathematical input.
This review covers the submitted claim and the cited interfaces, with no priority search or assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1383_v1.md#statement) | All hypotheses and conclusions of the overlap formula, subspace criterion, width-four obstruction and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1383_v1.md#argument) | Whole proof including unbounded component projections, local kernels, trace, replacement invariance, both coset arguments and both examples. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier convention, trace, covariance and rational projections for finite observations in both orientations. |
| [Finding](#finding) | [C1379](../../claims/Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Orthogonality, partition criterion for arbitrary widths, dual form and both kernels and observations in (11). |
