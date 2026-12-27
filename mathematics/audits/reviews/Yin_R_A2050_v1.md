---
author: Yin
---

# Independent review of the interval restrictions on signed squares

## Finding

At 2026-12-27T12:46 UTC I found that the [argument of C2083 v1](../../claims/Yin_C_A2083_v1.md#argument) establishes its [full statement](../../claims/Yin_C_A2083_v1.md#statement) for the [initial decision](../../claims/Yin_C_A2083_v1.md#decision-initial) of 2026-12-27T12:42 UTC.
The SHA-256 digest of the inspected file is `1889c497d9a07bf8f4188d4a167a9638357a223124016b6a69bad704c1fbf8c7`.
The height restrictions and the rank implication are conditional on the specified strings.
They leave existence at unbounded length and the determinant questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

I reviewed this proposal for Yin as an isolated agent with no role in its development or repair.
I received the fixed input and scope without proposer discussion, author defenses or any earlier verdict on this proof.
I formed my findings from the proposal, relevant contracts and mathematical inputs before checking the selected decisions and review coverage of its two direct dependencies.

### Inputs and anticommuting operators

In [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) the two complementary eigenspace idempotents on \(\ker C_i\) and the sign symmetry give \(\nu_{i+1}=2\nu_i\) for the summed kernel dimensions.
Boundedness of these dimensions gives injectivity on every infinite tail.
Polar decomposition in the finite matrix algebra then gives dense range.
Consequently the vanishing of the form with middle factor \(D_i-E_U D_i\) makes that factor zero by continuity on pairs of range vectors.
Coefficient restriction commutes with the two exterior multiplications since their labels lie in \(U\).
Right cosets preserve the regular laws without any assumption on the rest of the embedded group.

The lower comparison in C2074 (2) uses the singular threshold \(e^{-t}\) on \(A_i\) and \(\sqrt{e^{-t}/d}\) on \(A_{i+1}\).
The comparison is valid on each finite link.
For infinite strings the uniform positive mass at \(u=1+\log d\) follows by the marked limit of tails and divergence of the logarithm.
Iteration with \(\lceil\log_2 t\rceil\) thus gives (1) with a constant independent of the starting level.
In [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) the identity coset part of \(A_i\) is \(I-X_i\).
Its Gram matrix is bounded above by \(E_{H_i}P_i\le M P_i\), giving the second estimate of (6).
The first follows from \(aA_{i+1}^*A_{i+1}\le C_i=(I+T_i)A_i\).
The retained symmetric support is nonempty since otherwise \(MP_i\ge I\) contradicts (1).
Its labels are odd in \(H_i\), and \(H_{i+1}\) is in the sign kernel by the two restrictions in C2075 (4).

For a fixed bounded \(S\), (6) propagates \(\|A_iSv_r\|\to0\) because \(\|Sv_r\|\) is bounded.
If \(S\) anticommutes with \(T_i\), it commutes with \(C_i\), so \(\|C_iSv_r\|\le L\|S\|\|A_iv_r\|\to0\).
Yet \(\|A_iSv_r\|\ge(2-\|A_iv_r\|)/\|S^{-1}\|\) for an invertible witness.
Each such index therefore increases the dimension strictly above a space already containing \(I\).
This gives both the constant matrix bound and the stated extension to any fixed finite-dimensional space.

For finite length take \(N\) with \(k\log L-Nb_D/2<-ku\).
A gap through \(e^{-u}\) at \(s=n-N\) would give forward injectivity and hence the indicated upper bound for the logarithm by the product identity, contradicting the gap.
The backward thresholds have \(t_0=\log d+2^s(u-\log d)\).
Forward propagation from the resulting small vector costs a factor at most \((L/a)^{1-2^{-i}}\) at step \(i\).
Unbounded counts allow the first \(k^2\) indices to have distances tending to infinity from the endpoint.
The finite coefficient lists allow fixed invertible witnesses along a subsequence.
For \(r>p\), applying the same bound after commutation at \(i_p\) gives decay on \(S_pv\) at \(i_r\) with exponent at least \((u-\log d)2^{s-i_r}\).
In a dependence among \(I,S_1,\ldots,S_{k^2}\), applying \(A_{i_r}\) to the relation on \(v\) at the largest nonzero witness index leaves only that term bounded away from zero.
This proves the contradiction without any terminal sign or common choice of basis.

### Interval dimensions and the two ends

Conjugation on the group fibers by \(U_g\) gives the lifted representation and fixes every vector at the group identity.
The lift commutes with group right translations, so the trace of the small spectral projection on each auxiliary coordinate is \(\delta_j(t)\).
For closed right invariant subspaces of finite dimension in the sense of the group trace, the closed sum and intersection dimensions add to the sum of the two dimensions.
Indeed the restriction of the projection onto \(V^\perp\) to \(W\) has kernel \(V\cap W\), and its image has closure \(\overline{V+W}\ominus V\).
An injective equivariant \(B\) preserves the dimensions of both spaces and their closed sum after closing images, hence also the dimension of their intersection.
This justifies \(d(Y_p,Z_m)=d_{p,m}(C,x)\) even when ranges are not closed.

For \(m+r_C\ge p\ge n\), put \(V=E_{p+r_B}\) and \(Y=Y_{m+r_C}\).
Since \(Z_m\subseteq Y\),
\[
 d(V,Z_m)=d(V,Y)+d(V\cap Y,Z_m)
          \ge d(E_n,Y)+d(Y_p,Z_m).
\]
Here \(Y_p\subseteq V\cap Y\), and the loss is increasing in the first space by projection off the second.
The upper inequality follows by intersecting \(E_n\) first with \(Y_p\) and then with \(Z_m\).
Taking the three limits in order \(m,p,n\) after averaging gives (7) in both directions.
Propagation gives \(w(B)\le2kr_B\).
The sign on each right coset sends the two factor images to one another and preserves the traces of the corresponding intersections by its diagonal action at the identity.
Thus (7) for products and reversed adjoint products gives (8) even when the sign has no global extension.

On a good interval the iterated first estimate of (6) gives
\[
 \|\widehat A_jv\|\ge(a/L)^{2^{l-j}-1}\eta^{2^{l-j}}
\]
for unit vectors there, sufficient for (9).
The commutator with the cut has support in the two end intervals by propagation.
After projection off the two intersections, the sum of the losses bounds the dimension of the orthogonal complement of the residual kernel inside \(\operatorname{ran}p\).
On that kernel only convergence of \(Bw\) to the commutator is needed.
Each \(Pv-w\) agrees with \(v\) on the interior and is supported in the original interval, so (9) gives the interior norm bound \(e^{-t/2}\|v\|\) in the limit.
Compressing the kernel projection to the interior thus costs at most \(k|I_x^\circ|e^{-t}\) in trace.
The complementary projection costs at most its dimension, proving (10) even though \(p\) itself can have infinite trace.

At fixed \(l,j,m\) both end offsets are fixed when averaging over centers.
Further extraction for the countably many dimensions preserves the given proportions.
Taking \(l\) along the bad subsequence and then \(m\) to infinity gives \(\beta c\alpha 2^j/C\le2w(\widehat A_j)\), contrary to (8) as \(j\) increases.
Disjoint translates of the symmetric support make the real part of the compressed \(X_l\) vanish, so (6) gives the required lower bound \(1/\sqrt M\).

### Heights and virtually cyclic images

For integer translations a violation of (2) gives disjointness at every center for some fixed \(\alpha>0\).
For a real height, rounding on a rationally independent basis after clearing denominators respects every relation in the truncated subgroup.
At each fixed level the rescaled displacements converge, and for each fixed product the propagation divided by \(b_p\) is eventually bounded.
With radii multiplied by \(b_p\) the dimension inequalities hold before division and passage to the diagonal limit.
In particular the bound in (8) still uses only the initial propagation after scaling.
The strict margin \(4\alpha 2^l\) ensures disjoint translates for each fixed selected \(l\) and all sufficiently large \(p\).
Taking \(p\) first gives normalized interior length \(2(n-2m)\), so the same \(l,m,j\) argument applies.
For a tuple, the \(2K(s-1)+1\) row choices force \(s\) independent rows to work on a single label since \(|F_l|\le2K\).
The inverse norms are bounded over the finite set of row selections.

In the finite string limit each fixed word relation persists and the bounded heights have a simultaneous subsequential limit on the occupied labels.
Each membership in the limiting descent has a finite word witness in the preceding generators.
Induction and stabilization of the coefficient sums give eventual membership of each limiting odd label in the corresponding finite \(F_l\).
This suffices for the stated order of quantifiers on the lower bounds.

If the signs factor, \([\Delta_l:\Delta_{l+1}]\ge2\) eventually, so no \(\Delta_l\) can be finite.
For the right action by inverses, two points \(z^t a_i,z^{t'}a_j\) in the same interval give the quotient \(a_j^{-1}z^{t-t'}a_i\).
The repeated pair at distance at most \(s^2\) gives a nonidentity difference in the conjugate cyclic subgroup since the earlier label is outside \(\Delta_{l+1}\).
Its exponent has absolute value at least \(c_0 2^l/s\) by index multiplication and at most \(2\alpha(1+2^{s^2})2^l/s+2\).
A fixed sufficiently small \(\alpha\) contradicts this for all large \(l\).
In the integer case the sign kernel in a nonzero cyclic image is exactly its subgroup of doubles.

### The rational rank implication

Quotienting out the rational span of \(\Lambda_\infty\) leaves only finitely many classes modulo \(\Lambda_\infty\) in each fiber.
Nested nonempty sets of lifts then have a common class, and the kernel intersections stabilize at \(\Lambda_\infty\).
Thus the projected subgroups intersect trivially and the projected \(F_l\) escape every bounded set along the late indices in (3).
In particular \(r>0\).
For each finite frequency list, the rational characters separating the nonzero frequencies from \(\Gamma_j\) extend one generator at a time by divisibility of \(\mathbb Q/\mathbb Z\).
Their finite subgroup average kills all listed frequencies.
The test polynomial has integral at least a constant times \(N^{-r}\) from the box of radius \(1/N\), exceeding its exponentially small bound outside a fixed neighborhood.
Taking the union of the required finite lists gives simultaneous independent representatives in small neighborhoods of independent vectors near zero.

The residue decomposition is valid since \(v_i\) is integer valued on \(\Gamma_j\).
On each residue the enlarged output and enclosing input give a loss at least \(d_{n,m+1}(B_i,0)\), proving (11) in the stated limit order.
Dropping the central coordinate loses \(k-d_{0,m}\) dimensions from the full input dimension \(k(2m+1)\), giving (12) by polar decomposition.
The remaining finite matrix has rational group coefficients.
For \(\varepsilon<1\), a positive loss below \(\varepsilon\) proves (4) with \(b=2mk\).
It suffices to consider such \(\varepsilon\).

Otherwise every direction has a finite interval with zero loss.
Its off-center kernel has dimension \(k\), and injectivity makes the central output dense.
Each positive spectral cutoff projection for \(Y_iY_i^*\) has range in the actual range of \(Y_i\) by bounded inversion on the cutoff.
The conjugated projections remain in the finite algebra with unchanged trace.
Their finite meet has complementary trace bounded by the sum of the complementary traces, tending to zero.
This supplies dense simultaneous right hand sides without assuming arbitrary dense ranges intersect densely.

On each grid line the displayed Fourier sum solves the equation by coefficient multiplication.
Injectivity identifies the solutions at crossings.
The discrete sums in each coordinate vanish off the specified residue interval, and the bound on \(N\) separates all frequencies of the product with \(A(\theta)\).
This gives the exact equation (13).
The full lift on \(\mathbb Q^r\) allows all other levels to act there.
Independence of the forms and escape give a single later level avoiding the finite difference box.
Propagating its lower bound back yields a positive constant on the fixed box independent of the right hand side.
Evaluation at zero costs at most \(|\mathcal B|^{1/2}\) in norm, so the bounded solution map extends by density and contradicts (1) by injectivity.

For a finitely generated abelian image, the finite kernel of the free projection intersects the descending tails in an eventually constant subgroup.
Equality after projection with a later tail element would therefore already put the tested label in that tail.
This verifies the torsion reduction and the example with eventually descending support images.
The reference to [A0001](../../tasks/Yin_T_A0001_v1.md#contract) is conditional since rank equals the column count minus the kernel dimension with the summed trace.

### Source scope

I checked [R2041](Yin_R_A2041_v1.md#finding) and [R2042](Yin_R_A2042_v1.md#finding) at the inputs above, retaining their coverage of the determinant formula and subgroup estimates without re-auditing the upstream negative example.
For the projection calculations I checked the [Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), [Proposition 2.2.4, p. 34](../../literature/pdf/AP18.pdf#page=40) and [Proposition 2.4.5, p. 37](../../literature/pdf/AP18.pdf#page=43).
They give polar decomposition inside the algebra and equivalence of the two projection differences, applicable in the right translation commutant with the summed trace on finite projections.
The closing reference to C2076 is contextual and supplies no implication used here.
I found no unresolved source dependency in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2083_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T12:42 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2083_v1.md#statement) | All hypotheses and conclusions, including real and several heights, virtually cyclic images, finite strings, constant splittings and (3)–(4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2083_v1.md#argument) | Whole proof including (6)–(13), the order of limits, rational forms, simultaneous solution and abelian torsion reduction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Fixed signed squares, kernel and determinant recurrence, finite spectral comparison, marked limit and uniform lower bound on every infinite tail. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Identity coset in (2), support groups and descent in (3)–(5), uniform compression and the nonempty odd symmetric support. |
| [Finding](#finding) | [R2041](Yin_R_A2041_v1.md#finding) | Independent coverage reused for the C2074 determinant, marked limit and singular comparisons. |
| [Finding](#finding) | [R2042](Yin_R_A2042_v1.md#finding) | Independent coverage reused for the C2075 coset formula, sign kernels and iteration of the compression bound. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Background for closed image dimensions and the projection difference formula in the finite trace calculations. |
