---
author: Yin
---

# Short translations of sparse character sums

## Finding

At 2026-12-24T23:47 UTC I independently checked the whole [initial proposal](../../claims/Yin_C_A1802_v1.md#decision-initial) dated 2026-12-24T23:45 UTC.
I support both estimates and the simultaneous sharpness in (1).
I found no gap requiring correction.
I was an isolated reviewing agent with no role in developing the proof.
I received the fixed proposal and inspected its cited inputs at the uses below, without proposer discussion, defenses or prior findings on the proposal.
This review covers the claim alone.

**Interval estimates.**
The companion matrices on the rescaled interval form a compact family even when roots coincide.
A limiting unit initial state with zero first component throughout the interval would have every initial derivative zero.
This proves the needed uniform lower bound, and bounded forward and inverse exponentials transfer the state comparison to every point.
The next derivative bound keeps the selected real or imaginary component of a derivative away from zero throughout each short piece.
The excluded lengths in the interpolation argument total at most half the sublevel measure.
Consequently Rolle's lower bound on the divided difference gives the asserted power since \(1/j\ge1/(M-1)\) for \(1\le j<M\).
For order zero the piece contributes only above a fixed positive threshold.
In (4) the unpadded limiting operators have disjoint roots across lists, so their common kernel is zero even with repetitions within a list.

**Integer steps.**
Connectedness excludes torsion in the generated character group.
In [C1790 (4)](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies), the circle restriction preserves the coefficient moduli and the derivative induction balances \(x/y\) against \(y^{1/(s-2)}\) for \(s>2\), with a constant derivative modulus for two terms.
This gives null zero sets after any finite list of shifts and controls (1) for \(\delta\ge1/100\), using the trivial bound if \(s\varepsilon>1\).
In [C1798](../../claims/Yin_C_A1798_v1.md#logarithmic-changes-under-a-short-translation), each nonzero frequency of the derivative satisfies \(\omega T\le 4\pi/10<\pi\).
The positive cosine multiplier therefore permits two applications of Rolle's theorem per elimination, including after equal frequencies have been combined.
Monotonicity on one half and (3) bound the full local supremum by \(C_s a(j)\).
Integration of the second derivative against the unit triangular kernel gives the centered bound in (5).
Hence \(B\le C_s/d^2\) for \(d\ge1\), confining \(B>t\) to \(O_s(t^{-1/2})\) integers near the endpoints for \(0<t\le1\).
The event in (6) requires \(a(j+1)>4a(j)\), which (5) excludes for all sufficiently large \(d\) even at a zero.
This leaves at most \(O_s(1)\) integers and only integer values of the lifts enter Haar averaging.

**Relative sublevels.**
The second direction exists because two distinct characters on a torus have distinct linear forms.
Removing a common phase preserves the ratios.
For almost every base point all finitely many path sums have positive suprema.
Continuity covers the strict event by the maximal passing dyadic intervals when the root fails.
The failing parent and half-interval bound give \(\|p\|_I\ge c_s\|q\|_I\), allowing (3) to bound the fraction of \(I\) in the strict event by \(C_s\varepsilon^{1/(s-1)}\).
Where the denominator attains half its supremum or more, the coarse jump holds on a fixed fraction of each passing interval, including a passing root.
Disjointness for each index and integration of (6) thus bound the total lengths and the number of passing roots.
The same count handles \(\varepsilon\ge1/8\).

For small \(Z_j\), separation controls both numerator parts, and a uniform grid finds a nonzero denominator part of size at least one quarter of the full supremum.
The finite union over parts and grid points allows Haar translation before induction.
Doubling the threshold ensures strict inequality, and a singleton part cannot qualify at sufficiently small \(z\).
This excludes small ratios for \(s=2\).
For a part with \(2\le m<s\) terms, its translation length is at most \(\delta\) and its exponent \(1/(m-1)\) is at least \(1/(s-2)\).
For \(s>2\) the exponent difference in the dyadic sum is \(1/((s-2)(s-1))>0\).
Since \(1/20\le T\delta\le1/10\), summing (7) with (8) and dividing by \(T\) gives both factors of (1).

**Tails and example.**
With \(R=\max_{\pm}|f(y\pm v)|/|f(y)|\), one has \(B\le3(1+R^2)^2\).
Thus (1) at both signs gives the large tail, with the bound at one covering the intervening compact range.
Zero translation length and a single term separately give unchanged modulus.
In the circle example the linear factor ratio is at most \(\pi y/(2(y+v))\), so \(c=1/2\) gives a lower bound of \(\delta\varepsilon^{1/(s-1)}/(2(s-1))\).

**Source check.**
I verified [Nazarov, Theorem I, Russian edition, p. 5](../../literature/pdf/Naz93.pdf#page=3) against the original statement.
Purely imaginary exponents give exponential factor one, and taking the measurable sublevel set gives the power in (3) for at most \(M\) terms.
This is accurate attribution for a locally proved bound.
I did not audit Nazarov's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1802_v1.md#statement) | Both probability estimates, all parameter ranges, the one-term case and simultaneous sharpness in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1802_v1.md#argument) | Whole proof, including interval bounds, lifted counts, the second direction, induction, tail transfer, circle example and source attribution. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Derivation and application of (4) for nullity and translation lengths bounded below. |
| [Finding](#finding) | [C1798](../../claims/Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Monotonicity count by frequency elimination in the proof of (4). |
