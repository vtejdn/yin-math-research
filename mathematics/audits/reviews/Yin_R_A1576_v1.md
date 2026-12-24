---
author: Yin
---
# Determinant class from one fixed projection per integral

## Finding

At 2026-12-24T08:52 UTC I independently checked the full statement and argument of [C1616 v1 through its initial decision](../../claims/Yin_C_A1616_v1.md#decision-initial) for Yin.
I was a separate reviewing agent with no role in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the invoked interfaces, without development discussions, defenses or earlier findings on this submission.
The proof establishes (1)–(4) with the stated hypotheses, kernel conventions and uniform conclusions.
I found no mathematical gap or outstanding source issue at this scope.

### The common inverse and the logarithmic error

Congruence by \(Q^{1/2}\) adds \(\ell(Q)\) to the traced logarithm.
Adding \(I\) then permits the two-term bound by factoring \(I+U\) and using \(V^{1/2}(I+U)^{-1}V^{1/2}\le V\).
Passing from \(X^*X\) to \(XX^*\) preserves the traced logarithm after adding the appropriate identity, by polar decomposition on the supports and \(\log 1=0\) on the kernels.
The scalar estimate on \(\log(1+s x)\) therefore gives the lower bound in (1) with the original summed traces.

For the upper bound each Gram and the sum of the others form a bounded free pair over the same base.
I checked the general-base argument of C1287 (3) against [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) and [BBL21, equation (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis).
For every \(s>0\), the limit at \(-s\) of the conditional resolvent onto \(W^*(\mathcal B,A_i)\) is negative with modulus at least \((\|T\|+s)^{-1}I\).
Inversion thus puts \(H_i\) in the base without a boundary kernel assumption, including for \(s\ge1\) beyond the range needed in C1287.
Order gives the lower bound \(sI\) on both shifts of each pair, and their sum \(C+sI\) gives \(H_i\le C\).
Summing \(E(A_i(T+sI)^{-1})=I-H_iC^{-1}\) gives \(\sum_i H_i=(m-1)C+sI\) in this order of factors.

The trace derivative of the proposed logarithmic identity reduces to \(\mathrm t(C^{-1})\), since every \(H_i'\) is in the base.
All arguments divided by \(s\) tend in norm to \(I\) at infinity, fixing the constant.
Along the segment to \(C\), the positive direction \(C-H_i\) permits inverse order inside the trace without commutativity.
The total tangent bound is exactly \(n-s\,\mathrm t(C^{-1})\), canceling the linear term in \(\Phi_s(C^{-1})\) and leaving \(n\), or \(n/2\) on the half-logarithm scale.
Formula (5) follows by integrating the scalar cutoff, which contributes \(-2u\) at zero.
Thus adding \(2u\nu\) removes precisely the kernel term, whereas taking the two infima without this correction gives \(\inf_Q\Phi_0(Q)\) and excludes any kernel when finite.

### The level intervals

The monotone deficit minus \(\nu\) has positive part integrating to its largest prefix integral, including the empty prefix.
The corner count subtracts \(n-\mathrm t(W)\) from the full low count.
The truncated scalar logarithm is jointly continuous, including at zero for bounded truncations, so compactness in C1613 gives both maxima.
Intersection of the low singular spaces costs at most the sum of the strict high counts, and shifting the logarithmic variable by \(\tfrac12\log m\) costs at most \(n\) times this shift.

On \(W_j\) the spectral inequality for \(C^{-1}\) holds since \(u_j>0\) and \(F_0\le F\).
Order of the output Grams therefore compares strict upper counts, even at spectral atoms.
The disjoint intervals \(I_j\) use each part of the integral of the upper counts at most once.
Changing \(t\) to \(u_j-t\) on each gives a prefix of length \(|I_j|\) for its own fixed projection.
The term from \(\ell(C)\) contributes the corresponding dimensions and the error \(\mathrm t(F-F_0)\) after division by two.
Since \(\sum_j|I_j|=u_1\), the unused kernel contribution is \(-\nu(u-u_1)\le0\), also for the empty list.
The remaining constant is exactly \(L\) by (1) and (5).
Rounding down yields at most \(k\) positive levels and error at most \(nu/k\), while the finite spectrum gives at most \(d\) with zero error.
At \(u=0\) both integrals vanish, and for \(Z=0\) the kernel subtraction makes both vanish for all \(u\).
Monotonicity in \(u\) and the stated bounds on the constants suffice for the uniform equivalence.

### A single bounded graph

Entrywise amplification gives the freeness of the two Grams.
C1615 (3) gives zero kernel for all substitutions from the base maximum at zero.
The second equation then gives zero kernel for the stack, and the graph embedding preserves dimension and weakly increases input norms, giving the required direction of comparison of the low counts.
Continuity gives the finite maxima \(H_u\).

On two different singular spaces of the first-coordinate projection the first images are orthogonal by the spectral decomposition, hence so are the second images by subtraction.
On each space with positive singular value the first-coordinate map is an isomorphism onto its image, with inverse over the base on that image.
The orthogonal sum of the clipped maps thus has norm at most \(M\).
On the first images of spaces with slopes \(\rho\le M'\), each error has norm \((\rho-M)_+\), so the combined error is at most \(2q(1+M)\).
This includes horizontal spaces and \(M=0\).
On the remaining space, including vertical vectors, the graph constraint is bounded below by \(2q/(1+2q)>q\).
The low intersection for \(A W\) therefore retains at least \(d_q(W)\) dimensions, and projection multiplies its norm estimate by at most \(\sqrt{1+(M')^2}\le2(1+M)\).
Together these bounds give (6) for one \(B\) depending on \(W\) alone.
Beyond \(\log\max(4,C)\) the shifted interval lies in \([0,u]\), so its contribution is bounded by \(H_u\) before taking the supremum over \(W\).
The initial interval costs at most \(n\log\max(4,C)\), and the stack norm gives \(L_*\).
Inclusion gives the reverse comparison, and exchanging suprema at infinity is valid even for infinite values.
The positive logarithmic part is bounded uniformly by the input trace times \(\log^+\) of a common norm bound.

### Sources and limits

I checked the cited interfaces using the retained source units for bounded invertible congruence and interior subordination, including trace normalization.
I accepted these external results at their recorded scope without re-auditing the original proofs.
C1282 supplies the scalar matrix version of the derivative calculation, which the proposal carries out over the general base.
C691 (4)–(5) supplies the stated comparison for two summands over a finite-dimensional base only.
This review concerns the fixed Claim and its uses of those results, without a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1616_v1.md#statement) | All hypotheses and conclusions of (1)–(4), including kernel correction, attainment, family bounds and the graph ball at infinity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1616_v1.md#argument) | Entire proof including both logarithmic comparisons, (5), the level intervals, simultaneous clipping in (6) and the limiting arguments. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Traces, low-space intersection, common inverse (4), finite-dimensional compactness and the threshold comparison used by C1615. |
| [Finding](#finding) | [C1282](../../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Grouping, traced derivative and tangent comparison in (4). |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | General-base positive pair in (3) and the negative-axis resolvent limit. |
| [Finding](#finding) | [C1615](../../claims/Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Graph setup, amplification, zero count in (3), graph embedding and the two slope spaces. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertible congruences with rescaled trace. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#positive-summands) | Comparison with the two-summand variational statement only. |
