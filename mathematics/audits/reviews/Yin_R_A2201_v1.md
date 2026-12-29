---
author: Yin
---

# Common singular value bands and rank growth in signed Gram strings

## Finding

At 2026-12-29T03:31 UTC I found the full argument of C2236 v1 valid for every infinite string in its hypotheses.
I reviewed the proposal through its [initial decision](../../claims/Yin_C_A2236_v1.md#decision-initial), Git blob 86b0b88fffa1d04a5d000e503551f0b844fba990, as an isolated agent who had no role in developing the proof.
I read the proposal and then the stated inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without development discussions, defenses or prior reviews of this proposal.

**The common band.**
The two uniform bounds of C2074 apply at every starting level with the same summed trace.
Telescoping cancels the mass at zero and chooses a band before any vector or later level is selected.
The forward iteration costs a factor \((L/a)^{1-2^{-l}}\).
For the reverse iteration, \(X_u\) is selfadjoint and commutes with \(T_u\), so its spectral cuts reduce \(T_u\) even without normality of \(T_u\).
On the low cut \(T_u\) agrees with \((I-X_u)^{1/2}\) on the \(+1\) eigenspace of \(J_u\).
The cut costs at most \(2\sqrt d\,e^{z_j/2-z_{j+1}}=2\sqrt d\,e^{-d_0}\) in norm.
The remaining change uses \((J_u-I)Q=(J_u-T_u)Q-QA_u\), so (11) needs no orthogonality of that eigenspace projection.
Taking \(d_0=\beta(l+1)\) with \(\beta\) large controls the geometric sum independently of \(l\).
Then \(C\ge 2\beta/(\rho-\sigma)\) ensures \(z_l\le \rho s/2^l\) in (9) for every \(l\le r\).
The errors stay below \(1/4\), validating the norm bound at each step and leaving \(\|Pv_0\|\ge3/4\), incompatible with (10) at \(j=0\) for large \(s\).
At \(l=0\) the band itself suffices.

**Positive singular values.**
Equality of ranks forces equality of the nested kernels of \(Y\) and the enlarged stack by faithfulness.
Removing \(\ker Y\otimes\mathbb C^h\) therefore preserves all the selected outputs.
The later lower bound makes \(V\) bounded below on the band for each fixed scale, so its image is closed and has the band's dimension by polar decomposition.
With \(\rho=3/2\), the difference of the rates is at least \(2^{i-p}(1-\rho/2)=2^{i-p}/4\).
The threshold for absorbing the finite prefactor may depend on the chosen rows and comparison constants.
The image is orthogonal to the kernel and the norm bound gives trivial intersection with the spectral subspace of \(|Y|\otimes I_h\) strictly above \(\exp(-t2^{i-p}/8)\).
The spectral projection onto the strictly positive interval through this threshold is therefore injective on the image.
Its trace is \(h b_Y(t2^{i-p}/8)\), giving (5) with \(c_*=c/8\) for all sufficiently large real depths.
Integrating the tail forces divergence even with a kernel, and passing to \(Y^*Y\) doubles the depths.

**Rows and cosets.**
If all prefix ranks are integers, there can be at most \(m\) strict increases starting from zero.
For (6), row translations are unitary and \(g=(gu^{-1})u\) for \(g\in Hu\) puts the coefficient on the required side.
Right cosets preserve the spectral law of the stack regardless of the labels in \(B\).
In the second construction the left cosets \(uH_j\) instead retain exactly the products in \(H_j\) in the Gram matrix.
C2075 gives both uniform comparisons and an odd label in the identity block.
After the finite thinnings, constant ratios form classes and all other ratios remain pairwise distinct along any further subsequence.
In the descending case every constant ratio lies in the whole intersection by cofinality, so the odd representative stays separate from the identity.
Padding changes the output size to \(k(K+1)\) while the number of labels remains at most \(K+1\).

For two columns the normalized minor reduces by bounded invertible changes to the diagonal with entries \(1,g-1\).
The ratio condition gives \(g\ne1\), and all nonzero powers have trace zero by torsion-freeness.
Thus \(g\) has Haar spectral law on the circle, giving zero kernel and \(O(u)\) mass through \(u\) for \(|g-1|\).
The changes distort thresholds by fixed factors and extra columns increase the form on the output space.
This proves rank two and excludes width two by (5), just as the single row excludes width one.
The \(N\) distinct labels per off-diagonal entry give squared \(L^2(\mathrm t)\) norm \(1/N\) there after normalization.
Summing gives (12), which bounds nullity since the squared deviation is the identity on the kernel.
An injective section admits a later row without rank growth and stays injective under enlargement, proving both the tail and approximation assertions.
The unitary changes yielding (8) preserve these conclusions over the generated subgroup, contained in \(H_i\) in the descending case.

**Inputs and limits.**
I checked the cited mathematical interfaces at the scopes below and found no missing substantive source input.
For \(N>m(m-1)\) integral ranks force nullity zero, so the integral Gram matrix over the group in (8) violates both lower bounds in the contract.
Its divergent logarithm contradicts the nonnegative lower bound in C451 if that group is sofic.
C2234 supplies only a comparison.
This review uses the fixed dependencies at their stated scopes without reauditing their full antecedents.
It establishes necessary consequences conditional on an infinite string and leaves its existence and the Task unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2236_v1.md#statement) | All quantifiers and conclusions of (1)–(8), including the two choices of rows. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2236_v1.md#argument) | Whole proof, including uniform backward estimates, projection off the kernel, positive tails, cosets, selection and subgroup restriction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, coefficient and operator bounds, and uniform two-sided spectral mass estimates for infinite strings. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Coset identity, uniform form estimates, odd labels and descent into the successive character kernels. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Omitted-zero determinant bound on sofic groups for the integral Gram matrix formed from (8). |
| [Finding](#finding) | [C2234](../../claims/Yin_C_A2234_v1.md#decision-reviewed-cut-separation) | Comparison with the small-kernel test under local functional dependence, without invoking that test. |
