---
author: Yin
---

# Independent review of logarithmic amplification on direct powers

## Finding

At 2026-12-29T16:02 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [C2372 through its initial decision](../../claims/Yin_C_A2372_v1.md#decision-initial), Git blob `b1e9f16e5d63791702a31ef23e2d58ddb4c95678`.
The reviewer had no role in developing the proof and read the proposal, then its declared inputs at the scopes below and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for conventions.
No proposer dialogue, motivational draft or prior review of this argument was supplied.
The proof establishes (1), the sign test and (2) with the stated optimization.
In (2) the reference to the forms in (1) specifies the structure of \(R_l,\Pi_l\).
The negative bound requires the separate sign and selection hypotheses.

The essential extension of C675 is valid.
On the initial and final projections of a section with finite omitted-zero logarithm, the inverse has integrable positive logarithm by inversion of the nonzero singular values.
For example, the relative inverse \(S_l^\dagger\) sends \(K\) onto \(W\) in the affiliated column module.
The projection onto \(W\) is the range projection of \(S_l^\dagger K\), using \(K\) also for its projection.
Thus the inverse of the first diagonal block is in the logarithmic ring, as is the complementary inverse obtained by compressing \(S_l^\dagger\).
The same argument works for \(T_l^*\) since \(J_0^\perp\subseteq K^\perp\).
The complementary block of \(S_l\) ends in \(J_0\ominus K\), where the adjoint of the complementary block of \(T_l^*\) starts.
Their product acts on the complement of \(\ker S_l\oplus W\), accounting for both minus signs in (4).
Polar identification and rescaling the corner traces give exactly the summed trace convention of the claim.

The Laurent bounds put all preimages of \(K\) in the final \(d_S+d_T\) positions.
Translation identifies the restricted maps there, and reversal of adjoints gives the other correction at the opposite end.
In the induction the leading inverse coefficient is killed by \(S(0)\), so multiplying the inverse on the left by \(I-P+tP\) reduces the bound by one.
The delay sections have zero logarithm and the other sections have finite logarithms by induction before (4) is applied.
This proves the affine formula without any general determinant-class hypothesis.

The zero slope of \(tI\) makes the Laurent extension additive.
Conjugation by a sign sends a shear to its inverse with unchanged slope, forcing that slope to vanish.
The signed pairs in \(D\) give the two adjoint blocks of \(Y\), whose nonzero singular values count those of \(A\) twice.
The kernel delay in \(H\) contributes zero.
The lower right block of \(B^{-1}\) gives a polynomial inverse of the Schur complement, and \(\lambda(B)=0\) gives \(\lambda(K)=-\lambda(H)\) in (6).
The upper tensor factor and its inverse preserve the selected sum, and the lower factor and its inverse preserve the discarded sum.
Each inverse factor before taking tensor powers has no term below degree \(-2\).
The compressed tensor inverses therefore have no terms below \(-2n\) each, giving the lower bound \(-6n\) for the product.
With one common variable, amplification in the other factors multiplies each slope by their matrix sizes.
For \(s=|S|\) the resulting weight is \(a^s(m-a)^{n-s}(s/a-(n-s)/(m-a))\), exactly \(m^{n-1}\) times the derivative of the individual probability at \(p\).

The monomial entries give zero-one sections.
Choosing the same row indices as the retained columns gives a block triangular minor with unitriangular diagonal blocks in the original coordinate order.
Reversing the output converts the formal adjoint into the section adjoint with the middle reversal, preserving all singular values.
The constant construction has an affiliated inverse and hence is injective.
The empty choice contributes zero, with the empty minor of determinant one.
In the infinite-loss case extending the labels by identities preserves the spectral law.

Keeping the strictly positive derivative terms gives the threshold in the claim, with ties immaterial.
The indicated binomial mode has mass at least of order \(n^{-1/2}\) by concentration on \(O(\sqrt n)\) integers, and the expected positive deviation from the mean is bounded by the standard deviation.
Only an upper bound on the intercept in (2) is needed.
At \(6n+1\) the norm estimate and the slope give \(b\le C m^n n^2\), so \(l=n^2\) costs at most a constant after division by \(N\) and keeps \(N\) at most exponential.
This proves the loss for every sufficiently large power, excluding even a subsequence with the proposed uniform bound for that alphabet.
The converse on a class closed under powers follows by applying the sign to the integral forms themselves.

One instance of C1108 (1) fixes the torsion-free group before taking powers.
Finite presentations combine by adjoining commutations between factors, and torsion is detected coordinatewise.
Only the monomial matrix needs translations when scalar operations are free.
The growing dimensions allow no fixed-template conclusion from this estimate alone.
This review uses C1108 (1) as an accepted input and the recorded HS07 evidence without reauditing their original proofs.
It does not assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2372_v1.md#statement) | All cases of (1), sign criterion and class converse, torsion-free instance, exact formula (2), optimization and translation count. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2372_v1.md#argument) | Whole proof including both end corrections, affine sections, Laurent inverses, tensor selection, reversal, minor and size estimates. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Maps on supports and derivation of (5) with both corrections, checking the replacement of global finiteness by local integrability. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Recorded ring and unit multiplication results, adjoints, reciprocal spectral laws and applicability on finite matrix corners with inherited traces. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Statement (1) gives a single injective integral square matrix of finite negative logarithm on a finitely presented torsion-free group. |
