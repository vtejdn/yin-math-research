---
author: Yin
---

# Sharp tracial pencil rank and incompatible simple rings

## Finding

At 2026-12-30T00:22 UTC I found the full statement and proof of [C2490 v1, initial proposal](../../claims/Yin_C_A2490_v1.md#decision-initial) valid at the declared inputs.
I reviewed the fixed proposal as an isolated agent for Yin, with no role in its development and no prior findings on it, development discussion or author defenses supplied.
I checked the following arguments and the cited inputs at their points of use.

The identity pivot has \(b|S|\) rows, and its elimination by two shears gives one horizontal row of error blocks.
For each fixed \(w\), each \(g\) supplies just the term with \(h=g^{-1}w\) if this lies in \(T\), so coinciding products contribute with their full multiplicity.
By C453 the inclusion in the spatial product preserves support traces even for affiliated entries.
The stacked group unitaries therefore give an error sum of rank at most the horizontal rank.
Translation by \(\zeta\) has only infinite orbits, so neither \(1-\zeta\) nor its adjoint has a nonzero kernel on the regular Hilbert space.
Subtracting a product through \(b\) coordinates from the resulting full-rank diagonal forces horizontal rank at least \(a-b\).
In particular some entry of some \(E_w\) has rank at least \((a-b)/(a^2|W|)\) by subadditivity.

The scalar substitution gives opposite copies of one rank \(a-b\) projection and zero elsewhere.
C2489 (2) gives simultaneous zero errors over \(R\), attaining the pivot bound for every normalized rank.
Unital maps preserve these integer equations.
The relative gap on the remaining rows is \(1-b/a\), arbitrarily close to one by C2487, while enlarging \(S\) alone can make the ratio to all rows arbitrarily small.

C2489 gives unit-regularity in size \(b\), and the entrywise rank bounds give completeness after division by \(b\).
The powers of \(A\) are matrix rings over the corresponding powers of \(R\).
For \(G\), reduced words verify torsion-freeness by cyclic reduction and the extra generator requires no relations.
In a word containing an \(H\)-letter the initial \(u\)-exponent, allowing zero, distinguishes conjugation by different powers of \(u\).
Conjugates of a nonzero power of \(u\) by powers of \(\zeta\) are distinct as well.
The factor criterion, graph argument and bounded transforms of C1024 thus apply to the full affiliated ring.
For initial and final supports \(p,q\), comparison gives an isometry from \(1-q\) onto \(1-p\) to complete the relative inverse to a unit.
For nonzero \(p\), taking \(n\tau(p)\ge1\) places \(e_{11}\) below \(n\) copies of \(p\) up to equivalence in the amplified factor.
This proves fullness of each nonzero support.

The common scalar center permits C2489's shortest tensor argument for both separate powers and the mixed product.
Simplicity makes the commuting spatial maps on powers of \(B\) injective, so these powers inherit stable finiteness.
In the mixed product \(1-\zeta\) has an affiliated inverse and \(a\ge2b\).
Even in arbitrary commuting unital images, grouping the products of the selected blocks by \(w\) gives \(\delta_{ij}(1-\zeta)\) before the final right multiplication by its inverse.
Only integer coefficients cross the two maps.
Thus \(x_1y_1=1\) and \(x_1y_2=0\) contradict direct finiteness since \(x_2y_2=1\) in a nonzero ring.

I found no missing source for the substantive inputs used here.
I accepted Anantharaman and Popa, Corollary 2.4.11, at the statement depth recorded in U004, including its application with normalized matrix trace.
I did not audit its original proof, the full proofs behind the project inputs, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2490_v1.md#statement) | Both minima, rank gap, obstruction to maps and approximation, and all assertions on the simple rings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2490_v1.md#argument) | Whole proof including the substitutions, free product, tensor powers and arbitrary commuting unital images. |
| [Finding](#finding) | [C2489](../../claims/Yin_C_A2489_v1.md#decision-reviewed-incompatible-coefficients) | Second factorization, matrix regularity, center, completeness, tensor simplicity, separate powers and block sizes. |
| [Finding](#finding) | [C2487](../../claims/Yin_C_A2487_v1.md#statement) | Finite presentation, torsion-freeness, order of the central generator and parameter range. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Relative inverses, trace rank and inclusions in separate tensor positions. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Full affiliated rank completeness, infinite conjugacy classes and central bounded transforms. |
| [Finding](#finding) | [AP18 U004](../literature/AP18/Yin_U004.md#ap18-u004) | Comparison in the finite factor and its finite matrix amplifications. |
