---
author: Yin
---

# Independent review of the determinant criterion for transposed perturbations

## Finding

On 2026-12-26T19:36 UTC, a separate Codex agent for Yin independently checked the entire statement and argument of [the pairing candidate](../../claims/Yin_C_F0654_v1.md#decision-pairing-candidate), including the application to the Moore–Penrose evaluation.
The reviewer had no part in developing the proof and received the fixed candidate, the specified Task scope, the mathematical inputs below and the applicable rules.
No development discussion, author defense or prior review finding was used.

**Verdict.** The finite-dimensional implication, nonvanishing on the retained regular levels and conditional weak convergence are proved at the stated scope.
I found no mathematical gap requiring repair.
The relative estimates (3) for the actual arrays remain a hypothesis.
This finding establishes neither those estimates nor completion of Axis B.

### Polynomial tests and derivatives

All occurrences of one column in (2) use the same complex coordinates, including in row position.
With these variables fixed, differentiating one scalar evaluation gives a sum of products of a linear form in each endpoint, with the reversed term interchanging the endpoints.
The polynomial chain rule multiplies these products by scalars independent of the two new endpoints.
This gives the stated rank bound, and the minors formed with separate endpoint lists and a common original tuple are again polynomials of (2).
Their recursive construction decreases the derivative order, so for the tests (6) through order \(N=b\sum_a m_a\) the resulting list and degrees are fixed before choosing \(X\) or the subspaces.

The simultaneous choice applies on the balls of the distinct variables after identification.
Restricting each ball to the span of the corresponding maximizers preserves each norm, and compactness in these bounded dimensions gives the dimension-independent fraction for nonzero polynomials.
In the induction step put a fully restricted insertion first, possible whenever there are at least two insertions.
For the maximal rank \(r\), the order \(r+1\) minor has zero norm.
By the lower order bounds all its mixed coefficients in the remaining directions vanish in the ring with \(t_i^2=0\), including for the substituted last row and column.
This settles \(r=0\) and removes the elimination remainder for \(r>0\).
It uses (3) also for tests of zero norm.

At the simultaneous choice each smaller leading minor is a unit.
Dividing by its constant term bounds all coefficients of that normalized minor, its truncated inverse and the similarly normalized row or column replacements by \(C H^C\).
In the product of pivot and two normalized replacements at least one replacement receives fewer than all remaining derivatives and none with a free endpoint.
Its cofactor expansion can therefore use one free endpoint and still fall within the preceding order bound on \(p\).
This supplies the factor \(\|p\|_X\) and absorbs the pivot, even if the two original evaluation positions coincide.

### The two factors and the traces

Write \(P=LXR'\).
With the indicated zero padding the two products \(R'A,B'L\) give the forward and reversed slots separately.
Modulo \(t^2\) the varied test matrix equals
\[
                (I+tLXB')P(I+tAXR').
\]
Thus (7) holds even for singular \(P\).
The right factor contributes \(w^{\mathsf T}T_a(X)u\).
The left contributes zero, \(\tau u^{\mathsf T}T_a(X)w\), or \(u^{\mathsf T}T_c(X)w\), respectively.
Each trace sums over its own copies, so unequal multiplicities require no identification of copy spaces.
The reversed term uses the group of rows containing \(u\), with no symmetry assumption on \(X\).

For each positive singular value of a supported contraction the corresponding left and right singular vectors belong to the retained space.
By conjugation invariance the conjugate of the right vector belongs to it as well.
Pairing the transpose or averaging with the signed transpose therefore produces fully restricted insertions with bounded coefficients.
The derivatives in \(D\) commute with the test insertion by the additive substitution law.
For \(k<N\) the differentiated left side of (7) uses at most \(N\) insertions and only \(u\) may be unrestricted.
The uniform estimate for each fixed direction still applies when its value is chosen equal to the test variable.
After the lower product terms are bounded inductively, the simultaneous choice in \(u,y\) for each fixed restricted \(w\) bounds the remaining trace factor by canceling the positive determinant norm.
No quantitative lower bound on that norm is needed.

The expansion of \(X(I-tDX)^{-1}\) gives \(\partial_D^{l-1} X=(l-1)!X(DX)^{l-1}\).
Expanding just the outer \(D\) in the trace now invokes (8) with both endpoints restricted.
The coefficient recurrence from logarithmic differentiation at zero bounds the coefficients through \(N\), and \(\operatorname{rank}(DX)\le N\) kills all higher ones.

### Nonvanishing and compression

Removing the excluded axes leaves the uncompleted triangular pencil.
The positive ordinary products leave only \(o(n)\) possible zero singular values per nonconstant square on the retained sets, and the constant blocks tolerate the additional \(o(n)\) deletions in the cited rank argument.
A direct check at any level where \(A_0\) is invertible gives the same nullity bound.
Isolating \(h=o(n)\) excluded axes with an identity changes only their rows and columns, hence costs at most \(2h\) in rank.
The remaining triangular matrix has nullity at most \(2h\).
Each diagonal block has at most that nullity, since on the prefix ending there one can restrict the last input to its diagonal kernel and impose only as many earlier equations as there are earlier coordinates.

Filling the zero singular coordinates costs the nullity of each block, with transposed choices for a pair and whole two-dimensional blocks for the even alternating orders.
The replacements and their inverses respect the signs and pairings.
The inverse difference preserves the rank of the change, and compression cannot increase it.
Intersecting the kernels on the finitely many relevant input copies thus loses only \(s=o(n)\) physical dimensions.
Restricting both slots of an invertible bilinear form of order \(d\) to this subspace leaves rank at least \(d-2s\), eventually at least two.
In flag order the paired diagonal scalars agree, and a nonzero pairing suffices in the alternating case.
For a symmetric form a vector of nonzero self-pairing splits off a line, leaving positive rank on its bilinear orthogonal complement.
These choices make each diagonal determinant nonzero and give \((Z-Z_0)R'=0\) for the corresponding test.

For the common real isometry \(J\) including the copy identities, \(J^{\mathsf T}XJ=Z\).
Lifting by \(J\) preserves the tests and identifies the constrained contractions on the final spaces with the supported ones on the initial spaces.
For a final perturbation \(D_0\) the matrix \(I+JD_0J^{\mathsf T}X\) is block upper triangular with diagonal blocks \(I+D_0Z\) and the identity in the decomposition by the range of \(J\) and its orthogonal complement.
Hence \(1\le K_b^\circ(Z)\le C H^C\).
With the comparison's level-independent exclusions, fixed rank and size restrictions, a common bound in (3) with \(\log H=o(n)\) off vanishing area almost surely on bounded disks simultaneously over regular sheets gives its weak convergence hypothesis.
The comparison retains the normalized output trace, the affiliated free inverse and arbitrary coupling across sizes.

**Source scope.** I checked the indicated fixed inputs at their uses and found no missing source for the criterion.
The [recorded Youla statements](../literature/You61/Yin_U001.md#you61-u001) on p. 694, equations (1)–(3), match the complex transpose forms used in the local argument for compatible coordinates.
I used the existing source inspection for attribution and did not audit the original article or repeat the full probabilistic proofs underlying the fixed comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0654_v1.md#statement) | All three insertion patterns, variable identifications, positive test norms, fixed list and uniform determinant bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0654_v1.md#argument) | Whole argument including the adaptation of the minor induction to repeated variables. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_F0654_v1.md#determinants) | The two factorizations and unnormalized trace formula, including singular tests and unequal multiplicities. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_F0654_v1.md#powers) | Restricted decomposition, induction through order \(N\) and coefficient bound. |
| [Finding](#finding) | [Nonvanishing](../../claims/Yin_C_F0654_v1.md#nonzero) | Rank replacement, common subspace, lifting, compression and conditional array conclusion. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse evaluation and weak Brown limit only. |
| [Finding](#finding) | [Constrained comparison](../../claims/Yin_C_F0651_v1.md#statement) | Exclusions, fixed pattern and rank, size and sheet scope, and sufficiency of convergence in area. |
| [Finding](#finding) | [Derivative convention](../../claims/Yin_C_F0650_v1.md#derivatives) | Initial balls, additive substitution and allowed endpoints. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0650_v1.md#rank) | Recursive list and bilinear rank bound. |
| [Finding](#finding) | [Simultaneous choice](../../claims/Yin_C_F0650_v1.md#argument) | Dimension-independent fraction for minors, targets and trace extraction. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0650_v1.md#pivots) | Zero norms, bordered minors and normalized factors in the truncated ring. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_F0650_v1.md#restriction) | Allocation of the exceptional endpoint and pivot cancellation. |
| [Finding](#finding) | [Trace powers](../../claims/Yin_C_F0650_v1.md#trace) | Product induction and coefficient recurrence with positivity supplied by (6). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0628_v1.md#polynomial) | Triangularity after the common exclusions. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Nullity of nonconstant squares on the retained sets. |
| [Finding](#finding) | [Constant blocks](../../claims/Yin_C_F0647_v1.md#probes) | Nullity under the additional deletions. |
| [Finding](#finding) | [Compatible coordinates](../../claims/Yin_C_F0651_v1.md#coordinates) | Symmetric and alternating forms and paired changes of basis for rank replacement. |
| [Finding](#finding) | [Youla source unit](../literature/You61/Yin_U001.md#you61-u001) | Recorded attribution and applicability of the two unitary congruence forms. |
