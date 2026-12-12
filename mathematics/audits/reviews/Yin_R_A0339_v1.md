---
author: Yin
---

# Independent review of nullity and a spectral gap with free generators

## Strict free rank

At 2026-12-12T20:45 UTC I reviewed the full [statement](../../claims/Yin_C_A0397_v1.md#statement) and [argument](../../claims/Yin_C_A0397_v1.md#argument) in the working revision identified by the [candidate decision](../../claims/Yin_C_A0397_v1.md#decision-strict-free-rank) of 2026-12-12T20:38.
I was a separate reviewing agent for Yin, outside proof development, with the fixed claim, the assignment and access to its mathematical inputs.
I received no proof-development discussion or draft.
I reconstructed the proof and reported initial findings before consulting the earlier independent reviews of the two dependencies.
I find the exact maximum, the affiliated extension, the weak criterion and the sufficient strict condition for bounded coefficients proved at their stated scopes.

### The maximum and its input hypotheses

Right cosets give copies of the original left regular representation, with the identity vector in the original copy.
Thus passing to a larger group preserves the trace, spectral projections and lower bounds, and the same amplification preserves the closed affiliated operations.
This is the opening observation of [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [C169 v1](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors), covered at this scope by [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
It requires neither the division-ring hypothesis of the rest of C373 nor a free subgroup.

The two changes of letters \(v_i=h_i u_i\) and \(u_i=h_i^{-1}v_i\) are inverse substitutions fixing \(H\) and the \(h_i\).
In particular the two rows are over genuinely free factors, with common input size \(sn\) and respective output sizes \(m\) and \(kn\).
Solving \(L_2=0\) gives the translated column with first entry \(z\), and the other equation becomes \(Xz=0\) in the specified multiplication order.
The normalized column is an isometry, so its image of the kernel has trace \(\nu_\Gamma(X)\).
The quotient killing \(\Gamma\) sends \(v_j^*v_i\) to \(h_j^{-1}h_i\ne 1\) for distinct indices, also when one index is zero.
Hence traciality and the Fourier support of each entry of \(q\) give \(s^{-1}E(q)^{\oplus s}\) as the expectation of the joint kernel projection.

I checked [C7 v13, (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and the applicable coverage of [R20 v13](Yin_R_A0020_v13.md#whole-finding).
With trivial amalgamating group the base is the full constant matrix algebra.
If \(P_0\) is the common kernel projection and \(Q_0\) the support of its expectation, faithfulness gives \(P_0\le Q_0\).
After right multiplication by \(Q_0\) the joint kernel is \(P_0+I-Q_0\), whose expectation is invertible by finite dimensionality, even if \(Q_0=0\).
The two individual kernel projections belong to the matrix algebras over the respective factors by spectral calculus.
These algebras are free over the constant matrices by expanding centered alternating products entrywise and using group normal form.
Applying the free projection identity to them and cancelling the extra kernel \(I-Q_0\) gives (4) of C7 with the unnormalized matrix trace.
For every trial projection the closed range of the stacked restriction lies in the direct sum of the two individual closed ranges.
This gives the required upper bound on the trial deficit without an equality hypothesis there.

For any constant \(V\), the rank of the second restricted row is \(k\dim V\) by setting the first coordinate to zero and varying all remaining coordinates in \(V\).
The diagonal right factor in the first restricted row is unitary and commutes with \(Q_V^{\oplus s}\).
Subtracting both ranks from \(s\dim V\) gives precisely the deficit in (1), with equality for \(V=\operatorname{ran}E(q)\).
The zero space gives deficit zero and faithfulness detects a zero kernel from zero trace.
This verifies the weak criterion in both directions and the conditional integrality conclusion, including zero and deficient ranks.

For affiliated \(Y\), the common left factor \(B\) has inverse \(I_m+YY^*\) in the affiliated algebra and \(\|BY\|\le 1/2\) by polar decomposition.
For a rectangular affiliated \(T\), its inverse on the supports, extended by zero, satisfies \(T^\dagger T=I-\pi_{\ker T}\).
Thus \(Tw=0\) on affiliated columns exactly when \(w=\pi_{\ker T}w\).
Equality of two such right kernel modules gives equality of the projections by applying each to the columns of the other.
This argument applies to \(X\) and to every \(YQ_V^{\oplus s}\), since \(BX=\sum_i(BY_i)u_i\) in the affiliated algebra.
It preserves the maximizing space and all the ranks by rank and nullity, without any inference about the domains of unclosed products.

### Uniform estimate and the two extrema

On the restricted input the kernel has projection \(F\wedge Q_V^{\oplus s}\), proving (4) of C397 with the factor \(s-1=k\).
If \(F=0\), (5) holds directly.
Otherwise a failure of (6) for parameters tending to \(k\) and zero gives a subsequence of a single positive dimension \(d\) with convergent projections.
For each fixed continuous cutoff equal to one near zero, norm continuity of the compressed functional calculus gives limiting cutoff trace at least \(kd\).
Decreasing the cutoffs to the zero spectral projection inside \(F\) contradicts (4), since its range is exactly the intersection there.
This yields one pair \(\alpha,\eta\) for every nonzero \(V\).

For each \(0<C\le I_n\), the least eigenvalue of \(C\) bounds \(W\) below in the corner.
For the spectral projection \(Q\) in the proof, a low spectral subspace of \(W\) of trace greater than the small-spectrum bound in (6) would meet the complementary high spectral subspace of \(F(I-Q^{\oplus s})F|_F\) nontrivially by the dimension formula.
The strict upper cutoff on \(W\) makes that intersection impossible by the order inequality, without requiring the operators to commute.
When \(Q=0\), the low projection vanishes.
The two integrated counts are \(\operatorname{tr}\big((\log\eta-\log W)_+\big)\) and \(-\alpha\log\det C\), with endpoints irrelevant in the scalar integral.
Bounding the trace of the difference by its positive part gives (7) with the stated sign.

For fixed \(C\) the equal blocks give a finite comparison value.
The upper bound on all blocks bounds the compressed logarithm above, and a singular limiting block forces the penalized objective to minus infinity.
The corner logarithm has the stated trace derivatives by locally uniform series differentiation, cyclicity and the inverse rule.
Its second variation is nonpositive, and the terms with \(\epsilon>0\) give strict negativity in every nonzero tuple direction.
This proves interior attainment and uniqueness.
Testing opposite perturbations of two blocks against every Hermitian matrix gives the common derivative \(B_C\), with the ordinary matrix trace pairing and no factor of \(n\) or \(s\).
Along \(C_j\rightarrow C>0\) the same comparison excludes singular limits, and transferring the total change to the first block preserves every fixed interior competitor for large \(j\).
Uniqueness therefore gives continuity of the optimizer.
Perturbing its first block in both comparison directions at \(C\) and \(C+tZ\) bounds the change of \(g\) on both sides by expressions with linear term \(t\operatorname{Tr}_n(B_C Z)\) and remainder \(o(|t|)\).

The equal blocks contribute \(\operatorname{tr}\log W-(\operatorname{tr}F)\log s\) and \(\epsilon s(\log\det C-n\log s)\).
Thus the lower bound for the outer objective tends to positive infinity at singular matrices since \(\alpha+s\epsilon-b<0\).
At a minimizing \(C\), even on the upper boundary, every direction \(-Z\) with \(Z\ge0\) is feasible for sufficiently short positive times.
Consequently \(\operatorname{Tr}_n((bC^{-1}-B_C)Z)\ge0\), which gives (5) after dropping the positive \(\epsilon D_i^{-1}\) in each block.

### The norm bound and its limits

Conjugating the resolvent by \(D^{1/2}\) reduces the strong limit to the projection onto \(D^{1/2}\operatorname{ran}F\).
The selfadjoint matrix \(D^{1/2}K(D)D^{1/2}\) has range there and acts as the identity there by the compression inverse.
Thus the strong limit of \(K_\lambda\) itself is \(K(D)\).
The finitely many identity coefficients converge in matrix norm, so conjugation by \(C^{1/2}\) and the slack \(b'-b>0\) give one finite \(\lambda\) for all blocks.
No spectral gap for \(Y\) is needed.

Conjugating by \(W_h\) kills all off-diagonal constant coefficients by the distinct free letters and preserves the diagonal expectations.
The projection \(P\) includes the empty word, and every nonidentity \(H'\) letter sends its range orthogonally outside it.
Normality extends this compression identity to the full group von Neumann algebra of \(H'\).
For \(A:=D+\lambda L_1^*L_1\) this gives \(\|P C_s^{1/2}A^{-1/2}\|^2\le b'\) by multiplying the operator by its adjoint.
Testing on \(A^{1/2}(v_i z)_i\) gives the asserted upper estimate.
At each word at most one \(v_i\) sends it to a word starting in \(H'\), since \(v_jv_i^{-1}\) is a nonidentity free word for different indices.
This includes \(v_0\) and allows cancellation to the empty word.
Therefore \(\sum_i v_i^*P v_i\ge kI\), while \(\sum_i v_i^*D_i v_i=C\).
The resulting estimate on the enlarged space restricts to the original copy with
\[
 c:=\left(\frac{(k-b')\lambda_{\min}(C)}{b'\lambda}\right)^{1/2}>0 .
\]
This constant may depend on the input.
Functional calculus in the original algebra gives the asserted rectangular left inverse.

For \(k=m=n=1\) both nonzero coefficient rows have rank one on the only nonzero constant subspace.
The normalized indicator of \(N\) consecutive powers of \(u_1\) has image norm \(\sqrt{2/N}\) under \(1-u_1\), whereas \(2-u_1\) is bounded below by one.
Thus equality permits either behavior.
Taking \(V=\mathbb C^n\) in the strict condition already requires \(m>n\).
The proof claims the gap only for bounded inputs and gives no universal resolution of the [Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract) or the [finite-rank criterion](../../tasks/Yin_T_A0003_v3.md#contract).

### Source verification

I checked [BBL21, arXiv v2, pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) directly against the [source unit](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
For C7 one normalizes the finite trace to a state and applies Theorems 3.2 and 3.5(vii) to the complements of the two kernel projections at \(b=0\).
Their sum has the common kernel \(p\) by positivity.
The meet conclusion places \(p\) under each shifted kernel, so \(b_j E(p)=0\), forcing \(b_j=0\) by the invertibility checked above.
Restoring the trace scale gives the required dimension formula.

I checked the relevant printed signs and the [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
On p. 7 the factorization of \(\omega_j-X_j\) requires subtracting \(\beta_j^{-1/2}(X_j-b_j)\beta_j^{-1/2}\) from \(f_j\), as in the limit at the top of the page.
The reversed difference in the subsequent factorization and inverse displays is a sign slip.
Using the first limit with the correct factorization gives (3.5), since reversing the sign inside a kernel leaves it unchanged.
At the point \(b=0\) the reciprocal transform is evaluated at \(iy\) as required.
For the trace, \(\beta_j^{1/2}\) maps \(\ker(X_j-b_j)\) bijectively onto \(\ker((X_j-b_j)\beta_j^{-1/2})\).
Thus (iv) and (v) give \(\sum_j\tau(p_j)=\tau((\beta_1+\beta_2)E(p))=1+\tau(p)\) directly, avoiding the misprinted \(X_2-\beta_2\) in Remark 3.3.
The inclusion \(p_1\wedge p_2\le p\), the dimension formula and faithfulness then give equality.

For closed affiliated operations I used the [retained AP18 Theorem 7.2.8 check](../literature/Miy26/Yin_U004.md#miy26-u004) and [finite matrix regularization](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) at their finite tracial scope.
The [earlier graph calculation](../../claims/Yin_C_A0394_v3.md#excluding-all-atoms) and [GGOW20 comparison](../literature/GGOW20/Yin_U001.md#rational-syntax-coefficient-fields-and-use-limits) explain the motivation only.
I found no missing substantive source input.
I accepted the analytic subordination and affiliated-algebra foundations at their checked hypotheses and did not audit their full proofs or compare the BBL21 journal edition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Strict free rank](#strict-free-rank) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Strict free rank](#strict-free-rank) | [C397 v1 statement](../../claims/Yin_C_A0397_v1.md#statement) | All discrete coefficient groups, rectangular sizes, maximum and maximizer, affiliated extension, weak criterion, conditional integrality, sufficient strict condition and equality cases. |
| [Strict free rank](#strict-free-rank) | [C397 v1 argument](../../claims/Yin_C_A0397_v1.md#argument) | Whole proof of (1)–(9), including the free graph, affiliated kernels, uniform spectral estimate, both extrema, strong limit, word compression, left inverse and examples. |
| [Strict free rank](#strict-free-rank) | [C7 v13 two rows](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and the trial inequality for bounded rows of different output sizes over the trivial amalgam. |
| [Strict free rank](#strict-free-rank) | [C7 v13 projection identity](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Invertible expected common kernel in the finite-dimensional base and the two-projection dimension formula. |
| [Strict free rank](#strict-free-rank) | [C373 v3 subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right-coset amplification, trace, lower bounds, kernels and closed affiliated operations for arbitrary subgroups. |
| [Strict free rank](#strict-free-rank) | [BBL21 source interface](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | Preprint Theorems 3.2 and 3.5(vii) at zero, including applicability and the trace and meet deductions. |
