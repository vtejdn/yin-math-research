---
author: Yin
---

# Full logarithms and finite critical components for directed walks on arbitrary groups

## Finding

At 2026-12-25T06:28 UTC I found the full statement and argument of [C1887 v1](../../claims/Yin_C_A1887_v1.md#decision-initial) correct under their stated hypotheses.
I reviewed the proposal for Yin as an independent agent in an isolated context, with no role in its development.
I received the proposal through its initial decision, the mathematical inputs including [C1886 v1 through its initial decision](../../claims/Yin_C_A1886_v1.md#decision-initial), and the applicable rules.
I used no development discussion, author defense or earlier review of this proposal.

### The boundary formula

The regular matrix trace divided by \(k\) is a faithful normal tracial state, and the second hypothesis of (1) is unchanged by that normalization.
Thus [C1865 (2)](../../claims/Yin_C_A1865_v1.md#statement) bounds the summed power traces by \(k\) in modulus and gives the radial equality even at a logarithm of \(-\infty\).
This yields the return hypothesis when \(X=K\).
Since \(D\) is invertible with finite logarithm, multiplicativity gives (4) without subtracting infinite quantities.
For \(0<u<1\) the root bound on the nonnegative return weights gives absolute summability over individual rooted walks, regardless of convergence in operator norm.

I checked the return estimate used from C1886 directly.
A finite strongly connected set with internal eigenvalue one cannot lie properly in a larger strongly connected component, since repeating a variable return and a fixed excursion gives arbitrarily large diagonal sums at some \(u<1\), with the exits identifying the excursion positions.
This justifies inheritance of the noncritical hypothesis in the induction.
The logarithm of the deleted-vertex determinant ratio counts precisely the rooted loops visiting the initial site and avoiding the next site, with division by length.
Rooting distinguishes translations even when a support has symmetries.
On each simple path, translating a fixed site of the loop to the departure sites of its type gives distinct translations.
At most \(|S_L|\) translated supports in this list can contain the endpoint, since each preimage of that endpoint determines the translation.
Every other translation contributes an exit.
Consequently Fatou's inequality after division by the maximal departure count gives the maximum visited frequency as a lower weight in (6) of C1886.
Integration over the proper sublevel sets supplies exactly the complementary weight.

Components meeting the same type coincide after translation.
Removing whole orbits therefore leaves all remaining components intact, since every path between two sites in one component stays inside it.
On the remaining types \(S\), domination by the convergent return series bounds the absolute sum at one by \(\sum_{i\in S}\log d_i\), giving the asserted range of \(L\) even for empty \(S\).
The stabilizer of a finite component acts freely and transitively on each type fiber within the component.
Thus the ordinary trace counts each represented type \(d(C)\) times.
The internal nonnegative walk has radius at most one by convergence of every entry series for \(u<1\), using a fixed return path to bound off-diagonal entries.
The dominated complex matrix has the same upper bound.
The finite trace expansion therefore contributes exactly the stated normalized determinant logarithm in the limit.
There are at most \(k\) orbits, so a zero determinant gives \(-\infty\) without cancellation.
Otherwise finiteness excludes a kernel by faithfulness, and nonzero integral determinants have modulus at least one.

### The spectral radius and the singular blocks

Absolute domination bounds the norms of the complex powers, also on restrictions, by \(\|K^n\|\).
The spectral radius formula now implies both growth bounds.
For a hypothetical exit from a critical \(C\) inside a type component \(J\), the fixed continuation ends at \(xh\) outside \(C\).
After each variable return the first departure from the current translate locates the fixed piece by its known prefix length.
Its full length then determines where to resume decoding, even if the continuation crosses several components.
With discounted return sum \(F(u)\) and fixed weight \(b(u)\), the entry from \(x\) to \(xh^n\) is at least \((F(u)b(u))^n\).
One fixed \(u<1\) makes the base greater than one, contradicting the single norm bound on all entries of the resolvent.
This uses no order assumption on \(h\).

Closure under internal edges then gives all types of \(J\) and a direct sum over disjoint translates.
Both finite kernel projections extend equivariantly with finite support on the identity columns, hence have group-ring entries.
The trace factor is again \(1/d(C)\), with \(d(C)=1\) in a torsion-free group.
The lowest nonzero coefficient of the integral Gram characteristic polynomial gives the product of the positive squared singular values up to sign, including the empty product.

I checked the [triangular argument of C1884](../../claims/Yin_C_A1884_v1.md#incomparable-singular-components) separately from its torsion-free hypothesis.
Incomparability leaves the singular diagonal sum between two blocks invertible in the logarithmic ring.
Solving from the last row gives the right kernel as the graph over the middle kernel, and solving the adjoint gives the left graph over the middle adjoint kernel.
The middle coordinate preserves the initial support of each graph column, proving the trace assertion by polar decomposition.
The [Gram elimination in C132](../../claims/Yin_C_A0132_v1.md#argument) uses only affiliated invertibility of the leading column Grams and scalar division closure, so the two graph projection formulas apply also for uncountable groups.
After deleting the middle kernels and identifying the remaining corners by polar decomposition, the compressed triangle has the same rank as the original matrix.
The [singular value comparison in C1867](../../claims/Yin_C_A1867_v1.md#logarithms-and-singular-values) thus compares positive singular values over precisely the same trace interval.
The compressed logarithm is the sum in (3) by triangular multiplicativity, which proves the inequality including empty blocks.

### Sources and limits

I found no missing source input at the invoked scope.
I checked [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) against the recorded [Haagerup–Schultz logarithmic conventions and multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms), including passage to summed traces.
I used the established radial theorem at (2) of C1865 and did not re-audit the original external proofs.
This finding concerns the stated walk criteria only.
It gives no omitted-logarithm bound from (1) alone in the singular case and no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1887 statement](../../claims/Yin_C_A1887_v1.md#statement) | Both growth hypotheses, the full logarithm with its exact exceptions, and the additional nullity, projection and omitted-logarithm assertions under the radius and path hypotheses. |
| [Finding](#finding) | [C1887 argument](../../claims/Yin_C_A1887_v1.md#argument) | Entire proof including the radial limit, orbit weights, translated exits and compression of the singular blocks. |
| [Finding](#finding) | [C1886](../../claims/Yin_C_A1886_v1.md#decision-initial) | Return estimate off critical orbits, finite trace normalization and divergence at a critical site. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial formula with the normalized state. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity for the diagonal factor and the triangular blocks. |
| [Finding](#finding) | [C1884](../../claims/Yin_C_A1884_v1.md#decision-reviewed-critical-walks) | Kernel graphs, matrix inversion and equal-rank compression for incomparable singular components only. |
