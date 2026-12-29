---
author: Yin
---

# Heights of generalized eigenvalues and pencil multiplicities in C2294

## Finding

At 2026-12-29T09:05 UTC I independently reviewed for Yin the whole statement and argument of [C2294 v1 as proposed](../../claims/Yin_C_A2294_v1.md#decision-initial).
I worked in a separate context and took no part in developing the proof.
I read the fixed proposal and the necessary mathematical inputs without proposer discussion, defenses or prior findings.
The argument establishes (1)–(3), the asserted uniformity, the exclusion for the specified law and the amenable case.

### Scalar estimates and rational trajectories

The lattice index counts one factor of \(a\) for each degree from \(d\) through \(N\) by primitive divisibility.
Thus its covolume differs from \(a^{-n}\) by a fixed factor, exactly the scale of the box since each complex pair contributes two real dimensions.
The nonzero evaluation vector has no zero coordinate by irreducibility.
The two Vandermonde inversions control the coefficients for roots of modulus at most one and greater than one respectively, with a fixed extra factor \(|\lambda_i|^{d-1}\) in the latter case.
This proves the restriction estimate even for Hilbert space coefficients and allows the root zero.
In (4) the lattice sums agree in both directions by binomial expansion on a lattice stable under \(\xi\).
Fixed commensurability factors disappear after dividing the log index by \(n\), leaving only the archimedean loss of at most \(\log 2\).

C676 applies to the actual rational closure under the stated determinant sign.
The graph intersections in (6) use only coordinate permutations and direct sums with full spaces.
The affiliated-column operations of C837 preserve the dimension calculations even for unbounded \(T\).
For integral \(T\) the nonzero squared singular values of the graph equation come from \(I+TT^*\), with the same trace law as \(I+T^*T\).
In (7) the integral polynomial maps separate the coprime summands onto distinct coordinate blocks.
Their norms are bounded independently of trajectory length and their ranks on the trajectory spaces are bounded by \(k\).
On each block the short integral map has full restricted rank, so (5) with nonnegative image height gives the claimed lower bound.
Complex splitting is used to check containment and dimensions, with the height still evaluated on rational spaces.
On each primary summand the dimension losses under successive applications of \(F(T)\) telescope to its full dimension.
The shortening at each step costs a bounded term for fixed \(l,F\).
Taking \(n\) to infinity first therefore counts every generalized eigenspace with the height of its root, without a uniform error assumption in \(l\) or \(F\).

### Pencils and complex coefficients

Prefixing zero identifies the kernel of first-coordinate projection, and truncation nests the first-coordinate images.
The diagonal perturbation gives the lower bound \(lg\) by upper semicontinuity of nullity.
Any increment below \(g\) would contradict this bound at large lengths.
For (8) both constraint ranks are at most \(Nk\), with norm bounds given by the base and its square, yielding the factor three.
In (9) the dimension cost of the restriction is at most \(l\nu(A+\xi B)\).
The recurrence gives \((T_\xi-\beta I)x_j=\beta T_\xi x_{j-1}\), and invertibility on the generalized \(\beta\)-space makes projection to the last coordinate injective.
At each \(\xi\) the remaining parameters give distinct values of \(\beta\), so coprime powers bound their total generalized multiplicity by \(k\).
Coincidences across characters add in the direct sum before applying the rational graph bound.
By C1022 each fixed positive excess of the ordinary nullity occurs at only finitely many parameters.
For a fixed list and length the discarded characters have vanishing proportion, and the \(\log 2\) loss in (4) costs at most \(k\log 2\) after normalization.

The common denominator in the multiplication matrices is independent of \(z\), so at \(t\) the same nonzero scalar multiplies both coefficients in every chain equation.
In the scalar extension argument C476 applies with determinant constant zero, including to embeddings acting on the pencil parameter.
Each conjugate has the same generic nullity, and the already established total mass bound permits a common algebraic test point with arbitrarily small total excess.
At each fixed algebraic parameter C476 and lower semicontinuity give maximal rank at the independent tuple for both the pencil and the length systems.
C1022 then bounds each exceptional grid proportion by the proportion of zeros of a nonzero polynomial, which tends to zero.
The shifts act on coordinates over the original group.
Dividing by \(N^s\) leaves the coefficient bound independent of labels, list and length.
The loss \(l\epsilon\) disappears at fixed length before passing to the limit in \(l\).
C837 gives uniform graph equations for a fixed expression, and their lift kernel contributes exactly \(ld_0\), canceled by the generic nullity term.

### Consequences and scope

On a reducing corner of positive trace the atoms of C2292 (11) contribute at least a positive multiple of \((1-\rho)\log 2\sum_{j\ge0}(2\rho)^j\), also after trace-preserving inclusion.
This diverges even at equality.
In the Følner argument the absolute value of the lowest nonzero Gram coefficient is the product of the positive Gram eigenvalues and is at least one.
The limiting mass of exact zeros is at most the kernel mass, so the correction to the clipped logarithm has the required sign.

I checked the declared project inputs at their interfaces, without reauditing their proofs or assessing Task completion.
I treated elementary polynomial divisibility and characteristic-zero field theory as background.
External source identification was outside this review.
The proposal gives no precise source locators for Gauss's lemma or the known amenable determinant bound.
It proves the latter locally.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2294_v1.md#statement) | All hypotheses, multiplicities, bounds, uniformity and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2294_v1.md#argument) | Whole proof from the scalar maps to the amenable determinant sign. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Condition 2, submodularity and integral restriction bounds. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated columns, relative inverses and graph systems. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial rank sublevels for the one-variable and grid averages. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for conjugates and algebraically independent tuples. |
| [Finding](#finding) | [C2292](../../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Atoms and weights in (11) for the reducing corner. |
