---
author: Yin
---
# Independent review of the matching of leading terms

## Finding

At 2026-12-23T13:46 UTC I independently checked the full statement and argument of [C1418 v1 through its initial decision](../../claims/Yin_C_A1418_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development, with the fixed proposal, the prerequisites at the scopes below, the review rules and standard references.
I saw no development dialogue, author defense or prior verdict on the proposal.
The proof establishes (1), (2) and the stated consequences, including the version assuming right-orderability only for the closed path groups.
The introduction should allow retention of the entire edge set, as a square with just one edge already shows.
The formal statement allows this case.

### Ordered deletion

Right cosets of the generated subgroup are invariant for left convolution and the regular trace is read in the identity coset.
For row deletion the smaller Gram is bounded above by the larger one.
If its spectral projection above a threshold had greater trace, its range would meet the low space of the larger Gram nontrivially, contradicting the quadratic form comparison.
This orders the integrals of the increasing regularized logarithm.
Polar decomposition gives the same positive spectral masses for the adjoint, and the extra zeros contribute nothing.

For (3) the invariant comparisons and independent tie breaks give a right-invariant law even when many sites have one level.
Both finite convolution stacks are injective contractions after a common rescaling by some \(c>0\).
In C1414 (1) the logarithm of the Gram then has trace \(\Phi_A(t)+2r\log c\) on a square of width \(r\).
Projection to the current level takes every finite prediction error to one for the equal-level stack, deleting the lower predecessors.
In that stack lower predecessors are orthogonal to the current level, so the infimum over the projected errors equals the full distance there, also for an infinite past.
The identity coordinate bounds each distance below by \(c\).
Thus the original log distance dominates the new one and the common shift cancels.

### Matching and induction

The positive-part normalization has sum \(b\ge1\) because the column shares total \(l\).
At a fixed point with \(w_i>0\) one has \(1-s_i=l(b-1)w_i\ge0\).
The vertex labelling respects faces, and counting the indicated facets modulo two leaves only the face missing the last label.
The nested-face diameter estimate follows by writing the larger barycenter as a convex combination with weight at least \(1/l\) on the smaller one.
This gives a common limit of vertices of all labels along a subsequence and hence a fixed point, with the one-row case immediate.

On the limiting positive support \(S\), each incident column has a competitor with finite limiting value while every outside value tends to minus infinity.
The limiting mass received by \(S\) is therefore \(|N(S)|\le |S|\), forcing full support by (4).
All row sums now equal one, and a limiting gap \(\delta>0\) gives the eventual upper bound \(e^{-m\delta/2}\) on the corresponding share.
The surviving positive shares imply Hall's inequalities, including with parallel edges, by summing first over rows and then over their neighbors.

A tight proper set uses all its neighbors in any perfect matching, so both diagonal parts inherit matchings and the two-level deletion has the required orientation.
In the connected case each normalized edge is a loop label at the root and the tree normalization telescopes on paths.
Passing to a subgraph preserves the closed path hypothesis by inclusion at its base vertex and conjugation on changing base.
Right multiplication on the first factor of the ordered product with the rationals preserves order and extends by cuts.
Each rational orbit is cofinal and coinitial, ruling out a common fixed point.
The right action gives exactly the required comparisons for left convolution.
Equality on every edge would propagate one common level along the normalized tree and fix it under all generators.
Thus each nontrivial step reduces the edge count.
The row and column multipliers compose on the surviving edges, preserving distinct parallel labels, and every choice is independent of the coefficients and \(t\).

### Rank and coefficients

The alternating search cannot reach an unmatched column, since reversing a shortest augmenting path would increase the matching.
Each matched pair contributes exactly one vertex to the cover, and no unmatched vertex contributes.
The domain supported on covered columns and the image of the remaining columns give the rank upper bound by subadditivity.
For \(t\ge2\) the normalized regularized logarithm on the bounded squared spectrum is bounded by \(1+\log(1+\|A\|^2)/\log 2\) and tends to the indicator of the positive spectrum.
With a nonsingular \(C_D\) the ranks therefore coincide at \(r\).
After subtraction, monotone convergence from an upper bound gives \(2\mathcal P_G(A)\) on the left and \(2\log|\det C_D|\) on the right.

Each matching in \(D\) has a distinct formal monomial, and at fixed dimensions and term count the possible polynomials form a finite set up to numbering the terms.
For fixed coefficients off their zero sets the minimum of the finitely many logarithms gives the uniform bound.
The union of all perfect matchings in \(D\) inherits its translations, so a zero determinant supplies a cancelling family on the chosen square.
Every cycle in that union has trivial label by telescoping, excluding two different matchings under the cycle hypothesis.
Specializing terms to zero preserves (1) even if the actual matching size drops.
For the converse one uses the actual support and repeats the test on each maximum square.
No conclusion on all integral matrices follows from this test alone.

### Source scope

The initial text gives local proofs of several classical steps whose attributions should be added.
I checked the following identifications and applicability separately from the local proof.
The sources serve for attribution, without reliance on a fresh audit of their proofs.

- The simplex labelling uses the parity form of Sperner's lemma in [Wil16, Wilkins, MA3486, Hilary Term 2016, Part II, Lemma 7.1, pp. 92–93](https://www.maths.tcd.ie/~dwilkins/Courses/MA3486/MA3486_Hil2016_CourseNotes/MA3486_Hil2016_PartII.pdf#page=22).
  The continuous self-map of the compact convex probability simplex falls under Brouwer's theorem in [BL00, Borwein and Lewis, UCF copy, Theorem 8.1.3, p. 205](../../literature/pdf/BL00--ucf.pdf#page=205).
- The countable dense order and extension construction agree with [CR16, Clay and Rolfsen, arXiv:1511.05088v1, Theorems 2.22–2.23 and Problem 2.24, pp. 22–23](../../literature/pdf/CR16--arxiv-v1.pdf#page=29) applied to the opposite group.
  The orbit argument checks the extra fixed point condition directly.
- The cover is the one in [Goe07, Goemans, MIT 18.433, Handout 3, Theorem 1 and Claim 4, PDF pp. 2 and 4](https://math.mit.edu/~goemans/18433S07/matching-notes.pdf#page=4).
  Forgetting parallel multiplicities preserves covers and maximum matching size.
  For Hall's criterion I used the proof and [source check in C607](../../claims/Yin_C_A0607_v1.md#sources-and-scope).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1418_v1.md#statement) | All choices of maximum square, simultaneous specializations, closed path hypothesis, ranks, sign and cancellations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1418_v1.md#argument) | Entire proof from restriction and ordered deletion through matching, induction and determinant limits. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Formula (1) for invariant orders on the rescaled injective stacks, including its closed walk argument. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | High and low subspace comparison for bounded positive forms. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#lines-and-distinct-marks) | Augmenting path proof for a finite row family satisfying Hall's inequalities. |
| [Finding](#finding) | [C551](../../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders) | Statement of the integral sign comparison for bi-orders only. |
