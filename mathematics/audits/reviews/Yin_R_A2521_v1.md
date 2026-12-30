---
author: Yin
---
# Generator costs and simultaneous rank bounds for the groups of C755

## Finding

On 2026-12-30T12:16 UTC a separate agent outside proof development independently reviewed the full statement and argument of C2542 v1, including (1)–(9), the prescribed generating sets, the singular mass, padding and the rank consequences.
This initial review used the fixed mathematical texts listed below and the applicable rules in isolation, without prior findings, development discussion or author defenses.
I find the argument valid for every indicated group and finite generating set, including the least allowed field exponent and generating sets without inverse closure.

### The fixed group and the two evaluations

The first three coordinates in C755 give precisely the increment \(c(1,j,j^2)\) required for the labels of C753 and the presentation of C754.
In particular \(v-u\) is the line color, and \(v=u+t\) at an omission.
Conjugation by a lower unitriangular matrix adds its lower left entry to the subscript of \(N_j\).
Conjugation by \(\operatorname{diag}(1,-1)\) sends \(N_j\) to \(-N_{-j}\), so changing the sign of \(U\) as well preserves \(\theta\) and gives the second map in (3) after the shift by \(v\).
This includes characteristic two.
The last multiplier of \(z\) cancels the last multiplier of \(\varphi_u(Q)\) or \(\psi_v(P)\) in (4), in the indicated order.
The first components of (4) cancel the change in \(t\).
The recovery formulas therefore give the two claimed bijections on omissions, with \(q^{2r}\) choices of \(P,Q\) per omitted position.
On a fixed first-coordinate fiber, the maps from \(y\) or \(x\) to \(w\) are affine bijections because the automorphisms are linear in the coefficients and translation by a fixed group element is affine.

The slopes and intercepts stay fixed along a lifted line by \(N_j^2=0\).
The degree in the line parameter for (5) is at most \(2(1+r)(sM-1)\le qM-2\).
The interpolation proof of C2484 uses only comaximal powers of the linear ideals, monicity and the coefficient at degree \(qM-1\).
Thus it works at multiplicity \(M\) over the specified ring of precision \(p^m\), including with truncated coefficients.
This proves cancellation for fixed row and column blocks before restriction.

Modulo \((p,T)\) the grid polynomials pulled back by the affine bijection have the required total degree.
Both linear substitutions on the truncated variables descend because the \(M\)-th power map is a Frobenius power over \(k\).
Separate interpolation on the grid then gives all jets, with the other truncated monomials free.
At each \(t\) a maximal minor remains a unit over \(k[T]/(T^M)\), even for slopes varying between points.
Interpolation in \(l\) gives independent coefficient choices for these fibers, and the resulting full row minor modulo \(p\) lifts to a unit over \(R\).
This checks (6) on both sides, using \(v=u+t\) for the row and \(u=v-t\) for the column.
The two right inverses thus isolate a matching of the individual summands.
The perfect pairing is removable over \(R\), and \((h-1)\xi\) becomes \(1-h\) by right multiplication by \(-\xi^{-1}\).

### Width and supports

At one triple the coefficient \(f_B\) uses the fixed center \(\widehat y\), while \(D_u\) uses only the row direction.
The corresponding column data are \(g_A\) and \(E_v\).
This verifies the separation in (7) before any choice of right inverses.
Each pair uses a pairing on a free module of rank \(M\).
After truncation the excess exponents above \(M-1\) force at least their sum in powers of \((p,T)\), which vanishes at exponent \(m+M-1\).
The weight of a retained index pair is at least \(e^{-2\lambda}\) since \(m\le M\).
Each coordinate contributes \(M+(e^{\lambda/M}-1)^{-1}\le M(1+1/\lambda)\) to the unrestricted sum.
This also permits \(m=M=1\).
At \(\lambda=\sqrt r\) the resulting ratio is
\[
 \frac{b}{N}=\frac{q^r|\mathcal I|}{s^d M^{2r}}
 \le \frac{e^{4\sqrt r}}{q(s/q)^d}<\frac1{64}.
\]
Indeed \(q\ge20d\) ensures \(s\ge q/(5d)\), and \(32(8/5)^{200}>64e^{4\sqrt{199}}\).
The count uses \(q^{1+3r}\) triples and multiplies both dimensions by \(a\) on restriction of scalars.
Only inverse row legs and products of column legs with inverse line elements are needed, uniformly in \(m\).

