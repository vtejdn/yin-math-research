---
author: Yin
---
# Bounding the size of a free pencil that retains rank and lowers the logarithm

For a pencil linear in free Haar unitaries, bounded rank and a rank grid on the coefficients allow simultaneous deletion of rows, columns and letters.
All retained coefficients are original entries.
The logarithmic determinant omitting zero can only go down.
This allows testing a common lower bound on finite matrices with a bounded number of coefficients even when the initial operator has countably many rows, columns and letters.

I obtained the argument on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the least maximizer of [C883](Yin_C_A0883_v1.md#statement) and the [countable extension in C1572](Yin_C_A1572_v1.md#recovering-the-coefficient-space).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Let \(\mathcal R\subseteq L^0(M)\) be a unital complex star-regular algebra with matrix ranks in \(d^{-1}\mathbb Z\) for an integer \(d\ge1\).
Consider a bounded matrix
\[
                        T=\sum_{\alpha} A_\alpha\otimes u_\alpha     \tag{1}
\]
over the tensor product of \(M\) with the von Neumann algebra of a free group, where the \(u_\alpha\) are distinct members of a free basis and the trace on that factor is the group trace.
Rows, columns and letters may be finite or countable.
Boundedness refers to the whole operator on the Hilbert space direct sums.
The identity is one of Fourier coefficients, with no other group coefficients allowed, and all entries of the \(A_\alpha\) belong to \(M\cap\mathcal R\).

Use summed trace and suppose \(r=r(T)\), the range dimension, is finite.
For a bounded matrix \(B\) of finite rank put
\[
              \mathcal P(B)=\mathrm t\big(\mathbf1_{(0,\infty)}(|B|)
                            \log |B|\big),
\]
with value zero assigned at zero before integration and allowing \(-\infty\).

Then \(dr\) is an integer.
There are sets of at most \(dr\) rows and \(dr\) columns and a set of at most
\[
                              (dr+1)(d^2r+1)-1                     \tag{2}
\]
letters such that the matrix \(S\) given by keeping those rows, columns and letters satisfies
\[
                    r(S)=r,\qquad \mathcal P(S)\le\mathcal P(T).   \tag{3}
\]
The bound on letters can be replaced by \((dr+1)(dn+1)-1\) if the chosen column set has size \(n\).
One can retain all original columns instead when there are finitely many, with \(n\) then their number.

In particular for arbitrary \(\mathcal D\subseteq M\cap\mathcal R\) containing zero, at any fixed positive rank the infimum of \(\mathcal P\) for (1) with all coefficient entries in \(\mathcal D\) equals the infimum under the three size restrictions.
This applies to a whole family of such coefficient algebras and allowed entries with the same denominator \(d\).

## Argument

### Selecting rows and columns

Every finite rectangle has rank in \(d^{-1}\mathbb Z\) by [C883](Yin_C_A0883_v1.md#polynomial-ranks-and-coefficient-restrictions) and the argument for (5) of C1572 with infinitely many letters.
The latter uses only a tracial coefficient algebra and a tensor independent free group with its canonical trace.
Indeed the terminal deletion identity holds entrywise, and stabilization of the finite-letter maxima and least maximizers requires only the grid on \(\mathcal R\).
Thus the same formula and least maximizer in \(\mathcal R\) apply here.

Finite rectangles attain the full rank.
Indeed, restricting first to finitely many columns gives an increasing exhaustion of the closed image, and then for each such restriction one can exhaust the image of its adjoint by retaining finitely many rows.
By normality of trace and polar decomposition the supremum of rectangle ranks is \(r\), so the assertion follows from the grid.
Start with a finite rectangle attaining it, with all columns if requested.
Add rows from this rectangle only when they increase rank.
A redundant row remains redundant since its kernel contains the common kernel so far.
Every increase is at least \(1/d\).
Run the same selection on columns using the adjoint, unless keeping all columns.
The ranks tested on adjoints are ranks of rectangles of (1).
The resulting finite matrix \(T'\) has the prescribed size bounds and rank \(r\).

Restriction does not increase \(\mathcal P\) when the rank is retained.
For a row restriction compare the two Gram matrices on their common input.
They are ordered with equal supports since the larger has finite rank and the two ranks agree.
On that support apply monotonicity of trace log after adding a positive scalar, and pass down to zero.
Use the adjoint for a column restriction.
This also works for the reduction to the first finite rectangle.
For \(r=0\) the empty matrix suffices, so assume \(r>0\).

### Selecting the letters

Use \(n\) for the number of retained columns and \(B_\alpha\) for the restricted coefficients.
For a finite set \(J\) of letters let \(E_J\) be the least maximizing coefficient projection for
\[
           \beta_J=\max_e\left\{\mathrm t(e)
                     -r([B_\alpha e:\alpha\in J])\right\},
\]
with horizontal concatenation, including the empty list.
Thus the pencil on \(J\) has rank \(r_J=n-\beta_J\).
Start with the empty set and increase it until \(r_J=r\).
If \(r_J<r\), some unused coefficient \(B_\alpha E_J\) has image outside the closed span of the current coefficient images at \(E_J\).
Otherwise that projection gives \(\beta_J\) even for the full list and forces \(r\le r_J\).
Add one such letter.

The objective has decreased strictly at \(E_J\), and cannot increase anywhere.
Consequently either \(r_J\) increases, or the new least maximizer strictly contains \(E_J\), since in the equality case every new maximizer maximized the earlier objective as well.
Hence the pair
\[
                              (d r_J,\ d\,\mathrm t(E_J))
\]
increases strictly in lexicographic order.
Its coordinates are integers from \(0\) to \(dr\) and \(0\) to \(dn\), respectively.
This gives the asserted termination bound.

### Comparing the logarithms

Write \(S\) for the resulting pencil.
For \(\epsilon>0\) apply the [regularized subharmonic comparison of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) to
\[
       B(z)=S+z(T'-S),\qquad
       h(z)=\tfrac12\mathrm t\log(B(z)^*B(z)+\epsilon I_n).
\]
Here \(B\) is a bounded-operator polynomial in one scalar.
Equivalently the mixed derivative is half the trace of
\[
   R^{-1} B'^*(I-B R^{-1}B^*) B',\qquad R=B^*B+\epsilon I_n,
\]
which is nonnegative by cyclicity and singular value calculus.
For \(|z|=1\), multiplying just the unused free generators by \(z\) preserves the trace, implemented by the corresponding group character on the word basis.
This works for the Fourier series in (1), so \(h\) is constant on the unit circle.
Thus \(h(0)\le h(1)\).
Subtract \(\tfrac12(n-r)\log\epsilon\) from both sides and let \(\epsilon\downarrow0\).
Equality of ranks gives \(\mathcal P(S)\le\mathcal P(T')\), as needed.

The selected coefficients are restrictions of individual matrices \(A_\alpha\).
This gives one infimum inequality and inclusion gives the other.

## Current assessment

[Selected decision](#decision-reviewed-pencil-selection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:14 |
| status | open |
| reason | The rank and logarithm comparisons in both selections await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded size extraction for a fixed finite rank, countable operators and the infimum identity. |
| argument | [Argument](#argument) | Attainment and selection of rectangles, lexicographic letter selection and regularized logarithms. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel and least coefficient projection, including the rank grid. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-initial) | The countable-letter argument for (5) with a tracial coefficient algebra. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Regularized subharmonic comparison on a finite corner. |

### Decision reviewed-pencil-selection

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:18 |
| status | proved |
| reason | I accept the simultaneous selection. The grid bounds the length of the sequence of changes of rank and of least maximizer, while the independent phases preserve the one-sided logarithmic comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded size extraction for a fixed finite rank, countable operators and the infimum identity. |
| argument | [Argument](#argument) | Attainment and selection of rectangles, lexicographic letter selection and regularized logarithms. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel and least coefficient projection, including the rank grid. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | The countable-letter argument for (5) with a tracial coefficient algebra. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Regularized subharmonic comparison on a finite corner. |
| review | [R1533](../audits/reviews/Yin_R_A1533_v1.md#finding) | Independent inspection including countable sizes, both letter bounds, divergent logarithms and the infimum equivalence. |
