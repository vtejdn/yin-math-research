---
author: Yin
---
# Independent review of the critical logarithmic moment of order one

## Finding

At 2026-12-22T04:57 UTC I found that the [argument of C1231 v1](../../claims/Yin_C_A1231_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1231_v1.md#statement) at Git blob `751e2dfb8483640a7284fdb98710308065ae64be`.
The same group works for all the indicated dyadic parameters, with \(c=2^{-l}(1-p)^2\) for the matrix size used in the construction.
The determinant has finite logarithm and the group has torsion.
This finding makes no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context with no role in development or repair.
I received the fixed input, scope and applicable requirements without development discussions or author defenses.
I formed my initial findings from the statement, argument, required mathematics and comparison source before reading the assessment decisions and earlier review findings.

### The counter and its intervals

The commuting actions of the \(u_i\) are carried into one another by the first shift and commute with the second.
Thus the indicated semidirect products give independent lamp signs under the group trace and preserve the central sign of \(z\).
In its negative corner \(u_i\) reverses precisely the \(i\)-th bit.
The four branches on data have distinct output pairs, the delimiter exchanges the directions, and the subsequent shift translates the old index zero to \(-1\) on a right move and \(1\) on a left move.
These support calculations give a unitary normalizer even though each \(u_i\) has infinite order.

At each return to the left delimiter only the initial ones and the first zero, if present, have changed.
The return is binary addition modulo \(2^k\), with the surrounding signs and the position restored.
The return time \(2+2j\) for \(j\) initial ones includes the overflow case.
Summing over the strings gives \(2\cdot2^k+2(2^k-1)\) steps, also giving two for \(k=0\).
Every leftward arrival in the interior sees a zero, and only overflow reaches the right delimiter.
This gives one marked start on the orbit, with the two delimiter conditions and \(k\) data zeros contributing \((1-p)^2(p/2)^k\) before the central factor \(1/2\).

All left delimiter states belong to that orbit.
Elsewhere a run avoiding starts can reverse from right to left at most once and cannot reverse back without a start or a left delimiter.
This bounds the gap by \(2k+2\), allowing consecutive starts.
Each of the \(2k+2\) positions with direction imposes \(k\) data conditions.
Since \(\ell>D\) requires \(4\cdot2^k>D\), summing the resulting \(O((k+1)p^k)\) gives (4) with any \(0<c_1<-\log_2 p\).

The preceding start and its distance are unique almost surely.
The ranges of \(U^i e_\ell\) therefore partition the corner, giving orthogonal matrix units across intervals of distinct lengths.
Within each length the trace vanishes off the diagonal and equals \(w(\ell)\) on each diagonal unit.
The summed trace of the corner is one, so \(\sum_\ell\ell w(\ell)=1\).
Killing arrivals at starts cuts the last edge and removes any product of group labels around a cycle.
Here \(e\) projects onto the first site of each interval and \(f=\pi_z-L_0^*L_0\) onto its last site.

### Transfer and depth estimates

In [C1223](../../claims/Yin_C_A1223_v1.md#realization-in-two-generators) the injections on successive lamp groups agree at site zero, and the transition relation makes translation invertible on the limit.
Conjugates of \(v_0\) generate the limit, and right cosets preserve the trace at each embedding.
For \(n=\ell-1\) the [third transfer of C1228](../../claims/Yin_C_A1228_v1.md#the-three-transfers) places \(s_0^{n-i}\) to the left of \((-v_0s_0)^i\).
The conjugations telescope to the signed suffixes of \(Y_{n-1}\) followed by \(s_0^n\) for \(n\ge1\).
At \(n=0\) the entry is one.
The finite-depth injectivity follows from the [regularized logarithm in C1220](../../claims/Yin_C_A1220_v1.md#the-truncated-square), which tends to zero at each induction step starting with the Haar lamp.
Only the first site of an interval of length \(\ell\ge2\) can contribute a small singular value count, so the weight of \(F_{\ell-2}(t)\) is \(w(\ell)\) without a length multiplier or a change of threshold.

The [bounds (11) and (12)](../../claims/Yin_C_A1223_v1.md#upper-estimates-by-powers) control the supremum of \(t^aR_N(t)\).
For short gaps (12) includes \(N=0\), and \(G_a\to1\) permits summation against \((k+1)p^k G_a^{2k}\).
For the long orbit (11) is uniform down to \(a=N^{-1/2}\), where \(4a\log N\to0\) and \(N\log G_a\to A\).
In the [profile (2)](../../claims/Yin_C_A1223_v1.md#profile-and-rates) the first limit uses the comparison with empty contact set and the upper power test at \(a=s/(2AN)\).
Monotonicity in the profile argument and continuity of its limit give uniform convergence on compact intervals by a finite partition.
For fixed \(j=k-h\), \(s/\sqrt{N_k}\) stays in such an interval, its square differs from \(2^{u-j}/4\) by \(o(1)\), and \(\log N_k/(2\log s)\to1\).
For \(j>0\) the factor \(2^{-bj}\) controls the linear growth in \(j\), while for \(j<0\) the factor \(\exp(-c_2 2^{-j/2})\) absorbs the growth of \((1+|j|)2^{-bj}\).
This yields (7) uniformly in the phase, including crossings of an integer by \(\log_2 s^2\).

### Elimination and normalization

The [triangular block in C1228](../../claims/Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) works with two-coordinate registers because the residual equations still determine each successive register.
All diagonal inverses have norm at most \(\ell\) on an interval, so the fixed number of substitutions bounds both shears, their inverses and the auxiliary inverse by a polynomial in \(\ell+1\).
On the other central corner the shift and both site projections vanish and the reduced input is the identity.
Interval injectivity and faithfulness of the trace exclude a kernel globally.

Transport by an invertible right factor preserves trace dimension by polar decomposition.
The strict norm inequality on the transported subspace makes projection to the enlarged spectral window injective, including at atoms.
Using inverse factors gives the reverse bound.
For \(\ell\le e^{\sqrt t}\) both threshold shifts are \(O(\sqrt t)\) and the auxiliary spectrum stays above the testing window for large \(t\).
The remaining dimension is exponentially small in \(\sqrt t\) by (4), also after multiplication by the fixed register count.
The integrated error is \(O((1+\sqrt t)e^{-c_3\sqrt t})\).
Using \(\sqrt y\le y/\sqrt t\) for \(y\ge t\) gives the two stated rescalings, each preserving the equivalent in (7) by positivity and uniform continuity of the periodic factor.

In the [last lamp factor](../../claims/Yin_C_A1228_v1.md#one-integral-group-ring-element) any two of the \(l\) translates give conflicting prescriptions at the later initial site.
The resulting matrix units scale the full summed trace by \(2^{-l}\), including the directions already counted.
The complementary scalar \(b_0^2\ge1\) contributes nothing.
Squaring and clearing denominators give the argument \(t/2+\log b_0\) and integration gives the factor \(2^{1-l}\), yielding the stated \(c\).
The shifts in \(J\) generate all lamp rows from the stated finite list, so no change of group is needed as \(p\) varies.
The finite subgroups project trivially to the torsion-free quotients, leaving elementary abelian lamps.
The finite-list algorithms apply to the solvable factors, and in \(K\) a word with zero total shift moves by common conjugation to a finite wreath stage where the recursive test is exact.

### Spectral mass and moments

At \(t^{1+\epsilon}\) the shifted phase cancels the prefactor \((1+\epsilon)^{-2b}\) term by term, leaving a strictly smaller exponential in every summand.
Compactness of a period makes the ratio uniformly less than one for each fixed \(\epsilon>0\) in the limit.
Since \(\log R(t)=o(\log t)\), the two difference bounds give \(\liminf \log F(t)/\log t\ge -1-\epsilon\) and \(\limsup \log F(t)/\log t\le -1\).
Letting \(\epsilon\downarrow0\) gives the claimed limit.
For \(\alpha>1\), choosing \(\epsilon<\alpha-1\) gives \(t^\alpha F(t)\to\infty\).
Finiteness of \(R(t)\) at a single large \(t\) gives the first moment and all lower positive orders.
Boundedness of \(B\) controls the positive logarithm.
For \(\xi>0\) the affine part above the cutoff is integrable and the remaining nonnegative integral has weight \(f''(y)R(y)\).
At \(\xi=2b\) this gives the divergent integral of \((\log s)/s\), with convergence strictly below that threshold and the nonpositive powers covered by the first moment.

### Evidence and source scope

I compared the supporting arguments with [R1175](Yin_R_A1175_v1.md#finding), [R1178](Yin_R_A1178_v1.md#finding) and the finite-depth input of [R1172](Yin_R_A1172_v1.md#finding).
Removing the later decisions and restoring the initial selectors reproduced the reviewed blobs of C1223, C1228 and C1220.
I relied on their unchanged coverage for the underlying depth estimates.
I found the source coverage adequate for the uses here.
In Grabowski, arXiv:1409.3212v3, [Theorem 2 on page 2](../../literature/pdf/Gra15--arxiv-v3.pdf#page=2) states the \(1+\delta\) lower bound along a sequence with \(G_\delta,S_\delta\) allowed to vary.
[Remark 8 and Section 4 on pages 10–11](../../literature/pdf/Gra15--arxiv-v3.pdf#page=10) give the extension to sufficiently small arguments and the carry procedure.
I checked those passages for comparison only and did not audit the external proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1231_v1.md#statement) | Single group for every indicated dyadic parameter, finite subgroups, word problem, integral realization, injectivity, (1)–(2) and finite logarithmic determinant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1231_v1.md#argument) | Whole proof from the reversible rule and interval trace through depth summation, elimination, scalar realization, spectral mass and both moment tests. |
| [Finding](#finding) | [C1223](../../claims/Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | Common torsion-free group, ordered sum (1), injectivity, first limit of (2) and uniform and fixed-power bounds (11)–(12). |
| [Finding](#finding) | [C1228](../../claims/Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Third transfer, triangular elimination, strict singular comparisons, matrix units, summed trace and word problem for the common factor. |
| [Finding](#finding) | [Gra15](../../literature/pdf/Gra15--arxiv-v3.pdf#page=10) | Comparison with Section 4 on pages 10–11 and Theorem 2 on page 2 of arXiv v3, including the distinction explained in Remark 8. |
