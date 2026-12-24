---
author: Yin
---
# Three orders in a marked motion image

## Finding

At 2026-12-24T18:03 UTC I independently checked the full statement and argument of [C1732 at its initial decision](../../claims/Yin_C_A1732_v1.md#decision-initial).
I was the reviewing agent in a separate context and had no role in developing the proof.
I received the fixed proposal, its mathematical prerequisites and the applicable rules, without development dialogue, defenses or prior findings on the proposal.
The proof passes, including the cocycle criterion and the assertions about the explicit target.
The exclusion for subgroups of index at most five concerns nonzero additive real characters.

### Orders and variation of the action

Replacing every label \(g_i\) by \(g_i a^{-1}\) conjugates each \(g_i^{-1}g_j\) by \(a\).
Changing the order of the pair only inverts it.
For \(Z=Y^{-1}X\), the identity \(x=yz\) gives \(w_z(i)=w_x(i)-w_y(Zi)\), with a gradient on \(x,y\) inducing the same gradient on \(z\).
The permutation order \(k\) equals the linear order because the poles span.
On a cycle of length \(d\), the score for \(g^k\) is \(k/d\) times the cycle sum and is the inner product of its translation with the starting pole.
Thus any nonzero sum forces infinite order and otherwise the order is exactly \(k\).

I extended the two permutations by antipodes and the two lists by negation, formed \(Z\), and summed separately the coefficients of \(1\) and \(\sqrt5-1\) on every cycle.
Here powers in the cycle types denote multiplicity.

| Row | \(X\) | \(Y\) | \(Z\) | Motion orders in label order |
| --- | --- | --- | --- | --- |
| B5 | \(1^2\,4\) | \(2^3\) | \(3^2\) | \(4,2,\infty\) |
| B6 | \(1^2\,4\) | \(1^2\,4\) | \(3^2\) | \(\infty,\infty,3\) |
| B8 | \(2^3\) | \(2\,4\) | \(6\) | \(2,4,6\) |
| B10a and B10b | \(3^2\) | \(6\) | \(6\) | \(3,6,6\) |
| H7 | \(2^6\) | \(6^2\) | \(2\,10\) | \(2,6,10\) |
| H9 | \(2^6\) | \(2\,10\) | \(6^2\) | \(2,10,6\) |
| H10 | \(2^6\) | \(2\,10\) | \(2\,10\) | \(2,10,10\) |

In the displayed representatives the only positive sums are \(1\) on the B5 cycle \((0,1,5)\) of \(Z\) and \(1\) at the B6 fixed points \(0\) of \(X\) and \(2\) of \(Y\).
Their antipodes give the negative sums.
The six unordered lists follow, with B6 and both B10 rows covered for scalars by C1729 because the actual scores obey its cocycle hypothesis.
This leaves precisely the four possible scalar exceptions in (1), each with at most one infinite order.

For fixed \(P\), a gradient pair vanishes on every loop after extension to words in the normalized generators.
In particular all translations on \(\ker P\) vanish by spanning, so the action factors through a finite group and averaging gives a fixed point.
Conversely the fixed point gives a gradient by taking its pairings with the poles.
The resulting injection on cocycle classes is linear for each marking.
The poles are determined by the finite rotation image of C1728, leaving finitely many orientations, numberings and normalizations.
The preimages of the exceptional lines cannot cover a two-dimensional real subspace, and a nonzero class outside them gives infinite image.

### Selection and scalar consequences

The selection in C1728 has exactly the level inequalities needed for the two support arguments and the block comparison in C1501.
Reversing the graph and negating levels handles the other side.
The comparison uses finite index with no degree bound, and the block logarithm retains the integrability hypotheses on coefficients and inverses.
On a union of isolated edges and cycles every edge occurs in a perfect matching, and the level inequalities make precisely these matchings optimal.
Hence C1496 gives a lower bound for the cover degree times the scalar logarithm using one fixed matching when all returns are nonidentity.
Summing over embeddings gives logarithms of absolute nonzero integer norms.
For Gaussian integers conjugation preserves the singular law on the regular basis.

In the reducible case some orthogonal summand has infinite motion image since the full action embeds in the product of the projected images.
A line action extends to the plane.
C1498 gives both annihilator assertions, and the first selection gives the preceding bounds.
For its other selection, write \(a,b,c\) for the normalized labels' original scalar coefficients.
The common edges in columns \(1,2\) have coefficient \(b\), and the four-column cycle has signed difference \(a^2c^2-ab^2c\).
Its vanishing is equivalent to \(W=b^2/(ac)=1\) in C1499.
This condition persists under all embeddings.
In the nonvanishing case C1496 gives the norm bound directly, and at cancellation C1499 (3) bounds the logarithm below by any one fixed coefficient logarithm.
Both give finite ordinary logarithm and injectivity.

If all three orders are infinite, the normalized \(y\) still has infinite order in the full action, even if its projection loses that property.
The relation \((yx)^2=y^3\) makes \(y^3\) central since \(y,yx\) generate.
Some power acts by a nonzero translation \(v\) fixed by every linear part.
The character \(g\mapsto\langle c_g,v\rangle\) takes value \(\|v\|^2\) on that power.
Its three label values are nonconstant, so one sign gives a unique maximum and the index-one selection.

### The marked quotient

The fourth powers translate by \(4e_0,4e_2\), and \(Y^{-1}X\) sends the basis to \((-e_1,e_2,-e_0)\).
The fixed vector in the proposal pairs to \(2\) with \(-e_1-e_2\).
The squares of the linear generators give independent even sign changes, and their underlying transpositions generate \(S_3\).
Thus the linear image has order \(24\) and acts irreducibly by permuting the three simultaneous sign eigenspaces transitively.
Conjugating the translations gives \(4\mathbb Z^3\subseteq L\subseteq\mathbb Z^3\).

For any finite-index \(H\), its intersection with \(L\) has full rank and finite index in \(H\).
A nonzero real character restricts nontrivially and extends from this lattice to a functional fixed by the image of \(H\).
A nonzero vector stabilizer acts faithfully by planar rotations, so it is cyclic of order at most four by the signed permutation orders.
The orbit therefore has at least six members and at most \([M:H]\).
The infinite planar linear image argument of C1498 needs only finite generation here.
It would produce a character at index at most two.
For finite planar linear image and infinite motion image the kernel gives a nonzero translation character.
Normality makes the corresponding fixed space invariant under \(D\), so irreducibility forces the kernel to map trivially into \(D\).
The planar linear image would then surject onto \(D\), giving a cyclic subgroup of order at least twelve, impossible.
These exclusions concern \(M\) alone.

### Sources and limits

The cited project results supply the substantive inputs at the scopes below.
I found no missing source for the new deductions.
I used the accepted cover results at their stated interfaces and did not repeat the underlying cone enumerations or audit Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1732_v1.md#statement) | All order tests, selection and scalar conclusions, exceptions and cocycle dimension criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1732_v1.md#argument) | All eight score rows, cocycle classes, reducible actions, coefficient cases and both exclusions for the explicit marked quotient. |
| [Finding](#finding) | [C1728](../../claims/Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | Pole axes, score kernel, exceptional lines and first selection. |
| [Finding](#finding) | [C1729](../../claims/Yin_C_A1729_v1.md#decision-reviewed-complementary-covers) | Scalar and crossed product conclusions for B6 and both B10 lines, including the embedding argument. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Planar projection, level alternatives, annihilators and the infinite rotation case. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Scalar specialization, return and formula (3) at cancellation. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Optimal matching comparison, nonidentity returns and the signed difference on the four-column cycle. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#consequences-of-the-selection) | Two-sided support argument and homogeneous block bounds used through C1728. |
