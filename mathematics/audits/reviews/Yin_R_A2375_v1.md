---
author: Yin
---

# Division and bounded matrix tests for extreme ranks on the free group of rank two

## Finding

At 2026-12-29T18:20 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2405_v1.md#statement) and [argument](../../claims/Yin_C_A2405_v1.md#argument) of C2405 v1.
I worked in an isolated agent context outside proof development.
I received the fixed Claim, Task scope, applicable instructions and necessary mathematical inputs without prior verdicts on C2405, development discussions or author defenses.
I formed my findings before consulting the reviews of the dependencies.
The inspected working copy of C2405 had Git blob identifier `5f9e62a7d4f2803115d0c342d6e42d579fb93130`.
The Task and bound Claim inputs other than C2405 match commit `51df165c58c34d839f49f65ce434cb24be5fb489`.

**The proof establishes all three assertions, including extremality among all normalized Sylvester ranks.**
The cutoff \(2N+2\) suffices for agreement on every matrix of group trace rank at most \(N\).
This finding concerns the tracial specialization in [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) on this group only and gives no Task completion judgment.

### Restriction and trace

In the parity graph each reduced word lifts uniquely from the first vertex and is closed exactly at even parity.
Inserting paths in the single tree edge gives the three loops \(r,srs^{-1},s^2\).
Reading the remaining oriented edges recovers every reduced word in these loops, proving freeness.
In the right basis \(1,s^{-1}\), the identities \(k s^{-1}=s^{-1}\alpha(k)\) and \(s=s^{-1}w\) give the asserted diagonal action and the two columns for \(s\).
Conjugating twice by \(s\) gives conjugation by \(w\), as required for \(\alpha(v)\).
The matrices in (3) are unitary, so the representation extends to the full group \(C^*\)-algebra.

The normalized trace on \(M_2(P)\) halves the summed subgroup trace of the range projection, giving (4) for rectangles.
On the regular representation, identifying the two cosets with two copies of \(\ell^2(K)\) gives the same formula since both diagonal group traces extract the identity coefficient.
Thus the rank of \(\widetilde M\) for the group trace of \(K\) equals \(2g(M)\).
At infinity this proves equality of ranks with \(g\).
Integrality also follows directly from C977 with scalar coefficients, or by restricting the free group rank of C2403 to the free subgroup on \(u,v\) and identifying it with \(G\).
C2393 v2 gives extremality of an integral rank by the endpoint values of unary dimensions, and C988 also applies with trivial coefficient group.

Taking \(q=2N\) in C2403 gives (2) with the stated support bound, independent of the word lengths and matrix sizes.
The size bounds include empty rectangles, and \(N\ge1\) includes all scalars, on which the regular representation is faithful.
Formula (4) halves all integer affine coefficients in the finite minimum of C2403.
Finite masses are continuous coordinates since their singletons are clopen.
The diagonal entries of each represented word come from the subgroup ring, so trace continuity follows from C2403 on words and then by uniform approximation on the full algebra.

For \(a:=\operatorname{Re}T\) the bound \(\|a\|\le1/2\) gives \(\operatorname{Re}Y=(1-a^2)(1+a^2)^{-1}\ge3/5\).
An arc around \(-1\) therefore cuts out a nonzero projection only in the Haar coordinate.
The join of its \(K\)-conjugates has nonzero first entry in the center of \(P\), hence equals \(e_{11}\).
The second projection is its complement, and \(e_{11}s e_{22}\) in the representation gives \(e_{12}\).
The first corner contains the generators of \(P\), so the generated von Neumann algebra is the full \(\mathrm{II}_1\) factor \(M_2(P)\).
A tracial state in a proper convex decomposition is dominated by a multiple of the given trace.
As in C2402, Cauchy–Schwarz gives a representing vector in tracial \(L^2\), central by the trace identity and normality of both actions.
Commuting with the matrix units makes it a repeated diagonal vector, and the central vector conclusion of C2402 makes that vector scalar.
Normalization proves trace extremality.

### The two evaluations of the border

For each entry the two defining rows solve for the inverses of \(1+v,1+w\) applied to \(u^{2m-2-a-b}\) times the input.
The remaining factors in \(\eta\) use coefficients in \(\mathbb Q(\mathrm i)\), giving \(2m^2\) extra rows and columns over the asserted ring.
In the first component both pivots have bounded inverses by the Cayley identities.
In the other component \(1+U\) has zero kernel and full range support by Haar measure, so its conjugate by \(Z\) has an affiliated inverse.
The other pivot \(1+Z\) is unchanged.
Eliminating the pivots in the first component gives rank \(2m^2+\sum_j\mu_j\min(m,j)\) by C2402.
At infinity invariance of the group trace under \(\alpha\) gives the same full value on the conjugate.

