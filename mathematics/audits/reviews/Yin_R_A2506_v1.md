---
author: Yin
---
# Phase equations and exceptional rows in a signed addition circuit

## Finding

At 2026-12-30T09:31 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C2528 v1 for Yin.
The agent received the fixed mathematical text and the six project inputs listed below, with no development discussion, author defenses or prior findings.
I found the argument valid, including the two comparisons for distinct labels.
In the converse following (4), the proportion is \(d/w\), as in the preceding sentence, and the bound on \(c/n\) has a fixed positive gap below the stated fraction.

### The scalar mean and the circuit

The trace dimension of the image of any set of input columns forces at least that many neighboring rows.
The alternating path argument then gives a matching, and the separate variables prevent cancellation of its determinant monomial.
The sine bound controls the squared negative logarithm after normalizing a linear factor, including equal coefficient moduli.
Induction on a nonzero coefficient polynomial justifies successive circle integrations, and the one-variable mean permits deletion of edges while retaining a matching.
A matching with a coefficient of modulus at least two already gives \(\log 2\).
In the remaining case each simple directed cycle extends to a matching and so uses only coefficients of modulus one.
If the diagonal components were all trivial or single cycles, bounded invertibility would pass down the block triangular decomposition by finite trace dimension.
The elimination of C1496 then leaves \(1\pm g\), including for a loop.
Infinite order contradicts bounded invertibility, and a finite cyclic subgroup gives a nonnegative normalized log determinant.
The bounded multiplicativity and shear identity in C513 exclude this case.
An extra path on the chosen cycle creates exactly one further simple cycle, even for coincident endpoints.
The two cycles meet, so cannot occur together, and each has a private edge.
Conditioning on the other phases gives the three-term mean in (2), with the indicated arc of normalized length \(1/3\).

In the four blocks containing \(D\), the entry and label recover the oriented triple even when several occurrences contribute the same weight.
The other blocks are disjoint, and the direct product recovers each position separately.
Fixing a deficient position decreases the remaining codimension by its projection deficiency.
Clearing denominators in the lifted basis preserves full rank at each active position, giving uniform joint phases there even for dependent lists across positions.
The equations identify incoming phases before evaluating the group, including canceled coefficients.
Each exceptional terminal use or addition contributes one row to a common error stack, so propagation through repeated uses has trace rank at most \(d\).
The modified circuit uses unitary multipliers.
The Gram argument of C2375 (8) applies with width \(w\) without a density hypothesis, since additions have row norm at most two and terminal uses at most one.

### Trace estimates

The upper factor preserves the selected space and the lower factor preserves its complement, also for the inverse factors.
Consequently the compressed factorization of C2372 applies for the varying pivots at each nonsingular sample.
The two normalized means are \(2\lambda_j/a\) and \(-2\lambda_j/(m-a)\).
The expected first-block indicator at each position is \(\mathbb E Z/n\), so differentiating the tail gives exactly (1) and (8) with summed trace.

Conditional on the cardinality, sampling without replacement contributes variance at most \(\sum_j u_j^2\), with zero variance for \(n=1\).
The consecutive mass ratios in C2382 give a conditional squared overshoot of order at most \(n\), including \(r=n\).
This yields (10) even at \(h=0\).
At a fixed sample the product trace gives independent pivot logarithms within each chosen block.
The cofactor bound and the inverse Schur block bound control their squared norms and the squared logarithms of the shear scaling factors by \(C_A(1+|\lambda_j|)^2\).
Only the separate second moments of the lists are needed after (10).

The first-block scaling divides the lower entry by \(M_j\), and the reverse scaling works for its adjoint.
Both preserve the compression, and scalar centering gives the exact weighted sum in (10) with \(u_j=\log M_j\).
The bounded shears satisfy C2382 (6) in both directions since the copies commute.
The resulting product has at most seven factors, independent of \(n\).
Applying the low-space estimate of C1311 to it and its inverse and integrating the tails gives (9).
Intersecting with the kernel of the error costs at most \(d\) in trace.
The integral of the positive logarithms on the top \(d\) units of mass bounds the integrated excess, padding with zeros if necessary.
Cauchy–Schwarz bounds this integral by \(\sqrt{d\,\mathrm t(\log|X_z|)^2}\).
Averaging and applying (7)–(9) yields (3) since \(j_0\le\min(c,n)\).
For \(h\ge\sqrt n\), division by \(wh\) makes the exceptional term \(O_A(\sqrt{d/w})\) and the terminal cost \(O(1/h)\), proving (4) and the converse, including C2382 (10).

