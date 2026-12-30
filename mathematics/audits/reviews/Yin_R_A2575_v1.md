---
author: Yin
---

# Independent review of the scalar reduction below trace excess two

## Finding

At 2026-12-30T19:31 UTC an isolated agent who had no part in developing the proof reviewed the full statement and argument of C2596 v1.
The initial review used the mathematical texts identified below, the specified pages of Jiang and the applicable rules, without prior findings, development discussion or author responses.
I find the proof valid, including the case of nontrivial kernels.
The torsion-free hypothesis and \(b<2\) apply to both (1) and (2).
The separate conclusion (4) holds over any discrete group under both conditions in (3).
I checked the direct inputs at their uses and took the underlying results of those inputs as given beyond the indicated scope.

### The finite obstruction

In a smallest counterexample of order \(s\ge11\) with diagonal two, deleting a leaf of a spanning tree leaves a connected Gram system.
If its rank were at most eight, the tests on a basis, the deleted site and at most one more vector would have order at most ten.
The basis fixes the projection of the missing vector and bounds its norm, and each further test forces the correct pairing with that projection by linear dependence.
The unused length can be realized orthogonally.
Thus the rank is at least nine and the finite root argument of C2566 supplies signed pairs on \(d\ge9\) axes.
The edge graph is connected, and feasibility on each proper subsystem transfers to these same coordinates by the isometry between lists with equal Gram matrices.

After switching signs on a tree, the minimum squared norm is the sum of squared deviations of an integer list.
On \(a\ge10\) axes the bound \(3(a-3)/a>2\) forces at least \(a-2\) equal entries, and a difference of magnitude at least two from them would cost at least \(4(a-2)/a>2\).
Consequently a feasible tree on at least ten axes has an integral solution supported on at most two axes.
On any common connected part of at least five axes such solutions share a zero, and equality propagates along the signed equations.
For two or more extra edges, each can be tested with the tree separately.
If all extra equations are differences, any feasible tree solution works because the differences are independent of the shift.
Each extra sum fixes the shift, with strict half-integers excluded by \(d/4>2\).
The integral solutions obtained from such sums agree by the common zero argument, including at \(d=9\).

With one extra edge, \(d=s-1\ge10\).
Removing a leaf edge leaves the cycle on a connected set of at least nine axes, so the same difference or sum test agrees with the tree solution.
Without a leaf, deleting two suitably spaced cycle edges in separate tests gives common paths of at least five vertices each.
Agreement on both paths gives the extension.
For a tree, \(d=s\ge11\), and the two leaf deletions give compatible solutions on the overlap of \(d-2\) axes.
Their union has at most three nonzero entries.
If there are three, deleting any zero leaf contradicts the variance bound.
With two leaves one end segment of three vertices contains only its nonzero endpoint, and with three leaves the longest arm supplies such a segment.
The cut then forces minimum total cost at least \(2/3+2-4/(d-3)>2\), which contradicts the proper test.

Zero and negative diagonals give the stated immediate cases.
Doubling diagonal-one sites and then taking whole pairs over a witness preserves failure by the sum and difference decomposition and requires at most ten original indices.
Interlacing gives a single negative eigenvalue in a minimal witness, and a kernel vector could cancel one coordinate of a negative vector while preserving negativity.
Thus the absolute determinant is at least one.
For order two through ten and \(0<\delta\le1/1536\), the positive eigenvalues have product at most \(512\exp(1+1/3072)<1536\), contradicting that determinant bound.
Order one follows by integrality.
Every finite principal compression inherits the lower bound in (5), and density of finitely supported vectors proves (5) for bounded operators.

### Removing a set of rows

The block inverse \(I-\mathbf1\mathbf1^*/n_i\) subtracts \((1-1/n_i)t_i^*t_i\) for each retained index.
This leaves \(S_-\) as the Schur complement, and the added positive operator of norm at most \(1/1536\) gives complement \(S\).
The unperturbed integral matrix therefore satisfies (5) on the regular basis.
This use of the blocks needs no injectivity assumption from C2567.
The diagonal test alone would not justify dropping the joint norm condition.

Once \(S_-\ge0\), the kernel at every replacement is the intersection of \(\ker S_-\) with the kernels of the selected rows.
For the regularized old operator the relative increment is \((n-1)u^*u\), with \(u^*u\le I\).
By polar decomposition its support has the same trace as the range projection of \(u\), hence at most one since \(u\) has a single output row.
Multiplicativity for the invertible factors bounds the increase between zero and \(\log n\).
After removing the identical kernel term, the logarithms decrease to the omitted integrals with a finite upper bound for \(0<\epsilon\le1\).
Summing the finite bounds proves (4) also for empty selections, zero rows and logarithm \(-\infty\).

### The scalar and its logarithm

The unit pivots preserve integrality and positivity, and their restoration adds only finite nonnegative logarithmic corrections.
The terminal excess formula in C2566 leaves at most one diagonal above two, necessarily three.
For any positive integral matrix with all identity diagonals at most two, the same pivots leave only zeros and low components.
The finite blocks have ordinary integer ranks and nonnegative logarithms, and dense incidence on the infinite components gives integer row dimensions and nonnegative logarithms.
The pivots add one to rank apiece.
This justifies taking \(x=1\) if there is no high type and also applies to the modified matrix \(D\).

