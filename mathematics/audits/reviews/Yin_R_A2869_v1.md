---
author: Yin
---

# Single-column norm ratios and the omitted-zero logarithm

## Finding

At 2027-01-01T05:37 UTC an isolated agent for Yin independently checked the full statement and argument of C2880 v1 and found them supported.
The reviewer had no part in proof development and received the fixed mathematics and the scoped inputs below without prior review findings, drafts or development discussion.
This review takes C2870 v2 as given and checks its use here.

### Simultaneous approximation

Conjugating an ordinary rotation by the shift on the last slot gives exactly the two off-diagonal entries in the proof, with \(g\) in the lower left.
All factors are the identity at zero, so the first derivative on each main column receives precisely its assigned coefficients even when other columns use the same last slot.
For fixed \(l\) the supports lie in a finite set of products of the chosen labels.
Thus \(y/\delta\to f_i\) for the main columns and \(y\to e_b\) for the last columns, also after applying the fixed linear map \(T_{1,s}\) to both sides of each limit.
All the limiting images are nonzero by the second output block or by injectivity, which passes to the extension over right cosets.

The mixing acts on the last copies only, identically on all \(k\) coordinates.
On both sides of the convolution it replaces a last component by \(h\) disjoint copies scaled in magnitude by \(h^{-1/2}\).
This preserves its squared Hilbert norm and multiplies its sum of \(p\)-th powers by \(h^{1-p/2}\).
For fixed small \(\delta>0\) the last component therefore determines the limiting ratio as \(h\) grows.
At fixed \(l\) there are only finitely many original columns in the repeated block, so the subsequent limit as \(\delta\) decreases is simultaneous.
One can first choose \(\delta\) for those limiting ratios and energies and then \(h\) for the actual ratios.

The plane rotations in [C2870 v2](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) use only ordinary matrices in dimension at least five.
At each finite stage their approximation leaves the list of shifts fixed, hence all supports remain in a common finite set for that stage.
Continuity there suffices for the logarithms even for \(p<1\).
Each type has \(hl\) main columns and the \(hk\) exceptional columns have logarithms approaching fixed finite values indexed by \(b\).
Their fraction \(1/(ld_0+1)\) tends to zero.
No uniform lower bound over varying starting words is needed.

### The two extrema and the kernel

For \(p\le1\) subadditivity of the \(p\)-th power and the single-site tests give the same maximum column norm.
For \(1<p<2\) each translated matrix unit is a contraction, giving the asserted finite bound.
Summing powers over right cosets and copies preserves the supremum, and the extra block adds \(s^p\) to the \(p\)-th power of every ratio.
These observations use the extensions \(G*\mathbb F_2\) or \(G\) allowed in C2870 v2.
In the free product, cyclic reduction excludes any new torsion when \(G\) is torsion-free.

For \(s>0\) the increasing concave test \(x\mapsto\log(1+x/s^2)\) vanishes at zero.
Equations (1)–(2) of C2870 v2 give the infimum of its column sum divided by \(d\) as its summed trace, since the error tends to zero at fixed \(s\).
Dividing by \(2k\) and adding \(\log s\) gives exactly (7).
For \(s=0\) and injective \(T\), equation (4) there gives the same normalization since each energy is the square of the column norm.
Taking identical \(f_i=f\) in (3) realizes the difference of the two test values in the limit for every fixed pair \(f,Q_0\).
The equal type counts and vanishing exceptional contribution justify the average.
Taking the two extrema afterwards proves (1), even when the energy logarithms have arbitrarily negative means.

At zero the negative half logarithm for \(s=2^{-j}\) equals \(j\log 2\).
Off zero it increases to \(-\log x\) and is bounded below by \(-\tfrac12\log(1+\|T\|^2)\).
This proves (2) by shifted monotone convergence.
Before removing the kernel, division by \(j\log 2\) bounds the integrand above by one and below by a fixed constant, with limit the kernel indicator.
The trace has mass \(k\), giving the stated limit \(\nu/k\), including \(T=0\).

### Source and scope

The one-column minors in [C2874 v1 (1)](../../claims/Yin_C_A2874_v1.md#price-of-a-copied-index) are the coefficients themselves.
For rational coefficients, [Theorem A.1(2), p. 6](../../literature/pdf/Ope26k.pdf#page=6) combines the scalar values \(u\log|q_x|\) at unit separation with width \(1+u/2\), with zero entries contributing zero to the exponential sum.
Division by \(u\) gives \(\log\|q\|_p\), and \(1/p-1/2=1/u\) gives the Rényi factor after centering.
The cited rules support the interpretation.
The real formula is explicit and the proof uses neither the external theorem's proof nor the other estimates of C2874.

At \(u=2\) the entropy difference is twice the difference in (6), and for nonzero integral \(T\) the largest absolute column sum lies between one and the total coefficient sum.
A bound \(B\) on the corrected expression in (2) gives \(\mathcal P(T)\ge-kB\), and the reverse transfer divides the loss bound by \(k\).
This equivalence supplies no such bound and leaves both questions of A0006 v2 open within this review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2880 v1 statement](../../claims/Yin_C_A2880_v1.md#statement) | All scales, allowed regularizations and groups, simultaneous limits, kernel coefficient and entropy consequences. |
| [Finding](#finding) | [C2880 v1 argument](../../claims/Yin_C_A2880_v1.md#argument) | Complete construction, order of limits, two extrema, spectral integrals and cited interfaces. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Word and extension choices, equations (1), (2) and (4) as inputs to (7). |
| [Finding](#finding) | [C2870 v2 argument](../../claims/Yin_C_A2870_v2.md#argument) | Applicability of ordinary plane rotations and the energy infima only. |
| [Finding](#finding) | [C2874 v1 statement](../../claims/Yin_C_A2874_v1.md#statement) | Single-column interpretation of (1). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and equivalence of lower bounds only. |