For a finite point mass C2402 permits replacing \(T\) by \(X_j\) in the joint law with \(U\).
The bounded Cayley functions preserve this identification by continuous functional calculus.
Independent Haar coordinates satisfy C2400 by successively excluding the zeros of nonzero polynomials in each variable.
The Laurent vertex and one-variable edges use the prescribed coordinate maps, including the repeated \(u\) slot.
Sending every coordinate to \(tI_m\) satisfies \(uS_b=S_bv_b\) for any invertible \(S_b\).
The normalized rank of a specialized vertex matrix is its field rank after substitution, bounded above by its generic rank by minors.
Each edge retains its full fraction field rank since \(t\) is transcendental.
Thus the specialized rank lies below the greatest rank with those new vertex values, which C983 bounds by the original graph rank.
This comparison allows arbitrary invertible \(S_b\), with \(s_b^{-1}\) evaluated at \(S_b^{-1}\).

For \(j\ge2\) take \(S_1=aI_m,S_2=bI_m\) with \(ab\ne0\) and \(a^2\ne b^2\), holding the other matrices fixed and invertible.
The differential of the two unscaled sums in the first two matrix arguments has determinant \(a^{-2}-b^{-2}\ne0\) in each pair of entries.
The map is smooth on the open set of invertibles and its complex differential is also invertible as a real map.
The implicit function theorem applied to the two sums minus a variable target therefore gives an open set of values.
The rescaling and linear change to \(A,B\) are invertible.
After clearing coefficients in \(t\), a polynomial relation would have every coefficient vanish on this open set, proving independence over \(\mathbb C(t)\).
In particular \(1\pm\mathrm i A,1\pm\mathrm i B\) are generically invertible, and they are invertible in the original model by selfadjointness.
Elimination of the same triangular denominators in C2398 subtracts equal pivot sizes on both sides of the comparison.

Conjugation fixes the scalar \(tI_m\), so the second Hankel argument becomes \(\eta(t)I_m+\mathrm i B\).
Independence permits testing the resulting rational determinant at \(t=1\), real diagonal \(A\) with distinct entries and \(B=ee^{\mathsf T}\) for the column \(e\) of ones.
All denominators exist there, including \(1+t\), and \(L:=\gamma(A)\) has distinct nonzero entries on its diagonal.
After the two indicated block multiplications, the output at row \(a\) on inputs \(x_b\) is
\[
               \mathrm i\sum_{b=0}^{m-1} L^b e\,(e^{\mathsf T}L^{-a}x_b).
\]
The Vandermonde matrices for the diagonal entries and their reciprocals are invertible, so vanishing first forces every coefficient and then each \(x_b\) to vanish.
This includes \(m=1\).
The specialized Hankel rank is \(m^2/m=m\), giving full normalized rank \(d_m\) for the border.
Domination proves (5) at all finite indices under consideration.
Concavity and the size bound give equality on finite mixtures, and continuity extends it to all probabilities on \(J_2\).

Averaging the two border ranks proves (1).
The first differences of twice the deficits give \(\mu\{j<m\}\), determining all finite masses and the residual mass at infinity.
Equal tracial states give equal ranks by the spectral measures of bounded Gram matrices.
The probability space is compact since the finite masses range over the closed subset of the countable cube with all partial sums at most one, and continuous functions on \(J_2\) have uniformly small tails after subtracting their value at infinity.
Both injections into the Hausdorff targets are therefore embeddings.
At the first positive finite mass the deficit at \(j_0+1\) is \(\mu_{j_0}/2\), strictly between zero and one.
In particular \(\delta_{2N+2}\) and \(\delta_\infty\) witness the claimed failure of detection at every \(N\).

### Arbitrary convex components

Suppose \(\mu\) has positive mass at some finite index, and let \(j_0\) be the first such index.
For \(m=j_0+1\) the first kernel has dimension \(\mu_{j_0}>0\), and the second kernel has zero dimension.
Some coordinate image in the first must have positive dimension since the kernel is contained in the product of those images.
On affiliated columns, a projected system \(Sx=0,\ y=Cx\) has image the full summand of the range projection of \(C\pi_{\ker S}\) by inversion between supports.
This agrees with C982 by subtracting the dimension of the kernel of the projection.
Thus in the tracial model \(E_n\) is supported under \(e_{11}\) and increases to it by the same central join argument as for the arc.
The corresponding translates by \(s^{-1}\) increase to \(e_{22}\).
Normality of the trace gives the dimension limits.

For a nonnegative affine error \(f_n\), each component value is at most \(f_n(p)\) divided by that component's fixed positive weight.
The intersection dimension and the deficit of the sum of \(E_n,s^{-1}E_n\) are such errors by C982.
The addition map on their product has kernel of the dimension of their intersection, and the two formulas have equal dimension by invertibility of \(s\).
Hence \(2d_\zeta(E_n)\to1\) for each component.
Only dimension errors valid on all modules are transferred.

