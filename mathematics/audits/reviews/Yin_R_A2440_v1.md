---
author: Yin
---

# Transfer logarithms, trace balance and the endpoint integral

## Finding

At 2026-12-29T22:08 UTC I independently reviewed the whole [initial proposal of C2468 v1](../../claims/Yin_C_A2468_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
In an isolated context I read the fixed proposal and then the relevant statements and arguments of C2459 v2 and C2452 v1, without development discussions, author defenses or prior review findings.
**The proof establishes the full statement.**

In C2459 v2 (8) the choices \(J_0=HC\) and \(Q=P_H\) give exactly \(W=[-HC\ P_H]\), with the required affiliated inverse and finite logarithmic determinant.
In (9) the substitution \(t_\gamma=h s_\gamma\) cancels \(M\log h\) and scales both terms in the weighted Gram matrix.
The upper bound on the weights disappears by increasing the feasible sets, and the infimum over \(\delta>0\) commutes with the infimum over weights.
Continuity at zero only needs the lower bound \(\operatorname{diag}(I_b,S)\) for each fixed \(S>0\).
Congruence removes exactly \(\tfrac12\log\det S\).
Block averaging keeps \(a_i\) unchanged and costs at most \(M/2\) by the unit bound on each column derivative and \(\sum_{\gamma\in i}t_\gamma/\bar t_i=m_i\).
Together with \(49M/2\) this gives the one-sided error \(25M\).

The scalar integrand of \(g-L_+\) has total variation \(\log 2\).
Relative to the same padded \(e^uA\), the rank errors for the scaled matrix and the transfer are at most \(M+N\) and \(M\).
Hence the prefix estimate costs at most \(25M+(2M+N)\log 2\), independently of the external dimensions.
The infimum over \(u\) in C2459 v2 applies with finite \(L_+\), including \(s=0\), possible divergence at full rank and \(s\) beyond rank.
For \(d_i=\lceil\sqrt{m_i}\rceil\), deleting the row factors costs at most \(N\log 2\) by differentiation for \(g\) and by C2452 (7) for \(L_+\), using the multiplier and its inverse.
The contraction \(V\) meets the row constraint and denominator hypothesis in C2459 v2 (5)–(6).
Since \(m_i\le d_i^2\le4m_i\), the extra cost in either direction is at most \(\max(26M,N)+2M\log 2\), within the stated total \(60(M+N)\).
The case \(s=0\) recovers the denominator, and the pointwise bound on \(g-L_+\) gives the separate dimension-dependent bound for \(B_s-B_s^+\) whenever finite.

Positive internal row factors preserve each cut rank and determinant class by two-sided singular value comparison.
Applying (3) to the rescaled coefficients thus gives the three finiteness cases from the rank and cut tests of C2459 v2.
Cyclic differentiation gives the row and column terms of (4) with opposite signs.
The mixed derivative calculation applies locally to the holomorphic exponential scaling, whose imaginary part acts by unitaries.
The real second derivative is twice the squared \(L^2(\mathrm t)\)-norm of \((I+QQ^*)^{-1/2}Q'(I+Q^*Q)^{-1/2}\).
It vanishes exactly for directions constant across every nonzero block.
Quadratic minimization gives small gradients at finite infima, and \(\|\nabla b_r(\phi)-\nabla b_s(\phi)\|=|r-s|\) at every potential.
This covers even \(B_r=-\infty\), while \(B_0\ge0\) covers rank zero.
In the direction of a minimizing cut, only a block of rank \(r\) grows, giving directional derivative at most \(r-s\) everywhere by interlacing and convexity.
This separates the gradient from zero above rank and, by strict convexity on this line for \(r>0\), excludes attainment at \(s=r>0\).

Positive rank forces a source-to-sink path by the cut of unreachable internal vertices.
If an arc still connects distinct strongly connected components after adding the return arc, ordering the components gives a direction of strict decrease along all such arcs.
This leaves \(u\) fixed and gives a bounded-above, strictly convex restriction on a positive ray through any point.
Its initial derivative is negative.
In the absence of such arcs, every nonconstant direction modulo component shifts with \(v_w=0\) increases some original arc by summing increments on a cycle.
Compression to this nonzero block forces growth on positive singular trace.
For \(0<s<r\), the other two signs of \(v_w\) give growth by \(g\ge0\) or the finite lower bound at an intermediate \(s'\).
Closed convex sublevels in the complementary space are bounded since an unbounded one would contain a ray.
At \(s=0\), the output derivative and then the sum of the internal derivatives with \(\mathrm t L=\mathrm t R\) force all external rows and columns to vanish at any minimum.
The internal cycle argument then applies, with all isolated vertices included among the allowed shifts.
Strict convexity off the shifts proves the stated uniqueness.

Strong monotonicity after adding the quadratic gives the claimed distance bound against each fixed \(y\).
Taking the upper limit before choosing arbitrarily small gradients gives \(\epsilon\|\phi_\epsilon\|\to0\).
Local uniform coercivity and uniqueness give continuity for positive parameters, so testing the two minimizers against each other justifies the derivative of \(m\).
Integrating down to zero allows an infinite integral since testing every fixed potential gives \(m(\epsilon)\downarrow B_r\).
Under the family bounds, \(m(1)\), the denominator logarithms and the positive transfer logarithms are uniformly bounded.
Thus (5) tests the negative transfer logarithms, and C2459 v2 (3) tests exactly the first \(r\) units on **all** cuts, including for the integral border at \(d_i=1\).

The cited project results supply the substantive inputs used here.
I found no missing source for a further substantive step.
This review checks their applicability without reauditing the full proofs of those inputs, their underlying literature or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2468 initial decision](../../claims/Yin_C_A2468_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [C2468 statement](../../claims/Yin_C_A2468_v1.md#statement) | All comparisons, gradient, finiteness, attainment and endpoint tests. |
| [Finding](#finding) | [C2468 argument](../../claims/Yin_C_A2468_v1.md#argument) | Whole proof, constants, limit order, graph cases and uniformity. |
| [Finding](#finding) | [C2459 v2](../../claims/Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Relay and denominator hypotheses, elimination, weight estimates, derivatives, rank perturbations, prefix and cut comparisons including the integral border. |
| [Finding](#finding) | [C2452 v1](../../claims/Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Composition estimate (7) for the diagonal row multipliers. |
