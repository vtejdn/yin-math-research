---
author: Yin
---
# Independent review of the common scale at critical sampling

## Finding

At 2026-12-24T13:52 UTC I found the full [C1676 proposal](../../claims/Yin_C_A1676_v1.md#decision-initial) of 2026-12-24T13:50 UTC correct, including the abelian example and both limits for the median.
I reviewed it for Yin as a separate agent with no role in proof development.
I checked the fixed proposal and its mathematical inputs in isolation from proposer discussions, defenses and prior reviews of this submission.
After forming my findings I checked the scope of the reviews of the [branch formula](Yin_R_A1618_v1.md#finding), [nullity formula](Yin_R_A1619_v1.md#finding), [abelian case](Yin_R_A1628_v1.md#finding) and [trace identity](Yin_R_A1635_v1.md#finding).

### Critical dimensions

Both support traces lie in \((0,1)\).
The Lipschitz bound gives \(f_i(q)\ge q-p_i=p_j\), and (1) at the limit from below gives the reverse inequality since \(x-f_j(x)\) is nondecreasing.
The objectives vanish at zero as well, so C1659 gives zero kernel trace, hence almost sure injectivity by faithfulness.
For \(q<1\), the value \(f(1)=1-q\) forces slope one throughout \([q,1]\).
The right derivative test gives approximation of the projected root by other selected columns.
Applying the bounded square root of \(K\) preserves the approximation and removes the support projection, so both nonnegative branch costs vanish at zero.
For \(q=1\) a deterministic \(Z_j\ge a>0\) along a subsequence would contribute at least \(p_i/(1+\|B_i\|/a)\) in C1675 (1), whereas the sum tends to zero by spectral convergence.
Thus each weight tends almost surely to zero, forcing \(b(s)\to0\).

### Supporting slopes

The incoming weights and retention bits on a coset allow independent thinning and enlargement away from the root, since the low and the combined low and middle probabilities after retention both tend to \(qv_j\).
At fixed \(y<qv_j\) with \(y>0\), normalize the projection of the root onto the thinned relation space to have root coordinate one whenever possible.
For this vector \(w\), truncating away from the root gives \(Z_i\le s+l(\|w\|^2-1)\le l\|w\|^2\) eventually.
Its finite squared norm on the relation event has fixed distribution, so the mass there with \(Z_i\ge h\) vanishes as \(h/l\to\infty\).
The negligible middle mass therefore gives \(v_i\ge f'_{i,-}(y)\).

For \(qv_j<y<1\), the enlarged set leaves a cost of at least \(h\) per unit squared norm outside it.
The contraction bound on \(B_i^{1/2}\) gives \(d^2\le(1+h)l/h\) on the low event.
The distance law is fixed, and the zero atom equals \(f'_{i,+}(y)\) by the preimage dimension argument of C1658 on the independent sample of parameter \(y\).
Conditioning that sample on root omission is legitimate even when the original retention is one.
Thus \(v_i\le f'_{i,+}(y)\).
The two limits in \(y\) give the full supporting interval, including corners of the curve, with the missing bounds at zero and one supplied by \(0\le v_i\le1\).

### The low diagonal trace

On the low kernel, positivity implies \(B_iw=0\), and \(Z_j^{1/2}\) preserves dimension and carries the kernel into the fixed space of \(L_i\) inside \(F\).
For the upper bound, changing the middle diagonal changes the inverse by at most the middle trace in rank by the resolvent identity.
The two compressions to \(F\) have unchanged outer factors and are positive contractions, so the trace error is at most that same rank.

Write \(T=F B_i F|_F\), \(Z=Z_j|_F\) and \(k=h/(1+h)\).
Minimizing over the complementary corner bounds the Schur complement below by \(Z+kT\).
Inversion reverses this inequality and yields the proposed upper bound after conjugation.
Polar decomposition on \(F\) replaces \(Z^{-1/2}TZ^{-1/2}\) in the resolvent trace by \(T^{1/2}Z^{-1}T^{1/2}\ge T/l\), with equal kernel traces as well.
For nested masks, intersecting the larger low spectral space with the smaller domain loses at most the added dimension.
In either domain a subspace with form bounded by the cutoff intersects the spectral space strictly above it trivially.
These comparisons bound the difference of the two distribution functions by the added dimension, uniformly in the cutoff.
Integrating the decreasing resolvent costs at most this difference since its variation is at most one.
Thus the probability may be fixed at \(qv_j\) before taking \(k/l\to\infty\), proving (4) even at the endpoints.

### From the trace to tightness

The low diagonal fractions count the entering bit once.
Mixed low and high pairs contribute at most \(l/h\), and low pairs contribute \(1+s/D\), with \(q\mathbb E[s/D]\to0\).
Independence gives the sum \(qv_1v_2\) in the limit.
The supporting equality for \(f_j\) now gives \(f_i(qv_j)=f_j^*(v_j)\).
Strictness excludes interior probabilities, and the zero right derivative at zero excludes opposite endpoints.

Failure of uniform tightness supplies a fixed positive mixture tail along shifts tending to zero since \(s\le Z_i,b(s)\le2\).
Each closed half line at the median has mass at least one half, so the chosen open interval has positive mass bounded away from zero on each side even in the presence of atoms.
Its logarithmic width diverges while its mass vanishes, contradicting the endpoint alternatives on a subsequence where the low probabilities converge.
Tightness then gives \(D\le Cb(s)\) with probability at least one half by a union bound, so \(s/b(s)\le2C\mathbb E[s/D]\to0\).

For the scalar supports in C1668 the gap \(p_jv-(qv-p_i)_+\) equals \(\min(p_jv,p_i(1-v))>0\) in the interior.
The cited project results supply the substantive inputs, and I found no missing source at the invoked scope.
This review covers the Claim and its interfaces without reassessing all prerequisite proofs or either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1676_v1.md#statement) | Critical sampling, strict inequalities, injectivity, uniform logarithmic tightness, both median limits and the scalar abelian example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1676_v1.md#argument) | Whole proof including both endpoint regimes, the two couplings, moving corner traces, equality in the conjugate bound and extraction of a separating interval. |
| [Finding](#finding) | [C1658](../../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch infima, zero shift limit and transfer of the closed span test to the support projection. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Both derivative tests and the variational formula including full retention. |
| [Finding](#finding) | [C1668](../../claims/Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Scalar nullity on countable torsion-free abelian groups for all probabilities. |
| [Finding](#finding) | [C1675](../../claims/Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Positive shifts, independence, root diagonals, restricted traces and dimension identity (1) through full retention. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#marginal-probabilities) | Convexity, monotonicity and the Lipschitz bound for the nullity curves used in C1659. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Faithful expected trace, polar decomposition and intersection dimensions on stationary spaces. |
