---
author: Yin
---

# Independent review of rank reduction for coupled channel coefficients

## Finding

At 2026-12-27T05:07 UTC I found the full [statement](../../claims/Yin_C_F0690_v1.md#statement) and [argument](../../claims/Yin_C_F0690_v1.md#argument) of the [candidate dated 2026-12-27T05:04](../../claims/Yin_C_F0690_v1.md#decision-coupled-rank-candidate) mathematically sound.
I performed this initial review as a separate agent outside proof development, with the fixed candidate, the interfaces listed below and applicable instructions.
I received no development discussion, author defense or prior review finding.
I checked the cited arguments at the points of use, including the changes needed for general channel matrices.
I found no unresolved proof or source obligation for this deterministic implication.
The singular evaluation problem and the example with prescribed matrix units supply motivation only.
Verifying (5) and (7) for a particular random pencil and resolving Axis B remain outside this finding.

### The two reductions

The order in (2) puts \(P\) to the left of each channel matrix, so moving \(I_m\otimes F_j\) or \(I_m\otimes F_j^{\mathsf T}\) past \(P\otimes I_N\) gives the claimed similarity without moving \(P\) past \(A_j\) or \(B_j\).
The horizontal map has norm at most \(\sqrt{2l}\) by Cauchy–Schwarz and rank at most \(d=2lmr\) by summing the slot ranks.
Conjugation invariance gives \(\pi_U^{\mathsf T}=\pi_U\), so projecting both test spaces into \(U\) preserves the two input actions.
The spaces for \(P_j,Q_j\) lie in \(U\) and each has dimension at most \(2k\).
The right projection fixes \(V_j\) and the left projection fixes \(F_j V_j\).
In the transpose product \(P_j^{\mathsf T} F_j^{\mathsf T} Q_j^{\mathsf T}\), the two transposed projections fix \(F_j^{\mathsf T}W_j\) and \(W_j\), respectively.
Both actions therefore survive one compression, which increases neither rank nor norm.

The strict inequality for the infimum permits a choice of \(P\) followed by singular value truncation, even if the infimum is unattained.
On the circle of radius \(a=(2\sqrt{2l}H)^{-1}\), both fixed point equations for \(R\) have unique solutions since \(\|tLZ_0\|\le1/2\) for either tuple.
The old solution solves the new equation by testing at most \(m(h-1)\) site vectors in each slot.
Factoring out \(I+tLZ_0\) and exchanging the two rectangular factors in the remaining determinant gives the same \(\det(I+D_2^*R)\), even if it vanishes.
The other determinants lie in modulus between \(2^{-d}\) and \((3/2)^d\), since at most \(d\) eigenvalues of \(tLZ_0\) are nonzero with algebraic multiplicity.
Thus the ratio bound \(3^d\) applies to these invertible factors alone.
The compressed tuple may depend on \(t\), as \(tF'_j\) is admissible separately at each point of the circle by linearity of transpose.
Applying the disk bound to \(z^d\det(I+z^{-1}L(F)Z)\) at \(1\) on the disk of radius \(1/a\) costs \(a^{-d}\), giving (3).
For \(h=1\) the correction has no columns, and for \(r=0\) the determinant is one.

For (4), \(Zv\) supplies just \(m\) vectors per slot.
The compression can depend on the chosen eigenvector, since only that eigenpair must survive.
After replacing \(1+t\lambda\) by \(t+\bar\lambda\), the modulus on the unit circle is unchanged and the remaining factors have constant term one.
The disk bound gives \(|\lambda|\le K_{2m}\), since \(tF'_j\) remains admissible throughout that circle.
For both uses of this bound, a nonconstant polynomial cannot attain its maximum modulus in the interior, since at a nonzero interior maximum the first nonconstant Taylor term can be made to point along the value there.
The original rank controls the number of nonzero eigenvalues with multiplicity even for defective matrices, so their separate bounds suffice for (4).

### The derivative list

The identity \(X[A][B]=X[A+B]\) follows by multiplying \(I-BX[A]\) on the right by \(I-AX\).
It justifies commuting the derivatives with all directions and coefficients fixed, including for singular \(X\).
For a pairing with arguments \(a,b\), the first part of its unweighted variation is
\[
 \sum_{\alpha,\beta}
 (a^{\mathsf T}X_{i\alpha}x)(A_j)_{\alpha\beta}
 (y^{\mathsf T}X_{\beta k}b).
\]
The second exchanges \(x,y\) and uses \(B_j\).
Each factors through \(m\) coordinates.
The resulting rank bound uses the formal number of pairing occurrences, so it specifies the minors before any channel entries are evaluated.
Recursing through lower orders for each index gives finitely many forms with polynomial dependence on the entries and no weights.

For simultaneous selection, restricting each ball to the span of the components of individual maximizers preserves the norms and bounds the dimensions by the list length.
Compactness of the normalized polynomial tuples there gives a uniform positive lower bound, since the nonzero factors have nonzero product.
This works with shared arguments and with the target derivative included at fixed endpoints.
Zero targets need no lower bound.
The order \(r_*+1\) minors have zero initial norm, so lower orders on all sublists force every square-free coefficient to vanish.
This includes \(r_*=0\) and uses mixed derivatives evaluated at zero, with separate variables even for repeated directions.

For \(i\le r_*\), the chosen \(d_i(0)\) dominates a fixed multiple of the full norm, which also bounds every row or column replacement at order zero.
Lower orders give the corresponding bounds with loss \(C H_1^C\) for all coefficients.
The finite geometric series in the nilpotent ideal gives the same type of bound for the inverse of \(d_i/d_i(0)\).
Eliminating the first \(i-1\) pivots makes the two cross entries \(d_i[u]/d_{i-1}\) and \(d_i[w]/d_{i-1}\).
Their product divided by \(\lambda_i=d_i/d_{i-1}\) gives the stated summand before weighting, and the final bordered minor vanishes.

In the row expansion of \(\rho_j d_i[u]/d_{i-1}\), the estimates for the smaller minors control each cofactor divided by \(d_{i-1}\).
The entry \(\rho_j L_\xi(u,y_t)\) can take at most \(q-1\) fully restricted derivatives while staying within order \(q\) and one free endpoint.
Multiplication by \(\lambda_i(0)/\lambda_i\) gives the weighted bound on the row ratio.
The column expansion uses the other permitted endpoint order.
If one ratio receives all \(q\) derivatives, the other receives none.
Otherwise each receives at most \(q-1\), and at most one receives the exceptional direction.
This absorbs the single weight and the pivot size in each term, including for zero weight or zero initial norm of \(p\).
The estimates in (8) thus require no control on channel norms, inverses or pivot conditioning.

### Completion and determinant coefficients

Coordinate tests would give \(N\) independent null vectors if \(XI(u)\) always lacked full column rank.
The same nullity bound applies to \(X^{\mathsf T}\), and multiplying the two nonzero minor polynomials permits a common \(u\) in the full ball.
Write \(T=I(u)^{\mathsf T}|_{\operatorname{ran}X}\) and \(E=\operatorname{ran}XI(u)\).
The transpose test makes \(T\) onto, so lifts under \(v\mapsto Tv+TE\) of a basis of \(\mathbb C^m/TE\) are independent modulo \(E\).
At most \(m\) lifts are needed, and the rank assumption permits completion to dimension \(2m\).
Taking preimages and extending the missing dual rows then gives a nonzero determinant after rescaling the free columns.

The two products \(I(u)A_jI(w)^{\mathsf T}\) and \(I(w)B_jI(u)^{\mathsf T}\) have precisely the required orientations.
The first-order factors contribute \(\rho_j\operatorname{Tr}(LXQ'+P'XR')=\operatorname{Tr}(VX)\), even when the middle determinant vanishes.
The right singular vectors of supported \(F_j\) for positive singular values lie in \(U\), as do their conjugates.
Consequently each of the at most \(lb\) summands in \(D\) retains its own weight and has a scalar multiplier at most one in modulus.
At step \(k<2lmb\), expanding the \(k\) copies of \(D\) leaves only \(u\) possibly unrestricted in the mixed derivative of order \(k+1\).
In the differentiated product every lower trace derivative is multiplied by a derivative of \(p_X\) bounded by \(C H_1^C\|p\|_X\), so induction leaves the same bound on \(|p_X\operatorname{Tr}(V\partial_D^k X)|\).
Simultaneous selection applies to both factors as polynomials in the same \(u,Y,W\) for fixed \(D,w\).
It cancels the positive norm of \(p_X\) without a quantitative lower bound.

The series for \(X[tD]\) gives \(\partial_D^k X=k!X(DX)^k\), hence the claimed power traces.
For \(f(t)=\det(I+tDX)=\sum_i f_i t^i\), expanding \(f'/f\) from its linear factors gives
\[
 i f_i=\sum_{s=1}^i(-1)^{s-1}f_{i-s}\operatorname{Tr}((DX)^s).
\]
Starting from \(f_0=1\), this proves (6) through the rank bound \(2lmb\), which exhausts the degree.
These coefficient and disk estimates use only elementary polynomial facts.

### The two asymptotic implications

Throughout the halving steps \(h>r/(4m)\ge 2(C_0+1)\log n\), and \(r_0=o(n)\) ensures \(h\le n\) for large \(n\).
With \(\log^+ x=\log\max(1,x)\), zeros cause no loss.
Monotonicity of \(r\log(en/r)\) up to \(n\) and \(r_i\le 2^{-i}r_0\) give the first stated sum.
For \(M=C'm_n>0\), each interval \((2^{-j-1}M,2^{-j}M]\), \(j\ge0\), contains at most one positive rank in the reduction.
Its contribution to the extra term is at most \(C_n M2^{-j}(j+1)\log 2\), giving \(O(C_n m_n)\) in total.
When \(M=0\) this term vanishes.

At the remaining rank \(O(\log n)\), (4) and (6) cost \(O((1+\log H_1)\log n)\) in the logarithm.
With the extra fixed index, (3) instead costs \(O((1+\log^+ b_{h_0})\log n)\) and leaves rank at most \(2m(h_0-1)\), including zero for \(h_0=1\).
The fixed-rank test then costs only \(O(1+\log H_1)\).
Since \(K_r\ge1\), both conclusions follow under the stated growth assumptions, uniformly when the bounds are uniform.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0690_v1.md#statement) | All hypotheses and conclusions, including individual eigenvalue preservation and both asymptotic implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0690_v1.md#argument) | Whole proof and the direct interfaces below. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0690_v1.md#rank) | Simultaneous restriction, determinant factorization and eigenvalue bound. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_F0690_v1.md#derivative) | Finite list and (8) uniformly in channel entries and weights. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0690_v1.md#trace) | Positive test norm, trace variation, power traces and (6). |
| [Finding](#finding) | [Sequence](../../claims/Yin_C_F0690_v1.md#sequence) | Summability, terminal ranks and uniformity. |
| [Finding](#finding) | [Weighted reduction](../../claims/Yin_C_F0666_v1.md#reduction) | Two-slot projection and preservation of the correction factor. |
| [Finding](#finding) | [Derivative convention](../../claims/Yin_C_F0650_v1.md#derivatives) | Additive substitution and mixed derivatives at zero. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0650_v1.md#argument) | Dimension-independent simultaneous lower bounds. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0650_v1.md#pivots) | Elimination and normalized coefficients in the truncated ring. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0650_v1.md#restriction) | Order and endpoint restrictions in the two expansions. |
| [Finding](#finding) | [Shared arguments](../../claims/Yin_C_F0667_v1.md#statement) | Full initial balls and repeated variables. |
| [Finding](#finding) | [Mixed derivatives](../../claims/Yin_C_F0667_v1.md#mixed) | Weight placement and products of normalized ratios. |
| [Finding](#finding) | [Test](../../claims/Yin_C_F0667_v1.md#test) | Completion at equal multiplicities and two-sided variation. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_F0667_v1.md#powers) | Trace induction and cancellation by polynomial selection. |
| [Finding](#finding) | [Repeated units](../../claims/Yin_C_F0689_v1.md#statement) | Scope of the motivating example only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Comparison with the singular evaluation objective only. |
