---
author: Yin
---

# Independent review of the odd singular logarithm in a transpose-skew pencil

## Finding

At 2026-12-16T02:28 UTC I independently checked the full [F0511 v1 candidate](../../claims/Yin_C_F0511_v1.md#decision-paired-candidate) for Yin, including the clarification in [Exact forms and block assembly](../../claims/Yin_C_F0511_v1.md#forms).
I worked in an isolated Codex context outside proof development.
I formed the initial findings from the candidate, its necessary mathematical inputs, the Task scope and applicable rules before consulting the prior reviews of the inputs.
I received no development discussion, strategy notes or proposer defenses.
I flagged that inverting the full site multiplier alone would leave the case of a singular eliminated block unchecked.
The authoring agent supplied the direct transpose calculation, which I rechecked below together with its application.

The lower cutoff, the scalar comparison at \(r=1\), the exact sufficient conditions and the conditional Brown limits hold.
The review concerns an intermediate result for F0012 v4.
It supplies no assertion that (1) holds for arbitrary input geometries or that exact evaluations eventually exist.

### Projections and exterior coordinates

Fix a path in the common event of the strict comparison, and take the first ordinary space \(V\) there.
Both spaces contain \(\mathcal T\), and \(X\) contains \(V\), which suffices for the cutoff \(p\).
Their total dimension is \(2(q|T|+\dim V)=o(n)\).
With \(F\) a level-independent basis matrix, the ordinary columns in \(Y\) are \(S^*\bar F\), so the rows for the exterior representation are \(F^{\mathsf T}S\).
They are independent wherever \(S\) is invertible.
Each maximal minor has degree at most \((\dim V)\) times the entry degree bound for \(S\), including after adjoining constant site vectors.
Thus the same expressions work on all sheets, and the exterior representative for \(X\) is constant.
The empty wedge has degree zero.

On ordinary coordinates put \(H=\ker(F^{\mathsf T}S)\).
The restriction \(A=S|_H\) maps bijectively onto \(\ker F^{\mathsf T}=\bar V^\perp\) with inverse given by restricting \(S^{-1}\).
Since \(P=P^*\), the projection on \(\bar V^\perp\) is \(P^{\mathsf T}\).
Consequently \(C=(D|_{\bar V^\perp})A\) with \(D=PEP^{\mathsf T}\), suppressing zero output coordinates.
The restriction removes only a zero direct summand in the domain.
Truncating a singular decomposition after \(i-1\) terms gives error \(s_i^\downarrow\).
Every approximation of rank below \(i\) has at least that error since its kernel intersects the span of the first \(i\) right singular vectors nontrivially.
Composing the truncations with \(A\) and \(A^{-1}\) proves both singular comparisons, and adding a perturbation changes each singular value by at most its norm.

The symmetric remainder of \(D\) is \(P(E+E^{\mathsf T})P^{\mathsf T}/2\).
The positive singular values of the skew part occur in pairs, so indices \(p,p+1\) agree even if both entries are zero.
Both indices fit eventually since the compressed dimension is \(qn-o(n)\).
The two perturbation costs therefore sum to at most \(\|E+E^{\mathsf T}\|\), giving the displayed bound in the candidate.

### The two cutoffs and the limit

Both \(p,p+1\) are fixed and allowed for this same pair of spaces.
The prescribed minor norm cancels exactly on subtracting the comparisons, leaving \(n^{-1}\log^+s_{p+1}^\downarrow(C)\to0\) in every indicated norm.
Writing \(a=\|S\|+\|S^{-1}\|\), the bound for \(\log^+s_p^\downarrow(C)\) is at most
\[
   \log 2+2\log^+a+\log^+s_{p+1}^\downarrow(C)+\log^+\|E+E^{\mathsf T}\|.
\]
After division by \(n\) the right side tends to zero in measure with the sheet maximum.
For the left side use \((J_p-J_{p-1})/n\).
Both normalized sums have the uniform centered exponential estimate, including \(J_0=0\).
Hölder preserves a positive exponent for the difference.
Convergence in measure bounds its centers on one disk of positive area, giving convergence in all finite local powers on every disk.
Removing that summand leaves the same minor term at \(2r-2\), so its single scalar approximation gives (3) at rank one.

### Exact skew forms

For \(K=S_{\rm full}\), multiply \(M^{\mathsf T}K^{\mathsf T}=-KM\) on the left by \(M^{-\mathsf T}\) and on the right by \(M^{-1}\).
Site block diagonality gives \(S^{\mathsf T}\mathcal B=-\mathcal B^{\mathsf T}S\) on the ordinary block.
Multiplication by \(S^{-\mathsf T}\) and \(S^{-1}\) now gives \(E=-E^{\mathsf T}\) even when \(K\) is singular on \(T\).
If \(K\) is invertible this agrees with taking the ordinary block of \((KM)^{-1}\).

The signs in (4) correspond to \(\tau=-1\) in the compatibility test.
The two factors in each transformed noise term have transpose signs \(\sigma_j\) and \(-\sigma_j\), and the drift is skew.
Congruence on the left and right by the same diagonal \(U\otimes I_q\) cancels \(U^{-1}\) on the right and leaves \(U^2\otimes S_0\) on the left.
The phases have modulus one, so the two norm bounds reduce to those for \(S_0,S_0^{-1}\) on regular compact sets.
Such sets exhaust each disk up to null sets on all sheets, and adjoining the entries of \(S_0\) costs only finitely many fixed generators.

### Block assembly and pathwise scope

For channel changes \(L,R\) taking a block to constant coefficients, the change in the finite log determinant divided by \(n\) is \(\log|\det L|+\log|\det R|\).
At any fixed regular evaluation, strict expansion survives the changes and excludes shrinkage for both tuples.
Auxiliary GUE upper entries are planar, excluding the fixed-law obstruction.
Applying the determinant limit to both tuples on the same auxiliary inputs and multiplying the normalized limits by \(q\) gives the identical change in the weighted free log.
This proves a deterministic identity at each regular evaluation without a simultaneous Gaussian event over levels.
Field invertibility gives a nonzero finite determinant of the constant tuple, so the difference is one real constant across the base and sheets.

Nonvanishing of the numerator polynomial gives field invertibility of every diagonal block on the common flag.
The two flag basis factors cancel, the blocks without noise agree exactly, and the remaining blocks contribute constants up to the local errors just checked.
The leading coefficient and free denominator affect only the scalar, even in a degree deficit.
Testing the difference of potentials against the Laplacian of a smooth compactly supported function removes that scalar and gives vague convergence on the plane.
The limiting Brown probability has mass one, so compact cutoffs give weak convergence on the sphere and, on exact sizes, on the plane.
For a block of general \(r\) the removed residual summand tends to zero in local norm, preserving the centered criterion.

For any given coupling, only finitely many strict comparison events for the fixed flag are needed.
All subsequent choices work pathwise, including sample-dependent multipliers satisfying the common expression requirement and subsequences of field-invertible sizes satisfying (1).
There is no demand on a path with only finitely many eligible sizes.

### Source scope

I used [Youla, p. 694, equations (2)–(3)](../literature/You61/Yin_U001.md#skew-congruence) at the recorded statement check for arbitrary complex transpose-skew matrices, including singular ones.
I checked the applicable prior findings for [strict comparison](Yin_R_F0513_v1.md#finding), [exterior estimates and rectangular singular decompositions](Yin_R_F0512_v1.md#finding), [centered bounds](Yin_R_F0510_v1.md#finding), [fixed laws](Yin_R_F0395_v2.md#finding) and [affine assembly](Yin_R_F0514_v1.md#finding).
The strict comparison required by the last finding is covered by the first.
I found no unresolved source issue for these steps and did not re-audit the external proofs or the full dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0511_v1.md#statement) | All hypotheses, cutoff reduction, scalar normalization, sufficient conditions, affine limits and subsequence quantifiers. |
| [Finding](#finding) | [Paired spaces](../../claims/Yin_C_F0511_v1.md#pairing) | Full argument on exterior coordinates, conjugation, singular pairing, adjacent cutoffs and local powers. |
| [Finding](#finding) | [Exact skew forms and assembly](../../claims/Yin_C_F0511_v1.md#forms) | Direct identity including a singular eliminated multiplier, phase congruence, constant tuples and Brown convergence. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | First ordinary space, simultaneous choices, cutoffs with the same minor term, scalar approximation and eligible sizes. |
| [Finding](#finding) | [Compatibility signs](../../claims/Yin_C_F0424_v1.md#statement) | Transpose conventions in (2) for \(\tau=-1\) only. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Common flag, eligible numerator, projective and exact evaluations and pathwise criterion. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0508_v1.md#statement) | Column and adjoint row representations, degree bounds and centered estimates down to order zero. |
| [Finding](#finding) | [Complex skew form](../literature/You61/Yin_U001.md#skew-congruence) | Positive singular multiplicities from equations (2)–(3) at the recorded source scope. |
| [Finding](#finding) | [Fixed exponent criterion](../../claims/Yin_C_F0506_v1.md#limit) | Difference of centered quantities, convergence in measure and sheet maximum in every finite local power. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Nonshrunk Gaussian comparison at each fixed regular evaluation with channel weight. |
| [Finding](#finding) | [Block comparison](../../claims/Yin_C_F0510_v1.md#comparison) | Field invertibility, common basis changes, denominator and leading coefficient. |
| [Finding](#finding) | [Centering and measures](../../claims/Yin_C_F0510_v1.md#centering) | Removal of the scalar, Laplacian tests and full-mass weak limits. |
