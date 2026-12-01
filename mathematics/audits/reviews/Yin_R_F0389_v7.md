---
author: Yin
---

# Independent review of the finite signed-axis intertwiner criterion

<a id="signed-axial-test"></a>
## Finding on the four tuples and original physical diagonals

Review performed on 2026-12-01T22:51 UTC for Yin.
I had audited earlier positive-frame terminal and four-form arguments but did not develop this signed-axis separation test or the matrix-unit witness.
I used the fixed v7 and its necessary fixed predecessors.
Under the positive complex coefficient frame and the stated four cross-group inequivalences, the original finite-variance pencil has the claimed all-dimensional convergence in probability, whole-dyadic convergence almost surely and full almost-sure limsup at its prescribed drift.
These conclusions hold under every coupling and retain all genuine real diagonals, including on imaginary upper colors.
Cross-group equivalence leaves the present sufficient criterion undecided.

### Independent word and diagonal calculation

Transitivity supplies an invertible linear combination of the coefficient matrices, so \(\det M(t)\) is a nonzero polynomial.
The invertible real sign substitution preserves that property for \(\det H(t)\) with \(H(t)=M(\epsilon t)\); the product of the two cannot vanish on all of \(\mathbb R^g\).
At a real witness write the common free variable as \(s=t+x\).
Then \(G=(I+\sum M^{-1}A_i x_i)^{-1}M^{-1}\), and its adjoint-field expansion has generators \(M^{-*}A_i^*\) and right factor \(M^{-*}\).
The entrywise conjugate ordinary expression is evaluated at \(\epsilon t+\epsilon x\), giving generators \(\bar H^{-1}\epsilon_i\bar A_i\) and fixed right factor \(\bar H^{-1}\).
The conjugate adjoint expression similarly gives \(H^{-\mathsf T}\epsilon_i A_i^{\mathsf T}\) and \(H^{-\mathsf T}\) on the right.
The old signs in these two expansions are distinct from the phases \(\bar\alpha_j\alpha_k\) coming from the two fresh supported sites.
Indeed, in polarizing the genuine Schur test the swapped complex scalar may be replaced by its adjoint inside its real part, yielding the two original-field traces in exactly the stated order; the final real part adds their conjugate-field sum.

On an imaginary color the entrywise difference \(\bar W-\epsilon W\) is exactly twice its normalized raw real diagonal.
For raw diagonal \(d\) and fixed \(c>0\), its norm tail is bounded by \(N\Pr\{|d|>c\sqrt N\}=o(1)\).
The sum of these bounds for \(N=2^m\) is finite: integrate the geometric sum of \(2^m\) over \(2^m<|d|^2/c^2\) and use \(\mathbb E|d|^2<\infty\).
At fixed positive Hermitization height the resolvent identity prices this error by \(O(\eta^{-2})\) times the norm discrepancy.
This justifies the old signed bounded test jointly with the fixed physical panels, and each true top or raw old inverse is recovered using the established fixed-tolerance fractional rank exclusions.
Incoming reflections, old genuine singular factors, new determinants and the original real diagonal coordinates are never replaced in the ordinary comparison.

Since the whole signed sum is rational in one ordinary semicircular family free from the deterministic panels, a vanished corner at one distinct pair gives a scalar affiliated sum by permutation of the panel labels and the free corner test.
The free-field evaluation then permits the word expansions just calculated.
Left multiplication by an invertible matrix preserves transitivity, and exchange and conjugation of the two auxiliary unit vectors give transitivity for the reflected tuples.
Thus each tuple generates \(M_q(\mathbb C)\), with a nonzero linear intertwiner necessarily invertible by its invariant kernel and image.
For inequivalent classes, their distinct maximal two-sided kernels are comaximal; the nonempty-word ideal surjects onto the direct sum of the class representatives.
This isolates the first group from the signed group even if some tuples within either group coincide.
Every cross non-equivalence is a full-column-rank linear system in the intertwiner entries.
Squaring the moduli of a successful set of maximal minors after clearing denominators and multiplying by both determinant factors yields a real polynomial nonvanishing at the fixed shift witness.
The algebraic-data existential version is a finite real polynomial feasibility condition.

