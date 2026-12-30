---
author: Yin
---

# Review of periodic lines from a real polynomial with norm close to two

## Finding

At 2026-12-30T01:06 UTC an isolated agent for Yin independently checked the full statement and proof of [C2500 v1](../../claims/Yin_C_A2500_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal, its required mathematical inputs and the governing instructions without proposer discussion, defenses or prior findings on the proposal.
The argument establishes the stated conclusions under both shortest-walk tests and the strict norm bound.

Right translations give finitely many possible centers for arbitrarily long geodesic segments in each infinite component.
Local finiteness then gives a two-sided geodesic by stabilization on each finite interval.
No stay or shorter term contributes at the distance of a leading power.
Thus (1) gives integer entries of modulus at least one for \(B\) at distance \(d\) and for \(B^2\) at distance \(2d\), including when (1) follows by a sign change.
After compression of \(B^2\) and a sign change, the quadratic form on nonnegative vectors dominates that of the comparison line in (5).
For \(s>0\) the ratios at the origin and elsewhere agree because \(2r+s=r+r^{-1}=\sqrt{4+s^2}\).
The interval test gives four at \(s=0\).
In particular \(\|P(A)\|\ge2|a|\), and comparison with (2) gives \(s^2<65/16-4=1/16\) at every origin.

The two distance-\(d\) entries must each have modulus one and exhaust that sphere.
The distances from any extra neighbor to successive sites on the line would start at one, change by at most one and grow without bound, hence attain \(d\) even for \(d=1\).
Geodesicity excludes chords.
Every edge occurs in a unique shortest walk between some pair at distance \(d\), so its integer weight has modulus one.
After changing signs the one-stay calculation, including the diagonal for \(d=1\), leaves the integer window sums in one open interval of length one.
Their equality gives the asserted period.

Periodicity makes the forward transfer product identical to the product ending just before the starting site.
Its inverse therefore implements the backward shift on the same pair.
The determinant-one identity gives (3), with the highest power coming only from the top left factors.
For a real monic competitor of norm at most two, (5) forces zero excess on every column, hence equality with the shift sum.
For a complex competitor its real part still has norm at most two, and the squared norms of the real and imaginary columns add.
The imaginary columns must vanish.
The outermost entry detects the leading coefficient of any nonzero polynomial, giving polynomial uniqueness and the common value for \(P/a\) when the norm equals two.

In (7) the discriminant argument applies to every nonconstant \(Q\), as in the comparison with C2498.
The quadratic in \(z\) is primitive over \(\mathbb C[t]\), and as a polynomial in \(t\) its leading coefficient \(-z\) is coprime to its constant term \(z^2-Q(0)z+1\).
Irreducibility therefore gives independence of the \(d\) iterates of each nonzero Laurent column by Bézout's identity.
Their determinant has only finitely many zeros on the circle, and the inner products against an orthogonal vector have all Fourier coefficients zero.
This proves density, including for a period smaller than \(d\).
It rules out finite sources by the characteristic polynomial and the outermost-entry test.
For two paths the projection onto \(\{|Q'|>2\}\) kills the chosen nonzero column by selfadjoint intertwining and commutes with both generators in (7).
Hence it vanishes, and uniqueness applies since both paths use the same \(d\).
The adjoint has finite columns too, so both directions are covered.

Translations identify all components meeting the same coordinate, giving at most \(k\) finite types and a coordinate partition respected by each commuting input.
On the common refinement the path polynomial or the product of finite characteristic polynomials still gives an integral value of norm at most two.
This includes the case of only finite components.
C2438 part 3 applies with the independent sofic coefficients and no separation condition.
C2440 applies to the whole restricted inputs with the free letters acting by scalar blocks.
Supports and inverses between supports split over this finite sum, as do defined square inverses.
Reordering coordinates preserves the entry conclusion, and the summed regular trace adds the logarithms omitting zero, ranks and both tail counts.
Without torsion a repeated coordinate on a finite component would give a nonidentity translation of finite order.
The size bound \(k\) and bounded integer entries thus leave finitely many characteristic polynomials and period lists at the fixed degrees.
Taking the least positive exponent and summing bounds over at most \(k\) blocks proves the uniformity in (4), also for fixed input polynomials by compactness of the real preimages.

The review uses the accepted C2438 and C2440 results at these interfaces and does not re-audit their internal dependencies or any full Task.
The periodic Jacobi discriminant identity in (3) has a complete local proof.
Its literature attribution was absent from the inspected proposal and remains to be verified separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2500 statement](../../claims/Yin_C_A2500_v1.md#statement) | Both tests, path and coordinate conclusions, equality, uniqueness and all commuting-family assertions. |
| [Finding](#finding) | [C2500 argument](../../claims/Yin_C_A2500_v1.md#argument) | Whole proof through (5)–(7), intertwining, common partition and uniformity. |
| [Finding](#finding) | [C2438](../../claims/Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 on each block with independent sofic coefficients. |
| [Finding](#finding) | [C2440](../../claims/Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Entry, rank and uniform tail conclusions with the indicated expression domain and torsion assumptions. |
| [Finding](#finding) | [C2498](../../claims/Yin_C_A2498_v1.md#the-integral-coefficients) | Comparison of the irreducibility argument at (8) only. |
