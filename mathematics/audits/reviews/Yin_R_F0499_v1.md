---
author: Yin
---

# Recovery from a scalar observation on a positive fraction of sites

## Finding

At 2026-12-16T01:12 UTC an isolated Codex reviewer for Yin checked the full [F0495 v1 candidate](../../claims/Yin_C_F0495_v1.md#decision-recovery-candidate) dated 2026-12-16T01:09 UTC.
I took no part in proof development.
I formed the initial findings from the statement, proof, Task scope, necessary mathematical inputs and rules without earlier review conclusions, strategy notes, proposer defenses or development dialogue.
I then checked the cited motivation and compared the input reviews at the scopes below.

Both estimates hold with the stated order of choices.
For each fixed sufficiently small \(\theta\), the event works simultaneously for all allowed omissions and initial sets.
The enlargement \(S\) may depend on those sets and the sample and works for every observation set and subspace thereafter.
The result concerns one pencil and the indicated correction range.
It gives no least singular value estimate or Task completion.

### Free columns and the linear inverse

With the stated \(\rho\), every original \(J\) contains \(\lceil\rho n\rceil\) sites for large \(n\), and this count gives a weight in \([\rho,1-\rho]\) using all \(n\) sites.
The restricted observation distance and dimension cannot increase.
The maps of F0493 have \(K\cap\ker T=0\), \(P_1=I\) and the required weighted gain.
For the cap test take \(\delta_1<\theta/16\) small enough also to leave \(\lfloor\rho n/4\rfloor\) observed rows outside \(F_0\).
If the input count is at least \(\theta n/8\), the least norm \(s\) on \(F_0\) is at least one.
The observation residual at most \(c\sqrt n\) allows at most \(c^2 n/(c_0s)^2\) sites there to fail the noise threshold \(c_0s\).
In F0428 (2) count only \(F_0\) and allow all the omitted columns in the other set, dividing both groups by \(s\sqrt n\).
The coefficient dimension is at most \(n(\delta_1\dim V+g\delta\dim H)\), which can meet the rectangle bound before fixing the positive count fraction \(\delta_1/2\).
No label for the rest of \(J\) is needed for this test.
The exponent 10 absorbs \(4^n\) choices.
A surviving row gives \(hs\le C(c+\|v_{O\setminus F_0}\|/\sqrt n)\) by leakage and the residual bound.
Thus the normalized cap is fixed independently of the free values.

In F0494 use \(F=F_0\cup T_*\) and denote its new group of sites by \(U_c\subset F^c\).
With \(I=U_c^c\), all free images on \(I\setminus F\) use only the old square on \(I\).
Removing them, the old exceptional columns and the rows of \(F\) and the erasures together costs at most
\[
 n\big[g\delta\dim H+(\delta_1+\delta)(\dim V+\dim H)+4\tau\dim H\big].
\]
This fits \(\zeta n/2\) before fixing the cap.
The fictitious type zero columns on \(T_*\) can be used in the plane images because the proof only requires annihilation of those images.
The missing rows lie in the removed output space.
The trace lower bound \(2\zeta\lambda n\) and the drift cost of at most \(9g\) times the noise trace therefore persist.
All covariance groups and capped centers use ordinary sites.
With fixed labels the new rectangle still uses disjoint unordered pairs independent of the old square.
The extra projections are frozen before coupling and the erasures are summed over without conditioning on their realization.
The bound \(2^{5n}e^n\) for labels and nets fits both exponents 12.
Common leakage, diagonal and high singular count failures are charged once.

For the augmented \(A\), the concatenated inverse and scaled kernel projection have squared output Hilbert–Schmidt norm \(\operatorname{rank}A=O(n)\) after applying \(A\).
If at least \(\theta n\) ordinary blocks exceeded \(n\) in Hilbert–Schmidt norm, the Gaussian test would give at least \(\theta n/8\) ordinary norms at least \(n/2\) with probability at least \(5\theta/32\).
The spread bound then forces squared output of order at least \(n^3\), a contradiction.
Scaling captures every nonzero ordinary kernel block and leaves restricted inverse norm at most \(n^{3/2}\).
No free block enters the count.

### Lifting the estimate

For an ordinary unobserved site, projection to \(V_0\) changes the input by a vector in \(K\).
Every outgoing noise term is unchanged and \(P_0\) removes its drift change.
Represent a nearest correction by columns \(d_{j,l}\in\mathbb C^p\) and set \(f_{j,l}=-Z(\omega)d_{j,l}\).
The first output is the projected lifted error even when these columns are unbounded.
The observed error lies within \(\|u(\omega)\|\operatorname{dist}(w|_J,U)\) of \(U\otimes L\).
The bounded left inverse of \(\pi_{V_0}Y\) after projection works at both types of recovered sites.
Taking all constant channel maps costs at most \(p\dim V\) images of a space of dimension at most \(\dim L\dim U\), proving (4) uniformly on the regular compact set.

### A single enlargement

The rectangle test now has scalar output, \(\lfloor n/8\rfloor\) exterior rows and at most \(g(a+2)m\) freely chosen complex coefficients.
The dimension condition precedes the count and is met by decreasing \(\theta\) for fixed \(a\).
The count \(m/(4a)\) dominates \(\theta n/(8a)\) eventually, and a block of norm \(1/2\) or larger has a component of modulus at least \(1/(2\sqrt g)\).
Undoing the scaling by \(\sqrt n\) yields a fixed positive row threshold on more than half the tested rows, hence the claimed \(c'n\) bound.
The exponent 10 pays for all labels, so this event precedes any choice of initial set.

At the first crossing the disjoint additions have size between \(m\) and \((a+1)m\).
Thus \(\sum l\ge m/a\), the full support fits \((a+2)m\), and later witnesses cannot decrease earlier site variances in the independent Gaussian sum.
Among \(\lceil m/a\rceil\) eligible sites each succeeds with probability at least \(9/32\).
With fewer than \(m/(4a)\) successes the successful fraction is below \(1/4\), so the probability of enough successes is at least \(1/32\) by expectation alone.
The exterior output then has expectation of squared norm at least \(c'n/32\), contradicting \(c(a+1)m\) for small \(c\).
Every earlier exterior contains the final one, which justifies this upper bound.
Strict violations can be tested on rational matrices by continuity for each finite width.

### Iteration and uniformity

For \(k=|E|>0\), \(l=\lceil k/a\rceil\) is admissible since \(k\le m\).
The left side in (5) for \([P,tQ_1]\) is \(\operatorname{rank} H_1\le n\).
At most \(l-1\) blocks exceed \(\sqrt{n/(cl)}\), and a single large \(t\) includes every nonzero kernel block on \(E\) among them.
On the remaining blocks \(PH_1=I-Q_1\) gives exact recovery with restricted norm at most \(\sqrt{kn/(cl)}\le n/\sqrt c\), also after tensoring.
Since \(T_*\subset S\), the exterior equation uses only ordinary rows.
Choosing the negative correction columns on \(T_*\) leaves the exterior residual minus the exterior principal pencil applied to \(x|_{F_1^c}\).
The approximation by \(V'_0\) and the principal norm bound give the claimed distance to \(W\).
Joint noise injectivity follows on each copy by excluding a common kernel line for \(q>1\), or by nonzero noise for \(q=1\).
Removing the finitely many exceptional base points gives a uniform left inverse on the compact lifted set.

The two disjoint retained parts cost a factor at most \(1+(g+1)p^2\cdot gp^2\) in dimension and \(C(1+n)^4\) in precision.
Both spans are independent of the sheet point.
Since \(l-1<k/a\), the iteration multiplies the dimension in (4) by at most \(C_0 n^{\log_a C_0}\).
The factor \(C_0\) is independent of \(a\), so one may take \(\log_a C_0\le\alpha\) before choosing \(\theta\).
The logarithm of the total error multiplier including (4) is \(O((\log n)^2)\).
This includes empty \(E\), exact equations and \(U=0\).
For the example the copywise triangle inequality gives the stated sum of errors.
If at least \(\eta n\) sites all fell strictly below the positive threshold obtained by dividing the required observation norm by \(\sqrt n\), those sites would violate (2).

Large diagonal indicators are independent across sites with total mean \(o(n)\), giving exponentially small tails at each fixed positive fraction.
Thus the required default seed fits for \(\delta<\theta/4\).
For each zero-diagonal part the probability of norm above \(n^2\) is at most \((n-1)/n^4\).
These and the other summable failures give the asserted eventual event under arbitrary cross-size couplings.

### Sources and scope

I compared [R0497](Yin_R_F0497_v1.md#finding) and [R0428](Yin_R_F0428_v1.md#finding) for the fixed maps, finite exclusions and joint noise margin.
I checked the changes to the two-type argument against [R0498](Yin_R_F0498_v1.md#finding), the rectangle against [R0432](Yin_R_F0432_v1.md#finding), and the input bounds and exterior method against [R0403](Yin_R_F0403_v1.md#finding) and [R0438](Yin_R_F0438_v1.md#finding).
I accept the recorded checks of [BCH24, arXiv v2, §§4.1–4.2](../literature/BCH24/Yin_U001.md#section-by-section-verification) for independent scalar tests and [Chi21, arXiv v1, §3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array) for real projections normalized when their limiting variance is positive.
The source checks in R0498 cover the inverse identities for rectangular matrices and the second moment estimate at threshold \(1/2\).
I found no outstanding source issue and did not re-audit external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scalar recovery](../../claims/Yin_C_F0495_v1.md#statement) | All assumptions, quantifiers, (1)–(2), prescribed initial sets and adaptive combinations. |
| [Finding](#finding) | [Free columns](../../claims/Yin_C_F0495_v1.md#omissions) | Complete argument beginning with the augmented two-type test and (3). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_F0495_v1.md#lift) | Projected equations, correction, common channel maps and (4). |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0495_v1.md#exterior) | Uniform supported tests, arbitrary fixed factor, Gaussian witnesses and (5). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0495_v1.md#iteration) | Inverse and kernel blocks, exterior equation, dimensions, precision and eventual event. |
| [Finding](#finding) | [Fixed equations](../../claims/Yin_C_F0493_v1.md#statement) | Copy and trace convention, identities, projections, weighted gain and compact left inverse. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Ordinary correction](../../claims/Yin_C_F0416_v1.md#statement) | Range (3) after reordering sites and channels only. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_F0490_v1.md#statement) | Comparison with the adaptive observation for one pencil only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application scope only. |
| [Finding](#finding) | [Moving exceptions](../../ledger/Yin_L_F0080_v14.md#target) | Motivation for common coordinates only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#pairs) | Joint noise lower bound for each copy, including size one. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0494_v1.md#statement) | Weighted hypothesis, observations and ordinary site inputs. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0494_v1.md#cap) | Normalization off the large ordinary sites and omitted columns. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Counts, exponents and dimensions in both uses of (2). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0494_v1.md#ranks) | Old images, deleted rows, drift and covariance after adding free variables. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0494_v1.md#cross) | Conditioning, coupling, erasures and cost of omission labels. |
| [Finding](#finding) | [Inverse selection](../../claims/Yin_C_F0494_v1.md#inverse) | Ordinary block count, second moment estimate and simultaneous kernel removal. |
| [Finding](#finding) | [Shared estimates](../../claims/Yin_C_F0399_v1.md#proof) | Leakage, high singular counts and enlargement by Gaussian witnesses. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_F0434_v1.md#inverse) | Restricted inverse mechanism applied to the stacked color matrix. |
