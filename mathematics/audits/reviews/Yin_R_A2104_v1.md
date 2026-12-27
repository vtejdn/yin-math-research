---
author: Yin
---

# Finite determination of singular laws and an explicit logarithmic bound

## Finding

At 2026-12-27T20:53 UTC I independently reviewed for Yin the full statement and argument of [Yin_C_A2135_v1, initial decision of 2026-12-27T20:51 UTC](../../claims/Yin_C_A2135_v1.md#decision-initial).
I find all three assertions correct with the stated degree bounds and trace convention.
I worked in isolation and took no part in developing the proof.
I formed my judgment from the fixed mathematics, the relevant contracts and the direct mathematical inputs before checking their selected decisions and review coverage.
I received no development discussion, author defense or previous finding on this proof.

### Determination by moments

Evaluation in the domain \(\mathbb C[[z]]\) kills some irreducible factor \(P\) of the given equation.
It has positive \(Y\)-degree \(e\) and is primitive over \(\mathbb C[z]\).
Consequently divisibility by \(P\) in \(\mathbb C(z)[Y]\) implies divisibility in \(\mathbb C[z,Y]\) for any \(Q\in\mathbb C[z,Y]\).
For a nonzero \(Q\) within the stated bounds, of \(Y\)-degree \(f\) and indivisible by \(P\), the map to \(UP+VQ\) in the argument has dimension \(e+f\) on each side.
A kernel vector would have \(P\mid V\), forcing \(V=0\) by degree, hence \(U=0\).
For \(f=0\) the map is just multiplication by \(Q\) on the space of dimension \(e\).
The adjugate applied to the constant basis vector gives a polynomial combination equal to the nonzero determinant.
Each entry has \(z\)-degree at most \(l\), so the determinant has degree at most \((e+f)l\le N\).
Substitution of \(q\) therefore precludes vanishing of \(Q(z,q)\) through order \(N\).

An equation within the same bounds for a second series agreeing through that order also vanishes through that order on \(q\).
If irreducible, it must be associated to \(P\).
For distinct series, writing \(\delta=q'-q\) and dividing their equation difference by \(\delta\) shows that \(\partial_Y P(z,q)\) is a multiple of \(\delta\) in the series ring.
The same determinant test would imply \(P\mid\partial_Y P\), impossible in characteristic zero.
This includes \(l=0\), when an irreducible equation is linear in \(Y\) with constant coefficients and the zeroth moment suffices.

The Gram measures are supported on a common compact interval for each pair, so polynomial approximation gives equality of the measures and square root gives equality of the singular laws.
With at most \(a\) terms there are at most \(a\) nonzero rows and at most \(a\) distinct labels.
After row deletion and naming the labels there are finitely many coefficient patterns.
For each fixed order only finitely many word identities enter the diagonal identity coefficients.
This proves finiteness of the initial segments and hence of the laws within the specified class.
The argument assumes an equation for the full series.

### Coefficients and the integral near zero

Each group term times a matrix unit has norm at most its absolute coefficient.
Thus \(\|A\|\le K\), and the summed Gram moment of order \(n\) is an integer of modulus at most \(bK^{2n}\).
In \([z^n]z^i q^j\) each contributing index tuple has sum \(n-i\le N\).
There are at most \((N+1)^j\) tuples, even for \(j=0\), so the entry bound is \(B\).
The original equation gives rank \(r<M\) in the homogeneous system.
On independent rows the signed minors from \(r\) pivot columns and one further column give an integral kernel vector with a nonzero pivot minor as one coordinate.
It annihilates every row and has height at most \(r! B^r\le H\), with the empty minor equal to one.
The contact test makes this an exact equation, regardless of the original coefficient field.

Write \(\nu\) for the singular measure of mass \(b\).
The resolvent integral \(y(t)=\int(1+t x^2)^{-1}\,d\nu(x)\) is real analytic for \(t>0\), so the polynomial identity extends along this ray.
Dominated convergence gives \(y(t)\to h=\nu(\{0\})\).
After dividing by \((-t)^m\), every term of lower \(z\)-degree is bounded by \(H b^d/t\) for \(t\ge1\).
There are at most \(M\) terms, so \(Q_m(h)=0\) and \(|Q_m(y(t))|\le R/t\).
This also holds for \(m=0\).
The nonzero \(Q_m\) thus has degree \(s\) between one and \(d\).
Under the prime torsion condition, [C2134, part 3](../../claims/Yin_C_A2134_v1.md#statement) gives rational \(h\) for this Gram series.
Its reduced denominator divides the leading coefficient of \(Q_m\) by clearing denominators, and \(b-h\) has the same denominator.
The bound is \(H\) even if this particular integer equation is reducible.

For \(t'\ge t\ge R\), factoring \(Q_m\) and using its nonzero integral leading coefficient puts \(y(t')\) within \((R/t)^{1/s}\le(R/t)^{1/d}\) of some root.
The closure of this continuous image contains \(h\) and is connected.
A chain of at most \(s\) intersecting disks in its component bounds \(y(t)-h\) by \(2d(R/t)^{1/d}\), including coincident roots.
At \(t=u^{-2}\) the integral over \(0<x\le u\) contributes at least half the mass there, proving the constant \(4d\).
By nonnegative integration the negative part of the logarithm on the positive spectrum is
\[
 \int_0^\infty \nu((0,e^{-v}])\,dv
 \le \frac b2\log R+
   4d R^{1/d}\int_{(\log R)/2}^\infty e^{-2v/d}\,dv
 =\frac b2\log R+2d^2 .
\]
Endpoint equalities do not affect the integral in \(v\).
The positive part is bounded by \(b\log K\), and the coefficient of \(\log K\) in \(\log R\) is \(2NM\).
These estimates include \(A=0\) and use no torsion condition.

### The matching events

Consider realization specifically on finitely generated subgroups of algebraic ultraproducts from the given events.
A failure of simultaneous realization in this class at unbounded sizes gives a sequence of violating samples and matrices.
After the finite selections above, each remaining matrix uses one common pattern and the entire singular law is fixed.
A diagonal subsequence stabilizes the truth of every word identity in the named labels.
The quotient of the free group by the eventual identities embeds in the algebraic ultraproduct by sending each letter to its label sequence, since the kernel is exactly the same for any nonprincipal ultrafilter.
Thus [C2125, part 4](../../claims/Yin_C_A2125_v1.md#statement) applies on the given events.
The limit is finitely generated and fully residually free.
Distinct labels stay distinct by the tests of their pairwise quotients.
Each moment on the limit agrees with the fixed law by its own finite list of word tests, so compact support gives an exact realization with the same coefficients.
This contradicts the choice of violations.

On these [limit subgroups in C2126](../../claims/Yin_C_A2126_v1.md#limits), complex matrices have integer rank and integral matrices have nonnegative omitted-zero logarithm.
Both conclusions pass by equality of the laws, with zero padding allowed for rectangular matrices.
For the original sampled group, the compressed matrices have bounded shape and label count and are word matrices.
In [C2126 (3)](../../claims/Yin_C_A2126_v1.md#one-sided-ranks-and-actual-rationality) the free rank exceeds or equals the sampled integer rank with difference eventually less than one, uniformly over these choices.
Equality gives the actual kernel projection and relative inverse over \(D_G\) on that sample.
Restoring zero rows leaves the kernel unchanged and appends zero columns to the relative inverse in the corresponding positions.
The zero matrix has identity kernel projection and zero inverse.
A bound on the integral coefficient sum controls both the term count and the finite set of possible coefficients.

### Sources and limits

I checked all three selected dependency decisions and found their direct uses supported.
I relied on [R2103](Yin_R_A2103_v1.md#finding) for rational mass under the prime condition, [R2094](Yin_R_A2094_v1.md#finding) for the events and marked limits, and [R2095](Yin_R_A2095_v1.md#finding) for the limit rank and sign and the equality case at the sampled group.
I found no missing substantive source for these uses and did not repeat the underlying literature audits.
The bounds depend on \(l,d\), so they leave the unrestricted [determinant questions](../../tasks/Yin_T_A0006_v2.md#contract) open.
The matching conclusions do not decide [general integrality](../../tasks/Yin_T_A0001_v1.md#contract) or [deletion for arbitrary affiliated elements](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2135 v1 statement](../../claims/Yin_C_A2135_v1.md#statement) | All three parts, including the degree and coefficient restrictions, normalization, constants, denominator condition and simultaneous conclusions on the original events. |
| [Finding](#finding) | [C2135 v1 argument](../../claims/Yin_C_A2135_v1.md#argument) | Whole proof including both contact arguments, the bounded integral equation, connected root disks, the omitted-zero integral and marked realization with recovery on each sample. |
| [Finding](#finding) | [C2134 v1](../../claims/Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Part 3 gives rational kernel mass under (1), used only for the denominator bound. |
| [Finding](#finding) | [C2125 v1](../../claims/Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Part 4 on the original events for fixed-length tuples with unrestricted group labels and their marked limits in algebraic ultraproducts. |
| [Finding](#finding) | [C2126 v1](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Integer rank and integral sign on the limit subgroup, then (3) at integer rank for the kernel projection and relative inverse in the sampled division closure. |
