---
author: Yin
---

# Independent review of the two unitary tests in C3074 v1

## Finding

On 2027-01-02T10:55 UTC an isolated agent for Yin reviewed the complete statement and argument of C3074 v1.
The reviewer had no part in proof development and received the fixed mathematical inputs listed below without prior findings, development discussion or author defenses.
I find the two spectral formulas, the bounds and all three equivalences valid at their stated scopes.
The tests characterize the torsion-free assertions of A0006 v2 and leave their truth open.

### Spectral laws and logarithms

Projection onto the infinite cyclic quotient reduces torsion to torsion in the base.
On the even subgroup the product trace gives independent copies for the first test and an independent Haar variable \(u\) for both tests.
The affiliated inclusions preserve the relative inverse, including its zero part.
The denominator defining \(r\) has real part at least \(y\) in the joint calculus, and its conjugate is the numerator.
This proves unitarity using only regular operations over the rational group algebra.

The swap in each product makes the square have the asserted scalar law, since the two factors after the swap commute.
The sign character fixes the even subgroup and reverses the unitary, so averaging tests over both square roots recovers the normalized law.
This argument needs no joint spectral calculus for the unsquared unitary and the individual copies.
The phase has winding number \(-1\) and only finitely many critical points for each fixed \(0<p,q<1\).
Local inverses away from those points preserve null sets, and the forward map is Lipschitz and onto.
Thus each conditional law of the square is equivalent to Haar measure, as are the mixture and its symmetric lift.
In particular there is no atom at one.

Subtracting the numerator of \(f\) from its denominator after including \(u^{-1}\) gives \(\delta(\bar u^2-u)\).
The only logarithmic singularities for fixed \(p,q\) come from the cube roots of unity and are integrable.
The logarithm series and the radial domination in C3074 give zero Haar means for all three nonconstant logarithms in (5).
The two root distances multiply to \(|1-f|\), and their logarithms are bounded above by \(\log 2\).
Integration with the summed trace therefore gives \(-(d/2)\mathbb E\log\delta\) for the cost even at infinity.
The remainder after subtracting \(|a|/2\) from \(\log(2\cosh(a/2))\) lies in \([0,\log 2]\), giving (2) with the stated factors of two.
For a median \(m\) of \(L\), minimization of absolute deviation and the triangle inequality give
\[
  \mathbb E|L-m|\le \mathbb E|L-L'|\le 2\mathbb E|L-m|.
\]
This explains the comparison with C1191 in the preface.
Even for \(A=0\) the costs are \(\log 2\) and \(2\log 2\).

### Determinant bounds and quantifiers

C1093 (1) applies to both regular matrices \(I-U_d\) on their own groups without a fractional rank hypothesis.
Its graph keeps coefficient one in the output rows, so the punctured count comparison has no threshold loss.
Taking the integral Gram matrix doubles the negative logarithmic moment.
There are finitely many formal patterns per budget, and the graph and Gram operations bound both size and absolute coefficient sum before evaluation.
The positive logarithmic part costs at most the order times the logarithm of the larger of one and the coefficient sum.
These observations verify the forward bounds including effectiveness.

For (6), intersect the input coordinate with the spectral subspace of \(|A^\dagger|\) through \(w\).
The dimension lost is at most the trace above \(w\), and output compression preserves the norm bound.
The projection argument of C448 (4) applies on these domains because every nonzero vector supported strictly above the threshold has strictly larger norm ratio.
Polar decomposition sends the tail to the positive spectrum of \(|A|\) strictly below \(1/w\).
Endpoint atoms do not affect the integral in \(t\).
Conversely the direct sum of the column intersections loses at most the sum of the entry tails.
On it each entry action is bounded by \(w\), so the row estimates give matrix norm at most \(kw\) as in C2710.
Only that estimate is needed, with no invertibility assumption.
Shifting the logarithmic threshold costs at most \(k\log k\), giving the first inequality of (3).

The cut in (3) gives probability at least \(1/2\) for \(L'\le c\), hence independence bounds \(\mathbb E(L-c)_+\) by \(4D_1\).
An individual cut always exists by exclusion of zero.
The second test needs no cut.
Uniformly, \(L_-\le B\) yields the indicated cut and uniform decay of the punctured counts.
The moment estimate in C1398 (4) then gives continuous nullity, with padding changing it by a fixed dimension.
Conversely compactness and the finitely many patterns give a common cut from continuity.
C1398 identifies this continuity with its condition 3 on the specified universal group, with one fraction for all budgets.
The effective reverse bound from the first test uses a supplied cut at each budget.

### Mass near one

For \(\epsilon\le1\) only the nearer root can contribute, with weight \(1/2\) and product threshold \(\epsilon\sqrt{4-\epsilon^2}\).
The denominator bound in (5) and the uniform chord law give the upper comparison, while the central arc in the proof gives at least \(\min(1,\epsilon/(3\delta))/(2\pi)\).
At each cube root \(\zeta\) the local slope in absolute angular distance is \(3\delta/|1+\zeta+\delta\zeta^2|\).
Counting both sides of each arc, using the root weight and the threshold ratio tending to two, gives the numerator \(2+\delta+2(1-\delta)=4-\delta\) in (4).
The upper comparison provides domination by a constant times \(1/\delta\) after rescaling.
When its expectation diverges the pointwise limit has infinite expectation and Fatou's inequality suffices.

### Source scope

The supplied project inputs cover the substantive uses in this proof.
C1191 identifies the median deviation used for comparison, and neither test relies on C3066.
I found no missing source input in the new argument.
I checked upstream applicability at the indicated interfaces, without reauditing the upstream proof chains or any external original.
This finding covers C3074 v1 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3074 statement](../../claims/Yin_C_A3074_v1.md#statement) | Both tests, all quantifiers, (1)–(4) and the preface comparison. |
| [Finding](#finding) | [C3074 argument](../../claims/Yin_C_A3074_v1.md#argument) | Entire proof including (5)–(6), the effective bounds and the extended limits. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and torsion-free individual and uniform questions. |
| [Finding](#finding) | [C1093 graph](../../claims/Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) | Regular expressions, punctured counts and integral Gram costs in (1). |
| [Finding](#finding) | [C1093 inclusions](../../claims/Yin_C_A1093_v1.md#producing-the-half-projection) | Subgroup inclusions and relative inverses only. |
| [Finding](#finding) | [C448 comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Projection argument of (4) on the bounded restrictions. |
| [Finding](#finding) | [C2710 inverse entries](../../claims/Yin_C_A2710_v1.md#large-entries-of-the-inverse) | Column intersection and tail shift adapted to the relative inverse. |
| [Finding](#finding) | [C1398 statement](../../claims/Yin_C_A1398_v1.md#statement) | Equivalence of conditions 3 and 4 for the specified group. |
| [Finding](#finding) | [C1398 moments](../../claims/Yin_C_A1398_v1.md#continuous-nullity-and-uniform-mass) | Formula (4), compactness and passage to input budgets. |
| [Finding](#finding) | [C1191 scalar hypothesis](../../claims/Yin_C_A1191_v1.md#scalar-hypothesis) | Median deviation of the entry logarithm for comparison. |
| [Finding](#finding) | [C3066 statement](../../claims/Yin_C_A3066_v1.md#statement) | Comparison of the two group constructions only. |
