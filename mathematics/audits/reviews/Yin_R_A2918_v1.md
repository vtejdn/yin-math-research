---
author: Yin
---
# Arithmetic comparisons and the free translate in C2928 v1

## Finding

At 2027-01-01T15:52 UTC an isolated review agent for Yin, with no role in developing the proof, checked the complete [statement](../../claims/Yin_C_A2928_v1.md#statement) and [argument](../../claims/Yin_C_A2928_v1.md#argument) in the 1 January 2027 version.
The initial inputs were the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified dependencies and the applicable rules.
The reviewer used no prior verdicts, drafts or development discussion.
I find the argument valid for both input choices, including the first allowed \(m\), and found no unresolved citation or applicability gap in this use of the supplied results.
I checked those results at their invoked interfaces without independently certifying their entire proofs or the Task.

### Inputs and the generated algebra

The [scalar construction](../../claims/Yin_C_A2927_v1.md#scalar-construction) supplies injectivity, the two logarithms, the common template and equivalent Lebesgue laws on the same interval.
The shear in (1) is boundedly invertible with full logarithm zero, so multiplication preserves the summed logarithm even at infinite loss.
There is no kernel correction or division by two.
The shear costs at most \(4r^2+4r+1\), leaves the two labels with old coordinate \(w^2\) giving the quotient \(h\) intact, and supplies at least \(2r\) distinct new labels while the mass outside \(K\) stays bounded.
On each joint fiber the two nonnegative eigenvalues sum to at most \(b\).
Their squared product is at most \(b^4/16\), giving the needed bound \(E(B'_0)\le b^4+b^2\) even at the endpoint.
For the scalar the bound \(1+b^2\) suffices.
With \(E(B'_1)=\infty\) and \(S_0^{\rm cut}>M(1+b^2)^k\), [C2922 (3)–(5)](../../claims/Yin_C_A2922_v1.md#statement) give both separations.

The last column recovers \(u\) and the entries of \(B'_i\), hence \(x_0\) after subtracting \(a^2\) when necessary.
After removing each shift, expectation onto the base places the coefficient in the tensor product of the old abelian site algebra and the new base algebra.
Taking each new group coefficient preserves integrality on finite sums, so [the old intersection](../../claims/Yin_C_A2927_v1.md#all-integral-elements-of-the-generated-algebra) recovers precisely the integral polynomial coefficients.
For the units, [local indicability](../../claims/Yin_C_A2838_v1.md#closure-and-the-comparison-at-a-limit) allows the [extreme support argument](../../claims/Yin_C_A0743_v1.md#the-base-matrix) in the form proved here.
With singleton factors settled separately, translate both supports to contain one.
At least one then has distinct extreme heights, so each extreme pair has strictly smaller total size and nonzero product by induction.
Polynomial degrees and then the two shift extremes leave exactly the signed elements of \(L\).

### Actions and finite vectors

In coordinates with \(u^q\) on the right, right \(K\) uses the new site at \(q\), and right \(u\) changes only the height.
The old shift in a mixed matrix therefore occurs only through the left action in (4).
Conjugation by \(U^{-q}\) gives the correct diagonal on the auxiliary line, with at most \(2|a_\nu|\) unmatched positions for each translated interval.
On finite intervals joint spectral calculus bounds the norm by the common supremum.
Conversely the finitely many distinct input and output translates of an aperiodic point admit disjoint neighborhoods.
Full support gives a unit spectral vector whose translates realize the finite test isometrically with arbitrarily small multiplier error.
Density and continuity suffice here even though the two probability laws differ.

The [site bases](../../claims/Yin_C_A2927_v1.md#one-integral-change-of-coordinates-for-all-finite-coefficient-tests) match identities and commute with site permutation under the same matching at every site.
At each height this permutation takes a basis to a basis, giving freeness over \(\mathcal A\) and compatibility with the right action above.
In the free product the length quotients are alternating tensors modulo the scalar lines, so the matched additive bases remain bases and their ring sublists embed the coproduct.
The splitting into the identity and the remaining basis elements is respected at either end, including when a syllable disappears.
Thus the left and right intertwining survives and the inverse maps reduce over every modulus.
For identity-preserving maps the [polynomial test](../../claims/Yin_C_A2927_v1.md#where-the-real-coefficient-cost-enters) acts on the identity in both groups.
Its one-site coefficient norm ratio from side zero to side one exceeds \(H\) for the chosen degree by the [scalar tail](../../claims/Yin_C_A1114_v1.md#statement), and distinct sites multiply the ratios.
Both group inclusions preserve these norms.

### Ranks and traces

Each finite height window has only finitely many old real variables and finitely many new sites.
The Gram kernel projection can be integrated by bounded approximation, giving the [rank average](../../claims/Yin_C_A2208_v1.md#why-the-full-matrix-ranks-agree).
The [rank sublevels](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) strictly below the supremum at rational levels are proper algebraic sets, null on the real box for either law.
The common generic rank is integral by [C1436 (1)](../../claims/Yin_C_A1436_v1.md#statement) with trivial normal subgroup and locally indicable finite power of \(K\).
The groups are countable and the windows keep every output height, so [C136](../../claims/Yin_C_A0136_v1.md#statement) gives full nullity as a limit of equal integer increments.

For the free extension I checked the enlargement against [Coh06, §5.8, p. 311](../literature/Coh06/Yin_U002.md#source-statement-and-elementary-construction) using the recorded elementary identity, without a new inspection of the original.
The equation \(vy=x\) implements an inverse letter and the enlarged kernel is a bounded graph over the original kernel.
The rank increases by exactly the added input width.
The pencil has its coefficients on the left and the new letter is Haar free from the old algebra, as required by [C976 (1)](../../claims/Yin_C_A0976_v1.md#statement).
Every trial projection is numerical, so the old rank comparison applies to both blocks together for each subspace.

For the old ring the [primitive cycles](../../claims/Yin_C_A2652_v1.md#primitive-words-and-finite-orders) either have a nontrivial translation of infinite order or give products of [old moments](../../claims/Yin_C_A2927_v1.md#the-arithmetic-tests), with the [length factor](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) from rotations.
In the free extension each centered letter remains integral and a cyclically alternating centered product has zero trace in every positive power.
After splitting, length-one cycles use this fact or shorter words, while longer cycles in (5) use strictly smaller series degrees regardless of word length.
Central monomial weights substitute into the individual factors and inversion preserves integrality.
In the Euler product the divisors new at \(pn\) all have valuation \(1+v_p(n)\), giving exactly (2).
The old scalar laws already differ by their logarithms, so compact moment determinacy excludes equality of all traces.

### Finite columns and spectral minima

For the scalar pencils I checked the [field and tensor argument](../../claims/Yin_C_A2927_v1.md#smith-factors-on-the-original-group-columns).
For (1) the unique term of highest \(z_1\) exponent in each power of \(a\) and the free module over the base ring give injectivity for nonzero polynomials in \(x,a\) in every characteristic.
For \(\det(cI+C_j)\) the specialization \(x=0\) has leading coefficient \(c\) in degree eight of \(a\) when \(c\ne0\).
At \(c=0\) factoring out \(x^2\) leaves coefficient one on \(a^4\) if \(\delta_2=1\), or on \(x^2\) otherwise.
This includes characteristic two.
At the highest occupied height the last equation one level above forces \(y_k=0\), so the backwards substitution uses \(C_j\), including its last increment.
In [the second pencil](../../claims/Yin_C_A2922_v1.md#producing-one-moving-entry) deletion of the last column of \(D_j\) gives \(D_{j-1}\), which verifies the cofactor recurrence.
For \(s\ne0\) in the field it runs backwards from \(t_k=0\) at the highest height, and for \(s=0\) coprimality permits forward elimination from \(t_0=0\).

In \(T\) the only degree-four terms lie on the distinguished diagonal positions.
For \(j\ge1\) their powers give the full degree-\(4j\) part of \(T^j\).
Taking the difference before squaring when \(k=2\) leaves exactly one leading term \(x_0^{8j}\) in \(W'_j\), as already holds when \(k=1\).
Earlier shifted terms have smaller degree.
Multiplication by a positive power of \(x_0\) preserves distinct basis words even when prepending a syllable, since the old syllable representing the identity is excluded there.
This verifies the highest-degree test for \(P(S'_n)\) over every field.
For \(T\) one factors over the algebraic closure, and tensoring the separate field localizations preserves injectivity for mixed polynomials.
Full column rank at every prime for primitive tests gives unit Smith factors and scaling restores the content.
All three prescribed scalar tests have unit leading coefficient up to sign.

The [original site convention](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites) is one of the two allowed in the [hypotheses of C2925](../../claims/Yin_C_A2925_v1.md#statement) used by C2926.
The change of the two entries and its inverse each cost at most three in the squared norm, giving \(S_n/3\le S'_n\le3S_n\) by positivity of the recursion.
For \(k=2\), the [half-mass level](../../claims/Yin_C_A2926_v1.md#an-upper-bound-on-half-the-space) \(t\le U_n\) transfers to \(3t\le U'_n\) by spectral comparison.
The [weighted estimate](../../claims/Yin_C_A2926_v1.md#the-fixed-integer-choice) gives \(R'_n\le3t+2m^{2n}/e\), while the minimum is at least one third of the original minimum.
Thus [C2926 (3)](../../claims/Yin_C_A2926_v1.md#statement) gives the claimed rates for both measurements, directly in the scalar case.
For each measurement the rate is zero on side zero and positive on side one, so subtracting the minima from the common \(U'_n\) separates even the left scalar norms after adjoining \(v\).
The divergence remains on the side with torsion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2928 v1 statement](../../claims/Yin_C_A2928_v1.md#statement) | Both choices of inputs, all comparisons before and after extension, finite columns and rates (1)–(3). |
| [Finding](#finding) | [C2928 v1 argument](../../claims/Yin_C_A2928_v1.md#argument) | Entire proof and applicability of the cited inputs at the uses detailed above. |
