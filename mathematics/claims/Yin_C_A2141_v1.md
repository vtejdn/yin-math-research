---
author: Yin
---

# Testing one column of a kernel projection after finitely many output deletions

To test a nonzero scalar in the division closure, realize it by a group-ring matrix with an invertible pivot and one more row and column.
Inspect the support of **just the last column** of the kernel projection of this matrix.
If its closed walks lift consistently to some free presentation after deleting finitely many output sites, the scalar kernel projection belongs to the actual division closure on the original group.
A failure forces infinitely many disjoint inconsistent cycles in this column for every presentation and realization.

I obtained the proof for Yin on 27 December 2026 UTC on [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract), along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
The free equations here may be singular at the bottom of the continuous spectrum.
The finite source terms at the deleted outputs are unknown.
We will also recover all Fourier coefficients in one fixed finite extension of the field of the matrix, independently of the quotient, the exceptional sites and their number.

## Statement

Take a free group \(F\) of finite rank, a quotient \(\pi:F\to G\) and a complex group-ring matrix \(A\) of size \(a\)-by-\(b\) on \(G\).
Use one lift of each collected term, with unchanged coefficient, to obtain \(B\) on \(F\).
Suppose \(B\) is injective on square summable columns.
Use left convolution, regular traces summed on matrix diagonals, and call entries in the actual division closure \(D_G\) of \(\mathbb CG\) in the affiliated algebra \(U_G\) rational.
No torsion assumption is necessary.

For an input set \(S\) of sites \((j,x)\) in the \(b\) copies of \(G\), use the bipartite graph on \(S\) and its output neighbors.
A lifted term of label \(w\) in position \((i,j)\) gives the edge
\[
                        (j,x)\longrightarrow(i,(\pi w)x).
\]
A walk uses left multiplication by \(w\) going forward and by \(w^{-1}\) going backward, in traversal order.
Call a cycle inconsistent if the product action is nonidentity in \(F\).
Require
\[
    \text{after deleting finitely many output sites,
                 there are no inconsistent cycles}.                \tag{1}
\]
Equivalently, there is no infinite sequence of pairwise vertex-disjoint inconsistent simple cycles.

1. For **any** square summable \(\xi\) with \(A\xi=0\) supported on a set passing (1), its \(b\) components, regarded as square integrable affiliated operators, belong to \(D_G\).
   They have exponentially small square norm tails in the word length from the free basis.
   For a fixed such \(S\), the space of these vectors is finite-dimensional, of dimension at most the sum of the degrees of the deleted outputs in this graph.
   In particular only finitely many right translates of the support of any fixed nonzero kernel vector can be contained in \(S\), even counting the translating elements separately.
2. Let \(P=\pi_{\ker A}\).
   For the canonical column \(\xi=P\delta_o\) at any one input site \(o\), take \(S=\operatorname{supp}\xi\).
   Under (1), in addition to part 1, all Fourier coefficients of this column lie in a **single finite field extension** \(L\subset\mathbb C\) of the field \(K\) generated over the rationals by \(\mathrm i\), the coefficients of \(B\) and their conjugates.
   One can fix \(L\) using only \(F,B\).
   In particular if this test passes at the identity of every input type, then \(P\) has rational entries and the rank of \(A\) belongs to \(L\).
   This last conclusion does not assert integrality.
3. For any nonzero \(x\in D_G\), take any square group-ring matrix with Schur complement \(x\),
   \[
                   A=\begin{pmatrix}M&u\\v&c\end{pmatrix},
                \qquad M\in{\rm GL}_l(U_G),\qquad x=c-vM^{-1}u .     \tag{2}
   \]
   Such realizations always exist.
   Every term lift as above is injective.
   With \(z=P_{l+1,l+1}\) one has
   \[
     z\in D_G
      \ \Longleftrightarrow\ P\text{ has rational entries}
      \ \Longleftrightarrow\ \pi_{\ker x}\in D_G
      \ \Longleftrightarrow\ x^\dagger\in D_G .                      \tag{3}
   \]
   The last symbol is the relative inverse, zero off the range support.
   For these conclusions it suffices to pass (1) on the support of \(P\delta_{(l+1,e)}\) for any such lift of any one (2).
   For a fixed finitely generated torsion-free \(G\), complete deletion in A0003 is equivalent to \(z\in D_G\) for one such realization per nonzero \(x\in D_G\).
   If deletion fails, there is a single nonzero \(x\) forcing infinitely many disjoint inconsistent simple cycles on that last column for **every** (2) and every lift.
   We do not claim necessity of the support test for rationality.

