---
author: Yin
---

# Conditioning spectral subspaces and the sharp rank estimate

## Finding

At 2026-12-20T16:31 UTC an independent agent for Yin reviewed the entire [initial submission of C984](../../claims/Yin_C_A0984_v1.md#decision-initial) dated 2026-12-20T16:28 UTC.
The reviewer had no part in proof development and received the statement, argument, specified dependencies, review requirements and [Task scope](../../tasks/Yin_T_A0009_v1.md#contract) in isolation.
The reviewer checked the arguments and source inputs, formed initial findings, then compared the relevant findings for the dependencies.
No proposer discussion or prior review of C984 was supplied.

**The full argument supports the stated conclusions.**
This finding concerns the conditional spectral construction and its classical tests.
It leaves completion of A0009 outside its scope.

### Lattice and spectral cuts

By [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), orthogonal remainders of finitely many columns give range projections and rectangular relative inverses over the star-regular ring.
For a source matrix \(A\), put \(X=f(A)\) and \(H=f(A^\dagger)\).
The identity \(XHX=X\) gives \(\operatorname{im}(XH)=\operatorname{im}X\), so applying this to a row of generators transports joins.
The transported meet lies in the actual meet and has its dimension by modularity and rank preservation.
Normality makes increasing finite joins converge in rank in the source and identifies their transported supremum by equality of traces.
The same reasoning applies to decreasing meets.
This checks [C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice) without transporting orthogonal complements.
The kernel of a difference of projections splits into their common range and common kernel, giving the [rank formula](../../claims/Yin_C_A0932_v1.md#the-spectral-distribution) used in (6) and (8).

For each level the intersection dimension is supermodular and its increase along an inclusion is bounded by the dimension increment.
Up to \(K\), comparison through the meet therefore costs at most \(K\operatorname{rk}(U-W)\).
Beyond \(K\) both nonnegative integrands lie below \(\dim P_s\), so a single integrable tail suffices in (6).
This proves continuity on monotone nets without interchanging an integral with a net limit.
The tail joins in [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) have loss at most the summable tail of the trial losses.
Their meet attains the supremum also for the restricted problem.
The two optimality inequalities for \(s<t\) force \((t-s)\dim(V-(V\wedge U))\le0\) for optimizers \(U,V\) at \(s,t\).
This gives nesting and disjoint open intervals between unequal extreme traces, hence only countably many ties.

The limit from below at \(t>0\) dominates every optimizer there and remains optimal by continuity and the dimension bound \(n\).
This verifies the closed cut even at an atom.
The difference bounds integrate on every finite interval and (7) bounds the remaining value by the integrable tail.
At zero the identity attains \({\rm t}(Y)\), so the decreasing dimensions are integrable and tend to zero.
Faithfulness rules out a nonzero projection at infinity.
The spectral resolution assigns the complement of \(\bigvee_{t>0} W_t\) to zero and gives both trace identities in (2).
Only the cuts need belong to the ring.

Below \(W\) the initial value is \(m_Y(W)\).
For a constrained optimizer \(U\), comparison with \(U\wedge W_s\) makes \(U\vee W_s\) globally optimal by supermodularity.
Thus \(U\le W_s\) and its dimension is bounded by \(\dim(W\wedge W_s)\).
Integrating gives (3), since the compression of \(W_s\) to \(W\) dominates the meet and the truncated spectral integrals converge in trace norm.
For \(W_t\) the two outer quantities both equal \(a_B(t)+t\dim W_t\).

### Classical cases and refinement

A projection gives exactly the event objective of C932, with zero optimal value above one.
For scalar events \(W\), integration gives \(\int_W Y\), so the whole equality set at the threshold belongs to the largest maximizing event.
For the ordinary tracial inclusion, rank preservation gives trace agreement on projections.
The [pairing in C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) applies at matrix size \(n\) since scaling both traces by \(n\) preserves the pairing.
For \(R=W-(W\wedge P_s)\) the compression loss is \({\rm t}(RP_sR)\), zero precisely when \(P_sR=0\).
This is equivalent to commutation of \(W,P_s\).
Vanishing of the integrated loss gives commutation with \(Y\) by integrating its bounded resolution.

The positive-part comparison also bounds \(D_B(Y)\) by \(\|C\|I\).
Twice the integral of each positive-part trace is its second moment, so equality forces agreement of the continuous traces at every level.
Away from atoms of \(C\), equality in the linear maximization forces the whole positive support and excludes the whole negative support of \(C-tI\).
Thus the cuts of \(D_B(Y)\) agree almost everywhere with those of \(C\) and commute with \(Y\), giving both conclusions upon integration.
Conversely commutation lets the cuts of \(C\) attain both bounds.

Enlarging the trial set and applying (7) gives the first line of (4).
In (3) for \(B_1\) the middle integral equals the objective before the penalty for conditioning \(D_1\) by inclusion, since changing the cuts at atoms has no integral cost.
Restriction to \(B_0\) and (7) give the second line.
In the three-dimensional example the least eligible coordinate spaces containing the line have dimensions \(2/3\) and \(1\), respectively.
They gain \(1/3\) before the penalty, giving thresholds \(1/2\) and \(1/3\).
Averaging the last two entries after the first conditioning gives \(1/4\) on each, hence a positive-part trace of \(1/18\) at \(t=1/3\) against zero directly.

### Two flags

Modularity bounds the sum of the two subtracted dimensions by the first plus the last in the mixed difference.
Telescoping gives the stated joint tails with total mass \(n\), including mass on either axis and at \(K\).
The integral of the disagreement of the two threshold indicators is \(|x-y|\), and integrating their product over independent levels gives \(xy\).
Together with the marginal second moments these identities give (8) by Cauchy–Schwarz with factor \(n\).
No common diagonalization of the flags enters.
The diagonal meet dimension decreases, and each coordinate contributes at most \(nK\) times the mesh to the gap between rectangular sums.
This justifies both limits on a finite square.

Integration of (4) makes the smaller second moment finite.
By (8) the joint integrals over squares increase to at most half the sum of these moments.
The lower bound from (3) integrates to \({\rm t}(D_0^2)\), since a spectral value \(x\) of \(D_0\) contributes \(x\) for a set of levels of length \(x\).
Separate monotone limits therefore give (5) with no subtraction of infinities.
The two equally weighted classes give absolute deviation \(c\) on each class and second moment gain \(c^2\), proving sharpness.

### Source scope

The named inputs cover the substantive steps used here.
I checked the relative inverse conventions against the [JZ19 inspection of Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and compared the corresponding parts of [R791](Yin_R_A0791_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R890](Yin_R_A0890_v1.md#finding) and [R793](Yin_R_A0793_v1.md#finding).
The [GB17 attribution](../literature/GB17/readme.md#yin) concerns the convex order characterization in C932.
C984 uses the positive-part integrals directly.
I found no missing substantive source input and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0984_v1.md#statement) | All hypotheses and conclusions, including integrability, the largest closed cuts, equality criterion, strict example and sharp estimate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0984_v1.md#argument) | Entire proof through (8), both limit passages and sharpness. |
| [Finding](#finding) | [C932](../../claims/Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | Transport of the image lattice, event case, spectral argument and difference rank. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Attainment, order, ties and restricted optimizers, with [rank limits](../../claims/Yin_C_A0417_v1.md#operations-and-limits). |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace pairing and expectation on the full matrix inclusion. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular summands and rectangular relative inverses for C932. |
