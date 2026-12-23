---
author: Yin
---
# Independent review of the trinomial bound on a dihedral cover

## Finding

On 2026-12-23T22:53 UTC an isolated agent outside proof development checked the complete [initial submission](../../claims/Yin_C_A1497_v1.md#decision-initial) and the prerequisite arguments at their uses.
The reviewer received no development discussion, author defense or earlier verdict on this submission.
The proof establishes (1) for every stated \(m\) and all three nonzero complex coefficients, including the consequences for injectivity, Gaussian integers and ambient groups.

### Reduction and scores

Right multiplication by a label inverse preserves singular law by unitary conjugacy of the squared absolute value.
The translated labels contain that inverse and recover the original generators.
Restriction to the normalized subgroup preserves the trace at the identity.
Surjectivity requires a reflection and after normalization the two reflecting images must generate, so their product generates the rotations.
For \(m=2\) the quotient is abelian of order four.
In the invariant case, composing the rotation average with a functional nonzero on its image gives a nonzero invariant character on \(K\).
In [C1492 (4)](../../claims/Yin_C_A1492_v1.md#passing-to-a-cyclic-character) the trivial multiplier gives additivity by reindexing the rotation cosets and invariance gives the original restriction.
This works on the rotation preimage without any condition on its generators.
Its index is two, so both abelian cases meet the first-bound clause of C1495.

Otherwise \(R=C_{yx}\) has no nonzero fixed vector, hence \((xy)^m\) and \((yx)^m\) have zero class.
Killing the three relators leaves at most the \(m\) rotation powers and their translates by a reflection.
Thus the relators normally generate \(K\) in \(G\) and at least one square class survives.
Finite generation follows by inserting representatives of the finitely many cosets between successive letters in a word for an element of \(K\).
The chosen rational injection therefore detects every nonzero class.
The successive starting cosets are represented by \((yx)^j g\) and \(x(yx)^j g\), giving exactly the two stated vectors by reverse composition of the conjugations.
Each nonzero family has zero sum and no zero entry.
The connected cycle admits only the two tours as permutation cycles longer than two.
A positive transposition beats either tour, and loops improve any negative transposition.
If one family vanishes, all positive edges are simultaneously forced and the disjoint optional edges against loops have nontrivial square returns.

### Ties and the logarithm

For \(2l\) positive edges an alternating equality gives the common \(Z\) since \(fC_g\) is injective.
The two expressions for \(XZ\) have exponents \(1-l,\ldots,0\) on \(U\) and \(1-l,\ldots,0\) on \(W\), respectively.
They equal \(R^{1-l}Z\) and \(R^{-l}Z\), forcing a fixed vector with positive score.
Interchanging the generators preserves the zero fixed space.
The finite potential argument in C1493 applies to the actual edge scores since switching along a directed cycle of total length zero preserves optimality.
Thus scores on allowed transpositions are \(h_i+h_j\), and tight loops have \(h_i=0\).
Two such loops at even distance would give the excluded equality.
On a path with adjacent edges each endpoint needs a loop, since a forced endpoint transposition blocks the next edge.
This leaves just the two endpoints, at odd distance, including the optional single-edge case.

The alternating choices visit the even columns in increasing order and then the odd columns in decreasing order before closing a single cycle.
Each leg has the same palindromic word \(x(y^{-1}x)^l\), so left multiplication gives the stated square, including \(l=0\).
If it were trivial then with \(u=y^{-1}x\) torsion-freeness would imply \(x=u^{-l}\) and \(y=u^{-l-1}\), impossible in view of the noncyclic quotient.
The same check applies starting with \(y\).

I checked [C1496](../../claims/Yin_C_A1496_v1.md#argument) directly at its initial revision for this scalar application.
The loops supply a matching, induction multiplies the regular trace by \(2m\), and the row minus column level is the edge score minus the two potentials.
Right translation shifts both levels equally, as required by [C1418](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
The regularized logarithms after subtracting the common size times \(\log t\) decrease under a bounded upper majorant, allowing the extended logarithm.
For each cycle the identity pivots multiply successive weights with the later one on the left.
[C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives zero shear cost and [C1491 v2](../../claims/Yin_C_A1491_v2.md#extreme-products) evaluates the resulting binomial since every nonidentity return has infinite order.
Choosing a matching of larger absolute coefficient product on each cycle and including the forced entries gives \(2m\) coefficients whose log moduli sum to at least \(2m\log\min(|a|,|b|,|c|)\).
This finite bound excludes a nonzero kernel, and each nonzero Gaussian integer has modulus at least one.

The cited project arguments cover all substantive inputs at these interfaces.
I found no missing source at this scope and did not re-audit the underlying literature or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1497_v1.md#statement) | All dihedral orders, the coefficient bound and its injectivity, integral and ambient consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1497_v1.md#argument) | Full proof including the invariant case, both square families, all path choices, return words and logarithmic normalization. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-initial) | Induced comparison and nonidentity cycle evaluation for this scalar on the normal cover of degree \(2m\). |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | First bound for the abelian quotients of orders four and two. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Formula (4) for a rotation-invariant character with trivial multiplier. |
| [Finding](#finding) | [C1493](../../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite potentials with equality exactly on the optimal union. |
