---
author: Yin
---

# Finite tests for uniform logarithmic bounds

## Finding

On 2026-12-16T18:11 UTC an isolated agent for Yin independently reviewed the entire [initial decision's statement and proof](../../claims/Yin_C_A0816_v1.md#decision-initial) in Git blob `2796aed663503340067e0b96003c9e991cfbab9b`.
The reviewer took no part in developing the proof and formed the first findings from the fixed mathematics and its dependencies before consulting assessment records or prior conclusions.
No development discussion was supplied.
All four assertions hold with the stated quantifiers.
The reduction leaves the unrestricted and torsion-free questions in [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Ranks and finite observations

The scalar fraction calculation in [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) applies in the affiliated ring by bordering each successful inverse and subtracting the full denominator size.
Thus integer matrix ranks imply integer scalar ranks throughout the division closure, where faithfulness and regularity make each nonzero scalar a unit.
Elimination proves the converse, and restriction to actual subgroups preserves ranks.

For the table space the regular rank is the increasing limit of the displayed moment tests, since the powers converge spectrally to the kernel projection.
In (4) the logarithm series has the opposite monotonicity and diverges negatively on a kernel of positive trace.
A full table minor over a tuple with finite abelianization must therefore be injective after clearing denominators.
The regular rank is at least the size of that minor, which proves equality with the table rank on those subgroups.
The regular rank meets the cyclic hypothesis of C814 whenever the finitely generated abelianization is infinite.
Applying C814 to \(r\le q\) now gives global equality and integrality.
Conversely, under the hypotheses of part 2, C814 applied to \(r\le r\) gives global integrality, so each full minor in the actual division table is injective and (1) gives the required ordinary logarithm bound.

The [Schur test of C514](../../claims/Yin_C_A0514_v1.md#a-compact-space-of-zero-tests) determines equality recursively after replacing unsuccessful inversions by zero.
Uniqueness makes the two projected outcomes disjoint compact sets.
Every strict violation in (4) has a finite partial sum and a rational precision witnessing it.
Together with the finite spanning test for relators, this gives enumerable forbidden cylinders relative to the oracle.
Finite subcovers then certify the word windows, including unused patterns on which both answers are impossible.

### Local logarithms and the cyclic estimate

In the [skew fraction description of C513](../../claims/Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant), rational scaling commutes with the twisting automorphism on coefficients.
The ring of proper expressions is stable under this scaling and under removal of a vanishing constant followed by right division by \(t\).
Starting at the leaves, each inversion in \(\beta\) can therefore be performed after shifting to degree zero, since that input's leading coefficient is a unit of \(R\).
The output has the same property.
This gives both memberships for every occurrence in \(\mathcal I\) without assuming logarithmic integrability throughout \(D_J\).

For the shifted expression the constant Schur complement is the leading coefficient.
Hence the pivot and the bordered polynomial have constant matrices invertible over \(R\).
For each, C513 (2) bounds the logarithm below by its constant value.
The single left multiplier built from its unscaled coefficients has finite logarithm and gives norm convergence after multiplication.
Upper semicontinuity now gives the matching upper limit, so subtracting the two logarithms and restoring \(t^{v(a)}\) gives (6).

In the group-ring realization the pivot at an inverse is the preceding full matrix.
Sums and products join the two pivots triangularly, so (7) counts each occurrence exactly once.
The inverses needed in this recursion lie in the logarithmic ring by the preceding membership argument and block elimination.
For regularization parameter \(\epsilon>0\), apply the [trace derivative in C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) to \(Y=U(z)/\sqrt{\epsilon}\) on an annulus.
The character action makes the regularized logarithm radial, and (7) ensures finite limits at all three rational radii.
After affine subtraction the chord weight on the left endpoint is \(\log s/\log r\), tending to zero for fixed \(s\) as \(r\downarrow0\).
Taking \(s\downarrow0\) next gives the lower bound at radius one.
The norm estimate on the pivot gives the required upper bound to subtract in (5).

### Certificates and consequences

For finite abelianization, elimination gives injectivity of both \(mU\) and \(mL\) when the pivot has positive size.
The first test supplies the inverse block \(b^{-1}\) and the second supplies \(L^{-1}\), hence \(b=D-CL^{-1}E\), in the logarithmic ring.
Subtracting \((l+1)\log m\) and the upper bound for the pivot gives (8) after the scalar adjustment.
An empty pivot contributes zero.

For an ordered quotient the [box argument in C514](../../claims/Yin_C_A0514_v1.md#orders-of-the-degrees) applies because the quotient is free abelian of finite rank, the cosets are independent over the kernel division ring and there are no zero divisors.
The two images of a box of dimension \(m^a\) intersect nontrivially since \(2m^a>(m+C)^a\) eventually.
The convex hull of the finitely many positive differences omits zero, since a minimal convex representation of zero would have rational weights and contradict the order.
Strict separation and rational approximation give a common positive integral functional, which can be divided by its content.
When there are no differences any primitive coordinate suffices.
The resulting cyclic map preserves the first terms and kills the old kernel, so (9) computes genuine cyclic leading terms in the indicated noncommutative order.
Multiplying by the inverse group monomial and restricting the spectral law gives the two required memberships over the cyclic kernel.

At the center of the neighborhood, [C513's strict decrease](../../claims/Yin_C_A0513_v1.md#the-rank-reduction) applies to the primitive output because its source projects onto \(H\).
For inverse inputs the weak decrease suffices since the inverse operation already raised the tree strictly.
Pruning a vanishing subtree of a nonzero minimal expression would strictly decrease its tree at a sum and then at the root.
The induction thus applies to all the children irrespective of the displayed lengths of their expressions.
Compactness of the sign fiber and closedness of the uncovered projection give a neighborhood on which the finite cover works, even for an empty fiber.
The finite-abelianization tests remain available on that whole neighborhood.

The finite extraction retains the labels used to exclude failed checks as well as both direct tests at each applicable node.
An actual integral-rank table passing these labels avoids every forbidden cylinder in the finite witnesses, including those lifted to the sign spaces.
Induction on the certified tree now works even outside \(K_f\).
The integer cost bounds and dovetailed emptiness checks require only finitely many oracle answers before termination.
Elimination starts with bounded entries and the pivot certificates supply each inverse used in a shear.
The pivot minor thus has logarithm equal to the sum of pivot logarithms.
By the [subspace comparison in C513](../../claims/Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences), the full matrix has at least as much singular-value mass on \([u,\infty)\) as the minor for every \(u>0\).
The positive masses have equal total rank, giving the asserted omitted-zero inequality, including zero for rank zero.

Failure of the fixed subsequence conclusion would give one eventual integer bound per test, hence a common tail for the extracted finite list.
For part 4 the bound on coefficient sum is an upper threshold, so evaluating or combining terms requires no monotonicity of \(g\).
Fresh signed letters exhaust the bounded templates, and a finitely generated subgroup of finite abelianization has trivial image in a locally indicable quotient.
At index \(j\) each group term contributes once per coset column and the summed spectral trace scales by \(j\), giving precisely the stated loss.

### Source scope

I checked the cited project arguments and the source interfaces needed above.
In [JZLA20 v4](../literature/JZLA20/Yin_U001.md#hughes-free) I checked Lemma 2.7, the natural extension convention, Proposition 3.11, the [tree and source rules](../literature/JZLA20/Yin_U001.md#rational-complexity) and the hypotheses and equality clause of [Proposition 5.1](../literature/JZLA20/Yin_U001.md#key-induction).
Here the coefficient division ring is regular, and passage from right multiplication to left convolution by group inversion and transposition preserves the ranks.
Only the upper inequality of Lemma 4.3(x) is needed for the inverse products.
Its printed equality criterion on p. 22 overlooks the case of formal zero times a unit, where both twice iterated logarithms are \(-\infty\).
This exception does not enter the descent.

I checked [HS07, pp. 3–7](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the fraction calculation with the recorded corrections, using the normalized matrix trace before multiplying logarithms by matrix size.
I also checked [Luc22 v2, Lemma 5.1 and Theorem 14.18(4)–(5)](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations), [Hun74, Theorem II.2.1](../../literature/pdf/Hun74.pdf#page=102) and the full-square specialization of [Li21 v2, Theorems 2.4 and 8.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=28) used in C814.
For compactness I used [Keh25, Proposition 1.21 and Theorem 1.22](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) for products of finite discrete alphabets.
These sources suffice at the stated scope.
I accepted established inputs at statement and applicability depth without independently auditing their complete original proofs or the background references cited there.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0816_v1.md#statement) | Rank criterion, all four assertions, oracle access, arbitrary passing integral-rank markings and the precise subgroup and finite-index hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0816_v1.md#argument) | Entire proof including rank comparison, (4)–(10), local logarithmic membership, sign fibers, finite extraction, singular matrices and applications. |
