---
author: Yin
---

# Independent review of the scalar kernel test for site permutations

## Finding

At 2027-01-02T08:44 UTC an isolated agent for Yin independently checked the full statement and argument of C3056 v1.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the mathematical inputs below without prior findings, assessments, development discussion or author defenses.
The argument establishes the stated conclusions with the strict order condition (3).
I found no mathematical gap or missing source for a substantive step in this argument.
I checked the cited results for applicability, taking the upstream results as inputs without certifying their full proofs or source chains.
The motivating reference to C3026 and the account of the literature search supply no proof premise.

### Restriction and separation

The support condition concerns lamp positions on infinite-orbit sites.
A finite orbit of a finitely supported lamp function has a finite union of supports, so every element of \(K\) has trivial lamp values there.
If an element fixes the target and moves the source, equivariance gives two identical coordinate maps from distinct sites.
The images from distinct sources commute and generate the target group by surjectivity, so the repeated image is central.
If an element fixes the source and moves the target, a source has identical maps to two targets.
Lifting an arbitrary value supported at just one target shows that it commutes with the common image, since at the other target the source contribution is canceled by commuting contributions.
Central inputs stay central under the automorphism of the direct sum.
Applying these observations also to the inverse proves equality of the recorded stabilizer sets, even if central values mix freely.

Consequently on \(K g_i g_j^{-1}K\) the excluded stabilizers come from \(F\).
There are at most \(s\), each with more than \(2s^2\) conjugates.
C2983 gives length at most \(144s^4\), including the empty exceptional set, and the same kernel and quadratic inequality.
The shift and dilation of the nonzero cut preserve the uniform moment bound since \(qt^{q-1}\) is integrable near zero and the two arguments are comparable for large \(t\).
Restriction keeps exactly the within-coset pairs in the Gram expansion.
Right multiplication within each part preserves its Gram, and the column padding and merging are fixed operations on the tuple, so its orbit cannot grow.
Distinct resulting positions have ratio outside \(K\), giving the required diagonal lower bound from \(E_K P\).
These steps use neither the growth assumption of C2997 nor the monoid generation assumption of C2995.

