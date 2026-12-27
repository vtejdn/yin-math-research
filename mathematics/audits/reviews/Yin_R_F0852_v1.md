---
author: Yin
---

# Independent review of the four-moment estimate for three squares of each sign

## Finding

At 2026-12-27T23:25 UTC I independently reviewed the [candidate of 2026-12-27T23:22](../../claims/Yin_C_F0848_v1.md#decision-complementary-cliques-candidate) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed candidate, its specified inputs and the scope of the review, with no development discussion, author defense or earlier review conclusions.

**Verdict.** The entire argument supports (1), the failure of the three-moment test for this class at the stated boundary, and both versions of the row-tail implication for all active letters.
I found no mathematical gap requiring repair.
The result gives a sufficient restriction on the tails for the necessity direction of Axis A.1.
It leaves the unrestricted converse open.

### The nine pairs and their limiting supports

Taking both proposed constants in (1) equal to \(1/r\) under its negation produces positive deficits with all four errors \(o(\delta)\).
The local estimate applies to precisely this active list, including any letters without a square, so the deficits are bounded below for large \(r\).
They are bounded above by the number of letters.
Thus the errors tend to zero even after recentering at the fixed full mean.
The nested pairing gives the product of the two retained row degrees averaged at the common site, with coefficient \(B_{jk}B_{kj}=|B_{jk}|^2\).
Internal pairs give \(E T^2\) in the tested centered moment, and the product of a linear and a quadratic word has no pairing even on a shared letter.
This verifies the sign of the subtraction and all terms of \(G\).

Write \(x_j=a_jd_j,\ y_k=b_kh_k\).
Subtracting the right side of (3) from its left gives exactly
\[
  3\sum_{j<l}\operatorname{Var}(x_j-x_l)
    +3\sum_{k<l}\operatorname{Var}(y_k-y_l).
\]
In particular the opposite-sign covariance is retained in full.
The two centered endpoint projections of \(Z_{jk}\) are orthogonal for independent uniform labels, including possible coincidences.
The difference \(L_{jk}-E_{il}Z_{jk}^2\) is precisely the second nonnegative part of \(R_{jk}\).
Substitution gives coefficients \(1/4,-1/2,5/4,7/4\) on \(L,Q,\sum m_{jk}^2,\sum R_{jk}\), respectively.
The first two terms together are bounded below by \(-L/(2r)\).
Hence \(G\), every \(m_{jk}^2\) and every \(R_{jk}\) vanish in the limit.
Each letter occurring linearly or in a mixed term has its mean deficit bounded by a fixed multiple of \(G\).
Consequently the six weighted mean deficits have a common positive limit after extraction, and those six letters occur only in their squares.

For each pair the limit of \(z\) has strictly positive second moment and mean zero.
Independence of the two labels carries to the product of the limiting laws.
Three distinct support points would yield at least five sums in the support, whereas the residual allows only \(-b,0,a\).
With two points, their ordered sums force \(a=b\) and the equal mixture of \(\pm a/2\).
There is no limiting mass at the cut \(z=0\).
The zero set of the entrywise penalty consists of the three vertices in the proof, distinguished by their signed images.
Compactness therefore gives (4) in mean absolute error.
For a shared first index the two row approximations both approach the shared degree in mean, with factors tending to \(1/2\).
Their indicator difference thus tends to zero in mean.
For a shared second index the same reasoning applies to the complements.
Any two pairs are connected in at most two such steps.

### Fourth moment and sharpness

Replacing one edge costs at most its mean absolute error since the two endpoint labels are independent and every other weight is bounded by one.
The class masses tend to \(1/2\), so the retained tables act by the two displayed matrices.
I obtain the stated coefficients \(B_0,\ldots,B_3\) from the reciprocal equations, including \(B_3=(429/16)\mathbf1\).

I also checked the fourth moment directly by grouping the fourteen noncrossing pairings of the eight steps according to which square factors they join.
Put \(v=3(S_+-S_-)\mathbf1\) and \(K=3(S_+^2+S_-^2)\).
Then \(v^2=(9/4)\mathbf1,\ K\mathbf1=(15/4)\mathbf1,\ Kv=3v/4\).
The four singleton blocks contribute \(E v^4=81/16\).
One joined pair and two singletons give four adjacent choices of weight \(E(v^2 K\mathbf1)=135/16\) and two opposite choices of weight \(E(v Kv)=27/16\).
Two joined pairs give two choices of weight \(E[(K\mathbf1)^2]=225/16\) each.
For a joined triple the rooted weight is \(3[S_+((S_+\mathbf1)^2)-S_-((S_-\mathbf1)^2)]=v/4\), giving four choices of weight \(9/16\) with the singleton.
The single block contributes \(3\sum_{\sigma=\pm}E[(S_\sigma\mathbf1)^4]=51/16\).
The sum is \(303/4\), against \(2\cdot6^2+6=78\) at full tables.
Swapping the signs and classes kills the odd moments and \(E(v^2+K\mathbf1)=6\).
The half-size example has \(L_{jk}=a^2/2\) and \(E w_{jk}^2=a^2/4\) for each pair, proving the claimed limitation.

For the remaining disjoint polynomial all tables can be replaced by full ones at vanishing cost.
In an alternating fourth product, a pair joining its two occurrences separates the two square-polynomial factors and gives them independent root labels across that full edge.
Without a joining pair, the two full factors pair internally.
Thus the cited cumulant addition works also for the signed six-letter sum.
Agreement through order three leaves the full minus tested fourth moment difference \(9a^4/4\) unchanged by the addition.

### Transfer and source scope

The compact target is the law of a bounded selfadjoint polynomial in the semicirculars.
Choose fixed cutoffs \(\alpha_r\downarrow0\) so that at \(\alpha=\alpha_r\) the inner upper limit for the enlarged tail test is at most \(1/r\).
Start the stage sufficiently late that the test is at most \(2/r\), \(n\alpha^2\ge r\), and the fixed-cutoff comparison holds to tolerance \(1/r\) at the first \(r\) singular-value levels.
This yields the required common diagonal choice without any uniformity assumption in the cutoff.
The exact excess of the missing row degree over the original row tail is
\[
  \frac1n+\sum_{l\ne i}
      \left|\mathbb E\big[W_{il}\mathbf1_{\{|W_{il}|\le\alpha\}}\big]\right|^2
  \le \frac1n+\frac1{n\alpha^2}.
\]
The row test changes by \(o(1)\) since the profiles lie in \([0,1]\).
If \(L\) stays bounded away from zero along a subsequence, the slack \(\epsilon L/2\) absorbs this error and \(L\le C(P)\delta\) makes (1) contradict the truncated moment limits.
Otherwise \(L\to0\) forces \(E T^2\to0\), hence \(G\to0\) and all deficits vanish.
The normalization of (L-off) gives the factor \(n/(n-1)\) on each mean deficit.
No independence between sizes or convergence of untruncated moments is needed.
The positive-part example follows by bounding \(a^2d+b^2h\) by \(a^2+b^2\), and constant limiting profiles below \(1/4\) meet the input test alone.

I checked the cited project inputs at their uses and found no missing substantive source for this proof.
The review uses the local bound and the compact-limit reduction at their fixed scopes and does not reassess unrelated results in the supplying Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0848_v1.md#statement) | All finite tables in (1), sharpness of the order for the class, both tail tests and the examples. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_F0848_v1.md#quadratic) | Negation, local bound, all nine pair inequalities and limiting equalities. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_F0848_v1.md#partition) | Product law, two-point support, entry recovery and common partition. |
| [Finding](#finding) | [Fourth moment](../../claims/Yin_C_F0848_v1.md#fourth) | Limiting tree weights, full and tested moments, sharpness and restoration of the other terms. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0848_v1.md#transfer) | Simultaneous cutoffs, centering error, positive and vanishing loss cases, and all active letters. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity on active letters in the stated subclass. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, matrix scaling, (D-trunc) and (L-off). |
| [Finding](#finding) | [Local bound](../../claims/Yin_C_F0847_v1.md#statement) | Coefficient and active-list hypotheses and exclusion of small deficits. |
| [Finding](#finding) | [Compact limit reduction](../../claims/Yin_C_F0843_v1.md#statement) | Forward implication, compact target, convergence of table moments and original tail bound. |
| [Finding](#finding) | [First two moments](../../claims/Yin_C_F0845_v1.md#reduction) | Pairing identities with linear terms allowed on the same list. |
| [Finding](#finding) | [Endpoint projections](../../claims/Yin_C_F0823_v1.md#argument) | Orthogonal decomposition for real symmetric signed tables. |
| [Finding](#finding) | [Tree conventions](../../claims/Yin_C_F0840_v1.md#uniform) | Independent site labels, normalized action and the full-table law. |
| [Finding](#finding) | [Reciprocal equations](../../claims/Yin_C_F0840_v1.md#formal) | Formal expansion through fourth moments for signed squares. |
| [Finding](#finding) | [Addition](../../claims/Yin_C_F0847_v1.md#fourth) | Paired-word proof for disjoint polynomials with one list full. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0843_v1.md#linear) | Negligibility at each fixed cutoff and the slow diagonal selection. |
