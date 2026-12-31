---
author: Yin
---

# Independent review of rank and singular laws on the square grid

## Finding

At 2026-12-31T04:03 UTC an isolated agent outside proof development reviewed the complete statement and argument of C2666 v1 for Yin.
The agent received the fixed mathematics, the specified dependency and comparisons, the Task contract and the original source passages, with no development discussion, author defense or prior review conclusions.
I find the proof valid for every indicated power of two, every prime and every positive integer word length bound \(l\), uniformly in the complex coefficients and the larger matrix dimension.

The integer convention for \(l\) is implicit in the lattice counts and the final cut into words.
It should be explicit when using the precise example size.
For real bounds the three estimates in (1) follow by using \(\lfloor l\rfloor\), but this argument does not give the last construction at the exact size \(\lceil3n/l\rceil\) for arbitrary real \(l\).
For example, at \(n=4\) and \(l=3/2\), eight pieces of length at most one cannot cover the twelve letters of (3).

### Quotients and torsion

The non-tree edge counts give the abelianization of the free group of based loops on each grid, including the plane because each word uses finitely many edges.
The plane loop group is the derived subgroup of the free group, so killing its commutators gives precisely the free metabelian group.
Periodization respects the translation action.
The two consecutive quotients by \(I+pW\) and then \(W/(I+pW)\) retain the finite quotient \(P\) and have abelian kernels over it.
The paired row coefficients and one constant vertical coefficient give \(n/2+1\) independent coordinates on \(W\).
The constant horizontal and vertical cycles span a primitive rank-two sublattice there and impose both \(n^2\)-power relations in the abelianization.

Saturation makes \(C/W\) torsion-free.
For a nonzero endpoint of order \(m\), divisibility of \(me\) by \(2n\) would contradict minimality of \(m\) since \(m\) is even.
Both totals of a cycle in \(W\) are divisible by \(2n\), so the \(m\)-th power has infinite order in \(C/W\).
This leaves exactly the elementary abelian kernel of dimension \(n/2-1\) as torsion.
A nonzero vertical coefficient costs at least \(n^2\ge3n\) steps.
Otherwise a nonzero coefficient on paired rows requires at least \(2n\) horizontal steps and two vertical trips of at least \(n/2\) steps each.
Word (3) attains equality and survives modulo the constants even for \(n=4\) and \(p=2\).

### Scalar and matrix ranks

Within a square of width less than \(n\), the projected vertices and used edges remain distinct, and one horizontal edge per row and at least one vertical edge are missing.
Thus no nonzero difference flow there lies in \(W\) after projection.
This proves convergence independently of \(p\) and gives the support injection required by C2664 for each finite scalar support.
The kernel is a finite \(p\)-group, and the countable quotient \(Q_n\) is torsion-free and virtually abelian, so \(m=1\) in C2664 and a left Følner set meets its strict boundary condition.
In the coefficient reduction, maximality first gives a local ring and then puts \(z^{-1}\) in it for each nonzero \(z\) outside it, since the finite integral extension by \(z^{-1}\) cannot make \(p\) a unit.
The resulting divisibility comparisons permit separate scalings that preserve both nonzero factors over the residue field.
Distinct projected support preserves the first factor, and the last nonzero augmentation layer of the coset coefficients preserves an annihilator because left multiplication by the kernel acts trivially on that layer.
The domain property of the quotient rules this out.

For either amenable group where a finite annihilator is needed, compressing a kernel projection of trace \(\theta>0\) gives a contraction of trace \(\theta|F|\) on a finite set \(F\).
The restricted solutions therefore have dimension at least that large, and imposing the remaining boundary equations costs \(o(|F|)\) along left Følner sets.
For \(L\) this contradicts the complex domain property directly.
Polar decomposition gives affiliated inverses, and common regular right denominators preserve the fraction identities in this algebra.
Division ring elimination thus gives integral trace rank for every submatrix, so successive unit increases in column rank and then adjoint column rank give the required invertible minor.

