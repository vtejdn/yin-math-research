---
author: Yin
---
# Independent review of the logarithmic moment estimate for translated rows

## Finding

At 2027-01-02T00:53 UTC an isolated agent working for Yin found the full [statement](../../claims/Yin_C_A2993_v1.md#statement) of C2993 v1 supported by its [argument](../../claims/Yin_C_A2993_v1.md#argument).
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules without prior evaluations, development discussion or author defenses.
This review covers all new deductions and the applicability of the cited inputs.
It establishes a restricted comparison under the quadratic and translation hypotheses and leaves the general lower bounds in the contract open.

### Common subspace and product trace

The [kernel argument](../../claims/Yin_C_A2987_v1.md#filling-the-common-kernel) uses only the quadratic inequality and trace invariance to obtain a common invariant kernel \(Q\).
In [C2989's normalization](../../claims/Yin_C_A2989_v1.md#normalizing-using-only-the-actual-orbit), one inverse word per tuple value suffices because the letters permute that finite orbit.
The average of the corresponding translates of \(Y_0\) is \(I/(mb_0)\), and lengths at most \(b_0-1\) give the stated \(\epsilon\) by [C2987 (5)–(6)](../../claims/Yin_C_A2987_v1.md#a-positive-lower-bound-after-normalization).
Invariance of the normalizing operator and uniqueness of the factors give fixation by \(H\) even if \(H\) is not normal.

For each fixed \(n\), one tests the forms of all \(h_j(P)\) on the same range of \(E_t\), with no invariance of that range required.
The [inverse step](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) bounds each translated form by \(e^{2d}\exp(-2^{-\alpha n-b}t)\) on unit vectors in this range for \(t\ge0\), independently of any displacement test.
In [C2989 (3)](../../claims/Yin_C_A2989_v1.md#testing-all-rows-on-the-same-subspace) the appended columns contribute zero there, and multiplication on the left by \(h_j(g_1)\) produces precisely the row \((h_j(x_i))_i\).
The squared norm of \(V\xi\) is at least \(\epsilon\|\xi\|^2\).
Summing the form bounds and dividing by \(mn\|V\xi\|^2\) gives the Rayleigh bound with \(C=e^{2d}/(m\epsilon)\).

Since \(R_*R_*^*=mI\), the Gram matrix divided by \(m\) is a positive contraction with the claimed scalar compressions.
The homomorphism in (1) identifies the entry \((i,r)\) of \(M^*M/(mn)\) with the average of the copies of \(x_i^{-1}x_r/m\) in the separate factors.
Injectivity ensures the identity coefficient is the product trace, and right cosets give the same spectral law in the ambient regular representation.
Only the group factors are independent, with a single matrix factor shared by all rows.
Projection after \(V\) onto the closed lower cut is injective on \(E_t\) by strict inequality on the upper cut, even without a spectral gap.
The polar part has initial projection \(E_t\) and final projection dominated by \(w\) copies of that cut.
Converting the normalized matrix trace to the summed trace contributes \(m\), giving exactly (6).

### Thresholds, moments and the scaled identity

For a fixed row the compression laws vary weakly continuously on the compact unit sphere.
The [closed interval argument of C2992](../../claims/Yin_C_A2992_v1.md#families-at-zero) therefore gives the maximum atom as the decreasing limit of the cut suprema.
For a family one needs the limit of the joint suprema as stated.
The strict margin below \(2^{-\alpha q}\) allows \(u,H_0\) first, then large \(\lambda\), then small positive \(\delta\), all before choosing \(l,n_0\).
With \(n=n_0+j\) and \(t\ge 2^{\alpha j}t_0\), the threshold in (6) is at most \(\delta\).
[C2992 (1)](../../claims/Yin_C_A2992_v1.md#repeated-copies) with threshold and error both \(\delta\) contributes \(4\) and leaves \(l+j\) samples.
The exponential bound on their scalar mean at \(2\delta\) gives \(R^{l+j}\) by splitting the Laplace integral at \(u\).
This only uses the finite sample upper bound, independently of any asymptotic lower estimate.

The resulting decay rules out a kernel off \(Q\), while \(P\) equals \(I/(mb_0)\) on \(Q\).
Integrating the nonnegative tails against \(qt^{q-1}\) costs at most \(kt_0^q\) initially and then
\[
4wm\,R^l t_0^q(2^{\alpha q}-1)\sum_{j\ge0}(2^{\alpha q}R)^j .
\]
This proves (4) also for \(0<q<1\).
The omitted contribution to the full moment is \(\mathrm t(Q)\log^q(mb_0)\).
[C2986 (4)](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form) applies with the common kernel and \(Y_0\ge\epsilon I\), using \(v=t\) in its first inequality and the fixed shift in its second.
At \(q=1\) the contributions of \(P,Y_0\) on \(Q\) cancel, and \(Y_0\le I\) gives the loss bound.
Polar decomposition identifies the positive spectral laws of \(AA^*,A^*A\) in summed trace, giving the factor two in (3) even for a rectangular input.
Both original logarithms may still be \(-\infty\).

In [C2980 v2 (7)](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), \(X\) is injective and \(d>0\).
The [polar comparison](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) preserves the loss since the invariant injective normalizing factor preserves both initial projections and the normalized output is injective.
The normalized tail times \(t\) tends to zero by integration on \([t/2,t]\).
Applying [the two inequalities in (7a)](../../claims/Yin_C_A2980_v2.md#loss-from-two-rectangular-factors) to \(P\) forces \(\eta=d\) without the ratio tests.
Equal initial projections would give a unitary polar product and zero loss, and square coisometries have full initial projections by finiteness.

### Scalar cuts and the single site

The cut at \(y^2/3\) bounds the norm of the three-term sum by \(y\) on unit vectors.
On a nonzero such subspace, \(a\le b'+c+y\) forces \(b'\ge(1/\sqrt3-y)/2\ge y\) and \(b'>0\) throughout the stated interval.
The sum of the two largest terms has norm at most \(c+y\) on such unit vectors, so projection to its lower cut is injective by the same strict form comparison.
The [regular circle law](../../claims/Yin_C_A0009_v2.md#actual-regular-groups-and-the-matrix-specialization) applies to their relative label after any sorting and phase rotation.
The cosine threshold is at least \(a/(2b')-3y/(2a)\) since \(c\le b'\) and \(y^2\le b'y\).
This proves (5) including \(c=0\) and \(y=0\), with the zero subspace case immediate.
The right side tends to \(1/3\) as \(y\downarrow0\), giving the strict range of \(q\) claimed.
For general \(m\) the distinct labels give mean \(1/m\), and the upper bounds \(u,1\) on the two parts of the spectrum give the stated cut estimate.

In [the semidirect product](../../claims/Yin_C_A2989_v1.md#consequences), any nonidentity base component has a finite nonempty support whose translates have infinite union.
Thus \(K=J\) and \(b_0=1\).
If increasing the length bound by one added no new site, the finite set already reached would be invariant under both generators, so \(n\) distinct sites are available by length \(n-1\).
Their supported subgroups commute and the product map is injective by restriction to each site.
The extra action commuting with the shifts does not affect multiplication within the base.
Torsion-free lamps supply the infinite orders, and \(2/3<1\) allows \(q=\alpha=1\).
For square integral \(A\), restriction of \(AA^*\) gives an integral \(Y\) over \(J\).
The [sofic determinant argument in C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) omits zero and sums the matrix trace, so \(\mathcal P_J(Y)\ge0\) gives the claimed lower bound independently of coefficient size at fixed \(d,k\).

### Source scope

The cited fixed arguments supply the required inputs at the indicated scopes.
I found no missing source for the new deductions or unresolved applicability issue.
The upstream checks concern the uses above, including the [cutoff inequality](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) for contractions underlying the polar estimate.
This finding does not re-audit the upstream proofs in full or their external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2993 v1 statement](../../claims/Yin_C_A2993_v1.md#statement) | All assumptions, quantitative and uniform conclusions, scaled identity and single-site application. |
| [Finding](#finding) | [C2993 v1 argument](../../claims/Yin_C_A2993_v1.md#argument) | Whole argument, including all new estimates and applicability of the fixed inputs. |
