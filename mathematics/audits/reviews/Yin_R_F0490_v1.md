---
author: Yin
---

# Independent review of left inverses at repeated sites

## Finding

At 2026-12-16T00:08 UTC an isolated agent outside proof development checked the complete [incidence argument and estimates](../../claims/Yin_C_F0486_v1.md#statement) in the 2026-12-16 candidate.
The reviewer used the statement, proof, necessary inputs and Task scopes without development discussion, proposer defenses or earlier review findings.
The supporting Claims' assessments were consulted only after forming the mathematical findings.
The proof establishes both left inverse assertions with the stated quantifiers.

### Uniformity on finite graphs

Fixing the combinatorial data along a subsequence costs only finitely many choices, including the set defined by the strict threshold \(R/2\).
Only the unit vectors need converge.
Two isolated equations control the vector at their site by (1), and one isolated equation outside \(E\) controls it by the bound \(2/R\) on the inverse.
For each retained component the off-diagonal contributions cancel in pairs in the commutator before passing to the limit, even for divergent weights.
A component with just one support site therefore makes its limit vector an eigenvector there.
Two such colors would contradict (1) evaluated at the two real eigenvalues.

Replacing a monochromatic component by a vertex with its incidences subtracts exactly that component's cycle rank from the full rank.
The support subgraph has rank \(\sum_{r_C\ge2}(r_C-1)-t+c\), and each support site has degree at least \(d-1\) there.
Thus \(t\ge2\) and \(H\ge c+(d-3)t/2\).
For \(H=d-2\) equality forces connectedness, preservation of the full rank, tree components and exactly one single-support component per support site.
For \(d=3\) equality allows more than two support sites.
An intersection of two of their single-support components would add a path with new interior vertices between already connected sites, increasing rank.

In such a tree without exceptional sites, the spectral subspace where \(\lambda Z\le0\) has \(|Z-\lambda I|\ge|\lambda|I\), for either sign of the eigenvalue.
Consequently its projection of \(a\) has norm at most \(\|a\|/2+o(1)\).
The opposite projection satisfies the same bound since \(JZJ=-Z\) and \(Ja-a\to0\).
The possible overlap at zero only increases the sum of squared norms.
This contradicts the nonzero limit of \(a\), including for a singleton tree.
The disjoint trees therefore require at least two distinct exceptional sites.
This proves the required uniform lower bound over all Hermitian assignments of the selected edges.

### Local equations and conditional estimates

In site order the edge maps are the \(d\) coordinate injections and a pair in (1) gives an ordinary row of norm at most \(\sqrt\rho\).
At a new site only the incoming color, if present, needs avoidance.
At a return the used graph has \(\ell+1-h\) sites and \(\ell\) edges.
Cutting at the \(h\) returns gives at most \(h\) trails, allowing each new departure to be from another visited site.
There are at most \(2h\) leaves, so the total excess of degrees over two at vertices of degree at least three is at most \(4h-2\).
Marking these vertices, trail endpoints and the extra centers therefore costs bounded total degree for fixed \(d\).
Every unmarked vertex has two differently colored edges, so every unmarked vertex reached from a center in a single color is adjacent to a marked vertex.
This bounds all local system sizes independently of the ordinary path lengths.

Retaining whole selected color components and testing absence in the full used graph annihilates every omitted used edge in the projected rows.
All centers have every equation.
Elsewhere there are at least two unused colors for \(d\ge4\), or one for \(d=3\) where every visited exceptional site is a center during a local solve.
The rank bound \(H=h\) is valid for the selected subgraph, and at \(h=d-2\) expansion requires at most one exceptional site.
The finite graph estimate thus applies with a common positive constant, including when selected weights are set to zero.
Only the returns and local solves need bounded counts.

Conditioning on all diagonals leaves the centered independent strict uppers with second absolute moment \(1/n\).
Selections use the formal path and diagonals alone, while the local inverse may depend on earlier edge values.
In the expansion estimate the uniform lower bound gives bounded mixed derivatives of the inverse by the inverse and projection identities.
Integrating out \(u\) edges gains \(n^{-u}\) in the squared estimate by the centered mixed differences, offsetting the at most \(n^u\) choices of missing labels up to polynomial factors in length.
For distinct remaining edge sets one can integrate first in an edge of their symmetric difference, since the term involving it is centered in that variable alone.
Ordinary color summation absorbs the polynomial costs since \(\rho<1\).
After this conditional estimate, distinct marked sites contribute the product of their marginal probabilities by diagonal independence.
Summing their labels costs at most \(\Lambda_n^2\) for two marks.
The stopping pairs \((h,q)=(d-1,0),(d-2,2)\) give respectively \(n^{2-d}\) and \(\Lambda_n^2 n^{1-d}\).
The failure indicator is bounded by \(4\|B\|_{\rm HS}^2\), and on success \(\|K_n\|_{\rm HS}\le2\|T\|_{\rm HS}\).
No diagonal moment or off-diagonal truncation enters this estimate.

### Two colors

The larger contraction constant \(\max(\rho,4/R^2)\) is still below one.
Only \(B_{OO}\) needs first-return norm decay.
For fixed length cutoff the truncation error in expected squared Hilbert–Schmidt norm is bounded by a constant times \(n^{-1}\sum_{j,i<l}\mathbb E[|w_{j,il}|^2\mathbf1_{\{|w_{j,il}|>\eta\}}]\), which tends to zero by (L-off) in the Task normalization \(w=\xi/\sqrt n\).
In the truncated fourth trace a connected contributing graph has at least as many edges as vertices.
At equality each of the four paths contains its unique cycle, including the parallel-edge case, so truncation supplies a vanishing factor as \(\eta\downarrow0\).
The geometric tail then removes the length cutoff.
All these bounds allow the diagonal restriction to \(O\).

The expected squared Hilbert–Schmidt bounds for \(B_{OE},B_{EO},B_{EE}\) are respectively \(O(\Lambda_n)\), \(O(\Lambda_n/n)\) and \(O((\Lambda_n^2+\Lambda_n)/n)\).
Indeed \(EO\) requires a return, while \(EE\) without a return requires distinct exceptional labels.
Marking the root gives \(O(\Lambda_n)\) for the squared norm of \(T_E\), alongside \(O(n)\) for \(T_O\).
With \(a_n=1+\Lambda_n=o(\sqrt n)\), eliminating the ordinary rows costs \(O_{\mathbb P}(a_n/\sqrt n)\) in the exceptional Schur correction and leaves an exceptional right side of size \(O_{\mathbb P}(\sqrt{a_n})\).
Back substitution costs \(O_{\mathbb P}(a_n)\) in addition to \(O_{\mathbb P}(\sqrt n)\).
The two inverse norm cutoffs thus give the claimed conclusion with zero extension, including empty blocks.

### Applicability and sources

For the displayed phase family the two-block Gram lower bound is \(64(1-\cos(\pi/d))\), so the sum of squared inverse block norms is at most \(2/[64(1-\cos(\pi/d))]<1/2\) for \(2\le d\le6\).
The two-color extension concerns the allowed growth of the stated exceptional count under the present channel hypotheses.
For five colors \(\Lambda_n\le n\) gives \(O(n^{-2})\) for every allowed diagonal law.
For four colors summability follows if \(\sum_n\Lambda_n^2/n^3<\infty\), whereas the three-color estimate alone includes a nonsummable \(1/n\) term.
These are estimates for the stacked system relevant to the affine and scalar questions.
This review covers neither a deduction of determinant limits nor completion of either Task.

The fixed project inputs supply the nontrivial expansion and first-return estimates and the channel calculation.
The remaining arguments use direct finite-dimensional identities and elementary expectation bounds.
I found no missing substantive source or unresolved proof input for these assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Probability and norm bounds](../../claims/Yin_C_F0486_v1.md#statement) | Channel hypotheses, both probability regimes, zero extension and the phase example. |
| [Finding](#finding) | [Finite graph](../../claims/Yin_C_F0486_v1.md#proof) | All row patterns, uniformity and commutation at limiting support sites. |
| [Finding](#finding) | [Cycle rank](../../claims/Yin_C_F0486_v1.md#incidence) | Incidence inequalities, equality, disjoint trees and signed projections. |
| [Finding](#finding) | [Local solves](../../claims/Yin_C_F0486_v1.md#expand) | Graph restriction, row maps, size, stopping, marked bounds and inversion. |
| [Finding](#finding) | [Two colors](../../claims/Yin_C_F0486_v1.md#two) | First-return restriction, block estimates and both elimination formulas. |
| [Finding](#finding) | [Stacked system](../../claims/Yin_C_F0483_v1.md#statement) | Site ordering, norms and comparison of exceptional sets. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0483_v1.md#proof) | Conditional orthogonality, marked sites and length tails. |
| [Finding](#finding) | [First returns](../../claims/Yin_C_F0483_v1.md#cycle) | Truncation, fourth trace and restriction to ordinary endpoints. |
| [Finding](#finding) | [Two-color construction](../../claims/Yin_C_F0483_v1.md#two) | Root and subsequent choices, stopping and row orientation. |
| [Finding](#finding) | [Channel matrices](../../claims/Yin_C_F0484_v1.md#proof) | Two-dimensional Gram estimate and measurable pair inverses. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0485_v1.md#statement) | Ordinary and local hypotheses, coefficient identity and marked moment estimates. |
| [Finding](#finding) | [Local coefficients](../../claims/Yin_C_F0485_v1.md#proof) | Uniform inverse derivatives and dependence on used edges. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0485_v1.md#center) | Mixed differences, conditional second moments and remaining edge sets. |
| [Finding](#finding) | [Degree count](../../claims/Yin_C_F0485_v1.md#count) | Trail counts, restoration multiplicities and exceptional labels. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and averaged off-diagonal Lindeberg condition. |
| [Finding](#finding) | [Affine question](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the left inverse estimates for the affine application. |
| [Finding](#finding) | [Scalar question](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scope of the left inverse estimates for the polynomial application. |
