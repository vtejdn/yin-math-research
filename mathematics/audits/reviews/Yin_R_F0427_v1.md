---
author: Yin
---

# Independent review of area comparison on algebraic branches

## Finding

At 2026-12-15T18:17 UTC an isolated Codex reviewer outside proof development inspected the full [F0423 v1 candidate](../../claims/Yin_C_F0423_v1.md#decision-branches-candidate) of 2026-12-15T18:15 UTC for Yin.
The initial inputs were the candidate, its mathematical interfaces and sources, the applicable rules and the [F0012 v4 contract](../../tasks/Yin_T_F0012_v4.md#contract).
The reviewer formed the finding without prior review conclusions, strategy notes, development dialogue or proposer defenses.
The argument establishes the stated area bounds, specialization assertions and two-level convergence in probability.
This review covers that intermediate result only.

### Branches and normalization

I checked the 528-page Springer scan of Hun74 and the November 4, 2024 revision of Mil24.
I accept Hun74, V.6.15(i), pp. 287–288, and IX.1.12, pp. 420–421, at statement and applicability depth.
The first applies since the finite extension has characteristic zero.
For the second I also checked the action and finite interpolation in the proof on pp. 420–421 against the definitions on p. 418.
I did not audit the source proofs in full.

The monic power-basis presentation embeds the localized coordinate ring into the field, and the nonzero root derivative makes the curve nonsingular.
This matches the hypotheses of Mil24, Proposition 15.1, pp. 1–2, cited for attribution.
The local connectedness argument is sufficient on its own.
A nonempty proper clopen part would select a constant positive number of roots strictly below the degree.
The elementary symmetric functions of those roots are holomorphic on the punctured plane, with at most poles at its punctures and at infinity by the polynomial root bound.
They yield a rational proper factor, even after extra finite deletions.
The Vandermonde evaluation matrix conjugates multiplication to the diagonal matrix of values, so a nonzero field element has only finitely many exceptional base points across all sheets.

Multiplying each generator matrix by \(Q\) and padding shorter monomials by powers of \(Q\) gives degree at most \(C_0 l\) after application to the unit vector for \(1\).
After normalization, all coefficients have modulus at most one and at least one attains that bound.
On a fixed disk the Taylor coefficient bounds and translation back to zero cost at most an exponential in \(l+1\).
Uniform inversion of the Vandermonde matrix on that disk therefore supplies the required lower value on some sheet.
The upper bound on each compact chart uses only the degree and the fixed basis, regardless of the number of family members.
This includes \(l=0\) and the one-sheet case.

For a point in a radius-\(r\) chart disk, the disk of radius \(2r\) there covers the original and stays inside its enlargement.
Factoring the isolated zeros gives local integrability and the disk mean inequality, since the exceptional radii through zeros have zero radial measure.
Thus the integral of the nonnegative deficit \(B(l+1)-\log|g|\) is bounded on the original disk by \(4\pi r^2\) times its value at the point.
Each fixed open overlap has positive projected area, so one can restart the estimate on the next disk with a bounded multiple of \(l+1\).
The finite connected cover works for every starting sheet.
The deficit of the normalized maximum is bounded above by that of the chosen member.
Integrating over all sheets controls any measurable selection, and dividing out \(Q^l\) costs at most \(l\int_E\big|\log|Q|\big|\,dA\).
In particular the normalizing constant is chosen before \(E\) or the branch.

### Specialization and comparison of flags

Finitely many algebraic basis entries generate a finite extension.
On each simple quotient the generated unital matrix algebra acts faithfully, and its commutant consists of scalars by the invariant eigenspace argument over the algebraic closure.
The density theorem therefore interpolates arbitrary images of a basis.
Nonzero word determinants in the finite extension preserve the entire matrix algebra on every remaining branch.
One nonzero entry suffices for each active color.
The kernel of a signed intertwiner is invariant, and \(S_1^{-1}S_2\) commutes with the tuple for two invertible solutions with the same signs.
These are the simple-module implications of Hun74, IX.1.10, p. 419.
Transposition preserves the equations because each sign squares to one, so it acts by a sign on a solution line.
Pivots over the finite extension preserve its dimension and a chosen nonzero solution outside finitely many further base points.

Distinct first simple subspaces \(V_1,V_2\) intersect trivially, and both orders of passing to quotients lead to the common quotient by \(V_1+V_2\).
This justifies induction on the dimension.
This is the module Jordan–Hölder assertion in Hun74, VIII.1.10, p. 375, with arbitrary rings allowed on pp. 371–372.
I checked this attribution and the Schur lemma attribution above at statement level.
The local proofs suffice.
The comparison in F0418 agrees because traces agree on every word and the distinct simple classes admit simultaneous projection onto one matrix unit of trace one in a chosen class and zero in the others.
Indeed their surjective word maps have distinct maximal two-sided kernels, and multiplying elements vanishing on the other classes and equal to the identity on the chosen one isolates it.
The empty word includes the trivial tuple.
For Borel flags, rank tests for intertwiner spaces and the first successful permutation and pivots give measurable similarities.

### Signed minors and random levels

Only the definition of \(\rho\) in F0422 is used.
Here \(d=q|O|\) is positive and even, and the maximal orders are \(k\) and \(\min(k+1,d)\).
Conjugation by the site unitary respects both restrictions and the Schur complement.
With \(C=C_0/h\), taking the Schur complement in the bordered determinant gives \(\det H\) times the selected minor of \(C_0L\).
Multiplying this determinant by \(h^{k+1-r}\) therefore clears both terms of each signed pair by the same factor \(h^{k+1}\det H\).
The top \(q|T|\) rows have degree at most one, the bottom \(r\) rows have bounded degree, and the outside power costs at most a constant times \(k+1\).
Thus the total degree is \(O(1+|T|)\) uniformly in the specialized coefficients and \(N\).
The empty order gives the common factor in the denominator family and twice that factor in the numerator family, also when \(T\) is empty.
The upper order is automatically capped when \(k=d\).
Specialized zeros of the factor form a finite null set and require no change to the fixed compact region.

Subtracting the two log normalizations gives one common \(\gamma\) for both levels of the same sample.
Conditional on the admissible data and \(|T|\le\delta N\), the expected absolute difference divided by \(N\) is bounded by a fixed constant times \(\delta+1/N\), using the two fixed reciprocal areas.
The excluded probability tends to zero for each fixed \(\delta>0\).
Markov's inequality followed by \(\delta\downarrow0\) proves the claimed convergence without a moment assumption on the input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0423_v1.md#statement) | All quantifiers in (1), flag specialization, (2) and two-level convergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0423_v1.md#curve) | Full argument beginning with the finite cover, connectedness and exceptional sets. |
| [Finding](#finding) | [Basis](../../claims/Yin_C_F0423_v1.md#basis) | Degree, common coefficient bound and lower value over a fixed disk. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0423_v1.md#propagation) | Deficit integral on all sheets and arbitrary measurable selections. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0423_v1.md#flag) | Word bases, signs, specialization, numerical comparison and measurability. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_F0423_v1.md#minor) | Clearing, cancellation, degree and conditional probability bounds. |
| [Finding](#finding) | [Primitive element](../../literature/pdf/Hun74.pdf#page=313) | Hun74 V.6.15(i), pp. 287–288, finite separable extension. |
| [Finding](#finding) | [Connectedness](../../literature/pdf/Mil24.pdf#page=1) | Mil24 Proposition 15.1, pp. 1–2, attribution for the nonsingular curve. |
| [Finding](#finding) | [Density](../../literature/pdf/Hun74.pdf#page=446) | Hun74 IX.1.12, pp. 420–421, faithful simple action and finite interpolation. |
| [Finding](#finding) | [Density conventions](../../literature/pdf/Hun74.pdf#page=444) | Hun74 IX.1.5 and IX.1.8, p. 418, primitivity and density. |
| [Finding](#finding) | [Schur lemma](../../literature/pdf/Hun74.pdf#page=445) | Hun74 IX.1.10, p. 419, attribution for simple-module maps. |
| [Finding](#finding) | [Composition factors](../../literature/pdf/Hun74.pdf#page=401) | Hun74 VIII.1.10, p. 375, attribution for module Jordan–Hölder. |
| [Finding](#finding) | [Word traces](../../claims/Yin_C_F0418_v1.md#rational) | Multiplicities of numerical simple classes only. |
| [Finding](#finding) | [Signed ratio](../../claims/Yin_C_F0422_v1.md#statement) | Definition (1), capped orders, signs and empty minors only. |
