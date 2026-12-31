---
author: Yin
---

# Independent review of the depth and dimension estimates on the coset tree

## Finding

At 2026-12-31T15:12 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of [Yin_C_A2761_v1](../../claims/Yin_C_A2761_v1.md#statement).
The only mathematical inputs supplied were that text and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for comparison of scope.
The reviewer saw no earlier assessments, reviews or development discussion.
The proof establishes (3), its integral consequence and (4) with the stated quantifiers.
The distinction between counting zero in this claim and omitting zero in the contract is essential.

### Incidence and weights

After contraction of the type-zero stars, a step on representatives has the form \(u\mapsto a_i^{\pm1}b u\) with \(b\in H\).
In a closed trail the product of those multipliers belongs to \(H\).
The first free cancellation must join inverse letters with the intervening \(H\)-element equal to the identity.
In either orientation this uses the same edge \((i,g)\) twice, since the two representatives on that edge are exactly \(g\) and \(a_i g\).
Contraction preserves all nonzero edge identities, and a cycle cannot lie inside the stars.
Together with generation by the indicated moves this proves the tree assertion and the uniqueness of each child in (5), even when \(H\) is trivial.
In particular the sites read by different rows of \(J\) are disjoint.

The matrices at distinct letters have disjoint group support, opposite signs cancel in the augmentation, and each nonidentity coefficient is divisible by \(q\).
The entrywise coefficient sum in absolute value for \(P\) is \(k(1+lq)\).
The sign recursion doubles the Gram matrix on each copy and gives zero between copies, so the first \(k\) columns have Gram matrix \(hI_k\).
For a fixed shift the sum over sign rows in \(U_i^* B U_i\) gives \(h\) times the diagonal of the shifted matrix.
The shifts then give \(h\operatorname{Tr}(B)I\), and deletion of a single type leaves a full copy for the positive compression \(R_1\).
The two weight identities are \(x_0=lq^2/x\) and \(x=x/(lq^2)+(l-1)q^2/x\), valid already for \(l=2,\ q=1\).
Thus (6) and (7) hold with the same weights, and \(x_*=x_j+w_j^2/x_j\) for every \(j\).

### Construction and depth

At \(v a_i g\) the contribution of the children in (8) is the negative residual because each multiplier \(w_b U_b\) cancels the adjoint and the scalar shares sum to one.
Their squared weighted cost at \(v\) is exactly \(\|((I-R)z)(v)\|^2/d_{i,v}\).
Using \(d_{i,v}\ge x_i\) and orthogonality of \(R\) gives the energy loss in (7) for each parent after summing over \(i\).
The resulting factor \(1-\lambda p\) is nonnegative since \(\lambda k=x_0/(2x_*)\).
The right cosets give orthogonal input and output summands for \(X\) also in the rectangular case.
At the specified \(s,n\) with \(p>0\), the interior and boundary terms are each at most \(e^{-2t}\|y\|^2/16\).
Every generation has finite squared norm, so finite truncations within the same depth approximate the column and preserve the strict inequality by boundedness.
This uses only countable support of each square-summable vector, even for an uncountable group.

Writing \(A=\log(16W x_*/x_-)\), the ceiling gives \(1+N(t)\le [2k+(2+A)/\lambda]t/p\) for \(t\ge1\).
The bracket exceeds \(k\), so capping at one preserves the lower estimate, and increasing the shift in \(p(t+C)\) only weakens it.
For \(p=0\) the lower estimate is automatic.
With \(R=0\) only \(v=1\) contributes and the weighted energy is exactly \(x_*\) in every generation before tapering.
The taper leaves a difference \(1/(n+1)\) even at the last outgoing cosets.
The resulting finitely supported column has squared output to input ratio at most \(3W x_*/(x_-(n+1)^2)\), proving finiteness and the uniform upper bound for \(N(t)\).

### Recovery and dimension

Write \(X=V|X|\) and \(B=f(|X|)V^*\), where \(f(u)=1/u\) on \((e^{-t/2},1]\) and vanishes elsewhere.
The cutoff paragraph uses \(U_0\) for \(B\), while the type-zero permutation in (1) retains its meaning \(U_0=I_k\).
Then \(BX=I-R\) even with kernel, and left multiplication by \((I-R_1)^{-1}\) gives
\[
E=(I-R_1)^{-1}(R_1-R),\qquad
E_1=0,\qquad
\mathrm t(E^*E)\le4\big(p-\operatorname{Tr}(R_1^2)\big)
\]
when \(p=p(t/2)\le1/2\), by summing squared norms of nonidentity coefficients.
The marked points \(a_i g\) are distinct across the child cosets, giving the asserted norm bound for \(D\).
In left convolution the output at \(a_i g\) uses the input at \(v a_i g\) with coefficient \(E_{v^{-1}}\), between \(U_i^*\) and \(U_b\).
The parent coefficient after scaling is \(\sum_{i\in I(g)}w_i^2/(x_i x(g))=1\).
At \(v=1\) the remaining squared block norms sum to one by \(d_{i,1}=x_i\), with at least \(l^2\) positive terms and only finitely many type patterns.
At \(v\ne1\) the sum over \(b\) supplies \(x_*\), and the sum over \(i\) contributes at most \(1/x_-\).
This proves the squared row bound in (10), while each input site contributes to at most one row, giving the stated bound in the sum of site norms.

Telescoping \(I-(-J)^n\) against \(I+J\) costs at most \(n\rho^{n-1}\).
The two scaling bounds give the prefactor \(2/x_-\) after the cutoff, and \(n\le M_t\) reduces the relative error in (11) to at most \(K_0 e^{-t/8}\le1/2\).
Depth \(N\) forces \(J^{N+1}Sy=0\), so the ratio is bounded by \(\max(te^{-t/4},8K_0p)\) for \(p\le1/2\), including \(p=0\) by using \(M_t=e^{t/4}\).
For larger \(p\) the cap suffices.
For (4), scaling preserves dimension and site support.
The squared Hilbert–Schmidt comparison on all \(k|F|\) coordinates gives
\[
r\le 4\theta_1^{-2} k|F|\exp\!\left(-\frac{\log(1/\theta_1)}{4K_0}
                 \min\{e^{t/4},t/p\}\right).
\]
Here the prefactor absorbs the floor, and the bound on each coordinate image uses the sum of the Euclidean norms at sites.
For fixed injective \(X\), normality gives \(p(t/2)\to0\), so the exponent in absolute value divided by \(t\) tends to infinity.
For real site matrices the squared norms split over the real and imaginary parts, and some nonzero part preserves the strict inequality.

### Integral and source scope

The function \(N\) is nondecreasing, and integrating \(p(s)\) from zero to infinity counts \(-\log u\) at each spectral value \(0<u\le1\) and infinity at zero.
Faithfulness detects any nonzero kernel projection.
The shift and dilation in (3) cost only a bounded initial interval and a factor of two, since \(p\le k\) and the exponential error is integrable.
In particular \(X=0\) gives \(N(t)=0\) and a divergent depth integral despite the contract's omitted-zero logarithm being zero.
This review establishes no Task completion or lower bound for arbitrary integral matrices.

The substantive estimates are derived locally.
The free product normal form, spectral calculus, polar decomposition and integration of nonnegative functions are used in their foundational forms.
I checked their applicability and found no further substantive external premise or missing attribution in the argument.
I did not audit proofs of these foundations or conduct a literature search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2761_v1.md#statement) | All hypotheses, tree, depth, integral and dimension conclusions, including real inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2761_v1.md#argument) | Whole proof, including both constructions, the cutoff and recovery estimates, constants, kernel and support cases. |
