---
author: Yin
---

# Independent review of the logarithmic tail tests and the length of polynomial chains

## Finding

At 2026-12-28T08:34 UTC an isolated agent for Yin independently checked the full statement and argument of the [initial proposal](../../claims/Yin_C_A2173_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed proposal and its necessary interfaces without development discussions, author defenses or prior review findings.
The proof passes at the stated scope.

### The two tail estimates

The left and right actions give a joint probability law because their spectral projections commute and the trace vector has norm one.
The marginals are the two trace laws, and weighting by the first coordinate gives \(\nu\) on the second.
In particular (1) follows by monotone convergence even for infinite \(R\).
Symmetry and injectivity remove both endpoint atoms.
If the logarithm were finite, the positive ratio \(v/(1-u)^2\) would have integrable logarithm of mean zero.
An expectation at most one then forces equality to one almost surely, contradicting the difference \(2\tau(T^2)>0\) between the two means in the proposal.
The operator comparisons give the claimed measure inequalities by tracing against spectral projections, without multiplying a noncommuting inequality by an unbounded inverse.

In (6) the two endpoint intervals cover the event \(1-T^2\le y\) in the marginal law, and the joint mass lost from \(u\ge1-x\) is at most \(\tau(Ap_x)/y\).
For the first test, divergence rules out an eventual exponential upper bound by integration of the tail.
With the chosen start, the loss from \(t_0\) to \(t_j/2^j\) is at most \(s+6\log 2\).
The loss from \(F_0\) to \(2^jF_j\) is at most \(F_0\sum_{i\ge0}2^{-i-4}=F_0/8\).
For the second test, the support reaches one by symmetry and faithfulness, so \(F_0>0\).
The lower geometric growth of \(t_j\) makes the relative losses \(C/(1+t_j)^2\) summable and the upper growth bounds the loss in \(t_j/2^j\) by \((d+2)(\log(1+t_0)+\log 2)\).
Thus in both cases \(tF(e^{-t})\ge t_j F_{j+1}\) on \([t_j,t_{j+1}]\) has a positive uniform lower bound.
Integrating yields the claimed divergence.

For a denominator \(q>0\), the summed logarithm of \(q(I-T)\) is \(k(\log q+\tau\log(I-T))\) by injectivity.
Right cosets preserve the measure on restriction to the support subgroup, so this also gives a fixed word template failing both [lower bounds](../../tasks/Yin_T_A0006_v2.md#contract).
In the separate scalar kernel case symmetry puts the nullity in \((0,1/2]\), violating [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) on a torsion-free group.
The conditional conclusion of [C1114](../../claims/Yin_C_A1114_v1.md#statement) then supplies an integral matrix with a nonintegrable logarithmic tail, possibly over a different torsion-free group and at a different size.

### Contact and the length estimates

Subgroup compression preserves positivity and the trace pairing with the spectral projections of \(T_j\).
Consequently \(1-f\) is the nonnegative density used at that step.
Failure of either endpoint condition gives \(1-f(u)\ge c(1-u)\) near one on the support.
For the first test this forces \(R\ge c e^t F(e^{-t})\) for large \(t\), which is unbounded.
For the second test, the dyadic shell loses at most the stated fraction of \(F(x)\).
These fractions along \(x/2^n\) are summable and uniformly below one for small \(x\), forcing the excluded atom.

The character separates even and odd powers by disjoint labels.
The spectrum is infinite because one belongs to the support without an atom, so a nonzero polynomial cannot vanish on it.
In the compressed case \(E_{K_j}E_{G_j}=E_{K_j}\) and the accumulated coefficient of \(X_{j-1}\) before step \(j\) is \(b^{j-1}\).
The derivative condition forces a nonzero odd part, hence a deletion at each step.
Successive coordinate deletions cannot restore a label even for nonnested subgroups.

In the exact case the even polynomial would preserve the common square law while sending each sufficiently short terminal interval into its upper half on the support.
Invariance forces equal masses down to an atom.
For a mixed polynomial the degree \((r-1)l+e\) in the composition is above every lower power and has odd deficit \(l-e\) from the top degree.
Only one use of the largest opposite-parity term can realize that deficit.
Thus each projection deletes a nonzero odd part and retains a nonconstant polynomial in the next square.

When \(f=h+p\) with \(p\) odd, the normalized matrix trace of the identity coefficient of \(X_j\) gives rational \(h\), and the common law gives \(0<h<1\).
If \(g(h+y)\) had constant even part, nonnegativity of the nonzero polynomial \(g\) on \([0,2h]\) would force \(c>0\), and the reflected factors of \(g'\) would be coprime.
Their degrees exhaust \(g'\), with proportionality factor of absolute value \(l\) by leading coefficients.
The resulting differential identity gives \(g(1)=2c\) and, after rescaling, the stated equation for \(H\).
Cancellation of \(H'\) is valid as a polynomial identity since \(H\) is nonconstant.
The cosine and hyperbolic cosine solutions and \(H'(1)=l^2\) put \(z_*\) strictly between zero and one.
The rational algebraic integer \(2z_*\) must then equal one, which would require a primitive sixth root of unity of order dividing the odd integer \(l\).
This excludes the exceptional parity.
Starting from \(X_0^2\), the first projection leaves \(h^2I+g(X_1)\).
Substituting the nonconstant odd \(p\) keeps the odd part nonzero and the even part nonconstant, so the remaining \(m-1\) steps each cost a label of \(T_0^4\).
This verifies both bounds with the actual starting supports.

### Scope of the inputs

The [independent signs](../../claims/Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) give identical laws by shift invariance of the limiting recursion and symmetry by the first sign flip.
The endpoint one requires an infinite run of positive signs and has probability zero.
Squaring gives the indicated factor \(1/8\).
The fixed Gram question serves only for comparison.
The review checked the declared project inputs at their uses and found no further substantive source requirement in this deduction.
It did not re-audit the underlying proofs or external literature, establish a group-ring realization of the tests, or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2173_v1.md#decision-initial) | Fixed proposal and selection of inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2173_v1.md#statement) | Both sufficient tests, tail and group-ring conclusions, endpoint conditions and both length bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2173_v1.md#argument) | Whole proof including both iterations, compression, parity, rationality and the comparison example. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free matrix conclusion at the scalar kernel interface. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Fixed Gram question and probability-space comparison only. |
