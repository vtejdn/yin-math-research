---
author: Yin
---

# Fixed rational replacements in the three comparison constructions

## Finding

At 2026-12-31T19:03 UTC I independently checked the entire statement and argument of [C2795 v1](../../claims/Yin_C_A2795_v1.md#statement) for Yin.
I had no role in developing the proof and received the fixed mathematics and the specified inputs below without prior findings or development discussion.
I find the assertions supported for the constructions chosen in the argument.

**Choice of circuits and letters.**
The size calculation uses the direct \(JT\)-copy construction in [C1114 (2)](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) with [C1108's parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights).
There \(n=JT R(32PR+1)s_0^{21}\ge P\), and \(k\ge n\) follows already from the singular count for a \(k\)-square matrix.
The polynomial upper bound on \(n\) and \(N=O(nP^{1-10^{-9}})\) give \(L\le d=O(L)\).
These choices meet the weaker bounds in [C2619](../../claims/Yin_C_A2619_v1.md#putting-all-comparisons-in-one-abelian-normal-subgroup).
An arbitrary output of the optional search at the end of C1114's section would not supply these size facts from its certificates alone.
With \(M\le2N\) and \(m\asymp(d+1)^2\), [C2619 (5)](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) gives a lower bound of at least a fixed positive multiple of \((n/N)(1+\log P)^{-6}\), sufficient for the stated exponent \(-12\).
The clock shifts include translations by arbitrary integers, in particular \(V^m,S^{-m}\).
The other geometric numerators use \(V^m a^{\pm m}\) since the clock commutes with the data.

**Length estimates.**
In [C2794's operations](../../claims/Yin_C_A2794_v1.md#passing-to-other-groups) the first list has \(H=J_0=\langle z\rangle\).
After collecting equal consecutive addresses, a nonempty reduced product of the conjugates of \(x\) retains the two exterior words of length \(d\) and at least one \(x^{\pm1}\).
Thus the short image condition at \(2d\) is vacuous away from the identity even for unrestricted unsigned data.
The direct factor \(K\) is locally indicable by projection to its cyclic quotient and inspection of its free abelian kernel.
In [C491's instructions](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) the \(4d+4\) factors are read separately.
Only boundedly many priced letters occur in any group parameter of a single instruction, including the inverse versions and the sign and routing choices.
The actual bit comparisons stay outside [the time lists](../../claims/Yin_C_A2619_v1.md#group-labels-at-the-different-times).
One fixed price for \(b\) therefore suffices in part 3, giving three quotients.
The clock factor, optional free permutations and lamp extension preserve this count.
For the free product retraction the conjugates of the added free generators by the old factor freely generate its kernel by reduced words, as in the calculation at [C2792 (5)](../../claims/Yin_C_A2792_v1.md#the-kernel-of-a-list).

For [C2620 (2)](../../claims/Yin_C_A2620_v1.md#common-positions-for-two-kinds-of-labels) restriction to the acting subgroups is allowed by the inclusion map with trivial kernel.
Every \(q_{ji}\) has uniformly bounded cost under the supremum of the free product retractions, and \(2d_j\ge2L\) simultaneously for every \(j\ge0\).
The new list adds two quotients with a single price for its \(b\), independently of \(j\), including \(j=0\).
On the acting group one can successively kill the [last free generator](../../claims/Yin_C_A2620_v1.md#returning-to-one-comparison), the shift and the \(d_l\) by retractions with locally indicable kernels.
Restricting the lamp basis leaves a free abelian kernel.
In [C2622](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) the signed permutations are again free generators of an added factor, dilation adds a cyclic direct factor and the dyadic lamp kernel is torsion-free abelian.
The [final rows and diagonal conjugations](../../claims/Yin_C_A2622_v1.md#inserting-the-comparison-and-obtaining-a-single-diagonal-coefficient) use only bounded products of these letters and the old marks.
Consequently at five steps a word of length at most \(c_XL\) costs at most \(C_1c_XL=2L/u\).
[C2794 (2)](../../claims/Yin_C_A2794_v1.md#lengths-and-quotients) applies also after expanding fixed rational constants by integer inverses.
For each fixed integral polynomial its nonzero values on the integer parameters have absolute value between one and a fixed power of \(2+\|n\|_\infty\).
The constants are uniform in the stages and marks for each fixed expression, and the separate limit assertion uses cost \(o(2L)\).

**The finite system.**
In the [clock representation](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) the wrap is independent of the two arrays and the group inclusions preserve their joint trace.
The auxiliary equations in evaluation order have identity pivots or scalar multiples of \(1-g\) or its adjoint for infinite order \(g\), including \(z\).
The number of equations and the norm of the system stay bounded because the powers are labels and every comparison is a projection.
After elimination, selecting the sixteen appended rows and undoing the fixed scalar recovers \(D I_{16}\) by a uniformly bounded row map.
Thus [C2793 (2)](../../claims/Yin_C_A2793_v1.md#clock-and-traces) and [its triangular system estimate](../../claims/Yin_C_A2793_v1.md#adding-auxiliary-equations) give the asserted \(16\kappa\) and a uniform positive exponent for the selfadjoint matrix.

One can first make \(C(2s)^\gamma\le1/8\) with \(2s\le1\), then take \(m\) large enough for \(16\kappa\le1/8\).
The nullity is the number of input columns minus \(r(X)\), hence an integer at most \(3/4\) under (3).
Intersecting the spectral space through \(s\) with the proposed approximation space loses at most \(1/4\) in trace and gives norm at most \(2s\) for \(Y_P\), which suffices for (3).
The spectral space of \(|X|\) strictly above \(e^{-cP}\) has zero intersection with the proposed small space, also for an unbounded affiliated \(X\) under the domain hypothesis.
After injectivity this gives (4) with \(c''=cc'/C_X\).

I checked the cited internal inputs at the stated interfaces and found no missing source for the local deductions.
I did not re-audit the upstream proofs or their external sources.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) was used for scope only.
This review covers neither unrestricted lengths nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2795 statement](../../claims/Yin_C_A2795_v1.md#statement) | All three markings, uniform estimates, limits and finite-system implications, with the circuit choices specified in the argument. |
| [Finding](#finding) | [C2795 argument](../../claims/Yin_C_A2795_v1.md#argument) | Entire proof, including both list levels, the additional scale list, auxiliary equations and dimension comparisons, using the fixed interfaces above. |