For integer \(l\) the ratio of side counts is \((4rl+1)/((4r-2)l+1)\).
Its square is less than \(r/(r-1)\) for \(r>1\), and \(k=1\) needs no equations.
Grouping by the final exponent keeps the cycle coefficients on the left.
Clearing denominators uses only the commutative cycle algebra, whose products still admit paths inside the same square by concatenation of based loops.
Since \(4rl<n\), the scalar argument gives affiliated inverses for all the nonzero multipliers and outputs needed for elimination.
Invertibility of the minor forces each isolated diagonal entry and each extra-row coefficient to be nonzero.
The selected columns have the full closed image by equality of traces of nested projections, so every resulting row relation extends to all columns before specialization.
The diagonal product gives the lower bound and elimination of the extra rows gives the upper bound, with zero and maximal ranks covered separately.

### Singular laws and the example

On the smaller side the shifted Gram matrix has length bound \(2l\), giving the threshold \(8rl\) for every atom.
Polar decomposition preserves all positive counts and the change in zero mass depends only on the two matrix sizes.
In the tensor lift the normalized permutation trace contributes one on each group identity.
After restriction each word in a Gram moment starts or ends at an interior vertex, so no lifted edge wraps.
Reversing the traversal and negating positions restores the written order with the original signs.
The missing-edge argument applies even to the translated square of width \(n-1\), giving identical identity tests in both groups and hence identical restricted laws by boundedness.
The strict norm inequality on each upper spectral space makes the two comparison projections injective on the indicated subspaces, also at zero.
Both upper counts lie in the same interval of width \(r(1-(1-2l/n)^2)\) for \(n>2l\), while total mass on the smaller side suffices otherwise.

The cyclic equations recover the kernel of \(1-w\) by the first coordinate, including the single-piece case.
The graph map has bounded inverse there, so the trace dimension is zero for infinite order and \(1/p\) for order \(p\).
The size times \(l\) lies between \(3n\) and \(3n+l\), as required for sharpness up to constants.

### Source verification and scope

I accept [Kropholler, Linnell and Moody, p. 676](../../literature/pdf/KLM88.pdf#page=2), Theorems 1.3 and 1.4 and the right quotient convention on that page.
Both \(Q_n\) and \(L\) are torsion-free elementary amenable groups, with trivial finite normal subgroup and finite subgroup orders of least common multiple one.
The division ring hypothesis permits the complex and residue fields used here.
For \(N\) the kernel of either endpoint map from the free group, the [Magnus embedding](../../literature/pdf/SZ15--arxiv-v1.pdf#page=8) and [flow description](../../literature/pdf/SZ15--arxiv-v1.pdf#page=10) in Saloff-Coste and Zheng, arXiv v1, Theorems 2.1 and 2.6 on pp. 8–11, identify equality modulo \([N,N]\) with equality of the signed edge flows.
These supply attribution for the local tree proof.
I found no missing source for the substantive uses inspected and did not audit the original external proofs.

Finite abelianization excludes the height of C2654 and forces each successive locally indicable quotient in C2659 to vanish.
Every cyclic subgroup of its bottom subgroup would be fully residually free, forcing the torsion subgroup to inject into a two-generator quotient of bounded order, impossible at fixed \(p\).
Only \(p=2\) meets the finite-order condition of C2660, and rank stability excludes its kernel hypothesis for any fixed template here.
The changing matrices establish no determinant lower bound or divergence under A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2666 statement](../../claims/Yin_C_A2666_v1.md#statement) | All assertions with the integer word length convention, including the precise example size. |
| [Finding](#finding) | [C2666 argument](../../claims/Yin_C_A2666_v1.md#argument) | Whole construction, scalar and matrix comparisons, spectral estimates and cyclic example. |
| [Finding](#finding) | [C2664 normal subgroup test](../../claims/Yin_C_A2664_v1.md#passing-through-a-normal-subgroup) | Finite normal p-group with torsion-free quotient and separated support. |
| [Finding](#finding) | [C2664 argument](../../claims/Yin_C_A2664_v1.md#argument) | Boundary equations and coefficient reduction through the augmentation filtration in this application. |
| [Finding](#finding) | [C2659 allowed groups](../../claims/Yin_C_A2659_v1.md#allowed-groups) | Exclusion of common series data. |
| [Finding](#finding) | [C2654 statement](../../claims/Yin_C_A2654_v1.md#statement) | Height hypothesis only. |
| [Finding](#finding) | [C2660 statement](../../claims/Yin_C_A2660_v1.md#statement) | Finite orders and the fixed matrix hypothesis only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the application to the lower-bound questions. |
