---
author: Yin
---
# Logarithmic limits on a fixed sequence of cubic bases

## Finding

On 2026-12-23T21:43 UTC an independent agent outside proof development checked the complete [C1485 v1 proposal](../../claims/Yin_C_A1485_v1.md#decision-initial) of 21:40 UTC.
The isolated review began with the proposal and used its mathematical prerequisites, including C1484 v1 through its initial decision of 21:37 UTC, and standard references for the steps below.
No development discussion, author defense or earlier review of this proposal was supplied or used.

**The proof establishes all three assertions**, including the endpoints and the fixed set of eligible edges.
I checked the required parts of C1484 directly because its initial decision was open.
I used C1222 and C1483 at the scopes below without reauditing the construction of the universal group or the entire pencil theorem.
The result concerns growing sizes and gives no conclusion about divergence for a single matrix.

### The ordinary determinant

For the reflection graphs the strictly increasing maximum rules out a nonempty reduced word over the integers.
The entry bound \(5^h+1<2^k\) keeps those words nontrivial modulo \(2^k\) through length \(h\).
The determinant distinguishes the sides, and the successive elementary abelian kernels give a two-group of size at most \(2^{9k}\).
A nontrivial adjacency kernel over \(\mathbb F_2\) would have an odd number of nonzero vectors, forcing a translation-fixed vector among them.
The only candidate is the all-ones vector, fixed by the cubic adjacency itself, so the starting determinant is odd.

The row arithmetic-geometric means use each column three times and give capacity \(3^s\).
Positive capacity excludes a missing variable and makes \(\inf_{t>0} R(t)/t\) positive at fixed positive remaining coordinates.
The restriction to a line in the zero argument is nonzero as a polynomial, with an isolated zero and a small closed disk in the domain.
Uniform convergence gives the strict boundary inequality for [DLM26, §1.10(iv), Rouché's theorem](https://dlmf.nist.gov/1.10.iv).
This justifies both boundary specializations and the leading coefficient limit.
Nonnegative coefficients ensure the degree seen at a positive point is the full degree.
When the other arguments lie in the upper half plane, the leading coefficient stays nonzero by the limit argument.
All roots then lie in the closed lower half plane, so the logarithmic derivative has strictly negative imaginary part in the upper half plane.
For \(R(0)=0\) the quotient at zero gives the required bound, and for degree one the quotient at infinity gives it.
Otherwise the proposed test point bounds the infimum by \(R'(0)(d/(d-1))^{d-1}\), at most \(9R'(0)/4\).
The coefficient step preserves homogeneity of degree equal to the remaining variable count and never raises any variable degree.
Iteration through the constant gives the permanent bound \((4/3)^s\).

Distinct matchings leave an independent sign to the first power, whereas each diagonal pair contributes one.
Thus the best signed determinant has absolute value at least \(\exp(s\lambda)\).
The two sheet subspaces have equal dimension, so the new normalized logarithm is the arithmetic mean of the old and signed ones.
A disconnected double cover of a connected graph gives a section, hence row and column signs, impossible while the old value is below \(\lambda\).
The initial integer determinant bounds the deficit by \(\lambda\), so halving until (2) increases the size by at most a polynomial factor in \(h\).
Projection preserves nonbacktracking and therefore the girth lower bound.

### Joining and switching

The side-preserving translations and coordinate permutations in C1484 give equal inverse entries at edges.
The diagonal product with the biadjacency gives \(1/3\), changed to \(1/2\) by deleting the edge.
The degree completion matrix represents fourteen edges counting multiplicities, and expansion gives determinant \(9\) and first principal cofactor zero.
The fourteen separate substitutions thus have Schur complement \(-D_0/2\), with determinant of absolute value \(9/32\) and the same zero in the inverse.
Each connection across a substituted edge costs at least \((g-1)+2\) steps.
This controls both cycles crossing a substitution and the distance between the two deficient vertices of \(Z_g\).

The two subdivisions create four deficiencies on each side in total.
Pairing them across the components uses four copies of \(Z_g\), so simplicity, connectivity and girth follow from the fresh vertices and the distance bound.
Even when the chosen edge is nonidentity, each new path vertex reaches an old endpoint along identity edges.
An identity edge stays an identity path, and the four copies connect the two identity subgraphs.
Every generator occurrence survives, so identity paths to the ends of its edge realize that generator at a common vertex and the regular cover is connected.
Eliminating the copies changes no old entry.
In each path \(y_2=-ax\) and \(y_1=-y_2=ax\) recover the old label with its original orientation.
All pivots are boundedly invertible, and the unit triangular operations have zero logarithm by [C1483's matrix comparison](../../claims/Yin_C_A1483_v1.md#matrix-comparison).
Only four copies contribute to the logarithm, giving (5) with the upper bound from \(\|Z_g\|\le3\).
This calculation applies equally to the ordinary base and every chosen labeling.

### Sizes, endpoints and the universal bound

The profile \(1_{(0,1)}\) used with C1222 has integral one.
Its pencil has \(D=n\lceil L\rceil\), \(M/(DL)=O(L^{-\eta})\) and determinant of modulus one at all letters equal to one.
C1483 retains the extra generator pairs and the same pivot logarithms in both choices.
The reflection replacements give \(l_g=O(L^{a\kappa})\), hence \(M\le n_L=O(ML^{a\kappa})=O(DL^{1-\eta/2})\).
The list convergence gives a negative part of integral \(DL(1+o(1))\) for the pencil logarithm in the summed trace.
Its positive part costs at most \(M\log3\), and the common pivot corrections cost \(O(n_L)\).
Thus the restored loss is \(W_L\sim DL\) and the connected specialization has exactly the finite base logarithm.

The bipartite tree ball through radius \(\lfloor(h-1)/2\rfloor\) gives \(s_L\gg 2^{h/2}\).
Choosing \(b\) first and then \(\kappa\) gives \(d_g=o(s_L)\) and \(s_L\le L^{1/2}\) simultaneously.
In (8) both the rounding error \(O(s_L+d_g)\) and \(K(n_L+d_g)\) are negligible compared with \(KDL^{1-\eta/4}\).
The same bounds with the norm estimate give \(a_L\to\lambda\) by (7).
Only \(O(KM)\) positions can carry nonidentity labels, even after repeated subdivisions.
Since \(M\le n_L\), their proportion is \(O(L^{-\eta/4})\).
Polynomial growth of \(N\) yields both a fixed power saving in \(N\) and the stated logarithmic girth.
The choices are independent of the target, and the exact sum formula gives all \(K+1\) terms, with positive spacing asymptotic to \(L^{-1+\eta/4}\) and total range asymptotic to \(L^{\eta/4}\).
The largest term tends to \(\lambda\), the smallest tends to \(-\infty\), and each fixed finite target below \(\lambda\) eventually lies between them.

The two blocks of the absolute adjacency have equal singular laws in the summed trace.
Below the base girth exactly the walks reducing to the empty walk close, irrespective of labels.
On the common compact spectral interval this gives weak convergence.
In C1484 the branch equation gives \(t=1/r-2r\), and differentiating \(-\log r-\frac12\log(1+r^2)\) with respect to \(t\) gives \(r/(1+r^2)\).
The normalization at infinity and \(r\to1/\sqrt2\) at zero give the tree integral \(\lambda\) and exclude an atom at zero.
Consequently the zero masses tend to zero.
At each fixed truncation \(\epsilon\) the correction for omitting zero tends to zero before \(\epsilon\) decreases, proving the upper bound also for singular labelings.

### Source scope

I checked [Gur08, arXiv v2, pp. 9–10, (17)](../../literature/pdf/Gur08--arxiv-v2.pdf#page=10), [Lemma 3.2, pp. 14–15](../../literature/pdf/Gur08--arxiv-v2.pdf#page=14) and [Theorem 4.10, pp. 19–20](../../literature/pdf/Gur08--arxiv-v2.pdf#page=19).
The row and column sums are three, and homogeneity rotates the right half plane into the upper half plane.
Only the derivative inequality is needed, with the linear case handled directly.
The proposal proves the required specialization locally.

The signed second moment also has a standard attribution absent from the proposal.
[R. M. Karp, *An introduction to randomized algorithms*, Discrete Applied Mathematics 34 (1991), §8.1.2, p. 188](https://student.cs.uwaterloo.ca/~cs466/Old_courses/F06/Karp.pdf#page=24) attributes precisely this identity for independent signs on a zero-one matrix to Godsil and Gutman.
This secondary reference identifies the calculation already proved in the proposal.
I checked the statement of Rouché's theorem and its application above, without auditing its textbook proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1485 statement](../../claims/Yin_C_A1485_v1.md#statement) | All quantifiers, fixed alphabet, group and sparse sets, ordinary determinant, connected invertible covers, progression, endpoints, moments and upper bound. |
| [Finding](#finding) | [C1485 argument](../../claims/Yin_C_A1485_v1.md#argument) | Entire proof through (8) and the final limiting argument, including the capacity proof, signed lifts, joining, switching and normalization. |
| [Finding](#finding) | [C1484 initial decision](../../claims/Yin_C_A1484_v1.md#decision-initial) | Fixed proposal used for the reflection graphs, the unit step profile and the tree law. |
| [Finding](#finding) | [C1484 argument](../../claims/Yin_C_A1484_v1.md#argument) | Direct checks of the reflection construction, specialized sizes and logarithms, connected specialization, tree integral, moments and omitted-zero bound. |
| [Finding](#finding) | [C1483 cubic covers](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Graph conventions, identity paths, degree completion, edge replacement, invertibility and logarithms under elimination. |
| [Finding](#finding) | [C1222 prescribed depths](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed finitely presented torsion-free choice, sparse invertible pencil, unit step, normalization, sizes and commuting specialization. |
