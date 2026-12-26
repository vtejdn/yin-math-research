---
author: Yin
---

# Coupling thresholds for a bounded free inverse under diagonal truncation

## Finding

At 2026-12-26T13:34 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of the [candidate dated 2026-12-26T13:25](../../claims/Yin_C_F0606_v1.md#decision-couplings-candidate), including the probability estimate, the two coupling quantifiers and all sharpness claims.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the review instructions, without development dialogue, defenses or prior findings.
This initial review uses the established Claims at their indicated scopes and checks the applications below.
It does not certify their entire transitive proofs or assess completion of either Task.

**Verdict.** The proof establishes all four assertions and the conditional Brown convergence consequence.
No mathematical gap remains in this scope.
In (2) the constant is independent of the laws, while “sufficiently large” is for each fixed sequence of laws.
The latter distinction matters even with (L-off).
Take \(p_n=1\), \(Q(x)=x-3\) and independent purely imaginary raw upper entries with a common bounded atomless centered law of unit variance.
Put the normalized diagonals equal to three at one arbitrarily large odd size and zero elsewhere.
Truncation holds, yet at that size \(Q(W)\) is skew-symmetric, so \(b_n=1\) while the right side is \(C_{Q,\epsilon}n^{-2}\).
Thus a starting size uniform in the diagonal laws would be a false strengthening.

### Identity on the cells

A shrunk coefficient subspace would give a kernel of positive tracial dimension.
The [successive tight subspaces](../../claims/Yin_C_F0385_v15.md#blocks) therefore give square diagonal factors with [strict expansion](../../claims/Yin_C_F0424_v1.md#statement).
Constant factors are invertible, and a finite union bound suffices for the others.
For odd \(q\) the exclusion at drift \(D\) in the bounded free argument is deterministic.
A nonzero matrix satisfying the sign equations would be invertible by strict expansion on its transpose kernel and give the forbidden odd obstruction.
Compactness after normalization gives the corresponding small diagonal test.

At a fixed mask, after fixing the diagonals, residuals and cell labels, the determinant has degree at most \(2q\) in each selected pair of real coordinates.
For a nonzero multilinear form on the feature spaces, fix a vector in the last space leaving a nonzero form on the preceding spaces.
Induction makes the last functional nonzero almost surely after drawing the earlier entries, and the independent last feature gives its proper kernel zero mass.
Every cell of positive mass in the atomless component is infinite and its features span its assigned space.
Hence the test concerns the whole product required by the deterministic results.
A finite union over masks makes the test valid almost surely for one array of potential draws simultaneously.
Only after this identity test does the argument condition on the potential draws to witness a core norm bound.

### Graph and matrix estimates

For the capped \(p\), \(np^2=o(1)\) and \(\theta\le\theta_n+2n^{-2}\), giving \((\log n)/2\le np\le3\log n\) on the stated sizes eventually.
For the binomial tests, deleting a fixed number of sites only changes the factor \(\theta/n\) by a bounded ratio.
One can choose \(d\) with \(d\log(4e/d)<\sigma\).
For \(r\) distinct sites the tested edges to their complement are disjoint, giving (4) after summing over at most \(g^r n^r\) choices.
The exponent \(40(1/7-1/50-\sigma)>3\) suffices for the tail.
Testing both endpoints outside a prescribed path similarly gives the factor \((n^\sigma\theta/n)^2\) independently of the path, and the sum over paths costs at most \(O(n(\log n)^6)\) times this factor.
Two nearly low colors at one site also give the squared factor.
Separation lets a core vertex lose at most one neighbor per color, and a vertex losing one cannot itself be nearly low.

The upper degree and small set bounds use only the upper bound on \(p\).
In the two-sample rank argument the number of marks remains of order \(n\log n\), dominating both the fixed deletion allowance times \(n\) and the \(O(n\log\log n)\) logarithm of the polynomial dimension bound.
The rank test passes to induced graphs by extension by zero.
All choices for a low site and its designated neighbor lie within distance two of that low site.
Separation by more than six prevents a vertex from having neighbors in two groups.
For each low site the three disjoint lists use only boundedly many sites, with at least \(d\log n\) candidates for each additional choice before exclusions.
Thus each pivot set costs at most \(2g+1\) neighbors per vertex and color, and \(V\) costs at most one.
The [overlap condition](../../claims/Yin_C_F0602_v1.md#attachments) allows at most three neighbors lost per vertex and color.
After these losses and the fixed edge deletions, each part still supplies at least \(d_0\log n/2\) neighbors per vertex and color.
Failed expansion for \(u\) sites would give at least \(d_0u\log n/4\) edges on at most \((L+1)u\) sites, contradicting the small set bound.
Together with the rank cut test this yields connected nonbipartite colors in the required graphs.
The regular site counts are \(n-O(n^{1/7})\), so the border and list sizes meet the [affine](../../claims/Yin_C_F0601_v1.md#statement) and [infinite product](../../claims/Yin_C_F0602_v1.md#statement) restrictions.

Isolation at a fixed site costs at most \(g\theta/n\) independently of the diagonals.
Summing the diagonal threshold probabilities gives \(O(n\Delta_n)\).
For a pair of sites the isolation bound is \(g^2(\theta/n)^2/(1-p)\) because at most one edge is shared.
Each normalized residual \(R_j\) has \((1-p)\mathbb E|R_j|^2\le 1/n\).
Thus \(\|\sum_j R_j B_j\|_{\rm HS}^2\le\sum_j|R_j|^2\sum_j\|B_j\|_{\rm HS}^2\) gives the needed second moment without centering the residuals.
Independence from the masks gives \(O(\theta^2/n)\) after summing over ordered pairs.
On the separated event the residuals give exactly the off-diagonal entries within \(I\).
The diagonal test and the Hilbert–Schmidt estimate therefore supply the operator norm bound on \(H_{II}\).

For the exponential moment estimates one uses the actual independent strict upper entries unconditionally, with total expected square sum \(O(n)\).
Clipping at \(T^2\) supplies the required bounded summands.
The diagonal estimate uses only independent site indicators of total mean \(o(n)\).
Removing at most \(n/8+n/5\) sites in addition to \(Z\) leaves more than \(m/3\), where \(m=n-t\).
The surviving diagonal blocks are bounded and the strict upper square sum controls both orientations, so the unnormalized Hilbert–Schmidt norm is \(O(\sqrt n)\le m^{3/4}\) eventually.

### What remains random

When \(t=0\) the deterministic graph hypotheses of the unbordered criterion hold by the preceding estimates.
Its separate random graph sufficient condition with constant above two is unnecessary.
An identity would require odd order and an invertible block diagonal \(S\) making the product with the pencil alternating.
Its equations along odd closed walks give the excluded transpose signs at a small diagonal site.

For positive \(t\), the prescribed core masks, absent internal edges of \(Z\), and count constraints identify \(Z,j_i,I\) uniquely.
The resulting disjoint classes can include previously discarded outcomes.
Within each class, fixing the advance draws leaves independent groups indexed by site and color into the core, each restricted only by its count.
The chance of a specified neighbor is zero in a missing color, at most \(d\log n/m\) in a positive low color by exchangeability, and at most \(2p\) elsewhere since the mean is at least \((\log n)/3\) and the variance at most the mean.
Pairing distinct groups and summing over \(m\) endpoints costs \(O(t^2(\log n)^2/n)\), including different colors at a single site.

Among the surviving cases, \(H\), the reflected residual defaults in both directions, the core product and one choice of core values are fixed.
If the core norm test has a witness in any such case, the same subset works for the fixed core.
The remaining attachments have distinct incident endpoints and the required lists, even when \(V\) or all lists are empty.
Since \(t\le n^{1/7}\le m^{1/6}\), the missing-color theorem gives one set of at most \((8q+2)t\) vertices for all permitted identities.
Hitting it costs \(O(t^2\log n/n)\) under the original count restrictions.
There is no conditioning on success of the separation, collision, rank or matrix tests in either probability bound.
The estimate is pointwise for a finite sum over masks and needs no measurable choice of a hitting set.
Averaging uses \(\mathbb E t^2=\mathbb E(t)_2+\mathbb E t\).
Since \(2\sigma<\epsilon\) and \(\Delta_n\) is bounded, all logarithms and the error from capping \(p\) fit (2).

### Couplings and converse examples

For each fixed denominator and sequence of laws, bounded convergence gives necessity of \(b_n\to0\) for existence of a successful coupling.
One uniform variable with thresholds \(b_n\), followed by sampling the full one-size laws restricted to the prescribed outcomes, gives sufficiency and preserves all within-size laws.
Almost sure success under every coupling is equivalent to summability of the failure probabilities, with independent sizes witnessing failure when the sum diverges.
Under (L-off), bounded free invertibility implies injectivity, and the planar limit along exact evaluations then gives the full sequence for each fixed realization in the successful coupling.

Bounded \(\theta_n\) suffices by (2).
For unbounded \(\theta_n\), raising the lower bound to \(p'_n\) leaves \(\theta'_n\) divergent along the chosen subsequence since the replacement gives order \(\sqrt n\).
The example has bounded free inverse because the standard semicircular support is \([-2,2]\).
The normalized strict upper magnitudes are at most \(\sqrt{3/(np'_n)}\to0\), the raw variances equal one and the independent marks give \(\Delta_n=r_n\).
For \(p'_n\le1/2\), the shared edge multiplies the product of two isolation probabilities by at most two.
The count of marked isolated sites has second moment at most \(\mu_n+2\mu_n^2\), and each such site gives a zero row.
Cauchy–Schwarz gives \(b_n\ge\mu_n/(1+2\mu_n)\) for positive mean.
The subsequence choice makes \(\mu_n=1\) and \(r_n\to0\), ruling out almost sure eventual exactness under any coupling for that example.

Under subpolynomial growth, \(p'_n=p_n\) eventually and \(a+\epsilon<1-\delta\) with \(a<1/50\) makes the graph error in (2) at most \(O(n^{-\delta}\theta_n)\) apart from the summable remainder.
For \(r_n=n^{-\delta}\) one has \(\mu_n\to0\), and indices with \(p'_n>1/2\) contribute a summable geometric tail.
This proves the divergent direction as well, including the boundary \(c=1\) by \(n^{-\delta}\theta_n\sim1/(n(\log n)^c)\) in the proposed window.
At fixed multiples, \(\theta_n\sim n^{1-\lambda}\) gives summability under \(\Delta_n=O(n^{-1})\) for \(\lambda>1\) by taking \(\epsilon<\lambda-1\).
For \(\lambda\le1\) the actual mass \(\log n/n\) meets the lower bound, and \(r_n=1/n\) gives raw diagonal second moment nine and \(\mu_n\sim1/n\).
With qualitative truncation the existence and every-coupling thresholds follow respectively from boundedness and summability of \(\theta_n\).
The claim gives no general converse for \(\Delta_n=O(n^{-1})\) outside these fixed multiples.

### Source coverage

I found no missing substantive source in the candidate's uses of the fixed results.
For the [partition argument](../../claims/Yin_C_F0598_v1.md#sampling) I also checked and accept [Moser and Tardos, arXiv:0903.0544v3, Theorem 1.1, p. 1](../../literature/pdf/MT10--arxiv-v3.pdf#page=1) at statement level.
Disjoint label sets give independence from the whole collection outside each dependency neighborhood.
For failure probability at most \(n^{-\kappa_0}\) the weight \(n^{-\kappa_0/2}\) suffices since the neighborhood size is \(O(\log^2 n)\), even for arbitrarily small fixed positive \(\kappa_0\).
The original proof and other external sources behind the established Claims were outside this inspection.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0606_v1.md#statement) | All four assertions, universality, optional Lindeberg condition and consequence for fixed realizations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0606_v1.md#argument) | Whole proof, including simultaneous identities, factorial moments and graph exceptions. |
| [Finding](#finding) | [Matrix bounds](../../claims/Yin_C_F0606_v1.md#bounds) | Isolated submatrix in operator norm and a large core compression in Hilbert–Schmidt norm. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_F0606_v1.md#conditioning) | Degree classes, conditional independence, lists, common set and averaging. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_F0606_v1.md#consequences) | Both coupling quantifiers, both converse constructions and endpoint asymptotics. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, raw moments, diagonal truncation and optional (L-off). |
| [Finding](#finding) | [Denominator tier](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse and eventual exact evaluation for a fixed denominator. |
| [Finding](#finding) | [Planar limit](../../claims/Yin_C_F0592_v1.md#statement) | Weak Brown convergence along all exact sizes under the additional upper condition. |
| [Finding](#finding) | [Free exclusion](../../claims/Yin_C_F0598_v1.md#domain) | Odd strict block at zero and at sufficiently small diagonal vectors. |
| [Finding](#finding) | [Unbordered product](../../claims/Yin_C_F0600_v1.md#statement) | Deterministic criterion when there are no low sites. |
| [Finding](#finding) | [Cells and couplings](../../claims/Yin_C_F0600_v1.md#marginals) | Product identity and exact one-size failure criteria for some and all couplings. |
| [Finding](#finding) | [Qualitative series](../../claims/Yin_C_F0603_v1.md#statement) | Universal every-coupling series with diagonal truncation alone. |
| [Finding](#finding) | [Strict reduction](../../claims/Yin_C_F0603_v1.md#argument) | Fixed factors, good sites and sampling of a common atomless mass. |
| [Finding](#finding) | [Degree tests](../../claims/Yin_C_F0603_v1.md#low) | Modified exponent, bounded deletions, paths and internal degrees. |
| [Finding](#finding) | [Uniform graph proof](../../claims/Yin_C_F0603_v1.md#graphs) | Rank, partition, density, expansion and overlap bounds with shorter lists. |
| [Finding](#finding) | [Conditional classes](../../claims/Yin_C_F0603_v1.md#conditional) | Disjoint events and incident probabilities refined by zero counts. |
| [Finding](#finding) | [Sparse upper law](../../claims/Yin_C_F0603_v1.md#sharp) | Bernoulli times uniform entries and the isolation estimate with random marks. |
| [Finding](#finding) | [Missing-color theorem](../../claims/Yin_C_F0605_v1.md#statement) | All fixed data, norms, graph and list requirements and simultaneous hitting conclusion. |
