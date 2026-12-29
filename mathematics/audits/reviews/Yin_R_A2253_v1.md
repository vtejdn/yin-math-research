---
author: Yin
---

# Uniform finiteness for two moving cyclic denominators

## Finding

At 2026-12-29T07:33 UTC I independently checked the full statement and argument of [C2286 v1](../../claims/Yin_C_A2286_v1.md#statement) through its initial decision of 2026-12-29T07:31 UTC, Git blob `630d307bb29d9e264e24128ff3505cac825fc53e`.
I was an isolated agent outside proof development and received the proposal and its specified inputs without proposer discussion or earlier review findings.
I find the uniform finiteness theorem, the sufficient conditions and the application to simultaneous powers proved, with two wording qualifications below.

For each fixed solution, take common generators for the finitely many commensurability classes involved in all the equations.
The negative ray starts at exponent \(-1\), as required by inversion, and subdivision by a positive power agrees with the geometric numerator.
In C2251 (8) the simple principal coefficients are exactly the eventual values on the resulting rays, since distinct directions intersect at most once.
Subtracting those rays leaves point masses, so the representation is faithful and respects left translation.
In the orbit argument the cosets meant by “right coset” are \(z\langle k\rangle\), orbits of right multiplication.
Two hits \(g^i y=z k^a\) and \(g^j y=z k^b\) give \(y^{-1}g^{j-i}y=k^{b-a}\).
For all directions with repeated hits, some positive power of their common oriented generator lies in \(y^{-1}\langle g\rangle y\).
Right multiplication by this power shifts the orbit index by the same nonzero integer on each such line.
At the opposite end the function eventually vanishes.

Put \(M=B^2\).
In a fixed entry each of \(X,Y\) in (3) has at most \(M\) contributing pairs of slots.
On a nonexceptional orbit, telescoping from the vanishing end counts each pair for \(X\) at most once, even if its ray was subdivided.
For a repeated hit on \(x\langle h\rangle t\), the hypothesis gives a cyclic \(K\) containing \(g,xhx^{-1}\), hence the exceptional labels lie in \(Kxt\).
Two hits there by a single left \(h\)-orbit would put a nonzero power of \(h\) in \(K\), and a further power in \(\langle g\rangle\).
This contradicts trivial intersection.
Among \(h^{-r}y\) for \(0\le r\le M\) at least one therefore avoids all exceptions.
Returning to \(y\) adds at most \(M^2\) signed terms from \(Y\), including their factor \(\lambda\).

The resulting polynomials have degree at most three in at most \(2B+2\) variables and integer coefficients bounded in absolute value by \(M+M^2\).
The fixed disjoint tails and isolated points of each original entry require only equality within pieces and vanishing outside.
These constraints and both differences select a subset of a finite list of equations, regardless of how many pieces occur.
Every solution represents an actual finite cyclic sum by assigning each tail its common value and each isolated point its mass.
Inverting the two left differences identifies that sum with both \(PQ\) and \(\lambda QP\).
For \(g=h\), cancellation on the left gives the single stated equation directly, without assumptions on intersections.

On each component through the original point, C128 gives simultaneous fullness of \(b,d\) on a Zariski dense complement of countably many proper closed subsets.
The internal blocks are full by infinite order and the full Schur complements make the whole blocks full there.
C2222 applies to \(PQP^{-1}Q^{-1}\) with identity automorphisms, giving finitely many values on this dense set and hence one by irreducibility.
Taking constant values from all components of all the rational systems gives a finite set invariant under complex field automorphisms, excluding transcendental values.
Thus the last sentence of the statement can only indicate that the argument gives no specific exclusion of \(1/64\).
Scalar rescaling leaves \(\lambda_0^{ij}\) unchanged, and distinct \(ij\) give distinct moduli under the stated hypothesis.

C2251 (3) gives the product condition entrywise in the nonamenable case with simple poles at one on common powers.
For the other sufficient condition, any two intersecting primitive conjugates with a nonidentity common element coincide by malnormality, since each centralizes that element.
This gives both the meeting condition and pairwise disjointness away from the identity for distinct primitive directions.
The generated subgroup is noncyclic and assumed torsion-free, so C2259 (2) applies with simple poles at roots of unity, including after inversion for negative powers.
For \(\beta^a=1\), multiplication by \(\sum_{j=0}^{a-1}\beta^j k^j\) converts the denominator \(1-\beta k\) to \(1-k^a\).

I checked the four cited results at their uses and found no missing substantive input.
I took their established statements as inputs without a fresh audit of their underlying sources.
This finding covers C2286 alone and does not resolve the determinant questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2286_v1.md#statement) | Both uniform cases, sufficient conditions and simultaneous powers, with the scope qualification above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2286_v1.md#argument) | Whole proof including orientation, exceptional cosets, finite equations, constancy, algebraicity and closure. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic full rank of the two polynomial numerator matrices through a full point. |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, balanced commutator, density and arithmetic of constant components. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Unique simple cyclic coordinates in (8) and nonamenable closure in (3). |
| [Finding](#finding) | [C2259](../../claims/Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Closure in (2) for primitive malnormal directions and torsion-free noncyclic generated subgroup. |
