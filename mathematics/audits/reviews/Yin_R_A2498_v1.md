---
author: Yin
---

# Comparing a group height with finite restrictions by a permutation action

## Finding

At 2026-12-30T08:10 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A2522_v1.md#statement) and [argument](../../claims/Yin_C_A2522_v1.md#argument) in the uncommitted version of 30 December 2026 identified by the [initial decision](../../claims/Yin_C_A2522_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the fixed candidate and its required mathematical inputs without prior findings on the candidate, development discussions or author defenses.

I find the proof complete for the single height, both assertions of (2), the optional support statement, (3) with coupled blocks and the examples under the specified simultaneous choice.
The exceptional parameters in the projection comparison may depend on the metric.
The argument gives no general permanence theorem for the determinant sign.

### Selection and support

The subgroup inclusion for doubling takes the regular operations and integral maps to the required ones and preserves spectral distributions with the same trace.
Consequently each pullback satisfies C676, and the difference between the average of the first \(k\) pullbacks and its next pullback tends to zero coordinatewise by the uniform coordinate bounds.
All twists lifted from \(J\) commute with doubling, so the compact limit retains \(h(\Delta_\pi W)=m h(W)\), where \(m\) denotes the size of the permutation set.
This only needs the lifted actions.
The rank limit for the resulting height on \(U\) uses the general submodularity and near-minimum argument in C1286 and C730, which does not require invariance under the other twists of \(U\).
Also \(U\) is torsion-free since its quotient \(J\) and its lamp subgroup are.
For the trivial subgroup in C1286 (2) the commutation condition is automatic and the finite-conjugacy subgroup of \(U\) is torsion-free, giving the scalar minimum for this height.

For a polynomial inverse, doubling fixes the objective and thus the unique rank limit at a differentiability point.
Only the zero lamp vector is divisible by every power of two.
Conjugating a remaining label \(g\) by the \(k\)-th power of the lamp product adds \(k(1_X-1_{gX})\) to its lamp vector.
The product fixes the metric and preserves the height, so square summability excludes \(gX\ne X\).
This gives support on \(J_X\) before restriction to \(J\).

### The compressed determinant

The twist on \(H\) suffices because the inverse form lies over \(H\).
Its diagonal blocks after twisting are all \(C^{-1}\).
In the weighted inequality for each coordinate projection the transformed operator is a coisometry, and restriction to a subspace therefore has nonpositive singular logarithm.
At \(v>t\) the image costs at least \((v-t)\) times its dimension.
All \(m\) image dimensions vanish in the limit on a minimizing sequence, forcing the domain dimensions to tend to zero.
The lower metric bound and zero trial then give \(j_{D_*}^U(v)=0\).

With sites indexing rows, \(g u_{g^{-1}x}^i=u_x^i g\) gives the stated direction of the intertwiner, also for the square roots by uniform approximation.
The torus determinant is a product of differences with integrable logarithms of mean zero, including the empty product for \(m=1\).
Thus \(V\) is injective with dense range, so no kernel term or dimension loss occurs in (4).
For \(Z_a\) the rank distance of projections is preserved by the bounded isomorphism as it preserves dimensions of joins and meets.
The bounded Gram matrices therefore converge in moments, and the zero masses converge by injectivity of \(V\).
After subtracting these masses the continuous truncations \(\log\max(s,\eta)\) give the required upper limit as \(\eta\downarrow0\).

For the limit space set \(Q=P_Z^{\oplus m}\) and write \(G=V^*V\).
Each copy entry of \(G\) is scalar on the original coordinates and invariant under \(J_X\), so \(Q\) commutes with \(G\).
On \(Q\) the Gram matrix of \(VQ\) is precisely the restriction of \(G\).
For a bounded truncation of its logarithm, the trace of the product with \(Q\) factors entrywise since only identity coefficients can pair between \(J_X\) and the lamp subgroup.
The upper spectral bound and integrable log determinant give integrability of the negative part, allowing removal of the truncation.
The result is \(d(Z)\) times the trace logarithm of the Gram matrix on the copy indices, with no division by \(m\).
This vanishes, and (4) forces \(0\le m j_D^U(v)\le0\).
Density of differentiability points and continuity give the result at \(t\).

### Quantifiers and finite restrictions

Restriction preserves nonnegativity on every trial, and the union of any finitely many supports permits one choice of the action.
The inequalities at all trials and the twist equalities are closed conditions on heights.
Compactness therefore handles all sizes and polynomial tests simultaneously.
For clipping a selfadjoint approximant \(X\) to \(Y\) in the spectral interval of \(R\), one has \(\mathrm t((X-Y)(Y-R))\ge0\) by separating the upper and lower excesses.
This gives the square norm estimate even for noncommuting matrices.
Uniform positive bounds allow inversion and compression logarithms to pass to the limit on each trial.
The factor \(e^{-\epsilon}\) in the scalar comparison costs at most \(\epsilon\) times the dimension, exactly covered by changing \(t\) to \(t+\epsilon\).

