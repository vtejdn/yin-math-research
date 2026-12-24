---
author: Yin
---
# Simultaneous interpolation on a Bernoulli set

## Finding

At 2026-12-24T13:36 UTC an isolated agent outside proof development independently checked the full [statement](../../claims/Yin_C_A1671_v1.md#statement) and [argument](../../claims/Yin_C_A1671_v1.md#argument) in the revision through [the initial decision](../../claims/Yin_C_A1671_v1.md#decision-initial).
The agent received the fixed proposal and applicable rules without proposer dialogue, defenses or prior findings.
The proof establishes (1) with absolute constants and the asserted single-site tail.

### Uniform probability estimate

On the integer grid the modified sine modulus is the maximum of the original modulus and \(\sin(\pi/L)\), so clipping preserves the Lipschitz bound.
For each endpoint the distance class \(j=1\) contains at most three residues and all other classes at most two.
Thus assigning each logarithmic ratio to its smaller endpoint costs bounded multiplicity, even if the two endpoints coincide modulo \(L\).
The decreasing majorant \(\log^2(1+Ch/s)\) has integral \(O(h)\) on the positive half-line by scaling, with logarithmic square growth at zero and quadratic decay at infinity.
For any real \(a\), symmetrizing one bit gives \(1+2x(1-x)(\cosh a-1)\le e^{a^2/2}\) as a bound for its centered exponential moment.
Independence and optimization therefore give (2) uniformly in \(L,x\).

At level \(j\) in the grid construction the total failure bound is at most \(2^{j+2}\exp(-cA^2z^2(j+1))\).
Its sum has the claimed tail for large fixed \(A\), while the sum of the step bounds along a path is \(O(z\sqrt D)\).
With \(D=2^{j+1}R\) the necessary \(z\) in (3) is a constant multiple of \(\kappa\sqrt{\delta t}\,2^{j/4}\).
It is at least one for sufficiently large \(\delta t\), and summation over \(j\) gives (4) on one event for all sites.

### Products and bandwidth

The two translates in \(X_n-X_m\) permute the same period, so the deterministic centering cancels.
Where \(G_m(n)\ne0\) the only possible extra term is \(B_m\log(d_L(n-m)/d_L(0))\ge0\).
This proves the product bound whether or not \(m\) was selected.
The geometric sum at the representative \(h\) in the \(j\)-th outer range has modulus at most \(L/(2N_j|h|)\le1/8\), and translating \(h\) by a period preserves that modulus.
The bandwidth cost is at most \(8\lambda\delta\sum_{j\ge1}2^{-j/4}\), allowing \(\lambda\) to be fixed before \(\kappa\).
The resulting outer exponent is at most
\[
 (2\kappa-\lambda\log(8)/2)t2^{3j/4}<0 .
\]
Each \(m\) sees exactly one copy of every representative, so the central range costs at most \(3R e^{4\kappa t}\) in squared norm and the outer ranges cost \(O(R)\) in total.
Since \(R\le t^2\), these bounds imply (5) with no union bound over the centers.

### Limit and scope

Each included sine contributes width \(1/L\).
The count bound fails with probability at most \(4/(L\delta^2)\), and on success the total width is at most \(p-\delta/2\).
The single frequency class permits the stated half-step modulation, whose displacement together with a cell radius is at most \(1/L\le\delta/4\) for large \(L\).
The cells lie in \(S_p\) with disjoint interiors, and width less than one ensures distinct indices modulo \(L\).
Integration in the coordinate \(u-l/L\) gives the claimed sinc factor with phase \(e^{-2\pi i nl/L}\) on each cell.
Orthogonality over a full period then gives the norm identity, and the constraints in that period follow from the product values.

Each tail union of the joint good events has probability at least the supremum of its individual probabilities, giving the required limsup bound without independence across lengths.
In the fixed separable Hilbert space \(L^2(S_p)\), the bounded sequence has a weakly convergent subsequence, as can also be seen by diagonal extraction of orthonormal coordinates and the common norm bound.
Every prescribed coefficient is a bounded linear functional and is eventually fixed, so the limit works for each center with the same bound.
This reasoning also ensures measurability of the cost, since the finite-window infima depend on finitely many bits and increase to the full infimum by weak subsequence extraction when bounded.

Modulation by \(e^{2\pi i b u}\) restores the translated window.
For bounded \(\delta t\) a larger absolute prefactor suffices, and taking \(t=v/C\) for \(v\ge C/\delta\) gives the marginal estimate with a trivial bound below that threshold.
At \(x=0\) the cost is deterministically \(-\tfrac12\log p\), consistent with the estimate.

The proof uses elementary probability, finite Fourier identities and Hilbert space background.
No specialized external theorem, computational evidence or separate project result is invoked.
The strategy and Task links give context only, and this finding makes no determination of priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1671_v1.md#statement) | All admissible densities, centers and thresholds in (1), including the marginal bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1671_v1.md#argument) | Full increment and product estimates, common event, bandwidth and cell construction, weak limit and tail rescaling. |
