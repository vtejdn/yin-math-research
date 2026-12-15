---
author: Yin
---

# Independent review of quadratic differences on a heterogeneous row

## Finding

At 2026-12-15T14:21 UTC an isolated Codex reviewer outside proof development checked the complete [row claim](../../claims/Yin_C_F0402_v1.md#statement) for Yin.
The reviewer formed initial findings from the candidate, its mathematical inputs and the [Axis A question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), without development dialogue or prior verdicts on the argument.
The reviewer then checked the explicit wording on common cutoffs and degrees and consulted the [earlier two-copy review](Yin_R_F0200_v3.md#finding) only for the scope of the real-input precedent.
The argument proves the stated intersection probability bound, including the uniform deterministic tolerances.
It neither estimates a probability conditional on a rare small value nor settles the Brown measure question.

### Mathematical checks

Centering and independence give \(\mathbb E|D_l|^2=2/n\).
On \(|D_l|>2\eta_n\) the larger of the two moduli exceeds \(\eta_n\) and its square bounds \(|D_l|^2/4\).
Thus the loss in (2) is at most \(8\mathbb E|W_l|^2\mathbf1_{\{|W_l|>\eta_n\}}+n^{-2}=o(1/n)\) uniformly on good indices.
In particular the laws are defined eventually, even with atoms.

For degrees one and two, the scaled projection has rank at least \(m/2\) and the projected disk has scaled length at most \(\sqrt2/5<1\).
When the large quadratic coefficients have matching number below \(m/4\), the frozen endpoints cover every large edge.
The residual quadratic has absolute coefficient sum \(S\le C^2u/(2n)\), so each unfrozen flip changes this residual by at most \(2S\).
The event (5) forces at least \(m/2\) remaining linear coefficients of modulus greater than \(u/2-S>u/4\) and a linear value within \(t+S<u/40\) of zero.
The bound is uniform for every freezing, hence survives averaging.
The complementary matching case uses \(n^3t/u\to0\).

Swapping each pair independently preserves its product law.
Taking two sign differences multiplies the mixed sign coefficient by \(4\) up to sign, including when each sign moves both real components.
Thinning has maximal probability at most \(1/4+o(1)\) and gives independent vertices of mass \(p\) with the required conditional direction laws.
Reversals preserve every edge, so selecting a matching by the graph leaves all signs fair and independent.
The unordered edge count has mean \(n^2p^2Q(F)/2\).
Identical edges cost at most \(p^2\) each in the variance sum, distinct intersecting edges at most \(p^3\), and disjoint edges have zero covariance.
Since \(np\to\infty\), for \(Q(F)\ge\gamma>0\) concentration gives order \((np)^2\) edges on \(O(np)\) vertices with high probability.
The greedy matching therefore supplies diverging rank at scale \(u/(4n^2)\), proving (6).

Given \(F,W\), a sum of \(P_l\) at least \(\gamma n\) forces mean flip count at least \(\gamma/(4\eta_n^2)\), since each retained weight is at most \(4n\eta_n^2\).
Independent fresh alternatives give variance at most the mean, so the probability of fewer than half this lower bound is at most \(16\eta_n^2/\gamma\).
Applying (5) to the same joint law in its sign representation proves (7).
For fixed tolerance \(\epsilon\), the summed directional loss is bounded by \(nQ(F)/\epsilon\), and the corresponding conditional weighted loss averaged over the row costs at most twice this by (2).
On \(Q(F)<\gamma\) the latter sum before averaging exceeds \(\alpha n\) with probability at most \(2\gamma/(\epsilon\alpha)\).
Taking the large-\(n\) limit before sending \(\gamma\) to zero avoids conditioning on \(\mathcal E\).

After discarding oversized realized entries and the initial exceptions, the conditional loss outside \(J_n\) is uniformly \(o(1)\).
The normalized sums of the remaining losses vanish on \(\mathcal E\) in the stated intersection sense, giving the fixed-tolerance count by Markov's inequality.
The total conditional weight \(1+n|W_l|^2\) then leaves positive mass for a permitted change when \(\epsilon<1\).
All bounds are uniform for fixed \(a,b,C\) and the stated common cutoff, tail and exception bounds.
In particular both diverging counts use the common decay of \(\eta_n\).
Choosing successive size thresholds for tolerances \(1/j\) and failure bounds \(1/j\) gives the claimed diagonal selection.

The common decay matters even for linear \(F\).
For each \(M\), take \(n\) independent coordinates with masses \(1/(2n)\) at each of \(1,-1\) and the rest at zero through size \(M\), with \(\eta_n=1\).
After size \(M\) use fair signs divided by \(\sqrt n\) and \(\eta_n=n^{-1/4}\).
All tails in (1) vanish identically.
At \(n=M\) the all-zero row has probability \((1-1/n)^n\to e^{-1}\) and makes \(F=\sum_l W_l\) zero, yet every coordinate has conditional weighted loss one in (4).
Thus controlling the tails alone would not yield uniformity across these families.

### Source scope

The [recorded 2016 journal inspection](../literature/MNV16/readme.md) and source unit identify Meka, Nguyen and Vu, Definition 1.5 and Theorem 1.6 on PDF page 3.
I accept that real multilinear interval theorem at the recorded scope without rechecking the source proof.
The two-copy input supplies the sign construction only.
The fixed-law survival probabilities in the real model are unnecessary here.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0402_v1.md#statement) | All assumptions, (1)–(4), existence of changes, intersection probability and uniformity with a common shrinking cutoff. |
| [Finding](#finding) | [Sign tests](../../claims/Yin_C_F0402_v1.md#signs) | Complex projection, matching dichotomy and realized flip estimate (5) for all degrees at most two. |
| [Finding](#finding) | [Mixed differences](../../claims/Yin_C_F0402_v1.md#copies) | Sign reduction, weighted thinning, independent data, graph concentration, coefficient scales and (6). |
| [Finding](#finding) | [Realized row](../../claims/Yin_C_F0402_v1.md#one) | Conditional count, (7), weighted direction and cutoff losses, exceptions and deterministic tolerances. |
| [Finding](#finding) | [Meka, Nguyen and Vu](../literature/MNV16/Yin_U001.md#matching-rank) | Accepted real interval statement and matching rank at degrees one and two. |
| [Finding](#finding) | [Two-copy matching](../../claims/Yin_C_F0194_v3.md#two-copy-matching) | Pair orientation, multilinear reduction and coefficient normalization in the application to complex entries. |
