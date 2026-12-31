---
author: Yin
---

# Independent review of rank and logarithmic bounds from a free interval of conjugates

## Finding

At 2026-12-31T02:32 UTC I found the full statement and argument of [C2654 v1](../../claims/Yin_C_A2654_v1.md#statement) valid, including all three strict width bounds, the determinant sign for integral coefficients and the uniform distribution estimate.
I reviewed the working copies identified below as an isolated agent with no role in proof development.
I read the claim and the contract, then the mathematical inputs C1579 and C2460, without prior findings, development discussion or author defenses.
I checked those inputs at their actual uses and took their underlying results as given.
The source references identify the needed assertions, and I found no missing external premise in the argument at this scope.
This review covers neither the transitive source proofs nor completion of A0006.

### Rank comparison

For the constant instance of C1579 the trivial kernel, unit projection and scalar coefficients give normalized corner trace equal to the regular trace.
The diagonal copy of the free group supplies distinct labels, each homogeneous unit has the required representative at every site, and the rank of a constant matrix survives the rank quotient unchanged.
The path argument works for each nontrivial finitely generated subgroup because it acts freely on the Cayley tree and a spanning tree of the quotient leaves free generators for its loop group.
Thus local indicability holds, and the division rank is integral.
Evaluation in \(G\) preserves the normalized Sylvester rank axioms, including additivity on direct sums and the triangular lower bound by kernel and closed image of the projection to the second output block.

I also checked the pointwise domination needed in (5) directly for these evaluations.
One can linearize each word by introducing one variable per successive letter acting on its input, starting at the right.
For a generator \(g\) use \(y=gx\), and for its inverse use \(gy=x\).
The word outputs and the auxiliary equations together give a pencil \(A=A_0+\sum_g A_g g\) involving only positive generators.
Eliminating the triangular auxiliary system with invertible diagonal recovers \(X\), so the pencil rank exceeds the original rank by the same auxiliary size in both groups.
Write \(q\) for its input size, \(K=\ker A_F\), \(U=\{x(e):x\in K\}\) and \(D=A_0U+\sum_g A_gU\).
Right translation shows that every vector in \(K\) takes values in \(U\).
The restriction from \(U\)-valued to \(D\)-valued vectors has dense image.
Indeed, for each \(g\), let \(P\) project onto the component containing \(g\) after deleting the edge from \(e\) to \(g\) in the left Cayley tree.
For \(x\in K\) the commutator \(PA_Fx-A_FPx\) is supported at \(g\) with value \(A_g x(e)\), since only that edge crosses the cut.
It lies in the restricted image, so each vector orthogonal to that image has value at \(g\) orthogonal to \(A_gU\).
Right translation gives this orthogonality at every site for every \(g\).
The equation at \(e\) gives \(A_0U\subseteq\sum_g A_gU\), hence the orthogonal complement in the target is zero.
Consequently \(\operatorname{rk} A_F=q-\dim U+\dim D\), an upper bound in \(G\) since the same coefficient maps send \(U\) into \(D\).
This verifies the direction of comparison even when the evaluation identifies group elements.

### Sections, rank and logarithm

The polynomial of degree at most \(2l\) is norm continuous up to the circle, where the height character is implemented by a diagonal unitary fixing the identity vector and the extra scalar preserves singular values.
Thus C2460 applies with dimensions \(n,m\) and its original subspace traces.
The block height \(i-j-l\) cancels against the row and column powers.
At each kernel letter the new exponent is \(l-i+p\) with \(-l\le p\le l\), so the inclusive interval has \(k+2l+1\) places.
Conjugating the given free list translates it to start at \(-k\) when \(k+2l<W\).
In \(F\), grouping a reduced product by consecutive equal heights leaves nonempty words in the kernel letters separated by nonzero powers of \(a\).
The subgroup identification therefore preserves the summed trace by right cosets, including in an ambient group.
The gauge is unitary on inputs and outputs, and the earlier rows vanish precisely on the transported subspace \(K_k\oplus U\) of C2460.
The projection onto this subspace and the compressed last-row Gram operator have the same spectral laws under the identification, including the trace of the restricted domain.

In \(F\), section rank differences are integers, including the first rank with the empty section of rank zero.
A deficit at \(k=2lr\) would give at least \(k+1\) in the sum bounded by \(2lr\).
The strict width bound permits transfer at this \(k\), and C2460 bounds the transferred rank above by \(\operatorname{rk}X_G\).
Together with (5) this gives equality throughout.

The finite permutation construction detects every prescribed nonempty reduced word by following its trajectory from the identity.
The resulting finite group traces converge on each Gram power, giving weak convergence by polynomial approximation on a common compact interval for squared singular values.
With trace divided by group order, the nonzero Gram coefficient gives nonnegative omitted logarithm even for rectangular or zero matrices.
For \(0<\epsilon<1\) the coefficient of the zero mass in the corrected truncated integral is \(-\log\epsilon>0\), so upper semicontinuity passes the lower bound to the limit.
Decreasing convergence on the positive half-line follows by subtracting from a common upper bound.
This proves the free sign for every integral matrix required by C2460, including all initial coefficients beyond the degree, which are zero.
With price zero, C2460 (7) gives a nonnegative sum in C2460 (5), and the first projection has nonpositive logarithm.
Thus the free restricted row has nonnegative logarithm.
Its law transfers exactly, and equal ranks allow the first inequality of C2460 (6) in \(G\) without any prior logarithmic integrability there.

### Atoms, distribution functions and scope

At zero the mass is \(n-\operatorname{rk}X\).
At \(t>0\) polar decomposition identifies the two Gram eigenspaces at \(t^2\) in trace dimension, so the smaller square has size \(r\) and length bound \(2l\).
The complex rank statement applies at each \(t\) under \(W>4l(r+1)\).
For \(N=W-2l>0\) the last section index \(N-1\) still fits the interval.
The cyclic operator contributes \(N\) copies of the original law by Fourier transformation.
The wrap has rank at most \(2lr\) by both row and column support for \(2l<N\), and otherwise by total size \(Nr\).
Intersecting the low spectral space with the kernel of the difference loses at most that rank, and the strict high spectral space of the other operator has trivial intersection with the result, even at an atom.
The two comparisons therefore cost at most \(4lr/N\) after division, independently of all coefficients.
For \(l=0\) the first row already suffices and the wrap vanishes.
For integral square matrices the sign uses the exact unnormalized omitted-zero convention of A0006 v2.
The required height map and free interval restrict the admissible evaluations, leaving both general group classes and the unrestricted template question open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2654 v1 statement](../../claims/Yin_C_A2654_v1.md#statement) | All hypotheses, dimensions, coefficient classes, thresholds, atoms and uniform estimate. |
| [Finding](#finding) | [C2654 v1 argument](../../claims/Yin_C_A2654_v1.md#argument) | Whole proof, including both direct dependency applications, rank comparison, sign, transfer and cyclic estimate. |
| [Finding](#finding) | [C1579 v1](../../claims/Yin_C_A1579_v1.md#two-ultraproducts) | Constant free group instance of division rank and maximality. |
| [Finding](#finding) | [C2460 v1 truncated products](../../claims/Yin_C_A2460_v1.md#truncated-products) | Restricted row, rank sums, convergence and deficit bound in (1)–(3). |
| [Finding](#finding) | [C2460 v1 new directions](../../claims/Yin_C_A2460_v1.md#the-maps-on-the-new-directions) | Correction sign and equal-rank comparison in (5)–(6), including the tail-free first inequality. |
| [Finding](#finding) | [C2460 v1 prices](../../claims/Yin_C_A2460_v1.md#prices-on-an-initial-list) | Integral coefficients and zero price in (7) on the free group only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and restricted scope of the lower bound. |
