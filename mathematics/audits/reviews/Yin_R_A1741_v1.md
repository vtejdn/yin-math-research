---
author: Yin
---

# Endpoint determinants of signed bipartite graphs with two rays

## Finding

On 2026-12-24T21:59 UTC an isolated agent independent of proof development reviewed [C1779 v1 through its initial decision](../../claims/Yin_C_A1779_v1.md#decision-initial).
The agent read the fixed proposal and then the cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the proposal.

**Mathematical finding.**
The whole argument passes conditional on the [structural statement of C1778 v1](../../claims/Yin_C_A1778_v1.md#statement).
The examples and realization of all ratios hold directly.
This review leaves the proof of C1778 and any Task completion outside its scope.

### Single blocks

The connected case with at least three vertices and no cut vertex meets all hypotheses of C1778, including the strict norm bound with disjoint rays.
Its distance-one square gives absolute determinants \(2,1\).
At even distance \(m\) the layer sizes give \(m\) vertices on each side before deleting a terminal, ruling out both states.
At odd distance at least three, ordering the remaining rows by even layers and columns by odd layers gives diagonal blocks \(C_i\) for odd \(i\) and upper blocks \(C_i^{\mathsf T}\) for even \(i\).
Nonzero \(d_-\) makes every diagonal block invertible.
Back substitution with last right-hand side \(w\) and contraction with \(e\) give (2), including the single inverse when \(m=3\).

After switching signs the solution on a ray with boundary value \(x\) is \(s^j x\) at distance \(j\), since \(\lambda=s+s^{-1}>2\).
The two diagonal reductions are therefore \(s\) before scaling, giving (3) with last pivot \(2(1-w^{\mathsf T}F_{m-1}^{-1}w)\).
The inverses on the open rays are bounded, so strict positivity of the finite pivots suffices by elimination and bipartite symmetry.

For eigenvalues \(1,h\) the inverse is \((aa^{\mathsf T}+bb^{\mathsf T}/h)/2\).
This excludes a row parallel to \(a\) and requires \(h>8/3\) for two double rows, which would make the first diagonal block singular at the only eligible step.
Nonzero columns force two single rows to form a signed permutation.
Normalizing the output of each permutation preserves the preceding factors and sends \(h\) to \(3-2/h\).
The two mixed choices give \(D(h)=\operatorname{diag}(2,3)-(1,2)^{\mathsf T}(1,2)/h\), with eigenvalues \(1,7/3\) at \(h=3\).

The rank-one expression gives \(D(h)\le D(7/3)\) for \(h\le7/3\), and increasing a positive pivot relaxes all subsequent tests in (3).
At \(D(7/3)\) the inverse form takes values \(1,11/9,8/9,32/9\) on the two coordinates, \(b,a\), respectively.
No repeated row up to sign has value below \(3/4\).
The coordinate pair and the second coordinate paired with \(b\) give next determinants \(-11/9,-5/9\), respectively.
The remaining pair gives \(E\), where the least end value is \(8/7\) and the only eligible distinct rows give next determinant \(-3/7\).
This rules out every continuation after a mixed step with \(h\le7/3\).

Consequently all transitions are unimodular and mixed steps are confined to the first and last indices, both odd.
The final test excludes \(\pm a\), so \(w=\pm b\).
The mixed inverses are \(K_0\) and \(JK_0\).
With zero, one or two such factors, (2) gives respectively zero, three or an absolute value in \(\{0,3\}\), using \((2,-1)\) against \((1,2)^{\mathsf T}\) or its interchange in the last case.
This leaves exactly \((3,1)\) at odd distance greater than one.
The six-vertex example has a spanning cycle using the two diagonal edges of \(K_0\) and has final value \(6/7\).
For the adjacent terminals of the signed square the scaled residual matrix has first diagonal \(1/3\) and determinant \(1/3\).
Both examples thus satisfy the strict bound and have no cut vertex.

### Cuts and realization

Nonzero determinants require a perfect matching in each state, hence balance in every component.
Changing only one terminal in a component precludes this, and components without terminals contribute common factors.
For a component separated by a cut vertex \(c\) and containing no terminal, its imbalance forces either no use of \(c\) or its use in both states.
In the latter case \(c\) cannot be a terminal.
For two pieces each containing a terminal, the change in imbalance by one reverses the allocation of \(c\), giving complementary balanced states in each piece.
In every case the forced partition of matched vertices lets one group the rows and columns with a fixed overall sign per state, so signed cancellations respect the factorization.
Each retained piece is smaller and inherits the norm bound by compression, using the induced shortest path to the discarded terminal and its ray when a new ray is needed.
This validates the induction down to an edge with empty second determinant equal to one.

Each balanced example forces equal endpoint statuses inside the block.
The unique path matching for prescribed compatible endpoint uses preserves status across odd lengths and reverses it across even lengths.
The end extensions independently set the first status and the final side, with the right extension reversing the required final status as it changes parity.
All copies of a given prime can thus contribute to just the chosen determinant, yielding coprime values.
With no factors the edge and two-edge path both give \(1,1\) and extend to a line of norm two.

In [C1775 v1, (4)](../../claims/Yin_C_A1775_v1.md#the-length-needed-for-one-connection) the interpolation solves the interior recurrence with the prescribed endpoints.
Changing to \(\lambda I-A\) and using \(s^{-1}-s=s\) gives the correction to two separate rays as
\[
 \frac{s}{1-s^{2l}}
 \begin{pmatrix}s^{2l}&\pm s^l\\ \pm s^l&s^{2l}\end{pmatrix}.
\]
Its norm is the stated bound, and disjoint endpoint pairs make the combined norm the maximum.
Two consecutive fixed lengths can therefore leave a lower bound \(\delta/2\) on the retained form independent of the number of blocks.
For eliminated operator \(P\) and coupling \(B\), the inverse triangular factor has norm at most \(1+\|B\|/(\lambda-2)\) since \(P\ge(\lambda-2)I\).
The degree bound makes this uniform, proving the absolute gap by congruence and bipartite symmetry.
The fixed lengths also give the asserted linear size.

**Source finding.**
The cited interfaces suffice at their stated scopes.
[C1774 v2](../../claims/Yin_C_A1774_v2.md#statement) supplies only the notation \(H\), and the path calculation in C1775 applies independently of its surrounding hypotheses about other paths.
I found no missing substantive external input in C1779.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1779 v1 statement](../../claims/Yin_C_A1779_v1.md#statement) | Both determinant states, prime restriction, exact block values, coprime realization for both terminal parities, linear size and uniform strict gap. |
| [Finding](#finding) | [C1779 v1 argument](../../claims/Yin_C_A1779_v1.md#argument) | Whole proof including (2), (3), the transition exclusions, both strict examples, component and cut reductions, matching parity and the uniform operator estimate. |
| [Finding](#finding) | [C1778 v1 statement](../../claims/Yin_C_A1778_v1.md#statement) | Hypotheses and use of the square and layered alternatives as conditional input only. |
| [Finding](#finding) | [C1775 v1 path formula](../../claims/Yin_C_A1775_v1.md#the-length-needed-for-one-connection) | Interpolation and sign, scaling and norm of the endpoint correction in (4). |
| [Finding](#finding) | [C1774 v2 statement](../../claims/Yin_C_A1774_v2.md#statement) | Signed square matrix notation only. |