Put \(\epsilon_n:=1/2-d_p(E_n)\).
For \(A\) of size \(h\times d\) over the subgroup, the sum of \(AE_n^d\) and \(E_n^h\) lies in the first corner in each output at \(p\).
The addition identity bounds the error in (6) by \(h\epsilon_n\) there.
Restricting the first input corner to \(E_n^d\) loses at most \(d\epsilon_n\) in image dimension by the kernel formula, proving (7).
The first error transfers to both components.

For both components the image dimensions increase with \(n\) and are bounded by the matrix sizes.
Thus each coordinate converges, giving the same limits along every simultaneous subnet.
For each component, doubling the limits gives normalization, zero and block additivity.
Projecting an upper triangular image onto its lower block gives the second diagonal image, with the first diagonal image contained in the kernel.
For \(AB\) with \(B\) of size \(d\times k\), applying \(A\) cannot increase \(d_\zeta(BE_n^k)\).
Intersecting \(BE_n^k\) with \(E_n^d\) loses \(o(1)\) by (6) for \(B\).
The image loss under \(A\) is at most that loss since the smaller kernel is included in the larger one.
The intersected image lies in \(AE_n^d\), giving the other product bound in the limit.
These are normalized Sylvester ranks on \(\mathbb C K\) whose convex combination is \(\rho\) by (7).
Extremality in C2403 identifies both limits with \(\rho\).

Ordering the coordinates by coset gives \(M J_d'=J_h'\widetilde M\) by the right basis calculation.
The input \(J_d'E_n^{2d}\) is \((E_n+s^{-1}E_n)^d\), so the first image deficit at \(p\) is bounded by \(d(1-d_p(E_n+s^{-1}E_n))\).
The second deficit is nonnegative by applying \(J_h'\) and tends to zero at \(p\) by (4) and (7).
Both transfer to each component, where the subgroup limit for \(\widetilde M\) already gives \(\rho(\widetilde M)/2\) before application of \(J_h'\).
Consequently \(\zeta(M)=p(M)\) for every \(M\), without an operator model for either component.

### Source scope

I checked the cited Claim arguments at the indicated uses and the corresponding coverage of [R935](Yin_R_A0935_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding), [R946](Yin_R_A0946_v1.md#finding), [R2369](Yin_R_A2369_v1.md#finding), [R2366](Yin_R_A2366_v1.md#finding), [R2370](Yin_R_A2370_v1.md#finding), [R2372](Yin_R_A2372_v1.md#finding) and [R2374](Yin_R_A2374_v1.md#finding).
For affiliated images I also checked C837 and [R791](Yin_R_A0791_v1.md#finding) at the projection identity.
I found the recorded source evidence sufficient, including the finite-dimensional real implicit function theorem applied above.
I used the source inspections at their recorded depths without reauditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2405 statement](../../claims/Yin_C_A2405_v1.md#statement) | Both embeddings, the representations, all three assertions and the scope of agreement on matrix ranks. |
| [Finding](#finding) | [C2405 argument](../../claims/Yin_C_A2405_v1.md#argument) | Whole proof through (1)–(7), including the two cosets, specialization, factor, dimension estimates and recovery of both convex components. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Tracial specialization and comparison of rank tests on the indicated group only. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank and integrality for free Haar letters with scalar coefficients. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on all left modules, inclusions, products, intersections, sums, projections and image losses. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest compatible graph rank and monotonicity at fixed edge ranks. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Extremality at the regular representation with trivial coefficient group. |
| [Finding](#finding) | [C2393 v2](../../claims/Yin_C_A2393_v2.md#decision-reviewed-division-face) | Division criterion, unary dimensions and extremality at integer ranks. |
| [Finding](#finding) | [C2398](../../claims/Yin_C_A2398_v1.md#decision-reviewed-unbounded-matrix-tests) | Common full denominators and order comparison after elimination. |
| [Finding](#finding) | [C2400](../../claims/Yin_C_A2400_v1.md#decision-reviewed-rational-optimizers) | Greatest rank on the reduced graph with product Haar vertex and Laurent coefficients. |
| [Finding](#finding) | [C2402](../../claims/Yin_C_A2402_v1.md#decision-reviewed-factorial-realization) | Finite point mass law, spectral bound, Hankel values, factoriality and dominated traces. |
| [Finding](#finding) | [C2403](../../claims/Yin_C_A2403_v1.md#decision-reviewed-star-ranks) | Cayley chart, subgroup extremality, greatest rank at infinity, finite minima, continuity and the bound at \(q=2N\). |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses and projected images over the affiliated algebra. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 on normalized rectangular Sylvester ranks and faithfulness. |
| [Finding](#finding) | [de Oliveira](../literature/dO14/Yin_U001.md#do14-u001) | Journal Theorem 5, p. 214, for local solvability of the two sums with target as parameter. |
| [Finding](#finding) | [Munkres](../literature/Mun00/readme.md#yin) | Compact products, continuous injections into Hausdorff spaces and pointwise topology in §§26, 37, 46. |
