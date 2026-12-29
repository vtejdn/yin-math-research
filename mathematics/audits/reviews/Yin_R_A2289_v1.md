---
author: Yin
---

# Independent review of the finite test for slow singular decay

## Finding

At 2026-12-29T12:03 UTC I found the full statement and argument of [C2322](../../claims/Yin_C_A2322_v1.md#statement) sound.
I checked the proposal through its initial decision at Git blob `4e7881fc4b363817d966adca475c0da9fe71ffc9`.
I reviewed the proposal as an isolated agent outside proof development, then checked the indicated fixed inputs and the scope of the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no development discussion, author defense or prior review conclusions.

### Elimination and the exponent

On \(K^\perp\) separation gives an element of the real span of the constraint functionals, since their common nullspace is a linear subspace.
Nonnegativity on rank-one forms makes its representing matrix positive semidefinite.
Every form satisfying the equations and killing \(K\) must therefore annihilate each vector in the diagonalized sum.
For the other step, (1) preserves the Gram matrix on the starting slots, so the partial translation descends even through dependencies.
The relation \(gc-zc\in K\) survives every further quotient and forces the class of \(c\) to vanish in any passing one.
Thus each strict enlargement is necessary and a successful terminal kernel is least.

The row convention gives \(R(gc)=gR(c)\) and the vector Gram entries depend only on the indicated differences and columns.
Projecting the slots to \(K^\perp\) changes their images by \(O(s^\delta)\) on the current range, uniformly on its unit sphere.
Boundedness of the remaining factors gives the same error in the entries, hence the square root estimate without trace loss.
In an eigenvector step the regular trace gives Haar measure for \(g\ne1\) by torsion-freeness.
An arc cut of radius \(b\) costs \(O(b)\) by the polar decomposition of the map into that cut and leaves an error \(O(s^\delta/b)\).

In the last one-dimensional quotient write the identity slots as \(k_j+\alpha_j c\) with \(k_j\in K\).
On unit vectors one has \(1\le O(s^\delta)+\|\alpha\|_2\|R(c)\eta\|\), so either the range is empty or the last image norm has a fixed positive lower bound.
Projection of this image into a sufficiently large arc of radius \(C_1s^\delta\) is injective on the range by the bound on \((g-z)R(c)\).
A final positivity enlargement instead leaves zero range for small \(s\).
Every trace charge thus involves at most \(d-1\) halvings, giving (2) and injectivity since the count includes zero.
For \(d=0\) the identity slots already give the gap.
The finite choices can all be held fixed on identical data, with \(N_D(s)\le k\) away from zero.

### Finite sets and the logarithmic module

Restriction preserves a pass since the identity slots detect nonvanishing and a smaller partial eigenvector persists.
This orders the least kernels by inclusion.
Finite witnesses for translation, the row relations and any proposed eigenvector then suffice in the directed union.
For a finite-dimensional \(W\), use a form realizing the least kernel on the enlarged witness set.
This keeps the chosen basis independent, and the finitely many witnessed equations span the required real linear constraints on forms.
Conversely the inner product on the span of the translated generators gives each pass.
In the marked quotient argument \(s_n<(k/n)^n\) implies \(s_n\to0\).
Each limiting finite test stabilizes, including row cancellations and all possible translates of a nonzero row into the given set.
The limiting group is torsion-free by stabilization of each power relation, so a failed test there contradicts the sequence by the uniform estimate or gap.

For (6) the open high projection lies under \(p_t\) and meets a good projection trivially, giving the claimed trace comparison without commutativity.
Monotone strong limits for \(p_t\) and continuous approximation give measurable counts.
Finite intersections add at most the sum of the trace losses, and bounded factors are absorbed by reducing the exponent.
The extra cut for \(BC\) costs at most \(N_B(e^{-at/2})\), integrable by rescaling, and gives the asserted bound for \(C\).
This proves injectivity for every such rectangular \(B\) on the same quotient.
For \(I\) the high projection is \(p_t\), while \(Dp_t\) has norm at most \(e^{-t}\), giving a nonzero solution in the divergent case.
In the integrable case \(D\) itself must act injectively on any such module.
For (3) a separating functional uses finitely many adjoint identities, whose error rows admit one common good projection.
The resulting sum of squared norms is uniformly \(O(e^{-bt})\), forcing each representative into \(\mathcal J\) after decreasing the exponent and contradicting nonzero separation.
Taking \(a=g\) and testing \(g-z\) gives the two group properties for group-ring inputs.

### Scalar consequences and sources

In the torsion-free scalar case \(d\le2\) forces a pass under the stated failure of square root decay.
Pairwise independence then forces rank two and identifies the kernel with the row span.
A repeated nonidentity ordered difference would give a nonidentity translation acting isometrically on the entire two-dimensional complex quotient and hence having an eigenvector.
For real rows conjugation preserves the kernel, so averaging gives (4) with \(|r|<1\).
A chord of the unit circle with nonzero midpoint is determined by that midpoint, proving the signed four-slot exclusion.
The example on the infinite cyclic group passes on its three slots, but a circle zero would require two distinct nontrivial cube roots as \(z,z^3\), which is impossible.

C2319 supplies both losses in the single scalar component under its injectivity, product, equal-law and unequal-modulus hypotheses.
Undoing the row unitaries and common right unitary preserves singular laws, and taking the Gram doubles the logarithm.
Minimal solutions span by support reduction and the original pair ensures full support in each projection.
For real rational data the multiplier is real by the nonzero product, so real solutions span after complexification.
On four signed slots dimension at least two would contradict the exclusion, while the original factor supplies dimension at least one.

I found no missing source input at these interfaces.
C1935 and C2304 supply the indicated antecedents, with the integrable trace loss in (6) justified anew.
I used C2319 at its fixed proved scope and did not re-audit its upstream chain.
The claim gives a necessary test for slow decay, and this review makes no finding on completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2322_v1.md#statement) | All finite and global assertions, uniformity, logarithmic equivalence, scalar consequences and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2322_v1.md#argument) | Both eliminations, trace estimates and terminal exponent, directed union, marked quotients, module and inner products, scalar proof and example. |
| [Finding](#finding) | [C2319](../../claims/Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Minimal solution spans and the four scalar Gram losses transferred to the original stacks. |
| [Finding](#finding) | [C1935](../../claims/Yin_C_A1935_v1.md#decision-reviewed-form-constraints) | Positive separation and the earlier square root estimate on small singular spaces. |
| [Finding](#finding) | [C2304](../../claims/Yin_C_A2304_v1.md#decision-reviewed-decay-exponents) | Positive-exponent row quotient and spectral cut comparison for the signed Gram string. |
