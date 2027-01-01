---
author: Yin
---

# Conditional spectral counts after splitting one row

## Finding

At 2027-01-01T19:59 UTC an isolated Codex reviewer for Yin, uninvolved in developing the proof, checked the full statement and argument of C2949 v1.
The initial inputs were the fixed mathematics, the A0006 v2 contract and the applicable rules.
The reviewer consulted the cited mathematical passages without development discussions, assessments or prior reviews.

**Verdict.** The proof establishes (1)–(5) and the stated deletion consequence under the sequence conventions of C1311.
The result gives a necessary condition in the small-ratio regime and leaves both determinant questions open.

### Supports and the conditional estimate

Writing \(q'=\pi_{\ker B'}\), one has \(q'\le q\le p\) since the split rows sum to the deleted row.
The initial projections of \(S,Z\) are \(p-q',p-q\), respectively.
Thus \(XB\) fixes \(Z^\dagger\) on the left and \(B Z^\dagger\) embeds the final projection \(ZZ^\dagger\) of \(Z\) in the last coordinate.
The corresponding inclusion for \(SS^\dagger\) proves (7).
On each central cut the same contraction comparison orders the reciprocal tails, with zero omitted, so \(n_Z\le N\).
This use of [C1590](../../claims/Yin_C_A1590_v1.md#testing-on-smaller-central-projections) needs only centrality and trace pairing, even for nonnormal \(H\).
In [C1312 (5)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) take the middle factor \(Z^\dagger\), right factor \(ZX\), identity left factor and remainder \((I-p)X\).
The remainder costs at most \(J(B_0^\dagger)\), and \(ZX=wX-w(I-p)X\) has bounded cost.
The directed difference is therefore exactly the scalar integral in (8), including when both full integrals diverge.
The scalar in (5) has this same tail \(n_Z\) above one and contractive inverse.

For (9), right multiplication by \(|S|^\dagger P\) and a central cut preserves the individual cosets because both multipliers are over \(H\).
The cross terms vanish under each cut, giving the conditional squared norm \(T_{\mathcal Z}(P)\) of the row sum.
The stack is a partial isometry, so the sum has norm at most \(\sqrt m\).
Writing \(R=t^2 T_{\mathcal Z}((|S|^\dagger)^2P)\), the two output pieces in (9) give
\[
 m\left(N-r_{\mathcal Z}(Z)+r_{\mathcal Z}(S)/m\right)_+
 \le m(N-n_Z)+r_{\mathcal Z}(S)-T_{\mathcal Z}(P)+R.
\]
Indeed \(E\) includes equality at \(t\), and \((I-E)Z\) has norm at most \(t\).
The last two terms have trace integrals \(J(S^\dagger)\) and at most \(n/2\), respectively, since each \(a>0\) contributes \(\min(1,a^{-2})/2\) to the latter.
The zero spectrum contributes nothing.
Taking the trace of the displayed inequality and integrating proves (1) with the positive part taken inside \(\mathcal Z\).
The order \(r_{\mathcal Z}(Z)\le r_{\mathcal Z}(S)\) and the one-row bound \(r_{\mathcal Z}(Z)\le1\) give (2), allowing vanishing parts.

### Cutoffs and the atom at the quantile

Put \(\alpha=1/m\) and \(\sigma=1-\alpha\).
At finite \(T\) the shortfall of \(\tau\int_0^\sigma\min(Q(u),T)\,du\) from \(J_T(X)\) is exactly \(\int_0^T\tau((N-\sigma)_+)\,dr\), even when \(N>1\).
Monotonicity gives the fraction \(\alpha/\sigma=1/(m-1)\) on \((0,\alpha)\).
Subtracting \(Q(1-u)\) there costs at most the full integral in (2), while discarding it on the half interval proves the upper bound in (3).

For \(\lambda=Q_y(\sigma)\), the conditional masses strictly below and at or below \(\lambda\) bracket \(\alpha\) by the one-sided limits of the tail.
This includes \(\lambda=0\).
If the level set at \(\lambda\) has zero conditional mass, no extra mass is needed.
Otherwise the missing mass divided by the mass of that level set lies in \([0,1]\).
The selected contraction thus has conditional tail \((n_y-\sigma)_+\) by subtraction below \(\lambda\) and vanishing at and above \(\lambda\).
Its cost \(\tau(bL)\) is bounded by (2).

The identity for \(f s p_r\) uses the right contraction \(e^r h^{-1}p_r\).
Shifting the logarithmic interval and integrating \(2x\log(1/x)\) costs \(1/2\).
In the [common cutoff argument](../../claims/Yin_C_A2946_v1.md#passing-to-the-median) discarding ranks \(r_1,r_2\) saves \(T(r_1+r_2)\) in the two factors and costs at most that much in the product, recovering coefficient one on both factors.
For \(f=\mathbf1_{(v,1]}(b)\), \(J(fh)=\tau(fL)\le\tau(bL)/v\), and integrating the actual cost over \(v\) gives \(\tau(bL)\).
The [convex hull argument](../../claims/Yin_C_A0125_v2.md#reduction-of-the-defect-with-one-more-group-element) applies to any positive contraction since the minimum norm point is central and preserves every central pairing.
For the full center it gives \(I/m\), which can be tested against bounded \(\min(L,T)\).
Polar decomposition and the product bound give (4) in both directions using the respective hypotheses on \(J_T(y)\) and \(n_y\).
The supremum can vary with \(T\) and commutes with the increasing limit.

### Application and source scope

Only the [Fourier support argument of C399 v4](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) is needed for the full center.
Every bounded central element has coefficients vanishing on infinite conjugacy classes, hence equals its subgroup expectation onto \(\mathcal N(\Delta)\).
The tree label and a label outside \(H_0\Delta\) force two occupied cosets, preserved on the right by \(p\).
Splitting drops the first coordinate in [C1311](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) by \(m-1\), and deletion strictly decreases the pair.
The bounds are for a fixed individual failure or the bounded fixed-pattern sequence of the uniform problem.
Taking adjoints exchanges coset sides and preserves the conditional nonzero singular law.
Under integral ranks, after the allowed initial exclusions, [C1312](../../claims/Yin_C_A1312_v1.md#rows-with-fewer-terms) with \(w=e_j^*\) and [C2946 (8)](../../claims/Yin_C_A2946_v1.md#comparing-the-two-conditional-distributions) supply all entry hypotheses for the same \(N\), independently of the vertex.
A uniform edge bound keeps \(1/(m-1)\) bounded away from zero whenever (6) holds, excluding even a subsequence of such deletions in the asserted regime.

I found no missing substantive source in the new argument.
I checked the cited interfaces, including the [expansion estimate](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) and [rank comparison](../../claims/Yin_C_A2915_v1.md#elementary-comparisons-and-the-common-cutoff), without re-auditing unrelated upstream results or original literature.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2949 v1 statement](../../claims/Yin_C_A2949_v1.md#statement) | All hypotheses, estimates, cutoff conventions and smallest-failure conclusions. |
| [Finding](#finding) | [C2949 v1 argument](../../claims/Yin_C_A2949_v1.md#argument) | Whole proof, including conditional comparisons, fractional selection, averaging and cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the application only. |
