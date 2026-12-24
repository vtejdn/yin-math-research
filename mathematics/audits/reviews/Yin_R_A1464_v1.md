---
author: Yin
---
# Brown projections from inverse Gram sums

## Finding

On 2026-12-23T23:51 UTC an isolated agent for Yin independently checked the full [C1505 proposal](../../claims/Yin_C_A1505_v1.md#decision-initial) dated 2026-12-23T23:48.
The reviewer had no part in development and received the fixed proposal, its required mathematical inputs and the review instructions without proposer discussion, defenses or prior findings on the proposal.
The complete argument passes with the [C1504 initial assertions](../../claims/Yin_C_A1504_v1.md#decision-initial) taken as premises.
This review checks their applicability, leaving their proof and acceptance to separate scrutiny.

### Determinants and limits

The circular mean for the power \(nk\) and the upper bound \(\log 2+H(T^{nk})\) give (6) after division by \(k\) and passage to \(k\to\infty\).
The bound follows because each generalized singular value increases by at most one under the scalar shift.
In [C927 (3)](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) the middle factor \(DE\) has contractive inverse and the outer factors are contractions, so multiplicativity gives precisely \(H(T^{nk})\le kH(T^n)\) without a power convergence hypothesis.

All block products use the affiliated algebra with the summed matrix trace.
The two eliminations have diagonal pairs \((R_{n-1},G_n)\) and \((B_n,I)\).
The first pair consists of logarithmic units, and each shear has determinant one by conjugacy to its inverse and multiplicativity.
Thus \(B_n\) is a logarithmic unit before taking any limit, and the two inverse lower right blocks in (7) agree.

For \(0\le X\le Y\), an excess in trace of \(1_{(t,\infty)}(X)\) over \(1_{(t,\infty)}(Y)\) would survive intersection with \(1_{[0,t]}(Y)\) and bounded domain cuts of arbitrarily small trace loss.
A nonzero vector there contradicts positivity of \(Y-X\).
This comparison applies to the unbounded Gram sums and bounds the positive logarithm tails of \(B_n\) by those of \(I+TT^*\).
Normality gives convergence in measure of the decreasing contractions \(R_n\) to their strong limit.
Consequently [C1504 (2)](../../claims/Yin_C_A1504_v1.md#truncating-the-positive-logarithm) gives \(\ell(B)\ge\limsup\ell(B_n)\), and \(B\le B_n\) gives the reverse bound.
The increments are nonnegative by Gram monotonicity and their means telescope from \(G_0=I\).
This proves finiteness of both logarithmic parts of \(B\), including exclusion of a kernel.
Inverse order now gives tightness of \(B_n^{-1}\).
In the inverse difference, cutting each outside factor at a fixed large level leaves errors of small rank on multiplication and a middle factor tending to zero in measure.
The same reasoning permits the fixed outside factors \(T^*,T\) in (9).
No estimate assumes that the inverse of the strong limit \(R\) exists.

### The two corners and the radial laws

Equation (9) makes \(B^{-1/2}T\) bounded.
Its initial and final projections are equivalent, so their complements are equivalent by finiteness even with nontrivial center.
The two defects give \(KRK^*=R\) and hence \((qKR^{1/2})(qKR^{1/2})^*=0\).
The support inverse gives \(qKp=qTp=0\).
In the \(p\) corner, \(WW^*=p\) first implies boundedness and then unitarity by finiteness.
Both similar pairs \((pKp,W)\) and \((pTp,W(p-R)^{1/2})\) lie in the logarithmic ring.
Their change of basis \(P\) need only be a unit in the affiliated corner, exactly as allowed by [C1504 (1)](../../claims/Yin_C_A1504_v1.md#statement).
In particular no cancellation of a possibly divergent \(\ell(P)\) occurs.

For the resulting contraction, (6) puts all Brown mass in the closed disk.
On \([0,1]\) the functions \(\log^+(t/s)/\log(1/s)\) converge boundedly to \(1_{\{1\}}\) as \(s\uparrow1\).
The singular law has no atom at one because \(R\) is injective on its support, so (6) excludes all Brown mass on the unit circle.
Writing \(m=\int\log^+|z|\,d\mu_T(z)\), the verified inequalities give
\[
 m\le\liminf_n H(T^n)/n\le\limsup_n H(T^n)/n
 \le\tfrac12\ell(B)=\ell(qTq)\le m .
\]
Here the upper estimate uses both \(G_n\ge I\) and \(G_n\ge |T^n|^2\).
The equality uses the triangular determinant of \(K\), with \(\ell(pKp)=0\) and \(qKq=qTq\).
Thus the negative logarithm integral in the complementary corner vanishes, giving the required open disk split.
The trace weights are inherited throughout, so either zero corner contributes zero.
Translation and positive scaling preserve all hypotheses.
For the radial laws the forward and backward differences of the positive log excess bound each strict upper tail from below and above, respectively, after reversing the sign.
Their limiting bounds agree at each positive continuity radius.
Since the limiting radial law is a probability, these tails determine weak convergence even if mass accumulates at zero.

### Invariant projections

The product \((1-p)f\) intertwines the indicated compressions because \((1-p)Tp=0\) and \(Tf=fTf\).
The same cancellation works with the given rectangular \(D\) between two operators.
Mutually singular corner measures force the compressed map to vanish by C1504, establishing maximality, uniqueness and (3).
For the valuation identity the source support of \((1-p)f\) is \(f-(p\wedge f)\) and the target support is \((p\vee f)-p\).
Their equal measures are exactly the two differences \(\nu(f)-\nu(p\wedge f)\) and \(\nu(p\vee f)-\nu(p)\) by nested invariant decomposition.
In the source one uses invariance of the kernel \(p\wedge f\), and in the target the final support is invariant under the complementary compression.

The affiliated range of the two-column row gives the finite join, and the intersection of range modules gives the meet.
Multiplication in measure preserves invariance at monotone projection limits.
Nested measure differences are positive with mass equal to the trace difference, yielding total variation continuity.
The valuation therefore gives union and intersection restrictions first for pairs and then for countable families.
Passing to the adjoint exchanges the two complementary corners and conjugates their Brown measures.
Requiring the splitting simultaneously for conjugate sets makes the complement argument work for every \(T\), and the disk construction and all closure operations stay in \(W^*(T)=W^*(T^*)\).
Meet zero and join one follow for complementary sets.
For example the idempotent with rows \((0,1),(0,1)\) has complementary eigenlines spanned by \((1,0)\) and \((1,1)\), confirming that orthogonality can fail.

### Sources and limits

The recorded [HS07 logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [Brown measure results](../literature/HS07/Yin_U002.md#hs07-u002) cover the stated finite tracial setting, matrix normalization, invariant corners, affine and power maps and circular mean.
The derivation of (6) avoids any reliance on the auxiliary iteration discussed in the latter source record.
The [HS09 bounded factor theorem](../literature/HS09/readme.md) and [DSZ17 Theorem 1.1](../literature/DSZ17/Yin_U001.md#dsz17-u001) serve only as comparisons.
I found no missing source input in the cited interfaces.
I used the recorded source inspections at statement and applicability depth without independently auditing the original papers.
The finding concerns affiliated products and the weak radial law, with no conclusion on ordinary iterated Hilbert space domains, priority or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1505 statement](../../claims/Yin_C_A1505_v1.md#statement) | All quantifiers, corner conventions, (1)–(5), maximality, generated algebra and radial weak convergence. |
| [Finding](#finding) | [C1505 argument](../../claims/Yin_C_A1505_v1.md#argument) | Whole proof through the Borel closure, including all limits, the two metric similarities and rectangular covariance. |
| [Finding](#finding) | [C1504 initial decision](../../claims/Yin_C_A1504_v1.md#decision-initial) | Similarity, upper semicontinuity (2) and rectangular compression equality as premises, with their hypotheses checked here. |
| [Finding](#finding) | [C927 product bound](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) | Inequality (3) and its direct proof for the finite logarithmic ring. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, inverse and determinant conventions for logarithmic operators and matrices. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Potential, invariant corners, circular mean and pushforwards at the stated source depth. |
