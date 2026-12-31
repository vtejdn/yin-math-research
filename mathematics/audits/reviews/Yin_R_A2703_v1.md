---
author: Yin
---

# Independent review of the minimum first moment and the Schur complement bound

## Finding

At 2026-12-31T09:49 UTC an isolated agent who had no part in proof development checked the entire statement and argument of C2719 v1.
The agent read the fixed mathematical text and the relevant passages of C1168 v1 and C2714 v1 without prior findings, assessments or development discussion.
The argument establishes both assertions for the stated countable groups and all the indicated matrix sizes.

For a finitely supported row \(f\), the coefficient at \(g\) of \(fu_i^*\) is
\(\sum_{a,x} f_a(x)\overline{u_{ia}(g^{-1}x)}\).
Taking the adjoint preserves the squared norm and gives \(u_i f^*\), so the form on columns involves \(u_i^*u_i\) in precisely this order.
Even for initial coefficient vectors in \(\ell^2\), (5) bounds each such column map by one on the dense finite inputs.
The extension commutes with right translations by associativity on those inputs and hence is a row of left von Neumann algebra operators with the prescribed identity columns.
For bounded rows the partial sums in (2) are positive contractions under either frame condition.
Their strong limit has the identity quadratic form exactly when (5) holds, by density and the basis identity for each row.

All nonnegative translates lie in \(\mathcal K\) since every such group element is \(nt^m\) with \(m\ge0\).
Thus (5) bounds their contribution by \(\|Pf\|^2\).
At \(f=\delta_{t^j,a}\) the remaining terms count each coefficient at \(x\) once for each \(0\le j<\chi(x)\), since \(g=t^jx^{-1}\).
Nonnegative summation proves the lower bound even for infinite defect.

Normality of \(N\) makes the wandering projection \(D_0\) commute with left \(N\)-translations.
The orthogonal shift decomposition exhausts \(\mathcal K\) because the intersection of its successive shifts has empty height support.
Finite defect forces the squared distance at each representative to tend to zero with height.
The same holds for any fixed basis vector shifted arbitrarily far forward, by translating within its height by \(N\).
Shifting the approximants back proves bilateral completeness.
Projecting the \(nt^i\) basis onto the wandering space and then using \(g=t^j n\) gives the full Parseval identity without requiring \(t\) to centralize \(N\).
At height \(j\), moving \(n\) across \(D_0\) enumerates the basis \(n^{-1}t^i\) once per coordinate.
The resulting mass is \(p_j-p_{j-1}\), including \(p_{-1}=0\).
Since \(p_j\to k\), its tail strictly above \(j\) is \(k-p_j\).
Summing tails gives the stated minimum, including zero defect.

For (3), trace Cauchy–Schwarz gives continuity into \(L^1\), so the negative coefficient conditions define a closed space with the required invariances.
On the \(n\) input heights, right multiplication by a term \(s\) sends \(z t^i\) to \(z(t^i s t^{-h})t^h\) with \(h=i+\chi(s)\).
The parenthesized element lies in \(N\), so taking coefficient adjoints gives a left matrix over \(M_N\) and preserves the representative diagonal trace.
For \(j\le l\) the tested negative heights number at most \((-a_j)_+\), while for \(j>l\) the full output interval contains \(n+b_j-a_j\) heights.
Polar decomposition therefore leaves kernel dimension at least \(nk-D\) in the unnormalized matrix trace.
The affiliated identity \(y=-fcK^{-1}\) proves injectivity of restriction and gives \(fR=fa+yb\) in \(L^2\) on this kernel.
The polar partial isometry of restriction has initial space the kernel and final space the closure of its restricted image, so their dimensions agree.
Its range projection is dominated by \(P\) and supported on the \(n\) heights, giving the partial defect bound and then (4) by monotone summation.
This also covers the empty pivot.
Applying (2) to each \(L^2\) column of \(R\) proves the norm identity for every minimizing list.
Right multiplication by \(t^{-h}\) lowers all heights by \(h\), so the scalar defect is exactly \(h\).

The cited frame, shift and coset arguments supply the indicated elementary steps, which were checked directly here.
I found no missing substantive source input beyond the standard Hilbert space, group von Neumann algebra and trace conventions used in the claim.
The background comparisons, broader results of the cited claims and Task completion were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2719 v1 statement](../../claims/Yin_C_A2719_v1.md#statement) | All hypotheses, both assertions, the converse finiteness implication and the scalar equality case. |
| [Finding](#finding) | [C2719 v1 argument](../../claims/Yin_C_A2719_v1.md#argument) | Entire proof, including both frame directions, boundedness, attainment, interval dimensions and product norms. |
| [Finding](#finding) | [C1168 v1 frame identity](../../claims/Yin_C_A1168_v1.md#frame-identity-and-the-central-fourier-convention) | Parseval identity obtained by projecting a basis. |
| [Finding](#finding) | [C1168 v1 shift decomposition](../../claims/Yin_C_A1168_v1.md#the-invariant-subspace-of-the-shift) | Orthogonal translates and vanishing intersection on the half-line. |
| [Finding](#finding) | [C2714 v1 coset equations](../../claims/Yin_C_A2714_v1.md#a-finite-system-and-simultaneous-normalization) | Coefficient adjoints, kernel trace and injective restriction to the retained inputs. |
