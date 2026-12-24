---
author: Yin
---
# Median scale and critical resolvent traces

## Finding

On 2026-12-24T13:53 UTC an isolated agent independent of proof development checked the full [initial proposal](../../claims/Yin_C_A1677_v1.md#decision-initial) for Yin.
The reviewer received the fixed proposal and its mathematical prerequisites at the invoked scope, without development discussions, defenses or prior findings on the submission.
The argument passes conditional on the uniform logarithmic tightness in [C1676 (2)](../../claims/Yin_C_A1676_v1.md#statement) under its hypotheses (1).
That implication was taken as input and remains outside this finding.

### Uniform lower tails

Both support traces are positive, and each spectral cutoff has positive trace for sufficiently small fixed \(\beta\).
On the side with no parallel column, the gap between the diagonal and the supremum of the other absolute entries persists because the change of every entry is bounded by the norm of the change of the root column.
The finite stabilizer in C1661 is trivial on a torsion-free factor, verifying the stated sufficient condition.
For independent cheap sites of density \(x=qF_j(La)\), the residual squared distance is the cutoff trace minus the loss of C1661.
The exceptional probability is therefore \(O(x^2)\) on this side and \(O(x)\) on the other, including \(x>1/2\) by enlarging the constants.

The other coefficients have cost at least \(La z^2\) for norm \(z\) and change the projected vector by at most \(z\).
The minimum in the proposal occurs at \(z=\beta\sqrt{d_i}/(\beta+La)\).
It is at least \(a\) whenever \(La\le\beta(Ld_i-1)\), possible uniformly by first making both \(Ld_i>1\).
The two thresholds \(a,La\) are admissible for \(a\le a_*/L\), and the product of the two exponents is at least two.
Since \(s\le b\le s+1\le2\), tightness starts the resulting recursion at a common \(\eta b\) with \(C_0F_i(\eta b)\le1/2\).
For \(\eta u\ge1\), taking \(n=\lfloor\log(\eta u)/(2\log L)\rfloor\) gives \(b/u\le\eta b L^{-2n}\) and \(2^n\ge(\eta u)^\nu/2\).
The bounded remaining range is absorbed in the prefactor.

### Trace bounds and median

Integration of the tail of \(b/Z_i\) bounds its mean uniformly.
The inequalities \(Z_i\le D\le Z_1+Z_2\) and a union bound on the two upper tails give both estimates for \(q\mathbb E[s/D]\), since \(q>0\) is fixed.
At critical retention the constant term of C1675 (1) vanishes with the stated unnormalized corner traces.
For each fixed \(s>0\), \(Z_j^{-1}\le1/s\) ensures the conditional quadratic forms are integrable.
Independence gives the conditional mean of \(X_i\) bounded above by \((C/b)T_i(q)\).
Testing the inverse form at the optimizer for the conditional mean gives the lower trace bound at \(t=b/C\).
For the reverse inequality the retained sites satisfying \(Z_j\le C_yb\) are independent across the coset, so independent thinning gives the required law at \(y\).
Each surviving coefficient is at least \(1/(C_yb)\) in the weighted diagonal, giving the upper trace bound after inversion.
At \(q=1\) the incoming laws are deterministic and tightness bounds both weights by a common multiple of \(b\), so no thinning is needed for \(y=1\).

On a compact positive shift interval, couple the mixture by fixing both the branch configuration and the choice of side.
For \(s,s+h\) in this interval with \(h>0\), each increment lies in \([h,\Lambda h]\) for a common finite \(\Lambda\) by C1675.
Monotonicity and translation of lower quantiles give the same bounds on the median increment, including at atoms.

The cited project arguments supply the stated interfaces subject to the tightness condition above.
The inverse comparison follows directly from the displayed variational calculation.
No additional external proof input or missing source attribution was identified at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1677_v1.md#statement) | Both estimates, the torsion-free sufficient condition, full retention and continuity and strict increase of the lower median. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1677_v1.md#argument) | Complete proof given the stated tightness input, including both trace comparisons and uniformity in the positive shift. |
| [Finding](#finding) | [C1658](../../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch formula (4), independence from the coset bits and disjointness of incoming branches. |
| [Finding](#finding) | [C1661](../../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Stabilizer, strict gap and loss estimate (1) for the cutoff projections. |
| [Finding](#finding) | [C1675](../../claims/Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Identity (1), extension of the branch calculation to full retention and compact-interval control of increments. |
| [Finding](#finding) | [C1676](../../claims/Yin_C_A1676_v1.md#decision-initial) | Lower median convention and use of (2) under (1), with tightness assumed for this review. |
