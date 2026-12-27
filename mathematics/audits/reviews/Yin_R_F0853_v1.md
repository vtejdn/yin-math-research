---
author: Yin
---

# Disjoint row losses and the choice of opposite pairs

<a id="finding"></a>
## Independent review of the pair estimate

At 2026-12-27T23:31 UTC an isolated Codex reviewer for Yin checked the entire [F0849 v1 candidate](../../claims/Yin_C_F0849_v1.md#decision-overlap-candidate), dated 2026-12-27T23:30, including its example.
The reviewer had no role in development and used the fixed candidate, its listed inputs, the relevant Task scope and directly linked definitions, without development discussions or earlier findings.

**Verdict.** The finite estimate and its consequence for Axis A.1 hold, and the example correctly shows a limitation of the second moment argument.
Here mean weak convergence is to the law of \(P\) evaluated on free standard semicircular variables, as in the referenced Axis and F0848.
This target is essential when identifying the four limiting moments.
There is no unresolved step at that scope.
The result leaves the converse outside the stated row condition open.

### The two alternatives

Failure with \(c=\epsilon=1/r\) gives positive deficits and errors \(o(\delta)\), with \(\delta\) bounded above by the number of active letters.
F0847 applies with exactly three squares of each sign and bounds these deficits away from zero.
Along a common subsequence of the finitely many scalar averages, each minimum vanishes in the limit.
The alternative can depend on the pair.

The two pairings of four letters contribute the product of row means at the root and the nested return along reversed colors.
Thus centering at the full mean gives the term \(-E T^2\) and the nonnegative linear and mixed losses \(G\) in F0848.
Keeping the cross covariance and using \(\operatorname{Var}(\sum_{j=1}^3 X_j)\le3\sum_j\operatorname{Var}(X_j)\) on each side gives \(3(F-G)\ge\sum_{j,k}\Phi_{jk}-3(E T)^2\).
Substituting the residual identity for \(aD-bH\) gives exactly
\[
            \Phi=-\psi/2+5(ap-bq)^2/4+7R/4 .
\]
This proves the first alternative and its equality requirements when \(\lim\psi\le0\).

For the second alternative the lost entry mass on restricting \(D\) to \(U^2\) is at most \(2E[d\mathbf1_{U^c}]\), and the bound for \(H\) uses \(2E[h\mathbf1_U]\).
Their sum is at most \(2\sqrt{E dh}\).
Row means contract this error in mean absolute value, and squaring costs at most a factor two.
If both limiting means are positive, the restricted positive table has normalized mean \(p/s^2\) and normalized squared row average \(E d^2/s^3\) in the limit.
Orthogonally removing both one-site terms gives \(2E d^2\le sp+p^2/s\), with the corresponding bound for \(h\).
In particular
\[
 \frac{2p+3p^2-4E d^2}{p^2}
 \ge \frac{2t}{p}+3-\frac2s
 \ge \frac{3s^2-4s+2}{s^2}=A.
\]
The two positive bounds satisfy \(AB-9=2(s-t)^2/(s^2t^2)\).
The quadratic form on \(ap,bq\) can vanish only for \(s=t\), where \(A=B=3\) and \(ap=bq\).
Both bounds must be sharp, hence \(p=s^2,\ q=t^2\) since \(s,t>0\).
This gives equal weights and full missing tables on the respective half squares in mean absolute error.
If either mean is zero, the full-site bound \(2E d^2\le p+p^2\) and its counterpart give \(\Phi\ge a^2p^2+b^2q^2\) in the limit, including empty supports.

### Common partition and moments

The first two moment errors give \(E T,F\to0\), so every pair attains equality and \(G\to0\).
The common weighted mean must be positive since a mixed loss dominates the deficit on either participating letter times the squared coefficient.
The same reasoning for linear losses excludes all other uses of the six letters and forces full limiting tables on the remaining active letters.

For a pair in the first alternative, vanishing \(R\) makes the sum of two independent limiting signed degrees take values in \(\{-b,0,a\}\).
Its variance is positive, and three support points would give at least five sums.
Two points therefore have doubles \(-b,a\) and sum zero, with equal masses by centering.
The entry penalty in \(R\) distinguishes the two cliques from the zero entries across them.
Thus both alternatives produce the same type of approximation.
Two partitions sharing a positive table have indicators within \(o(1)\) in mean since its degree approximates half of either indicator.
A shared negative table gives this for the complements.
A path of at most two such comparisons connects any two pairs.

Replacing one edge weight changes the tree average by at most the mean absolute difference of the two weights.
For the two retained half-site operators in F0848 the reciprocal expansion gives \(B_0^2=9/4,\ B_1=15/4,\ B_2=B_0,\ B_3=429/16\) pointwise.
The fourth coefficient is \((81+405+225+72+429)/16=303/4\), against \(78\) for full tables, with lower moments \(0,6,0\) in both cases.
In mixed words with the other polynomial, a pair on a full-table letter averages the enclosed tree independently of the starting site.
Consequently these words through order four use only matching lower moments of the six-letter sum.
The gap \(9a^4/4\) contradicts the assumed errors.
Conversely a sequence matching the target at positive limiting deficit must violate the row bound eventually, and finiteness of the nine pairs gives one fixed violating pair after extraction.

### Original entries and example

The strict iterated upper bound gives a common positive margin below \(\epsilon\) at all sufficiently small fixed cutoffs and then all sufficiently large sizes for each cutoff.
The fixed-cutoff comparison in F0843 allows increasing each stage's starting size to enforce that margin, the singular comparison and \(n\alpha_n^2\to\infty\) together.
Centering loses at most \(1/(n\alpha_n)^2\) of variance per off-diagonal entry, and the erased diagonal adds \(1/n\) to each missing degree.
The resulting uniform \(o(1)\) perturbation preserves the test with its margin.
F0843 supplies the four target moments under (D-trunc) without restrictions on pseudovariances or coupling over sizes.
The finite estimate then gives \(\delta\to0\), and at each fixed positive threshold the normalized off-diagonal tail is at most \(n m_j/(n-1)\) eventually for each active letter.

For the example the full subset gives pole sums \(27/25,48/25\).
The endpoint degrees have \(E d^2=29/125,\ E h^2=64/125,\ E dh=16/125\), and \(p=bq\) throughout.
The endpoint values of \(\Phi\) are \(4329/5000\) and \(-95/5000\).
The centered degrees scale by \(\tau\), so interpolation is affine in \(\tau^2\) and the zero is \(\sqrt{4329/4424}\).
Identical degrees within each sign give equality in the variance bound, hence the second moment difference is \(3\Phi\).
At that interior zero both overlap and \(R\) are positive, forcing \(\psi=7R/2>0\).
Only the first two moments are asserted to match.

**Source scope.** The fixed project references supply the required statements and definitions.
I checked the interfaces of the local estimate and compact-limit reduction as inputs, without reauditing their entire proofs.
The new deductions use elementary inequalities and finite moment identities.
I found no missing external source at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0849_v1.md#statement) | Uniform four-moment estimate and necessity at the free law. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0849_v1.md#pairs) | Both alternatives, restricted normalization, equality and zero means. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0849_v1.md#application) | Alignment, fourth moment contradiction and original tails. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0849_v1.md#example) | Pole sums, two moment differences and interior zero. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_F0848_v1.md#statement) | Three squares of each sign, other active letters and target. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity on active letters at the prescribed law. |
| [Finding](#finding) | [Independent arrays](../../claims/Yin_C_F0843_v1.md#statement) | Compact target, moment reduction and tail normalization. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0848_v1.md#transfer) | Centering and diagonal errors. |
| [Finding](#finding) | [Local bound](../../claims/Yin_C_F0847_v1.md#statement) | Exclusion of small positive deficits. |
| [Finding](#finding) | [Signed pairs](../../claims/Yin_C_F0848_v1.md#quadratic) | Centered moments, variance bound and residual. |
| [Finding](#finding) | [Endpoint decomposition](../../claims/Yin_C_F0823_v1.md#argument) | Orthogonal degree decomposition on full and restricted sites. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_F0848_v1.md#partition) | Equality for one pair and agreement across shared indices. |
| [Finding](#finding) | [Fourth moment](../../claims/Yin_C_F0848_v1.md#fourth) | Half-site coefficients and addition of full-table terms. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_F0843_v1.md#linear) | Freedom to delay shrinking the common cutoff. |
| [Finding](#finding) | [Pole test](../../claims/Yin_C_F0842_v1.md#statement) | Multiplicities on the whole subset for both orientations. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Matrix units, independence, (D-trunc) and (L-off). |
| [Finding](#finding) | [Deficit](../../claims/Yin_C_F0846_v1.md#statement) | Total mass over the active letters. |
| [Finding](#finding) | [Tree moments](../../claims/Yin_C_F0840_v1.md#uniform) | Independent site labels and full-table normalization. |
| [Finding](#finding) | [Site equations](../../claims/Yin_C_F0840_v1.md#formal) | Reciprocal series for the signed squares. |