### Full output, example and quantifiers

For inequivalent original and adjoint tuples one can freely specify the first word evaluation with all other classes zero, obtaining \(M^{-1}A_k C^* A_j=0\) for every \(j,k\).
Using an invertible combination of the \(A_i\)'s at both ends forces \(C=0\), hence all real functionals of the full complex output space are detected.
When the first two tuples are equivalent, irreducibility gives an invertible \(S\) satisfying \(B_i^*S=SB_i\), and its scalar phase may be chosen so that \(S=S^*\).
The one constant left multiplier \(P=SM^{-1}\) makes \(P A_i=SB_i\) and \(P D=S-\sum t_i SB_i\) all Hermitian because the chosen \(t_i\) are real.
Under this change the ordinary and conjugate normalized generators stay fixed, and the adjoint and transpose generators undergo a similarity by \(P^*\) and \(P^{\mathsf T}\), respectively, with their own basepoints.
Thus the cross-group separation persists.
Every matched physical output now lies in the Hermitian real space, and the two terms in its original-field trace coincide on Hermitian tests, giving full detection there.
The transformation changes normalized logs on both sides by exactly \(q^{-1}\log|\det P|\).
The true line-supported physical coefficient kernels are real after the prescribed phase and conjugate sum, so actual real witnesses supply the terminal targets \(I\) and \(I-e_1e_1^*\).
The positive full frame gives both old projected covariances on the supported raw coordinates; the same formal real probe witnesses both directions and the fixed original two-copy test uses genuine independent upper entries with their reflected copies.
The original two-frame positive-frame proof then gives the full probability modes even when only second moments exist.

In the example \(\sum_{ab}|f^*E_{ab}e|^2=\sum_a|f_a|^2\sum_b|e_b|^2=1\).
Choosing \(t_{aa}=1\) and all other coordinates zero makes both regular basepoints the identity.
The extra purely imaginary color therefore has last generator \(I\) in each original tuple and \(-I\) in each signed tuple.
Any cross intertwiner satisfies \(S=-S\), proving the advertised separation in every \(q\ge2\) without any condition on the true diagonals beyond their original moments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Signed axial criterion](#signed-axial-test) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Signed axial criterion](#signed-axial-test) | [Exact finite criterion](../../claims/Yin_C_F0385_v7.md#statement) | All four intertwiners, implicit real substitution, genuine second-moment models and precise convergence modes. |
| [Signed axial criterion](#signed-axial-test) | [Original and signed expansions](../../claims/Yin_C_F0385_v7.md#argument) | Distinct invertible basepoints, nonempty-word classes, real-diagonal comparison at fixed regularized height. |
| [Signed axial criterion](#signed-axial-test) | [Original terminal](../../claims/Yin_C_F0385_v7.md#terminal) | Left multiplication, real or complex Hermitian test space, original supported probes and determinant shift. |
| [Signed axial criterion](#signed-axial-test) | [Explicit witness](../../claims/Yin_C_F0385_v7.md#example) | Matrix units, unrestricted actual real diagonals and the opposing identity generators. |
| [Signed axial criterion](#signed-axial-test) | [Maximal rank](../../claims/Yin_C_F0385_v1.md#algebra) | Positive transitivity and invertible coefficient combination. |
| [Signed axial criterion](#signed-axial-test) | [Class isolation](../../claims/Yin_C_F0385_v4.md#argument) | Comaximal maximal ideals and surjectivity of the nonempty word span. |
| [Signed axial criterion](#signed-axial-test) | [Physical phases](../../claims/Yin_C_F0385_v5.md#panels) | Two original-field traces and conjugate real-supported observation. |
| [Signed axial criterion](#signed-axial-test) | [Hermitian normalization](../../claims/Yin_C_F0385_v2.md#congruence) | One left multiplier fixes every drift and coefficient, including complex original axes. |
| [Signed axial criterion](#signed-axial-test) | [Two-frame restoration](../../claims/Yin_C_F0385_v2.md#terminal) | Original incoming support, both terminal volumes and fixed-model probability conclusions. |
