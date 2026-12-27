---
author: Yin
---

# Returns through prescribed pairs in the original Bernoulli arrays

## Finding

At 2026-12-27T20:21 UTC an isolated agent outside proof development reviewed the complete mathematics of [F0819 v1 as submitted](../../claims/Yin_C_F0819_v1.md#decision-four-switches-candidate), dated 2026-12-27T20:17 UTC.
The initial review used the fixed candidate, the indicated supporting passages and definitions, and the applicable rules.
The reviewer received no development discussion, author defense or prior findings.

**Verdict.** The argument establishes the stated almost sure return estimate, the recurrent obstructions, the long denominator application and the necessary replacement count.
I found no gap in these arguments.
The almost sure assertion concerns the sampled configuration at each size for each fixed sequence of event, label and score rules.
It gives neither a conclusion conditional on a rare event nor a simultaneous guarantee for all possible rules.
The comparison in F0777 uses an alternative member together with prescribed responses.
The return estimate alone supplies no such response or derivative bound and does not settle Axis B.

### Counting failures and excluding smaller changes

For a fixed label and intermediate word \(y\), the map \(S\mapsto(y^S,S)\) lists exactly the candidate incidences with \(x^S=y\) when restricted to members of that label in the event.
A rank beyond \(L_n\) in decreasing score supplies \(L_n\) different predecessors, even with ties.
Each predecessor determines a unique \(T\ne S\).
Summing failures over words and labels, then dividing by \(2^m\delta_n\binom mj\), bounds the probability of observing a member with too many failures conditional on the record alone.
For fixed \(j\), the good size records give \(\binom mj\gtrsim n^j\) eventually.
The union bound on the tails of (1) excludes infinitely many failures on these records under every coupling.
The remaining records occur only finitely often almost surely by hypothesis.

Two distinct intersecting pairs give words at distance two, including when one pair is \(S\).
With the exclusion in force the alternatives are therefore disjoint, and each forbidden row removes at most one.
Even \(2L_n\) in the displayed specialization costs only \(O(1/(n\log^3 n))\) per size, leaving at least \(L_n\) after any \(o(L_n)\) deletions.
For sharpness, parity excludes odd distances and distinct column labels exclude distance two within one joint value.
At most \(2^{r+1}\le4n\) values partition the preliminary event.
One can select a maximizing value measurably for each record and use a constant return label and score inside the chosen event.
Under independence over sizes, the probability of avoiding all selected events from \(N\) to \(M\) is at most \(\exp(-\sum_{n=N}^M\Pr(F_n))\), tending to zero for the stated lower bounds.

### The original letters and the common kernel

The empty cut bound also handles a short greedy maximal matching, since two unmatched sets have no edge between them.
Its logarithm is at most \(n\log 2-(7/512+o(1))n\log n\).
Selection by sums preserves the independent fair orientations, even after revealing all unselected assignments.
A switch gives opposite increments in \(W_9,W_{10}\) of modulus \(1/\sqrt{np(1-p)}\).
Only their sum enters \(Q\), and neither occurs in \(C\).
The numerator changes by \((e_1-e_2)e_1^{\mathsf T}\otimes H\).
In \(D-CQ^\dagger B\) the minus sign cancels the one in \(-J_1H\), proving (2) also at singular sizes.
Each changed symmetric pair has rank two before left multiplication, which gives only an upper bound afterward.

I checked the use of (20) in F0804.
For \(q'=2p(1-p)\) the expected common isolation count is asymptotic to \(n^{1/8}\) and its relative variance is \(O(n^{-1/8}+q')\).
The expected number of incident first successes there is \(O(n^{1/8}np^2)=o(1)\).
For the parity argument, at support size \(s\le n^{1/4}\) the exterior expansion has error \(O(ns^2(q')^2+s^2q')=o(1)\) in the exponent.
The conditional incidence bound with \(t^2=n/(s\log^2 n)\) then gives the majorant \((C n^{-3/8}\log n/\sqrt{s})^s\), whose sum over these sizes tends to zero.
Above that range \(0.77>3/4\) beats the first support count, and the fixed exterior parity loss beats the entropy for small \(\eta\).
For \(s>\eta n\), exposing last the edges between a subset of \(\lfloor s/2\rfloor\) support sites and its complement leaves at least \(2n\) independent parity tests across the four graphs.
A nonzero minor modulo two transfers after scaling the differences.
The triangular identity blocks and the equations for \(A\) identify the right kernel with the embedded \(\ker\Gamma\).
Thus the event in (20) is measurable from the first eight letters and has probability tending to one.
Intersecting with the matching event before the conditional label choice gives the claimed \(1/(8n)\) lower bound for large sizes.

### Entire rows and moving positions

For large \(n\), the common linear embedding of the padded strings has an image of size \(2^b\) closed under addition.
The first sum stays in that image and the second has at most \(2^r\) values.
Equal sums for two changed rows force equal nonzero differences \(d\) and then \((\alpha_i-\alpha_j)d=0\), impossible.
This gives (3) for arbitrary laws.
In the uniform product the disjoint balls each have \(1+n(2^b-1)\) elements.

The union bound for the full strings is at most \((2n)^{b+1}e^{-M2^{-b}}\le1/(2n)\).
The index argument uses only \(b'\le r\), which holds eventually since \(M=o(n)\).
It costs at most \(2M\) for the first sum and another \(2n\) for the second.
Identical indices guarantee agreement on intersections of occupied positions, allowing compatible changes elsewhere.
The lower bounds for fixed and moving positions dominate constant multiples of \(1/(n\log n)\) and \(1/(n\log n\log\log n)\), respectively, for large \(n\).
Both series diverge on the odd sizes.

### Scope of the rectangle test

The nonconstant numerator in F0804 requires a selected letter.
For each raw variable \(b_{il}+\eta_n Z_{il}\), conditional centering gives \(1=\mathbb E b_{il}^2+\eta_n^2s_{il}\).
Uniform weights are admissible in (22) since \(|J_*|\gtrsim n\) and \(\kappa'+4a>0\).
Averaging on any good row gives \(\eta_n^2\le1/c\).
For every unchanged position, the raw gap \(1/\sqrt{p(1-p)}\) exceeds the allowed conditional diameter for each fixed \(\delta>0\) eventually.
The offset record then determines the raw value, so conditional centering and \(\eta_n>0\) force \(Z_{il}=0\).
Each good row needs at least \(c|J_*|/(C^2 n^{1-\delta})\) replacements.
There are order \(n\) good rows, and disjointness of the rectangle sides prevents double counting unordered pairs.
This obstruction concerns the fixed positive exponent \(a=(\delta-\kappa')/10\) used in (19).

### Source scope

All substantive estimates used here are supported by the local arguments and the fixed passages below.
At full length \(2^r\) the binary construction uses the parity checks of an extended Hamming code, and the uniform upper bound is the radius-one Hamming bound.
The candidate proves the needed versions directly.
No checked bibliographic attribution for these two standard coding results was supplied in the isolated inputs.
For source completeness the responsible agent should verify suitable references for those identifications or retain the attribution follow-up.
No external coding theorem is needed for the mathematical verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered returns](../../claims/Yin_C_F0819_v1.md#statement) | All quantifiers, almost sure scope, disjoint choices and exclusions. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_F0819_v1.md#argument) | Complete incidence count, ties, summability and eventual size condition. |
| [Finding](#finding) | [Sharp radius](../../claims/Yin_C_F0819_v1.md#sharp) | Three-change exclusion, mass and recurrence. |
| [Finding](#finding) | [Actual switches](../../claims/Yin_C_F0819_v1.md#centers) | Matching, conditional law, fixed denominator, output and kernel coexistence. |
| [Finding](#finding) | [Whole rows](../../claims/Yin_C_F0819_v1.md#obstruction) | Fixed strings, uniform upper bound, moving positions and divergence. |
| [Finding](#finding) | [Necessary replacements](../../claims/Yin_C_F0819_v1.md#minimum) | Raw gap, weighted assumptions, count and limit of the method. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular evaluations only. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0777_v1.md#derivative) | Use of a second member in the exchange argument only. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0801_v1.md#statement) | Zero diagonal and centered Bernoulli strict upper entries. |
| [Finding](#finding) | [Original law](../../claims/Yin_C_F0804_v1.md#statement) | Common parameter, independent letters and nonconstant numerator. |
| [Finding](#finding) | [Long chain](../../claims/Yin_C_F0804_v1.md#one-rank) | Blocks and coefficients for the specified choices of X and Z. |
| [Finding](#finding) | [Kernel event](../../claims/Yin_C_F0804_v1.md#parity) | Event (20), probability tending to one and kernel dimension. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0817_v1.md#statement) | Output definition, selection, raw second moments and (1). |
| [Finding](#finding) | [Weighted test](../../claims/Yin_C_F0818_v1.md#design) | Retained hypotheses, uniform weights and exceptions in (22). |
| [Finding](#finding) | [Table size](../../claims/Yin_C_F0817_v1.md#tables) | Use of the fixed positive power in (19) only. |