### Logarithms and the prescribed generators

For (8) the cyclic spectral integral is zero and there is no kernel for either \(1-h\) or its adjoint.
Both diagonal blocks after elimination are therefore injective with dense range.
This verifies the product and triangular hypotheses for the two invertible shears and gives \((b-N)m\log p\) with the summed traces.
In C754 the section sends \(h\) to a conjugate of the inverse omitted word.
Translation in the semidirect product changes only the first index of the free basis words, so two different omissions still give distinct basis letters up to conjugacy and inversion.
For \(x,w y w^{-1}\) the initial \(x\)-power and final \(y\)-power of \(w\) can be removed as stated, leaving reduced alternating products even when the remaining conjugator is empty.
Thus any derangement gives free pairs without changing supports and doubles the inner width.

On each right coset the four-regular adjacency estimate gives the lower bound \(2-\sqrt3\) for the real part, also for the adjoint.
For \(W=(h_i+h_{\sigma(i)})/2\) all positive word traces vanish and \(\log^+|W^j|=0\).
C1865 (2) applies with the single group trace, and invertibility makes its logarithm agree with the omitted-zero convention.
Scaling and summing gives \(N\log 2\) for \(Y'\), hence (9).

For either direction of a word step the auxiliary equations solve in the stated order with unitary diagonal pivots.
Eliminating all such variables evaluates the words from right to left.
Each occurrence has its own equation and input column, so the two permutations yield disjoint diagonal projections of total rational rank at most \(n_m\).
Write \(C_w=1+2\sum_g |w_g|\).
Then \(n_m=C_w(N+2b)\asymp m^{399}\) since \(m\le M<pm\), and the loss divided by \(n_m\) is at least
\[
 \frac{(31/32)m\log p-\log 2}{(33/32)C_w}
\]
for all large \(m\).
The empty word retains the \(p^m\) pivot on the original input, while the divided product has coefficients \(O(Np^m+1)\) on fixed supports.
Polynomially many entries therefore give the two-sided logarithmic estimate.
The floor choice for padding keeps \(m\asymp n^{1/399}\) and \(n_m\asymp n\) without needing monotonicity.

The graph map retains the free \(N\)-tuple and has closed range of trace dimension \(N\) by polar decomposition.
The output bound follows from \(\|Y'\|\le4\) and the upper block cancellation.
Every nonzero vector in the spectral range strictly above \(4p^{-m}\) has strictly larger norm ratio.
Projection onto the complementary range is thus injective on the graph, giving mass at least \(N\), with zero excluded by invertibility.

### Simultaneous rank bounds and scope

Put \(a_0=q s^d\).
For a fixed assignment in characteristic zero the restriction and specialization in C2485 preserve the normalized ranks of all target blocks and the concatenated defects simultaneously.
After killing the defect images and clearing denominators the minor of full positive rank \(j\) is fixed independently of \(m\).
The adjugate count gives \((m-\nu_p(c_0))jL\le mbd_0\) for all large \(m\).
Dividing by \(mL\) gives \(j\le\beta a_0d_0\) in the limit, also true in rank zero and directly by reduction in characteristic \(p\).
Restoring the images costs at most \(\Delta\) in average normalized rank.
For each index violating \(r(I-\phi(h_i))\le16a_0\Delta\) in some assignment, pad that assignment as in C2487 to obtain distance \(x\in(0,1/2]\) and defect sum below \(x/(16a_0)\).
If \(x<1/8\), tensor to degree \(l=\lceil 1/(4x)\rceil\).
The fixed summand bound gives distance at least \(lx(1-2x)^{l-1}\ge1/8\), while telescoping gives distance at most \(lx\le3/8\).
In either case the defect sum is below \(1/(16a_0)\).
All eigenspaces then have relative dimension at most \(7/8\), a bound preserved at that index under tensoring the other invertible assignments by triangularizing the other factor.
For \(k_0\) offending indices the average inequality gives \(k_0/(8a_0)\le\beta+k_0/(16a_0)\).
Thus at least \((1-16\beta)a_0\) indices satisfy the estimate simultaneously over all assignments for each fixed field, and taking ultralimits kills those elements for every indicated homomorphism.

The comparisons with C2488 and C2493 concern costs left free here.
The construction lets both size and coefficient sum grow, so it leaves the torsion-free questions of A0006 open.
This finding covers the direct uses below and makes no Task completion assessment.

**Source coverage.**
The stated inputs suffice for the mathematical uses checked here.
I accepted Lück's Theorem 14.18 at the recorded Luc22 source scope and checked its hypotheses, without re-auditing the original theorem.
The geometric classification in C755 is inherited at its stated scope.
I did not repeat the discovery searches or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2542 statement](../../claims/Yin_C_A2542_v1.md#statement) | All quantifiers, estimates, generator costs and consequences. |
| [Finding](#finding) | [C2542 argument](../../claims/Yin_C_A2542_v1.md#argument) | Whole proof through the simultaneous rank bounds and scope comparisons. |
| [Finding](#finding) | [C755 incidence system](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Field threshold, coordinates, lines, omissions and fixed group. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Common label increments for C754. |
| [Finding](#finding) | [C754 elimination](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Omitted basis words at all first indices. |
| [Finding](#finding) | [C754 labeling](../../claims/Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) | Embedding and translation action. |
| [Finding](#finding) | [C754 based words](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Section and conjugation of triangle words. |
| [Finding](#finding) | [C754 matrix tests](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Leg order and omitted labels. |
| [Finding](#finding) | [C2484 interpolation](../../claims/Yin_C_A2484_v1.md#interpolation-with-multiplicities) | Coefficient ring, perfect pairing and change of multiplicity. |
| [Finding](#finding) | [C2484 separation](../../claims/Yin_C_A2484_v1.md#the-dimension-at-a-point) | Separation of the two expansions. |
| [Finding](#finding) | [C753 integral logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Infinite cyclic integral and pivot scaling. |
| [Finding](#finding) | [Luc22 Theorem 14.18](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Summed traces, omitted kernel and elimination hypotheses. |
| [Finding](#finding) | [C1222 tree estimate](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Free-pair real part and bounded inverse. |
| [Finding](#finding) | [C1865 statement](../../claims/Yin_C_A1865_v1.md#statement) | Equation (2) for the contraction with vanishing power traces. |
| [Finding](#finding) | [C2485 argument](../../claims/Yin_C_A2485_v1.md#argument) | Rational specialization, counting and tensor amplification. |
| [Finding](#finding) | [C2487 statement](../../claims/Yin_C_A2487_v1.md#statement) | Distinct construction and finite-test quantifiers in (2). |
| [Finding](#finding) | [C2487 rank estimates](../../claims/Yin_C_A2487_v1.md#simultaneous-finite-rank-bounds) | Variable width in (8), simultaneous good set and ultralimits. |
| [Finding](#finding) | [C2488 statement](../../claims/Yin_C_A2488_v1.md#statement) | Comparison of factor costs only. |
| [Finding](#finding) | [C2493 statement](../../claims/Yin_C_A2493_v1.md#statement) | Comparison of residual costs only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and limits of the conclusion for the original questions. |
