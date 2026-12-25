---
author: Yin
---

# Short relations modulo the subgroup of polynomial orbits

## Finding

At 2026-12-25T01:54 UTC I independently checked the full statement and argument of [C1828 v1 through its initial decision](../../claims/Yin_C_A1828_v1.md#decision-initial).
The proof gives the uniform pair list, the count of minimal ordered patterns up to translation and the bound (3) for a window of \(n\) integer times.
I found no proof gap.
The prefactor and exponent of \(\log(2R)\) in (1) and (3) are independent constants depending only on \(r,h\).

I worked in a separate agent context and took no part in developing the argument.
I inspected the fixed proposal and the invoked mathematics in C1827 and C1826 before consulting the independent findings on those inputs.
I had no proposer dialogue, author defenses or prior findings on C1828.
This review covers the Claim and its interfaces, excluding completion of the surrounding Task.

### The scalar reduction

Only distinct times are needed for the scalar pair assertion.
For a nonunit the chosen orientation ensures that \(\xi^{-1}\) is not integral, so \(\xi\) cannot be invertible in \(\mathbb Z[\xi]\).
The coefficient ideals in the proof increase by multiplication of polynomials by \(X\).
Once they stabilize, the chosen generators and their shifts cancel every possible leading term, proving finite generation by descent.
Thus the polynomial ring and its quotients satisfy the ascending chain condition.
If \(a\ne0\) were divisible by every power, equality of two consecutive ideals \((a/\xi^l)\) and \((a/\xi^{l+1})\) would make \(\xi\) a unit by cancellation in the domain.

Clearing denominators in a basis over \(\mathbb Q(\xi)\) preserves all zero tests.
Multiplication by \(\xi\) raises the order by exactly one since \(\xi v\in\xi^{l+1}S^b\) implies \(v\in\xi^lS^b\) by cancellation.
When two different subsets of the representatives are compared, the term of least order in their symmetric difference survives modulo the next power.
Hence \(2^M\le(2MR+1)^r\), and for \(M\ge1\) the bound \(M\log 2\le r\log M+r\log(3R)\) gives the claimed order count.
Reversal and translation preserve absolute differences.
A vanishing sum ties the least order at two indices, so a positive difference of original orders suffices.

At an algebraic unit one basis of evaluated rows works simultaneously for the whole family of relations.
The evaluated null columns span the kernel over \(\mathbb C\) by their invertible free block, including the identity at rank zero.
This permits arbitrary complex labels.
Each nonzero entry is a signed Laurent minor with at most \(a!h^a\) terms before collection and coefficients bounded after collection by \(a!h^a R^a\).
Consequently the offset set is fixed with bounded size, and \(|c_{jd}|\le r a!h^a R^{a+1}\).

Since the first coefficient row \((b_{1i})_i\) pairs nontrivially with \(y\), it pairs nontrivially with some evaluated column.
Its contributions for this column cannot all lie in vanishing parts supported only on the first index.
In a mixed minimal part equal exponents come from different indices because the coefficients for each index have already been collected.
If all exponents of the part are distinct, sorting and subtracting the least gives a list satisfying every hypothesis of C1827 (1), including nonvanishing of every nonempty proper subsum.
Its length is between two and \(h\#S_0\), and the logarithm of twice the coefficient bound is \(O_{r,h}(\log(2R))\).
Each admissible list gives boundedly many signed exponent differences.
Subtracting both possible orientations of the offset differences recovers a list containing the required positive time difference.
Uniformity requires no bound on the offsets themselves.

### Projection and counting

Common multiples of the periods give inclusion of the corresponding kernels after raising to the larger exponent.
The union is invariant under both directions of the action, and torsion-freeness identifies its intersection with \(H\) after rationalization.
For a nonzero localization the generating space spans over the fraction field, so the chosen functional survives on at least one generator.
Evaluation at a transcendental number preserves this nonzero value.
For zero localization each generator has a Laurent annihilator, giving a finite span of translates in both directions.
If all eigenvalues there had finite order, a common power of the action would be unipotent, contradicting the choice of generating space.
The left eigenvector at an eigenvalue of infinite order cannot vanish on every generator since it would vanish on every translate.

Each map annihilates the polynomial part of its module because \((\lambda^m-1)^k\ne0\).
The successive kernels drop rational dimension until their intersection lies in \(P_{\mathbb Q}\).
Thus some step detects at least one of the \(x_j\) in (2), and at the first such step all the \(x_j\) lie in the current space.
The arbitrary extensions therefore represent their images in the scalar box, while equivariance is used only on the actual module.
The projected sum vanishes and has at least two surviving terms.
If every label is in \(P\), the assertion is vacuous.

For two indices the signed difference, including zero, determines the ordered pattern.
In a longer minimal relation the merged pair is a proper subsum and hence gives a label outside \(P\) after shifting back.
Every proper subsum after merging lifts to a proper subsum before merging.
The doubled generator list works even for zero difference, since repeated generators are allowed.
For fixed merged indices and signed difference the shorter ordered pattern determines the original one up to translation.
Induction uses at most \(h-2\) doublings, so the products of the bounds remain polynomial in \(\log(2R)\) with constants depending only on \(r,h\).
For an arbitrary relation, successive removal of minimal parts leaves a sum in \(P\) and never yields a singleton part.
Each part costs one choice of position in the window and one pattern.
Summing over the bounded number of set partitions proves (3), also for repeated times.

### Constants and sources

The distinction between the two constants matters at \(R=1\) with natural logarithms.
For doubling on \(\mathbb Q\) with labels \(1,2,4\), the box already forces both differences one and two, since \(2^j\cdot 1-2^j=0\) for \(j=1,2\) and \(P=0\).
Yet \(\sup_{C>0} C(\log 2)^C=1/(e|\log\log 2|)<2\).
The polynomial bound in the text has the usual separate prefactor and degree.

The chain argument is the case of the Hilbert basis theorem for a ring generated by one element over \(\mathbb Z\).
I checked [The Stacks Project, Lemma 10.31.1, Tag 00FN](https://stacks.math.columbia.edu/tag/00FN) for this attribution.
The base ring is Noetherian by integer divisibility and evaluation gives the requisite quotient.
The submission supplies the proof locally.
The invoked C1827 estimate has the same statement and argument in its initial and reviewed decisions.
The [independent review of C1827](Yin_R_A1790_v1.md#finding) covers its uniform estimate, and the [review of C1826](Yin_R_A1789_v1.md#finding) covers the subset count and single-orbit comparison.
The latter comparison fixes the starting vector, whereas C1828 allows both labels to vary.
I found no outstanding source dependency in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1828 statement](../../claims/Yin_C_A1828_v1.md#statement) | Pair list for distinct times, minimal ordered tuples with repetitions, window count and uniform constants. |
| [Finding](#finding) | [C1828 argument](../../claims/Yin_C_A1828_v1.md#argument) | Whole proof including both scalar cases, module projections, merging, reconstruction and partitions. |
| [Finding](#finding) | [C1827 initial decision](../../claims/Yin_C_A1827_v1.md#decision-initial) | Original reference to the uniform exponent count (1) only. |
| [Finding](#finding) | [C1827 reviewed decision](../../claims/Yin_C_A1827_v1.md#decision-reviewed-exponent-patterns) | Same exponent count for minimal sums at units off torsion with bounded integral coefficients. |
| [Finding](#finding) | [C1826 reviewed decision](../../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Subset counting and comparison with hits of a single orbit. |
