---
author: Yin
---

# Uniform families of logarithmic tails and a computable exceptional value

## Finding

At 2027-01-02T06:00 UTC an isolated agent for Yin independently checked the introduction, full statement and argument of [C3032 v1](../../claims/Yin_C_A3032_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematical inputs without development discussions, assessments or prior review findings.
The four conditions are equivalent, and the construction establishes the full limit in (2), the moment and weight conclusions and the individual computable bound.
I found no mathematical gap or missing source at the inspected scope.
I checked the uses of the supplied upstream results, taking those results as inputs.
This review does not certify their full proof chains or decide the [A0006 v2 lower-bound questions](../../tasks/Yin_T_A0006_v2.md#contract).

### The omitted atom and the effective approximation

For a matrix of size \(k\), the measure of \(|B|\) has mass \(k\), and the measure of \(B^*B\) is its image under \(t\mapsto t^2\).
The zero atom contributes zero on both sides of the comparison, including for \(B=0\).
At \(t=2^{-m}\) the test is exact, and below it the error on positive \(t\) is between \(|\log t|-m\log 2\) and \(|\log t|\).
The lower bound dominates \(|\log t|/2\) below \(2^{-2m}\), which gives both inequalities in (4) with the indicated open endpoints.
The positive log part has finite integral by boundedness and finite mass, so a finite value implies \(M_1<\infty\) and \(R_B(m)\to0\).

One can take \(D\) to be the larger of one and the square of the sum of absolute values of all formal coefficients, since each matrix unit times a group element has norm one.
The linear and logarithmic pieces have absolute slopes bounded respectively by \(m(\log 2)2^{2m}\) and \(2^{2m}/2\).
The Bernstein estimate follows by multiplying the Lipschitz bound by the maximal rescaled binomial standard deviation \(D/(2\sqrt N)\).
The weights sum to one, so rounding adds at most the largest sample error, and the trace costs a factor \(k\).
Word equality computes all rational polynomial traces by the identity coefficients on the diagonal.
This verifies the adaptation of [C1233 before (7)](../../claims/Yin_C_A1233_v1.md#encoding-a-computably-enumerable-set) even with an unknown kernel.
Given a computable finite value, one can test \(Q_B(m)-\mathcal P(B)<\varepsilon/2\) in parallel over \(m\) by refining rational enclosures.
Some test succeeds, and (4) then gives \(R_B(l)<\varepsilon\) for every \(l\ge 2m\).

### Uniform coverage

[C3028 (1)](../../claims/Yin_C_A3028_v1.md#values-and-simultaneous-choices) applies to the whole covering sequence with one group, both generators, the linear representation restriction and a word algorithm.
For each pencil \(Z\), the lower bound \(|Z|\ge\|Z^{-1}\|^{-1}I\) gives \(M_p(Z)<\infty\) for every \(p>0\).
For any one finite \(M_p\) with \(p>1\), the estimate in C3032 yields \(nR_B(2^n)\le nM_p/(2^n\log 2)^{p-1}\to0\).
The common test thus needs no uniform exponent, constant or starting index.

Conversely, an enumeration of formal matrices of every size and guesses \(j,N\) includes a correct triple for each covered value.
For such a triple the approximation and tail errors add to at most \(2^{-r-1}\), giving \(|v_{r+1}-v_r|\le 3\cdot 2^{-r-2}<2^{-r}\).
Induction leaves all these terms unchanged.
For every other triple the rational projections still give total approximants with remaining variation at most \(2^{1-r}\), even if the logarithm is minus infinity.
The resulting uniform sequence covers \(S\) without an effective selection from it.
An empty list can cover only the empty set, for which a constant sequence suffices.

### Every sufficiently large index

The \(r+1\) candidate intervals occupy a span of \((6r+1)d_r\le d_{r-1}\), and adjacent intervals have gap \(5d_r\).
Their \(2d_r\)-neighborhoods are disjoint, so the first \(r\) rational approximations cannot exclude them all.
All comparisons are rational and all maxima finite and effective for the given total table.
The lengths shrink effectively, giving one computable point uniformly from the prescribed data.
For each fixed pair \((B,j)\), every stage after its inclusion separates that point from \(Q_B(m_{j,r})\) by at least \(7d_r/4\).
If the point equals \(\mathcal P(B)\), (4) fixes the sign and bounds this separation by the tail.
Throughout \(N_{r-1}<n\le N_r\), the inequality \(H_j(n)\le m_{j,r}\) gives
\[
 nR_B(H_j(n))\ge N_{r-1}d_r=d_0\,2^{5r^2-16r+8}.
\]
This tends to infinity over successive whole blocks even for nonmonotone rows.
The starting stage may depend on the pair.

Adding the exponential row excludes every \(p>1\) by the preceding moment estimate.
For each added row \(h_j\), monotonicity gives \(w_j(|\log t|)\ge n\) on \(0<t<2^{-h_j(n)}\), so the weighted integral dominates \(nR_B(h_j(n))\) without an algorithm for the weight itself.
The lists and rows are fixed before the choice of the point, so the individual decay algorithm derived above poses no contradiction.
One may first include the finitely presented group of [C3020](../../claims/Yin_C_A3020_v1.md#values-and-groups) with its word algorithm.
Running minima of rational upper approximations to the resulting computable point give upper semicomputability, hence an injective scalar square on that group.
Separately, the constant sequence in C3028 gives a boundedly invertible realization on a group chosen for the point.

### Source scope

The comparison with [C447](../../claims/Yin_C_A0447_v1.md#how-much-positive-spectrum-must-accumulate-at-zero) correctly concerns recovery of nullity from positive spectral counts.
[C1233 (1)](../../claims/Yin_C_A1233_v1.md#statement) gives a limsup for scaled spectral mass, whereas (2) concerns an integrated tail.
I checked [LU23, arXiv v4, Theorem 7.1 and proof, pp. 24–25](../../literature/pdf/LU23--arxiv-v4.pdf#page=24) for the stated comparison.
For a finite free \(G\)-CW-complex over a finitely generated group \(G\), vanishing \(L^2\)-Betti numbers and positive Novikov–Shubin invariants give \(L^2\)-torsion computable relative to the word problem.
The displayed Laplacian logarithm approximation has error at most \(C/(2K^\alpha)\) with positive rational constants fixed for the input.
These comparisons supply no premise of the diagonal construction, and I did not audit the original proof of Theorem 7.1.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3032 v1 statement](../../claims/Yin_C_A3032_v1.md#statement) | All four conditions, quantifiers in (1)–(3), realizations, moments and individual bound. |
| [Finding](#finding) | [C3032 v1 argument](../../claims/Yin_C_A3032_v1.md#argument) | Entire proof including (4), uniform computation, totalization, all blocks of the diagonal construction and source comparisons. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and scope of the lower-bound questions only. |
| [Finding](#finding) | [C3028 v1](../../claims/Yin_C_A3028_v1.md#values-and-simultaneous-choices) | Simultaneous sparse invertible realization and constant sequence specialization. |
| [Finding](#finding) | [C3020 v1](../../claims/Yin_C_A3020_v1.md#values-and-groups) | Fixed finitely presented group with word algorithm and injective scalar squares. |
| [Finding](#finding) | [C1233 v1](../../claims/Yin_C_A1233_v1.md#encoding-a-computably-enumerable-set) | Polynomial trace computation before (7) and its adaptation. |
| [Finding](#finding) | [C1233 v1 statement](../../claims/Yin_C_A1233_v1.md#statement) | Spectral mass comparison in (1). |
| [Finding](#finding) | [C447 v1](../../claims/Yin_C_A0447_v1.md#how-much-positive-spectrum-must-accumulate-at-zero) | Individual nullity estimate for comparison. |
