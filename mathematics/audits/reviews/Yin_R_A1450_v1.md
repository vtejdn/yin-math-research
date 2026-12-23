---
author: Yin
---
# An odd abelian cover and the cyclic gap criterion for trinomials

## Finding

At 2026-12-23T22:33 UTC I independently checked the full [C1492 v1 proposal](../../claims/Yin_C_A1492_v1.md#decision-initial) dated 2026-12-23T22:30 UTC.
I worked in a separate context, took no part in development and received only the fixed proposal, its required mathematical inputs, neutral standards and the review instructions.
I saw no proposer discussion, defense or earlier finding on this proposal.
The argument establishes (1) and (3) under their stated hypotheses, including the asserted choice of unit at odd order.
The proposal has no separate numerical examples.
This finding concerns the claim and its cited interfaces only.

### Characters and coincidences

Inserting representatives between letters gives finitely many generators for \(N\), so \(\operatorname{Hom}(N,\mathbb C)\) is the complexification of a finite-dimensional rational space.
Inner conjugations by \(N\) act trivially.
Each finite order operator splits into eigenspaces over \(\mathbb C\), preserved by the others, so a nonzero common eigenspace exists.
The simultaneous equations have the same rank over the field of character values as over \(\mathbb C\).
If \(f\ne g\) in the cyclotomic argument, an irreducible factor of the reduction of \(f\) would also divide the reduction of \(g\), impossible since \(p\nmid d\) makes \(X^d-1\) squarefree.
Thus each unit power is realized by a field automorphism applied to a nonzero eigenvector chosen over that field.

In the first summand of the cocycle expansion the substitution \(w=\bar h v\) gives \(\lambda(s_v)^{-1}=\lambda(h)\lambda(s_w)^{-1}\).
For \(n\in N\) the weight cancels the conjugation factor in every summand.
Hence (4) gives a nonzero real or imaginary component on \(H\), yielding a nontrivial translation action.
Three coincident residues force \(d=1\).
With exactly two coincident residues, translation by the inverse of the exceptional label preserves generation because the original set contains \(1\).
The common translated residue therefore generates, and changing its coordinate preserves \(H\).
These are precisely the cases of [C1491 v2 (2)](../../claims/Yin_C_A1491_v2.md#statement), whose two-coefficient minimum suffices.

### Distinct residues

The difference of \(D\) and a multiple of \(\lambda-1\) satisfies (4).
Vanishing on the generators forces vanishing also on their inverses and products, contradicting the restriction to \(N\).
This proves the required independence of the three score vectors.
In \(F(t_i g)\) the term depending on \(i\) is exactly \(\operatorname{Re}(v_i\lambda(g))\).
The induced entries lie in \(H\), a countable group, and simultaneous right translation by \(H\) adds the same constant to every level.
The column maximum bounds every incident row level, as required by [C1418 (3)](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
The proof of that comparison uses the invariant order of sites with random tie breaks and the injective stack in [C1414 (1)](../../claims/Yin_C_A1414_v1.md#distances), so no group order is needed.

At the angular threshold the unique long gap decreases by \(3/4\) from at most \(\lceil d/2\rceil\).
The other two start at most \(\lfloor d/2\rfloor-1\) and gain only \(3/8\) each.
All cuts stay between their original samples.
There is no closed semicircle containing all three normals, so no nonzero direction of recession.
The positive combination of adjacent normals forces equality on both supporting lines at a maximizer.
Complex conjugation converts this dot product to the stated real part.
The three shifted intervals cover all rows disjointly, making the retained Gram diagonal with \(|a_i|^2\) repeated \(L_i\) times.

The summed matrix trace counts \(d\) translates of the same regular diagonal.
After subtracting \(d\log t\), the integrand \(\log(s^2+1/t)\) decreases to \(2\log s\) with upper bound \(\log(1+\|T\|^2)\) for \(t\ge1\).
Dividing both sides by two gives (3), and the finite lower bound excludes a kernel by faithfulness.
The weights sum to \(d\), so (3) implies (1), giving the integral case.
Right multiplication by a unitary and passage to the normalized subgroup preserve the singular law by conjugation and the regular coset decomposition.

### The odd order count

A unit difference gives the two arcs of lengths \((d\pm1)/2\) before the third point subdivides one.
Otherwise a prime common to two difference gcds would divide both generating residues.
Thus the median \(g\) is at least five and the largest gcd divides \(o=d/g\), giving \(o>g\).
The lifts of \(h_0\) are units modulo \(o\) and permute the \(g\) indices for the third point because \((b,g)=1\).
The target interval has length \((g-g/o)/2>(g-1)/2\) in steps and lies inside \((0,d)\) in residue coordinates.
Each remaining prime excludes one congruence class of indices.
For \(l=0,1\) the lower bounds are at least \(2\) and \(1/3\), respectively.
For \(l\ge2\) the product of the distinct \(p-1\) is at least \(2\cdot4^{l-1}\), so even after all counting errors the lower bound is at least \(4^{l-1}-2^l+1/2>0\).
For the resulting third point \(B\), both \(B-(d-g)/2\) and \(d-B\) are strictly below \(d/2\).
Translation preserves the gaps and \(d\) divides \(|Q|\), completing the odd cover implication.

### Source scope

I checked Hungerford, *Algebra* (Hun74, Springer GTM 73), [Lemma III.6.11, pp. 162–163](../../literature/pdf/Hun74.pdf#page=188) for primitive products over \(\mathbb Z\), and [Theorem V.8.1 and Proposition V.8.3, pp. 297–300](../../literature/pdf/Hun74.pdf#page=323) for the action on primitive roots over \(\mathbb Q\) and the reduction argument also given locally.
For monic rational factors of \(X^d-1\), clearing denominators to get primitive integral factors yields a primitive product, so the resulting leading coefficients are units.
[Corollary III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158) gives exactly one simultaneous class modulo the product for each nonempty subfamily of distinct primes.
I accept these textbook inputs at the specified scope.
I checked the cited project proofs at their uses, including [C1491 v2's cyclic reduction](../../claims/Yin_C_A1491_v2.md#the-cyclic-quotient), and relied on the established determinant properties in [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and scalar comparison in [C1425](../../claims/Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup).
I found no unresolved source dependency in this use and did not re-audit the underlying determinant literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1492_v1.md#statement) | Both bounds, the unit choice, coincident cases, injectivity, integral coefficients and ambient groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1492_v1.md#argument) | Entire proof from the character and cocycle construction through the induced trace comparison, angular selection and odd order count. |
| [Finding](#finding) | [C1418 v1](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level deletion (3) for the induced matrix over the kernel of the cyclic quotient. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Cyclic trinomial estimate (2) for the translated generators including degree one. |
