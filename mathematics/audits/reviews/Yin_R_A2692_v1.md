---
author: Yin
---

# Uniform small-value estimates for moving characters

## Finding

At 2026-12-31T08:39 UTC an isolated agent who had taken no part in developing the proof independently checked the full statement and argument of C2708 v1.
The initial inputs were its mathematical text, the polynomial-tests passage of C2621 v1, the A0006 v2 contract and the applicable rules.
The reviewer saw no earlier findings, development discussion or author defenses.
The proof establishes (1) with existential constants uniform in the group, the embedding of \(L\), the distinct elements and the normalized complex vectors for fixed \(m,\Phi\).
The no-flat-point hypothesis concerns all the stated exponential polynomial vectors on the covering space, including polynomial factors and real frequencies.

**Derivatives and limits.**
Failure of (2) permits the simultaneous choices \(J=C_1=n\), \(b=1/n\).
After grouping by bounded distance, the interpolation polynomial isolating a unit coefficient has total degree at most \(m-1\).
All of its monomials use the indicated rectangular array, and its coefficient sum in absolute value is \(O(\delta^{1-m})\) along the subsequence.
Thus \(M\gtrsim\delta^{m-1}\), including for a singleton group.
The monic coordinate recurrences padded to order \(m\) have bounded converging coefficients after extraction.
They reduce any fixed mixed derivative to that array by decreasing total order.
The normalized arrays have a convergent subsequence with a norm-one entry in group zero.

For each coordinate the limiting derivative matrix has rows \(0\le h<m\) and columns indexed by the functions \(y^p e^{i\mu y}\) for the distinct limiting roots and \(0\le p<r_\mu\).
Its entries are zero for \(h<p\) and \(h!(i\mu)^{h-p}/(h-p)!\) otherwise.
A null vector gives a solution with zero initial derivatives, hence zero Taylor series by the recurrence.
The functions are entire and independent since the factors for the other roots act invertibly on each remaining polynomial space.
The matrix is therefore invertible even after root collisions, using the resulting multiplicities.
The tensor product realizes the limiting arrays, and the same recurrences identify every higher derivative.
This only uses convergence of jets of fixed orders.

At any fixed order \(k\), division and demodulation leave a bound \(O_k(n^{-1}\delta^{n-m+1}(1+R)^{k-n})\), tending to zero.
The product (3) uses only finitely many more orders for this \(k\) and tends coefficientwise to the identity on the unmodulated group.
Conjugating the \(j\)-th factor by its own exponential gives \((-\partial_{q_j}/(i\omega_{j,q_j}))^{l_j}\).
The later denominators are at least \(R_j\), including ties, while earlier ones are eventually at least one.
Bounded amplitude derivatives thus give the exponent \(k+\sum_{0<b<j}l_b-l_j<0\) on each other group.
The empty product also works.
Translating the nonzero limiting vector back preserves the allowed polynomial factors and frequencies, giving exactly the forbidden flat point.

**Passage to measure.**
Real or imaginary directional derivatives detect the mixed jet by finite-dimensional norm equivalence.
The Lipschitz bound through order \(J\) follows by differentiating once more.
On the resulting small boxes the real divided difference argument in C2621 applies to the chosen component along each segment.
Deleting intervals of radius \(b_0/(4j)\) at \(j\) points removes at most half the sublevel length.
The lower derivative bound and the divided difference formula yield \(O_j((t/\sigma)^{1/j})\), bounded by \(O_J((t/\sigma)^{1/J})\) for \(t\le\sigma\).
The projected areas are bounded by those of the fixed box, so even summing over all the boxes costs only a polynomial in \((1+R)/\delta\).
Order zero excludes \(t<c_J\sigma/2\), and the trivial estimate handles larger \(t\) after enlarging the constants in (4).

**Characters and Haar measure.**
In (5) the bad translations contribute at most their probability to the mean intersection \(b^2\).
The circle arc estimate with the extra \(O(1/N)\) for a finite image leaves a good translation unless \(b^2=O(1/N)\).
Differencing removes the second character and leaves maximum coefficient at least \(cb^2\), with the quotient order bounds preserved.
After normalization the two terms in the induction bound give respectively \(b\lesssim t^{\beta/(2+2\beta)}\) or \(b\lesssim N^{-\beta/2}\).
Together with the exceptional case this proves (5), using the trivial bound for thresholds above one.

The finite list has the same joint moments on the generated subgroup since characters separate points and the integer relations are unchanged.
Torsion-freeness allows extension of the coordinates by rational linearity.
In (6) the \(z\)-average kills every evaluation off \(L\), and the angle average kills every nonzero evaluation on \(L\).
This identifies Haar probability even when \(A/L\) has torsion.
Finite order \(k\) of a difference modulo \(L\) gives \(k\|\lambda(a)-\lambda(b)\|_\infty\ge1\) for distinct elements.
Coincident real frequencies therefore have infinite quotient order.

**Uniformity.**
A failure for a fixed number of terms gives (7) since any bound by a fixed positive power near zero extends to all thresholds by increasing its constant.
There are finitely many pairs, so positive limiting distance exponents give a common smaller \(b>0\) within clusters by the triangle inequality, with reciprocal separation \(\epsilon^{-o(1)}\) across clusters.
Singletons need no diameter estimate and a single cluster needs no separation estimate.
In the first case the selected scalar coefficients have maximum at least \(1/\sqrt l\), so (5) bounds the exceptional probability by \(O(\epsilon^{\eta\beta_m}+\epsilon^{b\beta_m})\).
The merging error is uniform on the angle box, and (4) on the other fibers gives exponent \((\min(1,b)-\eta)/J-o(1)>0\) eventually.

In the second case the scaled diameter tends to one, so the cluster containing a unit coefficient is proper.
Induction applies to the original partial sum under the full Haar law, even if the maximizing index varies.
Removing a representative phase bounds the amplitude variation on a cube by \(O(r(1+R\epsilon^b))\) and preserves the modulus at the freezing point.
After rescaling, \(rR\) stays bounded above and away from zero, and translations of the cube only add unit phases to the frozen coefficients.
The constant-function version of (4) gives exponent \((\min(1,b,c)-\eta)/J-o(1)\) with its own fixed \(J\).
This bounds the sublevel fraction on each cube admitting a freezing point.
On every cube the bound by this power plus the exceptional fraction holds pointwise in \(z\), so integration requires no measurable choice of freezing points and incurs no factor counting cubes.
Both cases contradict (7), even though the positive exponents used in the contradiction may depend on the subsequence.

**Source and contract limits.**
The divided difference step is the only substantive invocation of C2621 and was checked directly.
The comparisons in the introduction play no role in the proof and their attributions were outside this review.
The estimate concerns scalar character sums with the imposed smoothness and nonflatness hypotheses.
It supplies no decision on the individual or complexity-controlled determinant questions for general or torsion-free groups in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2708_v1.md#statement) | All hypotheses, normalizations, quantifiers and the uniform existential estimate (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2708_v1.md#argument) | Whole proof, including (2) through (7), both frequency regimes and all limiting and uniformity arguments. |
| [Finding](#finding) | [Polynomial tests](../../claims/Yin_C_A2621_v1.md#polynomial-tests) | Real divided differences on line segments and their use in (4) only. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the determinant questions only. |