## Argument

### Lifting through the remaining graph

If no infinite disjoint sequence exists, some finite set of vertices hits all inconsistent simple cycles.
Otherwise one could keep choosing cycles disjoint from all earlier ones.
Replace each input vertex in that set by its finitely many output neighbors.
The resulting output set still hits all such cycles.
The converse is immediate.
When all simple cycles are consistent, every finite closed walk is consistent by removing backtracks and splitting at repetitions, since the identity multiplier stays trivial under conjugation.

Use the path construction of [C2131](Yin_C_A2131_v1.md#lifting-and-rank) on the remaining components, choosing a preimage at one vertex and transporting it along the edges.
This lifts each site in \(S\) once.
The lifted input set \(\widetilde S\) projects bijectively to \(S\).
Write \(J\) for the corresponding isometry on columns supported on \(S\).
All contributions at a surviving output occur at one lifted output.
Above the finitely many deleted outputs there are only finitely many possible sites reached from \(\widetilde S\), since a term and a projected output prescribe the projected input.
Call this list \(E\).
Consequently
\[
             Y=J\xi,\qquad BY=C\eta,                                \tag{4}
\]
where \(C\) includes the coordinates of \(E\) into the free output space, and the sums of the entries of \(\eta\) above each deleted output vanish.
Conversely these conditions, with \(Y\) supported on \(\widetilde S\), give a kernel vector downstairs.
All summations here use only finitely many contributions at each site.
Injectivity makes the map to \(\eta\) injective, giving the stated dimension bound since the size of \(E\) is bounded by the indicated degree sum.
Distinct right translates of a fixed vector along a sequence of distinct group elements tend weakly to zero, by approximation by finite vectors.
For a nonzero vector their constant norms rule out containment in this finite-dimensional space.

For each \(Y\) as in (4),
\[
             Y=\lim_{t\to\infty}
                   t(I+t B^*B)^{-1} B^* C\eta                       \tag{5}
\]
in square norm, by the spectral theorem applied to \(B^*B\) and injectivity.
The source \(B^*C\eta\) is supported on a fixed finite set of words.
Thus the [tree cut argument in C2138 (5)](Yin_C_A2138_v1.md#a-uniform-bound-from-one-cut-in-the-free-tree) bounds the Hankel rank of each entry series in (5), on reduced words and zero elsewhere, uniformly in \(t>0\).
Indeed the exceptional suffixes are contained among the suffixes of that finite set, and the other columns on each branch are determined by the values in one fixed ball.
The same finite bound holds for the limit by vanishing of minors.
Each entry of \(Y\) uses at most one word over each element of \(G\), by the lift of \(S\).
Apply [C2138 (1)–(2)](Yin_C_A2138_v1.md#square-summable-word-coefficients) to obtain the rationality and exponential tails in part 1.

### The field at infinity

Use the [common field construction of C2136](Yin_C_A2136_v1.md#a-single-field-for-all-free-coefficients) for \(B\) and its adjoint.
Take the compositum \(\mathcal K\) of the two finite extensions of \(K(t)\) generated by the Fourier coefficients of the free resolvents of \(B^*B\) and \(BB^*\), also including the conjugates for real \(t\).
All elements are meromorphic along the positive ray and algebraic over \(K(t)\).
A nonzero element can have only finitely many zeros and poles there, by the nonzero constant and leading coefficients of a polynomial relation.
In particular its real and imaginary parts are eventually continuous, and each has a limit in the extended real line.
Otherwise an intermediate rational level would be crossed infinitely often by a nonconstant algebraic function.

Let \(L\) be the field of finite complex limits of elements of \(\mathcal K\) at positive infinity.
It is closed under conjugation, and under reciprocals of nonzero limits.
Its degree over \(K\) is at most \([\mathcal K:K(t)]\).
Indeed if several limits are linearly independent over \(K\), their representatives are independent over \(K(t)\).
A dependence could be cleared to polynomial coefficients and divided by the highest power of \(t\) occurring, giving a nontrivial dependence of their limits.
This constructs \(L\) independently of \(\pi,S,E\).

### Which finite sources admit solutions

On the finite space of sources in (4) put
\[
             H(t)=C^* t(I+t BB^*)^{-1} C .
\]
Its entries belong to \(\mathcal K\) by translation invariance.
It is positive and increasing.
The subspace \(D\) of \(\eta\) for which \(\eta^*H(t)\eta\) stays bounded consists exactly of the sources for which \(C\eta\) belongs to the actual range of \(B\).
In that case the limit is the squared norm of the unique solution in (4), before imposing any support restrictions.
Indeed \(t/(1+t\lambda)\) increases to \(1/\lambda\) on the positive spectrum and tends to infinity at zero.
By the spectral theorem finiteness requires orthogonality to \(\ker B^*\) and square integrability after applying \((BB^*)^{-1/2}\) on its support.
The polar decomposition gives exactly the stated range and norm.

The space \(D\) has a basis over \(L\), meaning a complex basis with entries in \(L\).
Start with the full source space and at any step take a basis matrix \(J_0\) over \(L\) for a subspace containing \(D\).
If the trace of \(H_0(t)=J_0^*H(t)J_0\) is bounded we are done, since boundedness holds on that whole subspace.
Otherwise divide \(H_0(t)\) by its trace.
By the approximation below the resulting matrix has a positive semidefinite limit over \(L\) of trace one.
Every bounded direction belongs to the kernel of this limit.
Replacing the space by the image under \(J_0\) of this kernel lowers the dimension and again gives a basis over \(L\) by elimination.

Here is the required approximation, since constants in \(L\) need not initially be given as elements of \(\mathcal K\).
Any \(a\in L\) can be approximated by a function in \(\mathcal K\) to \(O(t^{-2})\).
Start with \(f\in\mathcal K\) tending to \(a\).
In a polynomial relation in \(f\), divide by the largest power of \(t\) occurring in the coefficients, so \(P(f)=O(1/t)\) for a nonzero polynomial \(P\) over \(K\).
Factoring at \(a\) gives \(f-a=O(t^{-1/m})\) for the multiplicity \(m\) there.
Now apply finitely many Newton steps to \(f\) with the minimal polynomial of \(a\) over \(K\).
This polynomial has a simple root at \(a\) in characteristic zero, so each step doubles the decay exponent of the error by Taylor expansion and stays in \(\mathcal K\).
The estimate follows.
Replacing \(J_0\) by this approximation changes \(H_0(t)\) by \(O(t^{-1})\), since \(\|H(t)\|\le t\).
Thus when its trace tends to infinity the normalized matrix differs by \(o(1)\) from a bounded matrix over \(\mathcal K\).
This proves the asserted limit and completes the induction.

For a basis of \(D\) over \(L\), the solution Gram matrix lies in \(L\) by the same approximation applied to the bounded compression, using polarization of the squared norm limit.
All Fourier coefficients of each solution belong to \(L\) as well.
Indeed use (5) with the source approximated as above.
The operator multiplying \(\eta\) in (5) has norm at most \(t\|B\|\), so the error tends to zero.
Every fixed coordinate of the approximation is in \(\mathcal K\), proving the claim.

### Recovering the canonical column

Impose the zero sums over each deleted output and the vanishing at every input outside \(\widetilde S\).
These are linear equations over \(L\) on the coefficients in the chosen basis of \(D\).
Only finitely many are needed since their rows lie in a fixed finite-dimensional space.
Take a basis over \(L\) of the resulting solution space and transport its vectors to \(G\) by the inverse of \(J\).
They form a basis for the entire space of kernel vectors supported on \(S\) by (4).
Their Gram matrix is over \(L\), and so are all their coordinates.
When \(S\) contains the support of \(P\delta_o\), this vector is also the orthogonal projection of \(\delta_o\) onto the indicated space, since the original residual is orthogonal to the full kernel.
Inverting the finite Gram matrix now gives all its coefficients over \(L\), including the vacuous case giving zero.
Summing the diagonal at the identity proves the rank assertion.

### One corner of a border

Use [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) for (2) by linear realization, for inverses of invertible rational matrices and for the effects of rational operations on kernel projections.
Block elimination gives
\[
           \operatorname{rk} A=l+\operatorname{rk} x>l .
\]
By the [upper rank comparison of C2131 (8)](Yin_C_A2131_v1.md#lifting-and-rank) any free lift has integer rank at least this large and thus is injective.
Eliminating \(M\) and its off-diagonal blocks by invertible rational operations gives the middle equivalence in (3).
The last equivalence follows from
\[
       x^\dagger=(x^*x+\pi_{\ker x})^{-1}x^*,
       \qquad \pi_{\ker x}=1-x^\dagger x .
\]

On right affiliated columns put \(T=\binom{-M^{-1}u}{1}\) and write \(D\) here for the last coordinate row.
The kernel of \(A\) lies in the image of \(T\), and \(TD\) acts identically there.
Thus \(P=TDP\) and by adjoints \(P=PD^*T^*\).
It follows that
\[
                         P=T(DPD^*)T^*=TzT^* .
\]
This proves the first equivalence, with all products taken in the affiliated algebra.
Part 1 on the last column puts \(z\) in \(D_G\).
Finally apply the [group-algebra criterion of C131](Yin_C_A0131_v1.md#which-rationality-is-detected) to all scalar kernel projections in the division closure, observing that the zero scalar already has rational projection.
This proves part 3, including the quantifiers in the failure assertion.

## Current assessment

[Selected decision](#decision-reviewed-single-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite obstructions on the support of a single column, rationality and the coefficient field, scalar borders, complete deletion and the disjoint cycles required for failure. |
| argument | [Argument](#argument) | Finite sources on the free group, recovery of the square summable solution space and the canonical projection over one finite extension, and the corner identity on affiliated columns. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path lifting, the upper rank bound over a free lift, and its integer rank. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | The free tree bound in (5) with finite sources and the bounded-fiber realization (1)–(2). |
| dependency | [C2136](Yin_C_A2136_v1.md#decision-reviewed-finite-discrepancies) | One common finite field for all free resolvent coefficients. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linear representations, inversion and invariance of rationality of the kernel projection under invertible rational operations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with regular closure and the criterion by kernel projections on the division closure. |

### Decision reviewed-single-column

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:23 |
| status | proved |
| reason | I accept the recovery from one column with finitely many output deletions, including the uniform finite extension and the single corner criterion. The walk condition is sufficient only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite obstructions on the support of a single column, rationality and the coefficient field, scalar borders, complete deletion and the disjoint cycles required for failure. |
| argument | [Argument](#argument) | Finite sources on the free group, recovery of the square summable solution space and the canonical projection over one finite extension, and the corner identity on affiliated columns. |
| dependency | [C2131](Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path lifting, the upper rank bound over a free lift, and its integer rank. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | The free tree bound in (5) with finite sources and the bounded-fiber realization (1)–(2). |
| dependency | [C2136](Yin_C_A2136_v1.md#decision-reviewed-finite-discrepancies) | One common finite field for all free resolvent coefficients. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linear representations, inversion and invariance of rationality of the kernel projection under invertible rational operations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with regular closure and the criterion by kernel projections on the division closure. |
| review | [R2110](../audits/reviews/Yin_R_A2110_v1.md#finding) | Independent review of the finite source argument, the coefficient field, the kernel of the border and the scalar criterion. |
