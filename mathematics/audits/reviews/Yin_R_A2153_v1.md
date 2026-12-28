---
author: Yin
---

# Independent review of square summability of rank losses from imposing commutation

## Finding

At 2026-12-28T11:40 UTC I independently reviewed the whole [initial proposal of C2188 v1](../../claims/Yin_C_A2188_v1.md#decision-initial) for Yin.
I had no role in developing the proof and received the fixed proposal and its necessary inputs in isolation from development discussions, defenses and prior review findings.
The statement follows with the stated constants and positive weights.

For the affiliated row \(Y\) with initial projection \(P\), the products \(Y\Phi(p)\) and \(P\Phi(p)\) have the same kernel, and taking adjoints preserves rank.
Thus C1106 applies with source trace \(\tau_b\), target trace of mass \(r\) and adjoint on \(P_c\) equal to the entrywise expectation of the sum of the diagonal blocks.
Invertibility preserves \(\sigma(P_c)=w\).
The sequence in \(M_b(B)^\times\) is admissible for every \(D_i\), with the same \(P_c\) in the target.
Entrywise summation of (3) with factor \(1/b\) gives the matrix estimate.
Nested orthogonal projections give the difference of the two squared expectation norms, and \(0\le X_c\le r\) gives \(\tau_b(X_c^2)\le rw\).
For each finite subfamily the base second moment converges by C1106, so there is no need to sum the approximation error over an infinite family.
The equal means cancel the linear terms in the integrated positive parts, giving the second moment gaps and the bound \(rw-w^2\le r^2/4\).

The quantile supremum identity includes atoms, since at \(t=q(s)\) the entire level set contributes zero to the positive part.
The endpoint choices use the common support \([0,r]\).
The sign of \(h_{D_i}-h_B\) gives nonpositive initial integrals of \(q_i-q_0\) and hence nonnegative final integrals by equal means.
Pairing with the increasing \(q_0\) therefore gives a nonnegative cross term in the second moment gap.
The pointwise loss is at most \(\int_0^1(q_0-q_i)_+=\|q_0-q_i\|_1/2\le\|q_0-q_i\|_2/2\) by equal means and the unit mass of the interval.
This yields the factor four in (4), with arbitrary families covered by finite subsums.

For \(r-1\) identity transports, subtracting C1003 (4) from \(b\) gives \(b h_D(1)\) in summed trace.
C839 identifies the group trace because the edge expectations retain exactly the subgroup coefficients at reversals.
Fourier restriction gives (3) coefficient by coefficient.
For each scalar occurrence the auxiliary equations describe a graph over the original kernel, also for the reversed equation since \(y\) is invertible.
Projecting off the fixed columns subtracts their common rank, leaving exactly the differences for the pencil with \(r=2\).
With no occurrences all differences vanish.
In the order-two example the two block ranges each have trace \(1/2\) in separate output coordinates, so \(u(1)=1\).
Commutation leaves the kernel \(1-p\), and the last equation of the integral system uniquely specifies the second variable.
Thus one occurrence attains \(1/4\).

For (2) one base approximation suffices for every subgroup.
The difference of the two expectations has trace zero, so either sign gives a positive part of trace half the trace norm, bounded by half the \(L^2\) norm.
Parseval gives total mass \(b^2(\tau_b(X^2)-\tau_b((E_BX)^2))/4\le b^2(2w-w^2)/4\).
Discarding mass at most \(\epsilon^2/4\) costs at most \(\epsilon/2\) after taking square roots, uniformly in \(K\), matching the other half of the error after multiplication by \(b\).

I verified the identification and applicability of the three internal inputs below.
This finding takes their stated results as given and covers no separate audit of their proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2188 initial decision](../../claims/Yin_C_A2188_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2188_v1.md#statement) | All curve, nullity, weighted, uniform and sharpness claims. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2188_v1.md#argument) | Whole proof including the three input interfaces. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Spectral laws, convex lower bounds and simultaneous approximation in (1)–(4) there. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Summed rank for identity transports in (4) there. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced loop law and group trace. |
