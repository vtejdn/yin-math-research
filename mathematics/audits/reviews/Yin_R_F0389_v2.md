---
author: Yin
---

# Independent review of the nonselfadjoint positive-frame pencil

<a id="nonselfadjoint-positive-frame"></a>
## Finding on the two original input branches

Review performed on 2026-12-01T22:10 UTC for Yin.
I had previously audited the selfadjoint predecessor and did not develop this paired-algebra classification, the simultaneous left multiplier, or the two-frame terminal argument.
The inspection used the fixed v2 and necessary fixed predecessors without developer drafts or an existing finding about this revision.
For arbitrary fixed square coefficients in the planar active branch, or real matrices and real original inputs satisfying the stated full frame condition, the ordinary normalized log converges to the finite free value in probability through all dimensions and almost surely along all dyadics, with the full almost-sure limsup equal to that value.
The conclusion at a prescribed shift is limited to real shifts in the all-real coefficient branch or the admitted complex shifts in the planar branch.
The proof uses only the original two-moment assumptions, with no free singular gap, and does not extend the support hypothesis to arbitrary collections of phase lines.

### Equivalent tuples and the common left factor

The positive complex coefficient frame implies transitivity for the active span and its adjoint, and an invertible linear combination by the maximal-rank minor argument already checked in the predecessor.
A nonzero determinant polynomial on its complex span has a nonzero value with real scalar coefficients, so \(M=D+\sum_{j\in J}t_j A_j\) is invertible at a sufficiently large real multiple of such a combination.
With \(B_i=M^{-1}A_i,\ B'_i=M^{-\sharp}A_i^\sharp\) the two projected generated algebras are full by transitivity.
Here \(\sharp\) on the real numeric matrices is the transpose, and on complex numeric matrices it is the adjoint.
It is crucial that these operations keep each old Wigner variable itself in the respective branch.

The first-coordinate-only kernel of the joint algebra is a two-sided ideal in \(M_q(\mathbb C)\).
If nonzero it is all of the first factor and surjectivity gives the direct sum.
If zero the second projection is an isomorphism, and surjectivity and dimension show the first is too.
All complex algebra automorphisms of \(M_q\) are inner, as is directly seen from images of the matrix units.
Thus the latter case gives simultaneous similarity for all coefficients, including the inactive ones.
Since \(B'_i=M^{-\sharp}B_i^\sharp M^\sharp\), a similarity \(B'_i=VB_iV^{-1}\) gives \(S=M^\sharp V\) with \(B_i^\sharp S=SB_i\).
The intertwiner line is one-dimensional since \(B_i\) generate the full algebra.
Taking \(\sharp\) of the relation shows \(S^\sharp\) lies on the same line.
For real data a nonzero real solution exists by real and imaginary parts and is automatically invertible.
It cannot be skew symmetric because that would force \(e^{\mathsf T}SB_i e=0\) for all active \(i\) at each nonzero real \(e\), contradicting transitivity and invertibility of \(S\).
For complex data \(S^*=\lambda S,\ |\lambda|=1\), and a scalar phase gives a Hermitian \(S\).
Therefore \(P=SM^{-1}\) makes \(P A_i=SB_i\) symmetric or Hermitian for every \(i\), and also \(P D=S-\sum_{j\in J}t_j S B_j\) has that symmetry, using the real scalar choice of \(t_j\).
The frame stays bounded below by \(s_{\min}(P)^2\chi_J\).
The finite and free log changes are the same \(q^{-1}\log|\det P|\) by determinant multiplicativity; no positivity assumption on \(S\) is required.

### Non-equivalent tuples and genuine polarization

The incoming stack is \(\mathcal X(g)_i=\sum_j A_j g_{j,i}\); the actual returning row is the adjoint of the stack \(\mathcal Y(g)_i=\sum_j A_j^* g_{j,i}\) on the very same draw.
For the matched expression pairing \(\mathcal Y(c)^*G\mathcal X(d)+\mathcal Y(d)^*G\mathcal X(c)\) with the real functional from \(C\), the conjugate of the swapped scalar term replaces its raw \(k,j\) row by the adjoint with the physical panel order reversed.
The resulting \(j,k\) coefficient is exactly \(\operatorname{Tr}(C^\sharp A_j G A_k)+\operatorname{Tr}(C A_j^\sharp G^\sharp A_k^\sharp)\) up to the polarization factor.
In the all-real model this is the ordinary transpose of the finite real operator, and in the complex model \(G^*\) is the inverse of the adjoint pencil on the same Hermitian variables.
No separately generated entrywise conjugate Wigner family is needed.

If these raw blocks were all scalar, their joint power series at the common real scalar base point would annihilate every nonempty paired word.
In the full direct sum their span is a nonzero two-sided ideal projecting nontrivially onto both simple factors, hence the whole direct sum.
One can set the second word value to zero and vary the first arbitrarily in the linear span of these identities.
Trace nondegeneracy and the invertible active combination on both sides force \(C=0\).
This proves visibility of every real functional on the entire nonselfadjoint real or complex matrix output at the stated raw supports.
The distinct free-panel argument and the signed SVD regularization \((L^*L+t^2)^{-1}L^*\) transfer the resulting fixed singular margins after \(O_q(\epsilon N+r)\) rank loss and \(O(t^2/\epsilon^3)\) norm error.
At a real finite array all the raw matrices are real; an active planar left probe can choose its full phase in the other branch.
The exact two targets and ordered mixed zeros therefore apply to the actual nonsymmetric Schur matrix.

### Both old frames on one supported input

The two long trims use the two original borders and their separate projections as in the paired volume inequality.
The domain frame for \(A_j^*\) has the same positive constant by exchanging the test directions.
The simultaneous small-support rectangle for \(L_n^*\) also uses the very same original \(W_j\)'s.
Together with the polynomial norm guard and the selected largest old gap this leaves \(cN^{-5/2}\) norm after site erasures in every unit combination in *both* bottom SVD frames.
Using different left and right old unitaries gives the claimed \(D_r,\ U^*\mathcal X(g),\ \mathcal Y(g)^*V\) and \(-\mathcal Y(g)^*G_{\rm top}\mathcal X(g)\) blocks.

For each new site the two separate perpendicular scalar tests on one formal real Gaussian supported coordinate vector each have a real component of variance at least \(cN^{-5}\).
The two failure probabilities at a sufficiently small multiple of \(N^{-5/2}\) are each below \(1/8\), as is the excess-norm probability.
Their union bound gives a common deterministic witness, without supposing independence of these two measurements.
Maximum-volume bases reproduce both full lists and their returning adjoints.
At the zero old bottom the target \(I-e_1e_1^*\) leaves the product of the two active determinants, conjugating the appropriate one, so only their moduli enter the lower bound.
Exact mixed zeros preserve the count of one extra early--early quadratic for each restored small singular factor, and the same chosen gap absorbs its price.
For each regular complex coefficient a real or an imaginary component has a comparable width on a fixed positive fraction of the disjoint tuples.
The reverse coefficient projections are chosen before their genuine fresh column; the endpoint experiment uses one sign selector for the whole independent physical vector.
Thus the original \(N^{-1/16+o(1)}\) terminal failure, \(O(H^3\log N/N)\) additional log loss, first Borel--Cantelli on dyadics and the full-sequence clipped upper bound retain the claimed scopes.

The matrix-unit example has frame exactly one by summing squares over \(a,b\).
An intertwiner fixing each diagonal matrix unit must be diagonal, and its conjugation cannot take \(E_{12}\) to \(E_{21}\).
It is therefore an explicit instance of the direct-sum branch.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Exact v2 theorem](../../claims/Yin_C_F0385_v2.md#statement) | Arbitrary fixed matrix size, two support branches, finite free log, marginal and dyadic convergence and full limsup. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Joint algebra](../../claims/Yin_C_F0385_v2.md#argument) | Correct reflection of the real or complex coefficients, common real substitution, full projections and graph versus direct sum. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Simultaneous left multiplier](../../claims/Yin_C_F0385_v2.md#congruence) | Intertwiner symmetry, elimination of the real skew case, transformation of all coefficients and drift and normalized return. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Two physical raw kernels](../../claims/Yin_C_F0385_v2.md#separated) | Actual incoming and returning rows, ordered sum with genuine transpose or adjoint, paired words and exact matrix targets. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [The same formal and true column](../../claims/Yin_C_F0385_v2.md#terminal) | Left/right SVD frames, simultaneous supported scalar tests, sparse mixed constraints and original exposure. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Independent matrix units](../../claims/Yin_C_F0385_v2.md#example) | Positive frame, real coordinates and inequivalence of the reflected tuple. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Selfadjoint comparison](../../claims/Yin_C_F0385_v1.md#statement) | Exact congruence branch and underlying trim and unclipped terminal prices. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Unrestricted middle profile](../../claims/Yin_C_F0187_v3.md#statement) | General matrix coefficients, drift, original two moments and finite free log. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Original rectangles](../../claims/Yin_C_F0194_v17.md#statement) | Both old singular frames after simultaneous allowed site exclusions. |
| [Nonselfadjoint positive frame](#nonselfadjoint-positive-frame) | [Original column comparison](../../claims/Yin_C_F0362_v9.md#many-power-original-return) | Real coefficient-space projection and stopped conditional estimates. |
