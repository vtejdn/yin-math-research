---
author: Yin
---

# Independent review of superlinear determinant loss near a gapped singular matrix

## Finding

At 2026-12-25T05:48 UTC I independently checked the full statement and argument of [C1878 v1 through its initial decision](../../claims/Yin_C_A1878_v1.md#decision-initial) dated 2026-12-25T05:46 UTC.
The proof establishes (1)–(3), including the uniformity in the perturbation and the commuting determinant.
I found no mathematical gap or necessary correction.

I was an isolated reviewing agent outside proof development.
I read the fixed proposal and checked the arguments of its two mathematical inputs at the invoked scope before consulting [R1580](Yin_R_A1580_v1.md#finding) and [R1839](Yin_R_A1839_v1.md#finding) for coverage of those inputs.
I received no proposer discussion, defense or earlier review of this proposal.

### Construction and the inverse at zero

The finitely presented option of C1620 supplies the same \(V_*\) and generating list for every large \(M\), with at most \(3M\) signed terms counting generator labels separately.
For \(r\) terms, C1876 gives \(m=7\) and \(N=14M+2r\).
The only new signed label for a term \(b\) is \(-b\).
Separate departure and arrival positions prevent three successive \(Q\)-steps even for diagonal terms, and no \(P\)-target emits a \(P\)-edge.
There is a departure since the pencil is invertible, so \(Q^2\) is a nonzero partial permutation and the norm change is exactly \(|u|\).

The \(M\) cycles of \(PQ\) have length seven and identity return.
The [two kernel lifts in C1875](../../claims/Yin_C_A1875_v1.md#the-two-kernel-volumes) agree and give the constant columns on the fourteen cycle and image coordinates.
Each cycle contributes \(\log 7+\log 2\).
All other components are isolated vertices or single edges, with zero logarithm and inverse norm at most two for \(I-PQ\) there.
The two factors of norm at most two in C1875 (3) therefore give \(1/8\) as a lower bound for the positive singular spectrum.

After cutting the retained coordinates, a path visits at most thirteen vertices in each of two cycle segments and two private vertices.
An arrival comes after every departure, and no \(Q^2\)-edge skips a retained vertex.
There are at most three choices per step in either direction, of coefficient magnitude at most two for \(|u|\le1\).
This bounds both absolute sums of the finite path inverse \(W(u)\) independently of size, with at most one generator per product.
At zero all products are integral.
The vanishing Schur complement gives \(H(0)W(0)H(0)=H(0)\), and the gap and common kernel imply that the range of \(H(0)\) is exactly the orthogonal complement of that kernel.
Compressing \(W(0)\) on both sides thus gives the Moore–Penrose inverse there extended by zero.
Each scalar factor \(I-f\) has denominator dividing fourteen and absolute row and column sums at most two, giving the denominator bound \(196\) without increasing word lengths.

### Inversion and spectral counts

For each connecting path the departure gives \(u\), the label acts on the left by \(-b\), and the arrival supplies another \(u\).
The closing subtraction therefore gives \(u^2B\).
In retained and complementary coordinates the graph column and adjoint graph row are
\[
  J_R=\begin{pmatrix}I\\-K^{-1}H_{21}\end{pmatrix},\qquad
  J_L^*=(I,\,-H_{12}K^{-1}),\qquad K=H_{22}.
\]
Block multiplication gives the stated two-sided inverse in this order, also for complex \(u\).
The retained compression is a submatrix, so its weighted coefficient sum is bounded by the full sum.
The path bounds and the sparse couplings give an \(O_\rho(M)\) sum for each graph and for \(W\).
Consequently
\[
 \|B^{-1}\|_\rho\le |u|^2\|H(u)^{-1}\|_\rho
 \le C_\rho\big(M+M^2\|B^{-1}\|_\rho\big).
\]
The two estimates of C1620 (2) absorb the polynomial factors for each fixed weight since \(\theta>0\).
The same matrices work at all weights and the bounds hold through \(|u|=1\).

The retained identity makes \(J_R\) bounded below by one.
For \(y=J_Rx\ne0\) with \(x\) in the spectral subspace of \(|B|\) up to \(h\), the ratio \(\|H(u)y\|/\|y\|\) is at most \(|u|^2h\).
Every nonzero vector in the spectral subspace of \(|H(u)|\) strictly above this threshold has a larger ratio.
Thus projection onto the subspace up to the threshold is injective on the graph, and polar decomposition gives the trace inequality even if the projected image is not closed.
This keeps any atom at the upper endpoint and invertibility removes zero.
Since \(B\) and \(B^*\) have zero kernels, C1876 (3) has zero correction and scaling on the full support of trace \(M\) contributes \(2M\log|u|\).
These comparisons use precisely the mass, depth and logarithm of C1620 (2) with the stated \(\gamma\).

### Clearing the denominator

Scaling by \(L\) adds \(N\log L\) to the logarithm and changes the spectral threshold to \(L^{-1}\exp(-cM^\theta)\).
The resulting cost \((N-2M)\log L\) is at most \((18c_0+o(1))M^{1+\gamma}\), leaving a positive loss constant when \(c_0<c/36\).
The inverse satisfies \(\log\|A^{-1}\|_\rho=\log L+\Theta_\rho(M^\theta)\), with \(0<\gamma<\theta\).
The elimination uses the same permutation on rows and columns and a unit triangular pivot before evaluation of labels.
Hence the commuting determinant is \(L^N L^{-2M}\det B(X)\), and C1620 (1) gives the claimed nonzero coefficient and divisibility.

### Sources and limits

I found no missing source at the invoked scope.
The retained [bounded multiplicativity calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [triangular block formula](../literature/HS07/Yin_U001.md#block-trace-weights) apply to the invertible factors with the matrix trace summed on the diagonal.
At zero the cycle and kernel calculation supplies the logarithm omitting zero separately.
I used the proved prerequisite results at their indicated scopes without repeating their full proof chains or primary-source audits.
This finding covers the growing families in C1878 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1878_v1.md#statement) | All quantifiers, sizes, labels, kernels, estimates (1)–(3) and commuting determinant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1878_v1.md#argument) | Whole proof including path bounds, common kernel compression, weighted block inverse, trace comparison and scaling. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Finitely presented group, term counts, commuting monomial (1), mass, loss and all weighted bounds in (2). |
| [Finding](#finding) | [C1876](../../claims/Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Degree zero with at most three terms per row and column, complementary paths, cycle calculation, exact elimination and logarithm at injectivity. |