### Distinct labels and finite samples

The occurrence diagonal satisfies \(Q_0 C=CQ\).
The extended diagonal commutes with the shear, and its tensor commutes with the selection, so the change is unitary conjugation on the selected tensor, also in any tracial representation by restriction.
The free abelian coordinates distinguish the triples, their inverses and the identity.
Independent phases therefore give orthogonal monomials for distinct product labels.
Finite trace dimension gives injectivity of \(S^*\) from injectivity of \(S\).
Any nonzero scalar kernel vector for either Gram sum would give a kernel vector of \(R\) or \(S^*\), respectively, by tensoring with the identity basis vector of the group.
Thus both integral Gram sums are positive definite and their determinants are at least one.
Orthogonality evaluates the expected squared norm of the stack, while its Gram determinant bounds the product of its \(w\) singular values from below by \(|\det X_z|\).
The rectangular matrix has the same left Gram, and its trace norm is bounded by the uncollected entry sum.
The two arithmetic and geometric mean comparisons give the respective exponents in (5), with exponential growth in \(h\) by (1).

Averaging the shift of the finite grid recovers \(\lambda\), and the finitely many singular events have measure zero.
One fixed shift thus suffices for every \(n\), preserving orthogonality because \(0,1,-1\) are distinct modulo three.
Conditional on the selected set the joint sample and matrix trace gives independent bounded logarithms with mean sum at least \(\beta h\).
In the inverse product the three thresholds sum on the logarithmic scale to \(-\beta h/2\).
The centered exponential moment bound and the two inverse shear estimates give (6), with closed thresholds by limits and the trivial mass bound at \(h=0\).
When \(h/\sqrt n\) diverges, (7) allows only \(o(w)\) mass above the half threshold.
The sum comparison leaves at least \(w-o(w)\) above it for the difference.
Orthogonality alone supplies no multiplicative representation or unrestricted circuit bound.

### Source scope

I checked the project arguments at their uses below and found no missing mathematical premise.
The finite Hall matching criterion is proved locally by alternating paths.
I found no precise attribution for this criterion in the supplied mathematical text, so its bibliographic identification remains to be checked separately.
The literature search was background only.
This review covers neither the underlying external proofs nor completion of a Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2528 statement](../../claims/Yin_C_A2528_v1.md#statement) | All hypotheses, quantifiers, (1)–(6) and their consequences. |
| [Finding](#finding) | [C2528 argument](../../claims/Yin_C_A2528_v1.md#argument) | Whole proof, including both distinct-label comparisons and all direct interfaces. |
| [Finding](#finding) | [C2372 construction](../../claims/Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates) | Constant signed occurrences, selectors and Schur factorization (6). |
| [Finding](#finding) | [C2372 selection](../../claims/Yin_C_A2372_v1.md#keeping-an-increasing-collection-of-coordinate-blocks) | Compression, inverse shears and derivative normalization. |
| [Finding](#finding) | [C2375 additions](../../claims/Yin_C_A2375_v1.md#signed-additions-and-inverse-moments) | Width and operation hypotheses of (8). |
| [Finding](#finding) | [C2382 shears](../../claims/Yin_C_A2382_v1.md#triangular-factors-at-the-selected-width) | Uniform bound (6) for the scaled factors and their inverses. |
| [Finding](#finding) | [C2382 lower tail](../../claims/Yin_C_A2382_v1.md#the-regular-lower-tail) | Conditional overshoot and centered exponential moments. |
| [Finding](#finding) | [C2382 thresholds](../../claims/Yin_C_A2382_v1.md#one-fixed-input-and-the-thresholds) | Range of (10) for the asymptotic implications. |
| [Finding](#finding) | [C1496 cycles](../../claims/Yin_C_A1496_v1.md#evaluating-a-cycle) | Identity-pivot elimination only, with torsion handled separately. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and zero shear logarithm for bounded invertibles. |
| [Finding](#finding) | [C1311 comparisons](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Sum and product inequalities by finite trace dimension. |