In (5) the identity coefficient of \(x^{-1}Ry\) is the coefficient at \(xy^{-1}\).
For a fixed metric there are only countably many finite sets, each with finitely many possible slopes.
Nesting gives the same minimizer \(S\) just to the left away from breakpoints.
In a unimodular basis extending its primitive lattice, the inverse of the quotient metric is the lower diagonal block of the inverse form in the new coordinates, namely \(\Lambda R_E\Lambda^*\).
Integral lifts and the basis of \(S\) generate the full preimage lattice.
Subtracting the cost of \(S\) from that of each preimage proves the quotient minimum is zero at \(t-\delta\).
The positive regularization permits a singular \(BRB^*\) and costs at most \(\delta/2\) per dimension in the scalar comparison for sufficiently small \(\epsilon\).
The same height applies to \(D'\) in the quotient size.
Contractivity now forces \(d(BW)\to0\), hence \(BP_t^J(D)=0\) by rank convergence.
This includes \(S=0\), and full \(S\) imposes no condition.
Evaluating \(B_E z\) at \(g\) tests precisely \(z(xg)\), giving all right cosets together.
For normal \(N\) with residually finite quotient, the finite quotients through \(J/N\) in C2352 (3) separate every label outside \(N\) at every differentiability point.

### Integration and examples

Bounded elimination on the two complementary corners gives \(j_D^J(0)=\ell D+j_R^J(0)\) by height symmetry.
For a trial over \(A\), the expectation of the compressed \(R\) is the compression of \(E_A R\).
Conjugation by the inverse square root of that expectation gives trace equal to the corner dimension, hence nonpositive trace logarithm.
Together with the common abelian height and \(E_A R\le R'\), this proves \(j_R^J(0)\le j_{R'}^A(0)\).
The same complement formula on \(A\) uses \((R')^{-1}\) for the minimizing projections in C2521 (8).
Both projection families vanish above \(L\), giving the asserted integral endpoints.
After direct summation, inclusion makes the dimension in the kernel of the common \(T\) at least as large on the right as on the left, so subtraction preserves the inequality for every stated \(T\).

In (6) the embedding retains both the lamp function and the acting element, and the finite image of \(\langle F\rangle\) acts freely on itself by left translation.
The optional right shift by an element of infinite order commutes with the full left action and has infinite orbits on nonempty finite supports.
For the free basis tests the injective expansion in C744 v2 separates the finite list at one finite degree over \(\mathbb F_2\).
The positive-degree ideal there is finite and nilpotent, so adding the identity gives a finite 2-group.
The trivial image handles an empty list of nonidentity words.
In the induction \(L\) projects trivially to \(Q\), hence the sets \(q_i^{-1}L\) are disjoint.
The top entries lie in \(L\), and its finite translates of all lamp supports suffice for every product.
Restriction to \(L\) followed by descent of the lamps constant on fibers of \(\phi\) respects left translation.
It sends the generators to the section images of \(p_i\), whose generated group is the embedded \(P\) by the displayed cocycle and evaluation at the identity.
The resulting assignment on all \(X_q\) is equivariant even if \(\pi(P_0)\) is proper.
C700 tests both \(K\) and \(Q\) at the same choice, including the successive cyclic wreath products and the single infinite cyclic wreath product over the product of the chosen towers.
Its nonhalting case places the free kernel of countably infinite rank inside \(F(Q)\) already for \(K\).

### Sources and limits

The direct citations support the uses listed below.
C704 supplies the Vandermonde calculation and circle integral, while the logarithm on the limiting space is justified locally.
C2421 is used only for the corner calculation, and C555 only for the section formula, verified again in the candidate.
I found no missing mathematical source at this scope.
I checked the cited interfaces against their stated assumptions and relevant arguments without reauditing the entire upstream proofs, reproducing the background searches or assessing completion of A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2522_v1.md#statement) | All hypotheses and conclusions, including quantifiers, exceptional parameters, optional support and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2522_v1.md#argument) | Whole proof through (6), the right shift, free group construction and finite products. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Compactness, height inequality, symmetry, inner invariance and restriction. |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Twists, minimizing projections, finite quotient support, blocks and integral of dimensions. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Scalar minimum on the torsion-free extension, abelian height and general metric argument. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Weighted inequality, rank limit, primitive bases and simultaneous twist choice. |
| [Finding](#finding) | [C704](../../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) | Commuting lamps, Vandermonde identity and logarithm of a difference. |
| [Finding](#finding) | [C2521](../../claims/Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Largest rational minimizers, nesting, subgroup and order comparisons and abelian identification (8). |
| [Finding](#finding) | [C2421](../../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Schur computation in (6) only. |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) | Semidirect product (8), nonhalting kernel (12) and simultaneous determinant list before reduction. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Free group expansion in positive characteristic. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Section embedding with the left translation convention. |
| [Finding](#finding) | [C2519 v2](../../claims/Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Earlier assumption on the vertex subgroup \(S(J)\) for comparison only. |
