---
author: Yin
---

# Individual and uniform inverse square coefficients on the conjugacy orbit

## Finding

At 2026-12-25T03:33 UTC I independently checked the full statement and argument of [C1852 v1](../../claims/Yin_C_A1852_v1.md#decision-initial) as submitted at 03:31 UTC.
I had no role in developing the proof.
I read the submission and then its mathematical inputs in isolation, without proposer discussion, defenses or prior findings on the submission.
The proof establishes the individual limits, both alternatives and the consequences (1)–(4).

The sum of absolute coefficients bounds every operator norm \(\|M_i\|\), so the same \(D\) works for the entire triple, including the zero triple.
The [metabelian presentation](../../claims/Yin_C_A1847_v1.md#statement) and [lamp embedding](../../claims/Yin_C_A1030_v1.md#keeping-one-auxiliary-presentation) give the prescribed shift and independent lamp coordinates with the subgroup trace.
Thus \(Z_i/(2D)\) is precisely the operator of C1850 at \(A=M_i^*M_i/D\) and \(\lambda=1/2\).
C1851 gives injectivity, the stated log determinant with trace mass \(n\), and the individual coefficient \(\mu_i(\{0\})\).
In (5) the omitted term lies between zero and \(4n/(v\log t)\) by integrating \(2s\,{\rm Tr}\,\mathbf1_{[s,\infty)}(W_i)\) up to depth two.
The logarithmic average therefore has the same limit.
Every finitely presented torsion-free group embeds in \(U\), preserving nullities by the right coset decomposition, and \(U\) itself is finitely presented and torsion-free.
Upon failure on \(U\), C413 supplies a triple whose actual values in \([0,1]\) are dense there, so integrality fails even for these individual limits.

The normalized profile \(2\Psi(w)/v\) equals \(((w/v)/\sinh(w/v))^2\), decreasing from one to zero since \(\sinh z/z\) increases for \(z>0\).
Consequently \(q_\rho(t)\le n\), weak continuity holds at each fixed depth, and the limit in depth is the zero atom.
Equation (5) of C1850 gives exactly (6) after multiplication by \(2/v\).
For selected indices the upper bound \(c+e(T)+e(t)\) at \(t\ge T\) passes to (5) since the fixed initial interval contributes \(O_{T,n}(1/\log t)\) and \(\int_2^\infty e(s)\,ds/s<\infty\).
This proves (1) also for empty selections.

Diagonal stabilization preserves the implication from a trivial positive power to a trivial word.
The resulting quotient is torsion-free, and the finite word formulas for moments identify the weak limit on the common compact interval as in [C413](../../claims/Yin_C_A0413_v1.md#a-fixed-linear-pencil).
Under \(\mathsf A\) its atom is integral and bounded by \(q_\rho(T)<1\).
If a selected sequence retained a positive lower bound \(\delta\) at depths \(t_j\to\infty\), each fixed \(s\ge2\) would give \(q_{\mu_{i_j}}(s)\ge\delta-e(t_j)\) eventually.
The resulting positive limit atom is impossible, proving (2) for \(Q\) and hence by (5) for \(L\).

If \(\mathsf A\) fails, C413 gives a single restricted triple realizing all required limiting masses.
For each \(0<r<c\), the strict bound \(q_\rho(T)+e(T)<c\) at the limit measure puts a tail of its subsequence in the selection for each sufficiently large fixed \(T\).
At fixed \(t\) the same tail works throughout \([2,t]\), so bounded convergence of the profiles gives the asserted lower bound for \(L\) without interchanging an integral and a supremum.
Both inner lower limits are at least \(r\) for all these \(T\).
Letting \(r\) increase to \(c\) after taking the outer lower limit proves (3) by (1).

Under \(\mathsf A_{\rm fp}\), C447 (1) identifies \(\mathsf R\) with \(\mathsf A\), so any one threshold and statistic suffice for the strict test.
The same cutoff \(c+e(T)<1\) excludes a kernel for every selected \(M_i\) by individual integrality.
In (3) the inner lower limit for \(L\) eventually exceeds \(c/2\), so the supremum of the unnormalized second moments is infinite at every such fixed \(T\).
With zero kernel corrections, C1851 (2) compares these moments to \(v(n\log D-2\mathcal P_U(M_i))\) with a common bounded error, proving the infimum in (4) also in the extended-real case.

The cited inputs cover the substantive source uses at their stated scopes.
I treated their accepted results as inputs and checked their application here.
This finding covers neither a fresh audit of their full proofs nor completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1852_v1.md#statement) | All group and matrix hypotheses, both individual limits, density, the restricted witness and (1)–(4) for the stated quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1852_v1.md#argument) | Whole proof including (5)–(6), marked subsequences, the order of the two limits and the moment comparison. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal group, common scale, actual density on failure on that group, marked convergence and the single restricted triple for all limiting masses. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Assertions and equivalence (1) conditional on the finitely presented case. |
| [Finding](#finding) | [C1851](../../claims/Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Group enlargement, injectivity, log determinant, individual coefficient and uniform error in (2) for the omitted logarithm. |
| [Finding](#finding) | [C1850](../../claims/Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Uniform profile (5) at one half for the normalized Gram matrices. |
| [Finding](#finding) | [C1849](../../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Profile formula, normalization, monotonicity and endpoint values. |
