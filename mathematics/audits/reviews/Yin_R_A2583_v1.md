---
author: Yin
---

# Independent review of simultaneous integer endpoints with bounded inverse trace

## Finding

At 2026-12-30T20:00 UTC I independently checked the full statement and argument of [C2600 v2](../../claims/Yin_C_A2600_v2.md#statement) for Yin.
I had no role in developing the proof.
I read the fixed mathematical text in isolation, then checked the relevant C2567 and C2568 interfaces and the A0006 contract, without earlier versions, assessments, prior reviews or development discussions.
I found the argument valid for every stated parameter, including the simultaneous equalities and both trace estimates in (3).
The example excludes a universal strict separation of these endpoints from integers under the stated bounds.
Its logarithmic loss tends to zero, so it leaves the general implication in C2567 and the A0006 questions open.

### The two axes and the central parameter

On each right coset the vector \(A^{1/2}\delta_w\) has squared norm \(c\), and equality in the resulting projection bound holds on \(A\delta_w\).
Every nonidentity reduced word is selected on exactly the axis different from its first block, while the identity is selected twice.
Subtracting \(I/c\) therefore leaves the lower bound \(P_e/c\).
Right translation of kernel vectors forces every coordinate to vanish.
Testing on \((H+\epsilon I)^{-1}\delta_e\) bounds the regularized trace \(d\) by \(d^2\le cd\), so monotone convergence gives the claimed inverse trace without assuming a spectral gap.

At the critical variance, the centered factors have squared coefficient sum one.
For each prescribed alternating pattern, multiplication concatenates nonempty blocks without cancellation and the squared coefficient sum factors.
Bounded Fejér approximations preserve centering and converge in trace square norm, which suffices by telescoping the products at each fixed length.
Distinct patterns have disjoint support.
On an axis the selected words with fewer than \(j\) blocks have all their extensions in \(\xi_j\), giving the equality vector in each coset.
The selected words of length \(j\) have just one pattern on that axis, hence total squared mass one.
The two errors and the identity contribution thus give a Rayleigh quotient at most \((2\|A^{-1}\|+1/c)/(1+2j)\).

In (5) the geometric series has constant coefficient \(2^{-l}\) before the factor \(1/8\), while \(P\) has mean one.
Thus the mean is constant across the fibers and \(1-1/c=1/N\).
The bounds \(A\ge1-1/4-1/2\) and \(d\ge1/4\) are uniform.
The squared norm of \(P-1\) is \(155/16\), so the lower bound at \(\rho=1/2\) is \(\sqrt{155}/8-1/4>17/16\), even covering \(l=1\).
The upper bound at \(\rho=0\) is \(1/4\) for the centered norm.
Continuity gives a critical fiber, and norm continuity of the inverses makes every strict Rayleigh tolerance valid on a set of positive circle measure.
This proves zero spectral bottom in the full group.
The fiberwise regularized trace bound integrates before passage to the limit.

### Integral matrix and inverse

The first three entries of \(v\) contribute \(d+\operatorname{Re}(a^l h)/2\) since \(d=1/4+|1-a|^2/2\).
The remaining pairs contribute \(|1-z|^2d/2\) and \(|1+z|^2s^*s d/32\), respectively.
The last expression equals \(4\rho P d\), so the total is \(4Q-d\).
The denominators in \(v,Q\) divide \(32,512\), respectively.
Even for a selfadjoint template on free marks, one can write the diagonal polynomial as \(512(\widetilde Q+\widetilde Q^*)\), where \(\widetilde Q\) uses the displayed product order with the moving power replaced by its own mark.
This evaluates to \(1024Q\) because the central mark commutes on evaluation.
The other axis works identically, and collisions of evaluated words can only decrease the coefficient bound.

Each lower block contributes \(4-d/Q=4-A^{-1}\) on its axis to the Schur term.
The upper scalar \(7+\lambda\) therefore leaves \(H+\lambda-1/N\).
Since \(D_0\ge64I\), the congruence and its inverse are uniformly bounded, preserving injectivity and the absence of a positive lower bound at equality.
At \(\lambda=0\) positivity fails, whereas \(Y_l\ge-t^*t/N\), proving both negative-part bounds.
With \(K=D_0^{-1}W\), truncating \(H^{-1}\) in the displayed inverse gives
\[
       \mathrm t(S^{-1})\le (1+\|K\|^2)c+14/64,\qquad
       \tau(tS^{-1}t^*)=\tau(H^{-1})\le c .
\]
The uniform norm bound controls the positive logarithm in order fifteen and the inverse trace controls its negative part.

### Denominators and trace excess

For each tuple every \(n_i\ge N\), including the single-row case \(n_1=N\).
Both proposed constructions preserve the reciprocal sum, and a permutation of the rows is harmless.
Replacing \(n_i\) by \(x\ge1\) shifts the scalar Schur complement to \(H+1/x-1/n_i\).
It is strictly positive below \(n_i\), positive injective at \(n_i\), and fails positivity above it.
Thus the separate one-row test of C2567 gives \(q_i=n_i\) and \(\alpha_i=0\) simultaneously.
Only the endpoint definition and admissibility criterion are needed here, independently of the failure hypothesis used to derive C2567 (6).

At \(\lambda=m\) the Schur complement has gap at least \(m-1/N>0\), so \(U=TR^{-1/2}\) in C2567.
The two middle factors \(I-V^*V\) and \(I-VV^*\) are positive injective by the factorization of \(S\) and the correspondence of the eigenspaces at one.
Multiplication verifies the inverse identity in the affiliated algebra.
The two factors \(R^{-1/2}\) around \((I-V^*V)^{-1}\) give \(S^{-1}\), and the outside diagonal weights have squares \((1-1/n_i)/n_i\).
Summing the diagonal bounds gives \((1+c)/N\).
The scalar estimate \(\log(y/x)\le y/x\) for \(0<x<y\) then yields (3) for every \(p>0\) with \(y=n_*^{-p}\).
The estimate for \(F\) follows directly from (2).

For the finite realization the first diagonal entry of \((I+J)^{-1}\) is \(1-1/n_i\), so elimination from \(R\) gives precisely \(S\).
The unit triangular congruence in C2567 preserves the logarithm and the root determinants contribute \(\sum_i\log n_i\).
One can check this use even at zero spectral bottom by first adding \(\epsilon I\) to the high block.
Along a unit block shear \(I+sC\) the resulting positive invertible congruence \(Z_s\) satisfies \(Z_s'=C^*Z_s+Z_sC\) since \(C^2=0\).
Differentiating the resolvent integral for the trace logarithm and using cyclicity gives \(\mathrm t(Z_s^{-1}Z_s')=\mathrm t(C+C^*)=0\).
As \(\epsilon\) decreases to zero the resolvents increase, giving the logarithm limit by monotone convergence after subtracting from a common scalar upper bound.
Both limiting matrices are injective.
The added root diagonals all equal two, each connected block meets the first coordinate, and the kernel term in C2568 vanishes.
Hence the excess there is at most \(\mathrm tR-30+15\), bounded at fixed \(m\), while the order \(15+\sum_i(n_i-1)\) diverges as \(l\) grows.

The direct mathematical inputs are identified at the scopes below.
I found no missing substantive source for these steps.
The other comparisons are background, and I did not audit their literature history, the underlying external source files or the general equivalences in C2567 and C2568.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2600 v2 statement](../../claims/Yin_C_A2600_v2.md#statement) | All hypotheses, quantifiers, conclusions and limitations of the endpoint example. |
| [Finding](#finding) | [C2600 v2 argument](../../claims/Yin_C_A2600_v2.md#argument) | Whole proof, including critical fibers, integral template, inverse traces, denominator tests and finite realization. |
| [Finding](#finding) | [C2567 v1 finite blocks](../../claims/Yin_C_A2567_v1.md#what-the-finite-blocks-cost) | Root Gram realization, logarithm and trace at the given couplings. |
| [Finding](#finding) | [C2567 v1 comparison](../../claims/Yin_C_A2567_v1.md#exact-comparison-in-bounded-order) | Construction of the two middle operators and positivity and injectivity of B. |
| [Finding](#finding) | [C2567 v1 lower integral](../../claims/Yin_C_A2567_v1.md#a-bound-with-every-denominator-scale-retained) | Trace and cutoff conventions for the integral in (3). |
| [Finding](#finding) | [C2567 v1 endpoints](../../claims/Yin_C_A2567_v1.md#moving-to-the-last-admissible-integers) | One-row admissibility, real endpoint and distinction from the conditional failure sequence. |
| [Finding](#finding) | [C2568 v1 statement](../../claims/Yin_C_A2568_v1.md#statement) | Excess definition and boundedness for the integral realization. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted-zero logarithm, template conventions and limits of this example. |
