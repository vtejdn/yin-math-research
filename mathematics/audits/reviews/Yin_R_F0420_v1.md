---
author: Yin
---

# Negative singular logarithms and spread after eliminating a small block

## Finding

At 2026-12-15T16:49 UTC I independently checked the full [F0416 v1 candidate](../../claims/Yin_C_F0416_v1.md#decision-elimination-candidate) for Yin.
I was an isolated Codex reviewer with no part in developing the proof.
I formed my initial findings from the candidate, the Task and the necessary mathematical inputs without development dialogue, proposer defenses or earlier project-review conclusions.
I then compared the applicable independent findings on [single rows](Yin_R_F0402_v1.md#finding), [several colors](Yin_R_F0403_v1.md#finding), [amplification](Yin_R_F0408_v1.md#finding) and [arbitrary inputs on erased sites](Yin_R_F0415_v1.md#finding).

The argument proves (4), its consequence for \(o(n)\) indices and both spread assertions under the stated hypotheses.
The spread estimates hold simultaneously over corrections satisfying (3).
The logarithmic estimate uses a correction fixed by the indicated revelation and leaves the first \(l_q-1\) losses uncontrolled.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The review gives no Task completion verdict.

### Choice of the small block

For fixed \(F\), the tested rows in \(A\setminus F\) meet \(F\) by disjoint unordered edges.
For each tested input on \(F\), one color supplies at least \(\theta n/(20g)\) coefficients of modulus at least \(1/(3\sqrt g)\) for large \(n\), allowing the smaller approximation threshold.
Conditioning on the other colors leaves the translated concentration bound \(O_g(c_g+\eta_n/\sqrt\theta)\) from F0398, with \(\eta_n\to0\).
For fixed \(\eta,\theta\), the \(o(n)\) bad rows are negligible even among the \(N\ge\eta n/2\) tested rows.
The copied count has mean at most \(N/20+o(n)\), so a witness with at least \(N/2\) small rows has at most \(N/4\) on the copy with conditional probability at least \(1/2\).
Independent swaps then cost at most \(e^{-N/32}\) per pattern.
The support and hyperplane counts in \(2g|F|\) real variables fit this exponent for small enough \(\theta\).
The spare thresholds and common contraction of the inputs treat approximation and equality in the closed tests.

If the exterior input energy is small, the leakage estimate leaves at least \(\eta n/10\) outputs with modulus bounded below by a fixed multiple of \(\sqrt\theta\).
Thus the scalar lower bound is a multiple of \(m\) depending on \(\eta,g\) alone.
At the first crossing the final exterior lies in every witness exterior, also after intersection with \(A\).
The combined Gaussian columns give stacked covariance trace at least one at \(\lceil m/4\rceil\) designated sites.
The Laplace bound gives probability at least \(1-e^{3/4}/4>0.46\) of success at each such site.
Since \(m/10\) is at most \(0.4\) of the designated count, the success count reaches \(m/10\) with probability at least \(0.06\).
The expected exterior energy at most \(5c_\eta m\) contradicts the scalar bound for small \(c_\eta\).
The argument uses no independence between the site norms.
Although the leakage event can involve all entries, admissibility itself uses just the edges meeting \(A\) and countably many continuous tests at finite widths.
The first admissible set and the fallback therefore have the required measurability.

For \(l\ge m\), \(|T\cup J|\le 6l\).
With the full exterior, the concentration error is \(O_g(\eta_n/\sqrt{l/n})=o(1)\) uniformly at fixed \(\theta\).
For small fixed \(\theta_0\) the logarithm of the support and pattern count, even including the extra factor \(n\) of levels, stays below the full exterior sign exponent by a linear margin.
One Gaussian column gives the corresponding scalar count from the \(l\) large sites, now with a lower energy constant independent of \(\eta,\theta\).
The deterministic ranges of sizes can thus enforce both estimates, the starting size bound and \(m\to\infty\).
Choosing \(\theta(1+c_\eta^{-1})\to0\) and delaying each range to make \((1+c_\eta^{-1})\log n=o(n)\) allows any fixed coefficient and diagonal multipliers.
The construction is common to the stated finite families and has no additional parameter dependence.

### Residuals and visibility

For a Schur complement, the two factors adjacent to the eliminated inverse are the off-diagonal blocks of the pencil.
The left factor and the adjoint of the right factor have range in (3) by Hermitian reflection.
In general, (3) gives the required representation of \(-KZ\) separately for every channel and column by unrestricted inputs on \(T\).
Both stacked coefficient maps are bounded below uniformly by irreducibility, compactness and exclusion of the zero tuple.
For \(l\le m\) the restricted output avoids all source and deleted sites.
For \(l>m\) their bounded number fits the extra \(3l\) places.
Consequently the exterior energy is bounded by a fixed multiple of \(f(l)\), giving (7) on either side.

The top \(\lfloor d/(2q)\rfloor\) sites carry at most \(d/2\).
From this index the harmonic sum through \(h\) when nonempty is at most \(1+\log(2qh/d)\), also when the initial index is zero.
Using the larger multiplier only through \(m\) proves (8).
The constants in (9) can make the exponent loss in (8) at most \(\gamma t/2\) and \(t\) large enough to subtract \(d e^{-2t}\) while retaining \(s^2\ge d e^{-\gamma t}/2\).
The cap from (7) at \(m_0\) then permits deleting \(|A|+\beta n\) sites at cost at most \(s^2/4\) for small fixed \(\beta\).

Failure of (10) bounds the mass along \(e\) because the top eigenvalue is at least \(q^{-1}\sum_j\|B_j^*a_0\|^2\), uniformly positive.
For the Gaussian vector the second moment of the retained squared mass is at most twice the square of its mean.
This gives a fixed probability of exceeding \(s^2/4\), and the fourth moment sum is at most twice the maximum squared block norm times \(s^2\).
Markov's inequality therefore gives the three stated bounds together with the lower mass.
The additional clipping costs \(O(s^2 n/(m_0H^2))\) mass and \(O(n^2/(m_0H^4))\) sites.
The rectangular test permits choosing the erasure fraction first, then \(\theta_0,\beta\) small and \(H\) large.
Normalizing the entire vector keeps its erased coordinates available to the equation.
On retained sites the squared diagonal error is at most \(9H^2 n^{-1}\sum_{i\notin T_*}\|D_i\|^2\).
The remaining residual and directional mass meet the required strict tolerances by (9), including \(d\) comparable to \(n\).
This proves (10) simultaneously in the tested spaces and levels for the given independent tuple.
Since \(T_n(1)=o(n)\), the proposed level for (5) works for every fixed \(a,b>0\).

### Several columns and sources

For each unit vector in the range of the frame, (8) at width one leaves squared mass at least \(e^{-o(n)}\) after any \(h+r\le m_0\) deletions, subtracting the exponentially small residual term.
Thus every competing Gram matrix has this lower eigenvalue bound.
After whitening, the exterior input and output energies are \(O(d)\) by the retained identity Gram matrix, bounded diagonal and residual \(e^{-an+o(n)}\).
Here \(h\ge m\) eventually, so the full exterior bound controls the smallest block on \(H\).
Every swap produces a positive Gram matrix whose log determinant after conjugation by \(R^{-1/2}\) is between zero and the difference of the two squared block norms.
This gives one fixed cap \(K_0/\sqrt n\) for all retained sites.

The rectangular test in F0411 applies with \(\mathcal L=0\) and erasure \(I^c\cup H\cup J_1\).
Its old projection kills the columns from \(T\) at the allowed rank cost, so no norm estimate on \(K\) enters.
The fixed cap makes (1) sufficient for the diagonal error.
For a unit functional, mass at least \(\kappa\) forces at least \(\kappa n/(2K_0^2)\) sites at height \(\sqrt{\kappa/(2n)}\).
Deleting \(A\) costs \(o(n)\) sites and testing against \(C R^{1/2}\) for a unit \(C\) loses at most a factor \(e^{o(n)}\).
This yields \(e^{-bn}\) for every fixed \(b>0\).
The argument includes empty source sets, adjoints by the second range condition and transpose tests by conjugation.

### Conditional probabilities and summation

Given the auxiliary data, fixing \(T\) requires no observation of edges away from \(A\).
Revealing the edges meeting \(T\) next and then selecting \(I,K\) preserves the product law within \(I\setminus A\).
Only the deterministic good sites enter the list count.
At each step the left space loses at most \(q(h_k-1)\) dimensions.
Applying its unit witness to the remaining columns and projecting gives error at most \(e^{-t}+e^{-t/2}\), which yields (12) after division by the current block norm.
For \(q>1\), \(\operatorname{ran}G\subset\operatorname{ran}Q\), and the right space loses at most \(k/4+q^2+q\le k/2\) dimensions including both orthogonality constraints.
For \(q=1\) the only cost is \(h_k\le k/2\), including \(k=2\).
Zeroing the selected sites makes restriction isometric and preserves the residual bound on the remaining rows.
Projection onto \(Q\) costs at most \(e^{-t/2}\) in norm and preserves the imposed orthogonality, proving (13) by (10) at dimension at least \(k/2\).

For each prescribed list, reverse restoration fixes \(Q,G\) before exposing either direction of the current random edges.
The tests are Borel since at fixed size the subspace tests use orthogonal projections of bounded rank, unit vectors and finite counts of polynomial inequalities in real coordinates.
For \(q>1\) projection off \(\operatorname{ran}G\) removes the frozen term.
The random part has expected squared Hilbert–Schmidt norm bounded by \(\sum_j\|B_j\|_{\rm HS}^2\).
In the mixed exterior argument the previous groups remove at most \(\beta n/4\) sites, leaving at least \(3\beta n/4\) eligible in \(P\setminus A\) for the next contraction.
The hypergeometric count has mean bounded below by a positive multiple of \(n\) and variance \(O(n)\), so one color supplies linearly many coefficients with probability tending to one.
The independent row estimate therefore applies and the ratio required in the exterior estimate is at most \(2^q C e^{-7t/16}\).
For \(q=1\) the Gaussian test at relative radius \(v=2C e^{-t/2+2\gamma t}\) leaves one color with linearly many coefficients at relative height \(\sqrt v\) except with probability \(2v\).
The frozen translation is allowed in the scalar inequality, giving probability \(O_\beta(v+\sqrt v+\eta_n)\) after division by \(1-e^{-1}\).

Neither the common success events nor the original low spaces enter this conditioning.
The uniform conditional bound \(p(n,t)\) therefore multiplies along each prescribed list, while a violation on the common events supplies at least \((\beta n/2)^{h_k}\) lists.
For fixed \(\lambda>0\) the resulting bounds tend to zero for each fixed \(k\) and are dominated by the summable \(2^{-h_k}\), with common failures counted once.
The normalized excess from \(C\log(2eq n/k)+C_0\) is bounded by the integral of the corresponding excess on \(0<x\le q\) with \(x=k/n\).
This integral tends to zero with increasing cutoff.
The second logarithm contributes at most \(8qC'_\eta m/n=o(1)\) by integration, and the last contribution is at most \(\lambda\sum_{k\ge l_q} k^{-2}\).
Taking \(\lambda\) arbitrarily small proves (4).
On \(o(n)\) indices the part below any fixed cutoff has vanishing normalized sum as well.

### Sources

I found no unresolved source dependency.
I used the recorded source inspections below at their stated interfaces without a fresh audit of the original publications.
The real quantifier elimination step is covered by [Coste, October 2002 text, Theorem 2.6, p. 28](../literature/Cos00/readme.md#ordered-real-field), since the thresholds at each fixed size are real parameters.
The other external inputs enter through the checked row and rectangular estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0416_v1.md#statement) | Auxiliary data, common sets, permissible revelation, both ranges, (4), (5) and joint spread. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0416_v1.md#choice) | Complete proof starting with the restricted and full exterior bounds and measurable selection. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0416_v1.md#visibility) | Both ranges in (7), deterministic sizes, (8)–(10), arbitrary corrections and adjoints. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0416_v1.md#joint) | All bounded source sets, Gram lower bound, whitening, cap and transfer to every functional. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0416_v1.md#deletion) | Both dimension budgets, conditional row tests, list count and normalized excess through (4). |
| [Finding](#finding) | [Input law](../../tasks/Yin_T_F0013_v2.md#input-model) | Independent unordered edges, two orientations, normalization and (L-off). |
| [Finding](#finding) | [Scalar rows](../../claims/Yin_C_F0398_v1.md#proof) | Translations in (6) and the Gaussian projection argument of (7). |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0398_v1.md#spread) | Triangular clipping, independent copies, swaps and pattern count. |
| [Finding](#finding) | [Exterior energy](../../claims/Yin_C_F0399_v1.md#proof) | Arbitrary clipping fraction, stacked colors and common Gaussian columns. |
| [Finding](#finding) | [Gaussian witness](../../claims/Yin_C_F0399_v1.md#visibility) | Moment bounds, additional erasures and normalization. |
| [Finding](#finding) | [Exterior power](../../claims/Yin_C_F0399_v1.md#exterior) | Mixed contractions, sampling and small singular estimate restricted to the unexposed sites. |
| [Finding](#finding) | [Principal lists](../../claims/Yin_C_F0399_v1.md#deletion) | Original low spaces, projections, reverse exposure and counting. |
| [Finding](#finding) | [Rectangular test](../../claims/Yin_C_F0411_v1.md#flat) | Both widths, zero additional output space, arbitrary inputs on erasures and fixed caps. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0411_v1.md#spread) | Determinant minimum, swaps and recovery of the original functional. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0404_v1.md#flat) | Fixed column dimension, leading planes and irreducibility. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0399_v1.md#flat) | Erased columns, rank and drift trace in the rectangular input. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Independent rows, real covariance, cap and order of constants. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | ArXiv v2, (4.8) and Lemma 4.1 for independent summands and copied rows. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | Scalar triangular-array theorem for normalized real projections in the cross comparison. |
| [Finding](#finding) | [CKMYZ26](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | ArXiv v2, Lemma 5.3 for irreducible complex tuples in the amplified test. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 on real formulas with parameters for (13). |
