---
author: Yin
---

# Can the singular mass above the Brown rank be controlled for a tensor difference?

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the tensor kernel formula of [C992](../claims/Yin_C_A0992_v1.md#statement).
Let \(X,Y\) be square integral matrices on separate groups \(G,H\) satisfying the determinant sign separately.
I want a lower bound for \(\mathcal P(X\otimes I-I\otimes Y)\) with the full product of the summed traces and no rank denominator bound.
A positive result should handle collisions between nontrivial generalized kernels, where the normal substitutions do not see all positive singular values.
[C1566](../claims/Yin_C_A1566_v1.md#statement) resolves a related logarithmic comparison with a finite scalar polynomial matrix.
Here both matrix orders are finite but the two coefficient algebras can be infinite.

## A nilpotent input

Start with \(X^a=0\).
On affiliated columns split \(X\) into chains of lengths \(1\le m\le a\).
Choose initial injections \(R_m\) for the chain generators, and let \(S\) map the standard chain on \(m\) copies of the generating space to the columns \(X^{m-1}R_m,\ldots,XR_m,R_m\).
Use the standard shift \(J_m\) with ones above the diagonal.
Let \(B_m\) be the bottom column \(X^{m-1}R_m\) and \(C_m\) the last column of \(S^{-*}\) for that chain.
For a family of columns indexed by \(m\ge j\), write \(B_{\ge j},C_{\ge j}\) for the corresponding row of maps.
Each is injective on its own domain.
The images are \(\ker X\cap\operatorname{im} X^{j-1}\) and \(\ker X^*\cap\operatorname{im}(X^*)^{j-1}\) respectively.
The change of metric formula of [C347 v7](../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) suggests the correction
\[
 c_j=\mathcal P(B_{\ge j})+\mathcal P(C_{\ge j}).
\]

In the standard chain the kernel of \(J_m-Y\) is the trajectory \(x,Yx,\ldots,Y^{m-1}x\) on \(\ker Y^m\).
The adjoint kernel is the reversed trajectory on \(\ker (Y^*)^m\).
The omitted logarithm of \(J_m-Y\) should equal the sum of \(\mathcal P(Y^m)\) and these two trajectory volumes, by eliminating the identity pivots.
Under conjugation by \(S\otimes I\), the two volumes become those of the transformed trajectories.
Project each transformed trajectory onto the bottom row space of \(X\) or \(X^*\) tensored with the successive orthogonal differences of \(\ker Y^j\) or \(\ker(Y^*)^j\).
Terms of positive degree in \(Y\) or \(Y^*\) go to earlier layers.
The diagonal maps are \(B_{\ge j}\) or \(C_{\ge j}\) tensored with identity.
Writing \(p_m\) for the dimension of the generating space and \(d_j(Y)=\dim\ker Y^j-\dim\ker Y^{j-1}\), this should give
\[
 \mathcal P(X\otimes I-I\otimes Y)
    \ge\sum_m p_m\mathcal P(Y^m)+\sum_j d_j(Y)c_j .                  \tag{1}
\]

## Paying for the two end maps

Write \(I_j=\operatorname{im} X^j\), with \(I_0\) the full space.
Restrict \(S\) to the standard range of \(J^{j-1}\), giving a similarity \(S_j\) onto \(I_{j-1}\).
The kernel end columns there are exactly \(B_{\ge j}\).
For the dual top columns \(C'_j\) in the shortened chains, the equality
\[
              C_{\ge j}=(X^{j-1})^*C'_j
\]
follows by pairing against \(S\) and shifting the standard columns by \(j-1\).
The image of \(C'_j\) is \(I_{j-1}\ominus I_j\).
Hence
\[
     c_j=\mathcal P(X|_{I_{j-1}})
                        +\mathcal P((1-P_{I_j})X^{j-1}).
\]
The two terms are at least \(H(\ker X\cap I_{j-1})+H(I_j)-H(I_{j-1})\) and \(H(I_{j-1})-H(I_j)+H(\ker((1-P_{I_j})X^{j-1}))\) by [C676 (1) and (5)](../claims/Yin_C_A0676_v1.md#statement).
Thus each \(c_j\) is nonnegative without any sum over \(j\).
Crucially we only need **one** nilpotent input with an arbitrary operator on the other side, and a lower bound for each of the finitely many powers on that side.

## Beyond nilpotence

Try to use finite chains for a primary summand of \(X\) at \(\lambda\), subtracting the remaining full Brown logarithm for \(X-\lambda\) when computing each \(c_j\).
The missing terms are coupled to \(Y\) through \(d_j(Y-\lambda)\).
A simultaneous full contribution for \(Y\) and \(X\) could count the same noncolliding pair twice.
For a lower bound it would still suffice to bound the overcount above by the positive logarithms, paying a term at most linear in the product of the matrix sizes at bounded norm.
The difficulties are interactions among nonorthogonal primary spaces, passage through arbitrarily long chains with no bounded similarity, and algebraic coefficients at nonrational \(\lambda\).

## A simpler filtration for arbitrary polynomial matrices

For the initial reuse search I checked [L147](../ledger/Yin_L_A0147_v1.md), [C1014](../claims/Yin_C_A1014_v1.md#statement), C1566, C676 and the preceding tensor and orbit results.
After consulting the local literature and public discovery scope in C2516 I searched for logarithms of tensor differences, Sylvester operators, Kronecker sums and pseudodeterminants of Jordan blocks, without finding the desired inequality there.

Use \(P(t)\) rectangular over the other group \(H\).
Keep the nilpotent similarity \(X=SJS^{-1}\) and write \(K_j=\ker P(J_j)\), where the shift acts downwards.
The increment \(\delta_j=\dim K_j-\dim K_{j-1}\) decreases since the shift takes the successive quotients injectively into the preceding ones.
In all \(K_m\) with \(m\ge j\), the input restricted to the first \(j\) levels has kernel \(K_j\), with the same last-coordinate space.
For the adjoint, use the reversed levels.
Their increments differ by the row count minus the column count.

Let \(b_j\) be the logarithm of the map induced by \(S\) from \(\ker J^j/\ker J^{j-1}\) to the same quotient for \(X\).
Let \(c'_j\) be the corresponding log for \(S^{-*}\) and the adjoints.
By projecting each transformed kernel onto the orthogonal differences of these flags, its volume term is bounded below by the sum of \(\delta_j b_j\) and similarly for the adjoint.
The dimension difference cancels the determinant power from the rectangular similarity.
Most importantly,
\[
                 \sum_{j\le l}(b_j+c'_j)=\mathcal P(X^l)
\]
by the change of metric applied to the power, since every \(J^l\) has all nonzero singular values one.
Summation by parts therefore gives
\[
  \mathcal P(P(X))\ge\sum_m p_m\mathcal P(P(J_m))
                        +\sum_{l\ge1}(\delta_l-\delta_{l+1})\mathcal P(X^l).
\]
This test needs no height, just the two separate signs and the actual ranks of the finite sections.
For the tensor difference the coefficient of \(\mathcal P(X^l)\) is precisely the trace multiplicity of the chains of length \(l\) at zero in \(Y\).

## The projection volumes must be included

The displayed lower bound using all of \(\mathcal P(P(J_m))\) this way is premature.
In the kernel flag the projection from \(K_j\ominus K_{j-1}\) to the last coordinate can have negative logarithm.
There is an analogous term on the reversed adjoint flag.
By [C676 (1)](../claims/Yin_C_A0676_v1.md#statement) for the integral projections to the last coordinate, the sum of those losses through \(m\) is at most \(H(K_m)+H(\ker P(J_m)^*)\).
This is paid for by \(\mathcal P(P(J_m))\) on the coefficient group, but the remaining term may be smaller.
Consequently the nilpotent substitution should still have nonnegative logarithm, with only the weighted \(\mathcal P(X^l)\) terms on the right.

For several algebraic eigenvalues use \(P(J_m(\lambda))\) on the other group.
The preceding height is not directly available over number fields with the usual adjoint at every embedding.
Instead consider \(A(t)=P(\lambda I+tJ_m)\), a polynomial with integral algebraic group coefficients for algebraic integer \(\lambda\).
The leading term of \(\mathcal P(A(t))\) as \(t\downarrow0\) should contain exactly the projected kernel volumes after the slope is subtracted.
Use \(A^\sharp(t)A(t)+t^L I\) for \(L\) large, with formal adjunction of the coefficients only.
On the distinguished real ray the Gram matrix is positive before adding \(t^L I\).
By the potential formula, any finite radial order there bounds the circular order from above.
At each Galois embedding apply the determinant Cauchy–Schwarz inequality to the two augmented columns on the circle, pairing the adjoints with the permutation from [C2611](../claims/Yin_C_A2611_v1.md#embeddings-of-a-product-with-its-adjoint).
The exponents of all the embedded circular means are identical by [C1514](../claims/Yin_C_A1514_v1.md#statement) and equality of the section ranks.
Their collective intercept is nonnegative by C2611 for the integral algebraic sections.
This would pay for the projected kernel volumes without a separate Galois height.

## Truncation for arbitrary integral input

Take \(X\) integral of bounded norm and no nilpotence assumption.
Fix finitely many full orbits of atoms and first restrict \(X\) to \(E=\ker F(X)^N\), with \(F\) their squarefree monic polynomial product.
Forms on the complementary compression can be compared to their Brown law for the top part of the spectrum as in C2612, using its unchanged continuous measure and reduced atomic weights.
Those weights remain constant on each orbit at every finite truncation.
Upper triangular compression gives a lower bound for the logarithmic integral of the largest masses up to the sum of the two tested ranks.
The actual rank can exceed that sum, but \(E+\operatorname{im} F(X)^N\) has codimension \(\dim\ker F(X)^{2N}-\dim\ker F(X)^N\).
On the image the generic rank bound for \(P\) applies as in C1512.
The excess thus vanishes as the selected atoms and powers exhaust the atomic mass.

On \(E\) use the metric correction of the kernel flag, ordering the steps \((\lambda,j)\) by decreasing \(\delta_{\lambda,j}\), the increments of the dimensions of \(\ker P(J_j(\lambda))\).
Use the same order on the conjugate adjoint flag.
The cumulative spaces at each distinct value are the kernels of scalar polynomials \(f(X)\) dividing \(F(X)^N\), with the step at \(\lambda\) recording one more power of \(z-\lambda\).
The rank invariance across conjugates makes these polynomials integral.
The sum of the degrees weighted by the drops of \(\delta\) is bounded by the degree of \(P\) times its generic rank, by bounding the total loss of the finite sections over all points.
For each such \(f\), restriction of \(f(X)\) to \(E\) retains the full kernel.
Thus its omitted logarithm loses at most \(k\log^+\|f(X)\|\) compared with that on the full domain.
This is linear in \(\deg f\) with a uniform constant for bounded norms of \(X\).
The elementary Jordan reference matrices on the other side of the similarity also have bounded norms.
So a uniform lower bound is possible even before resolving whether the optimal bound is zero.

## A diagonal scaling lemma for the projected volumes

For any rectangular algebraic integer matrix \(A\) over \(H\) and fixed integral row and column weights, write \(A(t)=t^RAt^S\), shifting the variable powers to be nonnegative if necessary.
At \(0<t\le1\) express \(\mathcal P(A(t))\) by the full volume change on both sides plus the changes of \(t^{-S}\) on the kernel and \(t^{-R}\) on the adjoint kernel.
On any algebraic regular subspace and weights decreasing along the coordinate flag, subtract the weighted dimension of successive quotients times \(\log t\).
The remaining limit is the sum of the logarithms for the projections of the subspace layers onto their last blocks.
To check this, normalize each domain layer by its own power of \(t\).
The resulting column converges in norm to its injective block diagonal, giving the upper bound by truncation, while projection to the direct sum of the diagonal images gives the lower bound by triangular multiplicativity.

Use \(A^\sharp(t)A(t)+t^L I\) with \(L\) even and larger than twice the sum of the maximum row and column weights.
For the identity embedding and \(t=s>0\), its logarithm is \(2\mathcal P(A(s))+L\dim\ker A\log s+o(1)\) by singular value comparison with \(A\).
The circle mean at radius \(s\) differs from this by a bounded amount by the companion formula in C1513 and the augmented-column upper bound.
All embeddings have the same slope by C469 and C1514 on the triangular sections.
After subtracting it, the sum of the intercepts is nonnegative by C2611 on the integral algebraic sections, with separate finiteness by uniform norm bounds at the other embeddings.
The upper estimate by the paired Gram matrices then gives nonnegativity of the sum of the limiting kernel corrections plus \(\mathcal P(A)\).
For \(A=P(J_m(\lambda))\) the weights are \(m-j\) in the target and \(j-1\) in the source.
This is the desired correction for both projected flags.

## The uniform constant and the degree count

Write \(r=\max_z\operatorname{rk}P(z)\), \(d=\deg P\), and use \(n\) inputs and \(m\) outputs.
Compress \(P\) between its initial and final supports at any maximizing scalar \(z_0\).
The resulting square of trace \(r\) there is an affiliated isomorphism.
Multiplication by this compressed polynomial on columns of degree less than \(l\) is injective by expanding at \(z_0\) and testing the first nonzero coefficient.
Modulo a monic polynomial of degree \(l\) this map loses rank at most \(dr\), the size of the discarded coefficients.
Coprime primary decomposition of the quotient gives
\[
              \sum_\lambda\sum_{j\ge1}
                      \big(\delta_{\lambda,j}-(n-r)\big)\le dr.
\]
Indeed each local rank is at most \(jr\) through \(j\) levels by deforming the jet quotient to \(j\) distinct points and lower semicontinuity of rank.
Decreasing increments are then at least \(n-r\).
Consequently the weighted sum of the degrees of the nested polynomials is at most \(dr\), independently of the finite list and chain cutoff.

For any one such polynomial \(f\), the log loss on restricting \(f(X)\) to the invariant \(E\) containing its kernel is at most \((k-\dim E)\deg f\log(1+2\|X\|)\).
The reference Jordan evaluation has upper bound \((\dim E)\deg f\log(1+2\|X\|)\).
Thus the target lower bound over the full product of the summed traces is
\[
             \mathcal P(P(X))\ge -kdr\log(1+2\|X\|).
\]
It would also suffice to use the elementary degree count with \(md\) from full coefficient multiplication and the same truncation.
The actual hypothesis on the coefficients here is that \(P\) is integral over the second group.
Gaussian coefficients can be handled by realification since \(X\) is integral over the first group.

## Passing to all chains without a lower-tail convergence assumption

An upper triangular block matrix can be estimated before taking the log limit by
\[
      B_t(Z)=\tfrac12\mathrm t\log(I+t^{-2}Z^*Z)
\]
using [C1508 (1)](../claims/Yin_C_A1508_v1.md#statement).
This dominates the sum on the two diagonal blocks.
For \(Z=P(X)\) use the invariant generalized kernel \(E\) and its quotient.
The first block gives the finite chain lower bound plus its rank times \(\log(1/t)\), and the quotient gives a lower bound equal to its Brown averaged rank times \(\log(1/t)\) by the scalar comparison and the orbit sign.
The sum of these ranks tends to the actual rank from below by the image argument.
First let the generalized kernels exhaust all the atoms at fixed \(t\), and only then subtract the full rank term and let \(t\) go to zero.
The upper bounds on norms of the two diagonal matrices need no uniformity in \(P\).

The degree cost in fact uses only those \(\lambda\) that are both eigenvalues of \(X\) and points of rank drop in \(P\).
For \(P(t)=tI-Y\), the total degree weight is the Brown mass of \(Y\) on their common eigenvalues by [C992](../claims/Yin_C_A0992_v1.md#statement) and the mass formula of C2610.
Either choice of the two factors gives a bound.
Thus one can test logarithmic losses on these tensor differences in proportion to the mass of the collisions.
