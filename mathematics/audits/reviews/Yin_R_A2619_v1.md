---
author: Yin
---
# Primitive coefficients at large circle maxima

## Finding

At 2026-12-31T00:25 UTC an isolated agent for Yin independently checked the full statement and argument of C2637 v1 and found no gap.
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below and the applicable rules without prior findings or development discussions.

For the leading coefficient in the variable \(t/L\), the recurrence gives the numerator factor \(2^{2h-1}(nL/h)^{2h}\).
Since \(2nL/h\ge1\), \(nL\le h\) and \(T_h(1+2/h^2)<4\), division by the leading coefficient of \(P_j\) leaves magnitude at least \(1/(8h^2)>2^{-8h}\).
Converting back to \(t\) costs \(L^{1-p}\) in degree \(p-1\).
In \(M\), the two free letters of the specified step force their indices, the vanishing \(v\)-exponent forces the two intervening matrix indices to agree, and the \(w\)-coefficient contributes the minus sign in \(E_{rt}\).
To attain \(2p\) free letters and \(p\) nontrivial intervening \(H\)-syllables, all \(p\) factors must survive with their original boundaries.
The distinct second indices at each join ensure this for the designated words.
Thus the bottom block gives exactly the stated path coefficients, including zero coefficients.
Summing from the last step back contracts each step to \(-K d_\alpha=-K\) by row orthogonality at a padded index.
The nonzero signed sum proves the divisibility and (2) even when individual paths vanish.

The support bound counts powers acting on one input and allows both output blocks.
Using \(p=2h-1\) and \(K/\sqrt L\le 1/18\) gives the stated \(72h\,18^{-h}\) bound before Fourier evaluation.
Cauchy–Schwarz costs at most \(\sqrt{4h+1}\) on each orbit, and \(P_j\le1+n^2L^2\) on the spectrum gives \(u_j\ge a_j\ge1/(4h)\).
This verifies the first loss uniformly in the angle.

At \(x=j/n,\ y=1/n\), the identity \(P_j(M)^{-1}=yW_{x,y}\) keeps the normalization in the compressed Gram comparison.
The mean and maximum of the continuous symbols give \(r_j\le3\sqrt{\max F/b}\le4R\).
For \(R\ge32\), the condition \(\Re m\le b\) selects the negative real part.
The bounds on \(\delta,\epsilon\) follow from \(x|m|\le4\) and \(y|m|^2\le b\), and C2629 excludes \(\delta\ge4\).
The one-family compression and at least half the normalized mass from padding give the displayed lower bound for \(F\).
On \([\delta-\epsilon,\delta]\) that bound is at least \(1/(36K\epsilon)\) and the circle density is at least \(1/(2\pi\sqrt\delta)\).
Consequently \(R\sqrt\delta\le48\pi\), giving the claimed angle range.
At the peak \(t=\delta\) of the kernel we get \(F\ge |m|^2/(6b)\), at least one ninth of the maximum.
The two Gram constants then give length at least \(u_j/9\).
Rounding down stays in range and loses at most \(12\pi u_j/8192<u_j/200\) before either deletion.

For one output and orbit the second deletion removes at most \(q_j(q_j-1)\) entries per dyadic interval.
For a nonempty deleted list set \(T=E/q_j\).
The absolute sum above \(T\) is at most \(E^2/T\), while the interval containing \(T\) and all lower intervals cost at most \(q_j^2(T+2T)\).
The empty list costs zero, including when \(q_j=1\).
Squaring and adding over orthogonal output and orbit coordinates gives the loss \(4q_j a_j\le u_j/32\) at every angle, even though the retained classes vary with the angle.
The three losses leave more than \(u_j/16\) at the rounded point, and the two deletion bounds give the upper estimate at every point.
Thus separate grid maxima work with the original ratios \(r_j\).
The omitted indices cost at most \(128\cdot24\), and summing the pointwise bounds with weights \(a_j\) proves both comparisons, including an empty restricted sum.

The direct sources cover the construction, compression and weighted test used here.
I found no missing substantive source for the new steps.
I checked the cited inputs at their uses and took C2629's injective reduction and example against squared maxima at their stated scopes, without reviewing their upstream proofs.
The equivalence preserves the individual test for injective inputs on arbitrary discrete groups and the passage to all matrices in the torsion-free class with the complexity quantifiers of C2629.
It supplies neither a bound on the restricted sum nor a completion review of A0006 v2.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2637 statement](../../claims/Yin_C_A2637_v1.md#statement) | All input, index, angle and class quantifiers, both weighted comparisons and their consequences. |
| [Finding](#finding) | [C2637 argument](../../claims/Yin_C_A2637_v1.md#argument) | Entire proof, including content, localization, grid choice, deletions and summation. |
| [Finding](#finding) | [C2601 construction](../../claims/Yin_C_A2601_v1.md#statement) | Order of factors, sign matrix and free generators with the input of C2629. |
| [Finding](#finding) | [C2628 complex shifts](../../claims/Yin_C_A2628_v2.md#complex-shifts-and-arbitrary-spectral-weights) | One incoming family in (7) and the scalar constraint (8). |
| [Finding](#finding) | [C2629 statement](../../claims/Yin_C_A2629_v1.md#statement) | Padding, original maximum, (2), group and complexity scope and the limitation (3). |
| [Finding](#finding) | [C2629 orbit compression](../../claims/Yin_C_A2629_v1.md#one-orbit-in-the-receiving-space) | Trace, signs, symbol, bounds (4)–(7) and exclusion of large negative real shifts. |
| [Finding](#finding) | [C2629 columns](../../claims/Yin_C_A2629_v1.md#integral-columns-for-the-scalar-kernels) | Polynomial coefficients, rounding, stack (9), Gram and frequency estimates. |
| [Finding](#finding) | [C2629 summation](../../claims/Yin_C_A2629_v1.md#summing-the-intervals) | Weighted comparison and applicability of the reduction. |
| [Finding](#finding) | [C2629 example](../../claims/Yin_C_A2629_v1.md#why-the-squares-of-the-maxima-do-not-suffice) | Scope of the warning about squared maxima for one fixed input. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the two lower-bound questions only. |
