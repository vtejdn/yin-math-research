---
author: Yin
---

# One varying group element and the small singular values of a square system

## Finding

At 2027-01-02T04:02 UTC an isolated agent for Yin independently checked the full statement and argument of C3017 v1 and found no gap.
The reviewer had no part in developing the proof and received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs cited below, without development discussions, assessments or prior reviews of this claim.
The two constructions apply to all the specified injective evaluations of the same formal matrix.
Each construction chooses its own power of two \(D>N\) from its finite system before evaluation.
The scalar construction also takes the fixed reversing label as input.
Neither construction requires deciding injectivity or equality in \(G\).

### Logarithms and spectral comparison

The [calculation in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies in each finite matrix algebra with its group trace normalized first and the resulting logarithm multiplied by the matrix size.
I accepted multiplicativity with the kernel counted from the [HS07 author edition, pp. 3–7, Definition 2.1 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) at the recorded scope.
All operators here are bounded, so the positive logarithm is integrable.
A shear and its inverse are unitarily conjugate and have finite logarithms summing to zero.
Unitary pivots cost zero and scaling one row by \(D\) costs \(\log D\) in the summed trace.
These operations preserve injectivity and never subtract two infinite logarithms, so the omitted-zero identity also holds when the input logarithm is \(-\infty\).

For \(RTS\) the image under \(S\) of its spectral subspace for singular values at most \(u\) is closed and has unchanged trace dimension by polar decomposition.
On that image \(T\) has norm at most \(\|R^{-1}\|\|S^{-1}\|u\).
Projection to the spectral subspace of \(T\) up to this bound is injective there, since every nonzero vector in the complementary subspace has a strictly larger norm ratio.
Polar decomposition gives the trace inequality including the upper endpoint, and the inverse multipliers give the reverse comparison.
For each step take a common upper bound for \(1,\ \|R\|\|S\|\) and \(\|R^{-1}\|\|S^{-1}\|\), using coefficient sums for the finite shears and their inverses.
The product \(C\) of these bounds, including the final dilation when present, bounds every intermediate enlargement of the cutoff.
Thus \(u<1/C\) excludes all identity and unitary summands.
For \(a>0\), integrating the counting function against \(a u^{-a-1}\,du\) up to \(\delta>0\) integrates \(t^{-a}-\delta^{-a}\) over \(0<t\le\delta\) in the singular law.
The trace is finite, so comparison in both directions proves the moment assertion.

### Orthogonal ranges and the sparse matrix

The [character orbit in C1907](../../claims/Yin_C_A1907_v1.md#selecting-the-signs) has length \(D-1\).
No prescribed signs on two group elements are needed, so \(N\le D-1\) suffices even for \(N=1,D=2\).
The ranges of \(t^iP\) are the distinct character spaces for \(t^iPt^{-i}\), each of trace \(1/D\).
The partial isometries \(V_i\) have common initial projection \(P\), giving the stated products \(V_i^*V_j\) and integral \(D V_iV_j^*\).
The finite field and action are obtainable by finite search.
The table and conjugation relations give the normal form \(e t^m\) with \(e\in E\), deciding equality and placing torsion in \(E\).
This preserves the asserted order bound in the direct product and introduces involutions even for torsion-free \(G\).

In the [single-occurrence construction of C2174](../../claims/Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable) only the linear system, orthogonal separation and copying steps are needed here.
Ordering fresh variables by word evaluation makes their defining block triangular with pivots \(1\) or \(-y\), the latter solving \(z-yu=0\) for \(u\).
Even an unused variable constrained by \(-yu=0\) has a unitary pivot.
The \(h,w\) equations have identity pivots and substitution uses \(V_l^*yV_j=\delta_{lj}Py\) because the direct factors commute.
The resulting block is the identity off \(P\), and its restriction to \(P\) has the law of \(H(y)\) with trace multiplied by \(1/D\).
Thus the system is injective.
If \(H\) has size \(m\), scaling the first \(r=m+1\) rows clears all denominators and adds exactly \(r\log D\).
Replacing each column with its chain of occurrence copies adds one equality per extra copy.
Each copy meets at most two equalities and one occurrence, each partial sum meets at most two equations, and each binary addition uses three terms including its output.
The extra pivots are identities.
The last row uses separate copies for \(w\) and \(h\), leaving the coefficient \(-y\) alone in its position even if evaluated labels coincide.
This proves (1) and (3) with the required row and column counts.

### Scalar element

For \(X=y^{-1}\) the common reversing relation gives \(dXd^{-1}=y\) and \(dXd^{-1}X=1\).
Thus even constant words can end in \(X\) without changing their order of multiplication.
Substituting the auxiliary equations from largest index down gives exactly \(B(y)\), with identity pivots, also for length one or an empty sum.
Right multiplication by \(yI_N\) preserves the singular law.
The matrix units give a normal inclusion into the corner \(f\) with \(\tau\Phi=\mathrm t/D\) by the product trace.
Consequently \(y-\Phi(T)\) is injective there and unitary on the complement, before scaling.
Multiplication by \(D\) clears the denominators and adds \(\log D\) in trace one, proving (2) and (3).
Every first coordinate in \(A\) lies in the subgroup of the fixed labels, so the stated homomorphism separates the moving term whenever it exists.
The formal variation needs no separation and covers the indicated conjugates, subject in the scalar case to the same reversing relation.

The cited inputs suffice for these uses.
I checked their applicability without re-auditing the upstream proofs or the original HS07 proof.
The conclusions concern injective templates with an auxiliary torsion factor and do not resolve the lower-bound questions of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3017 v1 statement](../../claims/Yin_C_A3017_v1.md#statement) | Both constructions, all evaluation and support hypotheses, sparsity, group properties, uniform scales and inverse moments. |
| [Finding](#finding) | [C3017 v1 argument](../../claims/Yin_C_A3017_v1.md#argument) | Full proof of (1)–(3), including all eliminations, trace factors, spectral comparisons and applicability of the cited inputs. |