With one high type the dense low map and the formula with the kernel projection in C2568 give (6), including simultaneous finiteness.
In the large component, centering gives \(\|U_i\|_{\ell^1}\le2\mathrm t W_i\le6\).
Hence \(1\le\mathrm t(U_i^*U_i)\le3+36/n<4\) for \(t\ne0\).
Integrality bounds the coefficient sums of \(U_i\) and \(t\) by three, so \(9/n\le1/1536\) even at \(n=13824\).
The high diagonal after the subtraction is at most two.
Removing the orthogonal projection gives positivity after adding back \(t^*t/n\), and (5) gives positivity before addition.
The surviving low Gram and its pairings determine exactly the same projected vectors up to isometry.
Thus \(S'=S_0-t^*t/n\) is the remainder of \(D\), regardless of the new last diagonal.

Subtracting the integer rank of the surviving low block from that of \(D\) gives scalar rank zero or one.
In rank one both remainders are injective, so their kernel corrections vanish.
The low row Gram gains a direct summand of logarithm at least \(\log n\), and comparison of the injective remainders gives \(\mathcal P(X)\ge\mathcal P(D)+\log n\).
In rank zero faithfulness gives \(S_0=t^*t/n\), whose logarithm is \(2\mathcal P(t)-\operatorname{rk}(t)\log n\).
The low contribution is at least \(\log n\), proving (2) with the stated simultaneous finiteness and allowing \(x=t^*t\) of trace at most nine.
For two terms, translation gives an infinite cyclic generator by torsion-freeness.
The circle mean is nonnegative even for equal absolute coefficients, since the logarithmic singularity at the simple root is integrable.
A monomial has the same sign bound, leaving only the three distinct unit terms as a possible source of loss.

In the remaining case each nonzero projection costs at least \(1/2\) in trace by an integral nonzero pairing with a low site of squared norm two.
There are at most six such components.
Infinite components and zero-sum lifts give integral Grams, and the other inverse simple Gram matrices require only determinants at most \(N\).
Taking the product only over nonintegral projected Grams gives \(d\le N^6\) and clears the necessary denominators.
The contribution \(\log d\) covers the exact scaling cost \(\operatorname{rk}(S_0)\log d\) even for fractional rank.
This gives (1) with trace at most \(3N^6\).
Injectivity of the original matrix forces full rank of the scalar remainder by the rank formula, and all choices of \(x\) preserve that implication.
C2549 (2) applies with \(M=3N^6\) since \(x\ge0\), with zero handled directly.

### Attribution and scope

Subtracting \(2I\) identifies the diagonal-two assertion with the one-sided strict threshold \(-2\) attributed to Vijayakumar in [Jiang, arXiv v2, p. 1](../../literature/pdf/Jia25--arxiv-v2.pdf#page=1).
[Page 2](../../literature/pdf/Jia25--arxiv-v2.pdf#page=2) distinguishes the qualitative extension, and [page 8, reference 6](../../literature/pdf/Jia25--arxiv-v2.pdf#page=8) identifies the cited work.
This verifies the attribution as stated.
The local proof supplies the order ten bound independently of that citation.
I did not inspect the original Vijayakumar proof or audit the background searches.
The scalar reduction transfers a uniform bound on the specified bounded coefficient sums to this restricted family of arbitrary order.
It establishes neither that scalar bound nor completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2596 statement](../../claims/Yin_C_A2596_v1.md#statement) | All hypotheses, quantifiers, bounds, alternatives and consequences in (1) through (4). |
| [Finding](#finding) | [C2596 argument](../../claims/Yin_C_A2596_v1.md#argument) | Whole proof, including (5), (6), all direct uses and the stated attribution. |
| [Finding](#finding) | [C2566 statement](../../claims/Yin_C_A2566_v1.md#statement) | Type components, trace convention and excess. |
| [Finding](#finding) | [C2566 elimination](../../claims/Yin_C_A2566_v1.md#components-and-elimination) | Unit pivots, zero rows, logarithmic corrections and terminal excess. |
| [Finding](#finding) | [C2566 infinite components](../../claims/Yin_C_A2566_v1.md#infinite-components-of-squared-length-two) | Integral projections, dense incidence, rank and logarithmic bound. |
| [Finding](#finding) | [C2566 finite components](../../claims/Yin_C_A2566_v1.md#constant-components-of-squared-length-two) | Connected roots, signed pairs in rank at least nine and simple determinants. |
| [Finding](#finding) | [C2566 restoration](../../claims/Yin_C_A2566_v1.md#restoring-the-pivots-and-controlling-the-rank) | Low principal blocks and cost of a nonzero projection. |
| [Finding](#finding) | [C2567 statement](../../claims/Yin_C_A2567_v1.md#statement) | Data of the row test and the distinction concerning injectivity. |
| [Finding](#finding) | [C2567 blocks](../../claims/Yin_C_A2567_v1.md#what-the-finite-blocks-cost) | Integral realization, inverse block and centering. |
| [Finding](#finding) | [C2568 coordinates](../../claims/Yin_C_A2568_v1.md#orthogonal-coordinates-on-the-low-part) | Orthogonal Gram projections and rank for both remainders. |
| [Finding](#finding) | [C2568 logarithm](../../claims/Yin_C_A2568_v1.md#logarithm-with-the-kernel-retained) | Formula (2), finite corrections and comparison for injective remainders. |
| [Finding](#finding) | [C2568 denominators](../../claims/Yin_C_A2568_v1.md#clearing-the-fixed-denominators) | Lift estimates, row sums and inverse simple Gram denominators. |
| [Finding](#finding) | [C2549 statement](../../claims/Yin_C_A2549_v1.md#statement) | Application of (2) to the positive integral scalar. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and comparison of scope only. |