For \(F_0\) the conjugation action permutes at most \(2s^3\) stabilizers, including those of all possible images under \(u\).
The inverse balls at each representative grow by at least one per step, since equality at one step would give a finite invariant set containing it.
Among \(N+1\) distinct images, at least \((N+1)/H\) admit a common quotient correction of length at most \(H-1\).
For \(w'=yhz\) we have \(\Gamma_{zx}=\Gamma_x=\Gamma_v\) since \(z\in\Lambda\) and \(v\) represents the stabilizer of \(x\).
Thus \(h_1zx=h_2zx\) holds exactly when \(h_2^{-1}h_1\in\Gamma_v\), equivalently \(h_1v=h_2v\).
Conditioning on \(u\) and the other factors therefore bounds each atom by \(H/(N+1)\).
With \(N=4Hb_0s^2nL\) the length \(2s^3(N+H-1)\) is at most \(\lambda Ln\).

For \(F_1\) one conditions instead on \(w'\) and applies C2983 (8) on the infinite orbit with half-length \(\lceil18(4b_0s^2L)^2\rceil\).
The tuple correction may depend on the sampled words.
Take inverse images of the forbidden sets under all possible corrections before making that choice.
There are at most \(b_0\) corrections, giving probability bounds \(b_0 s(snL)/(4b_0s^2nL)=1/4\) for \(F_0\) and \(b_0 s(sL)/(4b_0s^2L)=1/4\) for \(F_1\).
These bounds hold with predecessors fixed and also suffice when either site set is empty.
The finite tuple orbit gives returning words of length at most \(b_0-1\), proving (6) for every \(L,n\).

### Scalar laws and the order of the choices

Within each row the supports are disjoint, giving commuting copies with injective product by coordinate restriction.
Across rows the \(F_0\) supports are disjoint and every other lamp value lies in the shared torsion-free abelian group on \(\Omega_1\).
These are exactly the two product requirements of C3055, which allows the coefficients to act in the ambient algebra.
The additive term in (6) is independent of \(n\), so C3055 can fix \(L\) using the strict gap in (3) before letting \(n\) grow.

For \(r'\) retained positions, left multiplication by \((g'_1)^{-1}\) and adjunction give the sum on the \(g'_i\) with conjugate coefficients.
The scalar trace retains the full singular law including zero, by polar decomposition and regular restriction to subgroups.
Thus at each threshold the law with divisor \(r'\) is tested in (1) on a support in (5).
This controls the uniform small-cut bound even before taking the limit, and the possible position counts and widths form finite lists.
For a fixed tuple, norm continuity on each unit sphere gives weak compactness of the finite union of laws.
Upper semicontinuity on each closed interval through zero followed by continuity from above gives the maximal atom as in C2992.
For all families the norm bound \(\sum |v_i|\le\sqrt r\) and the mean \(1/r\) give the claimed bound on \(\rho_*\), including zero for \(m=1\).
Hence some positive order works in every case and the restricted injectivity transfers back to \(P\).

### Original Grams and the scaled identity

The quadratic inequality gives \(aQ,bQ\le Q\) for the kernel projection \(Q\) of \(X\), hence equality by the trace.
Square summability then puts \(Q\) over \(K\), and positivity and expectation give the common kernel with \(Y=E_K X\).
Appending \(Qg_1\) fills that kernel, even for \(X=0\).
In C2987 the relevant quotient size is the permutation image size \(p\le b_0!\).
The invariant injective factor \(R\) gives \(X+Q=RPR\) with a contraction \(P\), width \(w+k\) and no increase in tuple orbit by uniqueness.
The lower bound in C2987 (6) is at least \(\exp(-2^{p-1}(\log(mp)+2d))\), uniform at the stated parameters.
Also \(X\le mY\) by the sum-of-squares bound.
Thus C2986 (4) applies at every allowed order, and (1)–(3) there give \(0\le D_0\le-\tau\log P\) when the first moment is allowed.
The comparison concerns simultaneous finiteness for the original forms, with no absolute bound on their individual logarithms.
Zero padding preserves the nonzero singular values with summed trace.
Squaring doubles their logarithms, and converting the normalized loss to summed trace multiplies it by \(k\).
Restriction only deletes coefficients after the Gram product, proving the norm bound in (4) as well.

In the injective case \(aX,bX\le R^2\) by invariance.
Factoring \(U,V\) through \(R\) preserves their respective kernels, and cancellation gives the scaled identity for \(P\).
Both new polar parts are coisometries by injectivity of \(P\), so their product with one adjointed differs from the original by unitary factors and has the same loss.
The integral over \([t/2,t]\) dominates half of \(t\) times the cut mass at \(t\) and tends to zero.
C2980 v2 (7a) now gives \(\eta=d\) without either ratio test.
Equal initial projections would give a unitary product and zero loss, and square factors have full initial projections by finiteness.

### Torsion-free consequence

At fixed \(r\) a diagonal subsequence stabilizes the truth of every word relation, and the coefficient limit is still a unit vector.
The eventually trivial words form a normal subgroup closed under taking roots since every approximating direct power \(B_0^s\) is torsion-free.
The marked generators remain pairwise distinct.
Each fixed moment uses finitely many relations and continuous coefficient expressions, so the limiting law is the regular law in this finitely generated quotient.
Weak convergence on \([0,1]\) gives mass at least \(\rho_*/2\) on every closed interval \([0,\epsilon]\) with \(\epsilon>0\), hence also at zero.
The mean \(1/r>0\) rules out full kernel.
This yields a complex scalar matrix of rank strictly between zero and one and meets C1396 with trivial finite subgroup, using its version without finite presentation.
The resulting divergence is conditional on positive limiting mass.
Taking the contrapositive for the whole torsion-free class gives existence of common comparison bounds at each fixed order without an effective modulus.
Neither the scalar alternative nor the remaining lower bounds over \(K\) are decided, so this is not a completion review of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3056 v1 statement](../../claims/Yin_C_A3056_v1.md#statement) | All hypotheses, orders, uniformity, fixed supports and conditional conclusions. |
| [Finding](#finding) | [C3056 v1 argument](../../claims/Yin_C_A3056_v1.md#argument) | Entire proof and applicability of the cited inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted logarithm and scope of the conditional implication. |
| [Finding](#finding) | [C3055 v1](../../claims/Yin_C_A3055_v1.md#translates-under-a-quadratic-inequality) | Two product requirements, length quantifiers and uniform scalar test. |
| [Finding](#finding) | [C2997 v1](../../claims/Yin_C_A2997_v1.md#displacement-before-testing-growth) | First restriction before growth tests. |
| [Finding](#finding) | [C2997 v1](../../claims/Yin_C_A2997_v1.md#simultaneous-distributions-at-the-remaining-sites) | Stabilizer equality and conditioning after (5). |
| [Finding](#finding) | [C2995 v1](../../claims/Yin_C_A2995_v1.md#keeping-the-centers-on-the-sites-with-infinitely-many-conjugate-stabilizers) | Noncentral values and right-coset Gram construction. |
| [Finding](#finding) | [C2985 v1](../../claims/Yin_C_A2985_v1.md#which-coordinates-can-mix) | Centrality before the additional action hypothesis. |
| [Finding](#finding) | [C2983 v1](../../claims/Yin_C_A2983_v1.md#statement) | Cut and kernel transfer with the second orbit bound after (7). |
| [Finding](#finding) | [C2983 v1](../../claims/Yin_C_A2983_v1.md#an-inverse-word-avoiding-finitely-many-cosets) | Infinite-orbit transition bound (8). |
| [Finding](#finding) | [C2992 v1](../../claims/Yin_C_A2992_v1.md#families-at-zero) | Compact family limit at zero. |
| [Finding](#finding) | [C2987 v1](../../claims/Yin_C_A2987_v1.md#argument) | Kernel filling, normalization through (6) and trace conversion. |
| [Finding](#finding) | [C2986 v1](../../claims/Yin_C_A2986_v1.md#statement) | Relative loss and nonzero moment comparison (1)–(4). |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors) | Scaled identity and unconditional polar bounds (7a). |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) | Preservation of the polar loss under normalization. |
| [Finding](#finding) | [C1396 v1](../../claims/Yin_C_A1396_v1.md#statement) | Trivial finite subgroup and finitely generated output from a nonintegral complex rank. |
