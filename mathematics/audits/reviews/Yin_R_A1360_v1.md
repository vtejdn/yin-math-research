---
author: Yin
---
# The dimension bound for the regular trace

## Finding

At 2026-12-23T11:50 UTC I independently checked both parts of [C1403 v1](../../claims/Yin_C_A1403_v1.md#decision-initial), including the numerical specializations and the interfaces of the proof.
I worked in a separate agent context for Yin and took no part in developing the argument.
I received the fixed proposal through its initial decision and consulted its mathematical prerequisites and the review rules without proposer discussions, defenses or prior findings on this submission.
The proof establishes (1)–(2) and the graph conclusions as stated.
The least denominator for finite support is bounded on both sides by divisibility, with equality to \(d\) left open in general.

### Extension and prime powers

The relative group at each positive step is a module over the absolute ring.
After excision to a disk the action of a class vanishing on the boundary is zero, since evaluation at a boundary point detects the entire absolute class on the disk.
This proves the square-zero assertion and gives nilpotence by induction on the skeleta.
On an attaching sphere the restricted fiber is the normalized regular representation, including at both ends of a one-cell.
The reduced ideal on a connected sphere is square zero, so the attaching idempotent equals the constant one.
The lift polynomial preserves the old value and its idempotence defect is divisible by the square of the old defect.
These checks give existence and uniqueness, including compatibility under restriction to smaller stabilizers.

Localization introduces no obstruction from torsion since the possible odd-step obstruction takes values in a free localized module.
On the doubled cell the Newton operation acts on the representation factor by the power map and on each Bott factor by \(k\), giving (3) on the relative group before passage to its image.
For \(k\equiv1\bmod d\), the difference \(k^j-\psi^k\) therefore removes every relative error.
At primes outside \(d\) one can choose \(k\) divisible by the prime.
At odd primes dividing \(d\), and at two when \(4\mid d\), the binomial valuation in the proof gives a total cost of \((m+1)v_p(d)+v_p(m!)\), including the vertex cost.

When \(v_2(d)=1\), the power map on stabilizer characters is idempotent for the chosen \(k\).
Inversion pairs the elements other than the identity and the involutions, so in even order the numerator of each coefficient of \(h\) is even.
Odd orders need no cancellation.
On a relative summand in dimension \(2j>0\) the operation \(T=\psi^k\) satisfies \(T^2=k^jT\), while \(T^2-k^jT\) acts by an odd unit on \(h\).
This proves integrality of \(h\) at two.
An involution acts on the \(d\) letters by \(d/2\) transpositions, so the sign projection removes precisely the unwanted part of \(h\).

### The sign class

Coning a representative attaching map requires only finitely many old simplices by compactness, and a new fixed vertex increases dimension by at most one.
The ordering separates the translates of a lifted face inside each simplex.
Thus each component of a star intersection downstairs corresponds to a single face orbit, and its inverse image is the union of disjoint translates of a lifted open star.
The restricted signs agree on its stabilizer.
This justifies equivariance of the pairwise identifications and the interpretation of their triple products as the indicated simplicial and Čech cocycle.

For the universal face system, solutions of the extension equation differ by coboundaries of vertex functions.
Such functions extend from every face, giving uniform restriction of the averages, including the unique choice on the empty face.
The new first face contributes the identity and the others cancel the averaged boundary.
Truncation at \(2m+1\) preserves the vanishing in degrees \(2,4,\dots,2m\).
The map defined by the face labels lands in this odd skeleton since \(n\le 2m+1\).

On the even skeleton the period divides two, and Theorem A with half-dimension \(m+1\) gives the claimed divisor of \(2^{m+v_2(m!)}\) for the index.
The distinction between two changes of transition functions is essential.
The first realizes the prescribed signs on the even skeleton using circle scalars.
The second uses only signs after pullback, so the tensor square still comes from the odd skeleton.
The line defects cancel because signs are their own inverses.
The ordinary rational Chern character then gives the square \(a^2\), and the sum of any two normalized roots is invertible modulo the nilpotent ideal and hence invertible.
Consequently Bézout applies to a single rational class even when no representative has degree equal to the index.
Including the division by two in the sign projection gives \(1+m+v_2(m!)\) at two.
This also works for \(m=0\), when the Brauer class on the two-skeleton vanishes.
The localized bounds give the integral image assertion, with no choice of torsion splitting.

### Trace and ranks

The correspondence of sections restricts to the closed skeleton by scalar extension.
For an open ideal its essential submodule consists of sections supported there in the sense of extension by zero.
One can restrict to this submodule in the zero-operator cycle by taking continuous paths of sections whose initial value lies in it.
The ideal acts by compact operators on that path module, as is seen by cutting down with an approximate identity of the ideal.
This verifies the required naturality even without a complementary submodule.
The full crossed product preserves the skeletal extension, and the nuclear cell ideals and successive nuclear quotients give exactness after tensoring with a factor.

In the orbit corner a minimal projection in the \(\rho\)-block has identity coefficient \(\dim\rho/|F|\) by the regular trace.
After the coaction the factor trace retains that coefficient, which the summed matrix trace on the \(\pi\)-block multiplies by \(\dim\pi\).
Tensoring \(\pi\) with the regular representation gives \(\dim\pi\) copies of the regular representation, so the descent multiplicity divided by \(|F|\) agrees.
Suspension preserves this comparison, with zero odd-cell contribution to degree zero.
Exactness therefore makes one additional power of the difference vanish at each skeletal step.
Commutativity and idempotence give equality of the two operations since the difference equals its cube.

The coaction on the cutoff projection puts the reduced group unitaries in the extra variable.
The other pairing uses the counit on the full algebra after descent, so associativity gives the cap action for \(I_X\).
These conventions require no global order bound beyond the isotropy hypothesis on \(X\).
The integer index of the integral multiple gives (2), and the bound is uniform on the finite subcomplexes of the model.
For \(d=1\) it gives integrality in every dimension.
The substitutions \(m=1,2\) give \(d^2\) and \(d^3\gcd(2,d)\), respectively.

The small orbit has diameter at most \(4\delta+2\), and bounded valence and freeness bound every finite subgroup order.
The four-point estimate with \(r>8\delta+10\) bounds distances to the old neighbors by \(\max\{a,R-a\}+2\delta\le R\) and bounds the new height by \(r-1\).
Freeness makes transport unambiguous.
Each new point is close to the entire old orbit, so applying the estimate again to the other replacements gives a simplex together with the old orbit.
Contiguity and the final cone contract every finite subcomplex in the fixed set, sufficient by the CW criterion.
The assembly and projection inputs apply without cocompactness, with trivial multiplier and rank bounded by the number of columns.
The zero-column case has rank zero.
Finite subgroup averages force every common denominator to be divisible by \(d\).

### Source scope

I found the cited inputs adequate at their stated scopes.
I checked the Lück–Oliver statements and Bott convention, the period and index formulation of Antieau–Williams, and the coefficient, product and coaction formulas of Antonini–Azzali–Skandalis against the cited passages.
I also checked [Land, Lemma 2.1](../../literature/pdf/Lan15.pdf#page=3), [Proposition 4.2](../../literature/pdf/Lan15.pdf#page=6) and [Proposition 4.7](../../literature/pdf/Lan15.pdf#page=9) for the descent and counit interfaces.
The free-action Morita comparison in that paper is unnecessary here.
I used the established project inputs at the interfaces below and did not re-audit their complete proofs or the general external theorems.
This finding concerns the Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1403_v1.md#statement) | Both parts in every dimension, (1)–(2), low-dimensional examples and the finite-support limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1403_v1.md#argument) | Whole proof, including relative operations, sign gluing, trace identification, fixed sets and rank bounds. |
| [Finding](#finding) | [LO01](../literature/LO01/readme.md#yin) | Definition 3.1, Theorem 3.2, Lemma 3.4 and Theorem 3.12 for finite proper pairs and the Bott generator. |
| [Finding](#finding) | [LO01b](../literature/LO01b/readme.md#yin) | Theorem 5.5 for the trivial group on the finite odd skeleton. |
| [Finding](#finding) | [AW21](../literature/AW21/readme.md#yin) | Theorem A and §2 for the greatest common divisor of degrees on the even skeleton. |
| [Finding](#finding) | [AAS20](../literature/AAS20/readme.md#yin) | Sections 2–3 through Proposition 3.3 for real coefficients, centrality, full descent and coaction. |
| [Finding](#finding) | [C1171](../../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) | Section modules, orbit corners, the two cutoff pairings in (5) and the colimit convention. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | The full descent description of dual Green–Julg used for (6). |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Small finite orbit and ordinary assembly surjectivity for the graph action. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Equations (1)–(2) for common exponential decay and a reduced projection with the required rank. |
