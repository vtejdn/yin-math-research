---
author: Yin
---
# Independent review of polynomial tests and the point at infinity

## Finding

At 2026-12-24T00:56 UTC I checked the full [C1524 proposal](../../claims/Yin_C_A1524_v1.md#decision-initial) as an isolated agent uninvolved in its development.
I read the statement, examples and proof, checked the mathematical inputs in C1519 and C1520, then compared the coverage of their reviews [R1478](Yin_R_A1478_v1.md#finding) and [R1479](Yin_R_A1479_v1.md#finding).
I received no development discussion, defense or earlier review of C1524.
The proof establishes (4) under the stated assumptions.

### Fiber means and signs

Bounded right sides give bounded roots by monicity.
Every convergent subsequence of ordered root tuples gives the same limiting multiset by factorization, even at a critical value.
Thus averaging continuous functions gives continuous functions of the right side, and the monotone class argument gives a Borel probability kernel.
The product of the \(m_p\) factors gives the scalar circle identity in (5), including the integrable singularity when \(|p(w)|=e^{-t}\).
The normalized kernel is bounded above for \(z\) in each averaging support, which permits the exchanges by subtraction from a constant.
At time zero the normalized mean kernel is bounded on the plane and tends to zero at infinity.
Each maximum in (5) is convex and has slopes of absolute value at most one, giving finiteness and the asserted Lipschitz bound.

At a root the polynomial kernel is exactly \(-t/m_p\), regardless of that root's multiplicity.
Away from the zero set its quotient by \(t\) tends to zero.
For the expanding circle the quotient tends to one everywhere.
The difference quotients from time zero are bounded by one, so integration gives both signs of the asserted slope.
The correction at a root cancels the entire term, and at infinity the corrected kernel is \(\max(0,\log|w|-t)\) before normalization.
The normalized corrected kernels decrease from a bounded function, so (6) needs no finite logarithmic moment.
Integrating (2) after normalization gives (7) with cost \(c_i\gamma(\mathbb C)\le c_iD\), including zero mass, since all weights together sum to one.

At \(w=1\) the test \(w^2-1\) gives zero, and the separate tests \(w-1,w+1\) give \(0,\log 2\) before weighting.
In (2) the surviving contribution is the weight of the second linear test times \(\log 2\).
The negative sign allowed in (3) occurs for \(F(z)=\log|z|\), unit circle Haar probability, \(S=\{\infty\}\) and \(c=0\).
Here (2) follows from \(\log^+|w|\ge0\), and \(a(1)=-1\).

### Successive limits and integration

The time-zero comparison and (8) follow from the bounded normalized mean kernels and the indicated triangle inequality.
One-sided comparisons hold on identically minus infinite slices, so successive integration transfers the Lipschitz bounds from finite means at zero to all parameters.
Scaling gives (3) on rational rays, and the uniform Lipschitz estimate for \(-f_{\mathbf p}(tv)/t\) gives convergence and the lower bound on every real ray, including zero.
Changing the remaining tests at time zero costs a bounded amount independent of the first time, hence leaves \(q\) unchanged.
For a slice with finite constant, dividing the slice upper bound by \(-t\) and passing to the limit gives \(q_{p_1}(u)\ge q\).
Thus (9) decreases even for negative \(q\), since the extra term beyond the correction in (6) is \(t(q-q_{p_1}(u))\).
An identically minus infinite slice stays identically minus infinite.
For fixed time compact support permits C1519 averaging in each remaining slice, and the time-zero bound and integer times give the Borel decreasing limit with the same mass bounds.

In (10) the absolute value inside the supremum is bounded by \(\sum_{i>1}D_i s_i\).
Rescaling \(t\) gives homogeneity, and taking \(t=0\) in the infimum bounds \(g\) above.
The lower bound gives \(\liminf_{R\to\infty}g(Rv')/R\ge-a'(v')\).
Testing \(Rt\) for each fixed \(t\) gives the matching upper limit without requiring attainment.
This preserves (3) and gives \(g(0)\ge0\), also for the empty tuple.

Induction and compact upper bounds make the integral of each \(G\) finite.
The time-zero bound justifies passing (9) through \(\mu'\), and C1519 applies to the common average \(u\) over that compact support.
The finite corrected limits exclude \(u\equiv-\infty\) and force \(q=q_{p_1}(u)\) by division by \(t\).
Consequently every term \(L_{p_1}(u)\) in (7) has the same inductive lower bound, which survives weighting before subtracting \(D_1c_1\).

C1519 supplies the circle and closure assertions at the required scope.
C1520 provides the scalar precedent, and C1524 verifies the extension directly.
I found no missing source or required correction in this argument.
This review covers no application or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1524 statement](../../claims/Yin_C_A1524_v1.md#statement) | All test laws, slice and directional hypotheses, examples, signed slopes and conclusion (4). |
| [Finding](#finding) | [C1524 argument](../../claims/Yin_C_A1524_v1.md#argument) | Whole proof from the fiber kernels through the successive limits and final weighted integration. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Normalized class, circle identity, averaging and decreasing limits with a fixed mass bound. |
| [Finding](#finding) | [C1520](../../claims/Yin_C_A1520_v1.md#decision-reviewed-successive-tests) | Directional induction for finite scalar centers as precedent for the comparison. |
