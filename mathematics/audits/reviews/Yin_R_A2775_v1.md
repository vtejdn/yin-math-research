---
author: Yin
---

# Review of the fixed block tests and the weight estimate in C2789

## Finding

On 2026-12-31T18:22 UTC an independent agent who had no role in developing the proof checked the full statement and argument of C2789 v1.
The initial review used the fixed mathematical inputs below without prior assessments, reviews or development discussion.
The retrieval of the two shorter excerpts also displayed surrounding mathematics in C1312 and the rest of the C1114 statement.
Only the product bound and the torsion-free implication respectively enter this review.

Equations (1) and (2) hold, and (3) implies the stated alternative with (4).
The example with distinct representatives is valid.
**The extension to distributed weights is false**, so the statement as a whole cannot be accepted as written.

### A representative shared by different prefixes

Take \(H,G,L,L_0\) trivial, \(k=j=b=1\), \(d=s\ge1\), \(T_{i,0}=1\) and \(T_{i,1}=0\).
Every address has the same representative \(e\).
Take \(X_e=1\), \(Z_{0^d}=c_{0^d}^{-1}\) and all other inputs zero.
The only surviving pair in \(Y\) has both addresses \(0^d\), and \(h c_{0^d}h^{-1}=c_{0^d}\), so \(Y=A=1\).
Giving weight \(2^{-d}\) to every address distributes \(\|X_e\|_2^2=1\) with \(C_1=1\).
Every prefix nevertheless counts the full weight of \(e\), giving \(\mu_s=1>2^{-s}\).
The final counting step controls only the weights assigned inside the prefix.
With distinct representatives those weights exhaust the representative weights in that prefix, as required.
This defect affects the proposed sufficient condition for small \(\mu_s\) and leaves the deduction from the actual hypothesis (3) intact.

### Residuals and reconstruction

In the cosets separated in C2787, a reduced difference of length \(2a\) fixes both length \(a\) prefixes with unequal last bits and forces the remaining bits to agree.
For \(a\le s\) the coefficient therefore factors as the forward output prefix product times \(U_{v,\lambda}\), even for arbitrary \(R_z\), which stays to the left of \(Z_{vwz}\).
The common right cuts of C2787 apply to the finitely many affiliated sums, and the target row bound gives trace square summability for the other cosets.
Summing the \(2^{a-1}\) preceding output choices gives \(E_{v,\lambda}\) by additive complementarity.
The contributing cosets are disjoint across \(v,\lambda\), so Cauchy–Schwarz costs \(2^{a-1}\) only once in (5).

Within one block the reversed products sum to the identity.
The two integral graph systems of C2787 compute the common kernel dimension by subtraction, with zero padding changing dimensions by integers.
Unless a grid test fails, each strict decrease costs at least \(1/j\), so at most \(m=kj\) strings suffice.
Separate gate graphs with fixed denominators, integral selector rows and at most \(mb\) gate occurrences give both linear bounds and the uniform entry bound.
The factors of \(1/2\) in the exact chains preserve the common kernel, so the input selector kills the system kernel even after trace-preserving subgroup inclusion.
All these choices precede the suffix and label data.

At depth \(a\) the two errors are \(2^{1-a}(E_0+E_1)\) and \(\pm2^{-a}(E_0-E_1)\) for the two child errors at that parent.
Their combined squared norm is at most \(10\cdot4^{-a}(\|E_0\|_2^2+\|E_1\|_2^2)\).
The parent determines the previous block strings uniquely, so multiplicity is at most \(m\).
By (5) the cost at this depth is at most \(5m2^{-a}\epsilon^2\).
Only the first block incurs the additional initial cost of at most \(m\epsilon^2\), since each later input carries exactly the preceding terminal weight.
The last terminal states vanish for the retained target columns outside \(\Lambda\).

Each recovered input supplies exactly one preceding terminal coordinate.
Thus identity summands, permutations and zero insertions suffice between the direct sums of the maps \(J_i M_i^\dagger\).
These connectors have zero \(J\), and the rectangular product inequality gives \(J(V)\le\sum_i m^{i-1}L_-(M_i)\) without a depth factor.
For any finite horizontal row the high part of \(VR\) has right support trace at most the high singular tail of \(V\), by polar decomposition.
The contraction bound on \(X\) controls that support, and on its orthogonal complement the squared norm is at most \(6m e^a\epsilon^2\).
The same \(V\) works for every trial, so taking the supremum and integrating the tail at \(e^{a/2}\) costs \(2J(V)\), also for infinite integrals.
Monotonicity gives the first inequality in (1), and the union of the selected prefixes costs at most \(m^r\mu_s\) even with repetitions.

### Quantifiers and scope

With \(j=1\), choose \(b\) once for the given \(\delta\) so \(C_0\log m/b<\delta\).
Then \(m^r\le mP^\delta\) also for \(m=1\), and \(\delta<\theta\) makes the removed weight negligible.
At \(a=cP\) the weighted sum of losses must thus grow at least as a positive constant times \(P^\eta\) in the absence of a failed grid test.
Dividing by \(r m^r\) gives (4), whose right side diverges since \(\delta<\eta\).
The block may vary with the trial.
Bounded size and coefficient sum bound \(J(M_i)\), so the omitted-zero logarithmic determinant \(J(M_i)-L_-(M_i)\) is unbounded below across these trials.
A nonintegral nullity instead triggers the existential torsion-free implication of C1114, with no identification of its witness group with \(H\).

The cited local inputs match these uses.
This review takes the product bound and the torsion-free implication as inputs and does not audit their underlying sources.
It establishes neither the existence of trials satisfying (3) nor completion of A0006 v2.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2789 statement](../../claims/Yin_C_A2789_v1.md#statement) | All hypotheses and conclusions, including the false distributed weight assertion. |
| [Finding](#finding) | [C2789 argument](../../claims/Yin_C_A2789_v1.md#argument) | Whole argument through (4) and the failed final counting step. |
| [Finding](#finding) | [C2787 statement](../../claims/Yin_C_A2787_v1.md#statement) | Binary lists, domains, target row and trace conventions. |
| [Finding](#finding) | [C2787 argument](../../claims/Yin_C_A2787_v1.md#argument) | Common suffixes, kernel tests, private chains and trace cut as used in C2789. |
| [Finding](#finding) | [C1312 product estimate](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) | Equation (4) and the consequent inequality for matching rectangular factors. |
| [Finding](#finding) | [C1114 implication](../../claims/Yin_C_A1114_v1.md#statement) | Torsion-free consequence of failure of complex strong Atiyah. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero and the distinction between individual and uniform bounds. |
