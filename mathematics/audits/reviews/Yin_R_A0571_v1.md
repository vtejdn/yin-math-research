---
author: Yin
---

# Independent review of the coefficient inequality and the descent to individual terms

## Finding

At 2026-12-14T15:26 UTC I independently reviewed for Yin the entire [C621 v1 candidate](../../claims/Yin_C_A0621_v1.md#decision-initial) of 2026-12-14T15:20 UTC, unfiltered Git blob `43f42bb9d21ab0ece5fd555ae9c8c9cbab5c411b`.
I worked in a separate agent context and took no part in the proof development.
I received the fixed locator, hash and scope without the development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate and the mathematical inputs before consulting the supporting project reviews and a format example.

Both cases of (2) follow under (1).
The additional assertion of descent with **any** chosen lifts after dropping (1) is false as stated.
The sentence about vanishing on units derives this property from (1).
The descent proof works if one retains \(v(S^\times)=0\) as a separate hypothesis, keeping the other crossed product assumptions.
The counterexample below rules out acceptance of the full v1 statement.

### Counterexample to (3) without the unit hypothesis

Take \(F=S=\mathbb Q\), \(v=\operatorname{ord}_2\), \(\Gamma=\mathbb Z\) with the usual order and \(s_j=t^j\) in the ordinary Laurent series field.
The action and all multiplication factors are trivial, and \(\widehat v\) is a homomorphism in these coordinates.
The polynomial matrix \(D=[t/2]\) is full and \(\widehat\nu(D)=-1\).
For its sole retained degree choose the allowed lift \(u=t/2\).
Every nonzero entry in (3) would have to be \(u^a(t/2)u^b=u^{a+1+b}\) for integers \(a,b\).
Membership in \(S\) forces \(a+1+b=0\), so every such entry is one.
In every size a full matrix with entries zero or one has nonzero integer determinant and hence nonnegative \(\operatorname{ord}_2\).
This also tests the assertion for prior truncations preserving the value, since the one term must remain.
The change from \(t\) to \(u\) has already changed the value of the leading coefficient from \(-1\) to zero.

There is a separate issue with the definition of the value for general factors after removing (1).
For example, keep this \(F,S,v\), take degrees \(m+n\sqrt2\) with \(m,n\in\mathbb Z\), and use commuting scalar coefficients with homogeneous generators \(x,y\) satisfying \(xy=2yx\).
The lifts \(x^m y^n\) have multiplication factors \(2^{-np}\) against \(x^p y^q\), all units of \(S\).
The commutator \(xyx^{-1}y^{-1}=2\) has value one, so the first-coefficient prescription fails to descend to the abelianization.

### Ordered supports and vanishing on units

For positive well-ordered \(T\), the inverse of \(1-\sum_{t\in T}t\) over \(\mathbb C\) has first term one.
The coefficient recursion of C526 uses only earlier indices and finitely many nonzero summands by C517.
It gives positive integer coefficients on the support, with each coefficient bounding the number of words at that degree of length at most \(j\) for every \(j\), by induction on \(j\).
Consequently all words together have finite multiplicity at each degree and well-ordered image.
This proves the required geometric inverse formula also for the twisted products, since the twists preserve the labels of contributing words.
For supports finite below in a real subgroup, the positive minimum bounds the length directly and finitely many letters occur below each bound.
This property survives shifts and finite products, and elimination in the resulting division subring computes the same pivots.

Condition (1) applied to a unit and its inverse in size one forces \(v(S^\times)=0\).
With just that vanishing, the unique least pair in a product gives additivity of \(\widehat v\), since conjugation preserves \(v\) and every multiplication factor has value zero.
Replacing a lift by a unit multiple costs zero for the same reason.
This property persists in each inner series ring \(S((H))\).
Indeed the leading coefficients of a unit and its inverse multiply, after conjugation of the second and inclusion of the unit factor, to one.
The first coefficient thus has a right inverse in \(S\), which is its inverse in \(F\), so it belongs to \(S^\times\).
In (4) the off-diagonal entries after removing \(U_0\) have strictly positive degree whenever nonzero.
Elimination preserves the identity constant matrix and gives pivots of constant one, proving fullness and the stated value.

### Cyclic sections and convex subgroups

In (5) the least order pivot gives both left and right clearing multipliers of nonnegative order.
The elementary operations and their inverses preserve the power series ring, and each pivot is a power of \(u\) times a unit.
Thus both side factors have invertible constant terms.
Normalization and the middle factor have value zero for a lift with unit coefficient, giving (6).
In right coordinates the block from level \(i\) to level \(j\) is \(\alpha^{-j}(A_{j-i})\) for \(j\ge i\), where \(A_s\) denotes the matrix coefficient at \(u^s\).
Composition respects the cutoff because all degrees are nonnegative.
The middle factor sends the retained coordinates bijectively to the specified output coordinates, which gives (7).

For \(n>b\), each boundary selection has \(bk-\sum_i m_i\) coordinates.
On the left these are columns of the invertible initial \(b\)-level section, so one can select that many independent rows there.
On the right the selected rows of the final \(b\)-level section are independent and admit that many columns.
Their relative positions are fixed, and the final section is the initial one transformed entrywise by \(\alpha^{-(n-b)}\).
The same relative column choice works for every \(n\), with the same value by invariance of \(v\) on the elimination pivots.
Both restricted factors are lower block triangular, each with \(n-b\) full levels in addition to its boundary minor.
This includes empty boundaries and \(b=0\).
The permutation has value zero since \(v(-1)=0\).
Multiplying the two restrictions and the permutation gives precisely the full submatrix in (8), of size \(nk-\sum_i m_i\).
Its value has slope \(\widehat\nu(D)\), so (1) precludes a negative slope and a negative slope alone gives an actual negative minor for large \(n\).

At a successor step the ordered convex cosets and their ordered fibers give exactly the asserted supports.
Conjugation preserves the inner order and value, and the new factors have unit coefficients.
At a limit stage one earlier subgroup \(H\) contains all the finitely many least degrees from \(D,D^{-1}\).
Every omitted term is above all of \(H\), and multiplying such a degree on either side by an element of \(H\) or by another omitted degree keeps it above \(H\).
Restriction therefore preserves both inverse identities without requiring \(H\) normal in the union.
The error after multiplication by \(D_H^{-1}\) is strictly positive in degree, so (4) preserves the value.
The trivial subgroup gives the base case.

### Truncation, order change and descent

The proposed bound \(T\) ensures that \(D^{-1}(P-D)\) has strictly positive degrees, so (4) gives the truncation with the same value.
The finitely generated subgroup \(A\) of the reals is free abelian since it is torsion-free.
Its trivial case already gives a matrix over \(S\).
For nonzero \(A\), the monoid bounds for products and geometric inverses follow after removing least terms.
In a sum with cancellation, the partial sum first reaching the gap \(a\) lies in the interval from \(a\) to \(a\) plus the largest generator.
Only finitely many monoid elements lie in that interval.
Their positive excesses, together with the original generators, suffice after shifting to the true minimum.
The zero gap and singleton supports require no additional generators.

Only finitely many positive generators are needed throughout elimination.
Rational approximation followed by primitive rescaling makes a character strictly positive on all of them, with any primitive coordinate sufficient for an empty list.
A lift of one and a basis of the kernel give the lexicographic order, with the successive tails forming a finite convex chain.
Every intermediate series retains its least degree because its support lies in the same translate of a positive monoid.
The finite coefficient sums in all the identities, including both inverse products, are unchanged.
Thus elimination gives the same fullness and value, and part 1 proves (2) for the second class.

Under the separate unit hypothesis, every chosen lift and every word in these lifts has value zero.
At each cyclic step a selected entry is the part of a single previous entry at one quotient degree, multiplied on either side by powers of the chosen word.
These operations translate labels injectively and preserve finiteness of the remaining supports.
After all basis directions have been removed, each nonzero entry therefore retains exactly one original term with the two factors allowed in (3).
This reasoning starts equally well at any finite truncation preserving fullness and value.
No matrix inequality on an inner ring is needed for this conditional descent.

### Sources and limits

I accept the Malcev–Neumann theorem for commutative coefficients and a two-sided order at the [Cohn, Theorem 4.1 inspection in DR97 U005](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification).
The ordinary complex series suffice for the word count.
I checked the division-ring conventions and determinant in Cohn, Cambridge 2006, pp. xvi–xvii and 494, and the decomposition into a finite direct sum of cyclic groups in Hungerford, II.2.1, p. 76.
I accept those inputs at these scopes.
The exception for the abelianization of \(\mathrm{GL}_2(\mathbb F_2)\) in Cohn does not affect the determinant computation.
Oki, arXiv:1907.04512v2, Proposition 3.8, p. 18 applies to the discrete valuation by order in \(u\) and supplies the comparison for (5).
The value on leading coefficients is a separate homomorphism, and the proof of (5) here supplies the needed existence directly.
I found no missing source for the steps used and did not re-audit the original external proofs.
This review covers the specified v1 candidate only and makes no decision about a successor or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0621_v1.md#decision-initial) | The open decision of 2026-12-14T15:20 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0621_v1.md#statement) | Both classes in (2) under (1), the series conventions and the counterexample to unrestricted descent with (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0621_v1.md#argument) | Whole proof of (4)–(8), boundary choices, transfinite iteration, truncation, monoid bounds, change of order and the effect of retaining the separate unit hypothesis in descent. |
| [Finding](#finding) | [C517 v1](../../claims/Yin_C_A0517_v1.md#statement) | Well-ordered products, finite convolution and the division-ring determinant conventions also checked in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C526 v1](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Positive inverse coefficients and containment of the monoid as in [R469](Yin_R_A0469_v1.md#finding), with finite word counts checked above. |
| [Finding](#finding) | [DR97 U005](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Cohn, Theorem 4.1 for the ordinary complex series used in the support argument. |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=518) | Section 7.10, p. 494 and pp. xvi–xvii for division rings, elementary transformations and signs. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the finitely generated torsion-free degree group and the split character kernel. |
| [Finding](#finding) | [Oki23](../../literature/pdf/Oki23.pdf#page=18) | Proposition 3.8 of arXiv v2 for the Smith–McMillan form with the order valuation. |
| [Finding](#finding) | [C514 v1](../../claims/Yin_C_A0514_v1.md#orders-of-the-degrees) | Finite strict sign preservation by a primitive character as in [R457](Yin_R_A0457_v1.md#finding). |
