---
author: Yin
---

# Independent review of the logarithmic lower bound under changes of directed weights

## Finding

At 2026-12-26T02:38 UTC an isolated review agent for Yin checked the full statement and argument of [C1891 v1](../../claims/Yin_C_A1891_v1.md#statement) and the five direct dependencies at their uses below.
The reviewer had no part in developing the proof and formed the initial finding from the fixed mathematics before checking the selected decisions.
No prior review, development discussion or author defense was supplied.
The argument establishes the stated conclusions, including the alternative under recurrence.
This finding covers the cited interfaces without repeating the full proofs of the dependencies or assessing Task completion.

### Convexity and the radial limit

Each closed lifted walk has total potential increment zero, so its contribution to the trace is unchanged even when the potential is unbounded.
The diagonal phases still define a unitary on the regular Hilbert space and commute with \(D\).
Conjugation therefore preserves the diagonal vector states used in the summed trace after functional calculus, regardless of equivariance of that unitary.
The differentiation in [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) applies to both analytic families on compact parameter sets.
For the pencil one scales by \(\epsilon^{-1/2}\) and adds the constant \(k\log(\epsilon)/2\), using equality of the traces for the two orders of the squared modulus.
The resulting convex inequalities survive the decreasing limit, even at a zero determinant.

For fixed \(n\), the damping subtracts \(nM\) from a sum of \(n\) increments each at most \(M\).
This bounds the regularized power logarithm above on the positive half-line, so convexity makes it nonincreasing there.
Applying the same argument to the opposite direction and using the scalar error bound \((\log 2)/2\) per unit of trace gives (6).
For \(M>0\) the interval \(|t|<\log(v/u)/M\) works for every \(n\), and for \(M=0\) the direction is zero.
Thus no uniform choice of \(b\) as \(v\) varies is needed.

With the state \(\mathrm t/k\), [C1865 (2)](../../claims/Yin_C_A1865_v1.md#statement) gives \(v^n|\mathrm t(X^n)|\le k\) independently of the chosen \(b\).
Letting \(v\) increase to one at each fixed \(n\) gives absolute convergence of the power series for \(u<1\).
For \(uX_{b+td}\) the boundary formula in C1865 now evaluates the logarithm by this series, since the extra radial parameter can tend to one by absolute domination.
Factoring out \(D\) adds \(\ell(D)\) by [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The finite constant value on the interval is a global minimum along each line by convexity.
Upper semicontinuity at \(u=1\) gives the claimed lower bound, while C1865 applied to \(X_b\) under the endpoint hypothesis gives equality even if the limit is \(-\infty\).
The radius criterion uses the strict slack \(1/v>1\), so attainment of the infimum of radii is unnecessary.

### Integral comparison and recurrence

Closed walk domination and [C1886 (2)](../../claims/Yin_C_A1886_v1.md#statement) bound the sum of absolute values with factors \(1/n\) by \(\ell(D)\).
This justifies the endpoint series in (4), and the finite lower bound excludes a kernel by faithfulness.
Under the return hypothesis each lifted component in a diagonal type block projects onto every type in that block.
Right translations therefore identify all its lifted components, and a closed walk never leaves the block.
The [finite component bound](../../claims/Yin_C_A1886_v1.md#components-and-the-finite-case) passes to the dominated powers by entrywise absolute values.
The norm spectral radius formula then gives sublinear positive logarithms, including when the radius equals one.

In an infinite component the first visit weights are nondecreasing in \(u\).
For \(u\ge 1/2\) the bound \(F_u(x,y)\le 1/F_{1/2}(y,x)<\infty\) follows from the product inequality and strong connectivity.
For \(x\to y\), a fixed path from \(y\) to \(x\) followed by returns at \(x\) forces \(u k_e G_{xy}(u)\to\infty\).
Thus [C1890 (3)](../../claims/Yin_C_A1890_v1.md#finite-sets-and-the-weight-of-an-exit) forces the product of the two limiting first visit weights to equal one on edges.
The product inequality propagates this equality along paths, and its reverse applied to the reciprocal weights gives exact multiplication on triples.
Consequently \(p(y)-p(x)=-\log F(x,y)\) is independent of the chosen origin and invariant under translation of the edge.
Recurrence removes the empty walk term in the first step identity, whose sum has only finitely many outgoing edges.
This yields column sums one for every changed nonnegative power.
Each length \(n\) type path lifts uniquely from a prescribed initial coordinate or to a prescribed terminal coordinate.
Summing over one representative per type therefore gives the same total for rows and columns, equal to the block size.
The resulting square root norm bound for the dominated powers suffices at \(v=1\).

For any global admissible change, each diagonal block has finite logarithm and hence an inverse in the logarithmic ring of C513.
Block elimination uses finitely many shears in that ring, each of logarithm zero, so the block bounds add just as the closed walk traces do.
The equality assertion concerns separate choices on the diagonal blocks and requires no extension of those choices to a common potential across blocks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1891 statement](../../claims/Yin_C_A1891_v1.md#statement) | All hypotheses and conclusions, including the endpoint and separate block attainment. |
| [Finding](#finding) | [C1891 argument](../../claims/Yin_C_A1891_v1.md#argument) | Whole proof, from the analytic changes through the triangular factorization. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Differentiation of the regularized trace logarithm for bounded analytic matrices. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial formula (2) with the normalized trace, including the extended boundary value. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity, inverses with integrable positive logarithm and elementary block shears. |
| [Finding](#finding) | [C1886](../../claims/Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Return series bound (2), restriction to components and finite spectral radius bound. |
| [Finding](#finding) | [C1890](../../claims/Yin_C_A1890_v1.md#decision-reviewed-directed-returns) | First visit decomposition, product inequality and edge estimate (3) at recurrence. |
